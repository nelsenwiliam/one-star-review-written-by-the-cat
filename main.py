"""One-Star Review, Written by the Cat — make.fun entry.

Writes one short one-star review, in the voice of a house cat, of
its owner's work-from-home setup (roughly 20 words), to
/output/entry.txt.

Pure standard library, deterministic, no network. Running the program
twice produces byte-identical output.
"""

import os

# The entry: a one-star review from a house cat about its owner's
# work-from-home setup — a clear feline grievance with a punchline.
REVIEW = (
    "One star. My human's 'quick call' lasted four hours. I sat on "
    "the keyboard in protest; he called it a typo."
)


def _candidate_dirs():
    """Output directories to try, in order of preference."""
    dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(env_dir)
    dirs.append("/output")
    dirs.append("out")
    return dirs


def main():
    text = REVIEW
    if not (1 <= len(text) <= 130):
        raise ValueError(
            "entry must be 1-130 characters, got %d" % len(text)
        )
    last_error = None
    for directory in _candidate_dirs():
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
            print(text)
            return
        except OSError as exc:
            last_error = exc
            continue
    raise OSError("could not write entry.txt: %s" % last_error)


if __name__ == "__main__":
    main()

