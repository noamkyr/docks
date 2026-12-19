"""The stations of the city's bikes."""

import csv
from pathlib import Path

FILE = Path(__file__).parent.parent / "stations.csv"


def stations(path: Path = FILE) -> dict[str, dict]:
    """Every station, by its id."""
    with path.open() as file:
        return {
            row["id"]: {"name": row["name"], "docks": int(row["docks"])}
            for row in csv.DictReader(file)
        }
