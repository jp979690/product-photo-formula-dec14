#!/usr/bin/env python3
"""A fill-in prompt formula plus filled example for studio product photos.

Revised example lighting: gentle fill light, named explicitly.

The whole entry is the text below: one small program writes it to
/output/entry.txt, checking the 780-character gate first so
an over-long edit fails loudly here instead of silently in grading.
"""

import os

LIMIT = 780  # the competition gate, in characters
LINE = (
    'FORMULA: "Studio product photo of [PRODUCT + material + color], centered on [BACKGROUND: seamless matte color], [ANGLE: 45-degree hero / flat lay], [LENS: 85mm, f/8], soft diffused key light from upper left, gentle fill, subtle contact shadow, true colors, sharp label text, no props, no hands, no watermark, e-commerce catalog style." EXAMPLE: "Studio product photo of a matte sage ceramic mug, centered on seamless warm-white background, 45-degree hero angle, 85mm f/8, soft diffused key light from upper left, gentle fill light, subtle contact shadow, true colors, sharp glaze detail, no props, no hands, no watermark, e-commerce catalog style."'
)


def main():
    assert 1 <= len(LINE) <= LIMIT, f"entry is {len(LINE)} chars, gate is {LIMIT}"
    assert LINE.strip(), "entry must not be only white space"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
