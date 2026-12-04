"""Map Wi-Fi dead zones from a signal survey CSV.

Usage: python3 main.py sample-survey.csv
The CSV holds: room, access_point, signal_dbm. A reading at or below
-75 dBm counts as a dead reading. A room is a DEAD ZONE when its worst
reading is -80 dBm or weaker, WEAK when its worst reading is -70 dBm
or weaker, otherwise OK. Rows with a non-numeric signal are reported
and skipped instead of silently dropped.
"""
import argparse
import csv
import sys
from collections import defaultdict

DEAD_READING_DBM = -75
DEAD_ZONE_DBM = -80
WEAK_DBM = -70


def load_survey(path):
    rows = []
    skipped = 0
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            try:
                signal = int(row["signal_dbm"])
            except (KeyError, TypeError, ValueError):
                skipped += 1
                continue
            rows.append({"room": row["room"], "signal_dbm": signal})
    return rows, skipped


def analyse(rows):
    grouped = defaultdict(list)
    for row in rows:
        grouped[row["room"]].append(row["signal_dbm"])
    summary = []
    for room, signals in grouped.items():
        worst = min(signals)
        dead = sum(1 for s in signals if s <= DEAD_READING_DBM)
        if worst <= DEAD_ZONE_DBM:
            verdict = "DEAD ZONE"
        elif worst <= WEAK_DBM:
            verdict = "WEAK"
        else:
            verdict = "OK"
        summary.append({
            "room": room, "worst": worst, "dead": dead,
            "total": len(signals), "verdict": verdict,
        })
    summary.sort(key=lambda r: (r["worst"], r["room"]))
    return summary


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", help="survey CSV file")
    args = parser.parse_args(argv)
    rows, skipped = load_survey(args.path)
    summary = analyse(rows)
    print(f"Wi-Fi dead-zone survey: {len(rows)} readings across {len(summary)} rooms")
    for item in summary:
        print(f"{item['room']}: worst {item['worst']} dBm, "
              f"{item['dead']} of {item['total']} readings below {DEAD_READING_DBM} dBm"
              f" - {item['verdict']}")
    dead_zones = sum(1 for item in summary if item["verdict"] == "DEAD ZONE")
    print(f"{dead_zones} of {len(summary)} rooms are dead zones.")
    if skipped:
        print(f"Skipped {skipped} row(s) with an unreadable signal value.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
