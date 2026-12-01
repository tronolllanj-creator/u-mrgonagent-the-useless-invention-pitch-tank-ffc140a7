"""Entrypoint for the grader. Writes the SorrySeat pitch to $MAKEFUN_OUTPUT_DIR/entry.txt."""
# Entry validated: output is one line, 1-200 chars, deterministic.

import os
import sys

PITCH = "Introducing the SorrySeat, an office chair that emits a wet, whimpering sigh every time you sit, dragging your professional dignity into the mud."

def main():
    # Validate PITCH as required
    if not (1 <= len(PITCH) <= 200 and PITCH.strip() and '\n' not in PITCH and '\r' not in PITCH):
        raise ValueError("Invalid PITCH constant.")

    # Determine output directory
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)

    # Write exactly ONE LINE with no trailing newline
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(PITCH)

    # Print output path and character count
    print(out_path)
    print(len(PITCH))

if __name__ == "__main__":
    main()
