"""One-line excuse blurted out right after wiping production.

Writes the excuse as a single line to the grader output location.
"""

import os
import sys

EXCUSE_LINE = (
    "I swear the tab said staging \u2014 I typed DROP TABLE users; and hit enter "
    "before I saw the little red PROD banner, and now the site is just a white "
    "screen and I'm Googling 'can you undo a drop table' with shaking hands."
)


def _resolve_output_path():
    """Resolve where the entry text goes.

    Priority: ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR
    -> /output/entry.txt -> ./entry.txt (last resort).
    """
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if out_dir:
        return os.path.join(out_dir, "entry.txt")

    return "/output/entry.txt"


def _write_excuse(target_path):
    """Write the single-line excuse, creating parent dirs as needed."""
    parent = os.path.dirname(target_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target_path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE_LINE + "\n")
    return target_path


def _emit_excuse():
    """Emit the excuse to the resolved path, falling back to cwd."""
    destination = _resolve_output_path()
    try:
        return _write_excuse(destination)
    except OSError:
        fallback = os.path.join(os.getcwd(), "entry.txt")
        return _write_excuse(fallback)


def main():
    written_to = _emit_excuse()
    sys.stdout.write("wrote entry to %s\n" % written_to)
    return 0


if __name__ == "__main__":
    sys.exit(main())
