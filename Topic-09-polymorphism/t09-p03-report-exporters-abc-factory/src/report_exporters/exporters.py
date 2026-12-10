"""Report exporters using an abstract base class and a factory function."""

from __future__ import annotations

import csv
import html
import io
import json
from abc import ABC, abstractmethod
from collections.abc import Mapping, Sequence


class UnsupportedFormatError(Exception):
    """Raised when a requested export format is not supported."""


class Exporter(ABC):
    """Abstract base exporter enforcing a common export contract."""

    @abstractmethod
    def export(self, rows: Sequence[Mapping[str, object]]) -> str:
        """Serialize a sequence of row mappings to a string representation."""


class CsvExporter(Exporter):
    """Export tabular rows as CSV."""

    def export(self, rows: Sequence[Mapping[str, object]]) -> str:
        """Return CSV text with header row and newline line endings."""
        if not rows:
            return ""
        fieldnames = list(rows[0].keys())
        buffer = io.StringIO(newline="")
        writer = csv.DictWriter(buffer, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
        return buffer.getvalue().rstrip("\n")


class JsonExporter(Exporter):
    """Export tabular rows as a JSON array."""

    def export(self, rows: Sequence[Mapping[str, object]]) -> str:
        """Return compact JSON serialization of rows."""
        return json.dumps([dict(row) for row in rows])


class HtmlExporter(Exporter):
    """Export tabular rows as an HTML table."""

    def export(self, rows: Sequence[Mapping[str, object]]) -> str:
        """Return an escaped HTML table representation of rows."""
        if not rows:
            return "<table></table>"
        headers = list(rows[0].keys())
        header_cells = "".join(f"<th>{html.escape(str(h))}</th>" for h in headers)
        body_rows: list[str] = []
        for row in rows:
            cells = "".join(
                f"<td>{html.escape(str(row.get(h, '')))}</td>" for h in headers
            )
            body_rows.append(f"<tr>{cells}</tr>")
        return (
            f"<table><thead><tr>{header_cells}</tr></thead>"
            f"<tbody>{''.join(body_rows)}</tbody></table>"
        )


_EXPORTERS: dict[str, type[Exporter]] = {
    "csv": CsvExporter,
    "json": JsonExporter,
    "html": HtmlExporter,
}


def get_exporter(extension: str) -> Exporter:
    """Return an Exporter instance for the given format extension."""
    normalized = extension.strip().lower().lstrip(".")
    exporter_cls = _EXPORTERS.get(normalized)
    if exporter_cls is None:
        supported = ", ".join(_EXPORTERS)
        raise UnsupportedFormatError(
            f"'{normalized}' is not supported. Use: {supported}"
        )
    return exporter_cls()


def main() -> None:
    """Run the sample report exporter scenario."""
    rows: list[dict[str, object]] = [
        {"id": 1, "name": "Asha"},
        {"id": 2, "name": "Ravi"},
    ]
    print(get_exporter("csv").export(rows))
    print(get_exporter("json").export(rows))
    try:
        get_exporter("pdf")
    except UnsupportedFormatError as exc:
        print(f"UnsupportedFormatError: {exc}")


if __name__ == "__main__":
    main()
