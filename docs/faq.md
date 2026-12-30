# FAQ — questions that come up on real jobs

> **中文简介：** 真实项目里反复出现的问题：生成器不认三围数字、脸漂移、
> 台词被改、要不要写英文、分段还是整段、首帧为什么重要。答案都是实测经验
> 的泛化，不是理论。

## The generator ignores body measurements. What actually works?

生成器不认三围数字怎么办？

Numbers like “102-65-98, E cup” do almost nothing — tested directly, the
output barely changed. Generators do not have a ruler; they have a
reference image and concrete visual description. What works, in order:

1. **The reference image locks the build.** Whatever figure the character
   reference shows is roughly what you get. Change the reference, not the
   numbers.
2. **Concrete appearance and clothing description.** “Full figure, clear
   waist and hip curves, tight low-neck knit top” moves the result;
   measurements and cup sizes do not.
3. **Say the effect, not the label.** Writing the word “sexy” （性感） is
   weaker than describing what makes it read that way: fit of the clothes,
   neckline, lipstick, posture. Concrete detail beats category words —
   the same rule as the whole method.

三围数字和罩杯基本无效，实测过，几乎没区别。参考图锁身材，具体外貌和
衣服描写才起作用；别直接写“性感”，写紧身、低领、红唇这些具体东西。

## The face drifts between segments. How do I stop it?

脸漂移怎么办？

Lock identity three ways at once — any one alone leaks:

1. **Same character reference image attached to every segment.** This is
   the strongest lock.
2. **Same character paragraph, verbatim, in every segment.** Do not
   rephrase her between segments; rephrasing is re-casting.
3. **Negative prompt:** `morphing identity, changing outfit, distorted
   face`, with `consistent character identity` in the body.

Also keep segments short. A 15-second segment holds a face far better than
a 60-second one-take, and a failed segment can be regenerated alone
instead of re-rolling the whole video.

三重锁定：每段挂同一定妆参考图、人物段落逐字重复、负面词禁 morphing
identity。分段本身也防漂移，失败段单独重生成。

## The model changed my spoken lines. How do I make it say the exact words?

台词被改怎么办？

Four things, together (full version:
[dialogue-locking.md](dialogue-locking.md)):

1. **Lock each line to a time slot** (`0-15s: ...`), sized to fit — about
   50–60 Chinese characters per 15 seconds at normal delivery. Oversized
   lines get rushed and garbled; re-segment instead of writing “speak
   faster”.
2. **One plain constraint sentence:** “Speak only the line below. Do not
   change the words, do not add words, do not drop words.” Stacked
   exactness jargon performs worse than plain words.
3. **One main action per speaking segment.** Speech competes with action,
   and the words lose first.
4. **Verify mechanically before delivery** with
   [../tools/check_dialogue.py](../tools/check_dialogue.py) — the package
   must contain the script verbatim, character for character.

台词锁时间段、约束用大白话、说话段一个动作、交付前程序逐字核对。
四条一起用，缺一就漏。

## Should prompts be written in English or Chinese?

要不要写英文提示词？

Both work; the deciding factor is precision, not language. A detailed
English package with professional terms (tracking shot, shallow depth of
field, lip-sync accurate — see
[professional-terms.md](professional-terms.md)) gives fine control over
camera and light. A Chinese package is faster to audit against a Chinese
script and Chinese client requirements. What does not work in either
language is stacking impressive words: professional terms serve physical
detail, and a pile of terms is adjective stacking with a new name.

One hard rule either way: **spoken lines stay in the language they are
spoken**, verbatim. Translating the package must never translate the
dialogue.

中英都可以，关键是精确不是语言。英文加专业术语对机位光线控制更细；
中文对稿审计更快。两种语言都忌堆词。硬规则：台词永远保留原语言逐字，
翻译包不能翻译台词。

## One long generation, or segmented?

分段还是整段？

Segment, almost always. A 45–60 second job as 3×15s or 4×15s segments
(full version: [segmented-packages.md](segmented-packages.md)):

- Long one-take generations drift — face, outfit, product, background.
- A failed segment regenerates alone; a failed minute regenerates whole.
- Each segment gets its own first frame and its own locked line, so
  problems are found per segment, not at the end.
- The cost is continuity work: same reference image, same character
  paragraph verbatim, same scene layout described in every segment.

The exception is a genuinely single continuous event (a train exiting a
tunnel) where a cut would break the physics. If the event is continuous,
one take; if it is a presenter talking, segment.

几乎总是分段：整段漂移、失败整条重来。例外是物理上连续的事件
（一镜到底），主持人口播一律分段。

## Why does the first frame matter so much?

首帧为什么重要？

Because the first frame is the contract the rest of the clip honors. The
model animates from what it sees: product shape, cap color, hand position,
background, light direction — and defects. A bubble in the bottle neck in
frame one is a bubble for fifteen seconds.

So before generating, eye-check every first frame against the named-defect
list and the prompt: Is the product the clean state described? Is the
object the line talks about already in hand, where the prompt says it is?
Does the frame agree with the first action? Fixing a first frame costs one
image; fixing a generated clip costs a regeneration.

首帧是整条视频的合同：形状、颜色、手位、光线、缺陷都从它往后活。
生成前逐张目视检查首帧对不对已点名缺陷、和提示词一不一致。
修首帧是一张图的成本，修成片是重生成的成本。
