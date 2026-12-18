"""Entry for the Fastest CSV Dedupe Sprint in Node bounty.

Writes the Node program below to /output/entry.txt: one pass over the
input Buffer, kept rows compacted in place, duplicates dropped by a
byte-exact latin1 key in a Set. Header prints once, first occurrence
and order kept, one trailing empty line ignored, CRLF round-trips.
"""

ENTRY = """// main.mjs - in-place CSV dedupe: one buffer, one pass, one Set.
// Header is row 0: prints once, copies drop. Empty -> empty, last
// row without newline still emits, trailing empty line ignored.
import { readFileSync, writeFileSync } from 'node:fs';
const buf = readFileSync(process.argv[2]), seen = new Set();
let start = 0, write = 0; // write <= start: overwriting is safe
const take = (end) => {
  if (end === start && end === buf.length) return; // trailing empty
  const before = seen.size;
  seen.add(buf.toString('latin1', start, end)); // byte-exact, CRLF-safe
  if (seen.size === before) return; // duplicate row: drop it
  buf.copy(buf, write, start, end); // first occurrence, order kept
  write += end - start;
  buf[write++] = 10; // newline ends every output line
};
for (let i = buf.indexOf(10); i !== -1; i = buf.indexOf(10, start))
  take(i), start = i + 1; // indexOf scan: no decode, no line array
if (start < buf.length) take(buf.length);
writeFileSync(process.argv[3], buf.subarray(0, write));
"""


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
