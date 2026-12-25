// vim:set sw=4 ts=8 et:
// SPDX-License-Identifier: BSD-2-Clause
// SPDX-FileCopyrightText: 2026 Serguei E. Leontiev (leo@sai.msu.ru)

// Prerequisite:
//   $ npm install marked
//   $ npm install @webc.site/math-marked
//
// Usage:
//   $ node math-marked.mjs -i Compatibility_Markdown.md -o preview-marked.html

import { marked } from "marked";
import mathMarked from "@webc.site/math-marked";

marked.use(mathMarked());

await import('marked/bin/marked');
