# vim:set sw=4 ts=8 et fileencoding=utf8:
# SPDX-License-Identifier: BSD-2-Clause
# SPDX-FileCopyrightText: 2026 Serguei E. Leontiev (leo@sai.msu.ru)
"""TODO:XXX"""

import random

import pytest

from greek_numeral import *


@pytest.fixture
def bijection(request):
    return request.config.getoption("--bijection")


@pytest.fixture
def bijection_high(request):
    return request.config.getoption("--bijection-high")


def test_random_bijection(bijection, bijection_high):
    if bijection <= 0:
        bijection = random.randint(-bijection, bijection_high)
    print(f"{bijection=} {bijection_high=}")
    for p1 in range(0, 10_000, bijection):
        for p2 in range(0, 10_000, 43):
            for h, l in ((p1, p2), (p2, p1)):
                i = h * 10_000 + l
                if not i:
                    continue
                for kwargs in [
                    {},
                    {"fmt": "unicode"},
                    {"modern": True},
                    {"implicit": True},
                    {"uppercase": True},
                    {"uppercase": True, "fmt": "unicode"},
                ]:
                    g = GreekEncoder(i).diophantus(**kwargs)
                    o = GreekDecoder(g).value
                    assert i == o, f"{i=} {g=} {o=}, {kwargs=}"
                    g = GreekEncoder(i).classic(**kwargs)
                    o = GreekDecoder(g).value
                    assert i == o, f"{i=} {g=} {o=}, {kwargs=}"


def test_one_digit_bijection():
    for p in range(8):
        for d in range(1, 10):
            i = d * 10**p
            assert GreekDecoder(GreekEncoder(i).classic(uppercase=True)).value == i, (
                f"{i=}"
            )
            assert GreekDecoder(GreekEncoder(i).classic()).value == i, f"{i=}"
            assert GreekDecoder(GreekEncoder(i).classic("unicode")).value == i, f"{i=}"
            assert (
                GreekDecoder(GreekEncoder(i).classic("unicode", modern=True)).value == i
            ), f"{i=}"
            assert GreekDecoder(GreekEncoder(i).classic(modern=True)).value == i, (
                f"{i=}"
            )


@pytest.mark.xfail
def test_use_bijection():
    for p in range(8):
        for d in range(1, 10):
            i = d * 10**p
            for u in "ϚM":
                assert (
                    GreekDecoder(GreekEncoder(i, use=u).classic(uppercase=True)).value
                    == i
                ), f"{i=}"
                assert GreekDecoder(GreekEncoder(i, use=u).classic()).value == i, (
                    f"{i=}"
                )
                assert (
                    GreekDecoder(GreekEncoder(i, use=u).classic("unicode")).value == i
                ), f"{i=}"
                assert (
                    GreekDecoder(
                        GreekEncoder(i, use=u).classic("unicode", modern=True)
                    ).value
                    == i
                ), f"{i=}"
                assert (
                    GreekDecoder(GreekEncoder(i, use=u).classic(modern=True)).value == i
                ), f"{i=}"
