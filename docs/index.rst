.. raw:: html

   <div class="hero">
     <h1>python-hosts</h1>
     <p class="tagline">
       Read, write, and query hosts files on Unix and Windows from Python.
     </p>
     <ul class="meta">
       <li>Python 3.10+</li>
       <li>IPv4 · IPv6</li>
       <li>Unicode / IDN</li>
       <li>Linux · macOS · Windows</li>
     </ul>
   </div>

Add or remove entries, import from a file or URL, merge names, and work with
IPv4/IPv6 — including Unicode hostnames and UTF-8 BOM-safe reads.

.. raw:: html

   <div class="feature-grid">
     <div class="feature">
       <strong>Read &amp; write</strong>
       <p>Open the system hosts file or any path you choose, then write changes back safely.</p>
     </div>
     <div class="feature">
       <strong>Edit entries</strong>
       <p>Add, remove, query, and merge hostnames against IPv4 or IPv6 addresses.</p>
     </div>
     <div class="feature">
       <strong>Import</strong>
       <p>Pull entries from a local file or a remote URL and merge them into your hosts file.</p>
     </div>
     <div class="feature">
       <strong>Cross-platform</strong>
       <p>Works on Linux, macOS, and Windows with the correct default hosts path for each.</p>
     </div>
   </div>

.. toctree::
   :maxdepth: 2
   :caption: Guides
   :hidden:

   installation
   usage

.. toctree::
   :maxdepth: 2
   :caption: API reference
   :hidden:

   api/hosts
   api/utils
   api/exception

Quick start
-----------

Install from PyPI::

    $ pip install python-hosts

Add an entry and write it back::

    from python_hosts import Hosts, HostsEntry

    hosts = Hosts()
    hosts.add([
        HostsEntry(
            entry_type='ipv4',
            address='1.2.3.4',
            names=['www.example.com', 'example'],
        )
    ])
    hosts.write()

See :doc:`usage` for import, query, merge, and removal examples.

Related
-------

* CLI built on this library: `hostman <https://github.com/jonhadfield/hostman>`_
* Source: `github.com/jonhadfield/python-hosts <https://github.com/jonhadfield/python-hosts>`_
