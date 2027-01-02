#!
# vim:set sw=4 ts=8 fileencoding=utf8::Кодировка:UTF-8[АБЁЪЯабёъя]
# SPDX-License-Identifier: BSD-2-Clause
# SPDX-FileCopyrightText: 2027 Сергей Леонтьев (leo@sai.msu.ru)

set -e

script_dir=`dirname "$0"`
IPYNBS=${IPYNBS:-${script_dir}/[CG]*.ipynb}
PUBLIC_DIR=${PUBLIC_DIR:-${script_dir}/../public}

mkdir -p "$PUBLIC_DIR"
jupyter nbconvert --execute --to html --output-dir "$PUBLIC_DIR" $IPYNBS
sed -i.bak 's/\(href="Greek_numeral[^>]*[.]\)ipynb">/\1html">/g' "$PUBLIC_DIR"/*.html
python "$script_dir"/public_make_index.py "$PUBLIC_DIR"
