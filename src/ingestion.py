import json
from pathlib import Path


def stream_candidates(file_path):
    """Yield candidate objects from a JSON array or JSON Lines file."""
    path = Path(file_path)

    if path.suffix.lower() == ".jsonl":
        with path.open("r", encoding="utf-8") as source:
            for line_number, line in enumerate(source, start=1):
                if not line.strip():
                    continue
                try:
                    candidate = json.loads(line)
                except json.JSONDecodeError as exc:
                    raise ValueError(
                        f"Invalid JSON in {path} at line {line_number}: {exc.msg}"
                    ) from exc
                if not isinstance(candidate, dict):
                    raise ValueError(
                        f"Expected an object in {path} at line {line_number}"
                    )
                yield candidate
        return

    with path.open("r", encoding="utf-8") as source:
        candidates = json.load(source)

    if not isinstance(candidates, list):
        raise ValueError(f"Expected a JSON array in {path}")

    for index, candidate in enumerate(candidates, start=1):
        if not isinstance(candidate, dict):
            raise ValueError(f"Expected an object at item {index} in {path}")
        yield candidate
