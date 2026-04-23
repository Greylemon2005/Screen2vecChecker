from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List
from collections import Counter


@dataclass
class DailyUpdate:
    member: str
    yesterday: str
    today: str
    blocker: str


@dataclass
class DailyScrumRecord:
    date: str
    updates: List[DailyUpdate] = field(default_factory=list)

    def blockers(self) -> List[str]:
        return [u.blocker for u in self.updates if u.blocker and u.blocker.strip() != "无"]


class ScrumTracker:
    def __init__(self) -> None:
        self.records: List[DailyScrumRecord] = []
        self.retro_actions: List[str] = []

    def add_record(self, record: DailyScrumRecord) -> None:
        self.records.append(record)

    def add_retro_action(self, action: str) -> None:
        self.retro_actions.append(action)

    def unresolved_blockers(self) -> Dict[str, int]:
        counter = Counter()
        for record in self.records:
            for blocker in record.blockers():
                counter[blocker] += 1
        return dict(counter)

    def member_progress(self, member: str) -> List[Dict[str, str]]:
        result = []
        for record in self.records:
            for update in record.updates:
                if update.member == member:
                    result.append({
                        "date": record.date,
                        "yesterday": update.yesterday,
                        "today": update.today,
                        "blocker": update.blocker,
                    })
        return result

    def generate_daily_markdown(self) -> str:
        lines = ["# Daily Scrum 记录", ""]
        for record in self.records:
            lines.append(f"## 日期：{record.date}")
            for u in record.updates:
                lines.append(f"- **成员：{u.member}**")
                lines.append(f"  - 昨天完成：{u.yesterday}")
                lines.append(f"  - 今天计划：{u.today}")
                lines.append(f"  - 阻碍：{u.blocker}")
            lines.append("")
        return "\n".join(lines)

    def generate_retro_markdown(self) -> str:
        lines = ["# Sprint 2 回顾纪要", "", "## 共性阻碍"]
        blockers = self.unresolved_blockers()
        if not blockers:
            lines.append("- 无明显共性阻碍")
        else:
            for blocker, count in blockers.items():
                lines.append(f"- {blocker}（出现 {count} 次）")
        lines.extend(["", "## 改进行动项"])
        if not self.retro_actions:
            lines.append("- 暂无")
        else:
            for action in self.retro_actions:
                lines.append(f"- {action}")
        return "\n".join(lines)


def build_default_tracker() -> ScrumTracker:
    tracker = ScrumTracker()
    tracker.add_record(DailyScrumRecord("Day 1", updates=[
        DailyUpdate("刘颜硕", "完成 Backlog 更新", "整理展示页结构", "无"),
        DailyUpdate("解开航", "主持 Sprint 计划会", "汇总 Day 1 记录", "无"),
        DailyUpdate("王俊淇", "扩展分析引擎", "统一 severity 字段", "多规则排序还不稳定"),
        DailyUpdate("张晨达", "补充搜索页样例", "完善设置页输入描述", "部分样例字段不统一"),
        DailyUpdate("孙渤轩", "新增 3 条规则", "更新规则说明页", "建议文本略重复"),
    ]))
    tracker.add_record(DailyScrumRecord("Day 2", updates=[
        DailyUpdate("刘颜硕", "完成 Sprint 2 PPT 大纲", "核对最终展示逻辑", "无"),
        DailyUpdate("解开航", "整理阻碍项", "主持 Day 2 早会", "无"),
        DailyUpdate("王俊淇", "修复多规则排序", "联调样例输出", "设置页命中规则偏少"),
        DailyUpdate("张晨达", "完善设置页样例", "对照验收标准检查输出", "输出字段命名需统一"),
        DailyUpdate("孙渤轩", "完成规则信号映射更新", "批量测试 4 条样例", "无"),
    ]))
    tracker.add_record(DailyScrumRecord("Day 3", updates=[
        DailyUpdate("刘颜硕", "完成展示页整合", "准备评审发言", "无"),
        DailyUpdate("解开航", "整理回顾纪要", "主持评审与回顾", "无"),
        DailyUpdate("王俊淇", "完成最终脚本合并", "输出结果存档", "无"),
        DailyUpdate("张晨达", "完成最终验收检查", "协助评审展示", "无"),
        DailyUpdate("孙渤轩", "完成结果截图和规则说明页", "协助展示", "无"),
    ]))
    tracker.add_retro_action("下一轮在 Sprint 开始前固定输入模板字段，减少中途改动。")
    tracker.add_retro_action("规则扩展后先做小规模联调，再做全量测试。")
    tracker.add_retro_action("Daily Scrum 记录继续保留，并提前暴露格式不一致问题。")
    return tracker


def main() -> None:
    tracker = build_default_tracker()
    print("=== 所有共性阻碍 ===")
    print(tracker.unresolved_blockers())
    print("\n=== Daily Scrum Markdown ===")
    print(tracker.generate_daily_markdown())
    print("\n=== Retro Markdown ===")
    print(tracker.generate_retro_markdown())


if __name__ == "__main__":
    main()
