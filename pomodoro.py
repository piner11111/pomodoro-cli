#!/usr/bin/env python3
"""pomodoro-cli: 一个零依赖的命令行番茄钟工具。"""

from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import datetime
from pathlib import Path
from typing import Callable, List, Optional

__version__ = "0.1.0"
APP_DIR = Path.home() / ".pomodoro_cli"
HISTORY_FILE = APP_DIR / "history.json"


def format_seconds(seconds: int) -> str:
    """把秒数格式化成 MM:SS。"""
    seconds = max(0, int(seconds))
    minutes, secs = divmod(seconds, 60)
    return f"{minutes:02d}:{secs:02d}"


def positive_int(value: str) -> int:
    """argparse 使用的正整数类型。"""
    try:
        number = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"需要正整数，收到：{value!r}") from exc
    if number <= 0:
        raise argparse.ArgumentTypeError(f"需要正整数，收到：{value!r}")
    return number


def load_history(path: Path = HISTORY_FILE) -> List[dict]:
    """读取历史记录；文件不存在或损坏时返回空列表。"""
    if not path.exists():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return []
    return data if isinstance(data, list) else []


def save_history(history: List[dict], path: Path = HISTORY_FILE) -> None:
    """保存历史记录，自动创建父目录。"""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(history, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def make_record(
    work_minutes: int,
    break_minutes: int,
    rounds: int,
    finished_at: Optional[datetime] = None,
) -> dict:
    """生成一条番茄钟记录。"""
    return {
        "finished_at": (finished_at or datetime.now()).isoformat(timespec="seconds"),
        "work_minutes": work_minutes,
        "break_minutes": break_minutes,
        "rounds": rounds,
    }


def _countdown(
    total_seconds: int,
    out: Callable[..., None] = print,
    sleep: Callable[[float], None] = time.sleep,
) -> None:
    """在终端里倒计时。"""
    remaining = int(total_seconds)
    try:
        while remaining > 0:
            out(f"\r剩余 {format_seconds(remaining)}", end="", flush=True)
            sleep(1)
            remaining -= 1
        out("\r" + " " * 16 + "\r", end="", flush=True)
    except KeyboardInterrupt:
        out("\n已中断计时。", flush=True)
        raise


def run_timer(
    work_minutes: int,
    break_minutes: int,
    rounds: int,
    out: Callable[..., None] = print,
    sleep: Callable[[float], None] = time.sleep,
) -> None:
    """按轮次运行专注与休息计时。"""
    for round_index in range(1, rounds + 1):
        out(f"\n[{round_index}/{rounds}] 专注 {work_minutes} 分钟")
        _countdown(work_minutes * 60, out, sleep)
        out("\n专注完成，休息一下。")
        if round_index < rounds:
            out(f"[{round_index}/{rounds}] 休息 {break_minutes} 分钟")
            _countdown(break_minutes * 60, out, sleep)
            out("\n休息结束，继续下一轮。")
    out("\n全部轮次完成，辛苦了！")


def cmd_start(args: argparse.Namespace) -> int:
    try:
        run_timer(args.work, args.break_minutes, args.rounds)
    except KeyboardInterrupt:
        return 130

    if not args.no_history:
        history = load_history()
        history.append(make_record(args.work, args.break_minutes, args.rounds))
        save_history(history)
        print("已保存本次记录。")
    return 0


def cmd_history(args: argparse.Namespace) -> int:
    history = load_history()
    if args.clear:
        save_history([])
        print("历史记录已清空。")
        return 0
    if not history:
        print("还没有记录，先运行：python pomodoro.py start")
        return 0

    print(f"最近 {min(args.limit, len(history))} 条记录：")
    for item in history[-args.limit:]:
        print(
            f"- {item.get('finished_at', '?')}  "
            f"专注 {item.get('work_minutes', '?')} 分钟 × {item.get('rounds', '?')} 轮"
        )
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="pomodoro",
        description="pomodoro-cli：一个零依赖的命令行番茄钟工具。",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    subparsers = parser.add_subparsers(dest="command")

    start_parser = subparsers.add_parser("start", help="开始一个番茄钟")
    start_parser.add_argument(
        "-w", "--work", type=positive_int, default=25, help="专注分钟数（默认 25）"
    )
    start_parser.add_argument(
        "-b",
        "--break",
        dest="break_minutes",
        type=positive_int,
        default=5,
        help="休息分钟数（默认 5）",
    )
    start_parser.add_argument(
        "-r", "--rounds", type=positive_int, default=1, help="轮数（默认 1）"
    )
    start_parser.add_argument(
        "--no-history", action="store_true", help="不保存本次记录"
    )

    history_parser = subparsers.add_parser("history", help="查看历史记录")
    history_parser.add_argument(
        "-n", "--limit", type=positive_int, default=10, help="显示最近 N 条记录（默认 10）"
    )
    history_parser.add_argument(
        "--clear", action="store_true", help="清空全部历史记录"
    )
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command == "start":
        return cmd_start(args)
    if args.command == "history":
        return cmd_history(args)
    parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
