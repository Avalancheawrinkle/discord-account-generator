"""Generate and render synthetic account records."""

import csv
import io
import json


def generate_records(count: int) -> list[dict[str, str]]:
    """Return COUNT deterministic synthetic records."""
    if isinstance(count, bool) or not isinstance(count, int) or count < 1:
        raise ValueError("count must be a positive integer")

    return [
        {
            "username": f"fixture_{number:04d}",
            "email": f"fixture_{number:04d}@example.invalid",
        }
        for number in range(1, count + 1)
    ]


def render_records(records: list[dict[str, str]], format: str) -> str:
    """Render records as indented JSON or CSV."""
    if format not in {"json", "csv"}:
        raise ValueError("format must be 'json' or 'csv'")

    if format == "json":
        return json.dumps(records, indent=2) + "\n"

    output = io.StringIO(newline="")
    writer = csv.DictWriter(output, fieldnames=("username", "email"))
    writer.writeheader()
    writer.writerows(records)
    return output.getvalue()
