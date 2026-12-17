"""Write the Node CSV-dedupe program that is this entry's text."""

import os
from pathlib import Path

PROGRAM = """import { readFileSync, writeFileSync } from "node:fs";

// Usage: node main.mjs <id>   (reads /input/<id>.in, writes /output/<id>.out)
const id = process.argv[2];
const lines = readFileSync(`/input/${id}.in`, "utf8").split("\\n");
if (lines.at(-1) === "") lines.pop(); // ignore one trailing empty line

const seen = new Set();
const kept = [];
for (let line of lines) {
  if (line.endsWith("\\r")) line = line.slice(0, -1);
  // First line is the header: seeding the set prints it once, unchanged,
  // and drops any later exact repeat of it along with duplicate rows.
  if (!seen.has(line)) {
    seen.add(line);
    kept.push(line);
  }
}
writeFileSync(`/output/${id}.out`, kept.join("\\n") + "\\n");
"""

assert len(PROGRAM) <= 1000


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path(__file__).resolve().parent)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(PROGRAM, encoding="utf-8")


if __name__ == "__main__":
    main()
