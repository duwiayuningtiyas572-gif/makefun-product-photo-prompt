"""Write one reusable product-photo prompt formula plus a filled example."""

import os

ENTRY = (
    "FORMULA: Studio e-commerce photo of [product], [colour/material], "
    "[prop/detail], [lighting], on [background], [camera angle], [lens], "
    "[style], centred filling most of the frame; true colours, crisp "
    "edges, soft natural shadow, no text, "
    "no hands, no clutter.\n"
    "EXAMPLE: Studio e-commerce photo of a 30ml amber glass serum dropper "
    "bottle, glossy amber glass with a matte black cap, one eucalyptus "
    "sprig beside it, soft diffused window light from the left, on a "
    "seamless warm-white backdrop, eye-level three-quarter view, 85mm lens "
    "at f/8, clean minimal catalogue style, centred filling most of the "
    "frame; true colours, crisp edges, soft natural shadow, no text, "
    "no hands, no clutter.\n"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
