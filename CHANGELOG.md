# Changelog

All notable changes to this project will be documented in this file.

## [1.0.0] - 2026-12-15

### Added
- Open-source release files: `README.md` (English & Arabic), `LICENSE` (MIT), `.gitignore`, `requirements.txt`, `CONTRIBUTING.md`, `SECURITY.md`, and `OPEN_SOURCE_AUDIT.md`.
- Configurable `TARGET_DOMAIN` environment variable (defaults to `janoubco` for backward compatibility).

### Fixed
- Added missing dependencies (`PySimpleGUI`, `lxml`, `openpyxl`) to `requirements.txt` and first-time setup scripts.
- Added `driver.quit()` after each keyword iteration to prevent orphaned Chrome processes.
- Guarded empty `sites` list before random URL selection.
- Used `sys.exit()` instead of `exit()` and handled general Google Sheets `/edit` URLs.
