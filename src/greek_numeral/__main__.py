#!/usr/bin/env python3
# vim:set sw=4 ts=8 et fileencoding=utf8::Кодировка:UTF-8[АБЁЪЯабёъя]
# SPDX-License-Identifier: BSD-2-Clause
# SPDX-FileCopyrightText: 2026 Сергей Леонтьев (leo@sai.msu.ru)
"""
Helper module to run not-installed version (via ``python3 -m {{module}}``).
"""

from .cli import main

if __name__ == "__main__":
    main()
