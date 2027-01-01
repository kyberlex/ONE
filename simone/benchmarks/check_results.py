#!/usr/bin/env python3
"""
SIMONE: which results rest on articles that have changed since?
File: simone/benchmarks/check_results.py
Author: Kyberlex <kyberlex@proton.me>
License: AGPL-3.0-or-later (Class-0 Non-Commercial)

Every file in results/ carries one line that starts with "**Constitution:**".
It gives the date and hash of the text, and a hash for each article the result
depends on. This script compares those hashes with the current master text.

  python3 simone/benchmarks/check_results.py
      lists every result: OK, CHANGED, SUPERSEDED, NO ARTICLE or NO VERSION.
  python3 simone/benchmarks/check_results.py --stamp FILE 4.2 4.3
      writes the line into FILE right after a run ("none" if the result rests
      on no article). --run-date YYYY-MM-DD is for an old run whose version was
      not recorded. --superseded is for a run that used rules no longer in force.

Exit codes: 0 all fine; 1 something to run again or to stamp; 2 no master text
(it is not part of the public repository, so the check runs where the text is).
CHANGED means the wording moved, not that the result is wrong: read the article.
"""

import argparse
import datetime
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MASTER = ROOT / "bible" / "ONE NETWORKED EARTH (O.N.E.).md"
RESULTS = Path(__file__).resolve().parent / "results"
HEADING = re.compile(r"^### \*\*Article (\d+\.\d+) ", re.M)
LINE = re.compile(r"^\*\*Constitution:\*\* .*$", re.M)
ARTICLE = re.compile(r"(\d+\.\d+) `([0-9a-f]{8})`")


def digest(text, length):
    """Hash that ignores spacing and line breaks."""
    return hashlib.sha256(" ".join(text.split()).encode("utf-8")).hexdigest()[:length]


def read_master(path):
    """Return (date, hash of the text, {article: hash})."""
    text = path.read_text(encoding="utf-8")
    heads = list(HEADING.finditer(text))
    articles = {}
    for head in heads:
        # An article ends at the next heading of any level.
        end = re.compile(r"^#{1,3} ", re.M).search(text, head.end())
        articles[head.group(1)] = digest(text[head.start():end.start() if end else len(text)], 8)
    date = datetime.date.fromtimestamp(path.stat().st_mtime).isoformat()
    return date, digest(text, 12), articles


def stamp_line(names, master, run_date, superseded):
    date, text_hash, articles = master
    if superseded:
        return (f"**Constitution:** superseded; run on {run_date or 'an unknown date'} "
                "against an older text whose version was not recorded.")
    line = f"**Constitution:** text of {date}, sha256 `{text_hash}`; "
    if names == ["none"]:
        line += "rests on no article."
    else:
        unknown = [n for n in names if n not in articles]
        if unknown:
            sys.exit(f"Not in the master text: {', '.join(unknown)}")
        line += "articles " + ", ".join(f"{n} `{articles[n]}`" for n in names) + "."
    if run_date:
        line += (f" The run of {run_date} recorded no version; "
                 f"these hashes were added on {datetime.date.today().isoformat()}.")
    return line


def stamp(path, line):
    text = path.read_text(encoding="utf-8")
    if LINE.search(text):
        text = LINE.sub(lambda _: line, text, count=1)
    else:
        title, _, rest = text.partition("\n")
        text = f"{title}\n\n{line}\n{rest if rest.startswith(chr(10)) else chr(10) + rest}"
    path.write_text(text, encoding="utf-8")


def status(path, articles):
    found = LINE.search(path.read_text(encoding="utf-8"))
    if not found:
        return "NO VERSION", ""
    line = found.group(0)
    if line.startswith("**Constitution:** superseded"):
        return "SUPERSEDED", ""
    if "rests on no article" in line:
        return "NO ARTICLE", ""
    pairs = ARTICLE.findall(line)
    if not pairs:
        return "NO VERSION", "line not readable"
    changed = [n for n, old in pairs if articles.get(n) != old]
    return ("CHANGED", "Art. " + ", ".join(changed)) if changed else ("OK", "")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--stamp", type=Path, metavar="FILE")
    parser.add_argument("--run-date")
    parser.add_argument("--superseded", action="store_true")
    parser.add_argument("articles", nargs="*")
    args = parser.parse_args()
    if not MASTER.exists():
        print("No master text here: nothing to compare with.")
        return 2
    master = read_master(MASTER)
    if args.stamp:
        if not args.articles and not args.superseded:
            parser.error('name the articles, or "none"')
        stamp(args.stamp, stamp_line(args.articles, master, args.run_date, args.superseded))
        return 0
    print(f"Master text of {master[0]}, sha256 {master[1]}, {len(master[2])} articles")
    rows = [(path.name, *status(path, master[2])) for path in sorted(RESULTS.glob("*.md"))]
    for name, state, detail in rows:
        print(f"{state:<11} {name} {detail}".rstrip())
    return 1 if any(state in ("CHANGED", "NO VERSION") for _, state, _ in rows) else 0


if __name__ == "__main__":
    sys.exit(main())
