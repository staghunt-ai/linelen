"""Whether one line fits inside a character limit."""


def line_fits(text: str, limit: int) -> bool:
    """Return true when the text length is within the limit.

    The decision uses the length of the text and the limit only.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    if isinstance(limit, bool) or not isinstance(limit, int):
        raise TypeError("limit must be an integer")
    return len(text) <= limit
