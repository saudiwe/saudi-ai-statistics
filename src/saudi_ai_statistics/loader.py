"""Loader for the Saudi Arabia AI Statistics 2026 dataset."""

import csv
import json
from importlib import resources

_CSV = "saudi-arabia-ai-statistics-2026.csv"
_JSON = "saudi-arabia-ai-statistics-2026.json"


def _data_file(name):
    return resources.files(__package__).joinpath("data", name)


def load():
    """Return the dataset as a list of dicts.

    Each record has the keys: statistic, value, change, source,
    source_url, as_of. Values are strings as published (numbers and
    ISO dates are both represented in the source dataset).
    """
    with _data_file(_CSV).open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def load_dataframe():
    """Return the dataset as a pandas DataFrame (requires pandas)."""
    import pandas as pd

    with _data_file(_CSV).open("r", encoding="utf-8", newline="") as fh:
        return pd.read_csv(fh, dtype=str, keep_default_na=False)


def metadata():
    """Return dataset-level metadata (title, publisher, licence, ...)."""
    with _data_file(_JSON).open("r", encoding="utf-8") as fh:
        doc = json.load(fh)
    return {k: v for k, v in doc.items() if k != "statistics"}
