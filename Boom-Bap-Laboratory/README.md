# BOOM BAP LABORATORY

**Dig deeper. Speak warmer.** · part of **HIP-HOP & BEAT CULTURE**, an independent community project by **Nola Drift** for the teenage engineering EP-2350 FX MIC.

> Unofficial. Not made, endorsed or supported by teenage engineering.

## The collection

Microphone effects for rappers, beatmakers, vocal performers, samplers and experimental producers. Boom Bap Laboratory is dust, tape and soul: warm, analog, sampled. Trap Signal is dark, heavy and electronic: 808 weight, glitch and night-time space. Eight effects, eight original samples, two packs.

This is pack 1 of 2. The other one is [TRAP SIGNAL](../Trap-Signal/README.md).

## This pack

Classic boom bap, dusty vinyl and golden-era sampling: a warm record-shelf voice, a saturated cassette deck with real wow and flutter, a narrow-band telephone hook and a chopped, pitched-down crate-digger texture. Every preset rests close to a usable vocal and gets dirtier as you push.

*Dusty, warm, analog and soulful.* Tuned for **90 BPM** (boom bap · golden era · underground).

## Slot assignments

The orange button steps **clean → 1 → 2 → 3 → 4**. Slot 0 is the mic's own built-in no-effect position: it's never overwritten, so your clean mic is always one press away.

| Slot | Effect | What it is | Handle | Shake | LFO |
|---|---|---|---|---|---|
| **0** | **CLEAN** | Built-in bypass (not in config.json, can't be changed) | — | — | — |
| **1** | **VINYL SOUL** | Make a voice sound like it was lifted off an old soul record: warm low mids, softened highs, a little saturation. | Ages the record: the low-pass closes as you push. | A warmth swell: the low-mid boost jumps from +0.25 to +0.65 for a moment, like leaning into an old ribbon mic. | Sine at 0.56 Hz (one cycle per turn of a 33⅓ rpm record), ±0.02 on the low-pass: a barely-there drift of the top end. |
| **2** | **TAPE DECK** | A four-track cassette sound for nostalgic, rough-edged takes: narrow, saturated and gently wobbling in pitch. | Records the tape hotter: distortion mix from light to crunchy. | Tape drag: the pitch sags by about a semitone (pitch 1.0 → 0.94) and recovers. | Sine at 4 Hz, ±0.006 on HARMONY pitch (about ±10 cents): cassette flutter on the live voice. |
| **3** | **TELEPHONE SOUL** | The filtered 'on the phone' hook voice that sits in front of a beat without fighting it. | Narrows the band: the high-pass rises toward the low-pass. | A bad-line crackle: distortion drive jumps from 8 to 30. | No LFO: the band only moves when you move it. |
| **4** | **CRATE DIGGER** | Make a voice or a sample feel chopped from a record: a rhythmic tonal pulse, a little grit and echoes that fall on the beat. | Digs into the chop: brings up 8th-note echoes. | Pitch-down chop: the triggered sample drops seven semitones for a moment. Samples only; the live voice isn't pitched. | Square wave at 3 Hz (8th notes at 90 BPM), ±0.35 on the EQ gain: the mid-range flips between boosted and scooped on every 8th. |

## The effects

### 1 · VINYL SOUL

At rest: a full, warm vocal with the harsh top end rounded off and a gentle analog grit. Pushing in ages it: the highs fall away until it sounds like a worn 45 on a small speaker. The top end drifts very slightly at the speed a record turns.

- **When to use it:** Intros, storytelling verses, sample-flavoured hooks.
- **Works on:** Spoken word, rap verses, soul-style sung hooks, and the dusty break and other drum or vocal samples.
- **Perform:** Leave the handle at rest for a full verse, push in on a spoken bridge or the last line before the beat drops out.
- **Handle:** 0% Cutoff 0.80: warm, clear, close to clean. · 50% Cutoff 0.60: soft, rounded, vintage. · 100% Cutoff 0.40: dusty, boxy, old-45 tone.
- **Status:** Closest achievable interpretation. The EP-2350 has no noise generator, so the crackle is in the dusty break sample, not in the effect. The 'record speed' drift moves the filter, not the pitch, so the live voice keeps its tuning.

### 2 · TAPE DECK

At rest: a narrow, mid-forward voice with a soft cassette top and a subtle pitch flutter. Pushing in drives the tape harder until it crunches. Shake drags the tape so the pitch sags for a moment.

- **When to use it:** Lo-fi verses, nostalgic hooks, demo-tape character, skits.
- **Works on:** Rap and sung vocals, the tape keys loop, any melodic sample.
- **Perform:** Rest on it for a whole verse; push the handle for the louder bars. Shake once at the end of a line for a tape-drag fall.
- **Handle:** 0% Mix 0.20: warm cassette saturation. · 50% Mix 0.45: audibly driven tape. · 100% Mix 0.70: crunchy, overloaded deck.
- **Status:** Closest achievable interpretation. The flutter comes from HARMONY's pitch shifter with its dry path off, the same method as the hub's Lo-Fi 'Wow & Flutter'. Pitch shifters can add a slight smear or delay on hardware; this has not been measured on a physical EP-2350. No tape hiss is generated.

### 3 · TELEPHONE SOUL

At rest: a nasal, mid-only voice like an old AM radio. Pushing in squeezes it to a thin telephone earpiece. Shake adds a burst of crackling line distortion.

- **When to use it:** Hooks, skits, interludes, intros before the beat drops.
- **Works on:** Hooks, spoken interludes, call-and-response lines, the phone voice sample.
- **Perform:** Switch to it for the hook or a sampled-sounding phrase, then back to clean for the verse. Push in on the last word.
- **Handle:** 0% High-pass 0.35: AM-radio band. · 50% High-pass 0.44: telephone. · 100% High-pass 0.52: tiny walkie-talkie earpiece.
- **Status:** Achievable. Filter values are normalised 0–1; the guide doesn't publish them in Hz, so the band is set by ear rather than to exactly 300–3400 Hz.

### 4 · CRATE DIGGER

At rest: a gritty voice with a mid-range that pulses on the 8th notes at 90 BPM, like a choppy sample. Pushing in brings up 8th-note echoes behind it. Shake drops the triggered sample seven semitones, the classic pitched-down chop.

- **When to use it:** Sample-based beat sessions, interludes, experimental verses.
- **Works on:** Ad-libs, short phrases, the horn stab, any chopped sample.
- **Perform:** Trigger the horn stab and shake on the off-beat for a pitched chop; rap over it with the handle pushed halfway.
- **Handle:** 0% Wet 0.10: a faint echo under the chop. · 50% Wet 0.40: clear 8th-note repeats. · 100% Wet 0.70: echo almost as loud as the voice.
- **Status:** Closest achievable interpretation. Not a real sample chopper or stutter: the EP-2350 can't slice or re-trigger audio. The 'chop' is a rhythmic EQ pulse plus a synced-by-ear echo; it runs freely and isn't locked to your beat. For other tempos change the LFO speed (BPM ÷ 30) and delay time (30 ÷ BPM).

## Technical parameters

Config positions `pos 0–3` are slots 1–4. Every chain starts with `SAMPLE` (row 0, the trigger row), so the pack's sounds play through whichever effect is active. Handle value = base + depth × handle position.

**1. VINYL SOUL** · SAMPLE → HIGHPASS (cutoff 0.05) → EQUALISER (CUTOFF 0.3, Q 0.3, GAIN 0.25) → DIST (amount 6.0, mix 0.15, lowpass-cutoff 0.55, highpass-cutoff 0.1) → LOWPASS (cutoff 0.8)  
handle `{"row": 4, "param": "cutoff", "depth": -0.4}` · shake `{"row": 2, "param": "GAIN", "depth": 0.4}` · LFO `{"row": 4, "param": "cutoff", "depth": 0.02, "shape": "sine", "speed": 0.56, "phase": 0}`

**2. TAPE DECK** · SAMPLE → HIGHPASS (cutoff 0.12) → HARMONY (dry-level 0.0, pitch 1.0) → EQUALISER (CUTOFF 0.5, Q 0.4, GAIN 0.2) → DIST (amount 10.0, mix 0.2, lowpass-cutoff 0.5, highpass-cutoff 0.15) → LOWPASS (cutoff 0.62)  
handle `{"row": 4, "param": "mix", "depth": 0.5}` · shake `{"row": 2, "param": "pitch", "depth": -0.06}` · LFO `{"row": 2, "param": "pitch", "depth": 0.006, "shape": "sine", "speed": 4.0, "phase": 0}`

**3. TELEPHONE SOUL** · SAMPLE → HIGHPASS (cutoff 0.35) → LOWPASS (cutoff 0.62) → EQUALISER (CUTOFF 0.55, Q 0.6, GAIN 0.35) → DIST (amount 8.0, mix 0.3, lowpass-cutoff 0.6, highpass-cutoff 0.3)  
handle `{"row": 1, "param": "cutoff", "depth": 0.17}` · shake `{"row": 4, "param": "amount", "depth": 22.0}` · LFO none

**4. CRATE DIGGER** · SAMPLE (speed 1.0, pitch 0.0) → HIGHPASS (cutoff 0.08) → EQUALISER (CUTOFF 0.45, Q 0.5, GAIN 0.0) → DIST (amount 5.0, mix 0.2, lowpass-cutoff 0.5, highpass-cutoff 0.1) → DELAY (time 0.334, echo 0.25, wet-level 0.1, dry-level 1.0, cross-feed 0.1, lowpass-cutoff 0.45, highpass-cutoff 0.3, balance 0.5)  
handle `{"row": 4, "param": "wet-level", "depth": 0.6}` · shake `{"row": 0, "param": "pitch", "depth": -7.0}` · LFO `{"row": 2, "param": "GAIN", "depth": 0.35, "shape": "square", "speed": 3.0, "phase": 0}`

Each effect is also in [`presets/`](presets/) as its own JSON, and in the hub's [ND FX Maker](https://sammibabe666.github.io/unofficial-TE-FX-mic-hub/build.html).

## The four samples

White button picks a slot, grey plays it. All original, synthesized from scratch.

| Slot | Sample | Mode | Made for | Description |
|---|---|---|---|---|
| 1 | **dusty break** | start/stop loop | VINYL SOUL | 2-bar 90 BPM boom bap break: swung kick, fat snare, hats and vinyl crackle. Seamless loop. |
| 2 | **tape keys** | start/stop loop | TAPE DECK | 2-bar 90 BPM electric-piano phrase, minor 9th chords, soft and slightly detuned. Seamless loop. |
| 3 | **phone voice** | one-shot | TELEPHONE SOUL | Synthesized two-syllable vocal phrase ('yeah-uh') in a telephone band, with a line click. |
| 4 | **horn stab** | one-shot | CRATE DIGGER | Synthesized brass-section stab with a little dust: the classic chopped hit, built to pitch down. |

## Quick reference

| Effect | Main vocals | Ad-libs | Hooks | Spoken word | Sampling | Live performance |
|---|---|---|---|---|---|---|
| **VINYL SOUL** | ★★ | ★ | ★ | ★★ | ★★ | ★★ |
| **TAPE DECK** | ★★ | · | ★★ | ★ | ★ | ★ |
| **TELEPHONE SOUL** | · | ★ | ★★ | ★★ | ★ | ★★ |
| **CRATE DIGGER** | · | ★★ | ★ | · | ★★ | ★ |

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

- **VINYL SOUL**: Intros, storytelling verses, sample-flavoured hooks.
- **TAPE DECK**: Lo-fi verses, nostalgic hooks, demo-tape character, skits.
- **TELEPHONE SOUL**: Hooks, skits, interludes, intros before the beat drops.
- **CRATE DIGGER**: Sample-based beat sessions, interludes, experimental verses.

## Performance suggestions

- Every preset rests close to a usable vocal. Leave it on and push only when you need the move.
- Shake is punctuation: one flick on the word you want to hit.
- Set the output volume under the lid with the handle **fully pushed**, so the loudest setting never clips your interface or PA.
- Keep slot 0 (clean) for verses where every word matters and switch in for hooks, ad-libs and transitions.
- The delays and LFOs run freely at 90 BPM: the EP-2350 has no tempo sync. Each effect's limitation note says how to retune it.

## Known limitations

- **Not yet tested on a physical EP-2350.** Every file passes static validation against the official guide (`tools/validate.py`), but the exact sound on hardware is unconfirmed.
- The guide doesn't give units for delay `time` or LFO `speed`. They're read as seconds and cycles per second.
- No stutter, slicer, looper, compressor, bit-crusher, noise generator or tempo sync exists on the mic; effects marked *closest achievable interpretation* explain what they do instead.
- VINYL SOUL: The EP-2350 has no noise generator, so the crackle is in the dusty break sample, not in the effect. The 'record speed' drift moves the filter, not the pitch, so the live voice keeps its tuning.
- TAPE DECK: The flutter comes from HARMONY's pitch shifter with its dry path off, the same method as the hub's Lo-Fi 'Wow & Flutter'. Pitch shifters can add a slight smear or delay on hardware; this has not been measured on a physical EP-2350. No tape hiss is generated.
- CRATE DIGGER: Not a real sample chopper or stutter: the EP-2350 can't slice or re-trigger audio. The 'chop' is a rhythmic EQ pulse plus a synced-by-ear echo; it runs freely and isn't locked to your beat. For other tempos change the LFO speed (BPM ÷ 30) and delay time (30 ÷ BPM).

## Licence

Sounds, presets and docs: CC BY 4.0, free for any music including commercial releases; credit "Nola Drift". See [LICENSE](../LICENSE).

Guide with playable sounds: https://sammibabe666.github.io/unofficial-TE-FX-mic-hub/hip-hop.html
