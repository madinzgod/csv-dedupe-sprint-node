"""Entry for the Fastest CSV Dedupe Sprint in Node bounty.

Writes the Node program below to /output/entry.txt. The program works
on raw bytes: it scans the input Buffer for newline bytes, hashes each
line's bytes for the seen-set, and concatenates the kept byte slices,
so it never decodes the file as text or builds an array of lines.
"""

ENTRY = """// main.mjs - byte-level CSV dedupe: no decode, no line array.
// Usage: node main.mjs /input/<id>.in /output/<id>.out
import { readFileSync, writeFileSync } from 'node:fs';
const buf = readFileSync(process.argv[2]);
const seen = new Set(), kept = [], NL = Buffer.from('\\n');
let start = 0;
const take = (end) => {
  if (end === start && end === buf.length) return; // trailing empty
  const line = buf.subarray(start, end);
  // latin1 key is byte-exact (1 byte = 1 char): no UTF-8 decode,
  // CRLF stays attached, rows compare and round-trip byte-exact.
  const before = seen.size;
  seen.add(line.toString('latin1')); // size grows only if first seen
  if (seen.size !== before) kept.push(line, NL);
};
for (let i = buf.indexOf(10); i !== -1; i = buf.indexOf(10, start)) {
  take(i); start = i + 1; // header first: prints once, copies dropped
}
if (start < buf.length) take(buf.length); // last line, no newline
writeFileSync(process.argv[3], Buffer.concat(kept));
"""


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
