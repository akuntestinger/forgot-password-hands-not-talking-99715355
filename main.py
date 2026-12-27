"""Write the one-line password excuse to entry.txt.

Entry "My Hands Aren't Talking" for the make.fun bounty
"Forgot Your Password Again: The One-Line Excuse": one funny line
(max 140 characters) explaining, at the login screen again, why the
password is out of reach. Output goes to $MAKEFUN_OUTPUT_DIR or /output.
"""

import os

LINE = "I switched to a split keyboard to save my wrists; now my left hand knows half the password and won't talk to the right again."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
