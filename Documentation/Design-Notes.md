# Design Notes

## Goal

Show that the EP-2350 FX MIC is a serious vocal instrument for hip-hop: eight effects a rapper, beatmaker or vocal performer would actually keep on, each with one clear job, a distinct sound and a different use. Every preset rests close to a usable vocal, puts its main move on the handle and keeps shake for a momentary accent. The mic's clean position (slot 0) is never touched.

Boom Bap Laboratory: dusty, warm, analog, soulful (90 BPM). Trap Signal: modern, dark, aggressive, electronically expressive (140 BPM).

## Hardware research

Everything is checked against teenage engineering's [EP-2350 guide](https://teenage.engineering/guides/ep-2350):

- Effects used: `SAMPLE` (speed 0–4, pitch −24–24, level, balance), `LOWPASS` (cutoff), `HIGHPASS` (cutoff), `EQUALISER` (CUTOFF, Q, GAIN −1–1), `DIST` (amount 0–40, lowpass-cutoff, highpass-cutoff, mix), `HARMONY` (dry-level, pitch 0.5–2.0), `RING` (frequency 0–20000, mix), `DELAY` (time 0–1.1, echo, wet-level, dry-level, cross-feed, balance, lowpass-cutoff, highpass-cutoff), `REVERB` (time, wet-level, dry-level, spring-mix, highpass-cutoff).
- `DELAY`, `REVERB`, `HARMONY` and `SSB` are once-per-chain effects; no chain uses any of them twice.
- Modulation: `handle`, `shake` and `lfo` blocks with `row`, `param`, `depth`; LFO adds `shape` (sine, square, sawtooth, random), `speed`, `phase`. Negative handle depth inverts the handle (VINYL SOUL).
- `BUS` parallel routing exists but isn't used, so every preset also loads in the hub's ND FX Maker.
- The orange button cycles no-effect + four presets. The no-effect position is slot 0 / CLEAN here; `pos 0–3` in config.json are slots 1–4.

## What the mic can't do, and what these effects do instead

| Concept | Not on the EP-2350 | Closest achievable interpretation |
|---|---|---|
| VINYL SOUL crackle | No noise generator | Crackle lives in the dusty break and horn stab samples; the effect supplies warmth, saturation and a filter "aging" move. The 0.56 Hz drift (33⅓ rpm) moves the filter, not the pitch. |
| TAPE DECK wow & flutter | No tape model | `HARMONY` with its dry path off and a 4 Hz LFO on pitch (±10 cents) — the same method as the hub's Lo-Fi "Wow & Flutter". Shake sags the pitch for a tape drag. |
| CRATE DIGGER chopping | No slicer, re-trigger or stutter | A square LFO flips an EQ between boost and scoop every 8th note, an 8th-note echo on the handle, and a −7 semitone `SAMPLE` pitch drop on the shake (samples only). |
| GLITCH TALK stutter | No beat-repeat | A 16th-note square LFO gates a high-pass (full ↔ thin), short 16th repeats whose feedback the shake spikes, and `RING` modulation on the handle. |
| 808 PRESSURE "controlled" | No compressor or limiter | Control comes from high-passing the sub, EQ and capping the distortion mix at 0.70. Peaks aren't limited. |
| Everything rhythmic | No tempo sync | Delay times and LFO speeds set by hand from 90 / 140 BPM. Each effect's limitation note gives the formula to retune. |

## Effect order

- `SAMPLE` is row 0 everywhere with `trigger` on it, so samples run through the full chain.
- Input clean-up (high-pass) first, tone (EQ) before drive so the distortion bites in the right range, drive before the final low-pass so fizz is tamed, space (delay, reverb) last.
- TELEPHONE SOUL's high-pass on the handle tops out at 0.52, below its 0.62 low-pass, so the band narrows but never closes.

## Safety margins

- Every reachable value stays in range with the handle at 100%, shake active and the LFO at either extreme (LFO treated as bipolar).
- Delay feedback never exceeds 0.85; the highest reachable is 0.80 (GLITCH TALK, AFTER HOURS), so echoes always decay.
- Distortion mix tops out at 0.70 on TAPE DECK and 808 PRESSURE so the words stay readable.
- `dry-level` is 1.0 on every delay and reverb, so the voice never disappears.

## Distinctness

No two presets share a chain, a handle target or a role:

| | Handle moves | Shake | LFO |
|---|---|---|---|
| VINYL SOUL | low-pass (inverted) | EQ warmth | 0.56 Hz filter drift |
| TAPE DECK | distortion mix | HARMONY pitch drag | 4 Hz pitch flutter |
| TELEPHONE SOUL | high-pass (band width) | distortion drive | — |
| CRATE DIGGER | delay wet | SAMPLE pitch −7 | 3 Hz square EQ chop |
| NIGHT RIDER | reverb wet | reverb time | slow EQ breathing |
| 808 PRESSURE | distortion mix | distortion drive | — |
| GLITCH TALK | ring-mod mix | delay feedback | 9.33 Hz square gate |
| AFTER HOURS | delay wet | delay feedback | slow echo darkening |

## To confirm on hardware

The configs pass static validation (`tools/validate.py`) and the hub's installation checker, but haven't been played on a physical EP-2350 yet. Values the guide doesn't specify:

- Delay `time` read as seconds; LFO `speed` read as cycles per second.
- What normalised filter cutoffs (0–1) mean in Hz.
- HARMONY latency/smear with the dry path off (TAPE DECK).
- LFO polarity (treated as bipolar, so either reading stays in range).

## QC checklist

- [x] `tools/validate.py` passes for both packs
- [x] Exactly four custom effects per pack at `pos 0–3`; slot 0 (clean) untouched
- [x] Five drive files per pack, extractable, names match the install steps
- [x] Samples: WAV PCM 16-bit mono 22.05 kHz, original, peaks −3 dBFS
- [x] Pack zips and the complete zip pass the hub's installation checker
- [x] Included in the hub's Download All zip
- [ ] Each preset played on hardware with handle min/mid/max and shake
