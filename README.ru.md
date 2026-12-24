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
>>> print(greek_numeral.Encoder().cvt(191711))
\overset{\text{ιθ}}{\mathrm{M}}\overline{\text{͵αψια}^{{}^{{}^{}}}}
>>> print(greek_numeral.Encoder("mathml").cvt(191711))
<math><mover><mn>&#924;</mn><mn><mn>ιθ</mn></mn><!--Μ--></mover><mover accent='false'><mn>͵αψια</mn><mo>&macr;</mo></mover></math>
>>> print(greek_numeral.Encoder("unicode").cvt(191711))
ιθΜ͵α︥ψ︦ι︦α︤

```

Вид LaTeX результата:
$\overset{\text{ιθ}}{\mathrm{M}}\overline{\text{͵αψια}^{{}^{{}^{}}}}$

## Обратное преобразование
```
>>> print(greek_numeral.Decoder().cvt("μβ"))
42

```

# Использование командной строки
## Прямое преобразование
```
$ greek-numeral 191711
ιθΜ͵α︥ψ︦ι︦α︤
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
