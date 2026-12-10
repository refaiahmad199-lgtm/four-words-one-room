import os

# Context first, then the four regretted words as spoken.
LINE = (
    "At the fire-drill headcount, with the baby asleep on my shoulder, "
    "I asked the whole parking lot, “Who's holding the baby?”"
)


def save_line():
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(destination, exist_ok=True)
    path = os.path.join(destination, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


save_line()
