#!/usr/bin/env python3
"""Verbatim dialogue checker / 台词逐字核对工具.

Check that every line of an original script appears verbatim (character for
character) somewhere in a prompt package. One changed character is invisible
to eyes and obvious to a diff — run this before delivering a package.

逐行比对原稿每一句是否在提示词包里逐字出现。交付前跑一遍：
眼睛看不出的一个字之差，程序一眼就能抓出来。

Usage / 用法:
    python3 tools/check_dialogue.py original.txt package.txt

Input format / 输入格式:
    original.txt — one script line per line; blank lines are ignored.
                   原稿，每行一句台词，空行忽略。
    package.txt  — the full prompt package text. Each original line must
                   appear in it exactly as written (surrounding whitespace
                   on the original line is stripped before matching).
                   提示词包全文。原稿每句必须逐字出现在包里
                   （原稿行首尾空白会先去掉再比对）。

Exit code / 退出码:
    0 — every line matched verbatim / 全部逐字命中
    1 — at least one line missing or altered / 有台词未命中或被改动
    2 — usage or file error / 参数或文件错误

Pure standard library, no dependencies. / 纯标准库，无依赖。
"""

import argparse
import sys


def load_lines(path):
    """Read a text file and return its non-empty stripped lines."""
    with open(path, encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def main(argv=None):
    parser = argparse.ArgumentParser(
        description=(
            "Check that every line of an original script appears verbatim "
            "in a prompt package. / 核对原稿每句台词是否在提示词包里逐字出现。"
        ),
        epilog=(
            "Example / 示例: "
            "python3 tools/check_dialogue.py original.txt package.txt"
        ),
    )
    parser.add_argument(
        "original",
        help="original script file, one line per spoken line / 原稿文件，每行一句",
    )
    parser.add_argument(
        "package",
        help="prompt package file to check against / 要核对的提示词包文件",
    )
    args = parser.parse_args(argv)

    try:
        original_lines = load_lines(args.original)
    except OSError as e:
        print(f"error: cannot read original file: {e}", file=sys.stderr)
        return 2
    try:
        with open(args.package, encoding="utf-8") as f:
            package_text = f.read()
    except OSError as e:
        print(f"error: cannot read package file: {e}", file=sys.stderr)
        return 2

    if not original_lines:
        print("error: original file has no non-empty lines / 原稿没有台词行",
              file=sys.stderr)
        return 2

    matched = []
    missing = []
    for i, line in enumerate(original_lines, start=1):
        if line in package_text:
            matched.append((i, line))
        else:
            missing.append((i, line))

    for i, line in matched:
        print(f"[OK]      line {i}: {line}")
    for i, line in missing:
        print(f"[MISSING] line {i}: {line}")

    total = len(original_lines)
    print(f"\nResult / 结果: {len(matched)}/{total} lines verbatim / 句逐字命中")
    if missing:
        print("Fix the package before delivery — do not edit the script to match. "
              "/ 先修包再交付，不要改原稿去凑包。")
        return 1
    print("All lines verbatim. / 台词全部逐字一致。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
