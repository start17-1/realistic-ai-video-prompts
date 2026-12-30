# Dialogue Locking — making the model say the exact words

> **中文简介：** 台词锁定的四条做法：每句台词锁到具体时间段；约束用大白话，一句“不许改词”胜过堆约束词；交付前逐字核对；说话段只保留一个主要动作。

When a clip has spoken lines, the picture is only half the job. The other half is that the words come out exactly as written — not paraphrased, not padded, not missing the last three characters. Unlocked lines are where generators improvise: they merge sentences, swap synonyms, and garble the ending. This page is how to lock them down.

## 1. Lock every line to a time slot

Do not hand the model a paragraph and hope. Split the script by segment and bind each line to its seconds:

```
0-15s: <line one, exactly as written>
15-30s: <line two, exactly as written>
30-45s: <line three, exactly as written>
```

Size each line to its slot before you write anything else. As a working estimate, normal spoken delivery runs about 3.5–4 Chinese characters per second, so a 15-second segment comfortably holds roughly 50–60 characters. If a line is much longer than its slot, the model will rush, swallow syllables, or cut the tail. Fix that by re-segmenting, not by writing “speak faster” — a rushed line is where garbling starts. If the script owner says the words cannot be cut, keep the words and add a segment.

## 2. The constraint is one plain sentence

Write the constraint the way you would say it to a person:

> Speak only the line below. Do not change the words, do not add words, do not drop words. Read it exactly as written, not one word different.
>
> 只说下面这一句，不许改词，不许多说，不许少说，照着念就行，一个字都不许改。

That one plain sentence outperforms a stack of elaborate constraint wording. Piling up phrases like “verbatim fidelity”, “zero deviation”, “character-level exactness” spends prompt attention on meta-language the model cannot act on, and crowds out the physical detail that actually shapes the frame. Plain words are executable; jargon about exactness is not. This is the same rule as the main method — concrete and verifiable beats impressive-sounding — applied to speech.

## 3. Verify verbatim before delivery

Never trust your own copy-paste. Before a package leaves your hands, check mechanically:

- Extract every locked line from the package and diff it against the source script, line by line.
- A line that cannot be read clearly in the source is marked “to confirm” — never guessed, never silently polished into something plausible.
- If the script owner later sends a revised final version, that version wins; re-run the diff against it, not against your memory of the old one.

A tiny script that pulls the `0-15s:` lines out of the package and compares them with the source lines takes minutes to write and catches the exact class of error — one changed character — that eyes slide over.

## 4. One main action per speaking segment

Speech competes with action. If the presenter walks, turns, picks something up, points, and waves while delivering a long line, something gives — usually the words. Keep each speaking segment to one main action (hold the product up, tap it twice, wave at the end), and check that the first frame agrees with the prompt: the object the line talks about should already be in hand, in the position the prompt describes. Simple action, matching first frame, locked line — that combination is what survives generation.

## Summary

| Rule | Why |
|---|---|
| One line per time slot, sized to fit | Unlocked paragraphs get improvised; oversized lines get rushed and garbled |
| One plain constraint sentence | Executable words beat stacked meta-jargon |
| Mechanical verbatim diff before delivery | One changed character is invisible to eyes, obvious to a diff |
| One main action while speaking | Action and speech compete; the words lose first |
