#!/usr/bin/env python3
# vim:set sw=4 ts=8 et fileencoding=utf8::Кодировка:UTF-8[АБЁЪЯабёъя]
# SPDX-License-Identifier: BSD-2-Clause
# SPDX-FileCopyrightText: 2026 Сергей Леонтьев (leo@sai.msu.ru)

import pytest

def pytest_addoption(parser):
    parser.addoption("--bijection", type=int, default=-41)
    parser.addoption("--bijection-high", type=int, default=1913)
