# python-hosts

[![PyPI version](https://img.shields.io/pypi/v/python-hosts.svg)](https://pypi.org/project/python-hosts/)
[![Python versions](https://img.shields.io/pypi/pyversions/python-hosts.svg)](https://pypi.org/project/python-hosts/)
[![License](https://img.shields.io/pypi/l/python-hosts.svg)](LICENSE.txt)
[![Docs](https://img.shields.io/readthedocs/python-hosts.svg)](https://python-hosts.readthedocs.io/)
[![codecov](https://codecov.io/gh/jonhadfield/python-hosts/branch/devel/graph/badge.svg)](https://codecov.io/gh/jonhadfield/python-hosts)

A Python library for reading, writing, and querying hosts files on Unix and Windows.

Add or remove entries, import from a file or URL, merge names, and work with IPv4/IPv6 — including Unicode hostnames (IDN) and UTF-8 BOM-safe reads.

**Requires Python 3.10+**

## Features

- Read and write the system hosts file (or any path you choose)
- Add, remove, query, and merge host entries
- Import entries from local files or URLs
- IPv4 and IPv6 validation
- Unicode / IDN hostname normalisation
- Cross-platform: Linux, macOS, and Windows

## Install

```bash
pip install python-hosts
```

## Quick start

```python
from python_hosts import Hosts, HostsEntry

hosts = Hosts()  # uses the platform default hosts path

hosts.add([
    HostsEntry(
        entry_type='ipv4',
        address='1.2.3.4',
        names=['www.example.com', 'example'],
    )
])
hosts.write()
```

Import from a file or URL:

```python
hosts.import_file('extra_hosts')
hosts.import_url('https://example.com/hosts')
hosts.write()
```

Query, merge, or remove:

```python
hosts.exists(address='1.2.3.4')
hosts.remove_all_matching(name='example')

hosts.add([
    HostsEntry(entry_type='ipv4', address='1.2.3.4', names=['alias'])
], merge_names=True)
hosts.write()
```

## Documentation

- Full docs: [python-hosts.readthedocs.io](https://python-hosts.readthedocs.io/)
- Changelog: [CHANGELOG.md](CHANGELOG.md)

## CLI

A command-line client built on this library: [hostman](https://github.com/jonhadfield/hostman)

## License

[MIT](LICENSE.txt)
