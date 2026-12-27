import ipaddress
from urllib.parse import urlparse

import tldextract

# Use the suffix list bundled with tldextract, so it never downloads anything.
_extract = tldextract.TLDExtract(suffix_list_urls=())


def count_digits(url: str) -> int:
    """Count how many digits (0-9) are in the URL."""
    count = 0
    for ch in url:
        if ch.isascii() and ch.isdigit():
            count += 1
    return count


def has_at_symbol(url: str) -> bool:
    """Return True if the URL contains an @ symbol."""
    return "@" in url


def has_ip_address(url: str) -> bool:
    """Return True if the host is an IP address instead of a domain name."""
    try:
        host = urlparse(url).hostname
        ipaddress.ip_address(host or "")
        return True
    except ValueError:
        return False


def count_subdomains(url: str) -> int:
    """Count the subdomain parts, e.g. login.secure.example.com -> 2."""
    subdomain = _extract(url).subdomain
    if not subdomain:
        return 0
    return len(subdomain.split("."))


def get_domain(url: str) -> str:
    """Return the registered domain, or the host if there is no suffix."""
    parts = _extract(url)
    if not parts.suffix:
        return parts.domain.lower()
    return f"{parts.domain}.{parts.suffix}".lower()