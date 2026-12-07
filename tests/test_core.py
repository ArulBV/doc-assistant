import pytest
from pydantic import ValidationError

from doc_assistant.core.ids import extract_ids
from doc_assistant.core.models import Document, Heading
from doc_assistant.core.parsers import MarkdownParser, ParseError, TextParser, get_parser, load_document


def test_extract_ids_keeps_order_and_removes_duplicates():
    assert extract_ids("Fix TPZ-12 and AB-7, then TPZ-12 again") == ["TPZ-12", "AB-7"]


def test_extract_ids_ignores_lowercase_and_short_prefix():
    assert extract_ids("tpz-12 A-1 ABCDEF-9") == []


def test_heading_level_must_be_1_to_6():
    with pytest.raises(ValidationError):
        Heading(level=7, text="too deep")


def test_document_title_cannot_be_blank():
    with pytest.raises(ValidationError):
        Document(path="a.md", title="   ")


SAMPLE_MD = """# Login spec

Covers AUTH-1.

## Errors
See AUTH-2.
#not-a-heading
"""


def test_markdown_headings_title_and_ids(tmp_path):
    file = tmp_path / "spec.md"
    file.write_text(SAMPLE_MD, encoding="utf-8")
    doc = load_document(file)
    assert doc.title == "Login spec"
    assert [(h.level, h.text) for h in doc.headings] == [(1, "Login spec"), (2, "Errors")]
    assert doc.requirement_ids == ["AUTH-1", "AUTH-2"]


def test_markdown_without_headings_uses_file_name(tmp_path):
    file = tmp_path / "notes.md"
    file.write_text("just text\n", encoding="utf-8")
    assert load_document(file).title == "notes"


def test_text_file_title_is_first_line(tmp_path):
    file = tmp_path / "readme.txt"
    file.write_text("\n  Release notes  \nOPS-9 fixed\n", encoding="utf-8")
    doc = load_document(file)
    assert doc.title == "Release notes"
    assert doc.requirement_ids == ["OPS-9"]


def test_factory_picks_parser_by_extension(tmp_path):
    assert isinstance(get_parser(tmp_path / "a.MD"), MarkdownParser)
    assert isinstance(get_parser(tmp_path / "a.txt"), TextParser)


def test_unsupported_extension_raises(tmp_path):
    with pytest.raises(ParseError, match="unsupported"):
        get_parser(tmp_path / "a.pdf")


def test_missing_file_raises_parse_error(tmp_path):
    with pytest.raises(ParseError, match="cannot read"):
        load_document(tmp_path / "missing.md")


def test_invalid_utf8_raises_parse_error(tmp_path):
    file = tmp_path / "bad.md"
    file.write_bytes(b"\xff\xfe\xfa")
    with pytest.raises(ParseError):
        load_document(file)
