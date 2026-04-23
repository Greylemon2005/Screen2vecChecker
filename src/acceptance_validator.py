from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Tuple, Any

from input_template_manager import export_sprint2_samples, REQUIRED_FIELDS
from ui_analysis_engine import analyze_ui_description


REQUIRED_OUTPUT_FIELDS = ["problem", "rule", "severity", "suggestion"]


@dataclass
class SampleCase:
    case_id: str
    expected_rules: List[str]
    data: Dict[str, str]


def build_sample_cases() -> List[SampleCase]:
    raw_samples = export_sprint2_samples()
    expected_rules = [
        ["系统状态可见性", "一致性与标准", "错误预防"],
        ["错误预防", "一致性与标准"],
        ["识别而非记忆", "美观与简约设计"],
        ["系统状态可见性", "用户控制与自由"],
    ]
    result = []
    for idx, sample in enumerate(raw_samples, start=1):
        result.append(SampleCase(
            case_id=f"CASE-{idx}",
            expected_rules=expected_rules[idx - 1],
            data=sample
        ))
    return result


def validate_input_case(case: Dict[str, Any]) -> Tuple[bool, List[str]]:
    missing = [field for field in REQUIRED_FIELDS if not case.get(field)]
    return len(missing) == 0, missing


def validate_output_item(item: Dict[str, Any]) -> Tuple[bool, List[str]]:
    missing = [field for field in REQUIRED_OUTPUT_FIELDS if not item.get(field)]
    return len(missing) == 0, missing


def check_expected_rules(expected_rules: List[str], results: List[Dict[str, str]]) -> Dict[str, Any]:
    detected = {item["rule"] for item in results}
    hit = [rule for rule in expected_rules if rule in detected]
    missed = [rule for rule in expected_rules if rule not in detected]
    return {
        "expected": expected_rules,
        "detected": sorted(detected),
        "hit": hit,
        "missed": missed,
        "pass": len(hit) >= 1
    }


def run_acceptance_suite() -> List[Dict[str, Any]]:
    suite_report = []
    for sample in build_sample_cases():
        input_ok, missing_input = validate_input_case(sample.data)
        results = analyze_ui_description(sample.data, sprint_version=2)
        outputs_ok = all(validate_output_item(item)[0] for item in results)
        expected_check = check_expected_rules(sample.expected_rules, results)

        suite_report.append({
            "case_id": sample.case_id,
            "input_ok": input_ok,
            "missing_input": missing_input,
            "outputs_ok": outputs_ok,
            "expected_check": expected_check,
            "result_count": len(results),
        })
    return suite_report


def render_acceptance_report(report: List[Dict[str, Any]]) -> str:
    lines = ["# Sprint 2 验收检查报告", ""]
    for item in report:
        lines.append(f"## {item['case_id']}")
        lines.append(f"- 输入完整：{item['input_ok']}")
        lines.append(f"- 缺失字段：{item['missing_input']}")
        lines.append(f"- 输出格式完整：{item['outputs_ok']}")
        lines.append(f"- 结果数量：{item['result_count']}")
        lines.append(f"- 命中预期规则：{item['expected_check']['hit']}")
        lines.append(f"- 未命中预期规则：{item['expected_check']['missed']}")
        lines.append(f"- 通过情况：{item['expected_check']['pass']}")
        lines.append("")
    return "\n".join(lines)


def main() -> None:
    report = run_acceptance_suite()
    print(render_acceptance_report(report))


if __name__ == "__main__":
    main()
