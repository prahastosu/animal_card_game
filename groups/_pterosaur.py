"""Drawing tools for pterosaurs: skin wings held up by one very long finger."""
from _reptile import *

SKINS = ("#d6cdb9", "#beb49f", "#a39982")
SKINS_FAR = ("#a39982", "#938974", "#7d735f")


def membrane(name, shoulder, elbow, wrist, tip, hip, sag, w=9, far=False):
    """Wing from shoulder to fingertip and back to the hip; `sag` is the pull point of the trailing edge."""
    skin, bone = (SKINS_FAR, STONE_FAR) if far else (SKINS, STONE)
    mid = ((wrist[0] + tip[0]) / 2 + (tip[1] - wrist[1]) * .07, (wrist[1] + tip[1]) / 2 - (tip[0] - wrist[0]) * .07 * (1 if tip[0] > wrist[0] else -1))
    p = lambda q: f"{q[0]:.1f} {q[1]:.1f}"
    pull = (2 * mid[0] - (wrist[0] + tip[0]) / 2, 2 * mid[1] - (wrist[1] + tip[1]) / 2)  # so the skin edge follows the finger bone
    d = f"M{p(shoulder)} L{p(elbow)} L{p(wrist)} Q{p(pull)} {p(tip)} Q{p(sag)} {p(hip)}Z"
    folds = "".join(f"M{wrist[0] + (tip[0] - wrist[0]) * t:.0f} {wrist[1] + (tip[1] - wrist[1]) * t:.0f} Q{(sag[0] + wrist[0]) / 2:.0f} {(sag[1] + wrist[1]) / 2:.0f} {hip[0] + (sag[0] - hip[0]) * t * .8:.0f} {hip[1] + (sag[1] - hip[1]) * t * .8:.0f} " for t in (.15, .4, .65))
    return (shaded(name, d, *skin, line(folds, 2, skin[2]))
            + "".join(at(wrist[0], wrist[1], a, claw(0, 0, 0, 12, 2.4, INK)) for a in (-70, -40, -10))
            + shaded(name + "b", tube((*shoulder, w), (*elbow, w * .7), (*wrist, w * .62)) + tube((*wrist, w * .6), (*mid, w * .4), (*tip, 1.2)), *bone))
