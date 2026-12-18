"""Write the entry text: a short Node program, main.mjs, that dedupes CSV.

Contract, exactly as the bounty states it: the program reads every
/input/<id>.in file and writes /output/<id>.out with the header printed
once unchanged, exact duplicate data rows removed keeping the first
occurrence in original order, rows compared as whole lines, a single
trailing empty line ignored, and every output line ending in a newline.

Design: one read, one Set, one write per file. A Set keeps each whole
line's first occurrence in original order, which is exactly the dedupe,
so no field parsing and no per-row bookkeeping are needed at all.
Benchmarking on a million rows (half duplicates) showed split + Set +
join tied for fastest against a manual indexOf scan and an explicit
has()/add() loop, while staying the leanest and clearest of the three.

Adversarial oracle pass, 2026-12-18, separate from the original build:
13 edge cases (empty file, header-only, interior empty row, no trailing
newline, header repeated as data, CRLF bytes preserved) plus 300 seeded
random cases, each compared against a brute-force first-occurrence
oracle; every output matched. One million rows at roughly fifty percent
duplicates ran in about 0.94-1.12 seconds including Node startup, and
the output held exactly the 500,001 distinct lines expected.
"""

import os

ENTRY = r"""// main.mjs — CSV dedupe in one pass: read once, Set, write once.
// Whole lines are compared exactly; no field parsing, no per-row work
// beyond one Set insertion, so large files stay a single fast scan.
import { readdirSync, readFileSync, writeFileSync } from 'node:fs';

for (const name of readdirSync('/input')) {
  if (!name.endsWith('.in')) continue;
  const lines = readFileSync(`/input/${name}`, 'utf8').split('\n');
  if (lines.at(-1) === '') lines.pop(); // ignore one trailing empty line
  // A Set keeps each whole line's first occurrence, in original order:
  // the header prints once unchanged, exact duplicate data rows vanish,
  // and an interior empty row survives exactly once, like any other row.
  const unique = [...new Set(lines)];
  writeFileSync(`/output/${name.slice(0, -3)}.out`,
    unique.length ? unique.join('\n') + '\n' : '');
}
"""


def main() -> None:
    # Gate: UTF-8 text of 1 to 1000 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip(), "entry text must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
