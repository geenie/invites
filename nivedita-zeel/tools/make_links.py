#!/usr/bin/env python3
"""Create a personal link for every guest.

Input CSV (tools/guests.csv, never commit it) with a header row:
    name,version[,party][,token]
  version = bride | groom | colleagues
  party   = expected number of people (optional, pre-fills the guest counter)
  token   = leave empty for new guests. Existing tokens are kept so links never change.

    python3 tools/make_links.py tools/guests.csv https://your-site.example

Output: tools/guests_with_links.csv  (token,name,version,party,link)
Paste the output rows (without the header) into the "Guests" sheet, columns A to E.
Send each guest their own link.
"""
import csv
import secrets
import sys
from pathlib import Path

ALPHABET = "abcdefghjkmnpqrstuvwxyz23456789"       # no look-alike characters (i l o 0 1)
VERSIONS = {"bride", "groom", "colleagues"}


def new_token(used):
    while True:
        t = "".join(secrets.choice(ALPHABET) for _ in range(8))
        if t not in used:
            used.add(t)
            return t


def main():
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    src, base = Path(sys.argv[1]), sys.argv[2].rstrip("/")
    with src.open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    used = {r.get("token", "").strip() for r in rows if r.get("token", "").strip()}
    out = []
    for n, r in enumerate(rows, start=2):
        name, version = (r.get("name") or "").strip(), (r.get("version") or "").strip().lower()
        if not name or version not in VERSIONS:
            raise SystemExit(f"Row {n}: needs a name and a version of bride, groom or colleagues")
        token = (r.get("token") or "").strip() or new_token(used)
        party = (r.get("party") or "").strip()
        out.append([token, name, version, party, f"{base}/{version}/?g={token}"])
    dest = src.with_name("guests_with_links.csv")
    with dest.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["token", "name", "version", "party", "link"])
        w.writerows(out)
    print(f"{len(out)} links written to {dest}")


if __name__ == "__main__":
    main()
