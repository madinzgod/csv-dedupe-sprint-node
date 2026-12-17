"""Entry for the Fastest CSV Dedupe Sprint in Node bounty.

Writes the Node program below to /output/entry.txt. The program dedupes
a CSV in a single pass: the header is seeded into the seen-set first so
it prints exactly once, every later row is kept only on its first
occurrence (whole-line comparison, original order), one trailing empty
line is ignored, and every output line ends with a newline.
"""

ENTRY = """// main.mjs - fastest CSV dedupe: one pass, one Set, one write.
// Usage: node main.mjs /input/<id>.in /output/<id>.out
import { readFileSync, writeFileSync } from 'node:fs';

const [inputPath, outputPath] = process.argv.slice(2);
const lines = readFileSync(inputPath, 'utf8').split('\\n');
if (lines.at(-1) === '') lines.pop(); // one trailing empty line ignored
// Splitting on '\\n' alone keeps any '\\r' attached to its row, so CRLF
// files compare and round-trip byte-exact; an empty file yields no rows.

const seen = new Set();
const kept = [];
for (const line of lines) {
  // Header is first, so seeding the set prints it exactly once and
  // drops any later copy. One Set.add per row (size check, no second
  // lookup): O(1) whole-line compare, first occurrence, order kept.
  const before = seen.size;
  seen.add(line);
  if (seen.size !== before) kept.push(line);
}
writeFileSync(outputPath, kept.length ? kept.join('\\n') + '\\n' : '');
"""


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
