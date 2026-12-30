# Segment Package Template / 分段提示词包模板

Copy this file, fill every field, delete these instructions. / 复制本文件，填满每个字段，删掉本行说明。

---

# <Title / 包名> — <total seconds>s Prompt Package (<segments> × 15s, vertical 9:16)

Production notes (do not paste into the generator) / 制作备注（不粘进生成器）:
- Dialogue is locked word for word from the source script. / 台词照原稿逐字锁定。
- Product, exactly as in the reference photo: <shape, color, cap, label or no label, clean state, named defects banned>. / 产品照参考图：<形状、颜色、盖子、有无标签、干净状态、已点名缺陷>。
- Setting: <location, time of day, background activity>. / 场景：<地点、时段、背景活动>。
- Manually select 9:16 in the generator. / 生成器里手动选 9:16。
- Reference images for every segment: character reference + product photo. / 每段参考图：人物定妆图 + 产品图。

Character (same person in every segment) / 人物（全程同一个人）:
<age impression, hairstyle, build in concrete terms, outfit, makeup. Real skin texture, flyaway hairs, natural clothing folds.> / <年龄感、发型、具体身材描写、衣服、妆容。皮肤毛孔真实、碎发、衣服褶皱自然。>

Scene (same location in every segment) / 场景（全程同一地点）:
<location, path or standing spot, background, light source and direction.> / <地点、站位或行走路线、背景、光源和方向。>

Camera (same in every segment) / 机位（全程一致）:
<vertical 9:16, photorealistic live-action, shot size, angle, movement or fixed lock, framing.> / <竖版 9:16、真人实拍质感、景别、角度、运动方式或固定机位、取景范围。>

## Segment 1 / 第 1 段 (0–15s)

First frame / 首帧： <one sentence: who, where, holding what, background, light> / <一句话：谁、在哪、拿什么、背景、光线>

Prompt body / 提示词正文：
<overview + camera + character + one main action + light. Only what the model can execute; no notes for humans.> / <总纲+机位+人物+一个主要动作+光线。只写模型能执行的画面动作声音，不写给人看的说明。>

Speak only the line below. Do not change the words, do not add words, do not drop words. Read it exactly as written, not one word different. / 只说下面这一句，不许改词，不许多说，不许少说，照着念就行，一个字都不许改：
0-15s: <exact script line> / <原稿台词逐字>

Negative prompt / 负面提示词： CGI, 3D render, animation, cartoon, plastic skin, heavy beauty filter, distorted face, morphing identity, changing outfit, extra fingers, deformed hands, <named defects>, <must-not-appear items>, label, text, watermark, subtitles

## Segment 2 / 第 2 段 (15–30s)

First frame / 首帧： <...>

Prompt body / 提示词正文：
<same character paragraph verbatim; new single main action> / <人物段落逐字重复；换一个新的主要动作>

Speak only the line below. Do not change the words, do not add words, do not drop words. Read it exactly as written, not one word different. / 只说下面这一句，不许改词，不许多说，不许少说，照着念就行，一个字都不许改：
15-30s: <exact script line> / <原稿台词逐字>

Negative prompt / 负面提示词： <same as segment 1> / <同第 1 段>

## Segment 3 / 第 3 段 (30–45s)

First frame / 首帧： <...>

Prompt body / 提示词正文：
<same character paragraph verbatim; closing action> / <人物段落逐字重复；收尾动作>

Speak only the line below. Do not change the words, do not add words, do not drop words. Read it exactly as written, not one word different. / 只说下面这一句，不许改词，不许多说，不许少说，照着念就行，一个字都不许改：
30-45s: <exact script line> / <原稿台词逐字>

Negative prompt / 负面提示词： <same as segment 1> / <同第 1 段>

Generation order (do not paste into the generator) / 生成顺序（不粘进生成器）:
Confirm the character reference first, then generate segments in order. Attach the character reference and product photo to every segment; manually select 9:16. / 先确认定妆图，再按顺序生成每段。每段挂人物定妆图和产品图，手动选 9:16。
