#!/usr/bin/env python3
"""Lock the Character, Lock the Look - make.fun entry.

Writes one reusable AI video formula (max 1000 chars) that keeps an
original animated character recognizable in every shot, with a steady
voice, clean sound and a polished finish, to /output/entry.txt.
Revision: first draft ran 1474 chars, so this version keeps every
required block (sheet, template, continuity, sound, finish, fixes)
but compresses wording to fit the 1000-char gate with margin.
"""

import os
import sys

FORMULA = (
    "LOCK-LOOK Pip:9,teal bob+amber clip,round face,3-head body,"
    "mustard hoodie,red sneakers,#0E7C7B/#F2B705/#E4572E. "
    "1 SHEET front/side/back+6 expressions+4 poses,white bg;freeze refs "
    "A/B/C;LoRA/adapter if supported(15-20 crops,trigger pip_hero)else "
    "image-ref every shot. "
    "2 SHOT<=5s:'pip_hero,same face/hair/outfit [action] in [place],"
    "[wide/med/close],[static/pan/dolly],soft key left,flat 2D storybook' "
    "NEG:'new face,extra fingers,morphing clothes,text,watermark'. "
    "3 CONTINUITY seed4217,ref0.8,denoise0.4;name wardrobe/prop/bg "
    "identically;last frame=next first frame;cut on action,keep eyeline/"
    "screen direction. "
    "4 SOUND one cloned voice(bright girl,150wpm,pitch+2)locked;dialogue "
    "first,animate to it,lip-sync,check p/b/m;mix voice-14LUFS,music-18,"
    "ambience-28,SFX only on visible hits. "
    "5 FINISH reject drift,inpaint hands/face,deflicker,12->24fps,"
    "upscale2x last;export1080x1920 H.264 CRF16 AAC192k. "
    "6 FIX drift:raise ref;swap:restate colours;flicker:lower denoise;"
    "lips:shorten+re-time;mush:upscale last."
)


def main() -> None:
    text = FORMULA.strip()
    if not 1 <= len(text) <= 1000:
        print(f"formula is {len(text)} chars, must be 1-1000", file=sys.stderr)
        raise SystemExit(1)
    out_path = os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
