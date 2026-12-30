# Example 04 — Walking Sales Talk at an Outdoor Farm

> Status: **teaching example.** A generalized, anonymized version of a recurring job shape: a presenter walks toward camera through an outdoor farm, holding an unlabeled bottle, talking the whole time. The spoken lines are shown as placeholders — in a real package each placeholder is replaced by the exact script line, locked to its time slot (see [../docs/dialogue-locking.md](../docs/dialogue-locking.md)). This is a representative prompt written with the method, not a verbatim generation log.

## The shape

45 seconds, vertical 9:16, three segments of 15 seconds. One presenter, one product, one location, daylight. The camera stays in front of her and moves backward as she walks and talks. No table, no crate, no box anywhere — everything the viewer needs is in her hand.

## Character and scene (repeated verbatim in every segment)

**Character:** A woman around 30, long wavy hair past her shoulders, a full figure with clear waist and hip curves, a tight off-white low-neck knit top with tight light-blue jeans, refined makeup, red lipstick. Real skin texture with visible pores, a few flyaway hairs, natural clothing folds.

**Scene:** An outdoor farm in morning daylight. She walks slowly along a dirt path beside a wire-mesh fence. Behind the fence, animals walk and graze. Dry grass, trees in the distance, soft directional sunlight, gentle shadows.

**Camera:** Vertical 9:16, photorealistic live-action, medium shot at eye level, head-to-knees framing. The camera dollies backward in front of her in a smooth tracking shot, gimbal-like movement with slight natural handheld micro-shake. She stays centered. Shallow depth of field: background animals softly out of focus, subject tack sharp. No zoom, no panning away.

**Product:** A square plastic bottle of deep red liquid, red cap, white sealing ring, no label. Bottle neck and walls clean, liquid even, no bubbles, no red specks.

## Segment 1 (0–15s) — hook

**First frame:** She walks along the dirt path beside the fence, bottle in her left hand at waist height, animals moving behind the fence, bright daylight.

**Prompt body:** [Character + scene + camera as above.] She looks into the lens and talks, points her right index finger at the camera once, then pats her own chest. Lip-sync accurate to the spoken line, eye contact with the lens, natural walking gait.

**Locked line:** `0-15s: <exact script line one — hook, roughly 50–60 characters>`
Constraint, in plain words: speak only this line; do not change, add, or drop a word.

**Negative prompt:** CGI, 3D render, animation, cartoon, plastic skin, heavy beauty filter, distorted face, morphing identity, changing outfit, extra fingers, deformed hands, deformed bottle, table, wooden crate, cardboard box, night, bubbles in the bottle neck, red specks on the bottle wall, label, text, watermark, subtitles.

## Segment 2 (15–30s) — demonstration

**First frame:** Still walking, she raises the bottle closer to the camera and slowly turns it, right index finger tapping the bottle body, animals moving in the background.

**Prompt body:** [Character + scene + camera as above.] A product hero moment: the bottle comes toward the lens, the translucent red liquid catches the daylight with clean highlights on the plastic. She taps the bottle twice with her right index finger while talking.

**Locked line:** `15-30s: <exact script line two — demonstration>`
Same plain constraint sentence as segment 1.

**Negative prompt:** Same as segment 1.

## Segment 3 (30–45s) — close

**First frame:** Still walking, bottle in her left hand, right hand raised showing five fingers, then waving at the camera.

**Prompt body:** [Character + scene + camera as above.] She shows five fingers, then waves with a smile to close. The walk, the background animals, and the daylight do not change.

**Locked line:** `30-45s: <exact script line three — offer and close>`
Same plain constraint sentence as segment 1.

**Negative prompt:** Same as segment 1.

## Why this shape works

- **Walking solves the static-presenter problem** without camera tricks: the background moves, the animals move, the light on her face changes — the frame is alive while the shot stays simple.
- **One main action per segment** (point and pat / raise and tap / count and wave) leaves the speech room to land.
- **The product is described by its clean state**, including the named defects banned in both body and negative prompt.
- **Identity is locked three ways**: same reference image attached to every segment, same character paragraph verbatim, `consistent character identity` backed by `morphing identity` in the negative prompt.

## 结构说明（中文）

45 秒竖版，3 段 × 15 秒。女生在户外养殖场沿围栏边土路往前走、边走边对镜头口播，手拿无标签瓶，背景动物走动，白天自然光，镜头在前方后退跟拍。每段一个主要动作，台词按时间段锁定（示例中用占位符，真实包里换成原稿逐字），负面词包含已点名缺陷和桌子/木箱/纸箱。人物段落三段逐字重复，每段挂同一定妆参考图防脸漂移。
