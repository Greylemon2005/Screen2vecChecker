import os
import sys

CURRENT_DIR = os.path.dirname(__file__)
SRC_DIR = os.path.abspath(os.path.join(CURRENT_DIR, "..", "src"))
if SRC_DIR not in sys.path:
    sys.path.insert(0, SRC_DIR)

from rule_test_reporter import batch_test_rules, export_presentation_summary

def main() -> None:
    report = batch_test_rules()
    print(export_presentation_summary(report))

if __name__ == "__main__":
    main()
