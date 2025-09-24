import logging
logger = logging.getLogger(__name__)


def _get_part_text(text: str, start: int, size: int) -> tuple[str, int]:
    """Функция, возвращающая строку с текстом страницы и её размер"""
    right = start + size - 1
    if right > len(text):
        right = len(text) - 1
    else:
        while text[right] not in '.,!?:;' or text[right + 1] in '.,!?:;':
            right = right - 1
    page_text = text[start:right + 1]
    page_size = right - start + 1

    return page_text, page_size


def prepare_book(path: str, max_page_size: int = 1050) -> dict[int, str]:
    """Функция, формирующая словарь книги"""

    with open(path, 'r', encoding="utf-8") as file:
        text = file.read().strip()

    n = len(text)
    pointer = 0
    counter = 1
    book = {}
    while pointer < n:
        page_text, page_size = _get_part_text(text, pointer, max_page_size)
        if page_text:
            book[counter] = page_text.lstrip()
            pointer += page_size
            counter += 1
        else:
            break

    return book