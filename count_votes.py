"""Read a Google Forms CSV offline. Never count blank or malformed responses."""

from pathlib import Path
from collections import Counter
import argparse
import csv
import re
from contextlib import contextmanager
from io import TextIOWrapper
from zipfile import ZipFile, is_zipfile
from src.engine import ROOT, METHODS


@contextmanager
def open_responses(path):
    """Read a Google Forms download without extracting personal data."""
    if not is_zipfile(path):
        with path.open(encoding="utf-8-sig", newline="") as f:
            yield f
        return
    with ZipFile(path) as archive:
        files = [n for n in archive.namelist()
                 if n.lower().endswith(".csv") and not n.startswith("__MACOSX/")]
        if len(files) != 1:
            raise ValueError("ZIP tanggapan harus memuat satu CSV.")
        with archive.open(files[0]) as raw, TextIOWrapper(
            raw, encoding="utf-8-sig", newline=""
        ) as f:
            yield f


def count(file, keyfile):
    with keyfile.open() as f:
        key = list(csv.DictReader(f))
    questions = [r["question"] for r in key]
    if sorted(questions) != [f"Q{i:02}" for i in range(1, 11)] or any(
        set(row[k] for k in "ABC") != set(METHODS) for row in key
    ):
        raise ValueError("Kunci survei tidak valid")
    counts = {q: Counter() for q in questions}
    n = 0
    with open_responses(file) as f:
        reader = csv.DictReader(f)
        columns = {}
        for col in reader.fieldnames or []:
            match = re.match(r"^(Q\d{2})(?=_|\W|$)", col.strip().upper())
            if match:
                q = match[1]
                if q in columns:
                    raise ValueError("Kolom ganda " + q)
                columns[q] = col
        if set(columns) != set(questions):
            raise ValueError("Judul soal harus diawali Q01 sampai Q10")
        for line, row in enumerate(reader, 2):
            if None in row:
                raise ValueError(f"Baris {line} memiliki kolom tambahan")
            for record in key:
                q = record["question"]
                choice = (row.get(columns[q]) or "").strip().upper()
                if choice not in ("A", "B", "C"):
                    raise ValueError(f"Baris {line}, {q} kosong atau tidak valid")
                counts[q][record[choice]] += 1
            n += 1
    return n, counts


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("csv", type=Path, help="CSV atau ZIP tanggapan Google Forms")
    args = parser.parse_args()
    folder = ROOT / "results/survey"
    n, counts = count(args.csv, folder / "kunci_privat.csv")
    print(n, "respons lengkap. Pastikan minimal 5 responden berbeda.")
    if n < 5:
        raise SystemExit("Belum mencapai minimum 5 respons.")
    total = sum(counts.values(), Counter())
    with (folder / "suara.csv").open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["question", *METHODS])
        for q, c in [*counts.items(), ("Total", total)]:
            writer.writerow([q, *[c[m] for m in METHODS]])
    print(dict(total))
