# Example 02 — Tibetan Plateau at Golden Hour (the one that looked fake)

> Status: **failure case.** The author's verdict on this generation: "感觉好假" — "it feels fake."
> Note: the "original-style prompt" below is a *representative prompt written in the style that produced the fake result*, reconstructed for teaching purposes — not a verbatim copy of the original generation prompt. The rewrite follows this repository's method.

## The original-style prompt (what went wrong)

> A breathtaking 8K HDR cinematic fine-art shot of the Tibetan plateau at golden hour, a beautiful Tibetan girl with a pure, radiant smile standing among stunning snow-capped mountains, pristine prayer flags fluttering in golden light, ultra-detailed, masterpiece quality.

## Annotation — where the fakeness comes from / 逐条标注：假在哪

| Phrase | Problem |
|---|---|
| `8K HDR`, `ultra-detailed`, `masterpiece quality` | Polish words. They tell the model to make a *render*, not a *recording*. The result is plastic-smooth. |
| `breathtaking`, `stunning`, `beautiful`, `pristine` | Adjective stacking. None of these can be verified in a frame; the model answers them with generic prettiness. |
| `a pure, radiant smile` | An emotion adjective instead of an action. Real faces don't hold a "radiant smile" at a camera that isn't there. |
| `golden light` everywhere | Light with no source and no direction reads as a filter, not as weather. |
| No camera, no timeline, no flaws | Nothing anchors the shot in a physical place, so the model fills the vacuum with stock-photo Tibet. |

中文对照：
- `8K/HDR/精美` 这类精修词等于直接命令模型"给我一张渲染图"，结果就是塑料感。
- "壮观的、绝美的、纯净的"全是无法在一帧画面里验证的形容词，模型只能回以模板化的漂亮。
- "纯净的笑容"是情绪形容词，不是动作；真人不会对着不存在的镜头保持这种笑。
- 光没有光源、没有方向，就成了滤镜而不是天气。
- 没有摄影机、没有时间轴、没有任何瑕疵，画面没有物理落点。

## The rewrite (same scene, this method) / 按方法改写

**Overview:** 10 seconds, one take, handheld feel. A young Tibetan woman stands at the edge of a dirt road on the plateau in the late afternoon; the camera is a bystander, not a portrait session.

**Camera:** At chest height, about four meters away, slight handheld sway. Focus hunts once, briefly, when she turns her head.

**Timeline:**
- 0–4s: She stands side-on to the camera, holding the strap of a worn canvas bag with both hands, looking at the road, not at the camera.
- 4–7s: Wind picks up. Loose strands of hair blow across her face; she raises one hand to push them back, squinting against the low sun.
- 7–10s: A truck passes far behind her on the road, raising a low trail of dust. She glances at it, then back.

**Subject:** Sun-darkened skin with visible texture, a faded red jacket with a scuffed cuff, one sleeve slightly longer than the other. Prayer flags on a pole behind her are sun-bleached and tangled, not arranged.

**Light:** Sun low from the left, slightly behind her. One side of her face is in shadow. No fill light.

**Sound:** Wind, distant truck engine, flag fabric snapping irregularly. No music.

**Constraints:** No skin smoothing, no advertising look, no saturated filter, no slow motion, no direct smile at the camera.

中文对照：

**总纲：** 10 秒，一镜到底，带手持感。一位年轻藏族姑娘站在高原土路边，傍晚；摄影机是路人视角，不是写真拍摄。

**摄影机：** 胸口高度，距离约四米，轻微手持晃动。她转头时焦点短暂丢失又合上。

**时间轴：**
- 0–4 秒：她侧对镜头，双手抓着磨旧的帆布包带，看着路，不看镜头。
- 4–7 秒：风变大。碎发吹到脸上，她抬起一只手拨开，逆着低角度的太阳眯起眼。
- 7–10 秒：一辆卡车从她身后远处驶过，扬起低低的尘土。她瞥了一眼，又收回视线。

**主体：** 皮肤被晒成深色、纹理可见；红色外套已经褪色，袖口磨破，一只袖子比另一只略长。她身后经幡被晒得发白、缠成一团，不是整齐摆拍的。

**光线：** 太阳很低，从左侧偏后方来。她半边脸在阴影里。没有补光。

**声音：** 风声、远处卡车引擎声、经幡布不规则地啪啪响。不要音乐。

**约束：** 不要磨皮、不要广告感、不要饱和滤镜、不要慢动作、不要对着镜头笑。
