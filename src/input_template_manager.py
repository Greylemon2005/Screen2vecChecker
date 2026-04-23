from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Dict, List, Tuple


REQUIRED_FIELDS = [
    "page_name",
    "goal",
    "components",
    "flow",
    "feedback",
    "layout",
    "issues",
]


@dataclass
class UIDescription:
    page_name: str
    goal: str
    components: str
    flow: str
    feedback: str
    layout: str
    issues: str

    def to_dict(self) -> Dict[str, str]:
        return asdict(self)


def validate_description(data: Dict[str, str]) -> Tuple[bool, List[str]]:
    missing = []
    for field in REQUIRED_FIELDS:
        if field not in data or not str(data[field]).strip():
            missing.append(field)
    return len(missing) == 0, missing


def build_login_page_sample() -> UIDescription:
    return UIDescription(
        page_name="登录页",
        goal="帮助用户快速登录个人账户",
        components="手机号输入框、密码输入框、登录按钮、忘记密码链接",
        flow="用户输入手机号和密码后点击登录按钮",
        feedback="点击登录后页面无加载提示，约2秒后直接跳转",
        layout="登录按钮颜色与页面主色不一致，输入框标签样式不同",
        issues="密码输入错误时只提示“登录失败”，没有说明原因"
    )


def build_form_page_sample() -> UIDescription:
    return UIDescription(
        page_name="报名表单页",
        goal="帮助用户填写并提交报名信息",
        components="姓名输入框、学号输入框、电话输入框、提交按钮",
        flow="用户填写信息后点击提交按钮完成报名",
        feedback="点击提交后没有即时校验提示，电话格式错误时整页刷新",
        layout="必填项没有明显标识，提交按钮与普通按钮样式一致",
        issues="错误信息出现在页面底部，不易被用户及时注意到"
    )


def build_search_page_sample() -> UIDescription:
    return UIDescription(
        page_name="搜索结果页",
        goal="帮助用户查找目标内容或商品",
        components="搜索框、筛选栏、结果列表",
        flow="用户输入关键词后查看搜索结果并筛选",
        feedback="没有搜索建议提示，也没有无结果提示说明",
        layout="页面信息过多，筛选项和结果同时大量出现，布局混乱",
        issues="用户需要记住多个筛选条件，没有帮助说明"
    )


def build_settings_page_sample() -> UIDescription:
    return UIDescription(
        page_name="设置页",
        goal="帮助用户修改通知和隐私设置",
        components="开关按钮、保存按钮、返回按钮",
        flow="用户调整设置后点击保存",
        feedback="点击保存后无成功提示，页面短暂停顿后返回上一页",
        layout="部分标签命名不统一，开关排列较密集",
        issues="没有取消按钮，用户无法撤销本次修改"
    )


def export_sprint1_samples() -> List[Dict[str, str]]:
    return [
        build_login_page_sample().to_dict(),
        build_form_page_sample().to_dict(),
    ]


def export_sprint2_samples() -> List[Dict[str, str]]:
    return [
        build_login_page_sample().to_dict(),
        build_form_page_sample().to_dict(),
        build_search_page_sample().to_dict(),
        build_settings_page_sample().to_dict(),
    ]


def main() -> None:
    print("=== Sprint 1 样例 ===")
    for idx, sample in enumerate(export_sprint1_samples(), start=1):
        ok, missing = validate_description(sample)
        print(f"样例 {idx} 完整性: {ok}, 缺失字段: {missing}")

    print("\n=== Sprint 2 样例 ===")
    for idx, sample in enumerate(export_sprint2_samples(), start=1):
        ok, missing = validate_description(sample)
        print(f"样例 {idx} 完整性: {ok}, 缺失字段: {missing}")


if __name__ == "__main__":
    main()
