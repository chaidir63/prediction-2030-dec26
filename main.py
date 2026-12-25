import os
import sys


ENTRY = "In 2030, your therapist's intake form will include a checkbox: 'I consent to my mood data being used to improve my landlord's rent-pricing model.'"


def validate(text):
    stripped = text.strip()
    assert len(stripped) >= 1, "entry must not be blank"
    assert len(stripped) <= 180, f"entry length {len(stripped)} exceeds 180"
    return stripped


def first_writable():
    for path in ("/output/entry.txt", "./output/entry.txt"):
        dir_path = os.path.dirname(path)
        if dir_path:
            os.makedirs(dir_path, exist_ok=True)
        try:
            return open(path, "w")
        except OSError:
            continue
    raise RuntimeError("no writable path found")


if __name__ == "__main__":
    entry = validate(ENTRY)
    with first_writable() as f:
        f.write(entry)
    sys.exit(0)
