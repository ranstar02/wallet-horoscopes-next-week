"""Write the one-line wallet horoscope to /output/entry.txt and verify it."""

import os

ENTRY = "Your rising sign is Bagholder: next week the chart pumps while your Wi-Fi dies, and you will miss it beautifully."

OUTPUT_PATHS = ["/output/entry.txt", "./output/entry.txt"]


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert len(ENTRY.split()) <= 20, "entry must be at most 20 words"
    assert ENTRY.strip(), "entry must not be only whitespace"

    written_path = None
    last_error = None
    for path in OUTPUT_PATHS:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY)
            written_path = path
            break
        except OSError as exc:  # e.g. /output not writable; try the fallback
            last_error = exc
    if written_path is None:
        raise RuntimeError(f"could not write entry: {last_error}")

    with open(written_path, "r", encoding="utf-8") as f:
        read_back = f.read()
    assert read_back == ENTRY, "round-trip mismatch"

    print(ENTRY)
    print(f"characters: {len(ENTRY)}")
    print(f"words: {len(ENTRY.split())}")
    print(f"wrote: {written_path}")


if __name__ == "__main__":
    main()
