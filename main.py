from pathlib import Path

TEXT = """SAME FACE: paste LOCK as-is; change only [slots].
FACE LOCK Mara Voss,34: long oval, high flat cheekbones, soft-square jaw; wide-set amber almond eyes; straight dark brows, 2mm scar, left tail; long straight nose, bridge bump; thin upper/full lower lip; 3mm mole under right mouth; olive skin/pores/freckles; center-part black bob to jaw, no fringe.
STYLE+LIGHT LOCK: photoreal, 85mm f/2.8, fine grain, high contrast; 3200K key 45° left, soft right-cheek shadow, teal rim rear-right; palette amber/olive/teal.
TEMPLATE: FACE+STYLE/LIGHT+[SCENE=bakery]+[POSE=3/4, eyes to lens]+[WARDROBE=flour apron]+[CAMERA=waist-up]; negative: new person/morph/beauty filter/plastic skin/extra fingers/moved scar/mole.
SCENES (LOCK fixed): 1 bakery/tray; 2 rainy tram/olive coat/umbrella; 3 night archive/brass key.
PASS only if scar+mole side/size, eye-spacing/brow/nose/jaw, bob-at-jaw, key-left/rim-right, palette, 5 fingers/pores hold; else reroll, never edit LOCK. Swap FACE for new character; keep rest."""


def main() -> None:
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(TEXT + "\n", encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
