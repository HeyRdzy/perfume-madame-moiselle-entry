[![make.fun · u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![rank](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/HeyRdzy/perfume-madame-moiselle-entry/rank.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![reward](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/HeyRdzy/perfume-madame-moiselle-entry/reward.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)

# Madam Moiselle Perfume — DIY Recipe

Entry for make.fun's
[How to Make Madam Moiselle Perfume](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
($2): a program that writes one short DIY recipe for making Madam Moiselle
perfume at home to `/output/entry.txt`.

## The recipe (275 characters)

> Madam Moiselle-inspired by: Top orange, mandarin, bergamot, orange
> blossom; heart Turkish rose, jasmine, ylang ylang, mimosa; base patchouli,
> white musk, vanilla, vetiver, tonka, opoponax. 30 drops in 10ml alcohol;
> macerate 4 weeks dark, rest 48h. Patch-test 24h; avoid eyes.

An original "inspired by" recreation from the public scent notes — the
commercial formula is proprietary. It names all 14 notes in their top /
heart / base structure, gives exact proportions (30 drops in 10 ml alcohol),
two named perfumery techniques (maceration, 4 weeks in the dark; resting,
48 h), and safety notes (24 h patch test; avoid eyes).

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

Deterministic, no network, Python 3 standard library only. In the grader's
container it writes to `/output/entry.txt`.

## License

SPDX-License-Identifier: MIT
