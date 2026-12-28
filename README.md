# writing-checklist · AI 写作自检清单

![License](https://img.shields.io/badge/license-MIT-blue.svg) ![Python](https://img.shields.io/badge/python-3.8%2B-3776ab.svg) [![CI](https://github.com/suantea/writing-checklist/actions/workflows/test.yml/badge.svg)](https://github.com/suantea/writing-checklist/actions/workflows/test.yml) ![PRs](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)

![demo](assets/demo.png)

> 用 AI 起草、自己改定时，发布前 5 分钟过一遍的检查表 + 一个能跑的「写作体检」脚本。
> 目标：把读者一眼看穿、自己事后返工的地方提前堵上。

## 包含什么

| 文件 | 内容 |
|---|---|
| `自检清单.md` | 5 组检查项：事实数字 / 结构逻辑 / 语言可读性 / AI 痕迹 / 合规边界 |
| `check_writing.py` | 写作体检脚本：扫套话、绝对化用语、超长句、模糊数量（纯 Python、离线） |
| `tests/test_check.py` | 自动化测试 |
| `示例/差稿示例.md` | 一份"问题很多"的示例稿，用来演示体检效果 |

## 环境要求

- **Python 3.8+**，纯标准库，**无需安装第三方包**；离线可用。

## 快速开始

```bash
# 扫一遍稿件里的机械问题
python3 check_writing.py 示例/差稿示例.md

# 输出 JSON（方便接进自己的流程）
python3 check_writing.py 你的稿.md --json

# 作为发布前的硬门：有问题即非零退出
python3 check_writing.py 你的稿.md --strict
```

## 它查什么、不查什么

**查**（规则明确、机器能判的）：
- 绝对化 / 夸大用语：「最」类褒义词、「仅此一家」式说法、百分比保证、「领先」等表述
- AI 套话 / 空话：赋能、闭环、抓手、随着……的发展……
- 超长句：一口气读不完，通常该拆
- 模糊数量：大量、显著、极大，却没有具体数字

**不查**（只有人能判断的，交给 `自检清单.md`）：
- 数字是否真实、出处是否可靠
- 逻辑是否成立、结论有没有论据
- 是否越过了专业身份与合规边界

> 脚本负责"扫地"，清单负责"判断"。两者配合，才是完整的发布前体检。

## 设计取向

- **不追求把文章改得花哨**，只标"读起来会掉分"的地方。
- 命中的词不是"错误"，是"提醒"——逐条自己决定改不改。
- 规则可自己改：词表在 `check_writing.py` 顶部，删加都容易。

## 运行测试

```bash
python3 tests/test_check.py
```

---

> 本仓库由 AI 辅助整理，经本人实际写作验证。MIT License，免费使用。

---

## 更多作品

本仓库是 [suantea 作品集](https://suantea.github.io/portfolio/) 的一部分。

- [ai-doc-kit](https://github.com/suantea/ai-doc-kit) · 长文档三层拆解 + PDF 拆页
- [meeting-minutes-kit](https://github.com/suantea/meeting-minutes-kit) · 会议纪要三层提炼
- [file-organizer](https://github.com/suantea/file-organizer) · 文件自动归档（可撤销）
- [ai-tool-guide](https://github.com/suantea/ai-tool-guide) · AI 工具选型对照表
- [tietie-virus](https://github.com/suantea/tietie-virus) · 防艾科普桌游 + 平衡仿真

> 全部作品免费开源（MIT）。
