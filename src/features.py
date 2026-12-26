def count_digits(url: str) -> int:
    """Return the number of ASCII digit characters (0-9) in the URL.

    str.isdigit() is deliberately avoided: it also matches Unicode digits
    such as '²' or Arabic-Indic numerals, which would inflate the count.
    """
    return sum("0" <= ch <= "9" for ch in url)
