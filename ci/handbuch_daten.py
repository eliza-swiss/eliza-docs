"""Letzte Git-Änderung je synchronisierte Handbuchdatei, auch bei Umlauten."""
import json
from datetime import datetime
from pathlib import Path
from subprocess import check_output
from unicodedata import normalize


def history():
    if check_output(["git", "rev-parse", "--is-shallow-repository"]).strip() != b"false":
        raise SystemExit("Für verlässliche Änderungsdaten die vollständige Git-Historie laden.")
    entries = check_output([
        "git", "log", "--format=%cI", "--name-only", "--no-renames", "-z",
        "--", "content/docs/*.md",
    ]).decode().split("\0")
    dates = {}
    for entry in entries:
        entry = entry.lstrip("\n")
        if entry.startswith("content/docs/"):
            dates.setdefault(normalize("NFC", entry[len("content/"):]), stamp)
        elif entry:
            stamp = datetime.fromisoformat(entry).isoformat()
    return dates


if __name__ == "__main__":
    dates = history()
    # Kein Build-Datum erfinden, wenn ein lokaler Artikel noch nicht eingecheckt ist.
    output = Path("data/handbuchdaten.json")
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(dates, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
