"""Scripted demo runner: python demo/run_demo.py

Replays the bundled demo conversation from demo/conversation.txt
through the chatbot and prints the full exchange. Nothing is written
to disk by this script: to record the transcript, run:
    python -m lucid_dreaming --record-demo
or redirect the output:
    python demo/run_demo.py > demo/transcript.md
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from lucid_dreaming.demo import main  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(main())
