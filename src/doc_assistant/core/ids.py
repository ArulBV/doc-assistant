import re

ID_PATTERN = re.compile(r"\b[A-Z]{2,5}-\d+\b")


def extract_ids(text: str) -> list[str]:
    """Return requirement IDs like ABC-123 in the order first seen, without duplicates."""
    return list(dict.fromkeys(ID_PATTERN.findall(text)))
