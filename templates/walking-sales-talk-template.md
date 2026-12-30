# Walking Sales Talk Template / 边走边录口播模板

Copy this file, fill every `<field>`, delete these instructions.
复制本文件，填满每个 `<字段>`，删掉本行说明。
Worked example / 完整示例： [../examples/04-walking-sales-talk.md](../examples/04-walking-sales-talk.md)

---

# <Title / 包名> — <45>s Walking Sales Talk (<3> × 15s, vertical 9:16)

Production notes (do not paste into the generator) / 制作备注（不粘进生成器）:
- Dialogue locked word for word from the source script; verify with
  `python3 tools/check_dialogue.py original.txt package.txt` before delivery.
  / 台词照原稿逐字锁定，交付前用 check_dialogue.py 核对。
- Product exactly as in the reference photo: <shape, color, cap, label or
  no label, clean state, named defects banned>.
  / 产品照参考图：<形状、颜色、盖子、有无标签、干净状态、已点名缺陷>。
- No table, no crate, no box — everything is in the presenter's hand.
  / 没桌子没木箱没纸箱，东西全在主持人手里。
- Manually select 9:16. Attach character reference + product photo to
  every segment. / 手动选 9:16，每段挂人物定妆图和产品图。

Character (same person, paragraph repeated verbatim in every segment) /
人物（同一个人，段落每段逐字重复）:
<age impression, hairstyle, build in concrete terms, outfit, makeup.
Real skin texture with visible pores, flyaway hairs, natural clothing folds.>
/ <年龄感、发型、具体身材描写、衣服、妆容。皮肤毛孔真实、碎发、衣服褶皱自然。>

Scene (same location in every segment) / 场景（全程同一地点）:
<outdoor location, walking path, what moves in the background, time of day,
light source and direction.> / <户外地点、行走路线、背景什么在动、时段、
光源和方向。>

Camera (same in every segment) / 机位（全程一致）:
Vertical 9:16, photorealistic live-action, medium shot at eye level,
head-to-knees framing. The presenter walks forward talking to camera; the
camera dollies backward in front of her in a smooth tracking shot,
gimbal-like movement with slight natural handheld micro-shake. She stays
centered. Shallow depth of field, background softly out of focus, subject
tack sharp. No zoom, no panning away.
竖版 9:16，真人实拍质感，中景平视，头到膝取景。主持人往前走边对镜头口播，
镜头在前方后退跟拍，轻微手持晃动，人物始终居中。浅景深，背景虚化，
主体清晰。不推拉变焦，不摇开。

## Segment 1 / 第 1 段 (0–15s) — hook / 开场

First frame / 首帧： <walking on the path, product in <left/right> hand at
waist height, background activity, daylight> / <走在路上，产品在<左/右>手
腰部高度，背景活动，白天光线>

Prompt body / 提示词正文：
<character + scene + camera paragraphs, then one main action: point at the
camera once, pat chest> / <人物+场景+机位段落，然后一个主要动作：
朝镜头点一下、拍胸口> Lip-sync accurate to the spoken line, eye contact
with the lens, natural walking gait. / 口型对准台词，看镜头，走路姿态自然。

Speak only the line below. Do not change the words, do not add words, do
not drop words. Read it exactly as written, not one word different. /
只说下面这一句，不许改词，不许多说，不许少说，照着念就行，一个字都不许改：
0-15s: <exact script line — hook, ~50–60 characters> / <原稿台词逐字——开场>

Negative prompt / 负面提示词： CGI, 3D render, animation, cartoon, plastic
skin, heavy beauty filter, distorted face, morphing identity, changing
outfit, extra fingers, deformed hands, deformed product, table, wooden
crate, cardboard box, night, <named defects>, label, text, watermark,
subtitles

## Segment 2 / 第 2 段 (15–30s) — demonstration / 展示

First frame / 首帧： <still walking, product raised closer to camera,
slowly turning, finger tapping it> / <继续走，产品举近镜头慢慢转动，
手指敲产品>

Prompt body / 提示词正文：
<character + scene + camera verbatim; product hero moment: product toward
the lens, material catches the daylight, tap twice while talking> /
<人物+场景+机位逐字重复；产品特写时刻：产品朝镜头，材质透光，
边说边敲两下>

Speak only the line below. Do not change the words, do not add words, do
not drop words. Read it exactly as written, not one word different. /
只说下面这一句，不许改词，不许多说，不许少说，照着念就行，一个字都不许改：
15-30s: <exact script line — demonstration> / <原稿台词逐字——展示>

Negative prompt / 负面提示词： <same as segment 1> / <同第 1 段>

## Segment 3 / 第 3 段 (30–45s) — close / 收尾

First frame / 首帧： <still walking, product in hand, other hand counting
or waving> / <继续走，手拿产品，另一只手比数字或招手>

Prompt body / 提示词正文：
<character + scene + camera verbatim; closing action: show fingers, wave
with a smile; walk, background, daylight unchanged> /
<人物+场景+机位逐字重复；收尾动作：比手指、笑着招手；
走路、背景、光线不变>

Speak only the line below. Do not change the words, do not add words, do
not drop words. Read it exactly as written, not one word different. /
只说下面这一句，不许改词，不许多说，不许少说，照着念就行，一个字都不许改：
30-45s: <exact script line — offer and close> / <原稿台词逐字——收尾>

Negative prompt / 负面提示词： <same as segment 1> / <同第 1 段>

Generation order (do not paste) / 生成顺序（不粘进生成器）:
Confirm the character reference first, generate segments in order, check
each first frame by eye for named defects before sending.
先确认定妆图，按顺序生成，每张首帧发送前目视检查已点名缺陷。
