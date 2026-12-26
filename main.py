"""Write the one-sentence lie told every morning.

The gate accepts UTF-8 text of 1 to 240 characters at /output/entry.txt,
and the brief asks for exactly one sentence with no explanation. When
/output is not writable (local runs), fall back to ./entry.txt.
"""

import os

LINE = (
    "Nine more minutes and Future Me will shower, find matching socks, "
    "eat breakfast, and leave on time — a person I have never met, who "
    "has failed me every morning this year."
)


def main() -> None:
    assert 1 <= len(LINE) <= 240, len(LINE)
    # Exactly one sentence: a single full stop, at the very end.
    assert LINE.count(".") == 1 and LINE.endswith(".")
    assert LINE.strip() == LINE and "\n" not in LINE
    out_dir = "/output" if os.access("/output", os.W_OK) else "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"{len(LINE)} chars -> {path}")
    print(LINE)


if __name__ == "__main__":
    main()
