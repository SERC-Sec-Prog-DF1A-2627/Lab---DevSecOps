from validation import MAX_TITLE_LENGTH, validate_description, validate_title


def test_empty_title_is_invalid():
    assert validate_title("") is False


def test_whitespace_title_is_invalid():
    assert validate_title("   ") is False


def test_overlong_title_is_invalid():
    assert validate_title("x" * (MAX_TITLE_LENGTH + 1)) is False


def test_maximum_title_is_valid():
    # A literal boundary makes the requirement explicit in the test.
    assert validate_title("x" * 60) is True


def test_title_length_is_measured_after_trimming():
    assert validate_title(" " + ("x" * 60) + " ") is True


def test_description_boundaries():
    assert validate_description("") is False
    assert validate_description("x" * 500) is True
    assert validate_description("x" * 501) is False
