#!/usr/bin/env python3
"""Write Mom's most repeated line to the grader output file."""

import os

ENTRY = "Nak, kunci pagarnya jangan cuma digantung di motor — nanti Ibu lagi yang disuruh nyariin pas kamu sudah sampai gang sebelah!"


def main() -> None:
    if not ENTRY.strip() or not 1 <= len(ENTRY) <= 200 or "\n" in ENTRY:
        raise SystemExit("Pagar belum terkunci: baris Ibu kosong, kepanjangan, atau pecah baris.")
    if os.path.isdir("/output"):
        target = "/output/entry.txt"
    else:
        target = os.path.join(os.getcwd(), "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
