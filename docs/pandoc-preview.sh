#!
# vim:set sw=4 ts=8:
# SPDX-License-Identifier: BSD-2-Clause
# SPDX-FileCopyrightText: 2026 Serguei E. Leontiev (leo@sai.msu.ru)

set -e

PDF_ENGINE=${PDF_ENGINE:-lualatex}
MAINFONT=${MAINFONT:-Noto Sans}
MONOFONT=${MONOFONT:=Noto Sans Mono}

arg_dir=`dirname "$1"`
arg_fn=`basename "$1" .md`

pandoc --resource-path="$arg_dir" "$@" -o "${arg_dir}/preview-${arg_fn}.pdf" \
    --pdf-engine="$PDF_ENGINE" \
    --variable=mainfont="$MAINFONT" --variable=monofont="$MONOFONT"
