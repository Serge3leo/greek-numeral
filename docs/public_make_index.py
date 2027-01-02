#!/usr/bin/env python3
# vim:set sw=4 ts=8 et fileencoding=utf8: # noqa: UP009
# SPDX-License-Identifier: BSD-2-Clause
# SPDX-FileCopyrightText: 2027 Сергей Леонтьев (leo@sai.msu.ru)

import html
import re
import sys
from datetime import UTC, datetime
from pathlib import Path

TEMPLATE = """<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
  body {{ font-family: -apple-system, 'Segoe UI', Roboto, sans-serif;
         max-width: 720px; margin: 3rem auto; padding: 0 1rem;
         color: #1f2328; }}
  h1 {{ border-bottom: 2px solid #d0d7de; padding-bottom: .4rem; }}
  ul {{ list-style: none; padding: 0; }}
  li {{ margin: .6rem 0; }}
  a {{ color: #0969da; text-decoration: none; font-size: 1.1rem; }}
  a:hover {{ text-decoration: underline; }}
  .updated {{ color: #656d76; font-size: .85rem; margin-top: 2rem; }}
</style>
</head>
<body>
<h1>{title}</h1>
<ul>
{items}
</ul>
<p class="updated">Обновлено {updated}</p>
</body>
</html>
"""

ITEM = '<li><a href="{href}">{name}</a><br><small>{first_line}</small></li>'


def first_text_sentence(html_text: str) -> str:
    """Достаёт первый осмысленный текст из HTML ноутбука."""
    # пропускаем навигацию и заголовки иерархии
    body = re.sub(
        r"<(script|style|nav|header)[^>]*>.*?</\1>",
        "",
        html_text,
        flags=re.DOTALL | re.IGNORECASE,
    )
    # первое вхождение h1 или текст markdown-ячейки
    match = re.search(r"<h1[^>]*>(.*?)</h1>", body, flags=re.DOTALL | re.IGNORECASE)
    if match:
        return html.unescape(re.sub(r"<[^>]+>", "", match.group(1))).strip()
    match = re.search(r"<p[^>]*>(.*?)</p>", body, flags=re.DOTALL | re.IGNORECASE)
    if match:
        return html.unescape(re.sub(r"<[^>]+>", "", match.group(1))).strip()[:120]
    return ""


def main():
    PUBLIC = Path(sys.argv[1])
    OUTPUT = PUBLIC / "index.html"

    files = sorted(PUBLIC.glob("*.html"))
    if not files:
        print("HTML-файлы не найдены, оглавление не создаю")
        return

    items = []
    for f in files:
        name = f.stem.replace("-", " ").replace("_", " ").title()
        try:
            first_line = first_text_sentence(f.read_text(encoding="utf-8"))
        except (OSError, UnicodeError):
            first_line = ""
        items.append(
            ITEM.format(
                href=f.name, name=html.escape(name), first_line=html.escape(first_line)
            )
        )

    OUTPUT.write_text(
        TEMPLATE.format(
            title="Ноутбуки",
            items="\n".join(items),
            updated=datetime.now(UTC).strftime("%d.%m.%Y %H:%M UTC"),
        ),
        encoding="utf-8",
    )
    print(f"Создано {OUTPUT} с {len(items)} ссылками")


if __name__ == "__main__":
    main()
