# -*- coding: utf-8 -*-
"""
Tests to achieve high test coverage for python-hosts.

These tests specifically target code paths that are not covered by other tests.
"""

import os
import sys
import tempfile

import pytest

from python_hosts.hosts import Hosts, HostsEntry

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


def test_hostsentry_str_comment_type():
    """Test HostsEntry.__str__ for comment entry type."""
    entry = HostsEntry(entry_type='comment', comment='# This is a test comment')
    str_repr = str(entry)
    assert "TYPE = comment" in str_repr
    assert "COMMENT = # This is a test comment" in str_repr


def test_hostsentry_str_blank_type():
    """Test HostsEntry.__str__ for blank entry type."""
    entry = HostsEntry(entry_type='blank')
    str_repr = str(entry)
    assert "TYPE = blank" in str_repr


def test_hosts_with_entries_parameter(tmpdir):
    """Test Hosts constructor with entries parameter."""
    entry1 = HostsEntry(entry_type='ipv4', address='192.168.1.1',
                        names=['test1.local'])
    entry2 = HostsEntry(entry_type='comment', comment='# Test comment')

    hosts = Hosts(entries=[entry1, entry2])

    assert hosts.count() == 2
    assert hosts.entries[0] == entry1
    assert hosts.entries[1] == entry2


def test_find_all_matching_no_parameters():
    """Test find_all_matching with no parameters returns empty list."""
    hosts = Hosts()
    result = hosts.find_all_matching()
    assert result == []


def test_add_method_with_loopback_addresses(tmpdir):
    """Test add method with loopback addresses."""
    hosts_file = tmpdir.mkdir("etc").join("hosts")
    hosts_file.write("127.0.0.1\tlocalhost\n")
    hosts = Hosts(path=hosts_file.strpath)

    adblock_entry = HostsEntry(entry_type='ipv4', address='0.0.0.0',
                               names=['ads.example.com'])
    hosts.add([adblock_entry])

    assert hosts.exists(names=['ads.example.com'])
    assert hosts.exists(address='0.0.0.0')


def test_add_method_with_127_address(tmpdir):
    """Test add method with 127.0.0.1 address."""
    hosts_file = tmpdir.mkdir("etc").join("hosts")
    hosts_file.write("# Empty hosts file\n")
    hosts = Hosts(path=hosts_file.strpath)

    localhost_entry = HostsEntry(entry_type='ipv4', address='127.0.0.1',
                                 names=['localhost'])
    hosts.add([localhost_entry])

    assert hosts.exists(names=['localhost'])
    assert hosts.exists(address='127.0.0.1')


def test_add_method_allow_address_duplication(tmpdir):
    """Test add method with allow_address_duplication flag."""
    hosts_file = tmpdir.mkdir("etc").join("hosts")
    hosts_file.write("192.168.1.1\texample.com\n")
    hosts = Hosts(path=hosts_file.strpath)

    duplicate_entry = HostsEntry(entry_type='ipv4', address='192.168.1.1',
                                 names=['example.org'])
    hosts.add([duplicate_entry], allow_address_duplication=True)

    assert hosts.exists(names=['example.com'])
    assert hosts.exists(names=['example.org'])


def test_add_method_allow_name_duplication(tmpdir):
    """Test add method with allow_name_duplication flag."""
    hosts_file = tmpdir.mkdir("etc").join("hosts")
    hosts_file.write("192.168.1.1\texample.com\n")
    hosts = Hosts(path=hosts_file.strpath)

    duplicate_entry = HostsEntry(entry_type='ipv4', address='192.168.1.2',
                                 names=['example.com'])
    hosts.add([duplicate_entry], allow_name_duplication=True)

    assert len([e for e in hosts.entries
                if e.entry_type == 'ipv4'
                and 'example.com' in (e.names or [])]) == 2


def test_add_with_force_and_name_duplication(tmpdir):
    """Test add method with force=True when names already exist."""
    hosts_file = tmpdir.mkdir("etc").join("hosts")
    hosts_file.write("192.168.1.1\texample.com example.org\n")
    hosts = Hosts(path=hosts_file.strpath)

    new_entry = HostsEntry(entry_type='ipv4', address='192.168.1.100',
                           names=['example.com', 'newname.com'])
    hosts.add([new_entry], force=True)

    assert hosts.exists(names=['example.com'])
    assert hosts.exists(names=['newname.com'])
    assert hosts.exists(address='192.168.1.100')
    assert not hosts.exists(address='192.168.1.1')


def test_normalize_edge_cases():
    """Test normalize_hostname / normalize_comment edge cases."""
    from python_hosts.utils import normalize_hostname, normalize_comment

    assert normalize_hostname(None) is None
    assert normalize_hostname('') == ''

    # Hostname with a zero-width space may fail IDN encoding and be kept
    invalid_idn = 'test.exam\u200bple.com'
    result = normalize_hostname(invalid_idn)
    assert isinstance(result, str)

    assert normalize_comment(None) is None
    assert normalize_comment('') == ''


def test_utils_edge_cases():
    """Test uncovered edge cases in utils.py."""
    from python_hosts.utils import valid_hostnames, is_readable
    from python_hosts import utils

    assert not valid_hostnames([])
    assert not valid_hostnames(None)

    original_normalize = utils.normalize_hostname

    def mock_normalize(hostname):
        if hostname == 'trigger_exception':
            raise Exception("Mock exception")
        return original_normalize(hostname)

    utils.normalize_hostname = mock_normalize
    try:
        assert not valid_hostnames(['trigger_exception'])
    finally:
        utils.normalize_hostname = original_normalize

    long_hostname = 'a' * 300
    assert not valid_hostnames([long_hostname])
    assert not valid_hostnames([''])

    valid_unicode = ['тест.com']
    result = valid_hostnames(valid_unicode)
    assert isinstance(result, bool)

    assert valid_hostnames(['test.com'])
    assert not valid_hostnames(['test..com'])
    assert not valid_hostnames([''])
    assert not valid_hostnames(['a' * 70 + '.com'])
    assert not valid_hostnames(['-invalid.com'])
    assert not valid_hostnames(['invalid-.com'])

    assert not is_readable('/non/existent/file')

    tmpdir = tempfile.mkdtemp()
    try:
        assert not is_readable(tmpdir)
    finally:
        os.rmdir(tmpdir)


def test_remaining_coverage_gaps():
    """Test remaining uncovered paths."""
    from python_hosts.utils import valid_hostnames

    assert valid_hostnames(['example.com'])


if __name__ == '__main__':
    pytest.main([__file__])
