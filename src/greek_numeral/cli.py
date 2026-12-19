# vim:set sw=4 ts=8 et:
# SPDX-License-Identifier: BSD-2-Clause
# SPDX-FileCopyrightText: 2026 Serguei E. Leontiev (leo@sai.msu.ru)
#
"""TODO:XXX"""

import argparse
import importlib.metadata

from greek_numeral import *


def main() -> None:
    """greek-numeral CLI"""
    args = parse_arguments()
    dispatch(args)


def parse_arguments():
    version = importlib.metadata.version("greek-numeral")  # TODO
    parser = argparse.ArgumentParser(
        description="Converting standard Arabic numerals to Greek numerals"
        " (or vice versa)"
    )
    parser.add_argument("--version", action="version", version=version)
    parser.add_argument("numeral", help="Number to convert")
    parser.add_argument(
        "-n",
        "--notation",
        default="myriad",
        choices=["myriad", "diophantus"],
        help="Numeral notation",
    )
    parser.add_argument(
        "-f",
        "--fmt",
        default="unicode",
        choices=["latex", "mathml", "unicode"],
        help="Output format",
    )
    parser.add_argument(
        "-U", "--uppercase", action="store_true", help="Uppercase output"
    )
    parser.add_argument(
        "-i",
        "--implicit",
        action="store_true",
        help="Implicit number ending (for tables or formulas)",
    )
    parser.add_argument(
        "-m", "--modern", action="store_true", help="Modern numeral notation"
    )
    parser.add_argument(
        "-u", "--use", help="Choice Greek digits variants (Unicode symbols)"
    )
    parser.add_argument(
        "-d",
        "--decoder",
        action="store_true",
        help="The reverse conversion, from Greek to Arabic numerals.",
    )
    return parser.parse_args()


def dispatch(args):
    if not args.decoder:
        kwargs = {
            "fmt": args.fmt,
            "implicit": args.implicit,
            "modern": args.modern,
            "uppercase": args.uppercase,
        }
        if args.notation == "myriad":
            print(GreekEncoder(int(args.numeral), use=args.use).myriad(**kwargs))
        elif args.notation == "simple":
            print(GreekEncoder(int(args.numeral), use=args.use).simple(**kwargs))
        else:
            print(GreekEncoder(int(args.numeral), use=args.use).diophantus(**kwargs))
    else:
        print(GreekDecoder(args.numeral).value)
