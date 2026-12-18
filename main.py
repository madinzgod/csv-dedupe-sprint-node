"""Entry for the Fastest CSV Dedupe Sprint in Node bounty.

Writes the Node program below to /output/entry.txt. The program scans
the input Buffer for newline bytes and compacts kept rows in place:
the write cursor never passes the read cursor, so deduped output is
built inside the input buffer with no second allocation.
"""

ENTRY = """// main.mjs - in-place byte dedupe: one buffer, one pass, one Set.
// Usage: node main.mjs /input/<id>.in /output/<id>.out
import { readFileSync, writeFileSync } from 'node:fs';
const buf = readFileSync(process.argv[2]);
const seen = new Set();
let start = 0, write = 0; // write <= start always: safe to overwrite
const take = (end) => {
  if (end === start && end === buf.length) return; // trailing empty
  // latin1 key is byte-exact: no UTF-8 decode, CRLF round-trips.
  const before = seen.size;
  seen.add(buf.toString('latin1', start, end)); // grows only if new
  if (seen.size === before) return; // duplicate dropped, header too
  buf.copy(buf, write, start, end); // first occurrence, order kept
  write += end - start;
  buf[write++] = 10;
};
for (let i = buf.indexOf(10); i !== -1; i = buf.indexOf(10, start)) {
  take(i); start = i + 1;
}
if (start < buf.length) take(buf.length); // last line, no newline
writeFileSync(process.argv[3], buf.subarray(0, write));
"""


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
