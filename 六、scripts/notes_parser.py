from pathlib import Path
from utils import sanitize_text, timestamp


def parse_notes(path: Path) -> list[dict]:
    items = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = sanitize_text(line)
        if not line or line.startswith("#"):
            continue
        items.append({"content": line, "created_at": timestamp()})
    return items


if __name__ == "__main__":
    sample = Path("prompts/example.txt")
    for item in parse_notes(sample):
        print(item["created_at"], "-", item["content"])
