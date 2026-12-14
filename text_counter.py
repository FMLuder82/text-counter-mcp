
def count_text(text: str) -> dict:
    """Считает символы, слова и строки в тексте."""

    return {
        "characters": len(text),
        "words": len(text.split()),
        "lines": len(text.splitlines()) if text else 0
    }


if __name__ == "__main__":
    sample = "Hello world!\nThis is a test."
    result = count_text(sample)

    print(result)
