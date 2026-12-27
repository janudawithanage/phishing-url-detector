import ipaddress
from urllib.parse import urlparse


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