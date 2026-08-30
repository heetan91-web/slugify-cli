import re


def slugify(text):
    """Convert text into a lowercase, hyphen-separated slug."""
    text = text.strip().lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python slugify.py <text>")
        sys.exit(1)

    print(slugify(" ".join(sys.argv[1:])))
