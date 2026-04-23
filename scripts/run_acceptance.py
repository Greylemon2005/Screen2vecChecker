import os
import sys

CURRENT_DIR = os.path.dirname(__file__)
SRC_DIR = os.path.abspath(os.path.join(CURRENT_DIR, "..", "src"))
if SRC_DIR not in sys.path:
    sys.path.insert(0, SRC_DIR)

from acceptance_validator import run_acceptance_suite, render_acceptance_report

def main() -> None:
    report = run_acceptance_suite()
    print(render_acceptance_report(report))

if __name__ == "__main__":
    main()
