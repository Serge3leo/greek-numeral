# vim:set sw=4 ts=8 et fileencoding=utf8:
# SPDX-License-Identifier: BSD-2-Clause
# SPDX-FileCopyrightText: 2026 Serguei E. Leontiev (leo@sai.msu.ru)
"""TODO:XXX"""

from greek_numeral import *


def _assert_example(eg, en, check="arabic", **kwargs):
    n = GreekDecoder().cvt(eg)
    # enc = GreekEncoder(n, use=kwargs.pop("use", None))
    g = GreekEncoder(**kwargs).cvt(n)
    print(f"{eg=} {en=} {n=} {g=} {(en==n)=} {(eg==g)=}")
    if check == "greek":
        assert eg == g, f"{eg=} {en=} {n=} {g=} {(en==n)=} {(eg==g)=}"
    else:
        assert en == n, (
            f"{eg=} {en=} {n=} {g=} {(en==n)=} {(eg==g)=}"
        )  # pragma: no cover


def test_Heiberg_Almagest():
    """Проверка символов по умолчанию на совпадение с Almagest by Heiberg и
    переводом Веселовского
    """
    tds = {c[0] for v in GreekEncoder._digits_tuple for c in v if len(c) > 1}
    assert len(tds) == 6
    for g, a, hsrc, vsrc in (
        ("ϟε", 95, "Α'.ια' p.56", "I.11 стр. 24"),
        ("ϟϛ", 96, "Α'.ια' p.56", "I.11 стр. 24"),
        ("σκβ", 222, "Β'.ϛ'.γ' p.105", "II.6.3 стр. 40"),
        ("σϟη", 298, "Β'.ϛ'.ϛ' p.107", "II.6.6 стр. 41"),
        ("φοα", 571, "Γ'.α' p.206", "ΙΙΙ.1 стр. 81"),
        ("σοϛ", 276, "Γ'.ϛ' p.253", "III.6 стр. 98 -> 99"),
        ("σνε", 255, "Γ'.ϛ' p.253", "III.6 стр. 98 -> 99"),
        (",εϡκγ", 5923, "Δ'.β' p.272", "IV.2 стр. 105"),
        (",βϡϟθ", 2999, "Ϛ'.ζ' p.508", "VI.7 стр. 193"),
    ):
        tds -= set(g)
        _assert_example(g, a, "greek", fmt="unicode", use=",", implicit=True)
    assert len(tds) == 0


def test_ru_wikipedia():
    """https://ru.wikipedia.org/wiki/Греческая_система_счисления
    воскресенье, 13 декабря 2026 г. 22:17:16 (MSK)"""
    _assert_example("με", 45, "greek", use="ε", fmt="unicode", implicit=True)
    _assert_example("χλβ", 632, "greek", fmt="unicode", implicit=True)
    _assert_example("τιΔ", 314, "greek", use="Δ", fmt="unicode", implicit=True)
    _assert_example("ϡϙθ", 999, "greek", use="ϙ", fmt="unicode", implicit=True)


def test_en_wikipedia():
    """https://en.wikipedia.org/wiki/Greek_numerals
    воскресенье, 13 декабря 2026 г. 22:17:16 (MSK)"""
    _assert_example("χξϛ", 666, "greek", use="ϛ", fmt="unicode", implicit=True)
    _assert_example("βΜ", 20_000, "greek", fmt="unicode", implicit=True)
    _assert_example("ρκγΜ͵δφξζ", 1_234_567, "greek", fmt="unicode", implicit=True)


def test_el_wikipedia():
    """https://el.wikipedia.org/wiki/Ελληνικό_σύστημα_αρίθμησης
    воскресенье, 13 декабря 2026 г. 22:17:16 (MSK)"""
    _assert_example("ρκγΜ", 1_230_000, "greek", fmt="unicode", implicit=True)
    # Ошибка?  9.223.372.036.854.775.807.


def test_de_wikipedia():
    """https://de.wikipedia.org/wiki/Griechische_Zahlzeichen
    воскресенье, 13 декабря 2026 г. 22:17:16 (MSK)"""
    # Керия? Или что это? _assert_example("βΜʹψδ", 20_704, fmt="unicode", implicit=True)
    _assert_example("βΜψδ", 20_704, "greek", fmt="unicode", implicit=True)
    # Неоднозначная плоская нотация с прописными символами
    _assert_example(
        "͵ζροεΜ͵ΕΩΟΕ",
        71_755_875,
        "greek",
        use="ε",
        fmt="unicode",
        implicit=True,
        uppercase=True,
    )
    _assert_example(
        "͵ΔΤΟΒ.͵ΗϞΖ",
        4372_8097,
        "greek",
        fmt="unicode",
        implicit=True,
        uppercase=True,
        notation="diophantus",
    )


def test_fr_wikipedia():
    """https://fr.wikipedia.org/wiki/Numération_grecque
    воскресенье, 13 декабря 2026 г. 22:17:16 (MSK)"""
    _assert_example(
        "κηʹ", 28, "greek", use="\N{MODIFIER LETTER PRIME}", fmt="unicode", modern=True
    )
    _assert_example(
        "χξϛʹ",
        666,
        "greek",
        use="ϛ\N{MODIFIER LETTER PRIME}",
        fmt="unicode",
        modern=True,
    )
    _assert_example(
        "ψνʹ", 750, "greek", use="\N{MODIFIER LETTER PRIME}", fmt="unicode", modern=True
    )
    _assert_example(
        "͵αϡιʹ",
        1910,
        "greek",
        use="\N{MODIFIER LETTER PRIME}",
        fmt="unicode",
        modern=True,
    )
    _assert_example(
        "͵δϟδʹ",
        4094,
        "greek",
        use="\N{MODIFIER LETTER PRIME}",
        fmt="unicode",
        modern=True,
    )


def test_en_wikipedia_Sampi():
    """https://en.wikipedia.org/wiki/Sampi

    Check by Reliable sources (RS):
    https://search.et.gr/el/simple-search/?selectYear=1911&documentNumber=332
    Τεύχος: Α
    Έτος: 1911
    Αριθμός Φ.Ε.Κ.: 332
    https://search.et.gr/el/fek/?fekId=639792
    """
    _assert_example(
        "͵ΓϠΝʹ",
        3950,
        "greek",
        use="\N{MODIFIER LETTER PRIME}",
        fmt="unicode",
        modern=True,
        uppercase=True,
    )
