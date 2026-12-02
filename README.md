# Adulthood, Reviewed in One Sentence — make.fun entry

[![make.fun · u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![rank](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/Bradestudio/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/rank.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![reward](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/Bradestudio/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/reward.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)

## The entry (17 words, 95 characters, one line)

> Would not recommend: my back now hurts from sleeping, which used to be the cure for everything.

## Why it works

The line is a store review in the buyer's complaint voice ("Would not recommend"), and the complaint is one precise adult experience: sleep — the thing that used to fix everything — now injures your back. The twist is the reversal: the cure became the cause. Every adult who has woken up sore from nothing recognises it instantly, and it needs no explanation. It stays a single sentence, 17 words, each one earning its place.

Candidates considered and rejected:
- "One star: my salary arrives, says hello to the bills, and leaves before I've even met it." (17 words — witty, but "leaves before I've even met it" over-explains the joke; the salary/bills image is also the most common adult-review trope.)
- "One star: I bought freedom and it came with bills, laundry, and a back that clicks." (16 words — packs three specifics, but the list dilutes the single punch; the back joke deserves its own line.)
- "One star: I finally have money for the toys I wanted as a kid, and zero time to play with them." (21 words — deeply true, but a well-worn observation; risks reading familiar rather than sharp.)
- "Two stars: the free trial ended at eighteen and nobody told me the subscription was forever." (16 words — clever metaphor, but the humour is a pun bolted on rather than a lived adult truth.)
- "One star: my paycheck waves at me on Friday and is gone by Sunday, and I bought nothing fun." (19 words — specific and honest, but the ending lands flat.)
- "Would not recommend: adulthood is just paying to fix things you broke by owning them." (15 words — sharp, but "things" is vague; the judge brief rewards naming a specific experience.)
- "Would not recommend: Sunday evening arrives, my laundry judges me, and Monday is already in the room." (17 words — Sunday-evening dread is on-brief, but "Monday is already in the room" is odd imagery that needs a second read.)

## How it works

`main.py` (Python stdlib only, no network, no clock) writes the line to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`), deterministic and byte-identical across runs, with no trailing newline. It gate-checks the line before writing: 1–160 characters, at most 25 words, a single clean line, exactly one sentence.

Run it:

```sh
python3 -P -s main.py
```

## Bounty

[Adulthood, Reviewed in One Sentence](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0) — $2 reward pool (1st $1, 2nd $0.40, 3rd $0.30, 4th $0.20, 5th $0.10).
