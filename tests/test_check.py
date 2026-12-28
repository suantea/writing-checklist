#!/usr/bin/env python3
"""check_writing 自动化测试：问题稿应命中，干净稿应通过。"""
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
TOOL = HERE / "check_writing.py"


def run(args):
    return subprocess.run([sys.executable, str(TOOL), *args],
                          capture_output=True, text=True)


def main():
    # 1. 示例差稿应命中多类问题
    r = run([str(HERE / "示例" / "差稿示例.md")])
    assert r.returncode == 0, r.stderr
    assert "绝对化" in r.stdout, "应命中绝对化用语"
    assert "AI套话" in r.stdout, "应命中 AI 套话"
    assert "超长句" in r.stdout, "应命中超长句"

    # 2. strict 模式下有问题应非零
    r = run([str(HERE / "示例" / "差稿示例.md"), "--strict"])
    assert r.returncode == 1, "strict 模式有命中应返回 1"

    # 3. 干净稿应无命中、strict 也通过
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as f:
        f.write("今天把三件事做完。\n第一件是整理资料。\n结论清楚，理由充分。\n")
        clean = f.name
    r = run([clean, "--strict"])
    assert r.returncode == 0, f"干净稿应通过：{r.stdout}"

    print("all tests passed")


if __name__ == "__main__":
    main()
