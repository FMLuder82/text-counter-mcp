import os
from fastmcp import FastMCP
from text_counter import count_text

import re
from collections import Counter

from notes_db import save_note, search_notes, list_notes, delete_note

mcp = FastMCP("Text Counter")


@mcp.tool
def count_text_tool(text: str) -> dict:
    """
    Считает количество символов, слов и строк
    в переданном тексте.
    """
    return count_text(text)


@mcp.tool
def word_frequency_tool(text: str, limit: int = 10) -> dict:
    """
    Анализирует частоту слов в тексте.
    Возвращает общее количество слов,
    количество уникальных слов и самые частые слова.
    """
    words = re.findall(r"[^\W\d_]+", text.casefold())

    counter = Counter(words)

    return {
        "total_words": len(words),
        "unique_words": len(counter),
        "most_common": [
            {"word": word, "count": count}
            for word, count in counter.most_common(max(0, limit))
        ]
    }


@mcp.tool
def save_note_tool(text: str) -> dict:
    """
    Сохраняет текстовую заметку в базе данных.
    """
    return save_note(text)



@mcp.tool
def search_notes_tool(query: str, limit: int = 10) -> list:
    """
    Ищет заметки по фрагменту текста.
    Возвращает не более limit результатов.
    """
    return search_notes(query, limit)


@mcp.tool
def list_notes_tool(limit: int = 10) -> list:
    """
    Показывает последние сохранённые заметки.
    """
    return list_notes(limit)


@mcp.tool
def delete_note_tool(note_id: int) -> dict:
    """
    Удаляет заметку по её идентификатору.
    """
    return delete_note(note_id)



if __name__ == "__main__":
    mcp.run(
        transport="http",
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 8000))
    )
