# Fixed Camera Template / 固定机位模板

Copy this file, fill every `<field>`, delete these instructions.
复制本文件，填满每个 `<字段>`，删掉本行说明。
Worked example / 完整示例： [../examples/05-fixed-camera.md](../examples/05-fixed-camera.md)

Use this when the client says “do not move the camera” — or when speech
matters more than movement. The lock is written twice: positively in the
body, and as banned movement in the negative prompt.
客户说“不要瞎运镜”时用这个，或者台词比运动重要时用。锁定写两遍：
正文正面写死，负面词再禁一遍运镜。

---

# <Title / 包名> — <total seconds>s Fixed Camera (<segments> × 15s, vertical 9:16)

Production notes (do not paste into the generator) / 制作备注（不粘进生成器）:
- Camera locked for the whole package; the subject moves inside the frame,
  the frame does not move. / 全程固定机位，人物在画框内移动，画框不动。
- Dialogue locked word for word; verify with
  `python3 tools/check_dialogue.py original.txt package.txt`.
  / 台词逐字锁定，用 check_dialogue.py 核对。
- Manually select 9:16. Attach character reference + product photo to
  every segment. / 手动选 9:16，每段挂人物定妆图和产品图。

Character (same person, paragraph repeated verbatim) / 人物（同一个人，段落逐字重复）:
<age impression, hairstyle, build in concrete terms, outfit, makeup.
Real skin texture, flyaway hairs, natural clothing folds.> /
<年龄感、发型、具体身材描写、衣服、妆容。皮肤毛孔真实、碎发、衣服褶皱自然。>

Scene (same location, same standing spot) / 场景（同一地点、同一站位）:
<location, where the presenter stands, background elements that stay put,
light source and direction.> / <地点、站位、背景固定元素、光源和方向。>

Camera (locked, same in every segment) / 机位（锁死，每段一致）:
Vertical 9:16, photorealistic live-action, medium shot at eye level.
Fixed camera on a tripod position, locked-off shot: no push-in, no
pull-back, no pan, no tilt, no zoom, no tracking. Only a slight natural
handheld micro-shake so the frame feels filmed, not rendered. The
presenter stays in the same part of the frame; all movement is hers.
竖版 9:16，真人实拍质感，中景平视。固定机位：不推、不拉、不摇、不移、
不变焦、不跟拍。只保留轻微手持晃动，让画面像拍的不是渲染的。
主持人始终在画框同一位置，动的全是她。

## Segment 1 / 第 1 段 (0–15s)

First frame / 首帧： <presenter in position, product already in hand the
way the line describes, background, light> / <主持人就位，产品已按台词
描述拿在手里，背景，光线>

Prompt body / 提示词正文：
<character + scene + camera paragraphs, then ONE main action — speaking
segments get one action only> / <人物+场景+机位段落，然后一个主要动作——
说话段只给一个动作> Lip-sync accurate, eye contact with the lens. /
口型对准台词，看镜头。

Speak only the line below. Do not change the words, do not add words, do
not drop words. Read it exactly as written, not one word different. /
只说下面这一句，不许改词，不许多说，不许少说，照着念就行，一个字都不许改：
0-15s: <exact script line> / <原稿台词逐字>

Negative prompt / 负面提示词： camera movement, push-in, pull-back, pan,
tilt, zoom, tracking shot, dolly, crane shot, CGI, 3D render, animation,
cartoon, plastic skin, heavy beauty filter, distorted face, morphing
identity, changing outfit, extra fingers, deformed hands,
<named defects>, label, text, watermark, subtitles

## Segment 2 / 第 2 段 (15–30s)

First frame / 首帧： <same position, new single action starting pose> /
<同一站位，新动作的起始姿势>

Prompt body / 提示词正文：
<character + scene + camera verbatim; one new main action> /
<人物+场景+机位逐字重复；换一个新的主要动作>

Speak only the line below. Do not change the words, do not add words, do
not drop words. Read it exactly as written, not one word different. /
只说下面这一句，不许改词，不许多说，不许少说，照着念就行，一个字都不许改：
15-30s: <exact script line> / <原稿台词逐字>

Negative prompt / 负面提示词： <same as segment 1 — camera movement stays
banned> / <同第 1 段，运镜继续禁>

## Segment 3 / 第 3 段 (30–45s)

First frame / 首帧： <same position, closing pose> / <同一站位，收尾姿势>

Prompt body / 提示词正文：
<character + scene + camera verbatim; closing action, smile, wave> /
<人物+场景+机位逐字重复；收尾动作，笑，招手>

Speak only the line below. Do not change the words, do not add words, do
not drop words. Read it exactly as written, not one word different. /
只说下面这一句，不许改词，不许多说，不许少说，照着念就行，一个字都不许改：
30-45s: <exact script line> / <原稿台词逐字>

Negative prompt / 负面提示词： <same as segment 1> / <同第 1 段>

Generation order (do not paste) / 生成顺序（不粘进生成器）:
Confirm the character reference first, generate in order, eye-check every
first frame for named defects and for position drift before sending.
先确认定妆图，按顺序生成，每张首帧目视检查已点名缺陷和站位漂移。
