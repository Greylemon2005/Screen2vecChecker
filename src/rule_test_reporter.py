from __future__ import annotations

from collections import Counter
from typing import Dict, List, Any

from ui_analysis_engine import analyze_ui_description
from input_template_manager import export_sprint2_samples


def batch_test_rules() -> List[Dict[str, Any]]:
    report: List[Dict[str, Any]] = []
    samples = export_sprint2_samples()

    for idx, sample in enumerate(samples, start=1):
        results = analyze_ui_description(sample, sprint_version=2)
        report.append({
            "case_id": f"CASE-{idx}",
            "page_name": sample["page_name"],
            "detected_rules": [r["rule"] for r in results],
            "results": results,
        })
    return report


def rule_coverage_statistics(test_report: List[Dict[str, Any]]) -> Dict[str, int]:
    counter = Counter()
    for item in test_report:
        for rule_name in item["detected_rules"]:
            counter[rule_name] += 1
    return dict(counter)


def severity_statistics(test_report: List[Dict[str, Any]]) -> Dict[str, int]:
    counter = Counter()
    for item in test_report:
        for result in item["results"]:
            counter[result.get("severity", "unknown")] += 1
    return dict(counter)


def simplify_result_for_ppt(result: Dict[str, str]) -> str:
    return (
        f"问题：{result['problem']}\n"
        f"规则：{result['rule']}\n"
        f"严重程度：{result.get('severity', 'N/A')}\n"
        f"建议：{result['suggestion']}"
    )


def export_presentation_summary(test_report: List[Dict[str, Any]]) -> str:
    lines = ["# Sprint 2 展示摘要", "", "## 样例测试概况"]
    for item in test_report:
        lines.append(f"### {item['case_id']} - {item['page_name']}")
        lines.append(f"- 实际命中：{', '.join(item['detected_rules'])}")
        lines.append("- 展示结果：")
        for idx, result in enumerate(item["results"], start=1):
            lines.append(f"  - 结果 {idx}")
            lines.append("```text")
            lines.append(simplify_result_for_ppt(result))
            lines.append("```")
        lines.append("")
    lines.append("## 规则覆盖统计")
    for rule_name, count in rule_coverage_statistics(test_report).items():
        lines.append(f"- {rule_name}：命中 {count} 次")
    lines.append("")
    lines.append("## 严重程度统计")
    for severity, count in severity_statistics(test_report).items():
        lines.append(f"- {severity}：{count} 条")
    return "\n".join(lines)


def find_repeated_suggestions(test_report: List[Dict[str, Any]]) -> Dict[str, int]:
    counter = Counter()
    for item in test_report:
        for result in item["results"]:
            counter[result["suggestion"]] += 1
    return {k: v for k, v in counter.items() if v > 1}


def main() -> None:
    report = batch_test_rules()
    print("=== 规则覆盖统计 ===")
    print(rule_coverage_statistics(report))
    print("\n=== 严重程度统计 ===")
    print(severity_statistics(report))
    print("\n=== 重复建议检查 ===")
    print(find_repeated_suggestions(report))
    print("\n=== 展示摘要 ===")
    print(export_presentation_summary(report))


if __name__ == "__main__":
    main()
