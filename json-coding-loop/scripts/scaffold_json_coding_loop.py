from __future__ import annotations

import argparse
import json
from pathlib import Path
from textwrap import dedent


README_MD = dedent(
    """\
    # Coding Loop Workflow Prototype

    This folder contains a local workflow prototype for:

    - JSON-managed tasks
    - three logical agents
    - loop-based scheduling
    - later integration with Codex / Claude CLI commands

    ## Quick start

    Run one scheduling pass:

    ```powershell
    python .\\workflow_runner.py --config .\\sample_config.json --tasks .\\sample_tasks.json --once
    ```

    Run in loop mode:

    ```powershell
    python .\\workflow_runner.py --config .\\sample_config.json --tasks .\\sample_tasks.json --watch
    ```
    """
)


README_ZH = dedent(
    """\
    # coding-loop 工作流原型

    这个目录用于演示：

    - JSON 管理任务
    - planner / builder / reviewer 三角色分工
    - 循环调度推进任务状态
    - 后续可接入真实 CLI

    ## 快速开始

    单次调度：

    ```powershell
    python .\\workflow_runner.py --config .\\sample_config.json --tasks .\\sample_tasks.json --once
    ```

    持续循环：

    ```powershell
    python .\\workflow_runner.py --config .\\sample_config.json --tasks .\\sample_tasks.json --watch
    ```
    """
)


WORKFLOW_MODEL_PY = dedent(
    """\
    from __future__ import annotations

    from dataclasses import dataclass
    from datetime import datetime
    from typing import Dict, List, Optional


    STATUS_TODO = "todo"
    STATUS_PLANNED = "planned"
    STATUS_IMPLEMENTED = "implemented"
    STATUS_NEEDS_CHANGES = "needs_changes"
    STATUS_DONE = "done"

    ROLE_PLANNER = "planner"
    ROLE_BUILDER = "builder"
    ROLE_REVIEWER = "reviewer"

    ALL_ROLES = (ROLE_PLANNER, ROLE_BUILDER, ROLE_REVIEWER)
    ACTIVE_STATUSES = (
        STATUS_TODO,
        STATUS_PLANNED,
        STATUS_IMPLEMENTED,
        STATUS_NEEDS_CHANGES,
    )


    @dataclass
    class DispatchDecision:
        role: str
        next_status_on_success: str
        next_status_on_reject: Optional[str]


    def utc_now() -> str:
        return datetime.utcnow().replace(microsecond=0).isoformat() + "Z"


    def ensure_task_shape(task: Dict) -> Dict:
        task.setdefault("summary", "")
        task.setdefault("history", [])
        task.setdefault("attempts", {})
        for role in ALL_ROLES:
            task["attempts"].setdefault(role, 0)
        return task


    def normalize_tasks(tasks: List[Dict]) -> List[Dict]:
        return [ensure_task_shape(task) for task in tasks]


    def is_finished(task: Dict) -> bool:
        return task.get("status") == STATUS_DONE


    def pick_dispatch(task: Dict) -> Optional[DispatchDecision]:
        status = task.get("status")

        if status == STATUS_TODO:
            return DispatchDecision(
                role=ROLE_PLANNER,
                next_status_on_success=STATUS_PLANNED,
                next_status_on_reject=None,
            )
        if status == STATUS_PLANNED:
            return DispatchDecision(
                role=ROLE_BUILDER,
                next_status_on_success=STATUS_IMPLEMENTED,
                next_status_on_reject=None,
            )
        if status == STATUS_IMPLEMENTED:
            return DispatchDecision(
                role=ROLE_REVIEWER,
                next_status_on_success=STATUS_DONE,
                next_status_on_reject=STATUS_NEEDS_CHANGES,
            )
        if status == STATUS_NEEDS_CHANGES:
            return DispatchDecision(
                role=ROLE_BUILDER,
                next_status_on_success=STATUS_IMPLEMENTED,
                next_status_on_reject=None,
            )

        return None


    def append_history(task: Dict, role: str, message: str, result: str) -> None:
        task["history"].append(
            {
                "time": utc_now(),
                "role": role,
                "result": result,
                "message": message,
            }
        )


    def bump_attempt(task: Dict, role: str) -> None:
        task["attempts"][role] = int(task["attempts"].get(role, 0)) + 1
    """
)


WORKFLOW_IO_PY = dedent(
    """\
    from __future__ import annotations

    import json
    from pathlib import Path
    from typing import Dict, List

    from workflow_model import normalize_tasks


    def read_json(path: Path):
        return json.loads(path.read_text(encoding="utf-8"))


    def write_json(path: Path, value) -> None:
        path.write_text(
            json.dumps(value, ensure_ascii=False, indent=2) + "\\n",
            encoding="utf-8",
        )


    def load_config(path: Path) -> Dict:
        return read_json(path)


    def load_tasks(path: Path) -> List[Dict]:
        return normalize_tasks(read_json(path))


    def save_tasks(path: Path, tasks: List[Dict]) -> None:
        write_json(path, tasks)
    """
)


WORKFLOW_ENGINE_PY = dedent(
    """\
    from __future__ import annotations

    import subprocess
    from dataclasses import dataclass
    from typing import Dict, List, Optional

    from workflow_model import (
        ACTIVE_STATUSES,
        ROLE_REVIEWER,
        append_history,
        bump_attempt,
        is_finished,
        pick_dispatch,
    )


    REVIEW_REJECT_EXIT_CODE = 10


    @dataclass
    class AgentRunResult:
        ok: bool
        rejected: bool
        message: str
        exit_code: int


    def build_prompt(role: str, task: Dict, workspace: str) -> str:
        history_lines = []
        for item in task.get("history", []):
            history_lines.append(
                f"[{item['time']}] role={item['role']} result={item['result']} message={item['message']}"
            )

        history_block = "\\n".join(history_lines) if history_lines else "(no history)"

        return (
            f"role: {role}\\n"
            f"workspace: {workspace}\\n"
            f"task_id: {task['id']}\\n"
            f"title: {task['title']}\\n"
            f"summary: {task.get('summary', '')}\\n"
            f"status: {task['status']}\\n"
            f"history:\\n{history_block}\\n"
        )


    def render_command(parts: List[str], role: str, task: Dict, workspace: str) -> List[str]:
        values = {
            "role": role,
            "workspace": workspace,
            "task_id": task["id"],
            "task_title": task["title"],
            "task_summary": task.get("summary", ""),
        }
        return [part.format(**values) for part in parts]


    def run_agent(role: str, task: Dict, config: Dict) -> AgentRunResult:
        workspace = config.get("workspace", "")
        agent_config = config["agents"].get(role, {})
        command = agent_config.get("command") or []
        dry_run = bool(config.get("dry_run", True))

        _prompt = build_prompt(role, task, workspace)

        if dry_run or not command:
            if role == ROLE_REVIEWER and task["attempts"].get(role, 0) == 0:
                return AgentRunResult(
                    ok=True,
                    rejected=False,
                    message=f"[dry-run] {role} accepted task {task['id']}",
                    exit_code=0,
                )
            return AgentRunResult(
                ok=True,
                rejected=False,
                message=f"[dry-run] {role} handled task {task['id']}",
                exit_code=0,
            )

        rendered = render_command(command, role, task, workspace)
        completed = subprocess.run(
            rendered,
            text=True,
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            cwd=workspace or None,
        )

        output = (completed.stdout or "").strip()
        error_output = (completed.stderr or "").strip()
        message = output if output else error_output if error_output else "(no output)"

        if role == ROLE_REVIEWER and completed.returncode == REVIEW_REJECT_EXIT_CODE:
            return AgentRunResult(
                ok=True,
                rejected=True,
                message=message,
                exit_code=completed.returncode,
            )

        return AgentRunResult(
            ok=completed.returncode == 0,
            rejected=False,
            message=message,
            exit_code=completed.returncode,
        )


    def find_next_task(tasks: List[Dict]) -> Optional[Dict]:
        for task in tasks:
            if task.get("status") in ACTIVE_STATUSES:
                return task
        return None


    def run_one_cycle(tasks: List[Dict], config: Dict) -> bool:
        task = find_next_task(tasks)
        if task is None:
            return False

        decision = pick_dispatch(task)
        if decision is None:
            return False

        agent_enabled = config.get("agents", {}).get(decision.role, {}).get("enabled", True)
        if not agent_enabled:
            append_history(task, decision.role, "agent disabled", "skipped")
            return False

        bump_attempt(task, decision.role)
        result = run_agent(decision.role, task, config)

        if not result.ok:
            append_history(
                task,
                decision.role,
                f"exit_code={result.exit_code} {result.message}",
                "failed",
            )
            return True

        if result.rejected and decision.next_status_on_reject:
            task["status"] = decision.next_status_on_reject
            append_history(task, decision.role, result.message, "rejected")
            return True

        task["status"] = decision.next_status_on_success
        append_history(task, decision.role, result.message, "ok")
        return True


    def all_done(tasks: List[Dict]) -> bool:
        return all(is_finished(task) for task in tasks)
    """
)


WORKFLOW_RUNNER_PY = dedent(
    """\
    from __future__ import annotations

    import argparse
    import time
    from pathlib import Path

    from workflow_engine import all_done, run_one_cycle
    from workflow_io import load_config, load_tasks, save_tasks


    def parse_args() -> argparse.Namespace:
        parser = argparse.ArgumentParser(description="Coding loop workflow prototype")
        parser.add_argument("--config", required=True, help="Path to config JSON")
        parser.add_argument("--tasks", required=True, help="Path to tasks JSON")
        parser.add_argument(
            "--once",
            action="store_true",
            help="Run only one scheduling cycle",
        )
        parser.add_argument(
            "--watch",
            action="store_true",
            help="Run continuously using poll_interval_seconds",
        )
        return parser.parse_args()


    def main() -> int:
        args = parse_args()
        config_path = Path(args.config).resolve()
        tasks_path = Path(args.tasks).resolve()

        config = load_config(config_path)
        poll_interval = int(config.get("poll_interval_seconds", 10))
        max_cycles = int(config.get("max_cycles", 0))

        cycles = 0

        while True:
            tasks = load_tasks(tasks_path)
            changed = run_one_cycle(tasks, config)
            if changed:
                save_tasks(tasks_path, tasks)

            cycles += 1

            if args.once:
                break

            if all_done(tasks):
                break

            if max_cycles > 0 and cycles >= max_cycles:
                break

            if not args.watch:
                break

            time.sleep(poll_interval)

        return 0


    if __name__ == "__main__":
        raise SystemExit(main())
    """
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Scaffold a JSON coding loop prototype.")
    parser.add_argument("--output", required=True, help="Target directory for the scaffold")
    parser.add_argument(
        "--workspace",
        help="Workspace path written into sample_config.json. Defaults to the parent of the output directory.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Allow writing into a non-empty target directory.",
    )
    return parser.parse_args()


def write_text(path: Path, content: str) -> None:
    path.write_text(content, encoding="utf-8")


def ensure_target(path: Path, force: bool) -> None:
    if path.exists() and any(path.iterdir()) and not force:
        raise SystemExit(f"Target directory is not empty: {path}")
    path.mkdir(parents=True, exist_ok=True)


def build_config(workspace: str) -> dict:
    return {
        "poll_interval_seconds": 10,
        "max_cycles": 0,
        "dry_run": True,
        "workspace": workspace,
        "agents": {
            "planner": {"enabled": True, "command": []},
            "builder": {"enabled": True, "command": []},
            "reviewer": {"enabled": True, "command": []},
        },
    }


def build_tasks() -> list[dict]:
    return [
        {
            "id": "task-001",
            "title": "Describe the first workflow task",
            "summary": "Replace this with the first task you want the loop to handle.",
            "status": "todo",
            "history": [],
            "attempts": {"planner": 0, "builder": 0, "reviewer": 0},
        },
        {
            "id": "task-002",
            "title": "Describe the second workflow task",
            "summary": "Use a second task to observe multiple scheduling passes.",
            "status": "todo",
            "history": [],
            "attempts": {"planner": 0, "builder": 0, "reviewer": 0},
        },
    ]


def main() -> int:
    args = parse_args()
    output_dir = Path(args.output).resolve()
    workspace_path = Path(args.workspace).resolve() if args.workspace else output_dir.parent

    ensure_target(output_dir, args.force)

    files = {
        "README.md": README_MD,
        "README_zh.md": README_ZH,
        "workflow_model.py": WORKFLOW_MODEL_PY,
        "workflow_io.py": WORKFLOW_IO_PY,
        "workflow_engine.py": WORKFLOW_ENGINE_PY,
        "workflow_runner.py": WORKFLOW_RUNNER_PY,
    }

    for name, content in files.items():
        write_text(output_dir / name, content)

    (output_dir / "sample_config.json").write_text(
        json.dumps(build_config(str(workspace_path)), ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    (output_dir / "sample_tasks.json").write_text(
        json.dumps(build_tasks(), ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    print(f"Scaffolded JSON coding loop at: {output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
