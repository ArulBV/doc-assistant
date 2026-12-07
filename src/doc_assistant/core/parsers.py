import re
from abc import ABC, abstractmethod
from pathlib import Path

from .ids import extract_ids
from .models import Document, Heading

HEADING_PATTERN = re.compile(r"^(#{1,6})\s+(.*\S)")


class ParseError(Exception):
    """Raised when a file can't be read or isn't a supported type."""


class Parser(ABC):
    @abstractmethod
    def parse(self, path: Path, text: str) -> Document: ...


class MarkdownParser(Parser):
    def parse(self, path: Path, text: str) -> Document:
        headings = []
        for line in text.splitlines():
            match = HEADING_PATTERN.match(line)
            if match:
                headings.append(Heading(level=len(match.group(1)), text=match.group(2)))
        title = headings[0].text if headings else path.stem
        return Document(path=str(path), title=title, headings=headings, requirement_ids=extract_ids(text))


class TextParser(Parser):
    def parse(self, path: Path, text: str) -> Document:
        first_line = next((line.strip() for line in text.splitlines() if line.strip()), "")
        return Document(path=str(path), title=first_line or path.stem, requirement_ids=extract_ids(text))


# Factory: file extension -> parser class. Add a new file type by adding one line here.
PARSERS: dict[str, type[Parser]] = {
    ".md": MarkdownParser,
    ".markdown": MarkdownParser,
    ".txt": TextParser,
}


def get_parser(path: Path) -> Parser:
    parser_class = PARSERS.get(path.suffix.lower())
    if parser_class is None:
        raise ParseError(f"unsupported file type: {path.suffix or '(no extension)'}")
    return parser_class()


def load_document(path: str | Path) -> Document:
    path = Path(path)
    parser = get_parser(path)
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        raise ParseError(f"cannot read {path}: {error}") from error
    return parser.parse(path, text)
