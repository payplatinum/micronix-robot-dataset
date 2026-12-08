#!/usr/bin/env python3
"""Check the shape and identifiers of a dated Micronix CSV snapshot."""

import argparse
import csv
from datetime import date
from pathlib import Path
from urllib.parse import urlparse


FIELDS = (
    "dataset_version", "published_on", "robot_slug", "robot", "manufacturer", "metric",
    "value", "value_max", "unit", "qualifier", "source_type", "configuration", "scope",
    "conditions_en", "checked_on", "source_url",
)


def validate(path):
    observations = set()
    versions = set()
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if tuple(reader.fieldnames or ()) != FIELDS:
            raise ValueError("unexpected CSV columns")
        for line, row in enumerate(reader, start=2):
            if None in row or None in row.values():
                raise ValueError(f"line {line}: CSV row has the wrong number of fields")
            key = row["robot_slug"], row["metric"]
            if not all(key) or key in observations:
                raise ValueError(f"line {line}: missing or duplicate model and metric key {key}")
            published = date.fromisoformat(row["published_on"])
            checked = date.fromisoformat(row["checked_on"])
            version = row["dataset_version"]
            if checked > published or not version.startswith(published.isoformat()):
                raise ValueError(f"line {line}: inconsistent review or release date")
            source = urlparse(row["source_url"])
            if source.scheme not in ("http", "https") or not source.netloc or not row["source_type"]:
                raise ValueError(f"line {line}: source URL or source type is missing")
            versions.add(version)
            observations.add(key)
    if len(versions) != 1:
        raise ValueError("expected one nonempty release")
    return versions.pop(), len({slug for slug, _ in observations}), len(observations)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    args = parser.parse_args()
    version, models, rows = validate(args.snapshot)
    print(f"{version}: {models} models, {rows} rows")
