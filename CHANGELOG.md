Changelog
=========

2.0.2

- Skip address-only lines when loading a hosts file so one incomplete line no longer aborts the rest of the file.

2.0.1

- Refresh README, project description, and keywords for clearer packaging metadata.
- Modernize Read the Docs with Furo branding, guides, API layout, and ``.readthedocs.yaml``.

2.0.0

- **Breaking:** Drop Python 2.7 support; require Python 3.10+.
- Remove the ``unicode_utils`` compatibility layer (``ensure_text``,
  ``ensure_binary``, ``safe_open``, ``native_string``, and related shims).
- Keep ``normalize_hostname`` / ``normalize_comment`` in ``utils`` (and package
  exports) for IDN and comment normalisation.
- Simplify file I/O and URL fetching for Python 3 only; drop ``urllib2`` and
  ``__unicode__`` bridges.
- CI/tox: remove the Python 2.7 job and ``enum-compat`` / orphan compat pins.

1.1.5

- Packaging: fix ``description_file`` metadata, drop deprecated setuptools test hooks, and publish via ``build`` + ``twine``.
- Tooling: add project ``Makefile``, ignore local secrets/artifacts, pin Docker to ``python:3.12-slim``.
- CI/docs: refresh CodeQL/stale Actions, bump checkout to v5, remove Travis/Shippable, align support-matrix docs.

1.1.4

- Read hosts files with ``utf-8-sig`` so a leading UTF-8 BOM no longer breaks parsing (see #50).
- CI: support current GitHub runners (Python 3.10–3.12 + PyPy 3.10, explicit Python 2.7 bootstrap).

1.1.3

- Fix duplicate name/address detection within a single `add()` call.
- Tighten IPv4 validation so abbreviated forms like `127.1` are rejected.
- Raise typed `InvalidHostsEntry` / `InvalidComment` instead of bare `Exception`.
- Improve Python 2.7 tox pins and make URL import tests run offline.

1.1.0  

- Add unicode support for comments and normalisation for names.

1.0.7

- Fix import file issue where inline comments would be stripped. Thanks [mago960806](https://github.com/mago960806).

1.0.6

- Add option to allow name duplication. Thanks [moonbuggy](https://github.com/moonbuggy).

1.0.5  

- Fix repr and str output. Thanks [trim21](https://github.com/trim21).  
- Bump dependencies and fix tests  

1.0.4  

- Fix repr and str output. Thanks [trim21](https://github.com/trim21).
- Allow entries to be specified in initialisation.

1.0.3  

- Enable in-line comments in host entries. Thanks [lucasfcnunes](https://github.com/lucasfcnunes).
- Remove remnants of win-inet-pton library. Thanks [sebalis](https://github.com/sebalis).

1.0.2  

- Fix issue where writing host file may fail on Windows. Thanks [lucasfcnunes](https://github.com/lucasfcnunes). 

1.0.1
- Add function to enable finding host entries by name or address
- Fix deprecation warnings. Thanks [tirkarthi](https://github.com/tirkarthi).

1.0.0

- Promote to 1.0.0 now it is being used in production
- Add support for Python 3.8
- Remove support for Python 3.4 due to dependency PyYAML [dropping support](https://github.com/yaml/pyyaml/issues/281).

0.4.6

- Enable merging of entries
- Remove unnecessary win_inet_pton requirement. Thanks [dotlambda](https://github.com/dotlambda).
- Support adding comments

0.4.5

- Add win_inet_pton to requirements

0.4.4

- Linting

0.4.3

- Freeze win_inet_pton version

0.4.2

- Travis build changes

0.4.1

- Add option to allow duplicate IPs. Thanks [Konstantin](https://github.com/Koc).
- Update test integration

0.4.0

- Add Windows support. Thanks [berdon](https://github.com/berdon).

0.3.9

- Fix issue where add with force would only remove entries matching the first name in the new entry. Thanks [graemerobertson](https://github.com/graemerobertson).

0.3.8

- Fix TypeError in 'remove_all_matching()' if empty lines found. Thanks [stardust85](https://github.com/stardust85).

0.3.7

- Enable force option for import_url

0.3.6

- Fix regressions that meant comments were stripped and example imports failed.

0.3.5

- Fix bug in 'remove_all_matching()' where comments exist in hosts entries.

0.3.4

- Fix 'remove_all_matching()'. Thanks [dmtucker](https://github.com/dmtucker).
- Add option to write hosts files to an alternative path
- Increase test coverage and the number of python versions tested against

0.3.3

- Fix issue in `remove_all_matching()` which could cause entries to be skipped

0.3.1

- Add repr and str for each class
- Fix python 3 incompatibility issue

0.3.0

- Various refactoring to simplify and make code more readable/pythonic
- Get coverage back to 100%
- Add documentation to Read The Docs
- Various PEP8 improvements

0.2.12

- Minor bug fixes

0.2.11

- Minor bug fixes
