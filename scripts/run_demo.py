import os
import sys

CURRENT_DIR = os.path.dirname(__file__)
SRC_DIR = os.path.abspath(os.path.join(CURRENT_DIR, "..", "src"))
if SRC_DIR not in sys.path:
    sys.path.insert(0, SRC_DIR)

from input_template_manager import export_sprint2_samples
from ui_analysis_engine import analyze_ui_description, pretty_print_results

def main() -> None:
    samples = export_sprint2_samples()
    for idx, sample in enumerate(samples, start=1):
        print(f"=== 样例 {idx}: {sample['page_name']} ===")
        results = analyze_ui_description(sample, sprint_version=2)
        print(pretty_print_results(results))

if __name__ == "__main__":
    main()
