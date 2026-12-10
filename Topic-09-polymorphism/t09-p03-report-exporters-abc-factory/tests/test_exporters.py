"""Tests for report exporters ABC and factory."""

import json

import pytest

from report_exporters.exporters import (
    CsvExporter,
    Exporter,
    HtmlExporter,
    JsonExporter,
    UnsupportedFormatError,
    get_exporter,
)


def test_sample_csv_json_and_unsupported_format() -> None:
    rows = [{"id": 1, "name": "Asha"}, {"id": 2, "name": "Ravi"}]
    assert get_exporter("csv").export(rows) == "id,name\n1,Asha\n2,Ravi"
    assert (
        get_exporter("json").export(rows)
        == '[{"id": 1, "name": "Asha"}, {"id": 2, "name": "Ravi"}]'
    )

    with pytest.raises(
        UnsupportedFormatError,
        match=r"^'pdf' is not supported\. Use: csv, json, html$",
    ):
        get_exporter("pdf")


def test_html_exporter_formats_and_escapes_values() -> None:
    rows = [{"id": 1, "name": "<Asha & Co>"}]
    rendered = get_exporter("html").export(rows)
    assert "<th>id</th><th>name</th>" in rendered
    assert "<td>1</td><td>&lt;Asha &amp; Co&gt;</td>" in rendered


def test_abstract_exporter_cannot_be_instantiated() -> None:
    with pytest.raises(TypeError):
        Exporter()  # type: ignore[abstract]


def test_empty_rows_across_all_exporters() -> None:
    assert CsvExporter().export([]) == ""
    assert json.loads(JsonExporter().export([])) == []
    assert HtmlExporter().export([]) == "<table></table>"


def test_factory_normalizes_extension_and_returns_exporter_instances() -> None:
    assert isinstance(get_exporter(" CSV "), CsvExporter)
    assert isinstance(get_exporter(".json"), JsonExporter)
    assert isinstance(get_exporter("HTML"), HtmlExporter)


def test_unsupported_empty_extension_raises_error() -> None:
    with pytest.raises(UnsupportedFormatError):
        get_exporter("   ")
