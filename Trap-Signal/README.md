# TRAP SIGNAL

**Low end. High pressure.** · part of **HIP-HOP & BEAT CULTURE**, an independent community project by **Nola Drift** for the teenage engineering EP-2350 FX MIC.

> Unofficial. Not made, endorsed or supported by teenage engineering.

## The collection

Microphone effects for rappers, beatmakers, vocal performers, samplers and experimental producers. Boom Bap Laboratory is dust, tape and soul: warm, analog, sampled. Trap Signal is dark, heavy and electronic: 808 weight, glitch and night-time space. Eight effects, eight original samples, two packs.

This is pack 2 of 2. The other one is [BOOM BAP LABORATORY](../Boom-Bap-Laboratory/README.md).

## This pack

Modern trap, distorted 808 culture and dark beatmaking: a shadowed reverb voice for melodic verses, a saturated vocal built to sit on heavy bass, a gated, ring-modulated glitch for ad-libs and a long cross-fed delay for hooks and outros.

*Modern, dark, aggressive and electronically expressive.* Tuned for **140 BPM** (trap · underground rap · dark electronic).

## Slot assignments

The orange button steps **clean → 1 → 2 → 3 → 4**. Slot 0 is the mic's own built-in no-effect position: it's never overwritten, so your clean mic is always one press away.

| Slot | Effect | What it is | Handle | Shake | LFO |
|---|---|---|---|---|---|
| **0** | **CLEAN** | Built-in bypass (not in config.json, can't be changed) | — | — | — |
| **1** | **NIGHT RIDER** | A darker colour and a dark room for melodic trap verses, without drowning the words. | Opens the space: reverb wet level rises. | A tail swell: reverb time stretches from 0.60 to 0.95. | Slow sine (one cycle every eight seconds), ±0.1 on the darkening EQ: the voice slowly breathes darker and lighter. |
| **2** | **808 PRESSURE** | A loud, present, saturated rap vocal that cuts through a distorted 808 instead of getting buried under it. | Adds pressure: distortion mix rises. | A drive slam: distortion amount jumps from 12 to 30. | No LFO: steady and predictable for main vocals. |
| **3** | **GLITCH TALK** | A broken, digital, rhythmically chopped voice for ad-libs and experimental sections. | Digitises the voice: ring-mod mix rises. | A stutter burst: the 16th-note delay's feedback jumps from 0.45 to 0.80, so the last syllable machine-guns before fading. | Square wave at 9.33 Hz (16th notes at 140 BPM), ±0.28 on the high-pass: the voice flips between full (0.02) and thin (0.58). |
| **4** | **AFTER HOURS** | Big, immersive echoes for hooks, melodic passages and outros. | Brings the echoes forward: delay wet level rises. | Feedback build: echo jumps from 0.55 to 0.80 and the repeats swell before fading. | Very slow sine (one cycle every 14 seconds), ±0.08 on the repeats' low-pass. |

## The effects

### 1 · NIGHT RIDER

At rest: a vocal with the brightness pulled back, extra chest and a short, dark reverb. The darkness slowly breathes. Pushing in opens a wide, night-time space behind the voice; shake swells the tail.

- **When to use it:** Melodic trap verses, emo-rap, late-night hooks.
- **Works on:** Melodic rap, sung hooks, the night bells loop.
- **Perform:** Sing melodic lines at rest; push in on held notes and the last word of each phrase.
- **Handle:** 0% Wet 0.20: close, dark room. · 50% Wet 0.45: the voice sits inside a wide space. · 100% Wet 0.70: drifting, night-drive wash.
- **Status:** Achievable. Uses the chain's one REVERB, so no delay here: pair it with AFTER HOURS when you want echoes.

### 2 · 808 PRESSURE

At rest: a forward vocal with low-mid weight, a presence lift and a controlled edge, with the sub range cleaned out to leave room for the 808. Pushing in drives it into hard, aggressive saturation.

- **When to use it:** Hard verses, hooks over heavy bass, live sets.
- **Works on:** Main rap vocals, shouts, the 808 slide sample.
- **Perform:** Rap verses at rest, push in for the hook, shake on the hardest word. Set the volume under the lid with the handle fully pushed.
- **Handle:** 0% Mix 0.25: controlled edge. · 50% Mix 0.48: clearly saturated. · 100% Mix 0.70: aggressive, with clean signal still underneath.
- **Status:** Achievable. No compressor or limiter exists on the EP-2350; 'pressure' comes from saturation and EQ, so peaks aren't controlled. Leave headroom.

### 3 · GLITCH TALK

At rest: the voice is chopped between full and thin at 16th-note speed (140 BPM), with short 16th repeats behind it. Pushing in blends in a metallic ring-modulator tone. Shake throws the repeats into a stuttering burst.

- **When to use it:** Ad-libs, breakdowns, experimental bridges, transitions.
- **Works on:** Ad-libs, short shouts, the hat roll loop, percussion samples.
- **Perform:** Keep it for ad-libs only: switch in, fire the ad-lib, shake, switch back. Push the handle for robotic outros.
- **Handle:** 0% Ring mix 0.10: a hint of metal. · 50% Ring mix 0.38: robotic, clanging. · 100% Ring mix 0.65: broken digital signal.
- **Status:** Closest achievable interpretation. The EP-2350 has no true stutter or beat-repeat. This is the closest interpretation: a filter gate plus short feedback repeats, free-running, not synced. For other tempos change LFO speed (BPM ÷ 15) and delay time (15 ÷ BPM).

### 4 · AFTER HOURS

At rest: quarter-note echoes (140 BPM) trail behind the voice, dark and cross-fed so they weave rather than bounce, in a soft room. Pushing in brings the echoes forward until the hook floats in them. The echoes slowly darken and brighten.

- **When to use it:** Hooks, outros, ambient bridges, the last 8 bars of a set.
- **Works on:** Hooks, melodic passages, outros, the ayy ad-lib, pad or bell samples.
- **Perform:** Sing the hook at rest, push on the last word of each line, switch to clean for the verse. For an outro, push in and let it ring.
- **Handle:** 0% Wet 0.30: a trail behind the voice. · 50% Wet 0.55: the hook floats. · 100% Wet 0.80: immersive, the echoes nearly as loud as the voice.
- **Status:** Achievable. Not tempo-synced: 0.429 s is a quarter note at 140 BPM (or a half-time 70 BPM 8th). For other tempos set `time` to 60 ÷ BPM.

## Technical parameters

Config positions `pos 0–3` are slots 1–4. Every chain starts with `SAMPLE` (row 0, the trigger row), so the pack's sounds play through whichever effect is active. Handle value = base + depth × handle position.

**1. NIGHT RIDER** · SAMPLE → HIGHPASS (cutoff 0.1) → EQUALISER (CUTOFF 0.8, Q 0.35, GAIN -0.35) → EQUALISER (CUTOFF 0.3, Q 0.5, GAIN 0.2) → REVERB (time 0.6, wet-level 0.2, dry-level 1.0, spring-mix 0.0, highpass-cutoff 0.3)  
handle `{"row": 4, "param": "wet-level", "depth": 0.5}` · shake `{"row": 4, "param": "time", "depth": 0.35}` · LFO `{"row": 2, "param": "GAIN", "depth": 0.1, "shape": "sine", "speed": 0.12, "phase": 0}`

**2. 808 PRESSURE** · SAMPLE → HIGHPASS (cutoff 0.08) → EQUALISER (CUTOFF 0.25, Q 0.4, GAIN 0.3) → DIST (amount 12.0, mix 0.25, lowpass-cutoff 0.7, highpass-cutoff 0.15) → EQUALISER (CUTOFF 0.7, Q 0.5, GAIN 0.25) → LOWPASS (cutoff 0.9)  
handle `{"row": 3, "param": "mix", "depth": 0.45}` · shake `{"row": 3, "param": "amount", "depth": 18.0}` · LFO none

**3. GLITCH TALK** · SAMPLE → HIGHPASS (cutoff 0.3) → RING (frequency 1200.0, mix 0.1) → DELAY (time 0.107, echo 0.45, wet-level 0.3, dry-level 1.0, cross-feed 0.2, lowpass-cutoff 0.7, highpass-cutoff 0.3, balance 0.5) → LOWPASS (cutoff 0.85)  
handle `{"row": 2, "param": "mix", "depth": 0.55}` · shake `{"row": 3, "param": "echo", "depth": 0.35}` · LFO `{"row": 1, "param": "cutoff", "depth": 0.28, "shape": "square", "speed": 9.33, "phase": 0}`

**4. AFTER HOURS** · SAMPLE → HIGHPASS (cutoff 0.07) → LOWPASS (cutoff 0.75) → DELAY (time 0.429, echo 0.55, wet-level 0.3, dry-level 1.0, cross-feed 0.5, lowpass-cutoff 0.3, highpass-cutoff 0.25, balance 0.5) → REVERB (time 0.85, wet-level 0.2, dry-level 1.0, spring-mix 0.0, highpass-cutoff 0.35)  
handle `{"row": 3, "param": "wet-level", "depth": 0.5}` · shake `{"row": 3, "param": "echo", "depth": 0.25}` · LFO `{"row": 3, "param": "lowpass-cutoff", "depth": 0.08, "shape": "sine", "speed": 0.07, "phase": 0}`

Each effect is also in [`presets/`](presets/) as its own JSON, and in the hub's [ND FX Maker](https://sammibabe666.github.io/unofficial-TE-FX-mic-hub/build.html).

## The four samples

White button picks a slot, grey plays it. All original, synthesized from scratch.

| Slot | Sample | Mode | Made for | Description |
|---|---|---|---|---|
| 1 | **night bells** | start/stop loop | NIGHT RIDER | 2-bar 140 BPM dark bell melody over a minor pad. Seamless loop. |
| 2 | **808 slide** | one-shot | 808 PRESSURE | Distorted 808 hit that slides down a fifth. Deep and long. |
| 3 | **hat roll** | start/stop loop | GLITCH TALK | 2-bar 140 BPM trap hi-hats with 16th, triplet and 32nd rolls, plus clap. Seamless loop. |
| 4 | **ayy ad-lib** | one-shot | AFTER HOURS | Synthesized shouted 'ayy' ad-lib, short and bright, made to be echoed. |

## Quick reference

| Effect | Main vocals | Ad-libs | Hooks | Spoken word | Sampling | Live performance |
|---|---|---|---|---|---|---|
| **NIGHT RIDER** | ★★ | · | ★★ | ★ | ★ | ★★ |
| **808 PRESSURE** | ★★ | ★ | ★★ | · | ★ | ★★ |
| **GLITCH TALK** | · | ★★ | · | · | ★★ | ★ |
| **AFTER HOURS** | ★ | ★ | ★★ | ★ | ★ | ★★ |

★★ best fit · ★ works well · · not what it's for

## Installation

1. Update the mic to the latest firmware from teenage.engineering/downloads (reloading a config by ejecting needs 1.0.5 or newer).
2. Remove the lower lid, connect USB-C to your computer and push the handle to power on. A drive called **fx-mic disk** appears.
3. **Back up** every file already on the drive into a folder on your computer. That backup is how you get your original setup back.
4. Open this pack's `fx-mic-disk` folder (in the single-pack zip the files sit directly in the pack folder) and copy its **five files**, `config.json` and `1.wav`–`4.wav`, to the **root** of the drive, replacing what's there. Copy the files, not the folder.
5. On a Mac, run `dot_clean "/Volumes/fx-mic disk"` to remove hidden `._` files.
6. Eject. The mic restarts with the pack loaded.

One pack lives on the mic at a time. If it won't start, hold **white + grey** while it powers on and replace `config.json`. To restore, copy your backup back and eject.

## Creative use cases

- **NIGHT RIDER**: Melodic trap verses, emo-rap, late-night hooks.
- **808 PRESSURE**: Hard verses, hooks over heavy bass, live sets.
- **GLITCH TALK**: Ad-libs, breakdowns, experimental bridges, transitions.
- **AFTER HOURS**: Hooks, outros, ambient bridges, the last 8 bars of a set.

## Performance suggestions

- Every preset rests close to a usable vocal. Leave it on and push only when you need the move.
- Shake is punctuation: one flick on the word you want to hit.
- Set the output volume under the lid with the handle **fully pushed**, so the loudest setting never clips your interface or PA.
- Keep slot 0 (clean) for verses where every word matters and switch in for hooks, ad-libs and transitions.
- The delays and LFOs run freely at 140 BPM: the EP-2350 has no tempo sync. Each effect's limitation note says how to retune it.

## Known limitations

- **Not yet tested on a physical EP-2350.** Every file passes static validation against the official guide (`tools/validate.py`), but the exact sound on hardware is unconfirmed.
- The guide doesn't give units for delay `time` or LFO `speed`. They're read as seconds and cycles per second.
- No stutter, slicer, looper, compressor, bit-crusher, noise generator or tempo sync exists on the mic; effects marked *closest achievable interpretation* explain what they do instead.
- GLITCH TALK: The EP-2350 has no true stutter or beat-repeat. This is the closest interpretation: a filter gate plus short feedback repeats, free-running, not synced. For other tempos change LFO speed (BPM ÷ 15) and delay time (15 ÷ BPM).

## Licence

Sounds, presets and docs: CC BY 4.0, free for any music including commercial releases; credit "Nola Drift". See [LICENSE](../LICENSE).

Guide with playable sounds: https://sammibabe666.github.io/unofficial-TE-FX-mic-hub/hip-hop.html
