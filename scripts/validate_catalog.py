"""Validate the version 1 FightterDatabase CSV contract."""
import argparse
import csv
import re
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

COLUMNS = {
    "fighters": ("id", "sport", "name", "source_url"),
    "events": ("id", "sport", "name", "date", "location", "promotion", "source_url"),
    "bouts": (
        "id", "event_id", "fighter_a_id", "fighter_b_id", "weight_class",
        "scheduled_rounds", "card_order", "outcome", "method", "method_detail",
        "end_round", "end_time", "stage", "source_url",
    ),
}
SPORT_SOURCE = {"mma": "ufc", "bjj": "bjj"}
ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
OUTCOMES = {"a", "b", "draw", "no_contest", "unknown"}
SOURCE_HOSTS = {
    "ufc": {"ufcstats.com", "www.ufcstats.com", "github.com"},
    "bjj": {"bjj.space", "github.com"},
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def catalog_rows(directory, table):
    with (directory / f"{table}.csv").open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        require(tuple(reader.fieldnames or ()) == COLUMNS[table], f"{table}: invalid header")
        rows = {}
        for line, row in enumerate(reader, 2):
            label = f"{table}:{line}"
            require(None not in row and None not in row.values(), f"{label}: invalid column count")
            require(all(value == value.strip() and not any(ord(char) < 32 for char in value)
                        for value in row.values()), f"{label}: invalid whitespace or control character")
            record = row["id"]
            require(len(record) <= 100 and ID.fullmatch(record) and record not in rows,
                    f"{label}: invalid or duplicate ID")
            rows[record] = row
        require(rows, f"{table}: empty table")
        return rows


def verify_url(url, source, label):
    link = urlsplit(url)
    require(len(url) <= 500 and link.scheme == "https" and link.netloc in SOURCE_HOSTS[source]
            and link.path.startswith("/") and len(link.path) > 1 and not link.fragment,
            f"{label}: invalid source URL")


def optional_integer(value, maximum, label):
    require(not value or re.fullmatch(r"[1-9][0-9]{0,3}", value) and int(value) <= maximum,
            f"{label}: invalid integer")


def load_catalog(directory):
    fighters, events, bouts = (catalog_rows(directory, key) for key in COLUMNS)
    for table, rows, suffix in (("fighters", fighters, "f"), ("events", events, "e")):
        for key, row in rows.items():
            source = SPORT_SOURCE.get(row["sport"])
            require(source and key.startswith(f"{source}-{suffix}-"), f"{key}: invalid sport or ID")
            require(0 < len(row["name"]) <= 180 and row["name"].casefold() != "withheld",
                    f"{key}: invalid or withheld name")
            verify_url(row["source_url"], source, key)
            if table == "events":
                day = date.fromisoformat(row["date"])
                require(day.isoformat() == row["date"] and date(1900, 1, 1) <= day <= date.today(),
                        f"{key}: expected a historical event date")
                require(0 < len(row["promotion"]) <= 100 and len(row["location"]) <= 240,
                        f"{key}: invalid promotion or location")
    for key, row in bouts.items():
        event = events.get(row["event_id"])
        require(event is not None, f"{key}: missing event")
        source = SPORT_SOURCE[event["sport"]]
        require(key.startswith(f"{source}-b-"), f"{key}: invalid bout ID")
        sides = (fighters.get(row["fighter_a_id"]), fighters.get(row["fighter_b_id"]))
        require(all(side and side["sport"] == event["sport"] for side in sides)
                and row["fighter_a_id"] != row["fighter_b_id"], f"{key}: invalid participants")
        require(row["outcome"] in OUTCOMES, f"{key}: invalid outcome")
        for field, maximum in (("scheduled_rounds", 30), ("card_order", 9999), ("end_round", 30)):
            optional_integer(row[field], maximum, f"{key}/{field}")
        require(not row["end_time"] or re.fullmatch(r"[0-9]{1,2}:[0-5][0-9]", row["end_time"]),
                f"{key}: invalid end time")
        require(len(row["method_detail"]) <= 500
                and all(len(row[field]) <= 180 for field in ("weight_class", "method", "stage")),
                f"{key}: invalid bout text")
        verify_url(row["source_url"], source, key)
    return fighters, events, bouts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", nargs="?", type=Path, default=Path("catalog"))
    args = parser.parse_args()
    try:
        rows = load_catalog(args.directory)
    except (ValueError, csv.Error, OSError) as error:
        parser.exit(1, f"Invalid catalog: {error}\n")
    print(", ".join(f"{len(data):,} {table}" for table, data in zip(COLUMNS, rows)))


if __name__ == "__main__":
    main()
