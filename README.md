# HIP-HOP & BEAT CULTURE

**The mic is an instrument.**

Two FX packs for the teenage engineering **EP-2350 FX MIC**, built for rappers, beatmakers, vocal performers, samplers and experimental producers: dusty record warmth, cassette flutter, telephone hooks and chopped crate-digger texture in **Boom Bap Laboratory**; dark space, 808-ready saturation, glitch and long night-time echoes in **Trap Signal**. An independent community project by **Nola Drift**.

> Unofficial community project. Not made, endorsed or supported by teenage engineering. EP-2350 and FX MIC are their products.

📖 **[Open the guide on the FX-MIC hub](https://sammibabe666.github.io/unofficial-TE-FX-mic-hub/hip-hop.html)**: every effect explained, every sample and preview playable.

![Hip-Hop & Beat Culture artwork](Artwork/hip-hop-beat-culture.png)

## Download

| Download | What's inside |
|---|---|
| [**EP2350-HipHop-Boom-Bap-Laboratory.zip**](https://github.com/SammiBabe666/PROJECT-EP-2350-HIP-HOP-BEAT-CULTURE/raw/main/releases/EP2350-HipHop-Boom-Bap-Laboratory.zip) | The five Boom Bap Laboratory drive files (`config.json`, `1.wav`–`4.wav`) + the pack README |
| [**EP2350-HipHop-Trap-Signal.zip**](https://github.com/SammiBabe666/PROJECT-EP-2350-HIP-HOP-BEAT-CULTURE/raw/main/releases/EP2350-HipHop-Trap-Signal.zip) | The five Trap Signal drive files + the pack README |
| [**EP2350-HipHop-Beat-Culture-Complete.zip**](https://github.com/SammiBabe666/PROJECT-EP-2350-HIP-HOP-BEAT-CULTURE/raw/main/releases/EP2350-HipHop-Beat-Culture-Complete.zip) | Both packs (each with an `fx-mic-disk` folder, README and per-effect JSON), documentation, licence |

Previews: [boom bap laboratory](previews/boom-bap-laboratory-preview.mp3) · [trap signal](previews/trap-signal-preview.mp3)

The collection is also part of the hub's **download all collections** zip.

## The two packs

| | **01 · BOOM BAP LABORATORY** | **02 · TRAP SIGNAL** |
|---|---|---|
| Tagline | *Dig deeper. Speak warmer.* | *Low end. High pressure.* |
| Feel | Dusty, warm, analog, soulful | Modern, dark, aggressive, electronic |
| Tempo | 90 BPM | 140 BPM |
| Effects | VINYL SOUL · TAPE DECK · TELEPHONE SOUL · CRATE DIGGER | NIGHT RIDER · 808 PRESSURE · GLITCH TALK · AFTER HOURS |
| Samples | dusty break · tape keys · phone voice · horn stab | night bells · 808 slide · hat roll · ayy ad-lib |
| Guide | [Boom-Bap-Laboratory/README.md](Boom-Bap-Laboratory/README.md) | [Trap-Signal/README.md](Trap-Signal/README.md) |

## Slot assignments

Orange button: **clean → 1 → 2 → 3 → 4**. **Slot 0 is CLEAN**: the mic's built-in no-effect position. It isn't part of `config.json`, so no pack can overwrite it. Slots 1–4 are config positions `pos 0–3`.

| Slot | Boom Bap Laboratory | Trap Signal |
|---|---|---|
| **0** | CLEAN (built-in) | CLEAN (built-in) |
| **1** | **VINYL SOUL** · warm record voice; handle ages the record | **NIGHT RIDER** · dark melodic voice; handle opens the reverb |
| **2** | **TAPE DECK** · cassette saturation + flutter; handle records hotter | **808 PRESSURE** · weighty saturated vocal; handle adds drive |
| **3** | **TELEPHONE SOUL** · narrow-band hook voice; handle narrows the band | **GLITCH TALK** · gated, ring-modulated ad-lib voice; handle adds ring |
| **4** | **CRATE DIGGER** · 8th-note chop + echo; shake pitches samples down | **AFTER HOURS** · long cross-fed delay; handle raises the echoes |

Every chain starts with `SAMPLE`, so the four samples play through whichever effect is active. Full detail per effect (chain, every parameter, handle at 0/50/100%, limitations): [Documentation/FX-Reference.md](Documentation/FX-Reference.md).

## Quick reference

| Effect | Main vocals | Ad-libs | Hooks | Spoken word | Sampling | Live performance |
|---|---|---|---|---|---|---|
| **VINYL SOUL** | ★★ | ★ | ★ | ★★ | ★★ | ★★ |
| **TAPE DECK** | ★★ | · | ★★ | ★ | ★ | ★ |
| **TELEPHONE SOUL** | · | ★ | ★★ | ★★ | ★ | ★★ |
| **CRATE DIGGER** | · | ★★ | ★ | · | ★★ | ★ |
| **NIGHT RIDER** | ★★ | · | ★★ | ★ | ★ | ★★ |
| **808 PRESSURE** | ★★ | ★ | ★★ | · | ★ | ★★ |
| **GLITCH TALK** | · | ★★ | · | · | ★★ | ★ |
| **AFTER HOURS** | ★ | ★ | ★★ | ★ | ★ | ★★ |

★★ best fit · ★ works well · · not what it's for. More: [Documentation/Quick-Reference.md](Documentation/Quick-Reference.md).

## Install

1. Update the mic to the latest firmware (eject-to-reload needs 1.0.5 or newer).
2. Remove the lower lid, connect USB-C to your computer and push the handle to power on. The **fx-mic disk** drive appears.
3. **Back up** everything already on the drive. That's how you restore your original setup.
4. Copy one pack's **five files** (`config.json`, `1.wav`–`4.wav`) to the **root** of the drive. In this repo and the complete zip they're in the pack's `fx-mic-disk` folder; in a single-pack zip they're in the pack folder. Copy the files, not the folder. On a Mac, run `dot_clean "/Volumes/fx-mic disk"` afterwards.
5. Eject. The mic restarts with the pack.

One pack lives on the mic at a time. If it won't start, hold **white + grey** while it powers on and replace `config.json`. More: [Documentation/Installation.md](Documentation/Installation.md).

## EP-2350 compatibility

Built against the [official EP-2350 guide](https://teenage.engineering/guides/ep-2350) using only documented effects and parameters: `SAMPLE`, `LOWPASS`, `HIGHPASS`, `EQUALISER`, `DIST`, `HARMONY`, `RING`, `DELAY`, `REVERB`. `DELAY`, `REVERB` and `HARMONY` appear at most once per chain. No `BUS` routing, no undocumented keys. The EP-2350 has no stutter, slicer, looper, compressor, bit-crusher, noise generator or tempo sync, so effects that suggest those (CRATE DIGGER, GLITCH TALK) are honest *closest achievable interpretations*, explained in each README. Boom Bap Laboratory uses 57% of the ≈1 MB disk, Trap Signal 44%.

Every config passes [`tools/validate.py`](tools/validate.py): strict JSON, four presets at `pos 0–3`, documented names and ranges only, every handle/shake/LFO combination in range in the worst case, delay feedback never above 0.85, one SAMPLE row with the trigger on it, samples `1.wav`–`4.wav` in an accepted format, payload within the disk limit. They also pass the hub's own installation checker. **This is static validation; the packs haven't been confirmed on a physical EP-2350 yet.** Delay time is read as seconds and LFO speed as cycles per second (the guide doesn't specify units).

The presets also load in the hub's [ND FX Maker](https://sammibabe666.github.io/unofficial-TE-FX-mic-hub/build.html), so you can mix them with effects and sounds from every other collection.

## Repository layout

```
Boom-Bap-Laboratory/
  fx-mic-disk/         config.json + 1-4.wav  → copy these five files to the drive root
  presets/             each effect as its own JSON
  README.md            the pack guide
Trap-Signal/           the same
Documentation/         FX reference, quick reference, installation, sample inventory, design notes
Artwork/               collection and pack artwork (SVG + 1200 px PNG)
releases/              the three download zips
previews/              rendered preview demos (mp3)
tools/
  presets.py           every preset and sample defined once (edit here)
  generate_samples.py  synthesizes the 8 samples (deterministic)
  artwork.py           draws the artwork
  build.py             writes the pack folders, READMEs, docs and zips
  render_previews.py   renders the preview demos from the samples
  validate.py          static checks against the EP-2350 guide
  export_hub.py        publishes the collection page and files to the FX-MIC hub
```

Rebuild everything (Python 3, numpy, scipy; ffmpeg for the mp3 previews; rsvg-convert for the PNGs):

```
python3 tools/generate_samples.py && python3 tools/build.py && python3 tools/render_previews.py && python3 tools/validate.py
```

## Licence & commercial use

Samples, presets, previews, artwork and documentation: **CC BY 4.0**. Use them in any music, including commercial releases, sets and streams; credit "Nola Drift" where credits are listed. Scripts in `tools/`: MIT. See [LICENSE](LICENSE). No teenage engineering factory samples, proprietary assets, sampled records or commercial music are included: every sound was synthesized from scratch.

---

An independent community project by **Nola Drift** · [FX-MIC hub](https://sammibabe666.github.io/unofficial-TE-FX-mic-hub/) · [buy me a coffee](https://buymeacoffee.com/sammibabe666)
