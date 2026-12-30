# Segmented Packages — building long videos from short generations

> **中文简介：** 长视频不要一次生成，拆成 3×15 秒或 4×15 秒的分段包；每段挂同一定妆参考图防脸漂移；每段固定结构为首帧+正文+台词+负面提示词；正文零元注释；交付前按需求逐项审计。

A single long generation drifts: faces morph, props change shape, the last ten seconds forget the first ten. The practical fix is to generate in segments and ship a *package* — a document that specifies every segment the same way, so the pieces cut together and a failed segment can be regenerated alone.

## Segment structure

Two shapes cover most short-form work:

- **3 × 15s = 45 seconds** — hook / demonstration / close. Fits a ~160-character spoken script at normal pace.
- **4 × 15s = 60 seconds** — adds a middle beat: hook / problem / demonstration / close.

Fifteen seconds is a good unit because it is long enough for one complete spoken line plus one main action, and short enough that the model mostly holds identity and props together. Segmenting also de-risks cost: when segment 2 fails, you regenerate segment 2, not the whole minute.

## Same reference image on every segment

Face drift is the default failure of segmented generation. The countermeasure is boring and effective:

- Produce **one character reference image** first (the “定妆图” — the locked look: same face, hairstyle, outfit) and get it approved before generating any video.
- Attach that same reference to **every** segment, along with the product reference photo if there is one.
- Repeat the character description verbatim in every segment prompt. Do not paraphrase it per segment; paraphrases are drift instructions.

## Package structure per segment

Every segment in the package has the same four parts, in this order:

1. **First frame （首帧）** — one sentence describing the opening frame: who, where, holding what, background, light. This is also your visual checklist when the generation comes back.
2. **Prompt body （正文）** — the text that goes into the generator: overview, camera, subject, action, light, in the method's order.
3. **Locked dialogue （台词）** — the exact line with its time slot (see [dialogue-locking.md](dialogue-locking.md)).
4. **Negative prompt （负面提示词）** — what must not appear, including the named defects for this job.

A copy-ready skeleton is in [../templates/segment-package-template.md](../templates/segment-package-template.md).

## Zero meta-annotations in the prompt body

The prompt body contains only what the model can execute: picture, action, sound. It never contains notes meant for humans — no “echoing segment 1”, no “foreshadowing”, no “as in the original script”, no explanations of why a shot exists. The model cannot render an echo of segment 1; it can only be confused by the words.

Human-facing notes still matter — they go in a header or a closing production-notes section, clearly marked **“do not paste into the generator”**. That separation is what lets a package be both a precise machine input and a readable handover document.

## Requirement-by-requirement audit before first delivery

Checking dialogue is not checking the package. Before the first delivery, audit every requirement from the brief, one by one, against the package text:

- [ ] Duration and segment count exactly as specified
- [ ] Aspect ratio stated, and noted as a manual setting in the generator
- [ ] Presenter / cast exactly as specified (who appears, who must not)
- [ ] Camera behaviour as specified (fixed, tracking, handheld — not your default)
- [ ] Every must-appear item present in a named segment
- [ ] Every must-not-appear item in the negative prompt
- [ ] Text, numbers, and logos handled in post, not generated (see [product-and-presenter.md](product-and-presenter.md))
- [ ] Reference images listed per segment
- [ ] Dialogue diffed verbatim against the source
- [ ] No meta-annotations inside any prompt body

The audit exists because the common failure is not bad writing — it is a requirement that lived in a chat message or a screenshot and never made it into the package. When the brief owner's later final version overrides an audit point, the final version wins; note the override and move on.
