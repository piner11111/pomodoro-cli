# 贡献指南

感谢你愿意为 pomodoro-cli 做出贡献！这是一个课程实践项目，我们希望用简单的流程体验真实开源项目的协作方式。

## 提交 Issue

- 提交前请先搜索是否已有相同 Issue。
- 描述问题时请说明复现步骤、期望结果和实际结果。
- 提出新功能时，请尽量说明使用场景。

## 提交 Pull Request

1. Fork 本仓库。
2. 从 `main` 创建特性分支，例如 `feature/notification` 或 `fix/history-format`。
3. 修改代码，并补充或更新测试。
4. 在本地运行测试：

   ```bash
   python -m unittest discover -s tests -v
   ```

5. 使用清晰的提交信息，例如 `feat: 支持自定义历史记录路径`。
6. 提交 Pull Request，并说明修改内容和验证方式。

## 代码风格

- 遵循 PEP 8 的基本规范。
- 优先使用 Python 标准库，避免引入不必要的依赖。
- 新增函数请写明用途，并补充对应的单元测试。

## 行为准则

参与本项目即表示同意遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。
