#!/usr/bin/env python3
"""Prompt linter / 提示词体检工具.

Reads one prompt text file and checks it against the rules in METHOD.md:
polish words, vague-adjective stacking, and whether the prompt names a
camera, constraints / a negative prompt, and time slots. If the prompt
contains spoken lines, it also checks that the dialogue constraint is one
plain sentence instead of stacked meta-jargon.

读一个提示词 txt，按 METHOD.md 的规则体检：精修词、空泛形容词堆砌，
以及有没有写机位、约束/负面词、时间段；含台词时再查台词约束是不是大白话。

This is a heuristic, not a judge. The rules are simple, transparent, and
listed in the output so you can disagree with them. A high score does not
guarantee a good generation; a low score reliably means the prompt asked
for a polished render.

这是启发式检查，不是裁判。规则简单透明、全部写在输出里，你可以不同意。
高分不保证生成好；低分基本说明提示词在要求模型出精修渲染图。

Usage / 用法:
    python3 tools/prompt_lint.py prompt.txt

Exit code / 退出码:
    0 — score >= 60 / 评分 60 以上
    1 — score < 60, fix before generating / 评分低于 60，生成前先修
    2 — usage or file error / 参数或文件错误

Pure standard library, no dependencies. / 纯标准库，无依赖。
"""

import argparse
import re
import sys

# Polish words: they instruct the model to produce a polished render.
# 精修词：等于命令模型出精修图。命中即扣分。
POLISH_WORDS = [
    # English
    "8k", "4k ultra", "hdr", "cinematic masterpiece", "masterpiece",
    "breathtaking", "stunning", "gorgeous", "flawless", "perfect skin",
    "fine-art", "fine art", "ultra-detailed", "ultra detailed",
    "hyper-detailed", "award-winning", "award winning", "epic",
    "magical", "dreamy", "ethereal", "radiant smile", "pure smile",
    "beautiful lighting", "cinematic lighting", "professional photography",
    # 中文
    "大片感", "高级感", "精美", "绝美", "唯美", "梦幻", "震撼",
    "无瑕", "完美肌肤", "电影级", "大片", "高级光影", "氛围感拉满",
    "惊艳", "仙气", "纯净笑容", "精致五官",
]

# Vague adjectives counted for the density estimate. 形容词密度粗估词表。
VAGUE_ADJECTIVES = [
    "beautiful", "amazing", "wonderful", "lovely", "pretty", "nice",
    "great", "fantastic", "incredible", "majestic", "grand", "elegant",
    "charming", "delightful", "spectacular", "magnificent", "glorious",
    "美丽", "漂亮", "好看", "美好", "壮观", "宏伟", "优雅", "迷人",
    "动人", "精彩", "出色", "极致", "顶级", "一流",
]

# Camera vocabulary: position, movement, or an explicit lock.
# 机位词：位置、运动，或明确的固定锁定，三者有其一即可。
CAMERA_TERMS = [
    "camera", "shot", "tracking", "dolly", "handheld", "tripod",
    "eye level", "eye-level", "close-up", "close up", "medium shot",
    "wide shot", "point of view", "pov", "fixed camera", "locked-off",
    "locked off", "static shot", "镜头", "机位", "跟拍", "手持",
    "固定机位", "推镜", "拉镜", "摇镜", "特写", "中景", "全景",
    "近景", "第一人称", "视角",
]

# Constraint / negative-prompt vocabulary. 约束与负面词。
CONSTRAINT_TERMS = [
    "negative prompt", "no ", "not ", "avoid", "without", "never",
    "负面提示词", "不要", "不许", "禁止", "没有", "无标签", "别",
]

# Plain-word dialogue constraints. 台词约束的大白话说法。
PLAIN_DIALOGUE_TERMS = [
    "do not change the words", "not one word different",
    "read it exactly as written", "不许改词", "一个字都不许改",
    "照着念", "不许多说", "不许少说",
]

# Stacked meta-jargon about exactness — spends attention, executes nothing.
# 关于“精确”的堆叠术语：占注意力，模型执行不了。
DIALOGUE_JARGON = [
    "verbatim fidelity", "zero deviation", "character-level exactness",
    "exactness protocol", "逐字保真协议", "零偏差", "字符级精确",
]

DIALOGUE_HINTS = ["台词", "spoken line", "dialogue", "speak only", "只说"]


def count_hits(text_lower, terms):
    """Return {term: count} for terms present in the text.

    Longest terms match first and their spans are masked, so
    "cinematic masterpiece" is not also counted as "masterpiece",
    and 大片感 is not also counted as 大片.
    长词先匹配并遮住已匹配部分，避免重复计数。
    """
    hits = {}
    masked = text_lower
    for term in sorted(terms, key=len, reverse=True):
        count = masked.count(term)
        if count:
            hits[term] = count
            masked = masked.replace(term, " " * len(term))
    return hits


def lint(text):
    """Run all checks. Return (score, findings) where findings is a list
    of (level, message) with level in {FAIL, WARN, OK}."""
    lower = text.lower()
    score = 100
    findings = []

    # 1. Polish words. 精修词。
    polish = count_hits(lower, POLISH_WORDS)
    if polish:
        total_hits = sum(polish.values())
        penalty = min(40, 8 * total_hits)
        score -= penalty
        words = ", ".join(f"{w}×{c}" for w, c in sorted(polish.items()))
        findings.append(("FAIL",
            f"Polish words found ({words}) — each one asks for a polished "
            f"render. Replace with concrete physical detail. (-{penalty}) / "
            f"有精修词，等于命令模型出精修图，换成具体物理细节。"))
    else:
        findings.append(("OK", "No polish words. / 无精修词。"))

    # 2. Vague-adjective density, rough estimate. 形容词密度粗估。
    adj = count_hits(lower, VAGUE_ADJECTIVES)
    adj_total = sum(adj.values())
    # Rough token count: English words + Chinese characters.
    tokens = len(re.findall(r"[a-z']+", lower)) + len(
        re.findall(r"[\u4e00-\u9fff]", text))
    density = (adj_total / tokens * 100) if tokens else 0.0
    if adj_total > 12 or density > 4:
        score -= 20
        findings.append(("FAIL",
            f"Vague adjectives stacked: {adj_total} hits, ~{density:.1f}% of "
            f"tokens. Halve the adjectives, double the concrete nouns. "
            f"(-20) / 空泛形容词堆砌，形容词减半、具体名词加倍。"))
    elif adj_total > 6 or density > 2:
        score -= 10
        findings.append(("WARN",
            f"Vague adjectives are creeping up: {adj_total} hits, "
            f"~{density:.1f}% of tokens. (-10) / 空泛形容词偏多。"))
    else:
        findings.append(("OK",
            f"Adjective density is fine ({adj_total} vague hits, "
            f"~{density:.1f}% of tokens). / 形容词密度正常。"))

    # 3. Camera named? 有没有机位？
    if count_hits(lower, CAMERA_TERMS):
        findings.append(("OK", "Camera position/movement/lock is named. / "
                               "写了机位。"))
    else:
        score -= 15
        findings.append(("FAIL",
            "No camera named. Say where the camera physically is, how it "
            "moves, or lock it fixed. (-15) / 没写机位：位置、运动或固定，"
            "至少写一个。"))

    # 4. Constraints / negative prompt? 有没有约束？
    if count_hits(lower, CONSTRAINT_TERMS):
        findings.append(("OK", "Constraints / negative terms present. / "
                               "有约束或负面词。"))
    else:
        score -= 15
        findings.append(("FAIL",
            "No constraints. Say what must NOT appear — constraints "
            "outperform praise. (-15) / 没写约束：不要什么，比夸什么有效。"))

    # 5. Time slots? 有没有时间段？
    if re.search(r"\d+\s*[-–—~]\s*\d+\s*(s|秒)", lower):
        findings.append(("OK", "Timeline segments present. / 有时间段。"))
    else:
        score -= 10
        findings.append(("WARN",
            "No time slots (e.g. 0-15s). Segment the clip; one main change "
            "per segment. (-10) / 没分时间段，如 0-15s。"))

    # 6. Dialogue constraint in plain words? 台词约束是不是大白话？
    if count_hits(lower, DIALOGUE_HINTS):
        jargon = count_hits(lower, DIALOGUE_JARGON)
        if count_hits(lower, PLAIN_DIALOGUE_TERMS):
            findings.append(("OK",
                "Dialogue constraint is one plain sentence. / "
                "台词约束是大白话。"))
        else:
            score -= 10
            findings.append(("FAIL",
                "Spoken lines present but no plain constraint sentence "
                "(\"do not change the words\" / 不许改词). (-10) / "
                "有台词但没写大白话约束。"))
        if jargon:
            score -= 5
            words = ", ".join(sorted(jargon))
            findings.append(("WARN",
                f"Stacked exactness jargon ({words}) spends attention and "
                f"executes nothing. One plain sentence instead. (-5) / "
                f"精确术语堆叠，换一句大白话。"))

    return max(0, score), findings


def grade(score):
    if score >= 85:
        return "A — ready to generate / 可以生成"
    if score >= 70:
        return "B — generate, watch the warnings / 可以生成，注意警告项"
    if score >= 60:
        return "C — fix the FAIL items first / 先修 FAIL 项"
    return "D — rewrite before spending generation cost / 重写，别烧生成成本"


def main(argv=None):
    parser = argparse.ArgumentParser(
        description=(
            "Lint a video prompt against the realism rules in METHOD.md "
            "(heuristic). / 按 METHOD.md 规则给提示词体检（启发式）。"
        ),
        epilog="Example / 示例: python3 tools/prompt_lint.py prompt.txt",
    )
    parser.add_argument("prompt", help="prompt text file / 提示词 txt 文件")
    args = parser.parse_args(argv)

    try:
        with open(args.prompt, encoding="utf-8") as f:
            text = f.read()
    except OSError as e:
        print(f"error: cannot read prompt file: {e}", file=sys.stderr)
        return 2
    if not text.strip():
        print("error: prompt file is empty / 文件为空", file=sys.stderr)
        return 2

    score, findings = lint(text)
    print(f"Prompt lint / 提示词体检: {args.prompt}")
    print("-" * 60)
    for level, message in findings:
        print(f"[{level}] {message}")
    print("-" * 60)
    print(f"Score / 评分: {score}/100 — {grade(score)}")
    print("Heuristic only: simple transparent rules, not a judge. / "
          "启发式评分，规则透明，不是裁判。")
    return 0 if score >= 60 else 1


if __name__ == "__main__":
    sys.exit(main())
