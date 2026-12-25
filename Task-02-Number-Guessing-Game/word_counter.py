"""Count words and display word frequencies from a UTF-8 text file."""
from collections import Counter
from pathlib import Path
import re


def analyse_file(filename):
    path = Path(filename)
    if not path.is_file():
        print(f"File not found: {path}")
        return
    text = path.read_text(encoding="utf-8")
    words = re.findall(r"[A-Za-z0-9']+", text.lower())
    frequencies = Counter(words)
    print(f"Total words: {len(words)}")
    print(f"Unique words: {len(frequencies)}")
    print("\nMost common words:")
    for word, count in frequencies.most_common(10):
        print(f"{word}: {count}")


if __name__ == "__main__":
    filename = input("Text file path (default: sample.txt): ").strip() or "sample.txt"
    analyse_file(filename)
