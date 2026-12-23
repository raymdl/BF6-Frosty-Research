"""Show the likely names of BF6 hashes, from reference-data/frosty/field-names.tsv.

python scripts/frosty-names.py <hash> [<hash> ...]      look hashes up (Field_42c8b257 or 42c8b257)
python scripts/frosty-names.py --annotate <file>        print the file with names after its hashes:
                                                        Field_42c8b257 becomes Field_42c8b257(DefaultValue)

Works on any text: a frosty-ebx-decode.py JSON, sem-changes.tsv, a report. The annotated copy is for reading only:
scripts look fields up by the bare hash. A name is a hypothesis; "?" marks the weakest rule (docs/frosty/FIELD_MAP.md,
"Names from older Frostbite games").
"""
import re
import sys
from functools import lru_cache
from pathlib import Path

TABLE = Path(__file__).resolve().parents[1] / "reference-data/frosty/field-names.tsv"
HASHED = re.compile(r"\b(?:Field|Class|Struct|Enum)_([0-9a-f]{8})\b(?!\()")


@lru_cache(maxsize=None)
def names():
    """{hash: (name, basis, support)}"""
    rows = (line.split("\t") for line in TABLE.read_text(encoding="utf-8").splitlines()[1:])
    return {r[0]: (r[1], r[2], r[3]) for r in rows}


def annotate(text):
    def add(match):
        found = names().get(match[1])
        return f"{match[0]}({found[0]}{'?' if found[1] == 'unique' else ''})" if found else match[0]
    return HASHED.sub(add, text)


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    sys.stdout.reconfigure(encoding="utf-8")
    if argv[0] == "--annotate":
        if len(argv) != 2:
            print("--annotate takes one file", file=sys.stderr)
            return 2
        sys.stdout.write(annotate(Path(argv[1]).read_text(encoding="utf-8")))
        return 0
    for given in argv:
        found = names().get(given.lower()[-8:])
        print(given, *(found or ("no likely name",)), sep="\t")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
