"""Regression checks for startup scheduling without a desktop runtime."""
import ast
import asyncio
import unittest
from pathlib import Path
from threading import Lock
from types import SimpleNamespace
from unittest.mock import AsyncMock, Mock, patch

SOURCE = Path(__file__).resolve().parents[1] / "app" / "ui.py"


def startup_methods(history_factory):
    tree = ast.parse(SOURCE.read_text(encoding="utf-8"))
    cls = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == "VocaflopUI")
    methods = [n for n in cls.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
               and n.name in {"history", "deferred_startup_updates"}]
    cls.body = methods
    module = ast.fix_missing_locations(ast.Module(body=[cls], type_ignores=[]))
    scope = {"History": history_factory, "asyncio": asyncio}
    exec(compile(module, str(SOURCE), "exec"), scope)
    return scope["VocaflopUI"]


class StartupTests(unittest.IsolatedAsyncioTestCase):
    async def test_history_is_lazy_and_reused(self):
        factory = Mock()
        ui = startup_methods(factory)()
        ui._history = None
        ui._history_lock = Lock()
        factory.assert_not_called()
        self.assertIs(ui.history, ui.history)
        factory.assert_called_once_with()

    async def test_startup_updates_deferred_and_respect_setting(self):
        ui = startup_methods(Mock())()
        ui.settings = {"check_updates": True}
        ui.auto_check_updates = AsyncMock()
        with patch("asyncio.sleep", new_callable=AsyncMock) as sleep:
            await ui.deferred_startup_updates()
            sleep.assert_awaited_once_with(5)
            ui.auto_check_updates.assert_awaited_once()
            ui.settings["check_updates"] = False
            await ui.deferred_startup_updates()
            ui.auto_check_updates.assert_awaited_once()
