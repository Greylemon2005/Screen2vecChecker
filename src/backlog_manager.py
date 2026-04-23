from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class BacklogItem:
    item_id: str
    title: str
    description: str
    business_value: int
    urgency: int
    dependency_risk: int
    story_points: int
    owner: str
    status: str = "todo"
    tags: List[str] = field(default_factory=list)

    def priority_score(self) -> int:
        return self.business_value * 4 + self.urgency * 3 + self.dependency_risk * 2 - self.story_points


class ProductBacklogManager:
    def __init__(self) -> None:
        self.items: Dict[str, BacklogItem] = {}

    def add_item(self, item: BacklogItem) -> None:
        self.items[item.item_id] = item

    def update_status(self, item_id: str, status: str) -> None:
        if item_id not in self.items:
            raise KeyError(f"未找到 Backlog 项目：{item_id}")
        self.items[item_id].status = status

    def sorted_backlog(self) -> List[BacklogItem]:
        return sorted(self.items.values(), key=lambda x: x.priority_score(), reverse=True)

    def sprint_candidates(self, capacity_points: int) -> List[BacklogItem]:
        selected: List[BacklogItem] = []
        used_points = 0
        for item in self.sorted_backlog():
            if item.status == "done":
                continue
            if used_points + item.story_points <= capacity_points:
                selected.append(item)
                used_points += item.story_points
        return selected

    def summary(self) -> Dict[str, int]:
        result = {"todo": 0, "doing": 0, "done": 0}
        for item in self.items.values():
            result[item.status] = result.get(item.status, 0) + 1
        return result

    def export_markdown(self) -> str:
        lines = [
            "# Sprint 2 Product Backlog",
            "",
            "| ID | 标题 | Owner | SP | Priority | Status |",
            "|---|---|---|---:|---:|---|",
        ]
        for item in self.sorted_backlog():
            lines.append(
                f"| {item.item_id} | {item.title} | {item.owner} | "
                f"{item.story_points} | {item.priority_score()} | {item.status} |"
            )
        return "\n".join(lines)


def build_default_backlog() -> ProductBacklogManager:
    manager = ProductBacklogManager()
    manager.add_item(BacklogItem("PB-01", "扩展启发式规则到 6 条", "在 Sprint 1 三条规则基础上补充三条规则，提升覆盖范围。", 5, 5, 4, 5, "孙渤轩", tags=["rule", "core"]))
    manager.add_item(BacklogItem("PB-02", "新增 4 条输入样例", "将输入样例从 2 条增加到 4 条，覆盖登录页、表单页、搜索页、设置页。", 5, 4, 3, 3, "张晨达", tags=["requirement", "acceptance"]))
    manager.add_item(BacklogItem("PB-03", "统一输出模板", "将输出统一为 problem、rule、severity、suggestion 四字段。", 5, 5, 5, 3, "王俊淇", tags=["tech", "core"]))
    manager.add_item(BacklogItem("PB-04", "整理评审展示页", "整理规则说明页、样例输出页和 Sprint 1/2 对比页。", 4, 4, 2, 3, "刘颜硕", tags=["presentation"]))
    manager.add_item(BacklogItem("PB-05", "流程记录与回顾整理", "整理 Daily Scrum 和 Sprint 回顾纪要。", 4, 4, 3, 2, "解开航", tags=["process"]))
    manager.add_item(BacklogItem("PB-06", "复杂视觉识别研究", "探索将视觉识别加入当前原型。", 2, 1, 5, 8, "王俊淇", tags=["future"]))
    return manager


def main() -> None:
    manager = build_default_backlog()
    print("=== Backlog 优先级排序 ===")
    for item in manager.sorted_backlog():
        print(f"{item.item_id} | {item.title} | owner={item.owner} | priority={item.priority_score()} | status={item.status}")

    print("\n=== Sprint 2 候选任务（容量 12 SP）===")
    for item in manager.sprint_candidates(capacity_points=12):
        print(f"{item.item_id} - {item.title} ({item.story_points} SP)")

    print("\n=== 导出 Markdown ===")
    print(manager.export_markdown())


if __name__ == "__main__":
    main()
