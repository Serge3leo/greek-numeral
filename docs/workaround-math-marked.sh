#!
# vim:set sw=4 ts=8:
# SPDX-License-Identifier: BSD-2-Clause
# SPDX-FileCopyrightText: 2026 Serguei E. Leontiev (leo@sai.msu.ru)

# See https://github.com/markedjs/marked/issues/4539#issue-7260024998
# and https://github.com/markedjs/marked/issues/4538#issue-7259960929

set -e

b=`basename "$1"`

( printf "<html><head><meta http-equiv='Content-Type' content='text/html; charset=utf-8'/><title>$*</title></head><body>\n" ; \
  sed '/\$\$.*mathstrut.*\$\$/s//`Skip as workaround: &`/' "$@" \
    | sed '/\$\$.*vphantom.*\$\$/s//`Skip as workaround: &`/'  \
    | node math-marked.mjs ; \
  printf "\n</body></html>\n" ) > "preview-${b}.html"
