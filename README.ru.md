**Переводы:** [English](README.md) | [Русский](README.ru.md)

# Преобразование стандартных арабских чисел в греческие (или наоборот)

Выдаёт греческие числа в нескольких форматах: LaTeX, MathML
(для классической мириада нотации) или Unicode (для плоской
мириада нотации). Так же поддерживается нотация Диофанта для
чисел произвольного размера.

# Использование модуля greek_numeral
## Прямое преобразование
```
>>> import greek_numeral
>>> grc = greek_numeral.Encoder(191711)
>>> print(grc.classic())
\overset{\text{ιθ}}{\mathrm{Μ}}\overline{\text{͵αψια}}
>>> print(grc.classic("mathml"))
<math><mover><mn>&#924;</mn><mn>ιθ</mn><!--Μ--></mover>͵α︦ψ︦ι︦α</math>
>>> print(grc.classic("unicode"))
ιθΜ͵α︦ψ︦ι︦α

```

Вид LaTeX результата:
$\overset{\text{ιθ}}{\mathrm{Μ}}\overline{\text{͵αψια}}$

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
