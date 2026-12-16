# vim:set sw=4 ts=8 et fileencoding=utf8::Кодировка:UTF-8[АБЁЪЯабёъя]
# SPDX-License-Identifier: BSD-2-Clause
# SPDX-FileCopyrightText: 2026 Сергей Леонтьев (leo@sai.msu.ru)
"""TODO:XXX

"""

import pytest

from greek_numeral import *

def _assert_source(en, diophantus=False, **kwargs):
    enc = GreekEncoder(en, use=kwargs.pop('use', None))
    g = (enc.classic(**kwargs) if not diophantus
         else enc.diophantus(**kwargs))
    n = GreekDecoder(g).value
    print(f"{en=:_} {g=} {n=:_} {(en==n)=}")
    assert en == n, f"{en=} {g=} {n=} {(en==n)=}"

def test_initially():
    _assert_source(10000)
    _assert_source(10001)
    _assert_source(9999_9999)  # Изначально ? IV-III веке до н. э.

def test_Aristarchus():
    _assert_source(7175_5875)  # Аристарх Самосский, III века до н. э.
    _assert_source(6173_5500)

def test_Diophantus():
    _assert_source(4372_8097)  # Диофант Александрийский, III веке н. э.
    _assert_source(3317_7600)

def test_unknown():
    _assert_source(7087)
    _assert_source(6750)
    _assert_source(9146)
    _assert_source(37)
    _assert_source(999)
    _assert_source(3129_9224)
    _assert_source(10_000_000)
    _assert_source(10800)
    _assert_source(5875_7175_0269, diophantus=True)
    _assert_source(7175_0269)
