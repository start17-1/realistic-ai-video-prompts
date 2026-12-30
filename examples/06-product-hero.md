# Example 06 — Product Hero: the Unlabeled Bottle

> Status: **teaching example.** A generalized, anonymized version of a
> recurring job shape: one presenter, one unlabeled bottle, fifteen seconds
> where the product comes toward the lens and the material does the selling.
> The spoken line is a placeholder — in a real package it is the exact
> script line, locked to its time slot (see
> [../docs/dialogue-locking.md](../docs/dialogue-locking.md)). This is a
> representative prompt written with the method, not a verbatim generation
> log.

## The shape

15 seconds, vertical 9:16, one segment. Outdoors in daylight, because the
whole point is translucency: deep red liquid glowing when the sun passes
through it. No table, no props, no text on the bottle — precise text and
logos are composited in post, never generated (see
[../docs/product-and-presenter.md](../docs/product-and-presenter.md)).

## Product, presenter, scene, camera

**Product (clean state):** A square plastic bottle of deep red liquid, red
screw cap, white sealing ring under the cap, no label anywhere. Bottle
neck and walls perfectly clean, liquid even and uniform, no bubbles, no
red specks or splashes, no suspended particles.

**Presenter:** A woman around 30, long wavy hair, a tight off-white knit
top, red lipstick. Real skin texture with visible pores, flyaway hairs,
correct hand structure, five fingers per hand.

**Scene and light:** Outdoors beside a wire fence, background softly out
of focus. Morning daylight from her left, so when the bottle turns, light
passes through the liquid instead of bouncing off the plastic.

**Camera:** Vertical 9:16, photorealistic live-action, close-up at eye
level, shallow depth of field — bottle tack sharp, background soft. Fixed
camera with slight handheld micro-shake. The product moves; the camera
mostly does not.

## The shot (0–15s)

**First frame:** She holds the bottle at chest height in her left hand,
angled so daylight already passes through the red liquid. She looks into
the lens. Background fence and dry grass, out of focus.

**Prompt body:** [Presenter + scene + camera as above.] She raises the
bottle toward the lens until it fills the left half of the frame, slowly
turning it so the translucent red liquid catches the daylight with clean
highlights on the plastic. Her right index finger taps the bottle body
twice — a solid, real sound. She holds it still for the last beat, still
looking at the camera, and smiles. Lip-sync accurate to the spoken line,
eye contact with the lens.

**Locked line:** `0-15s: <exact script line — what it is and why it is real>`
Constraint, in plain words: speak only this line; do not change, add, or
drop a word.

**Negative prompt:** CGI, 3D render, animation, cartoon, plastic skin,
heavy beauty filter, distorted face, morphing identity, extra fingers,
deformed hands, deformed bottle, bubbles in the bottle neck, red specks
on the bottle wall, particles in the liquid, label, text, logo, watermark,
subtitles.

## Why this shape works

- **Translucency is verifiable.** “Premium quality” renders as a polished
  advertisement; “daylight passing through red liquid” renders as light
  passing through red liquid. The material sells itself because the prompt
  describes physics, not praise.
- **The tap is a reality proof.** A fingertip tapping the bottle gives the
  model a sound, a contact point, and a reason the bottle must be solid —
  three concrete things instead of one adjective.
- **Defects are banned by name, twice.** Bubbles, specks, and particles are
  named in the product paragraph (clean state) and again in the negative
  prompt. A defect named once drifts back; named in both places, and
  eye-checked in the first frame, it stays out.
- **One action chain, in order.** Raise → turn → tap → hold. The events
  queue on the timeline instead of competing, and the speech rides on top
  of a simple, predictable movement.

## 结构说明（中文）

15 秒竖版，一段。户外白天，无标签方形瓶举近镜头慢慢转动，深红液体透光，
指尖敲瓶身两下，最后停住。产品按干净状态写：瓶颈瓶壁干净、液体均匀、
无气泡无红点无颗粒，已点名缺陷正文和负面词双写。固定机位加轻微手持晃，
近景浅景深，产品清晰背景虚化。台词示例中用占位符，真实包里换成原稿逐字锁定。
精确文字和 Logo 后期合成，不进生成画面。
