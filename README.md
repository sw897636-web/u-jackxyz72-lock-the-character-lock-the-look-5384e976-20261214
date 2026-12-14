# Lock the Character, Lock the Look

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/sw897636-web/u-jackxyz72-lock-the-character-lock-the-look-5384e976-20261214/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/sw897636-web/u-jackxyz72-lock-the-character-lock-the-look-5384e976-20261214/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

An entry for the make.fun bounty Lock the Character, Lock the Look:
one reusable AI video formula that keeps an original animated
character recognizable in every shot, with one consistent voice
and a polished finish.

## The formula

`main.py` writes the formula (992 characters, inside the
1-1000 gate) as UTF-8 to `entry.txt` inside
`MAKEFUN_OUTPUT_DIR` (falling back to `/output`), with no
trailing newline. It covers a reference sheet and verbatim
identity anchors, wardrobe/prop/background continuity with
last-frame shot chaining, a slotted shot prompt template with
a negative prompt, voice-first dialogue and lip-sync timing,
ambience/music/SFX levels cued to action, upscale and
interpolation finish settings, a face-similarity QC gate, and
a symptom-to-fix troubleshooting line.

## How it runs

Pure Python standard library. Running it twice produces
byte-identical output, and the `entry.txt` in this repository
is a static copy of that output.

## License

MIT. See `LICENSE`.
