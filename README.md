# pomodoro-cli 🍅

一个零依赖的 Python 命令行番茄钟工具，帮你在学习或工作时把时间切分成“专注 + 休息”的小段。

![License](https://img.shields.io/badge/license-MIT-green.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-blue.svg)

## 功能特性

- 自定义专注时长、休息时长与轮数
- 终端实时倒计时
- 自动把完成记录保存到 `~/.pomodoro_cli/history.json`
- 查看、清空历史记录
- 只使用 Python 标准库，安装简单，跨平台

## 快速开始

需要 Python 3.8 或更高版本。

```bash
# 直接运行
python pomodoro.py start

# 25 分钟专注 + 5 分钟休息，共 4 轮
python pomodoro.py start -w 25 -b 5 -r 4

# 查看最近 10 条历史
python pomodoro.py history

# 清空历史
python pomodoro.py history --clear
```

也可以安装为命令：

```bash
pip install -e .
pomodoro start
```

## 参数说明

| 命令 | 参数 | 说明 | 默认值 |
| --- | --- | --- | --- |
| `start` | `-w, --work` | 专注分钟数 | 25 |
| `start` | `-b, --break` | 休息分钟数 | 5 |
| `start` | `-r, --rounds` | 轮数 | 1 |
| `start` | `--no-history` | 不保存本次记录 | - |
| `history` | `-n, --limit` | 显示的记录条数 | 10 |
| `history` | `--clear` | 清空历史记录 | - |

## 历史记录示例

完成一次番茄钟后，可以用 `-n 1` 只看最近的一条记录。以下时间为示例：

```text
$ python pomodoro.py history -n 1
最近 1 条记录：
- 2026-01-02T03:04:05  专注 25 分钟 × 2 轮
```

历史保存在 `~/.pomodoro_cli/history.json` 中。文件是一个 JSON 数组，默认每完成一次计时任务就在末尾追加一条记录（使用 `--no-history` 时不追加）：

```json
[
  {
    "finished_at": "2026-01-02T03:04:05",
    "work_minutes": 25,
    "break_minutes": 5,
    "rounds": 2
  }
]
```

`finished_at` 是完成时的本地时间，使用精确到秒的 ISO 8601 格式，不含时区。
`work_minutes` 和 `break_minutes` 分别是每轮的专注和休息分钟数，
`rounds` 是本次计时的轮数。终端摘要不显示休息时长，JSON 中仍会保存。

## 运行测试

```bash
python -m unittest discover -s tests -v
```

## 项目结构

```text
pomodoro-cli/
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── LICENSE
├── README.md
├── pyproject.toml
├── pomodoro.py
├── tests/test_pomodoro.py
└── CHANGELOG.md
```

## 团队

| 成员 | 学号 | 主要分工 |
| --- | --- | --- |
| 袁乙嘉 | 2024065201 | 项目设计、核心代码、仓库维护 |
| 喻传富 | 2024201207 | 测试用例、文档整理 |
| 组员三（待补充） |  | 需求讨论、文档与测试 |

## 参与贡献

欢迎提交 Issue 和 Pull Request，提交前请先阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 许可证

本项目使用 [MIT License](LICENSE) 开源。
