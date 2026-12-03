# Changelog

## 2.13.2
- Build the initial Downloads view in a single page update.
- Initialize the history database only when needed.
- Defer automatic update checks until after startup and keep tool discovery off the UI event loop.

## 2.13.1
- Updated application and installer icons for Windows, Linux and macOS.

## 2.13.0
- Native packaging entry point and project metadata in pyproject.toml.
- Windows installer/portable, Linux AppImage/DEB/tar.gz, and macOS DMG build configuration.
- Automated draft releases, version checks, SHA-256 checksums, and source CI.
- GitHub Releases update discovery with manual installation.

## 2.12.0
- Experimental Linux and macOS support; platform-aware tool discovery and updates.

## 2.11.6
- Validate downloaded file existence before opening its folder.
