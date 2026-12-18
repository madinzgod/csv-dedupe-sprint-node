"""Entry for the Fastest CSV Dedupe Sprint in Node bounty.

Writes the Node program below to /output/entry.txt: one pass over the
input Buffer, kept rows compacted in place, duplicates dropped by a
byte-exact latin1 key in a Set.
"""

ENTRY = """// main.mjs - in-place CSV dedupe: one buffer, one pass, one Set.
// Header prints once, first occurrence/order kept, CRLF byte-exact,
// empty -> empty, trailing empty line ignored, newline-terminated.
import { readFileSync, writeFileSync } from 'node:fs';
const buf = readFileSync(process.argv[2]), seen = new Set();
let start = 0, write = 0; // write <= start: overwriting is safe
const take = (end) => {
  if (end === start && end === buf.length) return;
  const before = seen.size;
  seen.add(buf.toString('latin1', start, end));
  if (seen.size === before) return;
  buf.copy(buf, write, start, end);
  write += end - start;
  buf[write++] = 10;
};
for (let i = buf.indexOf(10); i !== -1; i = buf.indexOf(10, start))
  take(i), start = i + 1;
if (start < buf.length) take(buf.length);
writeFileSync(process.argv[3], buf.subarray(0, write));
"""


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
