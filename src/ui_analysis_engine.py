from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Any

from heuristic_rule_library_v1 import (
    build_sprint1_rule_check_items,
    build_sprint2_rule_check_items,
)


@dataclass
class AnalysisResult:
    problem: str
    rule: str
    severity: str
    suggestion: str


def merge_ui_text(ui_case: Dict[str, Any]) -> str:
    fields = [
        ui_case.get("page_name", ""),
        ui_case.get("goal", ""),
        ui_case.get("components", ""),
        ui_case.get("flow", ""),
        ui_case.get("feedback", ""),
        ui_case.get("layout", ""),
        ui_case.get("issues", ""),
    ]
    return " ".join(str(x) for x in fields if x).strip()


def analyze_ui_description(ui_case: Dict[str, Any], sprint_version: int = 2) -> List[Dict[str, str]]:
    text = merge_ui_text(ui_case)
    rules = build_sprint2_rule_check_items() if sprint_version >= 2 else build_sprint1_rule_check_items()
    results: List[Dict[str, str]] = []

    for rule in rules:
        evidence = [kw for kw in rule.signals if kw in text]
        if evidence:
            result = {
                "problem": f"界面描述中命中了关键词：{', '.join(evidence)}，说明该页面可能存在与“{rule.rule_name}”相关的问题。",
                "rule": rule.rule_name,
                "suggestion": rule.suggestion_template,
            }
            if sprint_version >= 2:
                result["severity"] = rule.severity
            results.append(result)

    if not results:
        default_result = {
            "problem": "当前样例未明显命中已定义规则关键词，暂未检测到典型问题。",
            "rule": "未命中规则",
            "suggestion": "建议补充更多界面反馈、布局或错误处理细节，再进行分析。"
        }
        if sprint_version >= 2:
            default_result["severity"] = "low"
        results.append(default_result)

    return results


def pretty_print_results(results: List[Dict[str, str]]) -> str:
    lines = []
    for i, item in enumerate(results, start=1):
        lines.append(f"问题 {i}:")
        for key, value in item.items():
            lines.append(f"  {key}: {value}")
        lines.append("")
    return "\n".join(lines)


def main() -> None:
    demo_case = {
        "page_name": "设置页",
        "goal": "用户修改通知和隐私设置",
        "components": "开关按钮、保存按钮、返回按钮",
        "flow": "用户调整设置后点击保存",
        "feedback": "点击保存后无成功提示，页面短暂停顿后返回上一页",
        "layout": "部分标签命名不统一，开关排列较密集",
        "issues": "没有取消按钮，用户无法撤销本次修改"
    }

    print("=== Sprint 1 输出 ===")
    print(pretty_print_results(analyze_ui_description(demo_case, sprint_version=1)))

    print("\n=== Sprint 2 输出 ===")
    print(pretty_print_results(analyze_ui_description(demo_case, sprint_version=2)))


if __name__ == "__main__":
    main()
