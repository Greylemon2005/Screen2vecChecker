import os
import sys

CURRENT_DIR = os.path.dirname(__file__)
SRC_DIR = os.path.abspath(os.path.join(CURRENT_DIR, "..", "src"))
if SRC_DIR not in sys.path:
    sys.path.insert(0, SRC_DIR)

from backlog_manager import build_default_backlog

def main() -> None:
    manager = build_default_backlog()
    print(manager.export_markdown())

if __name__ == "__main__":
    main()
