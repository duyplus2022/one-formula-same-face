import os
from pathlib import Path

FORMULA = """ONE FORMULA, SAME FACE - a reusable AI image recipe

THE LOCK (paste verbatim into every generation; never paraphrase):
"Mara Venn, 34, oval face, strong straight brows, small mole below the
left eye, dark copper hair in a low braid, faint scar through the right
eyebrow. Style: warm 35mm film photograph, fine grain, soft halation.
Light: single window key from camera-left, 3200K, gentle falloff,
shadows stay amber, highlights never clip."

TEMPLATE (fill only the slots):
[THE LOCK]. Scene: {place}. Action: {verb phrase}. Wardrobe: {outfit}.
Camera: {shot size}, {lens}mm, eye level. Mood: {one word}.
Negative: different person, face morph, beauty filter, plastic skin,
extra fingers, text, watermark, cold blue light, harsh flash.

SAME FACE, THREE SCENES (proof the lock holds):
1. Scene: rain-streaked night market stall. Action: tasting broth from
   a chipped spoon. Wardrobe: mustard rain jacket. Camera: medium
   close-up, 50mm. Mood: hungry.
2. Scene: sunlit train compartment, dawn. Action: writing in a pocket
   notebook. Wardrobe: cream knit, sleeves pushed up. Camera: close-up,
   85mm. Mood: thoughtful.
3. Scene: rooftop garden after rain. Action: laughing at a soaked cat.
   Wardrobe: denim shirt, hair damp. Camera: wide, 35mm. Mood: joyful.

QUALITY CHECKLIST (run on every output; any NO = regenerate):
[ ] Mole below LEFT eye present, scar through RIGHT brow unbroken?
[ ] Brows straight and strong, braid on the same side as reference?
[ ] Key light still from camera-left, shadows amber not blue-grey?
[ ] Palette holds copper/amber/cream, no neon creep?
[ ] Grain and halation match the reference frame?
[ ] Hands: five fingers, no melt at edges?
Rule: change ONE slot per iteration. If the face drifts twice in a
row, re-paste THE LOCK word for word - drift starts with paraphrase.
Keep one approved frame as the reference image and attach it to every
new scene; the lock text plus the reference together beat either alone.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(FORMULA, encoding="utf-8")


if __name__ == "__main__":
    main()
