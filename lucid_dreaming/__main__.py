"""Command-line entry point: python -m lucid_dreaming

Default: the interactive chatbot loop. Flags:
  --dream          print one dream scenario and exit
  --nested         print one nested dream-within-a-dream and exit
  --name NAME      the dreamer's name (otherwise asked at startup)
  --seed N         reproduce the same scenario(s) with this seed
  --demo           replay the bundled demo conversation and print it
  --record-demo    write the demo transcript to demo/transcript.md
"""

import argparse
import sys

from .chatbot import run_chat
from .generator import generate_nested_scenario, generate_scenario
from . import __version__


def build_parser():
    parser = argparse.ArgumentParser(
        prog="lucid-dreaming-chatbot",
        description="A local chatbot that teaches lucid dreaming and "
        "deals random dream scenarios. No account, no cloud, no data "
        "leaves your machine.",
    )
    parser.add_argument("--version", action="version",
                        version=f"%(prog)s {__version__}")
    parser.add_argument("--dream", action="store_true",
                        help="print one dream scenario and exit")
    parser.add_argument("--nested", action="store_true",
                        help="print one nested dream within a dream and exit")
    parser.add_argument("--name", default=None,
                        help="the dreamer's name")
    parser.add_argument("--seed", type=int, default=None,
                        help="seed reproducing the same scenario(s)")
    parser.add_argument("--demo", action="store_true",
                        help="replay the bundled demo conversation")
    parser.add_argument("--record-demo", action="store_true",
                        help="write the demo transcript to demo/transcript.md")
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    if args.demo or args.record_demo:
        from .demo import main as demo_main
        return demo_main(record=args.record_demo)
    name = args.name or "Dreamer"
    if args.dream:
        print(generate_scenario(name, seed=args.seed))
        return 0
    if args.nested:
        for line in generate_nested_scenario(name, seed=args.seed):
            print(line)
        return 0
    return run_chat(sys.stdin, sys.stdout, name=args.name, seed=args.seed)


if __name__ == "__main__":
    raise SystemExit(main())
