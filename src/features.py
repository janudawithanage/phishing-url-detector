def count_digits(url: str) -> int:
    """Return the number of digit characters (0-9) in the URL."""
    return sum(ch.isdigit() for ch in url)
