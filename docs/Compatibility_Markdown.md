# Check compatibility LaTeX & Unicode
```python
s = chk_latex("M")
print(s)
Math(s)
```
$$\overset{\text{͵ϡ͵ϟ͵θϡϟθ}}{\mathrm{M}}\overline{\text{͵αθϡϟθ}}$$
```python
s = chk_latex("M", pre=r"\mathstrut")
print(s)
Math(s)
```
$$\overset{\text{͵ϡ͵ϟ͵θϡϟθ}}{\mathrm{M}}\overline{\mathstrut\text{͵αθϡϟθ}}$$
```python
s = chk_latex("M", pre=r"\vphantom{(}")
print(s)
Math(s)
```
$$\overset{\text{͵ϡ͵ϟ͵θϡϟθ}}{\mathrm{M}}\overline{\vphantom{(}\text{͵αθϡϟθ}}$$
```python
s = chk_latex("M", post="^{{}^{{}^{}}}")
print(s)
Math(s)
```
$$\overset{\text{͵ϡ͵ϟ͵θϡϟθ}}{\mathrm{M}}\overline{\text{͵αθϡϟθ}^{{}^{{}^{}}}}$$
```python
s = chk_latex(myriad)
print(f"{unicodedata.name(myriad)=}")
print(s)
Math(s)
```
$$\overset{\text{͵ϡ͵ϟ͵θϡϟθ}}{\mathrm{Μ}}\overline{\text{͵αθϡϟθ}}$$
```python
chk_unicode(combining_overline)
```

͵ϡ͵ϟ͵θϡϟθΜ͵α̅θ̅ϡ̅ϟ̅θ̅

```python
chk_unicode(conjoining_overline)
```

͵ϡ͵ϟ͵θϡϟθΜ͵α︥θ︦ϡ︦ϟ︦θ︤

End of markdown.
