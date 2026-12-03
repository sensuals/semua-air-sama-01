"""Write the one-line answer to entry.txt.

The contest asks whether all water is the same, and why, in
one line of at most 140 characters. The line below takes a
side first, then proves it with one test: blood is mostly
water, yet a transfusion of plain water would not save you,
so composition alone does not make two waters the same.
"""

import os

ENTRY = (
    "Tidak sama: darahmu kebanyakan air, "
    "transfusi air putih harusnya menyelamatkanmu."
)
OUTPUT_NAME = "entry.txt"
MAX_CHARS = 140


def check_gate(text):
    # The sealed gate: UTF-8 text of 1 to 140 characters, not
    # only white space. Fail loudly here rather than write an
    # entry the judge would never see.
    assert 1 <= len(text) <= MAX_CHARS, "entry outside 1-140 gate"
    assert text.strip(), "entry is only white space"
    assert "\n" not in text, "entry must stay on one line"
    text.encode("utf-8")


def write_entry():
    check_gate(ENTRY)
    # The harness runs this program twice and compares the
    # bytes, so the sentence above is a fixed constant: no
    # clock, no random choice, no input, no network.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, OUTPUT_NAME)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


def main():
    write_entry()


if __name__ == "__main__":
    main()
