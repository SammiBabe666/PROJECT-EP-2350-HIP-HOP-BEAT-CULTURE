"""
Original artwork for HIP-HOP & BEAT CULTURE, drawn as plain SVG.

Shared by tools/build.py (writes Artwork/*.svg and *.png) and tools/export_hub.py
(inlines it on the hub page). No teenage engineering marks, logos or product
renders are used: the hardware references are generic (pads, a cassette, a
record, a meter, a waveform).

    python3 tools/artwork.py      # writes Artwork/ (PNG needs rsvg-convert)
"""
import math
import os
import random
import shutil
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MONO = "ui-monospace,Menlo,Consolas,monospace"

# palette
BB = {"bg": "#1f1610", "panel": "#2b2018", "cream": "#efe3c8", "mustard": "#d9a441",
      "brick": "#b5452b", "olive": "#7c7a3a", "line": "#4a3a2c"}
TR = {"bg": "#09080d", "panel": "#14121c", "violet": "#8a4dff", "red": "#ff2e4d",
      "chrome": "#d6d6e0", "line": "#2a2638"}


def boom_bap(cls="art", uid="bb"):
    rnd = random.Random(90)
    # 4x4 sampler pads, a few lit
    lit = {(0, 0): BB["brick"], (1, 2): BB["mustard"], (2, 1): BB["mustard"], (3, 3): BB["brick"]}
    pads = "".join(
        f'<rect x="{34 + c * 30}" y="{150 + r * 30}" width="24" height="24" rx="4" '
        f'fill="{lit.get((r, c), BB["panel"])}" stroke="{BB["line"]}"/>'
        for r in range(4) for c in range(4))
    # vinyl record (top right), grooves
    grooves = "".join(f'<circle cx="208" cy="82" r="{r}" fill="none" stroke="#1a120c" '
                      f'stroke-width=".7" opacity=".9"/>' for r in range(22, 58, 4))
    # cassette (bottom right)
    cass = ('<rect x="164" y="176" width="100" height="64" rx="6" fill="' + BB["cream"] + '"/>'
            '<rect x="174" y="186" width="80" height="22" rx="3" fill="' + BB["mustard"] + '"/>'
            '<text x="214" y="201" text-anchor="middle" font-family="' + MONO + '" font-size="8" '
            'fill="' + BB["bg"] + '" letter-spacing="1">SIDE A · 90</text>'
            '<rect x="186" y="214" width="56" height="16" rx="8" fill="' + BB["bg"] + '"/>'
            '<circle cx="196" cy="222" r="5" fill="' + BB["cream"] + '"/>'
            '<circle cx="232" cy="222" r="5" fill="' + BB["cream"] + '"/>')
    # VU meter (top left)
    ticks = "".join(
        f'<line x1="{80 + 38 * math.cos(math.radians(a)):.1f}" y1="{100 - 38 * math.sin(math.radians(a)):.1f}" '
        f'x2="{80 + 44 * math.cos(math.radians(a)):.1f}" y2="{100 - 44 * math.sin(math.radians(a)):.1f}" '
        f'stroke="{BB["brick"] if a < 60 else BB["bg"]}" stroke-width="1.4"/>'
        for a in range(150, 25, -12))
    vu = (f'<rect x="28" y="40" width="104" height="76" rx="6" fill="{BB["cream"]}"/>{ticks}'
          f'<line x1="80" y1="100" x2="{80 + 40 * math.cos(math.radians(62)):.1f}" '
          f'y2="{100 - 40 * math.sin(math.radians(62)):.1f}" stroke="{BB["bg"]}" stroke-width="1.6"/>'
          f'<circle cx="80" cy="100" r="3" fill="{BB["bg"]}"/>'
          f'<text x="80" y="111" text-anchor="middle" font-family="{MONO}" font-size="6" fill="{BB["bg"]}">VU</text>')
    dust = "".join(f'<circle cx="{rnd.uniform(14, 276):.0f}" cy="{rnd.uniform(14, 276):.0f}" '
                   f'r="{rnd.uniform(.4, 1.3):.1f}" fill="{BB["cream"]}" opacity="{rnd.uniform(.08, .3):.2f}"/>'
                   for _ in range(70))
    return (f'<svg class="{cls}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 290 290" role="img" '
            f'aria-label="Boom Bap Laboratory artwork: a VU meter, a vinyl record, sampler pads and a cassette on dusty brown">'
            f'<defs><radialGradient id="{uid}g" cx=".3" cy=".2" r=".9"><stop offset="0" stop-color="#3a2a1c"/>'
            f'<stop offset="1" stop-color="{BB["bg"]}"/></radialGradient></defs>'
            f'<rect width="290" height="290" rx="18" fill="url(#{uid}g)"/>'
            f'<rect x="16" y="16" width="258" height="258" rx="10" fill="none" stroke="{BB["line"]}"/>'
            f'{vu}<circle cx="208" cy="82" r="60" fill="#120c08"/>{grooves}'
            f'<circle cx="208" cy="82" r="18" fill="{BB["brick"]}"/><circle cx="208" cy="82" r="2.5" fill="{BB["cream"]}"/>'
            f'{pads}{cass}{dust}'
            f'<text x="34" y="140" font-family="{MONO}" font-size="8" fill="{BB["mustard"]}" '
            f'letter-spacing="1.5">BOOM BAP LAB</text></svg>')


def trap(cls="art", uid="tr"):
    rnd = random.Random(140)
    # 808 waveform: decaying sine
    pts = " ".join(f"{24 + i * 1.2:.1f},{150 - 58 * math.exp(-i / 70) * math.sin(i / (6 + i / 40)):.1f}"
                   for i in range(203))
    glitch = "".join(
        f'<rect x="{rnd.uniform(20, 240):.0f}" y="{rnd.uniform(40, 250):.0f}" '
        f'width="{rnd.uniform(10, 60):.0f}" height="{rnd.choice([2, 3, 4, 6])}" '
        f'fill="{rnd.choice([TR["violet"], TR["red"], TR["chrome"]])}" opacity="{rnd.uniform(.25, .8):.2f}"/>'
        for _ in range(16))
    bars = "".join(
        f'<rect x="{30 + i * 15}" y="{262 - h}" width="9" height="{h}" fill="{TR["violet"] if h < 40 else TR["red"]}"/>'
        for i, h in enumerate([18, 30, 52, 44, 26, 12, 36, 58, 40, 22, 14, 34, 48, 28, 16]))
    return (f'<svg class="{cls}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 290 290" role="img" '
            f'aria-label="Trap Signal artwork: a red 808 waveform and violet glitch bars on black">'
            f'<defs><radialGradient id="{uid}g" cx=".75" cy=".25" r=".8"><stop offset="0" stop-color="#2a1442"/>'
            f'<stop offset="1" stop-color="{TR["bg"]}"/></radialGradient></defs>'
            f'<rect width="290" height="290" rx="18" fill="url(#{uid}g)"/>'
            f'<rect x="16" y="16" width="258" height="258" rx="10" fill="none" stroke="{TR["line"]}"/>'
            f'<line x1="24" y1="150" x2="266" y2="150" stroke="{TR["line"]}"/>'
            f'<polyline points="{pts}" fill="none" stroke="{TR["red"]}" stroke-width="2.4" stroke-linejoin="round"/>'
            f'{glitch}{bars}'
            f'<text x="28" y="40" font-family="{MONO}" font-size="8" fill="{TR["chrome"]}" '
            f'letter-spacing="1.5">TRAP SIGNAL · 140</text>'
            f'<text x="262" y="40" text-anchor="end" font-family="{MONO}" font-size="8" fill="{TR["red"]}">● REC</text></svg>')


def hero(cls="art"):
    def inner(svg):
        return svg.split(">", 1)[1].rsplit("</svg>", 1)[0]
    return (f'<svg class="{cls}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 290 290" role="img" '
            'aria-label="Hip-Hop and Beat Culture artwork: dusty boom bap gear and a dark trap waveform, split diagonally">'
            '<defs><clipPath id="hhtl"><path d="M0 0H290L0 290Z"/></clipPath>'
            '<clipPath id="hhbr"><path d="M290 0V290H0Z"/></clipPath></defs>'
            f'<g clip-path="url(#hhtl)">{inner(boom_bap("x", "hbb"))}</g>'
            f'<g clip-path="url(#hhbr)">{inner(trap("x", "htr"))}</g>'
            '<path d="M290 0L0 290" stroke="#efe3c8" stroke-width="3"/></svg>')


def write_all():
    out = os.path.join(ROOT, "Artwork")
    os.makedirs(out, exist_ok=True)
    files = {"hip-hop-beat-culture": hero(), "boom-bap-laboratory": boom_bap(),
             "trap-signal": trap()}
    for name, svg in files.items():
        p = os.path.join(out, name + ".svg")
        with open(p, "w") as f:
            f.write(svg + "\n")
        if shutil.which("rsvg-convert"):
            subprocess.run(["rsvg-convert", "-w", "1200", "-h", "1200", p, "-o",
                            os.path.join(out, name + ".png")], check=True)
    return list(files)


if __name__ == "__main__":
    print("artwork:", ", ".join(write_all()))
