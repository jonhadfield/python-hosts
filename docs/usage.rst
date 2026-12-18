Usage
=====

Basic operations
----------------

Create a ``Hosts`` instance. When ``path`` is omitted, the platform default
hosts file is used::

    from python_hosts import Hosts, HostsEntry

    hosts = Hosts()

Add an entry::

    hosts.add([
        HostsEntry(
            entry_type='ipv4',
            address='1.2.3.4',
            names=['example.com', 'example'],
        )
    ])

Remove entries by address or name::

    hosts.remove_all_matching(address='1.2.3.4')
    hosts.remove_all_matching(name='example.com')

Write changes back to disk::

    hosts.write()

Import from a file or URL
-------------------------

::

    hosts.import_file('extra_hosts')
    hosts.import_url('https://example.com/hosts')
    hosts.write()

Query and merge
---------------

Check whether an entry exists::

    hosts.exists(address='1.2.3.4')

Merge names onto an existing address instead of replacing it::

    hosts.add([
        HostsEntry(entry_type='ipv4', address='1.2.3.4', names=['alias'])
    ], merge_names=True)
    hosts.write()

Custom hosts path
-----------------

Point at any hosts-like file::

    hosts = Hosts(path='/tmp/my_hosts')
