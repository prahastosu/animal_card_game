"""Solid-emblem version of every logo, written to one page: solid.html.

Categories are drawn as one eighth and repeated 8 ways; powers as the right half, mirrored on x=0.
Run from this folder. It also renders each logo and checks the mirroring.
"""
import html, json, pathlib, re, subprocess, tempfile
from math import sin, cos, radians
from PIL import Image, ImageChops, ImageStat

BG = "#f6f1e7"
D4 = ["1 0 0 1", "-1 0 0 1", "1 0 0 -1", "-1 0 0 -1", "0 1 1 0", "0 -1 1 0", "0 1 -1 0", "0 -1 -1 0"]
COLORS = ["#b5471f", "#1f5fa8", "#8a5a00", "#8b2f5c", "#2f6b2a", "#5b3a9e", "#0f6f73",
          "#35469c", "#6e4a2f", "#4a4e78", "#a32c35", "#5d6014", "#333333"]

# --- layers: F fill, H hole, S stroke, K cut stroke. The hairline on fills hides the mirror seam. ---
def F(d): return (d, 'fill="currentColor" stroke="currentColor" stroke-width=".8"')
def H(d): return (d, f'fill="{BG}" stroke="{BG}" stroke-width=".8"')
def S(d, w=9): return (d, f'fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"')
def K(d, w=7): return (d, f'fill="none" stroke="{BG}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"')
def c(x, y, r): return f"M{x-r} {y}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0Z"
def e(x, y, rx, ry): return f"M{x-rx} {y}a{rx} {ry} 0 1 0 {2*rx} 0a{rx} {ry} 0 1 0 {-2*rx} 0Z"
def l(*p): return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in p)
def p(*pts): return l(*pts) + "Z"
def P(a, r, x=0, y=0): return (x + r * sin(radians(a)), y - r * cos(radians(a)))
def ar(x0, y0, x1, y1, w=9, h=18):
    """Arrow from (x0,y0) to the tip (x1,y1)."""
    n = ((x1-x0)**2 + (y1-y0)**2) ** .5
    ux, uy = (x1-x0)/n, (y1-y0)/n
    bx, by = x1 - ux*h, y1 - uy*h
    return [S(l((x0, y0), (bx, by)), w), F(p((x1, y1), (bx - uy*h*.7, by + ux*h*.7), (bx + uy*h*.7, by - ux*h*.7)))]
def star(x, y, r, n=4, k=.35): return p(*[P(i*180/n, r if i % 2 == 0 else r*k, x, y) for i in range(2*n)])
def heart(y=0, s=1): return F(f"M0 {y-28*s}C{14*s} {y-64*s} {70*s} {y-58*s} {70*s} {y-14*s}C{70*s} {y+22*s} {30*s} {y+46*s} 0 {y+70*s}Z")
def head(): return F("M0 -74C40 -74 62 -46 62 -14C62 8 52 22 42 32L42 72L0 72Z")  # face-on head
def person(y=0, s=1): return [F(c(0, y-46*s, 17*s)), F(f"M0 {y-24*s}C{22*s} {y-24*s} {34*s} {y-10*s} {34*s} {y+16*s}L{34*s} {y+30*s}L{18*s} {y+30*s}L{18*s} {y+70*s}L0 {y+70*s}Z")]
def eye(y=0, s=1): return [F(f"M0 {y-36*s}Q{46*s} {y-36*s} {78*s} {y}Q{46*s} {y+36*s} 0 {y+36*s}Z"), H(c(0, y, 24*s)), F(c(0, y, 13*s))]

# ---------------- categories ----------------
CATEGORIES = {
 "Elements & Materials": [F("M0 -88L22 -48L0 -24L-22 -48Z"), F(c(46,-46,15)), H(c(46,-46,6)), H(c(0,-52,7)), F("M0 -18L18 0L0 18L-18 0Z")],
 "Forces & Energy": [F(p((0,-90),(20,-52),(7,-55),(18,-24),(0,-34),(-18,-24),(-7,-55),(-20,-52))), F(p((0,0),P(34,34),P(45,62),P(56,34))), F(c(0,0,16))],
 "Body Enhancement": [F(p((0,-88),(30,-56),(12,-56),(12,-28),(0,-28),(-12,-28),(-12,-56),(-30,-56))), F(p(P(45,82),P(28,48),P(45,30),P(62,48))), F(c(0,0,18)), H(c(0,0,8))],
 "Body Transformation": [F("M0 -88C38 -70 -12 -44 22 -26L0 -10L-22 -26C12 -44 -38 -70 0 -88Z"), F(c(48,-48,13)), F(c(62,-22,6)), F(c(0,0,12))],
 "Life & Biology": [F("M0 -88C30 -70 30 -34 0 -14C-30 -34 -30 -70 0 -88Z"), K("M0 -74V-26",5), F("M10 -10C22 -48 46 -54 58 -58C54 -46 48 -22 10 -10Z"), F(c(0,0,9))],
 "Mind": [F("M0 -14C34 -30 26 -66 0 -88C-26 -66 -34 -30 0 -14Z"), H(c(0,-52,11)), F(c(0,-52,4)), F(c(50,-50,12)), S("M0 -14L50 -50",7)],
 "Senses, Knowledge & Skill": [F("M-32 -56Q0 -92 32 -56Q0 -20 -32 -56Z"), H(c(0,-56,13)), F(c(0,-56,6)), F(p((0,0),(34,-24),P(45,62),(24,-34)))],
 "Travel, Space & Time": [F(p((0,-90),(24,-60),(0,-68),(-24,-60))), S("M0 -66V0",8), S(l(P(0,46),P(22.5,46),P(45,46)),8), F(c(48,-48,11))],
 "Creation & Objects": [F("M0 -86L20 -66L0 -46L-20 -66Z"), F("M20 -44L44 -44L44 -20L20 -20Z"), F("M0 -18L18 0L0 18L-18 0Z"), S("M0 -46V-18",7)],
 "Soul & Spirit": [F("M0 -90C6 -62 34 -58 26 -36C22 -20 8 -18 0 -18C-8 -18 -22 -20 -26 -36C-34 -58 -6 -62 0 -90Z"), H(c(0,-36,8)), F(c(48,-48,10)), S("M0 -18L0 0",7)],
 "Powers over Powers": [S(c(0,-50,26),11), F(c(0,-50,8)), F(c(46,-46,16)), H(c(46,-46,6)), S("M0 -24L0 0",10)],
 "Fate & Rules": [S("M0 -80L0 0",9), S(l((0,-80),P(45,80)),9), S(l((0,-46),P(45,46)),9), F(c(0,-80,9)), F(c(0,0,18)), H(c(0,0,7))],
 "Umbrella Powers": [F("M0 -90A34 34 0 0 1 34 -56L12 -56L0 -20L-12 -56L-34 -56A34 34 0 0 1 0 -90Z"), F(c(46,-46,18)), H(c(46,-46,8)), F(c(0,0,16))],
}

# ---------------- powers: right half, x >= 0 ----------------
POWERS = {
# elements
"fire": [F("M0 -82C10 -54 52 -34 52 14C52 48 28 72 0 72Z"), F("M34 -24C44 -38 46 -50 40 -64C62 -46 68 -22 54 2Z"), H("M0 -20C4 0 28 10 28 36C28 52 16 60 0 60Z"), F("M0 16C2 26 14 30 14 42C14 50 8 54 0 54Z")],
"cold": [S(l((0,0),P(a,78)),10) for a in (0,60,120,180)] + [S(l(P(a-22,56),P(a,38),P(a+22,56)),8) for a in (0,60,120,180)],
"water": [F("M0 -82C16 -46 56 -10 56 24A56 52 0 0 1 0 76Z"), K("M34 24C34 42 22 54 6 58",9)],
"air": [S("M0 -34H42C68 -34 68 -70 46 -70C36 -70 30 -62 32 -54",11), S("M0 -4H62C86 -4 86 28 66 28C58 28 52 24 52 16",11), S("M0 26H28C52 26 52 62 32 62C22 62 18 56 18 48",11)],
"earth": [F("M0 -62L26 -18L40 -36L80 46L0 46Z"), H("M0 -62L17 -33L9 -26L0 -36Z"), F("M0 56H80V72H0Z")],
"metal": [F("M0 -54H78C66 -34 52 -28 34 -26L26 6L44 40L60 44V64H0Z")],
"plants": [S("M0 76V-10",10), F("M4 22C14 -22 50 -30 76 -28C70 6 38 30 4 22Z"), K("M14 16L52 -12",4), F("M0 -82C26 -62 26 -34 0 -8Z")],
"fungi": [F("M0 -72C46 -72 80 -38 80 0L0 0Z"), H(c(30,-36,10)), H(c(58,-14,7)), H(c(0,-52,9)), F("M0 8H24C20 34 22 52 32 72H0Z")],
"fibre": [S(l((0,0),P(a,80)),6) for a in (0,45,90,135,180)] + [S(l(*[P(a,r) for a in (0,45,90,135,180)]),6) for r in (30,54,76)],
"ink-and-paint": [F("M0 -82C16 -52 36 -32 36 -12A36 34 0 0 1 0 22Z"), F("M0 34C30 30 40 40 66 34C82 46 66 62 46 58C34 76 14 68 0 72Z"), F(c(62,6,9)), F(c(48,-40,7))],
"oil-and-wax": [F("M0 -24H30V70H0Z"), F("M30 -24C30 0 14 -6 14 14C14 26 30 24 30 12Z"), S("M0 -24V-38",7), F("M0 -82C8 -68 16 -60 16 -50A16 14 0 0 1 0 -36Z"), F("M0 66H56V78H0Z")],
"plastic-and-rubber": [F("M0 -80H14V-58H26V-38C44 -30 44 -18 44 0V62C44 74 38 76 28 76H0Z"), H("M0 -4H44V30H0Z"), F(c(0,13,9))],
"food": [F("M0 -4H76C74 40 42 58 0 58Z"), F("M0 62H32L38 76H0Z"), S("M16 -18C0 -34 32 -44 16 -64",9), S("M46 -18C30 -34 62 -44 46 -64",9)],
"acid": [F("M0 -64H18V-30L56 52C62 68 54 76 42 76H0Z"), H("M0 14C14 4 22 24 38 16L52 52C56 62 50 66 42 66H0Z"), F(c(14,44,7)), F(c(30,32,5)), S("M0 -64H24",10)],
"scent": [F("M0 24C22 24 34 40 34 54C34 70 18 78 0 78Z"), S("M16 4C-4 -18 36 -34 16 -58",10), S("M48 14C30 -6 66 -18 48 -42",10), F(c(0,-72,7))],
# forces
"lightning": [F(p((20,-82),(66,-82),(44,-22),(72,-22),(10,82),(28,8),(6,8)))],
"magnetism": [F("M0 -54C34 -54 58 -30 58 4V52H30V4C30 -14 18 -26 0 -26Z"), F("M30 60H58V78H30Z"), S("M14 40V72",5), S("M72 30V70",5)],
"light": [F(c(0,0,30))] + [S(l(P(a,44),P(a,78 if a % 45 == 0 else 62)),10) for a in (0,30,60,90,120,150,180)],
"darkness": [F("M0 -80C44 -80 68 -40 68 6C68 40 74 62 80 76H0Z"), H("M0 -50C28 -50 42 -26 42 2C42 30 26 48 0 48Z"), F(p((8,-4),(32,-14),(26,4))), F("M0 52L30 76H0Z")],
"vibration": [F("M0 -40L14 -24V24L0 40Z"), S("M30 -30C44 -12 44 12 30 30",10), S("M48 -50C72 -20 72 20 48 50",10), S("M66 -68C100 -28 100 28 66 68",9)],
"gravity": [F(c(0,8,30)), S("M80 20C54 22 46 58 0 60",10), *ar(0,-82,0,-30,12,22), *ar(58,-60,32,-24), S("M80 46C60 48 44 78 0 80",6)],
"radiation": [S(c(0,0,76),8), F("M0 0L-24 -62A66 66 0 0 1 24 -62Z"), F(p((0,0),P(90+10,66),P(120,66),P(150-10,66))), H(c(0,0,22)), F(c(0,0,12))],
"kinetic-control": [F(c(0,30,24)), S("M38 66C76 40 76 -20 34 -46",11), F(p((14,-60),(44,-66),(36,-30))), S("M0 -10V-26",8), S("M20 -2L28 -16",8)],
"friction": [F("M0 -48H76V-26L64 -10L52 -26L40 -10L28 -26L16 -10L0 -26Z"), F("M0 46H76V24L64 8L52 24L40 8L28 24L16 8L0 24Z"), *ar(20,-68,76,-68), F(star(58,62,16))],
"explosion": [F(p(P(0,84),P(18,38),P(36,72),P(58,40),P(80,80),P(98,44),P(122,70),P(142,40),P(162,76),P(180,48),(0,0))), H(c(0,0,24)), F(c(0,0,11))],
"telekinesis": [F("M0 -80L28 -52L0 -24Z"), F(c(58,-30,13)), F("M0 76V46C20 46 28 40 36 24C40 14 54 16 50 30C46 52 32 76 0 76Z"), S("M16 14V-2",8), S("M42 4L50 -8",8)],
"force-field": [S("M0 -80L66 -56V6C66 44 34 68 0 82",10), S("M0 -58L46 -40V4C46 30 24 48 0 60",7), *person(10,.55)],
# body
"super-strength": [F("M0 -10H44V10H0Z"), F("M40 -52H58V52H40Z"), F("M62 -36H78V36H62Z"), F("M0 -78L18 -56H8V-34H0Z"), F("M0 78L18 56H8V34H0Z")],
"super-speed": [F("M0 -84L44 -28H20L0 -52Z"), F("M0 -40L44 16H20L0 -8Z"), S("M10 30V76",10), S("M32 40V66",10), S("M56 6V44",8)],
"invulnerability": [F("M0 -82L68 -58V2C68 44 36 68 0 82Z"), H("M0 -60L48 -44V2C48 30 26 48 0 60Z"), F("M0 -38L30 -26V2C30 18 16 30 0 38Z")],
"stamina": [heart(-4), K("M0 6H16L24 -16L38 24L48 6H72",8)],
"agility": [F(c(0,-60,15)), S("M0 -40V8",15), S("M0 -28C28 -26 46 -48 66 -66",11), S("M0 6C34 6 58 20 76 4",12), S("M76 4L80 -12",10)],
"regeneration": [S("M20 -68C52 -60 72 -34 72 0C72 40 40 72 0 72",12), F(p((0,-70),(34,-88),(32,-48))), F("M0 -14H12V-32H0Z"), F("M0 -14H32V10H0Z"), F("M0 10H12V32H0Z")],
"immortality": [S("M0 0C18 -30 34 -40 52 -40C76 -40 82 -18 82 0C82 18 76 40 52 40C34 40 18 30 0 0",13), F("M0 -84C10 -68 10 -58 0 -50Z"), F("M0 84C10 68 10 58 0 50Z")],
"self-sustenance": [S(c(0,0,70),12), F("M0 -36C34 -14 34 24 0 44Z"), K("M0 -20V30",5), F(p((0,-84),(26,-70),(0,-56)))],
"environmental-adaptation": [S(c(0,0,62),9), F(c(0,0,22)), F(p((0,-88),(14,-70),(0,-66))), F(p(P(90,88),P(80,70),P(100,70))), F(p((0,88),(14,70),(0,66))), S("M36 -18V18",7), S("M24 -30V30",5)],
"reactive-adaptation": [F("M0 -6L66 14C62 50 36 70 0 80Z"), K("M0 18Q16 30 32 18Q46 30 58 22",6), K("M0 46Q16 58 30 46",6), *ar(64,-76,30,-22), *ar(0,-84,0,-26)],
"adhesion": [F("M0 -20C16 -20 26 -8 26 8V34C26 52 14 62 0 62Z"), S("M18 -8L50 -46",10), F(c(54,-52,14)), S("M22 16L62 6",10), F(c(70,4,13)), S("M18 44L48 66",10), F(c(56,72,12))],
"matter-eating": [F("M0 -76C46 -76 78 -44 78 -8L66 6L52 -12L38 6L24 -12L12 6L0 -12Z"), F("M0 76C46 76 78 44 78 14L66 28L52 12L38 28L24 12L12 28L0 12Z"), H(c(30,-48,9)), F(p((66,-72),(80,-66),(70,-56)))],
"conditional-empowerment": [F("M0 -84L34 -44H18V-12H0Z"), F("M0 4H22V76H0Z"), F("M30 28H50V76H30Z"), F("M58 48H76V76H58Z"), F(star(56,-24,20))],
# transformation
"shapeshifting": [F("M0 -80A44 44 0 0 1 44 -36C44 -20 36 -10 26 -2L0 8Z"), F("M0 8H58V72H0Z"), H("M0 -60L22 -28H0Z"), H(c(30,40,13))],
"elasticity": [F("M54 -30H78V30H54Z"), S("M0 0C8 -52 18 -52 24 0C30 52 40 52 54 0",12), F("M0 -16H6V16H0Z"), *ar(0,-58,70,-58,8,16)],
"size-change": [*person(14,.62), *ar(30,-30,76,-76,10,24), *ar(48,58,76,82,7,14)],
"body-substance-change": [*person(4,1), H("M0 -18L18 2L0 24Z"), H(p((0,32),(14,48),(0,66))), S(l((46,-50),(62,-66),(78,-50),(62,-34),(46,-50)),7), S(l((46,10),(78,10),(62,40),(46,10)),7)],
"density-control": [F("M0 -10H56L76 72H0Z"), H("M0 14H34V34H0Z"), S(c(0,-40,24),8), *ar(58,-72,58,-30)],
"intangibility": [F("M20 -80H44V80H20Z"), S(c(0,0,44),11), F(c(0,0,16)), K("M20 -44H44",6), K("M20 44H44",6)],
"invisibility": [F(c(0,-48,18)), S("M10 -20C28 -14 34 0 34 16",8), F("M0 -22L4 -22V-4H0Z"), S("M34 34V36M34 52V56M22 70H26M0 70H4",9), F(c(0,10,5)), F(c(0,34,4))],
"duplication": [*person(-6,.72), F(c(58,-22,13)), F("M38 -4H70C78 0 80 10 80 26V62H62V30H40Z")],
"body-splitting": [F(c(0,-62,17)), F("M0 -30H22V20H0Z"), F("M36 -36L56 -46L70 -2L50 6Z"), F(c(68,22,9)), F("M6 34L28 34L38 80L18 80Z")],
"fusion": [S(c(30,-18,32),10), F("M0 -30A32 32 0 0 1 0 -6Z"), *ar(64,58,22,30), F(c(0,48,20)), H(c(0,48,8))],
"extra-body-parts": [F(c(0,-14,30)), S("M8 -44C50 -60 78 -20 58 10C40 36 72 46 76 70",11), S("M6 -44C34 -36 46 -6 32 18C18 42 40 54 36 80",10), F("M0 20C14 20 22 40 22 76H0Z"), H("M0 -18L12 -12V4L0 12Z")],
"symbiotic-bonding": [F("M0 -82C40 -76 70 -42 70 0C70 42 40 76 0 82Z"), H("M0 -56C24 -52 46 -28 46 0C46 28 24 52 0 56Z"), F("M0 -30C22 -20 22 20 0 30Z"), S("M22 -12L48 -26M26 12L48 24",7)],
# life
"healing": [heart(), H("M0 8C6 -20 28 -30 50 -28C48 -4 28 14 0 18Z"), K("M0 8V44",9)],
"resurrection": [F("M0 -62C10 -36 34 -30 80 -52C74 -20 48 -10 36 -6L58 -2C44 14 24 14 14 12L20 34L0 24Z"), F(c(0,-70,12)), F("M0 44L12 64C24 56 36 62 36 76H0Z")],
"life-force-control": [F("M0 -84C12 -50 46 -38 46 2C46 30 26 48 0 48Z"), H(heart(8,.34)[0]), S("M62 -28C80 10 66 56 34 70",10), S("M0 72H8",10)],
"age-change": [F("M0 -72H50V-60H40C40 -30 8 -18 8 0C8 18 40 30 40 60H50V72H0Z"), H("M0 -56H26C24 -38 8 -28 0 -20Z"), H("M0 12C10 28 26 36 28 58H0Z"), F("M0 40L16 58H0Z"), *ar(68,30,68,-34)],
"disease": [F(c(0,0,34))] + [S(l(P(a,30),P(a,62)),9) for a in (0,45,90,135,180)] + [F(c(*[round(v,1) for v in P(a,70)],10)) for a in (0,45,90,135,180)] + [H(c(14,-10,8)), H(c(0,16,6))],
"poison": [F("M0 -76C40 -76 64 -48 64 -14C64 8 52 20 40 24V46H0Z"), H(c(28,-18,15)), H("M0 -2L10 18H0Z"), K("M14 32V46",5), S("M4 58L64 80M64 58L4 80",9)],
"blood": [F("M0 -84C14 -46 54 -10 54 24A54 50 0 0 1 0 74Z"), H("M0 -2C8 12 24 24 24 40C24 54 12 60 0 60Z")],
"bone": [F("M0 -14H44C40 -34 72 -40 74 -20C90 -14 90 14 74 20C72 40 40 34 44 14H0Z")],
"nerve-control": [F(c(0,0,26)), H(c(0,0,11)), S("M14 -22L30 -50L22 -76M30 -50L56 -60",9), S("M26 0L54 -6L78 -24M54 -6L76 14",9), S("M16 22L34 48L60 56M34 48L28 76",9)],
"fertility": [F("M0 -80C40 -80 62 -30 62 14C62 52 34 78 0 78Z"), H("M0 -30C24 -30 40 -8 40 18C40 44 22 56 0 56Z"), F(c(12,12,12)), F(c(0,34,11))],
"evolution": [F("M0 56H76V78H0Z"), F("M0 14H54V46H0Z"), F("M0 -24H34V4H0Z"), *ar(0,-34,0,-86,12,26), S("M50 -16L66 -36",7)],
"life-creation": [F("M0 -20C28 -20 46 2 46 28C46 56 26 76 0 76Z"), K("M0 -20L12 6L0 18L14 38",6), F(star(0,-58,28)), F(star(42,-40,13))],
"animal-control": [F("M0 4C24 4 46 34 46 54C46 74 22 74 0 64Z"), F(e(20,-30,14,20)), F(e(58,-4,13,18))],
# mind
"telepathy": [F(c(38,30,24)), H(c(38,30,9)), S("M0 -66C34 -66 56 -40 56 -10",12), S("M0 -36C18 -36 30 -24 30 -8",12)],
"mind-control": [head(), H(c(0,-20,34)), F(c(0,-20,22)), H(c(0,-20,11)), F(c(0,-20,4)), K("M20 -48V-84",4)],
"memory-change": [head(), H("M0 -40H12A10 10 0 1 1 30 -40H36V-22A10 10 0 1 0 36 -4V14H0Z"), F("M46 44H78V76H46Z")],
"emotion-control": [heart(0,1.05), H(c(26,-14,7)), K("M0 30Q22 30 34 12",9)],
"illusion": [S("M0 -60Q52 -56 80 0Q52 56 0 60",9), S("M0 -36Q34 -34 52 0Q34 34 0 36",9), F("M0 -16C14 -10 20 0 20 0C20 0 14 10 0 16Z")],
"dream-control": [F("M0 34C30 20 40 -20 24 -62C58 -52 78 -18 70 18C60 54 30 70 0 70Z"), F(star(0,-44,22)), F(star(0,6,12))],
"sleep": [F("M0 14C20 34 50 28 68 2C72 44 40 72 0 72Z"), S("M16 -74H48L16 -42H48",11), S("M58 -36H76L58 -16H76",7)],
"mind-breaking": [head(), K("M0 -76L12 -44L-2 -22L18 2L4 24L14 44",9), F(p((66,-58),(82,-66),(78,-46))), F(p((66,30),(80,36),(68,46)))],
"personality-change": [F("M0 -70H62V0C62 44 34 70 0 76Z"), H(p((12,-28),(48,-34),(40,-10),(16,-8))), K("M0 40Q22 52 38 26",9), K("M0 -70V76",4)],
"intellect-change": [F("M0 -70C18 -84 46 -74 48 -54C70 -52 80 -28 68 -10C80 8 70 34 48 34C44 52 20 58 0 46Z"), K("M0 -66V44",6), K("M12 -44Q34 -46 28 -24Q52 -22 46 -2M12 6Q32 2 34 24",6), *ar(64,80,64,48,8,16)],
"imperceptibility": [F(c(0,-44,11))] + [F(c(x,y,r)) for x,y,r in ((0,-14,9),(16,-10,8),(28,4,7),(32,24,6),(32,42,5),(32,58,4),(32,72,3),(20,-52,6),(0,-70,4))],
# senses
"super-senses": [*eye(0,.9)] + [S(l(P(a,50),P(a,80)),9) for a in (0,30,150,180)],
"precognition": [F(c(0,8,48)), H("M0 -18Q20 -14 30 8Q20 30 0 34Z"), F(c(0,8,12)), F("M0 56H38L56 80H0Z"), F(star(48,-58,22))],
"postcognition": [S("M26 -60C58 -48 74 -14 68 22C60 58 30 74 0 74",11), F(p((8,-70),(44,-82),(32,-44))), S("M0 -34V4L24 22",11)],
"clairvoyance": [*eye(34,.72), S("M0 -20C26 -20 44 -10 58 2",8), F("M0 -80C16 -80 26 -68 26 -56C26 -40 0 -28 0 -28Z"), H(c(0,-58,9))],
"supernatural-sensing": [F("M0 -34C28 -34 36 -10 36 14V66L24 56L12 70L0 58Z"), H(c(14,-6,7)), S("M50 -30C64 -8 64 20 50 42",9), S("M66 -52C92 -18 92 30 66 62",8), F(c(0,-64,10))],
"finding": [S(c(0,-14,48),12), F("M0 -40C14 -40 26 -28 26 -14C26 6 0 20 0 20Z"), H(c(0,-16,10)), S("M36 22L66 70",15)],
"lie-detection": [F("M0 -46C10 -62 24 -62 34 -52C50 -42 64 -30 80 -24C62 2 34 14 0 14Z"), K("M0 -24Q34 -20 62 -24",8), F("M0 14H24C26 46 24 70 18 84L0 58Z"), K("M0 22V48",4)],
"appraisal": [F("M0 -54H44L74 -20L0 70Z"), K("M0 -20H74M44 -54L26 -20L0 70M0 -54L26 -20",5), F(star(62,-64,18))],
"omnilingualism": [F("M0 -62H62C74 -62 78 -56 78 -46V14C78 24 72 30 62 30H40L44 62L12 30H0Z"), K("M0 -44L22 12M10 -14H0",9), K("M40 -36H64M52 -36V8M40 -8Q52 4 64 -8",7)],
"super-intelligence": [F("M0 -54C30 -54 46 -34 46 -8C46 12 32 20 26 34V46H0Z"), F("M0 52H26V62H0Z"), F("M0 68H18V78H0Z"), K("M0 8V46M0 8L16 -10",6)] + [S(l(P(a,62),P(a,82)),9) for a in (0,40,80,120)],
"perfect-memory": [F("M0 -48C20 -66 52 -66 78 -52V58C52 46 20 46 0 66Z"), K("M0 -46V64",5), K("M16 -30Q40 -40 64 -30M16 -8Q40 -18 64 -8M16 14Q40 4 64 14M16 36Q40 26 64 34",6)],
"instant-learning": [F("M0 -72L80 -38L0 -4Z"), F("M0 6L46 -12V26C30 44 14 46 0 46Z"), S("M70 -40V8",7), F(c(70,14,9)), *ar(0,86,0,52,10,18)],
"combat-mastery": [S("M70 -70L-30 34",13), S("M14 24L42 52",11), F(c(50,62,10)), F("M62 -80L82 -82L80 -62Z")],
# travel
"flight": [F("M0 -30C20 -40 50 -74 84 -70C80 -52 70 -48 60 -46C70 -42 72 -34 72 -30C64 -26 54 -28 48 -26C56 -20 58 -12 56 -8C46 -6 38 -10 32 -8C36 2 34 10 30 14C18 10 8 8 0 10Z"), F("M0 -40L14 -14V40L0 70Z"), F(c(0,-56,13))],
"teleportation": [F(e(0,62,48,16)), H(e(0,62,26,7)), *person(-14,.62), S("M40 -46V-14M60 -30V16M50 8V32",8), F(star(56,-64,16))],
"dimension-travel": [S("M0 -80C44 -80 68 -46 68 0V76H0",12), S("M0 -54C26 -54 44 -30 44 2V76",10), F("M0 -26C12 -26 20 -10 20 8V76H0Z")],
"pocket-dimension": [F("M0 -20H72L58 76H0Z"), S("M0 -48C22 -48 34 -36 34 -20",11), H(c(0,26,24)), F(star(0,26,20))],
"omnipresence": [F(c(0,-50,13)), F(c(0,-18,19)), F(c(54,4,11)), F(c(54,34,17)), F(c(0,38,13)), F("M0 52C16 52 26 62 26 78H0Z"), F(c(58,-54,9)), F(c(58,-32,13))],
"time-control": [F("M0 -78H58V-62H48C48 -30 14 -12 8 0C14 12 48 30 48 62H58V78H0Z"), H("M0 -58H30C26 -34 8 -20 0 -12Z"), F("M0 30C20 40 30 52 30 62H0Z"), F("M66 -18H78V18H66Z")],
# creation
"conjuration": [F("M0 14H44V50H0Z"), F("M0 50H26L32 78H0Z"), F(star(0,-44,30)), F(star(48,-18,16)), S("M22 4L30 -8",7)],
"transmutation": [S(c(0,-44,30),10), *ar(46,-30,58,30,9,18), F("M0 10L52 78H0Z"), F(c(0,-44,10))],
"erasure": [F("M0 -30H48V6H0Z"), F("M0 6H48V40C48 50 42 56 32 56H0Z"), H("M0 14H38V40H0Z"), F(c(60,-44,8)), F(c(72,-62,6)), F(c(42,-60,5)), F("M0 68H76V80H0Z")],
"decay": [F("M0 -72H46L34 -46L48 -20L28 4L44 30H0Z"), F(p((56,-54),(74,-46),(62,-30))), F(p((54,-4),(72,4),(56,18))), F("M0 40H36L52 76H0Z"), H(c(14,-42,9))],
"repair": [F("M10 -44L30 -34L20 -14L0 -22V-46Z"), S("M0 -30V44",20), F("M14 -80C40 -72 44 -38 22 -26L12 -26V-52L0 -58V-52Z"), F("M0 36C34 36 46 58 32 80L18 74V56L0 56Z")],
"animation": [F("M0 -80H70V-68H0Z"), S("M58 -70V8M20 -70V-20",4), *person(16,.82), F(c(58,14,9)), S("M24 12L58 14",9)],
"technopathy": [F("M0 -40H40V40H0Z"), H("M0 -18H18V18H0Z"), S("M14 -40V-72M32 -40V-60L52 -78M40 -20H72M40 6H58L72 20V38M14 40V74M32 40V56L50 72",8), F(c(76,-20,8))],
"hardness-change": [F("M0 -78L40 -56L26 -20H0Z"), K("M0 -52L18 -36L0 -20",5), F("M0 20C36 8 66 24 66 46C66 66 40 74 0 74Z"), *ar(56,-6,56,14,8,14)],
"structure-control": [F("M0 -78L44 -44H30V-18H0Z"), F("M0 -8H26V30H0Z"), F("M34 4H66V30H34Z"), F("M0 40H40V74H0Z"), F("M48 40H78V74H48Z")],
"enchanting": [F("M0 -84L14 -62V34H0Z"), F("M0 34H36V48H0Z"), F("M0 48H9V78H0Z"), K("M0 -54V18",4), F(star(48,-44,22)), F(star(54,4,14))],
"picture-crossing": [S("M0 -14H66V74H0",12), *ar(0,44,0,-82,16,34), F(c(36,18,10)), F("M14 62L38 36L58 62Z")],
"mirror-control": [F(e(0,-18,54,62)), H(e(0,-18,40,48)), F("M0 40H10L14 76H0Z"), F("M0 68H34V80H0Z"), S("M14 -52L30 -36",7), F(star(0,-18,20))],
# soul
"soul-control": [F("M0 -44C10 -22 30 -16 30 10C30 28 16 38 0 38Z"), S("M0 -76C40 -76 62 -40 62 0C62 36 40 66 0 70",9), S("M20 -72V66",6), S("M42 -56V46",6), F("M0 70H40V82H0Z")],
"necromancy": [F("M0 -76C36 -76 56 -52 56 -24C56 -4 46 4 38 8V28H0Z"), H(e(24,-26,14,17)), H("M0 -10L9 10H0Z"), F("M0 44H12V80H0Z"), S("M30 76V52M30 52L20 40M30 52L34 38M30 52L46 44M56 78V62M56 62L48 52M56 62L60 50M56 62L70 56",7)],
"mediumship": [F("M0 24C20 24 34 36 34 52H0Z"), F(e(0,66,54,12)), F("M0 -76C22 -76 34 -58 34 -36V10L22 0L10 14L0 2Z"), H(c(13,-44,7)), S("M52 -50C66 -26 66 -4 54 18",8), S("M70 -66C88 -36 88 0 72 30",7)],
"astral-projection": [F("M0 56H60C72 56 72 78 60 78H0Z"), F(c(0,44,12)), F(c(0,-58,16)), F("M0 -36C24 -36 34 -20 34 6L20 4L14 -12C14 8 8 22 0 32Z"), S("M46 -50L60 -62M50 -22H68",7)],
"possession": [head(), H(e(24,-20,13,9)), F(c(24,-20,5)), F("M0 -88L16 -68H0Z"), K("M0 -60C24 -58 24 -40 0 -38",7), K("M0 24Q14 34 28 24",7)],
"reincarnation": [S("M14 -68C48 -62 70 -34 70 0C70 40 40 70 0 70",11), F(p((0,-68),(30,-86),(28,-46))), F("M0 -28C24 -18 24 8 0 24Z"), F("M2 24C14 6 34 8 40 16C32 32 14 34 2 24Z")],
"summoning": [S(e(0,52,72,24),9), S("M0 30L42 66L0 58",6), F("M0 -84C20 -84 30 -68 30 -52L48 -66L40 -34C36 -14 16 -6 0 -2Z"), H(p((8,-52),(24,-58),(18,-42)))],
"sealing": [F("M0 -20H52V70H0Z"), S("M0 -66C24 -66 34 -50 34 -34V-20",13), H(c(0,16,13)), H("M0 18H7L11 48H0Z")],
"curses": [F(star(0,-4,34,6,.55)), H(c(10,-10,7)), K("M0 12H18",6), S("M0 -74C44 -74 72 -40 72 0C72 44 40 74 0 74",7)] + [F(p(P(a-6,72),P(a,90),P(a+6,72))) for a in (30,75,120,160)],
"purification": [F("M0 -78C14 -48 40 -24 40 2C40 26 22 40 0 40Z"), H(star(0,4,24)), F(star(56,-44,20)), F(star(62,20,13)), S("M0 60Q18 48 36 60T72 60",10)],
# powers over powers
"power-copying": [F("M22 -60H70V8H22Z"), H("M10 -44H56V26H10Z"), F("M16 -38H50V20H16Z"), F("M0 -38H6V20H0Z"), *ar(64,28,30,66,9,18)],
"power-theft": [F(star(0,42,30)), S("M0 -78V-44",16), F("M0 -56H30C42 -56 46 -40 46 -20V12L32 4V-24C26 -12 20 -30 0 -22Z"), S("M62 40L76 56M54 62L60 78",8)],
"power-nullification": [S(c(0,0,70),14), F(star(0,0,44)), K("M-58 -58L58 58",18), S("M50 -50L-50 50",12)],
"power-granting": [F("M0 34C22 34 46 10 68 2C82 0 84 16 74 24C52 52 32 70 0 72Z"), F(star(0,-36,40,8,.5)), S("M42 -66L52 -76M52 -28H70",8)],
"power-scaling": [F("M0 -30H14V76H0Z"), F("M24 4H44V76H24Z"), F("M54 40H74V76H54Z"), *ar(30,-26,68,-76,11,24), *ar(0,-46,0,-86,10,20)],
"energy-absorption": [F(c(0,0,28)), H(c(0,0,12)), *ar(0,-88,0,-38), *ar(*P(60,88),*P(60,38)), *ar(*P(120,88),*P(120,38)), *ar(0,88,0,38)],
"reflection": [F("M0 24H76V42H0Z"), *ar(10,-78,30,14,10,20), *ar(36,14,70,-66,10,22), S("M10 56L4 72M34 56L28 72M58 56L52 72",8)],
# fate
"luck-and-fate": [F("M0 -4C-4 -30 2 -70 24 -70C42 -70 40 -44 0 -4Z"), F("M4 -2C30 -34 72 -40 72 -18C72 0 44 4 4 -2Z"), F("M4 4C40 4 62 26 50 40C36 54 14 34 4 4Z"), S("M0 0V76",10)],
"causality": [F("M0 -80H16V-20H0Z"), S("M30 -40L54 14",17), S("M52 22L66 76",17), *ar(16,-66,52,-42,7,15)],
"contracts": [F("M0 -80H52V60H0Z"), H("M0 -60H36V-50H0ZM0 -38H36V-28H0ZM0 -16H24V-6H0Z"), F(c(0,44,22)), H(star(0,44,13,5,.45)), F("M6 62L26 84L10 82L0 68Z")],
"word-power": [F("M0 -40C18 -54 40 -48 62 -26C40 -34 16 -26 0 -26Z"), F("M0 -18Q30 -20 62 -26Q44 10 0 10Z"), S("M10 34Q24 46 20 62",9), S("M36 28Q62 46 56 76",9), S("M0 40V66",9), F(star(0,-70,18))],
"rule-imposition": [F("M0 -82L14 -60H0Z"), F("M0 -54H66V-40H0Z"), F("M8 -34H26V44H8Z"), F("M44 -34H62V44H44Z"), F("M0 50H72V64H0Z"), F("M0 68H80V82H0Z")],
"linking": [S("M24 -18C24 -34 78 -34 78 0C78 34 24 34 24 18",14), S("M38 0C38 -26 0 -26 0 -26M38 0C38 26 0 26 0 26",14)],
"intangible-trade": [S("M0 -66C40 -66 66 -40 66 -10",12), F(p((48,-18),(84,-18),(66,12))), S("M66 30C58 56 34 68 14 68",12), F(p((28,50),(28,86),(0,68))), F(star(0,0,24))],
"inversion": [F("M0 -82L60 -10H0Z"), S("M0 12H52L0 74",10), S("M70 -40C84 -8 84 18 70 44",8), F(p((58,36),(82,38),(66,62)))],
"quantity-change": [F(c(0,-54,22)), F(c(26,4,16)), F(c(54,54,12)), F(c(16,54,12)), S("M10 -32L20 -14M32 20L46 42M22 20L18 40",7)],
"severing": [S("M0 -84V-58",12), S("M46 -30C70 -30 72 -4 50 0L0 22",12), S("M46 30C70 30 72 4 50 0L0 -22",12), S(c(38,38,0),1), F("M0 40L12 56L0 84Z"), S("M22 56L60 76M22 -56L60 -76",8)],
"opening-and-locking": [F(c(0,-36,38)), H(c(0,-44,13)), F("M0 -2H12V76H0Z"), F("M12 38H32V52H12Z"), F("M12 62H40V76H12Z")],
"fourth-wall-awareness": [S("M0 -66H72V-20M72 20V66H0",14), *eye(0,.62), F(p((52,-4),(84,-18),(74,4))), F(p((54,12),(82,22),(64,24)))],
# umbrella
"reality-warping": [S("M0 -76C40 -76 20 -44 70 -54C58 -26 90 0 70 24C86 58 40 46 0 76",11), S("M0 -36C20 -36 10 -16 38 -22C30 -6 46 8 34 20C38 36 16 28 0 38",8), F(c(0,0,9))],
"omniscience": [F("M0 -80L70 62H0Z"), H(p((0,-52),(48,46),(0,46))), *eye(14,.4)] ,
"matter-manipulation": [F(p((0,-80),(26,-65),(26,-35),(0,-20))), F(p((34,-30),(60,-15),(60,15),(34,30),(8,15),(8,-15))), F(p((0,20),(26,35),(26,65),(0,80))), F(c(62,-52,11)), F(c(62,52,11))],
"energy-manipulation": [S(e(0,0,30,78),8), S("M0 -30C40 -58 86 -40 76 -10C66 24 30 34 0 30",8), S("M0 30C40 58 86 40 76 10C66 -24 30 -34 0 -30",8), F(c(0,0,18))],
"biological-manipulation": [S("M0 -78C22 -68 36 -54 36 -40C36 -20 0 -18 0 0C0 18 36 20 36 40C36 54 22 68 0 78",10), S("M0 -60H24M0 -40H30M0 40H30M0 60H24",7), F(c(62,0,13)), F(c(62,-38,8)), F(c(62,38,8))],
"space-manipulation": [S("M0 -76H76C52 -40 52 40 76 76H0",9), S("M36 -76C24 -36 24 36 36 76M0 -28H58M0 28H58",6), S("M0 -76V76",6), F(c(0,0,14))],
"psionics": [head(), H("M0 -58C10 -38 30 -34 34 -12C18 -20 8 -12 0 2Z"), F("M0 -30C6 -24 10 -18 0 -8Z"), K("M22 6H38",6), S("M58 -66L68 -78M72 -34L86 -38",8)],
"magic": [F("M0 -82C8 -50 26 -16 40 8H0Z"), F("M0 4H74C76 22 40 24 0 24Z"), H(star(0,-24,17,5,.45)), S("M40 46L58 76",9), F(star(56,-44,18)), F(c(62,48,7)), F(c(0,56,8))],
"concept-manipulation": [F("M0 -84A52 52 0 0 1 30 10C22 18 20 28 20 38H0Z"), H("M0 -52L22 -14H0Z"), F("M0 44H20V56H0Z"), F("M0 62H14V74H0Z"), S("M62 -52L76 -62M66 -18H82M58 14L70 24",8)],
"power-creation": [F("M0 16H12C20 40 36 56 52 74H0Z"), F(star(0,-40,46,6,.4)), H(c(0,-40,13)), F(c(0,-40,6)), F(star(58,8,17)), F(c(70,-60,7))],
}

# ---------------- build ----------------
def slug(name): return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
def draw(layers, ms): return "".join(f'<path transform="matrix({m} 0 0)" d="{d}" {a}/>' for d, a in layers for m in ms)
def svg(label, color, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-100 -100 200 200" role="img" aria-label="{html.escape(label)}" '
            f'style="color:{color}">{body}</svg>')

cats, current = {}, None
for line in pathlib.Path("../superpowers.md").read_text().splitlines():
    if line.startswith("## "):
        current = line[3:].split(" (")[0]
    elif line.startswith("- **") and current != "Judgment calls":
        cats.setdefault(current, []).append(re.match(r"- \*\*(.+?)\*\*", line)[1])
names = [n for ps in cats.values() for n in ps]
assert list(cats) == list(CATEGORIES)
assert {slug(n) for n in names} == set(POWERS), set(POWERS) ^ {slug(n) for n in names}

logos, sections = {}, []
for color, (cat, powers) in zip(COLORS, cats.items()):
    head_svg = logos[f"category-{slug(cat)}"] = svg(cat, color, draw(CATEGORIES[cat], D4))
    cards = []
    for n in powers:
        logos[f"power-{slug(n)}"] = s = svg(n, color, draw(POWERS[slug(n)], D4[:2]))
        cards.append(f"<figure>{s}<figcaption>{html.escape(n)}</figcaption></figure>")
    sections.append(f'<section><h2 style="color:{color}">{head_svg}{html.escape(cat)} <small>{len(powers)}</small></h2><div>{"".join(cards)}</div></section>')
assert len(set(logos.values())) == len(logos), "duplicate logos"

STYLE = f"""body{{margin:0 auto;max-width:980px;padding:20px;background:{BG};color:#222;font:15px system-ui,sans-serif}}
div{{display:grid;grid-template-columns:repeat(auto-fill,minmax(110px,1fr));gap:22px}}
figure{{margin:0;text-align:center}}figure svg{{width:88px;height:88px}}
h2{{display:flex;align-items:center;gap:14px;margin-top:40px}}h2 svg{{width:96px;height:96px}}small{{opacity:.6}}"""
pathlib.Path("solid.html").write_text(
    f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
    f'<title>Superpower emblems</title><style>{STYLE}</style><h1>Superpower emblems: {len(cats)} categories, {len(names)} powers</h1>{"".join(sections)}')

RENDER = """
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const dir = process.argv[1];
  const logos = JSON.parse(fs.readFileSync(dir + '/logos.json', 'utf8'));
  const b = await chromium.launch();
  const one = await b.newPage({ viewport: { width: 400, height: 400 } });
  for (const [n, s] of Object.entries(logos)) {
    await one.setContent('<style>body{margin:0;background:#f6f1e7}svg{width:400px;height:400px;display:block}</style>' + s);
    await one.screenshot({ path: dir + '/' + n + '.png' });
  }
  const page = await b.newPage({ viewport: { width: 1000, height: 800 } });
  await page.setContent(fs.readFileSync('solid.html', 'utf8'));
  const sections = await page.$$('section');
  for (let i = 0; i < sections.length; i++) await sections[i].screenshot({ path: dir + '/section' + i + '.png' });
  await b.close();
})();
"""
import sys
with tempfile.TemporaryDirectory() as tmp:
    out = sys.argv[1] if len(sys.argv) > 1 else tmp
    pathlib.Path(out, "logos.json").write_text(json.dumps(logos))
    subprocess.run(["node", "-e", RENDER, out], check=True)
    T, bad = Image.Transpose, []
    for name in logos:
        im = Image.open(f"{out}/{name}.png").convert("L")
        ops = [T.FLIP_LEFT_RIGHT] + ([T.FLIP_TOP_BOTTOM, T.TRANSPOSE, T.TRANSVERSE] if name.startswith("category") else [])
        worst = max(ImageStat.Stat(ImageChops.difference(im, im.transpose(o))).mean[0] for o in ops)
        if worst >= 1:
            bad.append((name, round(worst, 2)))
    assert not bad, bad
print(f"{len(logos)} emblems, mirroring ok")
