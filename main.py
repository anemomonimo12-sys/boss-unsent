"""Write the one unsent line to /output/entry.txt."""

import os

ENTRY = (
    "Thanks for Friday's 11:47pm 'no rush, just flagging' \u2014 we both know "
    "'no rush' means you'll check Monday at 8:03am whether my weekend panic "
    "was punctual."
)


def main() -> None:
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Local runs may not be able to write to /output; fall back beside cwd.
        local_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(local_dir, exist_ok=True)
        with open(os.path.join(local_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
