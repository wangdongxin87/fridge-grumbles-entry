"""What the fridge grumbles at 2 AM.

Draft thinking: the fridge should sound like a tired roommate who has
seen this exact scene every night. Specific 2 AM behaviour (staring
into the light hoping food respawns) beats a generic cold joke, and
the complaint needs a closing sting rather than trailing off.
"""

import os

# Final: sarcastic opener, fragment beats, night-light sting to close.
LINE = (
    "Wonderful, 2 AM again. Stare all you want — leftovers unchanged, "
    "cake not respawning, and I'm not a night-light with snacks."
)

MAX_CHARS = 139


def main() -> None:
    # Normalize whitespace so the entry is exactly one clean line.
    line = " ".join(LINE.split())
    assert 0 < len(line) <= MAX_CHARS, (
        f"line is {len(line)} chars, limit {MAX_CHARS}"
    )
    assert "\n" not in line, "entry must stay on a single line"
    assert line == line.strip(), "entry must not have edge whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(out_path, 0o644)
    print(f"{len(line)}/{MAX_CHARS} chars: {line}")


if __name__ == "__main__":
    main()
