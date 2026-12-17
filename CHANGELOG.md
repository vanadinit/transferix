# Change Log

All notable changes to this project will be documented in this file.
This project adheres to [Semantic Versioning](http://semver.org/).

## next (unpublished yet)


## 4.2.0 - 2026-12-17

### Added
- Ansible role: Option for fixed requirements.txt with version pinning
- Robots.txt and headers

## 4.1.3 - 2026-12-17

### Fixed
- Version Pinning

## 4.1.2 - 2026-12-17

### Fixed
- Description for file upload
- Removed requirements.txt; duplicates pyproject.toml
- Pin dependencies to major versions

## 4.1.1 - 2026-12-14

### Added
- Caching for /static/

## 4.1.0 - 2026-12-14

### Added
- Optional API endpoints (`$TRANSFERIX_ENABLE_API`)
- Optional Authentication: remote-user, oidc, token (`$TRANSFERIX_AUTH_METHOD`)
- CLI for managing auth tokens
- Jinja2 templating
- Ansible role
- Tests

### Changed
- Restructured repo
- Refactored requests feature
- Security hardening (`$TRANSFERIX_SECRET_KEY`)

## 4.0.0 - 2026-06-18

- Forked from fluesterfix and rename to transferix

### Added
- Requesting secrets
- QR Code functionality

### Changed
- Split init.py into multiple files (this is at the cost, that you cannot simply run `__init__.py` anymore.)
- Add type hints
- Replace setup.py with pyproject.toml

### Fixed

-   Fixed `Connection reset by peer` errors (depending on system load
    and configuration).

## 3.0.0 - 2025-05-06

### Changed

-   New default corporate design.

### Fixed

-   Compatibility with Flask 3.0.
-   Fixed issues with UTF-8 in filenames.

## 2.2.0 - 2022-09-08

### Added

-   A more verbose warning about secrets that have already been
    retrieved.
-   File uploads as an alternative to the plain text field.

## 2.1.1 - 2022-03-15

### Fixed

-   Don't use overly broad `except:`, which is a code smell.

## 2.1.0 - 2022-02-11

### Added

-   Introduce new environment variables to make it easier to customize
    CSS and logos.

## 2.0.0 - 2021-06-17

### Changed

-   This project now uses the corporate //SEIBERT/MEDIA design (mostly).

### Added

-   Display of textareas uses the webfont "Ubuntu Mono" to avoid
    ambiguities (`l` vs. `1` and similar). This requires serving a
    ~200kB font file.
-   Implemented a user request: We now check whether a requested secret
    exists before offering the form to reveal it.
-   JSON API to create new secrets.

## 1.0.0 - 2020-10-30

-   Initial release.
