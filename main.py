"""One-Line Office Joke Laugh-Off entry.

Writes a single one-line joke about office life (139 characters) to
entry.txt in the output directory. The grader mounts the output
directory as MAKEFUN_OUTPUT_DIR; without it, /output is used.
"""

import os

JOKE = (
    "HR said our open-plan office 'fosters collaboration' \u2014 six months in, "
    "I know Dave's divorce timeline better than my own project's deadline."
)


def main() -> None:
    # The gate counts every character in entry.txt (1-200), so write the
    # joke exactly, with no trailing newline and no extra whitespace.
    assert 1 <= len(JOKE) <= 200, f"joke is {len(JOKE)} characters"
    assert "\n" not in JOKE, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
