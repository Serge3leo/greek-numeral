**Переводы:** [English](README.md) | [Русский](README.ru.md)

[![CI tests](https://github.com/Serge3leo/greek-numeral/actions/workflows/uv.yml/badge.svg)](https://github.com/Serge3leo/greek-numeral/actions/workflows/uv.yml)
# Преобразование стандартных арабских чисел в греческие (или наоборот)

Выдаёт греческие числа в нескольких форматах: LaTeX, MathML
(для классической мириада нотации) или Unicode (для плоской
мириада нотации). Для чисел произвольного размера поддерживается
нотация Диофанта.

# Использование модуля greek_numeral
## Прямое преобразование
```
>>> import greek_numeral
>>> grc = greek_numeral.Encoder(191711)
>>> print(grc.myriad())
\overset{\text{ιθ}}{\mathrm{Μ}}\overline{\text{͵αψια}\vphantom{Z}}
>>> print(grc.myriad("mathml"))
<math><mover><mn>&#924;</mn><mn>ιθ</mn><!--Μ--></mover><mn>͵α︦ψ︦ι︦α</mn></math>
>>> print(grc.myriad("unicode"))
ιθΜ͵α︦ψ︦ι︦α

```

Вид LaTeX результата:
$\overset{\text{ιθ}}{\mathrm{Μ}}\overline{\text{͵αψια}\vphantom{Z}}$

## Обратное преобразование
```
>>> print(greek_numeral.Decoder("μβ").value)
42

```

# Использование командной строки
## Прямое преобразование
```
$ greek-numeral 191711
ιθΜ͵α︦ψ︦ι︦α
```

## Обратное преобразование
```
$ greek-numeral -d "μβ"
42
```

# Участие
Замечания (issues), добавления или исправления (pr) - принимаются и
приветствуются.

# Лицензия
[BSD-2-Clause © 2025 Сергей Леонтьев (leo@sai.msu.ru).](LICENSE)
