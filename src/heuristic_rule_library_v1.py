from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List


@dataclass
class RuleCheckItem:
    rule_name: str
    rule_description: str
    signals: List[str]
    common_problem: str
    suggestion_template: str
    severity: str = "medium"


def build_sprint1_rule_check_items() -> List[RuleCheckItem]:
    return [
        RuleCheckItem(
            rule_name="系统状态可见性",
            rule_description="用户操作后，系统应及时反馈当前状态。",
            signals=["无提示", "无反馈", "停顿后跳转", "没有即时校验提示"],
            common_problem="用户完成操作后无法判断系统是否正在处理或是否已经成功。",
            suggestion_template="建议补充进度提示、加载动画或成功/失败反馈。",
            severity="high",
        ),
        RuleCheckItem(
            rule_name="一致性与标准",
            rule_description="页面中视觉样式、命名方式和交互模式应保持一致。",
            signals=["颜色不一致", "标签样式不同", "按钮样式不同", "命名不统一"],
            common_problem="同类元素表现不统一，用户难以形成稳定预期。",
            suggestion_template="建议统一按钮、标签和输入框的视觉与命名规范。",
            severity="medium",
        ),
        RuleCheckItem(
            rule_name="错误预防",
            rule_description="系统应在出错前尽量帮助用户避免错误。",
            signals=["登录失败", "没有说明原因", "格式错误", "整页刷新", "无校验"],
            common_problem="用户出错后只能被动接受失败结果，缺少前置防错提示。",
            suggestion_template="建议增加前置校验、字段约束和更明确的错误原因提示。",
            severity="high",
        ),
    ]


def build_sprint2_rule_check_items() -> List[RuleCheckItem]:
    base = build_sprint1_rule_check_items()
    extra = [
        RuleCheckItem(
            rule_name="用户控制与自由",
            rule_description="用户应能方便地返回、撤销或退出当前流程。",
            signals=["无法返回", "无法撤销", "没有取消按钮", "无法退出"],
            common_problem="用户在误操作后缺少返回和撤销机制，控制感不足。",
            suggestion_template="建议提供返回、取消或撤销操作，增强用户控制感。",
            severity="medium",
        ),
        RuleCheckItem(
            rule_name="识别而非记忆",
            rule_description="系统应尽量减少用户记忆负担。",
            signals=["需要记住", "无提示说明", "必须自行回忆", "缺少帮助文字"],
            common_problem="用户被迫记忆多余信息，增加认知负担。",
            suggestion_template="建议补充提示文本、默认值或上下文说明，减少用户记忆负担。",
            severity="medium",
        ),
        RuleCheckItem(
            rule_name="美观与简约设计",
            rule_description="界面应避免信息过载和布局混乱。",
            signals=["信息过多", "布局混乱", "页面拥挤", "元素过密"],
            common_problem="页面信息密度过高，用户难以快速聚焦重点内容。",
            suggestion_template="建议精简信息层级，优化布局与视觉焦点，提升可读性。",
            severity="low",
        ),
    ]
    return base + extra


def match_rule_items(text: str, sprint_version: int = 2) -> List[Dict[str, str]]:
    items = build_sprint2_rule_check_items() if sprint_version >= 2 else build_sprint1_rule_check_items()
    matched = []
    for item in items:
        hit_signals = [signal for signal in item.signals if signal in text]
        if hit_signals:
            matched.append({
                "rule_name": item.rule_name,
                "hit_signals": "、".join(hit_signals),
                "common_problem": item.common_problem,
                "suggestion_template": item.suggestion_template,
                "severity": item.severity,
            })
    return matched


def main() -> None:
    sample_text = (
        "登录页中，点击登录后页面无提示，约2秒后直接跳转。"
        "登录按钮颜色不一致，输入框标签样式不同。"
        "密码错误时仅显示登录失败，没有说明原因。"
    )
    print("=== Sprint 1 规则命中结果 ===")
    for item in match_rule_items(sample_text, sprint_version=1):
        print(item)

    print("\n=== Sprint 2 规则命中结果 ===")
    for item in match_rule_items(sample_text, sprint_version=2):
        print(item)


if __name__ == "__main__":
    main()
