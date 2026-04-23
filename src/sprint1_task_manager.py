from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class SprintTask:
    task_id: str
    title: str
    owner: str
    estimate_hours: int
    depends_on: List[str] = field(default_factory=list)
    status: str = "todo"
    deliverable: str = ""


class SprintTaskManager:
    def __init__(self) -> None:
        self.tasks: Dict[str, SprintTask] = {}

    def add_task(self, task: SprintTask) -> None:
        self.tasks[task.task_id] = task

    def update_status(self, task_id: str, status: str) -> None:
        if task_id not in self.tasks:
            raise KeyError(f"任务不存在: {task_id}")
        self.tasks[task_id].status = status

    def ready_tasks(self) -> List[SprintTask]:
        result = []
        for task in self.tasks.values():
            if task.status != "todo":
                continue
            if all(self.tasks[dep].status == "done" for dep in task.depends_on):
                result.append(task)
        return result

    def summary_by_status(self) -> Dict[str, int]:
        result = {"todo": 0, "doing": 0, "done": 0}
        for task in self.tasks.values():
            result[task.status] = result.get(task.status, 0) + 1
        return result

    def export_markdown(self) -> str:
        lines = [
            "# Sprint 1 任务表",
            "",
            "| 任务ID | 任务名称 | 负责人 | 工时估计 | 依赖 | 状态 | 交付物 |",
            "|---|---|---|---:|---|---|---|",
        ]
        for task in self.tasks.values():
            dep_text = "、".join(task.depends_on) if task.depends_on else "无"
            lines.append(
                f"| {task.task_id} | {task.title} | {task.owner} | {task.estimate_hours} | "
                f"{dep_text} | {task.status} | {task.deliverable} |"
            )
        return "\n".join(lines)


def build_sprint1_tasks() -> SprintTaskManager:
    manager = SprintTaskManager()
    manager.add_task(SprintTask("T1", "定义输入模板与样例结构", "张晨达", 4, deliverable="输入模板文档 + 2条输入样例"))
    manager.add_task(SprintTask("T2", "整理3条启发式规则", "孙渤轩", 5, depends_on=["T1"], deliverable="规则库v1 + 规则映射表"))
    manager.add_task(SprintTask("T3", "设计分析流程并实现最小Demo", "王俊淇", 8, depends_on=["T1", "T2"], deliverable="分析脚本v1 + 输出样例"))
    manager.add_task(SprintTask("T4", "完成样例测试和展示整理", "解开航", 4, depends_on=["T3"], deliverable="测试记录 + 展示页素材"))
    manager.add_task(SprintTask("T5", "整合文档并组织评审", "刘颜硕", 4, depends_on=["T4"], deliverable="Sprint 1 汇报材料"))
    return manager


def main() -> None:
    manager = build_sprint1_tasks()
    print("=== 当前可开始的任务 ===")
    for task in manager.ready_tasks():
        print(task.task_id, task.title, task.owner)

    manager.update_status("T1", "done")
    manager.update_status("T2", "done")
    manager.update_status("T3", "doing")

    print("\n=== 状态统计 ===")
    print(manager.summary_by_status())

    print("\n=== Sprint 1 任务表 ===")
    print(manager.export_markdown())


if __name__ == "__main__":
    main()
