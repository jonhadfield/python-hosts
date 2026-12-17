# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Development Commands

### Testing
- `make test` - Run pytest with coverage for `python_hosts`
- `PYTHONPATH=. python3 -m pytest -vv --cov=python_hosts --cov-report=term-missing` - Same, without Make
- CI matrix: Python 2.7 (via `coatldev/six`), 3.10–3.12, and PyPy 3.10 on Ubuntu/macOS/Windows (see `.github/workflows/ci.yml`)

### Code Quality
- `make lint` - Run ruff on `python_hosts`, `tests`, and `setup.py` (pinned in CI to `ruff==0.1.15`)

### Environment Setup
- `make setup` - Install `test-requirements.txt` and ruff
- `python3 -m pip install -r test-requirements.txt` - Test dependencies only

### Build and Distribution
- `python -m build` - Build sdist and wheel
- `python setup.py publish` - Build with `python -m build` then `twine upload`
- `make build-docker` - Build Docker image (`python:3.12-slim`)
- `tox` - Local multi-version runs (`py27`, `py310`–`py312` per `tox.ini`)

### Documentation
- `cd docs && make html` - Build HTML documentation with Sphinx
- `cd docs && make clean` - Clean documentation build files
- `cd docs && make linkcheck` - Check documentation links
- `cd docs && make coverage` - Generate documentation coverage report
- Documentation output in `docs/_build/html/`

## Architecture

This is a Python library for managing hosts files (`/etc/hosts` on Unix, `C:\Windows\System32\drivers\etc\hosts` on Windows).

### Core Classes

**`HostsEntry`** (`python_hosts/hosts.py`):
- Represents a single line in a hosts file
- Entry types: `ipv4`, `ipv6`, `comment`, `blank`
- Main attributes: `entry_type`, `address`, `comment`, `names`
- Uses `__slots__` for memory efficiency

**`Hosts`** (`python_hosts/hosts.py`):
- Represents an entire hosts file
- Manages collections of `HostsEntry` objects
- Supports reading from file paths or URLs
- Provides methods for adding, removing, and writing entries

### Key Features
- Import entries from files or URLs (e.g., `hosts.import_url()`)
- Add/remove individual entries or batches
- Validate IPv4/IPv6 addresses and hostnames
- Handle comments and blank lines
- Support for duplicate name detection with `allow_name_dupliction` parameter
- **Unicode Support**: Full Unicode support for hostnames and comments (Python 2.7 and 3.10+)
- **IDN Support**: Automatic conversion of internationalized domain names to ASCII-compatible encoding
- **UTF-8 BOM**: Hosts file reads use `utf-8-sig` so a leading BOM is harmless

### Module Structure
- `python_hosts/hosts.py` - Main classes (`Hosts`, `HostsEntry`)
- `python_hosts/utils.py` - Utility functions for validation (`is_ipv4`, `is_ipv6`, `valid_hostnames`)
- `python_hosts/exception.py` - Custom exceptions (`HostsException`, `InvalidIPv4Address`, etc.)
- `python_hosts/unicode_utils.py` - Unicode compatibility utilities for Python 2/3 support
- `python_hosts/__init__.py` - Package exports

### Testing
- Tests use `pytest` with `tmpdir` fixture for temporary file creation
- Test files located in `tests/` directory
- Sample hosts files in `test_files/` for testing various formats
- Coverage reporting configured for 90% minimum coverage