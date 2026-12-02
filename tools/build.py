#!/usr/bin/env python3
"""
Build everything that ships from tools/presets.py.

    python3 tools/generate_samples.py   # synthesize WAVs into build/samples/
    python3 tools/build.py              # pack folders, READMEs, docs, artwork, release zips
    python3 tools/render_previews.py    # preview demos in previews/
    python3 tools/validate.py           # check it all against the EP-2350 rules

Outputs:
    Boom-Bap-Laboratory/fx-mic-disk/   config.json + 1.wav-4.wav  (copy these 5 files to the drive root)
    Boom-Bap-Laboratory/presets/       each effect as its own JSON
    Boom-Bap-Laboratory/README.md      pack guide
    Trap-Signal/...                    the same
    Documentation/                     FX reference, quick reference, sample inventory
    Artwork/                           collection and pack artwork (SVG + PNG)
    releases/EP2350-HipHop-Boom-Bap-Laboratory.zip     the pack: 5 drive files + README
    releases/EP2350-HipHop-Trap-Signal.zip             the pack: 5 drive files + README
    releases/EP2350-HipHop-Beat-Culture-Complete.zip   both packs + docs + licence
"""
import json
import os
import shutil
import sys
import wave
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from presets import COLLECTION, PACKS, PRESETS, SAMPLES  # noqa: E402
import artwork  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAMPLE_SRC = os.path.join(ROOT, "build", "samples")
REPO = "https://github.com/SammiBabe666/PROJECT-EP-2350-HIP-HOP-BEAT-CULTURE"
HUB_PAGE = "https://sammibabe666.github.io/unofficial-TE-FX-mic-hub/hip-hop.html"
ALL_ZIP = "EP2350-HipHop-Beat-Culture-Complete"
ZIP_DATE = (2026, 12, 2, 0, 0, 0)  # fixed timestamp → byte-identical zips
FIVE = ["config.json", "1.wav", "2.wav", "3.wav", "4.wav"]
DISK = "fx-mic-disk"
MODE_TEXT = {"oneshot": "one-shot", "startstop": "start/stop loop", "hold": "hold"}

# Quick reference: 2 = best fit, 1 = works well, 0 = not what it's for.
USES = ["Main vocals", "Ad-libs", "Hooks", "Spoken word", "Sampling", "Live performance"]
QUICK = {
    "VINYL SOUL":     [2, 1, 1, 2, 2, 2],
    "TAPE DECK":      [2, 0, 2, 1, 1, 1],
    "TELEPHONE SOUL": [0, 1, 2, 2, 1, 2],
    "CRATE DIGGER":   [0, 2, 1, 0, 2, 1],
    "NIGHT RIDER":    [2, 0, 2, 1, 1, 2],
    "808 PRESSURE":   [2, 1, 2, 0, 1, 2],
    "GLITCH TALK":    [0, 2, 0, 0, 2, 1],
    "AFTER HOURS":    [1, 1, 2, 1, 1, 2],
}
MARK = {2: "★★", 1: "★", 0: "·"}


def pack_presets(pack_key):
    return sorted((p for p in PRESETS if p["pack"] == pack_key), key=lambda p: p["slot"])


def slug(name):
    return name.lower().replace(" ", "-")


def preset_json(p):
    out = {"pos": p["slot"] - 1, "name": p["name"], "comment": p["comment"],
           "list": p["chain"], "handle": p["handle"], "shake": p["shake"]}
    if p.get("lfo"):
        out["lfo"] = p["lfo"]
    out["trigger"] = p["trigger"]
    return out


def config_for(pack_key):
    return {
        "name": PACKS[pack_key]["title"],
        "samples": [{"pos": s["pos"], "file": f"{s['pos'] + 1}.wav",
                     "playmode": s["playmode"]} for s in SAMPLES[pack_key]],
        "presets": [preset_json(p) for p in pack_presets(pack_key)],
    }


def zwrite(z, arcname, path=None, data=None):
    info = zipfile.ZipInfo(arcname, ZIP_DATE)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o644 << 16
    if path is not None:
        with open(path, "rb") as f:
            data = f.read()
    z.writestr(info, data)


def fmt(b):
    return "none" if not b else "`" + json.dumps(b) + "`"


def chain_text(p):
    return " → ".join(
        e["effect"] + (" (" + ", ".join(f"{k} {v}" for k, v in e.items() if k != "effect") + ")"
                       if len(e) > 1 else "")
        for e in p["chain"])


def quick_table(keys=None):
    names = [p["name"] for k in (keys or PACKS) for p in pack_presets(k)]
    lines = ["| Effect | " + " | ".join(USES) + " |",
             "|---|" + "---|" * len(USES)]
    for n in names:
        lines.append(f"| **{n}** | " + " | ".join(MARK[v] for v in QUICK[n]) + " |")
    lines += ["", "★★ best fit · ★ works well · · not what it's for"]
    return lines


INSTALL = [
    "1. Update the mic to the latest firmware from teenage.engineering/downloads "
    "(reloading a config by ejecting needs 1.0.5 or newer).",
    "2. Remove the lower lid, connect USB-C to your computer and push the handle to power "
    "on. A drive called **fx-mic disk** appears.",
    "3. **Back up** every file already on the drive into a folder on your computer. That "
    "backup is how you get your original setup back.",
    "4. Open this pack's `fx-mic-disk` folder (in the single-pack zip the files sit "
    "directly in the pack folder) and copy its **five files**, `config.json` and "
    "`1.wav`–`4.wav`, to the **root** of the drive, replacing what's there. Copy the "
    "files, not the folder.",
    "5. On a Mac, run `dot_clean \"/Volumes/fx-mic disk\"` to remove hidden `._` files.",
    "6. Eject. The mic restarts with the pack loaded.",
    "",
    "One pack lives on the mic at a time. If it won't start, hold **white + grey** while it "
    "powers on and replace `config.json`. To restore, copy your backup back and eject.",
]


def write_pack_readme(pack_key, d):
    pk = PACKS[pack_key]
    other = [k for k in PACKS if k != pack_key][0]
    ps = pack_presets(pack_key)
    L = [f"# {pk['title']}", "",
         f"**{'. '.join(x.capitalize() for x in pk['tagline'].split('. '))}** · part of **{COLLECTION['title']}**, an "
         f"independent community project by **Nola Drift** for the teenage engineering "
         f"EP-2350 FX MIC.", "",
         "> Unofficial. Not made, endorsed or supported by teenage engineering.", "",
         "## The collection", "", COLLECTION["description"], "",
         f"This is pack {list(PACKS).index(pack_key) + 1} of 2. The other one is "
         f"[{PACKS[other]['title']}](../{PACKS[other]['folder']}/README.md).", "",
         "## This pack", "", pk["description"], "",
         f"*{pk['identity']}* Tuned for **{pk['bpm']} BPM** ({pk['genre']}).", "",
         "## Slot assignments", "",
         "The orange button steps **clean → 1 → 2 → 3 → 4**. Slot 0 is the mic's own "
         "built-in no-effect position: it's never overwritten, so your clean mic is always "
         "one press away.", "",
         "| Slot | Effect | What it is | Handle | Shake | LFO |",
         "|---|---|---|---|---|---|",
         "| **0** | **CLEAN** | Built-in bypass (not in config.json, can't be changed) | — | — | — |"]
    for p in ps:
        L.append(f"| **{p['slot']}** | **{p['name']}** | {p['purpose']} | {p['handle_text']} "
                 f"| {p['shake_text']} | {p['lfo_text']} |")
    L += ["", "## The effects", ""]
    for p in ps:
        L += [f"### {p['slot']} · {p['name']}", "", p["sonic"], "",
              f"- **When to use it:** {p['application']}",
              f"- **Works on:** {p['sources']}",
              f"- **Perform:** {p['live']}",
              f"- **Handle:** 0% {p['handle_min']} · 50% {p['handle_mid']} · 100% {p['handle_max']}",
              f"- **Status:** {p['status']}. {p['limits']}", ""]
    L += ["## Technical parameters", "",
          "Config positions `pos 0–3` are slots 1–4. Every chain starts with `SAMPLE` "
          "(row 0, the trigger row), so the pack's sounds play through whichever effect is "
          "active. Handle value = base + depth × handle position.", ""]
    for p in ps:
        L += [f"**{p['slot']}. {p['name']}** · {chain_text(p)}  ",
              f"handle {fmt(p['handle'])} · shake {fmt(p['shake'])} · LFO {fmt(p.get('lfo'))}", ""]
    L += ["Each effect is also in [`presets/`](presets/) as its own JSON, and in the hub's "
          "[ND FX Maker](https://sammibabe666.github.io/unofficial-TE-FX-mic-hub/build.html).", "",
          "## The four samples", "",
          "White button picks a slot, grey plays it. All original, synthesized from scratch.", "",
          "| Slot | Sample | Mode | Made for | Description |", "|---|---|---|---|---|"]
    for s in SAMPLES[pack_key]:
        L.append(f"| {s['pos'] + 1} | **{s['label']}** | {MODE_TEXT[s['playmode']]} | {s['fx']} | {s['desc']} |")
    L += ["", "## Quick reference", ""] + quick_table([pack_key]) + [
        "", "## Installation", ""] + INSTALL + [
        "", "## Creative use cases", ""]
    L += [f"- **{p['name']}**: {p['application']}" for p in ps]
    L += ["", "## Performance suggestions", "",
          "- Every preset rests close to a usable vocal. Leave it on and push only when you "
          "need the move.",
          "- Shake is punctuation: one flick on the word you want to hit.",
          "- Set the output volume under the lid with the handle **fully pushed**, so the "
          "loudest setting never clips your interface or PA.",
          "- Keep slot 0 (clean) for verses where every word matters and switch in for "
          "hooks, ad-libs and transitions.",
          f"- The delays and LFOs run freely at {pk['bpm']} BPM: the EP-2350 has no tempo "
          "sync. Each effect's limitation note says how to retune it.", "",
          "## Known limitations", "",
          "- **Not yet tested on a physical EP-2350.** Every file passes static validation "
          "against the official guide (`tools/validate.py`), but the exact sound on hardware "
          "is unconfirmed.",
          "- The guide doesn't give units for delay `time` or LFO `speed`. They're read as "
          "seconds and cycles per second.",
          "- No stutter, slicer, looper, compressor, bit-crusher, noise generator or tempo "
          "sync exists on the mic; effects marked *closest achievable interpretation* explain "
          "what they do instead."]
    L += [f"- {p['name']}: {p['limits']}" for p in ps if p["status"] != "Achievable"]
    L += ["", "## Licence", "",
          "Sounds, presets and docs: CC BY 4.0, free for any music including commercial "
          "releases; credit \"Nola Drift\". See [LICENSE](../LICENSE).", "",
          f"Guide with playable sounds: {HUB_PAGE}", ""]
    with open(os.path.join(d, "README.md"), "w") as f:
        f.write("\n".join(L))


def build_pack(pack_key):
    pk = PACKS[pack_key]
    d = os.path.join(ROOT, pk["folder"])
    shutil.rmtree(d, ignore_errors=True)
    disk = os.path.join(d, DISK)
    os.makedirs(disk)
    os.makedirs(os.path.join(d, "presets"))
    with open(os.path.join(disk, "config.json"), "w") as f:
        json.dump(config_for(pack_key), f, indent=2)
        f.write("\n")
    for s in SAMPLES[pack_key]:
        shutil.copy(os.path.join(SAMPLE_SRC, s["name"] + ".wav"),
                    os.path.join(disk, f"{s['pos'] + 1}.wav"))
    for p in pack_presets(pack_key):
        with open(os.path.join(d, "presets", f"{p['slot']}-{slug(p['name'])}.json"), "w") as f:
            json.dump(preset_json(p), f, indent=2)
            f.write("\n")
    write_pack_readme(pack_key, d)
    with zipfile.ZipFile(os.path.join(ROOT, "releases", pk["zip"] + ".zip"), "w") as z:
        for fn in FIVE:
            zwrite(z, f"{pk['folder']}/{fn}", os.path.join(disk, fn))
        zwrite(z, f"{pk['folder']}/README.md", os.path.join(d, "README.md"))


def build_collection_zip():
    with zipfile.ZipFile(os.path.join(ROOT, "releases", ALL_ZIP + ".zip"), "w") as z:
        for fn in ("README.md", "LICENSE"):
            zwrite(z, f"{ALL_ZIP}/{fn}", os.path.join(ROOT, fn))
        for top in [pk["folder"] for pk in PACKS.values()] + ["Documentation"]:
            for dirpath, dirs, files in sorted(os.walk(os.path.join(ROOT, top))):
                dirs.sort()
                for fn in sorted(files):
                    full = os.path.join(dirpath, fn)
                    zwrite(z, f"{ALL_ZIP}/{os.path.relpath(full, ROOT)}", full)


def write_reference():
    lines = ["# FX Reference — all 8 effects", "",
             "_Generated by `tools/build.py` from `tools/presets.py`. Edit the source, not "
             "this file._", "",
             "Slot 0 is CLEAN on both packs: the orange button's built-in no-effect "
             "position, untouched by any config. Slots 1–4 are config positions 0–3. Handle "
             "values follow the documented mapping (value = base + depth × handle "
             "position). Delay time is read as seconds and LFO speed as cycles per second.", ""]
    for pack_key, pk in PACKS.items():
        lines += [f"## {pk['title']} — {pk['tagline']}", "", pk["description"],
                  "", f"Tempo: {pk['bpm']} BPM.", ""]
        for p in pack_presets(pack_key):
            lines += [
                f"### {p['slot']}. {p['name']}", "",
                f"**Status:** {p['status']}", "",
                f"**Purpose:** {p['purpose']}", "",
                f"**Sound:** {p['sonic']}", "",
                f"**Chain:** {p['processing']}", "",
                f"**Parameters:** {chain_text(p)}", "",
                f"**Modulation:** handle {fmt(p['handle'])} · shake {fmt(p['shake'])} · "
                f"LFO {fmt(p.get('lfo'))} · trigger row 0", "",
                "| Handle | What you hear |", "|---|---|",
                f"| 0% | {p['handle_min']} |", f"| 50% | {p['handle_mid']} |",
                f"| 100% | {p['handle_max']} |", "",
                f"- **Handle:** {p['handle_text']} {p['curve']}",
                f"- **Shake:** {p['shake_text']}",
                f"- **LFO:** {p['lfo_text']}",
                f"- **Perform:** {p['live']}",
                f"- **Source material:** {p['sources']}",
                f"- **Use for:** {p['application']}",
                f"- **Limitations:** {p['limits']}", ""]
    with open(os.path.join(ROOT, "Documentation", "FX-Reference.md"), "w") as f:
        f.write("\n".join(lines))


def write_quick_reference():
    L = ["# Quick Reference", "", "_Generated by `tools/build.py`._", "",
         "Which effect for which job. Both packs together; only one pack fits on the mic at "
         "a time.", ""] + quick_table() + ["", "## In one line each", ""]
    for k, pk in PACKS.items():
        L += [f"### {pk['title']}", ""]
        L += [f"{p['slot']}. **{p['name']}** — {p['application']}" for p in pack_presets(k)]
        L.append("")
    L += ["## Which pack?", "",
          "| | Boom Bap Laboratory | Trap Signal |", "|---|---|---|",
          "| Feel | Dusty, warm, analog, soulful | Dark, heavy, aggressive, electronic |",
          "| Tempo | 90 BPM | 140 BPM |",
          "| Start here if… | you rap over sampled, swung beats | you rap or sing over 808s |", ""]
    with open(os.path.join(ROOT, "Documentation", "Quick-Reference.md"), "w") as f:
        f.write("\n".join(L))


def write_sample_inventory():
    lines = ["# Sample Inventory", "", "_Generated by `tools/build.py`._", "",
             "All eight samples were synthesized from scratch by `tools/generate_samples.py` "
             "(oscillators, filtered noise, FM and simple formant filters; fixed random seed, "
             "so they rebuild byte-for-byte). No recordings, no teenage engineering factory "
             "sounds, no third-party or commercial music, no sampled records. Licence: CC BY "
             "4.0, free for commercial use, credit \"Nola Drift\".", "",
             "Format: WAV PCM, 22,050 Hz, 16-bit, mono, peaks at −3 dBFS, TPDF dither. Loops "
             "are exactly two bars (Boom Bap Laboratory 90 BPM, Trap Signal 140 BPM) and wrap "
             "their tails so they repeat without a click.", ""]
    for pack_key, pk in PACKS.items():
        lines += [f"## {pk['title']}", "",
                  "| Slot | File | Name | Play mode | Length | Made for | Description |",
                  "|---|---|---|---|---|---|---|"]
        for s in SAMPLES[pack_key]:
            path = os.path.join(ROOT, pk["folder"], DISK, f"{s['pos'] + 1}.wav")
            with wave.open(path) as w:
                dur = w.getnframes() / w.getframerate()
            lines.append(f"| {s['pos'] + 1} | `{pk['folder']}/{DISK}/{s['pos'] + 1}.wav` | "
                         f"{s['label']} | {MODE_TEXT[s['playmode']]} | {dur:.2f} s | {s['fx']} "
                         f"| {s['desc']} |")
        lines.append("")
    with open(os.path.join(ROOT, "Documentation", "Sample-Inventory.md"), "w") as f:
        f.write("\n".join(lines))


def main():
    missing = [s["name"] for v in SAMPLES.values() for s in v
               if not os.path.exists(os.path.join(SAMPLE_SRC, s["name"] + ".wav"))]
    if missing:
        sys.exit("Run tools/generate_samples.py first (missing: " + ", ".join(missing) + ")")
    shutil.rmtree(os.path.join(ROOT, "releases"), ignore_errors=True)
    os.makedirs(os.path.join(ROOT, "releases"))
    os.makedirs(os.path.join(ROOT, "Documentation"), exist_ok=True)
    artwork.write_all()
    for key in PACKS:
        build_pack(key)
    write_reference()
    write_quick_reference()
    write_sample_inventory()
    build_collection_zip()
    print("built: pack folders, READMEs, Documentation/, Artwork/, releases/*.zip")


if __name__ == "__main__":
    main()
