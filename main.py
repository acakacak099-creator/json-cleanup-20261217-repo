import os

ENTRY = """// JSON cleanup: keep the first record for each id, then sort by id.
// One pass with a Map indexes the survivors; sorting is numeric, so
// negative and large safe-integer ids order correctly, and every
// field of a surviving record is preserved untouched.
let input = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", (chunk) => { input += chunk; });
process.stdin.on("end", () => {
  const records = JSON.parse(input);
  const firstById = new Map();
  for (const record of records) {
    if (!firstById.has(record.id)) firstById.set(record.id, record);
  }
  // Explicit comparison (not a.id - b.id) keeps the order exact at the
  // safe-integer extremes; an empty input simply yields [].
  const survivors = [...firstById.values()]
    .sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
  process.stdout.write(JSON.stringify(survivors) + "\\n");
});
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
