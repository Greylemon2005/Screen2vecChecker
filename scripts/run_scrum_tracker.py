import os
import sys

CURRENT_DIR = os.path.dirname(__file__)
SRC_DIR = os.path.abspath(os.path.join(CURRENT_DIR, "..", "src"))
if SRC_DIR not in sys.path:
    sys.path.insert(0, SRC_DIR)

from scrum_tracker import build_default_tracker

def main() -> None:
    tracker = build_default_tracker()
    print(tracker.generate_daily_markdown())
    print()
    print(tracker.generate_retro_markdown())

if __name__ == "__main__":
    main()
