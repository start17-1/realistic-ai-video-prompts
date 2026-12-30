# Product and Presenter — the details that get rejected

> **中文简介：** 产品与主持人的实操规则：已点名缺陷进每张首帧清单和负面词；发送前逐张目视检查首帧；精确文字/Logo 后期合成不进生成画面；同产品多条广告错开人物、发型、衣服、场景、动作；性感用具体外貌衣服描写，不用“性感”一词；三围数字对生成器无效。

Landscape prompts fail on adjectives. Product and presenter prompts fail on *specifics* — a bubble in the bottle neck, a wrong digit printed on the casing, the same woman in the same hairstyle across four ads that were supposed to look different. These rules come from that class of failure.

## Named defects go on every checklist, forever

Once a defect has been named — bubbles in a bottle neck, red specks on a bottle wall, crumbs on a product surface — it goes into:

- the prompt body of every later segment (“bottle neck and walls clean, liquid even, no bubbles, no red specks”),
- the negative prompt of every later segment,
- and the visual checklist for every first frame in that job.

Do not explain a defect back to the source photo (“it was in your picture”). The brief is for the clean product, not fidelity to an artifact of one photograph. A named defect that reappears is not bad luck; it is a checklist that was not carried forward.

## Look at every first frame before sending

Generate the still, then actually look at it — hands, face, product shape, printed details, background — before it goes to anyone. The failures that embarrass are visible ones: an extra finger, a deformed bottle, the named defect back again, a first frame that contradicts the prompt it is supposed to start. “Generated” is not “checked”, and a frame you have not looked at is not delivered.

## Exact text and logos are composited in post

Generators cannot be trusted with exact text, numbers, or logos. A printed model number, a price, a brand mark — one wrong digit and the asset is unusable, and the error is exactly the kind viewers screenshot.

- Keep generated frames free of required text: no labels, no printed numbers, no logos in the prompt, and ban them in the negative prompt.
- Composite the real text, numbers, and logo in editing, from the genuine artwork.
- If a reference photo shows printing you cannot verify, stop and verify it against the real product before writing it into a package. Unverified print details do not ship.

## A batch of ads for one product must differ

When several ads sell the same product, do not ship one template with the lines swapped. Differentiate every axis a viewer can see:

- **Person** — different age impression, face, build
- **Hairstyle** — long waves, straight hair, high ponytail, hair up
- **Clothing** — different outfits and colors
- **Scene** — different spots within the location, different time of day
- **Actions** — different gestures and product handling per segment

If two packages could be mistaken for the same shoot, they are not finished. Write the differentiation in from the start; it is much harder to retrofit after the first package sets the template.

## Describe attractiveness concretely; never write the adjective

Writing “sexy” （性感） in a prompt is the presenter version of writing “cinematic”: it asks for the model's generic idea, which reads as stock-photo fake and can also trip content filters. Write the concrete appearance instead — build, waist and hip curves, the actual clothing (a tight low-neck knit top, a fitted dress), makeup, lipstick color, hairstyle. Concrete description is both more effective and more controllable: you can dial it up or down by changing garments, which you cannot do with an adjective.

Two related facts worth knowing before you burn generations:

- **Body measurements in numbers do nothing.** Writing bust-waist-hip figures or a cup size into a prompt does not move the generator; it has no ruler. The reference image locks the build far more than any number.
- **A reference image locks the build.** If every generation comes back with the same figure, that is the reference doing its job. Changing the figure means changing the reference, not adding numbers.
