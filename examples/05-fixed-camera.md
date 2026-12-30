# Example 05 — Fixed Camera (do not move the camera)

> Status: **teaching example.** Some briefs come with a hard instruction: 不要瞎运镜 — do not invent camera moves. This example shows how to write that so the generator obeys: lock the camera in the body, ban movement in the negative prompt, and let the subject do all the moving inside the frame. A representative prompt written with the method, not a verbatim generation log.

## The shape

15 seconds, vertical 9:16, one segment. A presenter stands in a farmyard in daylight, holding an unlabeled bottle, and talks to camera. The camera does not push in, pull back, pan, tilt, or zoom. The only motion in the frame is hers — and a slight handheld shake that says a person is holding the phone.

## Prompt (English)

**Overview:** 15 seconds, vertical 9:16, one continuous take. A woman stands in a farmyard in morning daylight, holding a bottle, talking straight into the camera.

**Camera:** Fixed camera, locked-off shot at eye level, medium shot, head-to-knees framing. The camera does not move: no push-in, no pull-back, no panning, no tilting, no zoom. Only a slight natural handheld micro-shake, as if a person is holding the phone still. She stays in the center of the frame; all movement happens inside the frame, not to the frame.

**Subject:** A woman around 30, hair tied up, a full figure with clear waist and hip curves, a fitted floral dress, red lipstick, real skin texture with visible pores. In her left hand, a square plastic bottle of deep red liquid, red cap, white sealing ring, no label, bottle neck and walls clean, liquid even, no bubbles, no red specks. She talks to the lens, raises the bottle to chest height, taps it twice with her right index finger, then lowers it and waves once. Natural gestures, correct hand structure, five fingers per hand, lip-sync accurate to the spoken line.

**Light:** Soft directional morning sunlight from the left, gentle shadows, true-to-life color grading, natural skin tones.

**Sound:** Her voice, faint farmyard ambience, no music.

**Locked line:** `0-15s: <exact script line>` — speak only this line; do not change, add, or drop a word.

**Negative prompt:** camera movement, push-in, pull-back, dolly, pan, tilt, zoom, crane shot, drone shot, CGI, 3D render, animation, cartoon, plastic skin, heavy beauty filter, distorted face, morphing identity, extra fingers, deformed hands, deformed bottle, bubbles in the bottle neck, red specks on the bottle wall, label, text, watermark, subtitles.

## 提示词（中文对照）

**总纲：** 15 秒，竖版 9:16，一镜到底。女生站在白天的养殖场院子里，手拿瓶子，对着镜头说话。

**摄影机：** 固定机位，平视，中景，头到膝盖取景。镜头不动：不推、不拉、不摇、不移、不变焦。只保留轻微自然手持晃动，像一个人举着手机站稳了拍。她始终在画框中间，所有动作都发生在画框里面，不动画框本身。

**主体：** 三十岁左右女人，头发盘起，身材丰满、腰臀曲线明显，碎花紧身连衣裙，红唇，皮肤毛孔真实。左手拿方形塑料瓶深红色液体、红盖白密封圈、无标签，瓶颈瓶壁干净，液体均匀，无气泡无红点。她对镜头说话，把瓶子举到胸口高度，右手食指敲两下瓶身，再放下招一次手。手部结构正确，口型与台词同步。

**光线：** 上午柔和的阳光从左侧打来，阴影柔和，色彩真实，肤色自然。

**声音：** 她的说话声， 轻微的院子环境声，不要音乐。

**台词锁定：** `0-15秒：<原稿台词逐字>`——只说这一句，不许改词、不许多说、不许少说。

**负面提示词：** 运镜，推镜头，拉镜头，摇镜，移镜，变焦，航拍，CGI，三维渲染，动画，卡通，塑料皮肤，重度美颜，脸部畸变，身份漂移，多余手指，手部畸形，瓶子变形，瓶颈气泡，瓶壁红点，标签，文字，水印，字幕。

## Why the double lock works

- **Saying “fixed camera” once is not enough.** Generators default to a slow push-in because their training footage does. The body states the lock positively (“the camera does not move”), enumerates the banned moves, and the negative prompt bans them again by name.
- **The micro-shake is deliberate.** A perfectly frozen frame reads as a render; a slight irregular handheld shake reads as a phone held by a person. Fixed does not mean tripod-dead.
- **Movement budget goes to the subject.** When the camera cannot move, the presenter's gestures carry the segment — which is why the action chain (raise, tap, lower, wave) is written as small continuous movements, one main action at a time.
