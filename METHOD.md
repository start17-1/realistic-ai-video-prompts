# The Method

## The formula

**Realism = concrete physical detail + imperfection + constraints.**
**Fakeness = stacked adjectives + polish words** (8K, HDR, "fine-art", "cinematic masterpiece").

A text-to-video model renders what you can verify in a frame. It cannot render "breathtaking". Every unverifiable word you spend pushes the output toward the model's generic idea of "pretty" — which is exactly the polished, plastic look people recognize as AI-generated.

## Structure — write the prompt in this order

1. **Overview, one sentence.** Duration, aspect ratio, one take or cuts, point of view, subject matter.
2. **Camera.** Position, height, movement (push-in, tracking, handheld micro-shake), lens feel. A camera that could physically exist, somewhere a person could stand.
3. **Timeline segments.** 0–3s / 3–5s / 5–10s. One main change per segment. Events queue up; they do not happen all at once.
4. **Subject.** Appearance as verifiable detail — material, wear, texture. Action as a chain of small continuous movements. Never write an emotion adjective; write the action that produces the emotion.
5. **Light.** Source and direction only ("sun low, from the left and behind"). Never "beautiful lighting".
6. **Ambient sound.** One sentence.
7. **Constraints.** Say what must *not* appear: no skin smoothing, no advertising look, no exaggerated filter. Constraints outperform praise.

## Three rules

1. **Halve the adjectives, double the concrete nouns.** Not "a majestic mountain" but "steep dark-grey rock faces, visible strata, snow sitting in the gullies".
2. **Add flaws on purpose.** Skin texture, worn clothing, hair blown out of place, uneven light, a focus pull that misses and recovers. Perfection is the tell.
3. **One acting subject per segment.** If three big things happen, they take turns on the timeline.

## The two cases this was distilled from

- **Train exiting a tunnel into the Alps** (author satisfied): won on a specific camera position, a segmented timeline, physical vocabulary (parallax, vibration, exposure), and zero polish words.
- **Tibetan plateau at golden hour** (author: "感觉好假" — "it feels fake"): lost on 8K / HDR / fine-art polish words, stacked adjectives, and a subject kept too clean — a "pure smile" instead of anything a face actually does.

Full worked versions of both, plus an Iwai-style pair of shots, are in [`examples/`](examples/).

---

# 方法原文（中文）

## 公式

真实感 ＝ 具体物理细节 ＋ 不完美 ＋ 约束；假感 ＝ 形容词堆砌 ＋ 精修词（8k/HDR/精美/大片感）。

## 结构（按顺序写）

1. 一句话总纲：时长、画幅、一镜到底还是分镜、视角、题材。
2. 摄影机：位置、高度、运动方式（推/移/手持微晃）、镜头感。
3. 时间轴分段：0-3s / 3-5s / 5-10s，每段只写一个主要变化。
4. 主体：外观写可验证的细节（材质、磨损、纹理），动作写连续小动作，不写情绪形容词，写产生情绪的动作。
5. 光线：只写光源和方向（夕阳从左后方、隧道出口光），不写"高级光影"。
6. 环境声：一句话。
7. 约束句：不要什么（不要磨皮、不要广告感、不要夸张滤镜）——约束比赞美有效。

## 三条铁律

- 形容词减半，具体名词加倍："壮观的山"不如"陡峭深灰岩壁、岩层纹理、局部积雪沟壑"。
- 主动加瑕疵：皮肤纹理、衣物磨损、头发被风吹乱、光线不均、镜头轻微失焦再合焦。
- 一段只给一个动作主体；多个大事件排队进时间轴。

## 对照（两条实际生成的片段）

- 列车条（满意）：赢在摄影机位置具体、时间轴分段、视差/震动等物理词、无精修词。
- 西藏条（评"好假"）：输在 8k/HDR/fine-art/纯净笑容等精修与形容词堆砌，人物太干净。

---

## Further reading / 进阶阅读

- [docs/dialogue-locking.md](docs/dialogue-locking.md) — 台词锁定：time-slot locking, plain-word constraints, verbatim diffs
- [docs/segmented-packages.md](docs/segmented-packages.md) — 分段包：3×15s / 4×15s structure, zero meta-annotations, requirement audits
- [docs/product-and-presenter.md](docs/product-and-presenter.md) — 产品与主持人：named defects, first-frame checks, batch differentiation
- [docs/professional-terms.md](docs/professional-terms.md) — 专业术语表：glossary with Chinese glosses, and the warning against stacking terms
- [docs/faq.md](docs/faq.md) — 常见问题：measurements ignored, face drift, changed lines, segmenting, first frames
- [examples/06-product-hero.md](examples/06-product-hero.md) — 产品特写示例：unlabeled bottle, translucency, fingertip tap
- [tools/README.md](tools/README.md) — 工具：check_dialogue.py 台词逐字核对，prompt_lint.py 提示词体检
- [templates/segment-package-template.md](templates/segment-package-template.md) — 可复制的分段包模板
- [templates/walking-sales-talk-template.md](templates/walking-sales-talk-template.md) — 边走边录口播模板
- [templates/fixed-camera-template.md](templates/fixed-camera-template.md) — 固定机位模板
- [templates/product-hero-template.md](templates/product-hero-template.md) — 产品特写模板
- [checklist.md](checklist.md) — 交付前检查清单
