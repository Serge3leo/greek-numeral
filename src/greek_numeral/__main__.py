#!/usr/bin/env python3
# vim:set sw=4 ts=8 et:
# SPDX-License-Identifier: BSD-2-Clause
# SPDX-FileCopyrightText: 2026 Serguei E. Leontiev (leo@sai.msu.ru)
"""
Helper module to run not-installed version (via ``python3 -m {{module}}``).
"""

from .cli import main

if __name__ == "__main__":
    main()
