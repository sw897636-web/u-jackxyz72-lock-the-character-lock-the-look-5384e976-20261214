"""Lock the Character, Lock the Look entry.

Writes one reusable AI video formula for a short animated story
to the output directory the grader provides. Pure standard library.
The formula locks identity with a reference sheet and verbatim
anchors, chains shots by last frame, records voice first, and
finishes with a measurable QC gate.
"""

import os

LINES = [
"CHAR-LOCK",
"1 REF SHEET:2K front/3-4/side/back,6 expressions,4 poses,neutral light.",
"2 ID ANCHORS verbatim:[name,age,face/eyes,hair,skin,head:body,outfit hex,props,habits,palette] eg Miso12,round/amber eyes,black bob+streak,1:6.5,#E3A008 coat,red boots,tap2x.",
"3 LOCK:same wardrobe/props/hex;empty background plate first,reuse;LoRA1000 on sheet else face-adapter.75+ref;fixed seed/shot logged;last frame=next first ref,match pose/eyeline.",
"4 SHOT:[ID]+[place/time]+[action]+[camera lens/angle/move]+[light]+[2D cel]+neg[extra fingers,warped face,new outfit,text];4-6s,24fps,cut on action.",
"5 VOICE first:'bright12yo,soft lilt,slow';30s clip,1 clone(.5/.85);record dialogue before picture,<=2.2w/s,cut on syllables,lip-sync2f early;ambience-18dB,music-6dB under voice,SFX on action frame.",
"6 FINISH:inpaint artifacts,deflicker,2x upscale,48fps interp pans,1080p H264 CRF18;QC3f/shot,face sim>=.90 else reseed.",
"FIX drift>adapter.85;flicker>seed+deflicker;lip>shift2f;voice>reclone;bg jump>reuse plate.",
]
TEXT = "\n".join(LINES)
if not 1 <= len(TEXT) <= 1000 or not TEXT.strip(): raise ValueError("formula outside the 1-1000 gate")
folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(folder, exist_ok=True)
target = os.path.join(folder, "entry.txt")
with open(target, "w", encoding="utf-8") as handle: handle.write(TEXT)
