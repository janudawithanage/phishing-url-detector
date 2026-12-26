from features import count_digits


def test_digits():
    assert count_digits("http://a1b2.com") == 2


def test_no_digits():
    assert count_digits("http://example.com") == 0


def test_ignores_non_ascii_digits():
    assert count_digits("http://a²b٣.com/9") == 1
