# Installation

## What you need

- A teenage engineering **EP-2350 FX MIC**, updated to the latest firmware (teenage.engineering/downloads). Reloading a config by ejecting needs firmware 1.0.5 or newer.
- A USB-C cable and a computer.
- One pack: `EP2350-HipHop-Boom-Bap-Laboratory.zip` or `EP2350-HipHop-Trap-Signal.zip`, or the complete collection (both packs), or the hub's "download all collections" zip.

## Where the five files are

| You downloaded | The five files are in |
|---|---|
| A single-pack zip | `Boom-Bap-Laboratory/` or `Trap-Signal/` (next to the pack README) |
| The complete collection zip | `Boom-Bap-Laboratory/fx-mic-disk/` or `Trap-Signal/fx-mic-disk/` |
| The hub's download-all zip | `NN HIP-HOP & BEAT CULTURE/<pack>/fx-mic-disk/` |
| This GitHub repo | `<pack>/fx-mic-disk/` |

The five files are always `config.json`, `1.wav`, `2.wav`, `3.wav`, `4.wav`. Nothing else goes on the drive: not the README, not the `presets/` folder.

## Install a pack

1. Unzip the download and find the pack's five files (table above).
2. Remove the mic's lower lid, connect USB-C and push the handle to power it on. A drive called **fx-mic disk** appears.
3. **Back up** every file already on the drive into a folder on your computer.
4. Copy the five files to the **root** of the drive, replacing what's there. Copy the files, not the folder.
5. On a Mac, run `dot_clean "/Volumes/fx-mic disk"` to remove hidden `._` files.
6. Eject the drive. The mic restarts and loads the pack.

Only one pack fits on the mic at a time. To switch, repeat with the other pack's five files.

## Play it

| Control | What it does |
|---|---|
| Orange button | **clean (slot 0, built-in bypass)** → fx 1 → fx 2 → fx 3 → fx 4 |
| White button | selects sample slot 1–4 |
| Grey button | plays the selected sample (one-shot or start/stop loop, per sample) |
| Handle | moves each effect's main control (see FX-Reference.md) |
| Shake | a momentary accent, different for every effect |

CRATE DIGGER's shake pitches **samples** down: trigger the horn stab (white to slot 4, grey) and shake.

## Restore your original setup

Copy your backup from step 3 back to the root of the drive, replacing the pack, and eject. teenage engineering doesn't publish a factory config file, so keep that backup. The hub's [Recovery & Safety Center](https://sammibabe666.github.io/unofficial-TE-FX-mic-hub/recovery.html) walks through it.

## Troubleshooting

| Problem | Fix |
|---|---|
| Mic won't start after copying | Connect it and hold **white + grey** while it powers on. It skips the config so you can replace `config.json`. |
| White button plays the built-in sounds | The WAVs didn't copy. Copy all five files again. |
| "Not enough disk space" on an almost empty drive | Hidden files. Run `dot_clean` (Mac) or reformat the drive as FAT and copy again. |
| You copied the `fx-mic-disk` folder itself | The mic only reads the root. Move the five files out of the folder. |
| Echoes or chops off-tempo | Boom Bap Laboratory is set for 90 BPM, Trap Signal for 140 BPM, free-running. Change the delay `time` or LFO `speed` in config.json; each effect's limitation note in the pack README gives the formula. |
| Too loud with 808 PRESSURE or TAPE DECK pushed | The output has no limiter. Set the volume under the lid with the handle fully pushed. |
| TAPE DECK sounds slightly late or smeared | It uses the pitch shifter for flutter. That's the trade-off; use VINYL SOUL for a dry, latency-free warm voice. |

Check a download before you copy it with the hub's [installation assistant](https://sammibabe666.github.io/unofficial-TE-FX-mic-hub/#assistant).
