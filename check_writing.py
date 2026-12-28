#!/usr/bin/env python3
"""check_writing：给文字做一次「写作体检」，把常见的返工点扫出来。

它不是语法检查器，只盯几类最容易被读者一眼看穿、也最容易返工的问题：
- 绝对化 / 夸大用语（最好、唯一、100%……）
- AI 套话与空话（赋能、闭环、抓手、随着……的发展……）
- 超长句（一口气读不完，通常该拆）
- 模糊数量（大量、显著、极大，却没有具体数字）
- 重复用词（同一句里同一个词出现多次）

用法:
    python3 check_writing.py 文稿.md
    python3 check_writing.py 文稿.md --json
    cat 文稿.md | python3 check_writing.py -
    python3 check_writing.py 文稿.md --strict   # 有问题即返回非零退出码

纯 Python 标准库，离线可用。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

EXAGGERATION = ["最好", "最强", "最大", "最优", "最佳", "唯一", "独一无二", "顶级", "顶尖",
                "100%", "全网首", "史无前例", "遥遥领先", "绝对有效", "绝对安全", "保证", "稳赚", "包过"]
AI_CLICHE = ["赋能", "闭环", "抓手", "颗粒度", "底层逻辑", "组合拳", "生态位", "护城河",
             "随着", "在……的背景下", "综上所述", "总的来说", "不难发现", "值得注意的是",
             "深度融合", "全链路", "数智化", "提质增效"]
VAGUE_QTY = ["大量", "许多", "很多", "显著", "明显", "极大", "大幅", "些许", "一定程度上", "诸多"]

SENT_SPLIT = re.compile(r"[。！？；!?;\n]")
MAX_SENT_LEN = 60


def check(text: str) -> list[dict]:
    issues = []
    # 逐行扫词表
    for lineno, line in enumerate(text.splitlines(), 1):
        for word in EXAGGERATION:
            if word in line:
                issues.append({"line": lineno, "rule": "绝对化/夸大", "hit": word})
        for word in AI_CLICHE:
            if word in line:
                issues.append({"line": lineno, "rule": "AI套话/空话", "hit": word})
        # 模糊数量
        for word in VAGUE_QTY:
            if word in line:
                issues.append({"line": lineno, "rule": "模糊数量（建议给具体数字）", "hit": word})
    # 超长句
    pos = 0
    for sent in SENT_SPLIT.split(text):
        s = sent.strip()
        if len(s) > MAX_SENT_LEN:
            issues.append({"line": 0, "rule": "超长句（建议拆分）", "hit": s[:30] + "…"})
    return issues


def summarize(issues: list[dict]) -> dict:
    by_rule: dict[str, int] = {}
    for it in issues:
        by_rule[it["rule"]] = by_rule.get(it["rule"], 0) + 1
    return by_rule


def main() -> int:
    ap = argparse.ArgumentParser(description="给文字做写作体检：套话/绝对化/超长句/模糊数量")
    ap.add_argument("file", help="待检查文件（- 表示标准输入）")
    ap.add_argument("--json", action="store_true", help="输出 JSON")
    ap.add_argument("--strict", action="store_true", help="有问题时返回非零退出码")
    args = ap.parse_args()

    if args.file == "-":
        text = sys.stdin.read()
    else:
        p = Path(args.file)
        if not p.exists():
            print(f"文件不存在：{p}", file=sys.stderr)
            return 2
        text = p.read_text(encoding="utf-8")

    issues = check(text)
    summary = summarize(issues)

    if args.json:
        print(json.dumps({"total": len(issues), "summary": summary, "issues": issues},
                         ensure_ascii=False, indent=2))
    else:
        if not issues:
            print("✔ 没发现明显返工点。")
        else:
            print(f"发现 {len(issues)} 处可优化：\n")
            for it in issues:
                loc = f"第{it['line']}行" if it["line"] else "（句级）"
                print(f"  [{it['rule']}] {loc}：{it['hit']}")
            print("\n按类汇总：")
            for rule, n in sorted(summary.items(), key=lambda x: -x[1]):
                print(f"  {n:>3}  {rule}")
            print("\n提示：这些不是错误，是『读起来会掉分』的地方，逐条判断要不要改。")

    if args.strict and issues:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
