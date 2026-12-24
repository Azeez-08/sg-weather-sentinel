"""Day 1 - Read the .txt log file and pull the sensor readings out of the text.

Every line has the same shape:

000001 01/11/2026 00:00:00  INFO : source_file recorded Temp: 26.7 C, Humidity: 90 %, Pressure: 1010.2 hPa, Wind: 7.5 km/h, Rain: 0.0 mm. Loc : Tuas, Lat: 1.32 deg N Log : 103.64 deg E
"""
from __future__ import annotations

import re
from datetime import datetime
from pathlib import Path

import pandas as pd

from .config import READING_COLUMNS, READING_NAMES

# A regular expression describes the shape of a line. (?P<name>...) captures a part and gives it a name.
LINE_PATTERN = re.compile(
    r"^(?P<seq>\d+) "                                   # 000001
    r"(?P<date>\d{2}/\d{2}/\d{4}) "                     # 01/11/2026   (day/month/year)
    r"(?P<time>\d{2}:\d{2}:\d{2})\s+"                   # 00:00:00 followed by two spaces
    r"(?P<level>[A-Z]+) : "                             # INFO / WARNING / ERROR / CRITICAL
    r"(?P<source>\w+) "                                 # source_file / temp_file / gsat_data_file
    r"(?P<message>.*)\. "                               # everything up to the last ". "
    r"Loc : (?P<location>[^,]+), "                      # Tuas
    r"Lat: (?P<lat>[\d.]+) deg [NS] "                   # 1.32
    r"Log : (?P<lon>[\d.]+) deg [EW]$"                  # 103.64
)
LOG_COLUMNS = ["seq", "timestamp", "level", "source", "message", "location", "lat", "lon"]


def parse_line(line: str) -> dict | None:
    """Split ONE log line into a dictionary, or return None if the line does not have the expected shape."""
    match = LINE_PATTERN.match(line.strip())
    if match is None:
        return None
    parts = match.groupdict()
    return {
        "seq": int(parts["seq"]),
        "timestamp": datetime.strptime(parts["date"] + " " + parts["time"], "%d/%m/%Y %H:%M:%S"),
        "level": parts["level"],
        "source": parts["source"],
        "message": parts["message"],
        "location": parts["location"],
        "lat": float(parts["lat"]),
        "lon": float(parts["lon"]),
    }


def load_log(path: str | Path) -> pd.DataFrame:
    """Read the whole log file into a table with one row per line (columns: LOG_COLUMNS).

    Skip empty lines and lines that parse_line() cannot read.
    """
    records = []
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            record = parse_line(line)
            if record is not None:
                records.append(record)
    return pd.DataFrame(records, columns=LOG_COLUMNS)


def extract_readings(log: pd.DataFrame) -> pd.DataFrame:
    """Turn the reading lines (INFO lines that start with "recorded") into numbers.

    Return one row per reading line: timestamp, station, source and the 7 READING_COLUMNS.
    A value that is not in the line (e.g. Temp in a gsat_data_file line) is NaN.
    """
    lines = log[(log["level"] == "INFO") & log["message"].str.startswith("recorded")]
    readings = lines[["timestamp", "location", "source"]].rename(columns={"location": "station"})
    for name, column in READING_NAMES.items():
        readings[column] = lines["message"].str.extract(name + r": (-?\d+(?:\.\d+)?)", expand=False).astype(float)
    return readings.reset_index(drop=True)
