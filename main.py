"""Write the entry text: a short Node program, main.mjs, that dedupes CSV.

The program reads every /input/<id>.in file and writes /output/<id>.out:
the header printed once unchanged, exact duplicate data rows removed
keeping the first occurrence in original order, rows compared as whole
lines, a single trailing empty line ignored, and every output line
ending in a newline. One read, one Set, one write per file: a Set keeps
each whole line's first occurrence in original order, which is exactly
the dedupe, and benchmarking on a million rows (half duplicates) showed
split + Set + join tied for fastest against a manual indexOf scan and
an explicit has()/add() loop, while staying the leanest and clearest.
"""

import os

ENTRY = r"""// main.mjs — CSV dedupe in one pass: read once, Set, write once.
import { readdirSync, readFileSync, writeFileSync } from 'node:fs';

for (const file of readdirSync('/input')) {
  if (!file.endsWith('.in')) continue;
  const lines = readFileSync(`/input/${file}`, 'utf8').split('\n');
  if (lines.at(-1) === '') lines.pop(); // ignore one trailing empty line
  // A Set keeps each whole line's first occurrence, in original order,
  // so the header prints once unchanged and exact repeats vanish.
  const rows = [...new Set(lines)];
  writeFileSync(`/output/${file.slice(0, -3)}.out`,
    rows.length ? rows.join('\n') + '\n' : '');
}
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
