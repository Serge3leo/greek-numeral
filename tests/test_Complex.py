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
    dgrc = GreekDecoder()
    for kwargs in [
        {},
        {"fmt": "unicode"},
        {"modern": True},
        {"implicit": True},
        {"uppercase": True},
        {"uppercase": True, "fmt": "unicode"},
    ]:
        edphnt = GreekEncoder(notation="diophantus", **kwargs)
        emrd = GreekEncoder(**kwargs)
        for p1 in range(0, 10_000, bijection):
            for p2 in range(0, 10_000, 43):
                for h, l in ((p1, p2), (p2, p1)):
                    i = h * 10_000 + l
                    if not i:
                        continue
                    g = edphnt.cvt(i)
                    o = dgrc.cvt(g)
                    assert i == o, f"{i=} {g=} {o=}, {kwargs=}"
                    g = emrd.cvt(i)
                    o = dgrc.cvt(g)
                    assert i == o, f"{i=} {g=} {o=}, {kwargs=}"


def test_one_digit_bijection():
    for notation, digits in [("simple", 6), ("myriad", 10), ("diophantus", 17)]:
        dgrc = GreekDecoder(notation=notation)
        for kwargs in [
            {"uppercase": True},
            {},
            {"fmt": "unicode"},
            {"fmt": "unicode", "modern": True},
            {"modern": True},
        ]:
            egrc = GreekEncoder(notation=notation, **kwargs)
            for p in range(digits):
                for d in range(1, 10):
                    i = d * 10**p
                    assert dgrc.cvt(egrc.cvt(i)) == i, f"{i=} {kwargs=}"


def test_use_bijection():
    dgrc = GreekDecoder()
    for u in "ϛM":
        for kwargs in [
            {"uppercase": True},
            {},
            {"fmt": "unicode"},
            {"fmt": "unicode", "modern": True},
            {"modern": True},
        ]:
            egrc = GreekEncoder(**kwargs, use=u)
            for p in range(8):
                for d in range(1, 10):
                    i = d * 10**p
                    assert dgrc.cvt(egrc.cvt(i)) == i, f"{i=} {kwargs=}"
