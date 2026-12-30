# Tools / 工具

Two small command-line tools that turn two rules of this repository into
checks you can run. Pure Python standard library, no dependencies, no
install step — if you have `python3`, they run.

两个把仓库规则变成可运行检查的小工具。纯 Python 标准库，无依赖，
不用安装，有 `python3` 就能跑。

| Tool | What it checks / 查什么 |
|---|---|
| [check_dialogue.py](check_dialogue.py) | Every script line appears verbatim in the package / 原稿每句台词在包里逐字出现 |
| [prompt_lint.py](prompt_lint.py) | Polish words, adjective stacking, camera, constraints, time slots, plain dialogue constraint / 精修词、形容词堆砌、机位、约束、时间段、台词约束大白话 |

---

## check_dialogue.py — verbatim dialogue check / 台词逐字核对

Why: one changed character in a locked line is invisible to eyes and
obvious to a diff. Run this before a package leaves your hands.
（为什么：台词改了一个字，眼睛看不出，程序一眼抓出。交付前跑一遍。）

```bash
python3 tools/check_dialogue.py original.txt package.txt
```

- `original.txt` — the source script, one spoken line per line, blank
  lines ignored. / 原稿，每行一句台词，空行忽略。
- `package.txt` — the full prompt package text. / 提示词包全文。
- Exit code `0` = all lines verbatim, `1` = something missing or altered,
  `2` = file/usage error. / 退出码 0 全部命中，1 有未命中，2 文件错误。

Example output, all matched / 示例输出（全部命中）:

```text
[OK]      line 1: 大家好，今天给大家看一个东西。
[OK]      line 2: 这个瓶子拿在手里是这个样子的。
[OK]      line 3: 想了解的可以点下方看看。

Result / 结果: 3/3 lines verbatim / 句逐字命中
All lines verbatim. / 台词全部逐字一致。
```

Example output, one line altered in the package (的 → 的话） / 示例输出（一句被改）:

```text
[OK]      line 1: 大家好，今天给大家看一个东西。
[OK]      line 2: 这个瓶子拿在手里是这个样子的。
[MISSING] line 3: 想了解的可以点下方看看。

Result / 结果: 2/3 lines verbatim / 句逐字命中
Fix the package before delivery — do not edit the script to match. / 先修包再交付，不要改原稿去凑包。
```

Rule: when a line misses, fix the package — never edit the script to match
the package. / 规则：未命中就修包，绝不改原稿去凑包。

See also [../docs/dialogue-locking.md](../docs/dialogue-locking.md).

---

## prompt_lint.py — prompt health check / 提示词体检

Why: most fake-looking generations were asked for. This linter reads one
prompt file and flags the usual causes before you spend generation cost.

为什么：大多数“假”是提示词自己要求的。生成前先体检，别烧成本才发现。

```bash
python3 tools/prompt_lint.py prompt.txt
```

Checks / 检查项：

1. **Polish words** — `8K`, `HDR`, `cinematic masterpiece`, `breathtaking`,
   大片感， 高级感， 精美， and friends. Each hit asks for a polished render.
2. **Vague-adjective density** — rough estimate; halve the adjectives,
   double the concrete nouns.
3. **Camera named** — position, movement, or an explicit fixed lock.
4. **Constraints present** — a negative prompt or explicit “must not” terms.
5. **Time slots** — e.g. `0-15s`; one main change per segment.
6. **Dialogue constraint in plain words** — if the prompt has spoken lines,
   “do not change the words / 不许改词” must be there, and stacked
   exactness jargon （逐字保真协议， verbatim fidelity…) is flagged.

Scoring is a simple transparent heuristic (start at 100, deduct per rule,
every deduction printed). It is not a judge: a high score does not
guarantee a good generation, a low score reliably means the prompt asked
for a polished render. Exit code `0` = score ≥ 60, `1` = below 60.

评分是简单透明的启发式规则（100 分起扣，每项扣分都打印）。它不是裁判：
高分不保证生成好，低分基本说明提示词在要求精修图。退出码 0 为 60 分以上。

Example output, a prompt written with the method / 示例输出（按方法写的提示词）:

```text
Prompt lint / 提示词体检: prompt.txt
------------------------------------------------------------
[OK] No polish words. / 无精修词。
[OK] Adjective density is fine (0 vague hits, ~0.0% of tokens). / 形容词密度正常。
[OK] Camera position/movement/lock is named. / 写了机位。
[OK] Constraints / negative terms present. / 有约束或负面词。
[OK] Timeline segments present. / 有时间段。
[OK] Dialogue constraint is one plain sentence. / 台词约束是大白话。
------------------------------------------------------------
Score / 评分: 100/100 — A — ready to generate / 可以生成
Heuristic only: simple transparent rules, not a judge. / 启发式评分，规则透明，不是裁判。
```

Example output, a polish-stacked prompt (abridged) / 示例输出（精修词堆砌，节选）:

```text
[FAIL] Polish words found (8k×1, breathtaking×1, cinematic masterpiece×1,
       hdr×1, 大片感×1, 高级感×1, ...) — each one asks for a polished
       render. Replace with concrete physical detail. (-40)
[FAIL] Vague adjectives stacked: 11 hits, ~13.8% of tokens. (-20)
[FAIL] No camera named. (-15)
[FAIL] No constraints. (-15)
[WARN] No time slots (e.g. 0-15s). (-10)
------------------------------------------------------------
Score / 评分: 0/100 — D — rewrite before spending generation cost / 重写，别烧生成成本
```

See also [../METHOD.md](../METHOD.md) and
[../docs/professional-terms.md](../docs/professional-terms.md) — professional
terms serve physical detail; stacking terms is adjective stacking with a
new name. / 专业术语是给物理细节服务的，堆术语就是换了名字的形容词堆砌。
