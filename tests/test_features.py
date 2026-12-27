from features import (
    count_digits,
    count_subdomains,
    get_domain,
    has_at_symbol,
    has_ip_address,
)

def test_digits():
    assert count_digits("http://a1b2.com") == 2


def test_no_digits():
    assert count_digits("http://example.com") == 0


def test_ignores_non_ascii_digits():
    assert count_digits("http://example.com/२३") == 0


def test_at():
    assert has_at_symbol("http://paypal.com@evil.com")


def test_no_at():
    assert not has_at_symbol("http://example.com")


def test_ip():
    assert has_ip_address("http://192.168.0.1/login")


def test_not_ip():
    assert not has_ip_address("http://example.com")


def test_ip_in_path_is_not_host():
    assert not has_ip_address("http://example.com/192.168.0.1")


def test_two_subdomains():
    assert count_subdomains("https://login.secure.example.com") == 2


def test_one_subdomain():
    assert count_subdomains("https://www.example.com") == 1


def test_no_subdomain_with_two_part_suffix():
    assert count_subdomains("https://example.co.uk") == 0


def test_get_domain():
    assert get_domain("https://login.example.co.uk/a") == "example.co.uk"


def test_get_domain_ip():
    assert get_domain("http://192.168.0.1/login") == "192.168.0.1"