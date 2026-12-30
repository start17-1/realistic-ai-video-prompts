# Professional Terms — a glossary that serves the physical detail

> **中文简介：** 专业提示词术语表：每个词给中文释义和适用场景。先说清警告：术语是给物理细节服务的，堆术语等于新版形容词堆砌——把“8K 大片感”换成一串摄影术语，假感不会消失，只会换个说法。

Professional camera and photography terms are useful because they name *verifiable* things: a shot size, a camera movement, a light direction. That is exactly the vocabulary the method wants. But they obey the same law as every other word in the prompt: a term that describes nothing physical in your frame is decoration, and stacked decoration is how “8K cinematic masterpiece” happened. Use the term when it pins down something real; skip it when it is there to sound professional.

## Image quality and realism

| Term | 中文释义 | Use it when |
|---|---|---|
| photorealistic live-action | 写实真人实拍质感 | The default opener for real-person footage; replaces “cinematic” |
| 4K detail | 4K 级细节 | You want fine texture resolved; useless without concrete surfaces to resolve |
| detailed skin texture / visible pores | 皮肤纹理细节 / 毛孔可见 | Close and medium shots of people; the anti-plastic-skin term |
| flyaway hair strands | 碎发、飞起的发丝 | Hair that looks lived-in instead of rendered |
| fabric weave and natural clothing folds | 布料纹理与自然衣物褶皱 | Clothing that should read as cloth, not painted on |
| true-to-life color grading | 真实色彩还原 | Banning the teal-and-orange advertising look |
| natural skin tones | 自然肤色 | People shots where filters usually push orange or porcelain |
| no text overlay / no watermark / no subtitles | 无文字叠加 / 无水印 / 无烧录字幕 | Anything whose text will be added in post |

## Shot size and angle

| Term | 中文释义 | Use it when |
|---|---|---|
| medium shot | 中景 | Presenter talking to camera; waist-up or knees-up |
| head-to-knees framing | 头到膝盖的取景 | Walking presenters; keeps gait and outfit visible |
| eye-level angle | 平视机位 | Sales talk and documentary feel; avoids heroic low angles |
| subject centered | 主体居中 | Vertical short-form where the viewer must not hunt for the subject |
| shallow depth of field | 浅景深 | Background should soften while the subject stays readable |
| background softly out of focus, subject tack sharp | 背景柔焦、主体锐利 | The paired phrase that makes shallow depth of field executable |

## Camera movement

| Term | 中文释义 | Use it when |
|---|---|---|
| tracking shot | 跟拍镜头 | Camera moves with the subject |
| camera dollies backward | 镜头后退移动 | Presenter walks toward camera while talking |
| gimbal-like movement | 云台般平稳的移动 | Smooth tracking without floating-drone feel |
| slight natural handheld micro-shake | 轻微自然手持微晃 | Phone-shot realism; the shake is small and irregular |
| fixed camera / locked-off shot | 固定机位 | The brief says do not move the camera (see [example 05](../examples/05-fixed-camera.md)) |

## Light

| Term | 中文释义 | Use it when |
|---|---|---|
| soft directional sunlight | 柔和的有方向的阳光 | Morning or late afternoon outdoors; names softness *and* direction |
| gentle shadows | 柔和的阴影 | Pair with soft light so the model does not add hard contrast |
| natural morning daylight | 上午自然光 | Outdoor daytime scenes that must not drift to golden hour |
| translucent liquid catching the daylight | 透光液体在日光下发亮 | Product hero moments with bottled liquids |
| clean highlights on the plastic | 塑料表面的干净高光 | Product surfaces that should look glossy, not greasy |

## People and performance

| Term | 中文释义 | Use it when |
|---|---|---|
| accurate human anatomy | 准确的人体结构 | Any visible hands; pair with the negative prompt |
| correct hand structure, five fingers per hand | 手部结构正确、每只手五指 | Product handling, pointing, counting gestures |
| natural walking gait and arm swing | 自然步态与摆臂 | Walking shots; stops the gliding-model walk |
| lip-sync accurate to the spoken line | 口型与台词同步 | Every speaking segment |
| eye contact with the lens | 与镜头对视 | Direct-to-camera sales talk |
| consistent character identity | 人物身份一致 | Segmented packages; same face, hairstyle, outfit every segment |

## Product moments

| Term | 中文释义 | Use it when |
|---|---|---|
| product hero moment | 产品高光时刻 | The beat where the product is raised toward camera and turned in the light |
| raised toward camera and slowly turned | 举向镜头并慢慢转动 | Showing a bottle or package without a cutaway |

## Negative prompt staples

| Term | 中文释义 | Bans |
|---|---|---|
| CGI, 3D render, animation, cartoon, illustration, painting | CGI/三维渲染/动画/卡通/插画/绘画 | The rendered look itself |
| plastic skin, heavy beauty filter | 塑料皮肤、重度美颜滤镜 | The polished-face default |
| distorted face, morphing identity | 脸部畸变、身份漂移 | Face drift across a segment |
| changing outfit | 衣服中途变化 | Wardrobe drift |
| extra fingers, deformed hands, deformed bottle | 多余手指、手部畸形、瓶子变形 | The visible anatomy and prop failures |
| blurry, low resolution | 模糊、低分辨率 | Soft, upscaled-looking output |
| label, text, watermark | 标签、文字、水印 | Generated text you would have to fix in post |

## The warning, again

Every term above earns its place by naming something a viewer could point at in the frame. The moment you paste six of them into a prompt whose scene has no described surfaces, no light direction, and no specific action, you have rebuilt the adjective stack with better vocabulary. Terms serve the physical detail; they do not replace it.
