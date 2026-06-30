import re


def contains_keyword(text: str, keyword: str) -> bool:
    """
    Match whole words only.

    Prevents:
        ai -> Spain
        ai -> Taiwan
        trump -> trumpeting
    """

    text = text.lower()
    keyword = keyword.lower()

    pattern = rf"\b{re.escape(keyword)}\b"

    return re.search(pattern, text) is not None