**Languages:** [English](README.md) | [Русский](README.ru.md)

[![CI tests](https://github.com/Serge3leo/greek-numeral/actions/workflows/uv.yml/badge.svg)](https://github.com/Serge3leo/greek-numeral/actions/workflows/uv.yml)
# Converting standard Arabic numerals to Greek numerals (or vice versa)

Outputs Greek numerals in several formats: LaTeX, MathML
(for the classical myriad notation), or Unicode (for flat
myriad notation).  Diophantine notation is supported for numbers
of arbitrary size.

# Using the greek_numeral module
## Direct conversion
```
>>> import greek_numeral

>>> print(greek_numeral.Encoder().cvt(191711))
\overset{\text{ιθ}}{\mathrm{M}}\overline{\text{͵αψια}^{{}^{{}^{}}}}

>>> print(greek_numeral.Encoder("mathml").cvt(191711))
<math><mover><mn>&#924;</mn><mn><mn>ιθ</mn></mn><!--Μ--></mover><mover accent='false'><mn>͵αψια</mn><mo>&macr;</mo></mover></math>

>>> print(greek_numeral.Encoder("unicode").cvt(191711))
ιθΜ͵αψιαʹ

```

LaTeX output looks like:
$\overset{\text{ιθ}}{\mathrm{M}}\overline{\text{͵αψια}^{{}^{{}^{}}}}$

## Inverse conversion
```
>>> print(greek_numeral.Decoder().cvt("μβ"))
42

```

# Using the command line
## Direct conversion
```
$ greek-numeral 191711
ιθΜ͵αψιαʹ
```

## Inverse conversion
```
$ greek-numeral -d "μβ"
42
```

# Contributing
Issues or PRs are accepted and welcome.

# Disclaimer
Sorry for my best English.  Alas, this file is actually
a yandex translation of [README.ru.md](README.ru.md) with
minimal editorial changes.

# License
[BSD-2-Clause © 2026 Сергей Леонтьев (leo@sai.msu.ru).](LICENSE)
