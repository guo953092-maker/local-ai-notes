import argparse
import json
from pathlib import Path


def load_prompt(path: Path) -> str:
    if not path.exists():
        raise FileNotFoundError(f"Prompt file not found: {path}")
    return path.read_text(encoding="utf-8").strip()


def load_config(path: Path) -> dict:
    if not path.exists():
        return {"model": "local-demo", "temperature": 0.7, "max_tokens": 512}
    return json.loads(path.read_text(encoding="utf-8"))


def build_payload(prompt: str, config: dict) -> dict:
    return {
        "model": config.get("model", "local-demo"),
        "messages": [
            {"role": "system", "content": "You are a concise assistant."},
            {"role": "user", "content": prompt},
        ],
        "temperature": config.get("temperature", 0.7),
        "max_tokens": config.get("max_tokens", 512),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Local prompt runner demo")
    parser.add_argument("--prompt", required=True, help="Path to prompt file")
    parser.add_argument("--config", default="config/sample.json", help="Path to config file")
    parser.add_argument("--dry-run", action="store_true", help="Print payload only")
    args = parser.parse_args()

    prompt = load_prompt(Path(args.prompt))
    config = load_config(Path(args.config))
    payload = build_payload(prompt, config)

    if args.dry_run:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return

    print("Dry-run disabled in demo; integrate your API client here.")


if __name__ == "__main__":
    main()
