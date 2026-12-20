"""Read a Google Forms CSV offline. Never count blank or malformed responses."""

from pathlib import Path
from collections import Counter
import csv, argparse, re
from src.engine import ROOT, METHODS


def count(file, keyfile):
    with keyfile.open() as f:
        key = list(csv.DictReader(f))
    questions = [r["question"] for r in key]
    if len(set(questions)) != 10 or any(
        set(row[k] for k in "ABC") != set(METHODS) for row in key
    ):
        raise ValueError("Kunci survei tidak valid")
    counts = {q: Counter() for q in questions}
    n = 0
    with file.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        columns = {}
        for col in reader.fieldnames or []:
            match = re.match(r"^(Q\d{2})\b", col.strip())
            if match:
                q = match[1]
                if q in columns:
                    raise ValueError("Kolom ganda " + q)
                columns[q] = col
        if set(columns) != set(questions):
            raise ValueError("Judul soal harus diawali Q01 sampai Q10")
        for line, row in enumerate(reader, 2):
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
    parser.add_argument("csv", type=Path)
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
