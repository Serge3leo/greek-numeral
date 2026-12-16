# vim:set sw=4 ts=8 et:
# SPDX-License-Identifier: BSD-2-Clause
# SPDX-FileCopyrightText: 2026 Serguei E. Leontiev (leo@sai.msu.ru)


def pytest_addoption(parser):
    parser.addoption("--bijection", type=int, default=-41)
    parser.addoption("--bijection-high", type=int, default=1913)
