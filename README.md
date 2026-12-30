# Realistic AI Video Prompts

> **中文简介：** 一套让 AI 生成视频摆脱"塑料感"的实操提示词方法。核心只有一句：真实感来自具体的物理细节、主动加入的不完美、和明确的约束，而不是形容词和"8K 大片感"之类的精修词。方法全文见 [METHOD.md](METHOD.md)，六个完整示例见 [examples/](examples/)，进阶文档见 [docs/](docs/)，可直接用的工具见 [tools/](tools/)，模板见 [templates/](templates/)，交付前清单见 [checklist.md](checklist.md)。

A practical method for writing text-to-video prompts that don't look AI-generated.

Most AI video looks fake for a boring reason: the prompt asked for it. Words like *8K, HDR, cinematic, breathtaking, masterpiece* instruct the model to produce a polished render. Real footage is never polished — it has a camera somewhere specific, light from one direction, worn surfaces, and things slightly out of place. This repository documents a writing method, distilled from the author's own generations (including one he rejected as "好假" — "it feels fake"), for asking for *that* instead.

## The formula

**Realism = concrete physical detail + imperfection + constraints**
**Fakeness = stacked adjectives + polish words**

## Repository map

- [METHOD.md](METHOD.md) — the core method: formula, six-step structure, three rules （方法原文）
- [docs/dialogue-locking.md](docs/dialogue-locking.md) — locking spoken lines to time slots, verbatim checks （台词锁定）
- [docs/segmented-packages.md](docs/segmented-packages.md) — 3×15s / 4×15s packages, reference images, requirement audits （分段提示词包）
- [docs/product-and-presenter.md](docs/product-and-presenter.md) — named defects, first-frame checks, text/logos in post, batch differentiation （产品与主持人）
- [docs/professional-terms.md](docs/professional-terms.md) — camera/lighting/performance glossary with Chinese glosses （专业术语表）
- [docs/faq.md](docs/faq.md) — measurements ignored, face drift, changed lines, English vs Chinese, segmenting, first frames （常见问题）
- [examples/](examples/) — six worked examples, success and failure annotated （六个示例）
- [tools/](tools/) — runnable checks: [check_dialogue.py](tools/check_dialogue.py) verifies script lines verbatim, [prompt_lint.py](tools/prompt_lint.py) lints a prompt for polish words and missing camera/constraints （可直接用的工具）
- [templates/segment-package-template.md](templates/segment-package-template.md) — copy-ready bilingual segment package template （分段包模板）
- [templates/walking-sales-talk-template.md](templates/walking-sales-talk-template.md) — walking presenter, camera dollying backward （边走边录口播模板）
- [templates/fixed-camera-template.md](templates/fixed-camera-template.md) — locked-off camera, movement banned twice （固定机位模板）
- [templates/product-hero-template.md](templates/product-hero-template.md) — product toward the lens, material does the selling （产品特写模板）
- [checklist.md](checklist.md) — pre-delivery checklist （交付前检查清单）

## Structure — six steps, in order

1. **Overview** — one sentence: duration, aspect ratio, one take or cuts, point of view, subject.
2. **Camera** — position, height, movement, lens feel. Somewhere a person could physically stand.
3. **Timeline** — segment the clip (0–3s / 3–5s / 5–10s); one main change per segment.
4. **Subject** — verifiable detail (material, wear, texture); actions, not emotion adjectives.
5. **Light** — source and direction only. Plus one line of ambient sound.
6. **Constraints** — what must *not* appear. Constraints outperform praise.

Full method: [METHOD.md](METHOD.md)

## Three rules

1. **Halve the adjectives, double the concrete nouns.** Not "a majestic mountain" but "steep dark-grey rock faces, visible strata, snow sitting in the gullies".
2. **Add flaws on purpose.** Skin texture, worn clothing, hair blown loose, uneven light, a focus pull that misses and recovers.
3. **One acting subject per segment.** Big events queue on the timeline; they don't happen simultaneously.

## Case study: same author, two prompts, opposite results

**Worked — a train exits a tunnel into an alpine valley.** The prompt named a physical camera position (front window, cab height), segmented the timeline around a physical event (the exposure spike at the tunnel exit), placed snow only where snow actually stays (shaded gullies), and banned cinematic grading. The author kept this one.

![Frame from the train generation](assets/train-alps-1.jpg)
![Frame from the train generation](assets/train-alps-2.jpg)

**Failed — the Tibetan plateau at golden hour.** The prompt stacked `8K HDR`, `fine-art`, `breathtaking`, and gave the subject a "pure, radiant smile". No camera, no timeline, no flaws. The author's verdict: "感觉好假" — it feels fake. [Example 02](examples/02-tibetan-plateau.md) annotates the failure phrase by phrase and rewrites the same scene with this method.

## Examples

| # | File | What it shows |
|---|---|---|
| 01 | [Train → Alps, one take](examples/01-train-alps-one-take.md) | The success case, written in the method's structure |
| 02 | [Tibetan plateau](examples/02-tibetan-plateau.md) | The failure case, annotated, plus a full rewrite |
| 03 | [Iwai-style dusk](examples/03-iwai-dusk-street.md) | Two shots designed to cut together: a suburban street at dusk and an empty train-window shot, in the style of Shunji Iwai's films |
| 04 | [Walking sales talk](examples/04-walking-sales-talk.md) | A presenter walks toward camera through an outdoor farm, holding an unlabeled bottle; 3×15s segmented package with locked dialogue |
| 05 | [Fixed camera](examples/05-fixed-camera.md) | “Do not move the camera”: locked-off shot, movement banned in body and negative prompt, subject moves inside the frame |
| 06 | [Product hero](examples/06-product-hero.md) | Unlabeled bottle raised to the lens, red liquid translucent in daylight, fingertip tap, named defects banned twice |

The example prompts are representative prompts written with this method, in the method's structure — they are teaching artifacts, not verbatim generation logs.

Frames from the Iwai-style street shot:

![Frame from the Iwai-style street generation](assets/iwai-street-1.jpg)
![Frame from the Iwai-style street generation](assets/iwai-street-2.jpg)

## Author

Li Zicheng — written from hands-on generation work: prompting, watching the result fail, and figuring out which words caused it.

## License

MIT — see [LICENSE](LICENSE).
