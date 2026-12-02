"""
EP-2350 HIP-HOP & BEAT CULTURE — single source of truth.

Two packs, four presets each. tools/build.py turns this file into the
config.json files, the zips, the pack READMEs and the FX reference.

Hardware facts this file is built around (teenage.engineering/guides/ep-2350):
  * The ORANGE button steps through "no effect" + 4 preset slots (pos 0-3).
    "No effect" is the hardware's own clean position: that is SLOT 0 / CLEAN
    in this collection. No config can touch or overwrite it, and none tries.
    Config positions 0-3 are the four custom effects, slots 1-4.
  * One "handle", one "shake", one "lfo" block per preset.
  * DELAY, REVERB, HARMONY and SSB may appear once per chain.
  * There is no stutter/beat-repeat, looper, granular, bit-crusher,
    compressor, vinyl-noise generator or tempo sync, so nothing here pretends
    to be one. Crackle and hiss live in the samples, not in the effects.
  * SAMPLE has documented speed (0-4), pitch (-24..24), level and balance;
    these only change sample playback, never the live microphone.

Conventions shared with the rest of the Nola Drift FX-MIC hub:
  * SAMPLE is row 0 of every chain and `trigger` points at it, so the four
    samples always run through the active effect.
  * No BUS routing: every preset also loads in the hub's ND FX Maker.
  * Modulation is checked worst-case: LFOs bipolar (base ± depth), and
    handle + shake + LFO depths summed where they touch the same parameter.
    Every reachable value stays inside its documented range, and delay
    feedback never passes 0.85.
  * Delay `time` is read as seconds and LFO `speed` as cycles per second
    (the guide doesn't give units). Boom Bap Laboratory is tuned for 90 BPM,
    Trap Signal for 140 BPM.
"""

BB_BPM = 90
BB_BEAT = round(60 / BB_BPM, 3)            # 0.667 s
BB_EIGHTH = round(BB_BEAT / 2, 3)          # 0.333 s
BB_EIGHTH_HZ = round(BB_BPM / 60 * 2, 2)   # 3.0 Hz: one cycle per 8th note

TR_BPM = 140
TR_BEAT = round(60 / TR_BPM, 3)            # 0.429 s
TR_DOTTED8 = round(TR_BEAT * 0.75, 3)      # 0.321 s
TR_16TH = round(TR_BEAT / 4, 3)            # 0.107 s
TR_8TH_HZ = round(TR_BPM / 60 * 2, 2)      # 4.67 Hz: one cycle per 8th note

COLLECTION = {
    "title": "HIP-HOP & BEAT CULTURE",
    "tagline": "THE MIC IS AN INSTRUMENT.",
    "description": "Microphone effects for rappers, beatmakers, vocal performers, samplers "
                   "and experimental producers. Boom Bap Laboratory is dust, tape and "
                   "soul: warm, analog, sampled. Trap Signal is dark, heavy and electronic: "
                   "808 weight, glitch and night-time space. Eight effects, eight original "
                   "samples, two packs.",
}

PACKS = {
    "boom-bap": {
        "title": "BOOM BAP LABORATORY",
        "folder": "Boom-Bap-Laboratory",
        "slug": "boom-bap-laboratory",
        "zip": "EP2350-HipHop-Boom-Bap-Laboratory",
        "tagline": "DIG DEEPER. SPEAK WARMER.",
        "genre": "boom bap · golden era · underground",
        "bpm": BB_BPM,
        "identity": "Dusty, warm, analog and soulful.",
        "description": "Classic boom bap, dusty vinyl and golden-era sampling: a warm "
                       "record-shelf voice, a saturated cassette deck with real wow and "
                       "flutter, a narrow-band telephone hook and a chopped, pitched-down "
                       "crate-digger texture. Every preset rests close to a usable vocal "
                       "and gets dirtier as you push.",
    },
    "trap": {
        "title": "TRAP SIGNAL",
        "folder": "Trap-Signal",
        "slug": "trap-signal",
        "zip": "EP2350-HipHop-Trap-Signal",
        "tagline": "LOW END. HIGH PRESSURE.",
        "genre": "trap · underground rap · dark electronic",
        "bpm": TR_BPM,
        "identity": "Modern, dark, aggressive and electronically expressive.",
        "description": "Modern trap, distorted 808 culture and dark beatmaking: a "
                       "shadowed reverb voice for melodic verses, a saturated vocal built "
                       "to sit on heavy bass, a gated, ring-modulated glitch for ad-libs and "
                       "a long cross-fed delay for hooks and outros.",
    },
}

ACHIEVABLE = "Achievable"
CLOSEST = "Closest achievable interpretation"

PRESETS = [
    # ========================= BOOM BAP LABORATORY ============================
    {
        "pack": "boom-bap", "slot": 1, "name": "VINYL SOUL",
        "comment": "Warm, dusty record voice. Handle ages the record (closes the top), "
                   "shake swells the low-mid warmth.",
        "status": CLOSEST,
        "purpose": "Make a voice sound like it was lifted off an old soul record: warm "
                   "low mids, softened highs, a little saturation.",
        "sonic": "At rest: a full, warm vocal with the harsh top end rounded off and a "
                 "gentle analog grit. Pushing in ages it: the highs fall away until it "
                 "sounds like a worn 45 on a small speaker. The top end drifts very "
                 "slightly at the speed a record turns.",
        "chain": [
            {"effect": "SAMPLE"},
            {"effect": "HIGHPASS", "cutoff": 0.05},
            {"effect": "EQUALISER", "CUTOFF": 0.3, "Q": 0.3, "GAIN": 0.25},
            {"effect": "DIST", "amount": 6.0, "mix": 0.15, "lowpass-cutoff": 0.55,
             "highpass-cutoff": 0.1},
            {"effect": "LOWPASS", "cutoff": 0.8},
        ],
        "handle": {"row": 4, "param": "cutoff", "depth": -0.4},
        "shake": {"row": 2, "param": "GAIN", "depth": 0.4},
        "lfo": {"row": 4, "param": "cutoff", "depth": 0.02, "shape": "sine",
                "speed": 0.56, "phase": 0},
        "trigger": {"row": 0},
        "processing": "SAMPLE → HIGHPASS (handling rumble) → broad low-mid EQ boost → "
                      "light DIST for saturation → LOWPASS on the handle, with a tiny LFO.",
        "handle_text": "Ages the record: the low-pass closes as you push.",
        "handle_min": "Cutoff 0.80: warm, clear, close to clean.",
        "handle_mid": "Cutoff 0.60: soft, rounded, vintage.",
        "handle_max": "Cutoff 0.40: dusty, boxy, old-45 tone.",
        "curve": "Linear handle mapping, inverted. The LFO adds ±0.02, so the filter "
                 "range is 0.38–0.82.",
        "shake_text": "A warmth swell: the low-mid boost jumps from +0.25 to +0.65 for a "
                      "moment, like leaning into an old ribbon mic.",
        "lfo_text": "Sine at 0.56 Hz (one cycle per turn of a 33⅓ rpm record), ±0.02 on "
                    "the low-pass: a barely-there drift of the top end.",
        "live": "Leave the handle at rest for a full verse, push in on a spoken bridge "
                "or the last line before the beat drops out.",
        "sources": "Spoken word, rap verses, soul-style sung hooks, and the dusty break "
                   "and other drum or vocal samples.",
        "application": "Intros, storytelling verses, sample-flavoured hooks.",
        "limits": "The EP-2350 has no noise generator, so the crackle is in the dusty "
                  "break sample, not in the effect. The 'record speed' drift moves the "
                  "filter, not the pitch, so the live voice keeps its tuning.",
    },
    {
        "pack": "boom-bap", "slot": 2, "name": "TAPE DECK",
        "comment": "Cassette voice: thin lows, rolled-off highs, saturation and real "
                   "pitch flutter. Handle records hotter, shake drags the tape.",
        "status": CLOSEST,
        "purpose": "A four-track cassette sound for nostalgic, rough-edged takes: "
                   "narrow, saturated and gently wobbling in pitch.",
        "sonic": "At rest: a narrow, mid-forward voice with a soft cassette top and a "
                 "subtle pitch flutter. Pushing in drives the tape harder until it "
                 "crunches. Shake drags the tape so the pitch sags for a moment.",
        "chain": [
            {"effect": "SAMPLE"},
            {"effect": "HIGHPASS", "cutoff": 0.12},
            {"effect": "HARMONY", "dry-level": 0.0, "pitch": 1.0},
            {"effect": "EQUALISER", "CUTOFF": 0.5, "Q": 0.4, "GAIN": 0.2},
            {"effect": "DIST", "amount": 10.0, "mix": 0.2, "lowpass-cutoff": 0.5,
             "highpass-cutoff": 0.15},
            {"effect": "LOWPASS", "cutoff": 0.62},
        ],
        "handle": {"row": 4, "param": "mix", "depth": 0.5},
        "shake": {"row": 2, "param": "pitch", "depth": -0.06},
        "lfo": {"row": 2, "param": "pitch", "depth": 0.006, "shape": "sine",
                "speed": 4.0, "phase": 0},
        "trigger": {"row": 0},
        "processing": "SAMPLE → HIGHPASS (thin cassette lows) → HARMONY with the dry "
                      "path off, so only its pitch-shifted copy plays, wobbled by the LFO "
                      "→ mid-forward EQ → DIST (saturation on the handle) → LOWPASS "
                      "(cassette roll-off).",
        "handle_text": "Records the tape hotter: distortion mix from light to crunchy.",
        "handle_min": "Mix 0.20: warm cassette saturation.",
        "handle_mid": "Mix 0.45: audibly driven tape.",
        "handle_max": "Mix 0.70: crunchy, overloaded deck.",
        "curve": "Linear. Mix stops at 0.70 so the voice stays readable.",
        "shake_text": "Tape drag: the pitch sags by about a semitone (pitch 1.0 → 0.94) "
                      "and recovers.",
        "lfo_text": "Sine at 4 Hz, ±0.006 on HARMONY pitch (about ±10 cents): cassette "
                    "flutter on the live voice.",
        "live": "Rest on it for a whole verse; push the handle for the louder bars. "
                "Shake once at the end of a line for a tape-drag fall.",
        "sources": "Rap and sung vocals, the tape keys loop, any melodic sample.",
        "application": "Lo-fi verses, nostalgic hooks, demo-tape character, skits.",
        "limits": "The flutter comes from HARMONY's pitch shifter with its dry path "
                  "off, the same method as the hub's Lo-Fi 'Wow & Flutter'. Pitch "
                  "shifters can add a slight smear or delay on hardware; this has not "
                  "been measured on a physical EP-2350. No tape hiss is generated.",
    },
    {
        "pack": "boom-bap", "slot": 3, "name": "TELEPHONE SOUL",
        "comment": "Narrow-band phone and radio voice. Handle narrows the band, shake "
                   "crackles the line.",
        "status": ACHIEVABLE,
        "purpose": "The filtered 'on the phone' hook voice that sits in front of a beat "
                   "without fighting it.",
        "sonic": "At rest: a nasal, mid-only voice like an old AM radio. Pushing in "
                 "squeezes it to a thin telephone earpiece. Shake adds a burst of "
                 "crackling line distortion.",
        "chain": [
            {"effect": "SAMPLE"},
            {"effect": "HIGHPASS", "cutoff": 0.35},
            {"effect": "LOWPASS", "cutoff": 0.62},
            {"effect": "EQUALISER", "CUTOFF": 0.55, "Q": 0.6, "GAIN": 0.35},
            {"effect": "DIST", "amount": 8.0, "mix": 0.3, "lowpass-cutoff": 0.6,
             "highpass-cutoff": 0.3},
        ],
        "handle": {"row": 1, "param": "cutoff", "depth": 0.17},
        "shake": {"row": 4, "param": "amount", "depth": 22.0},
        "trigger": {"row": 0},
        "processing": "SAMPLE → HIGHPASS (on the handle) → LOWPASS → nasal mid peak → "
                      "light DIST for the earpiece crunch.",
        "handle_text": "Narrows the band: the high-pass rises toward the low-pass.",
        "handle_min": "High-pass 0.35: AM-radio band.",
        "handle_mid": "High-pass 0.44: telephone.",
        "handle_max": "High-pass 0.52: tiny walkie-talkie earpiece.",
        "curve": "Linear. The low-pass stays at 0.62 throughout, so the band narrows but never closes.",
        "shake_text": "A bad-line crackle: distortion drive jumps from 8 to 30.",
        "lfo_text": "No LFO: the band only moves when you move it.",
        "live": "Switch to it for the hook or a sampled-sounding phrase, then back to "
                "clean for the verse. Push in on the last word.",
        "sources": "Hooks, spoken interludes, call-and-response lines, the phone "
                   "voice sample.",
        "application": "Hooks, skits, interludes, intros before the beat drops.",
        "limits": "Filter values are normalised 0–1; the guide doesn't publish them in "
                  "Hz, so the band is set by ear rather than to exactly 300–3400 Hz.",
    },
    {
        "pack": "boom-bap", "slot": 4, "name": "CRATE DIGGER",
        "comment": "Chopped record texture: an 8th-note tonal chop, dusty grit and a "
                   "short echo. Handle digs into the echo, shake pitches samples down.",
        "status": CLOSEST,
        "purpose": "Make a voice or a sample feel chopped from a record: a rhythmic "
                   "tonal pulse, a little grit and echoes that fall on the beat.",
        "sonic": "At rest: a gritty voice with a mid-range that pulses on the 8th notes "
                 "at 90 BPM, like a choppy sample. Pushing in brings up 8th-note echoes "
                 "behind it. Shake drops the triggered sample seven semitones, the "
                 "classic pitched-down chop.",
        "chain": [
            {"effect": "SAMPLE", "speed": 1.0, "pitch": 0.0},
            {"effect": "HIGHPASS", "cutoff": 0.08},
            {"effect": "EQUALISER", "CUTOFF": 0.45, "Q": 0.5, "GAIN": 0.0},
            {"effect": "DIST", "amount": 5.0, "mix": 0.2, "lowpass-cutoff": 0.5,
             "highpass-cutoff": 0.1},
            {"effect": "DELAY", "time": BB_EIGHTH, "echo": 0.25, "wet-level": 0.1,
             "dry-level": 1.0, "cross-feed": 0.1, "lowpass-cutoff": 0.45,
             "highpass-cutoff": 0.3, "balance": 0.5},
        ],
        "handle": {"row": 4, "param": "wet-level", "depth": 0.6},
        "shake": {"row": 0, "param": "pitch", "depth": -7.0},
        "lfo": {"row": 2, "param": "GAIN", "depth": 0.35, "shape": "square",
                "speed": BB_EIGHTH_HZ, "phase": 0},
        "trigger": {"row": 0},
        "processing": "SAMPLE (pitch on the shake) → HIGHPASS → EQ whose gain a square "
                      "LFO flips between boost and cut every 8th note → light DIST → "
                      "8th-note DELAY with the wet level on the handle.",
        "handle_text": "Digs into the chop: brings up 8th-note echoes.",
        "handle_min": "Wet 0.10: a faint echo under the chop.",
        "handle_mid": "Wet 0.40: clear 8th-note repeats.",
        "handle_max": "Wet 0.70: echo almost as loud as the voice.",
        "curve": "Linear. Feedback stays at 0.25 so the echoes stay short and rhythmic.",
        "shake_text": "Pitch-down chop: the triggered sample drops seven semitones for "
                      "a moment. Samples only; the live voice isn't pitched.",
        "lfo_text": "Square wave at 3 Hz (8th notes at 90 BPM), ±0.35 on the EQ gain: "
                    "the mid-range flips between boosted and scooped on every 8th.",
        "live": "Trigger the horn stab and shake on the off-beat for a pitched chop; "
                "rap over it with the handle pushed halfway.",
        "sources": "Ad-libs, short phrases, the horn stab, any chopped sample.",
        "application": "Sample-based beat sessions, interludes, experimental verses.",
        "limits": "Not a real sample chopper or stutter: the EP-2350 can't slice or "
                  "re-trigger audio. The 'chop' is a rhythmic EQ pulse plus a synced-"
                  "by-ear echo; it runs freely and isn't locked to your beat. For other "
                  "tempos change the LFO speed (BPM ÷ 30) and delay time (30 ÷ BPM).",
    },
    # ============================== TRAP SIGNAL ===============================
    {
        "pack": "trap", "slot": 1, "name": "NIGHT RIDER",
        "comment": "Dark melodic-trap voice: highs pulled back, chest forward, a slow "
                   "breathing tone and a dark room. Handle opens the space.",
        "status": ACHIEVABLE,
        "purpose": "A darker colour and a dark room for melodic trap verses, without "
                   "drowning the words.",
        "sonic": "At rest: a vocal with the brightness pulled back, extra chest and a "
                 "short, dark reverb. The darkness slowly breathes. Pushing in opens a "
                 "wide, night-time space behind the voice; shake swells the tail.",
        "chain": [
            {"effect": "SAMPLE"},
            {"effect": "HIGHPASS", "cutoff": 0.1},
            {"effect": "EQUALISER", "CUTOFF": 0.8, "Q": 0.35, "GAIN": -0.35},
            {"effect": "EQUALISER", "CUTOFF": 0.3, "Q": 0.5, "GAIN": 0.2},
            {"effect": "REVERB", "time": 0.6, "wet-level": 0.2, "dry-level": 1.0,
             "spring-mix": 0.0, "highpass-cutoff": 0.3},
        ],
        "handle": {"row": 4, "param": "wet-level", "depth": 0.5},
        "shake": {"row": 4, "param": "time", "depth": 0.35},
        "lfo": {"row": 2, "param": "GAIN", "depth": 0.1, "shape": "sine",
                "speed": 0.12, "phase": 0},
        "trigger": {"row": 0},
        "processing": "SAMPLE → HIGHPASS → high-shelf-style EQ cut (darker) → low-mid "
                      "EQ boost (chest) → REVERB with wet level on the handle.",
        "handle_text": "Opens the space: reverb wet level rises.",
        "handle_min": "Wet 0.20: close, dark room.",
        "handle_mid": "Wet 0.45: the voice sits inside a wide space.",
        "handle_max": "Wet 0.70: drifting, night-drive wash.",
        "curve": "Linear. Dry stays at 1.0 so the words never disappear.",
        "shake_text": "A tail swell: reverb time stretches from 0.60 to 0.95.",
        "lfo_text": "Slow sine (one cycle every eight seconds), ±0.1 on the darkening "
                    "EQ: the voice slowly breathes darker and lighter.",
        "live": "Sing melodic lines at rest; push in on held notes and the last word "
                "of each phrase.",
        "sources": "Melodic rap, sung hooks, the night bells loop.",
        "application": "Melodic trap verses, emo-rap, late-night hooks.",
        "limits": "Uses the chain's one REVERB, so no delay here: pair it with AFTER "
                  "HOURS when you want echoes.",
    },
    {
        "pack": "trap", "slot": 2, "name": "808 PRESSURE",
        "comment": "Weighty, saturated vocal that sits on heavy bass. Handle drives the "
                   "saturation, shake slams it.",
        "status": ACHIEVABLE,
        "purpose": "A loud, present, saturated rap vocal that cuts through a distorted "
                   "808 instead of getting buried under it.",
        "sonic": "At rest: a forward vocal with low-mid weight, a presence lift and a "
                 "controlled edge, with the sub range cleaned out to leave room for the "
                 "808. Pushing in drives it into hard, aggressive saturation.",
        "chain": [
            {"effect": "SAMPLE"},
            {"effect": "HIGHPASS", "cutoff": 0.08},
            {"effect": "EQUALISER", "CUTOFF": 0.25, "Q": 0.4, "GAIN": 0.3},
            {"effect": "DIST", "amount": 12.0, "mix": 0.25, "lowpass-cutoff": 0.7,
             "highpass-cutoff": 0.15},
            {"effect": "EQUALISER", "CUTOFF": 0.7, "Q": 0.5, "GAIN": 0.25},
            {"effect": "LOWPASS", "cutoff": 0.9},
        ],
        "handle": {"row": 3, "param": "mix", "depth": 0.45},
        "shake": {"row": 3, "param": "amount", "depth": 18.0},
        "trigger": {"row": 0},
        "processing": "SAMPLE → HIGHPASS (leave the sub to the 808) → low-mid weight EQ "
                      "→ DIST (mix on the handle) → presence EQ → LOWPASS to tame fizz.",
        "handle_text": "Adds pressure: distortion mix rises.",
        "handle_min": "Mix 0.25: controlled edge.",
        "handle_mid": "Mix 0.48: clearly saturated.",
        "handle_max": "Mix 0.70: aggressive, with clean signal still underneath.",
        "curve": "Linear. Mix stops at 0.70 to keep the words intelligible.",
        "shake_text": "A drive slam: distortion amount jumps from 12 to 30.",
        "lfo_text": "No LFO: steady and predictable for main vocals.",
        "live": "Rap verses at rest, push in for the hook, shake on the hardest "
                "word. Set the volume under the lid with the handle fully pushed.",
        "sources": "Main rap vocals, shouts, the 808 slide sample.",
        "application": "Hard verses, hooks over heavy bass, live sets.",
        "limits": "No compressor or limiter exists on the EP-2350; 'pressure' comes "
                  "from saturation and EQ, so peaks aren't controlled. Leave headroom.",
    },
    {
        "pack": "trap", "slot": 3, "name": "GLITCH TALK",
        "comment": "Gated, ring-modulated glitch voice for ad-libs. A 16th-note filter "
                   "gate and short repeats. Handle adds digital ring, shake stutters.",
        "status": CLOSEST,
        "purpose": "A broken, digital, rhythmically chopped voice for ad-libs and "
                   "experimental sections.",
        "sonic": "At rest: the voice is chopped between full and thin at 16th-note "
                 "speed (140 BPM), with short 16th repeats behind it. Pushing in blends "
                 "in a metallic ring-modulator tone. Shake throws the repeats into a "
                 "stuttering burst.",
        "chain": [
            {"effect": "SAMPLE"},
            {"effect": "HIGHPASS", "cutoff": 0.3},
            {"effect": "RING", "frequency": 1200.0, "mix": 0.1},
            {"effect": "DELAY", "time": TR_16TH, "echo": 0.45, "wet-level": 0.3,
             "dry-level": 1.0, "cross-feed": 0.2, "lowpass-cutoff": 0.7,
             "highpass-cutoff": 0.3, "balance": 0.5},
            {"effect": "LOWPASS", "cutoff": 0.85},
        ],
        "handle": {"row": 2, "param": "mix", "depth": 0.55},
        "shake": {"row": 3, "param": "echo", "depth": 0.35},
        "lfo": {"row": 1, "param": "cutoff", "depth": 0.28, "shape": "square",
                "speed": 9.33, "phase": 0},
        "trigger": {"row": 0},
        "processing": "SAMPLE → HIGHPASS gated by a fast square LFO → RING modulator "
                      "(mix on the handle) → 16th-note DELAY (feedback on the shake) → "
                      "LOWPASS.",
        "handle_text": "Digitises the voice: ring-mod mix rises.",
        "handle_min": "Ring mix 0.10: a hint of metal.",
        "handle_mid": "Ring mix 0.38: robotic, clanging.",
        "handle_max": "Ring mix 0.65: broken digital signal.",
        "curve": "Linear. A third of the un-ringed voice is always kept.",
        "shake_text": "A stutter burst: the 16th-note delay's feedback jumps from 0.45 "
                      "to 0.80, so the last syllable machine-guns before fading.",
        "lfo_text": "Square wave at 9.33 Hz (16th notes at 140 BPM), ±0.28 on the "
                    "high-pass: the voice flips between full (0.02) and thin (0.58).",
        "live": "Keep it for ad-libs only: switch in, fire the ad-lib, shake, switch "
                "back. Push the handle for robotic outros.",
        "sources": "Ad-libs, short shouts, the hat roll loop, percussion samples.",
        "application": "Ad-libs, breakdowns, experimental bridges, transitions.",
        "limits": "The EP-2350 has no true stutter or beat-repeat. This is the "
                  "closest interpretation: a filter gate plus short feedback repeats, "
                  "free-running, not synced. For other tempos change LFO speed "
                  "(BPM ÷ 15) and delay time (15 ÷ BPM).",
    },
    {
        "pack": "trap", "slot": 4, "name": "AFTER HOURS",
        "comment": "Long, dark, cross-fed delay with a little room. Handle raises the "
                   "echoes, shake builds feedback.",
        "status": ACHIEVABLE,
        "purpose": "Big, immersive echoes for hooks, melodic passages and outros.",
        "sonic": "At rest: quarter-note echoes (140 BPM) trail behind the voice, dark "
                 "and cross-fed so they weave rather than bounce, in a soft room. "
                 "Pushing in brings the echoes forward until the hook floats in them. "
                 "The echoes slowly darken and brighten.",
        "chain": [
            {"effect": "SAMPLE"},
            {"effect": "HIGHPASS", "cutoff": 0.07},
            {"effect": "LOWPASS", "cutoff": 0.75},
            {"effect": "DELAY", "time": TR_BEAT, "echo": 0.55, "wet-level": 0.3,
             "dry-level": 1.0, "cross-feed": 0.5, "lowpass-cutoff": 0.3,
             "highpass-cutoff": 0.25, "balance": 0.5},
            {"effect": "REVERB", "time": 0.85, "wet-level": 0.2, "dry-level": 1.0,
             "spring-mix": 0.0, "highpass-cutoff": 0.35},
        ],
        "handle": {"row": 3, "param": "wet-level", "depth": 0.5},
        "shake": {"row": 3, "param": "echo", "depth": 0.25},
        "lfo": {"row": 3, "param": "lowpass-cutoff", "depth": 0.08, "shape": "sine",
                "speed": 0.07, "phase": 0},
        "trigger": {"row": 0},
        "processing": "SAMPLE → HIGHPASS → LOWPASS (dark) → quarter-note DELAY, "
                      "cross-fed, wet level on the handle → REVERB room.",
        "handle_text": "Brings the echoes forward: delay wet level rises.",
        "handle_min": "Wet 0.30: a trail behind the voice.",
        "handle_mid": "Wet 0.55: the hook floats.",
        "handle_max": "Wet 0.80: immersive, the echoes nearly as loud as the voice.",
        "curve": "Linear. Feedback rests at 0.55 and peaks at 0.80, so it always dies "
                 "away.",
        "shake_text": "Feedback build: echo jumps from 0.55 to 0.80 and the repeats "
                      "swell before fading.",
        "lfo_text": "Very slow sine (one cycle every 14 seconds), ±0.08 on the repeats' "
                    "low-pass.",
        "live": "Sing the hook at rest, push on the last word of each line, switch to "
                "clean for the verse. For an outro, push in and let it ring.",
        "sources": "Hooks, melodic passages, outros, the ayy ad-lib, pad or bell "
                   "samples.",
        "application": "Hooks, outros, ambient bridges, the last 8 bars of a set.",
        "limits": "Not tempo-synced: 0.429 s is a quarter note at 140 BPM (or a half-"
                  "time 70 BPM 8th). For other tempos set `time` to 60 ÷ BPM.",
    },
]

# ---------------------------------------------------------------------------
# Samples (white button = select, grey button = play)
# Synthesized from scratch by tools/generate_samples.py.
# ---------------------------------------------------------------------------

SAMPLES = {
    "boom-bap": [
        {"pos": 0, "name": "dusty-break", "label": "dusty break", "playmode": "startstop",
         "fx": "VINYL SOUL",
         "desc": "2-bar 90 BPM boom bap break: swung kick, fat snare, hats and vinyl "
                 "crackle. Seamless loop."},
        {"pos": 1, "name": "tape-keys", "label": "tape keys", "playmode": "startstop",
         "fx": "TAPE DECK",
         "desc": "2-bar 90 BPM electric-piano phrase, minor 9th chords, soft and "
                 "slightly detuned. Seamless loop."},
        {"pos": 2, "name": "phone-voice", "label": "phone voice", "playmode": "oneshot",
         "fx": "TELEPHONE SOUL",
         "desc": "Synthesized two-syllable vocal phrase ('yeah-uh') in a telephone band, "
                 "with a line click."},
        {"pos": 3, "name": "horn-stab", "label": "horn stab", "playmode": "oneshot",
         "fx": "CRATE DIGGER",
         "desc": "Synthesized brass-section stab with a little dust: the classic chopped "
                 "hit, built to pitch down."},
    ],
    "trap": [
        {"pos": 0, "name": "night-bells", "label": "night bells", "playmode": "startstop",
         "fx": "NIGHT RIDER",
         "desc": "2-bar 140 BPM dark bell melody over a minor pad. Seamless loop."},
        {"pos": 1, "name": "808-slide", "label": "808 slide", "playmode": "oneshot",
         "fx": "808 PRESSURE",
         "desc": "Distorted 808 hit that slides down a fifth. Deep and long."},
        {"pos": 2, "name": "hat-roll", "label": "hat roll", "playmode": "startstop",
         "fx": "GLITCH TALK",
         "desc": "2-bar 140 BPM trap hi-hats with 16th, triplet and 32nd rolls, plus "
                 "clap. Seamless loop."},
        {"pos": 3, "name": "ayy-adlib", "label": "ayy ad-lib", "playmode": "oneshot",
         "fx": "AFTER HOURS",
         "desc": "Synthesized shouted 'ayy' ad-lib, short and bright, made to be "
                 "echoed."},
    ],
}
