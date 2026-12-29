"""Geometric mandala logos (circles, rectangles, triangles and variants only), written to geo.html.

Each logo is a few shapes repeated by the 8 symmetries of the square. One drawing serves both
the line and the solid look. Run from this folder (needs shapely); it also renders every logo and checks it.
Distances are measured outward from the centre along the top arm (up) or the diagonal.
"""
import html, json, math, pathlib, re, subprocess, sys, tempfile
from PIL import Image, ImageChops, ImageStat
from shapely.geometry import Polygon
from designs import slug

BG = "#f6f1e7"
D4 = ["1 0 0 1", "-1 0 0 1", "1 0 0 -1", "-1 0 0 -1", "0 1 1 0", "0 -1 1 0", "0 1 -1 0", "0 -1 -1 0"]
COLORS = ["#b5471f", "#1f5fa8", "#8a5a00", "#8b2f5c", "#2f6b2a", "#5b3a9e", "#0f6f73",
          "#35469c", "#6e4a2f", "#4a4e78", "#a32c35", "#5d6014", "#333333"]
K = .7071

# ---- primitives. A shape is (class, path): "a" adds, "x" cuts. ----
def circ(x, y, r): return f"M{x-r:g} {y:g}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0Z"
def rect(x, y, w, h): return f"M{x:g} {y:g}h{w:g}v{h:g}h{-w:g}Z"
def tri(a, b, c): return "M%.1f %.1fL%.1f %.1fL%.1f %.1fZ" % (*a, *b, *c)
def ring(x, y, R, w): return [("a", circ(x, y, R)), ("x", circ(x, y, R - w))]

# on the top arm
def D(k, r): return [("a", circ(0, -k, r))]                                   # dot
def O(k, R, w=6): return ring(0, -k, R, w)                                    # ring
def B(k0, k1, w): return [("a", rect(-w, -k1, 2*w, k1 - k0))]                 # bar
def T(base, tip, w): return [("a", tri((-w, -base), (w, -base), (0, -tip)))]  # triangle; tip<base points inward
def V(base, tip, w, th=10): return T(base, tip, w) + [("x", tri((-w + th*.9, -base), (w - th*.9, -base), (0, -(tip - th))))]
def M(k, w, h): return T(k, k + h, w) + T(k, k - h, w)                        # diamond
def S(k, s): return [("a", rect(-s, -k - s, 2*s, 2*s))]                       # square
def H(k, R, w=6): return [("a", f"M{-R} {-k}A{R} {R} 0 0 1 {R} {-k}Z"), ("x", f"M{-R+w} {-k}A{R-w} {R-w} 0 0 1 {R-w} {-k}Z")]
# beside the top arm (mirrored automatically)
def sd(x, k, r): return [("a", circ(x, -k, r))]
def so(x, k, R, w=5): return ring(x, -k, R, w)
def sr(x, k, w, h): return [("a", rect(x, -k - h, w, h))]
def st(a, b, c): return [("a", tri((a[0], -a[1]), (b[0], -b[1]), (c[0], -c[1])))]
# on the diagonal
def p(k, off=0): return (k*K + off*K, -k*K + off*K)
def gD(k, r): return [("a", circ(round(k*K, 1), round(-k*K, 1), r))]
def gO(k, R, w=5): return ring(round(k*K, 1), round(-k*K, 1), R, w)
def gS(k, s): return [("a", rect(round(k*K - s, 1), round(-k*K - s, 1), 2*s, 2*s))]
def gT(base, tip, w): return [("a", tri(p(base, -w), p(base, w), p(tip)))]
def gM(k, l, w): return gT(k, k + l, w) + gT(k, k - l, w)
def gB(k0, k1, w): return [("a", tri(p(k0, -w), p(k0, w), p(k1, w))), ("a", tri(p(k0, -w), p(k1, w), p(k1, -w)))]
# centre
def CD(r): return [("a", circ(0, 0, r))]
def CO(R, w=7): return ring(0, 0, R, w)
def CS(s): return [("a", rect(-s, -s, 2*s, 2*s))]
def CX(s): return T(0, s, s)                                                  # centre diamond
def cut(r): return [("x", circ(0, 0, r))]
def L(*parts): return [shape for part in parts for shape in part]

CATEGORIES = {
 "Elements & Materials": L(T(52,86,20), T(52,22,20), [("x", circ(0,-52,8))], gD(66,15), [("x", rect(41,-52,11,11))], CS(14)),
 "Forces & Energy": L(B(16,58,6), T(54,86,20), gT(14,60,10), gD(70,8), CO(20,9)),
 "Body Enhancement": L(B(14,44,12), T(40,64,24), T(62,86,18), gS(56,11), CS(16), cut(7)),
 "Body Transformation": L(H(52,26,9), D(52,8), gT(30,70,14), gD(76,6), CO(26,8), CD(9)),
 "Life & Biology": L(M(56,16,30), [("x", rect(-3,-74,6,36))], gO(58,15,7), D(18,9), CD(7)),
 "Mind": L(O(56,28,13), D(56,6), gO(66,15,7), CD(18)),
 "Senses, Knowledge & Skill": L(M(58,32,18), [("x", circ(0,-58,10))], D(58,4), gT(20,76,8), CO(16,7)),
 "Travel, Space & Time": L(T(62,88,18), B(20,56,4), O(0,56,5), gD(68,9), CD(8)),
 "Creation & Objects": L(M(70,18,18), M(32,14,14), gS(48,13), [("x", rect(29,-39,10,10))], CS(10)),
 "Soul & Spirit": L(H(46,18,7), T(58,88,14), D(46,6), gO(54,13,6), CX(20)),
 "Powers over Powers": L(O(58,24,8), D(58,9), gO(58,18,6), gD(58,5), CO(22,8), CD(8)),
 "Fate & Rules": L(B(0,84,4), D(82,9), gB(0,70,4), gS(70,7), O(0,44,5), CD(14), cut(6)),
 "Umbrella Powers": L(H(58,30,11), H(30,18,8), gT(26,88,13), CD(14), cut(6)),
}

POWERS = {
# elements: fire bursts, cold branches, water ripples, air curves, earth stacks
"fire": L(T(20,52,24), T(50,72,16), T(71,90,9), gT(34,66,10), gT(68,86,5), CO(22,10)),
"cold": L(B(0,88,4), V(52,70,22,9), V(70,84,14,8), gB(0,66,3), gD(70,6), CX(16)),
"water": L(D(60,15), T(68,90,13), gO(65,13,6), CO(38,7), CO(21,7), CD(5)),
"air": L(H(34,36), H(52,24), H(68,13), gO(78,9,4), gD(46,5), CO(16,4)),
"earth": L(sr(-44,20,88,12), sr(-30,36,60,12), sr(-16,52,32,12), T(66,86,16), gS(72,8), CS(16)),
"metal": L(S(62,20), [("x", rect(-9,-71,18,18))], gS(62,14), sr(6,26,14,14), CS(20), cut(9)),
"plants": L(B(0,66,3), st((2,30),(30,52),(8,52)), st((2,50),(24,74),(6,72)), M(76,10,13), gD(48,8), CD(10)),
"fungi": L(H(58,28,28), B(36,58,7), sd(10,70,4), gD(62,9), gB(20,54,3), CO(20,6)),
"fibre": L(B(0,90,1.5), sr(-36,30,72,3), sr(-52,52,104,3), sr(-24,74,48,3), gB(0,88,1.5), CO(12,3)),
"ink-and-paint": L(D(48,20), sd(22,66,8), D(80,7), gD(52,12), gD(78,5), sd(16,30,6), CD(16)),
"oil-and-wax": L(B(18,56,9), D(56,9), T(66,88,7), D(70,7), gD(56,10), gT(61,79,8), CO(18,8)),
"plastic-and-rubber": L(S(46,22), D(68,22), [("x", rect(-10,-56,20,20))], gS(60,8), D(46,6), CS(15), cut(10)),
"food": L(H(48,32,32), B(70,86,3), sr(12,68,6,16), gO(68,14,7), CO(26,11), CD(6)),
"acid": L(D(34,13), D(58,9), D(76,6), D(89,3), gT(72,24,18), gD(80,7), CD(14), cut(8)),
"scent": L(O(40,12,4), sd(12,62,6), sd(-12,76,4), so(18,82,6,3), gO(48,8,4), gD(68,4), CD(10)),
# forces
"lightning": L(st((-6,16),(24,56),(2,48)), st((2,48),(20,48),(-4,92)), gT(20,62,5), CX(16)),
"magnetism": L(H(56,32,13), sr(19,36,13,20), gO(54,12,4), O(0,26,5), CD(9)),
"light": L(T(30,92,6), gT(30,72,4), st((16,30),(24,34),(30,74)), CD(22)),
"darkness": L(D(56,30), [("x", circ(0,-44,26))], gD(72,14), CD(34), cut(20)),
"vibration": L(sr(-10,22,20,5), sr(-20,36,40,5), sr(-30,50,60,5), sr(-40,64,80,5), sr(-20,78,40,5), gD(80,4), CX(14)),
"gravity": L(T(58,32,18), T(80,66,11), gT(78,34,11), gD(92,4), CD(24)),
"radiation": L(T(82,18,34), [("x", circ(0,-18,14))], gD(62,7), CO(30,8), CD(11)),
"kinetic-control": L(T(36,58,12), B(10,36,5), sr(14,44,6,30), st((10,74),(24,74),(17,90)), gT(42,76,7), CO(12,5)),
"friction": L(T(32,50,10), st((8,32),(28,32),(18,50)), st((-9,68),(9,68),(0,50)), st((9,68),(27,68),(18,50)), B(68,74,30), gD(70,6), CS(12)),
"explosion": L(T(14,90,11), gT(14,82,9), sd(20,66,5), sd(32,82,3), st((14,40),(30,44),(34,66)), CD(20), cut(9)),
"telekinesis": L(S(70,11), [("x", rect(-5,-75,10,10))], gM(62,14,12), D(40,6), sd(10,50,3), CO(24,5)),
"force-field": L(sr(-34,68,68,9), gB(78,87,26), D(40,7), CO(28,7), CD(12)),
# body
"super-strength": L(B(16,58,14), sr(-32,58,64,16), sr(-22,76,44,12), gS(54,12), CS(20)),
"super-speed": L(V(30,52,26,9), V(50,72,21,9), V(70,92,16,9), gB(18,80,2), CD(13)),
"invulnerability": L(sr(-30,48,60,20), T(68,88,30), gS(58,16), gD(58,7), CS(30), cut(16)),
"stamina": L(O(46,24,7), O(66,18,6), O(82,10,4), gO(50,16,6), CO(20,7)),
"agility": L(M(58,8,30), so(26,62,11,4), sd(14,86,4), gM(60,18,7), CX(18)),
"regeneration": L(H(42,30,10), B(56,68,6), B(72,80,5), B(84,90,4), gD(66,10), gD(84,5), CD(20)),
"immortality": L(O(36,28,7), gO(36,28,7), O(72,14,6), CD(9)),
"self-sustenance": L(H(0,78,8), D(52,11), gT(66,48,9), CO(30,9), CD(14)),
"environmental-adaptation": L(T(64,88,22), H(30,24,8), gD(72,10), gO(72,16,3), CO(56,6), CD(16)),
"reactive-adaptation": L(T(90,66,14), H(44,30,9), H(30,20,6), gT(86,58,9), gD(46,8), CD(15)),
"adhesion": L(B(0,62,7), sr(-26,62,52,10), D(80,8), gB(0,58,5), gD(64,12), CD(18)),
"matter-eating": L(st((-32,66),(-16,66),(-24,42)), st((-8,66),(8,66),(0,42)), st((16,66),(32,66),(24,42)), sr(-36,66,72,12), gS(36,6), CD(14)),
"conditional-empowerment": L(B(16,30,5), B(30,48,10), B(48,68,15), T(68,92,22), gT(40,74,6), CD(13)),
# transformation
"shapeshifting": L(S(64,16), D(36,13), T(80,93,12), gT(40,76,18), gS(30,7), CD(13), CS(5)),
"elasticity": L(sr(-8,16,30,7), sr(-22,30,30,7), sr(-8,44,30,7), sr(-22,58,30,7), sr(-8,72,30,7), sr(-30,86,60,7), gD(70,6), CS(12)),
"size-change": L(S(20,5), S(38,8), S(60,12), S(84,7), gT(28,88,12), CD(9)),
"body-substance-change": L(M(66,24,22), [("x", circ(0,-66,9))], gS(54,13), gD(54,8), M(30,10,12), CS(13)),
"density-control": L(sr(-34,14,68,9), sr(-28,28,56,7), sr(-22,40,44,5), sr(-16,52,32,3), sr(-10,64,20,2), D(82,7), gD(76,3), CS(12)),
"intangibility": L(B(40,48,36), B(58,66,36), B(16,90,7), [("x", rect(-3,-90,6,74))], gO(60,13,4), CO(20,5)),
"invisibility": L(D(30,12), D(52,8), D(70,5), D(84,3), gD(38,9), gD(62,6), gD(82,3), CO(14,2)),
"duplication": L(O(64,16,6), so(28,58,12,5), O(32,12,5), gS(46,8), gS(70,8), CO(13,5)),
"body-splitting": L(sr(5,20,16,30), sr(-21,56,16,30), sd(16,82,7), gM(64,13,13), CX(12)),
"fusion": L(so(14,56,24,7), D(84,6), gO(44,22,7), gO(66,12,5), CD(14)),
"extra-body-parts": L(B(18,46,4), D(50,12), B(58,80,3), sr(7,54,5,20), gM(66,17,13), [("x", circ(round(66*K,1), round(-66*K,1), 8))], gD(66,4), CO(18,7)),
"symbiotic-bonding": L(O(52,30,9), D(52,14), [("x", circ(0,-64,8))], gT(30,66,8), gD(70,6), CO(26,9), CD(11)),
# life
"healing": L(B(0,50,13), B(60,86,13), gO(60,19,9), cut(9), CD(5)),
"resurrection": L(H(22,22,8), T(48,90,12), st((14,44),(22,44),(34,76)), gT(20,66,7), D(34,7), CO(15,6)),
"life-force-control": L(D(46,20), T(56,84,16), [("x", circ(0,-46,8))], D(46,4), gB(24,66,4), gD(72,9), CO(22,6)),
"age-change": L(T(16,42,20), T(68,42,20), sr(-24,68,48,6), D(84,6), gD(40,4), gD(58,7), gD(78,10), CD(12)),
"disease": L(B(20,62,3), D(70,11), sd(16,82,4), gB(20,56,3), gD(64,9), sd(18,58,4), CD(26), cut(9)),
"poison": L(D(48,19), T(58,90,16), [("x", circ(-8,-46,5))], gB(30,76,4), gT(70,88,9), [("x", circ(0,0,30))], CX(20)),
"blood": L(D(40,22), T(50,92,19), D(36,8), gD(56,9), gT(62,82,7), CD(10)),
"bone": L(B(22,70,6), sd(9,74,9), sd(9,20,9), gS(58,7), CO(8,3)),
"nerve-control": L(B(18,56,3), st((0,52),(4,58),(28,76)), sd(28,78,6), B(56,82,2), D(86,5), gB(18,46,3), gD(52,7), CD(20), cut(8)),
"fertility": L(O(56,28,6), D(62,10), D(46,8), gO(50,14,5), gD(50,5), CO(22,6), CD(9)),
"evolution": L(T(16,28,9), S(40,8), D(58,11), O(80,11,5), gT(36,48,7), gS(62,6), CD(8)),
"life-creation": L(D(62,16), D(62,7), T(80,94,6), st((14,54),(24,46),(36,66)), gD(56,6), CO(34,4), CD(18)),
"animal-control": L(sd(10,70,8), sd(27,54,8), D(42,19), gD(68,11), gD(84,5), CD(12)),
# mind
"telepathy": L(O(52,32), O(52,17), D(52,5), gD(65,8), CX(14)),
"mind-control": L(B(28,64,3), O(72,15,8), gT(48,30,8), gS(70,9), CO(30,10), CD(9)),
"memory-change": L(S(66,18), [("x", rect(-11,-77,22,22))], S(58,9), S(32,8), gS(56,12), [("x", rect(33,-46,12,12))], CS(11)),
"emotion-control": L(sd(11,62,15), T(58,32,25), gO(56,14,6), sd(8,88,3), CO(18,6)),
"illusion": L(so(10,54,26,4), so(18,54,26,4), gO(56,18,4), CO(16,4), CD(6)),
"dream-control": L(D(62,22), [("x", circ(0,-72,19))], sd(22,82,4), gD(44,4), gD(62,7), gD(80,4), CO(28,6)),
"sleep": L(H(20,30,9), H(46,22,7), H(68,15,5), H(84,8,4), gD(50,5), CD(12)),
"mind-breaking": L(st((-28,40),(-6,40),(-22,84)), st((4,46),(26,42),(16,90)), st((-6,34),(8,62),(-12,70)), gT(48,84,5), CO(26,8), [("x", tri((-6,0),(6,0),(0,-32)))]),
"personality-change": L(S(56,22), [("x", tri((-22,-34),(22,-34),(-22,-78)))], gD(64,12), [("x", circ(41,-49,9))], CO(20,9)),
"intellect-change": L(sr(-6,18,12,12), sr(-13,36,26,14), sr(-20,58,40,16), T(80,94,14), gD(62,6), gD(80,4), CO(14,6)),
"imperceptibility": L(sd(0,80,3), sd(20,68,2), sd(-8,56,2), gD(74,3), gD(50,2), D(34,3), CO(18,2), CD(3)),
# senses
"super-senses": L(M(50,34,16), [("x", circ(0,-50,11))], D(50,6), T(72,93,5), gT(46,86,5), CD(15)),
"precognition": L(T(20,86,36), [("x", circ(0,-68,9))], D(68,5), H(20,20,5), gD(62,6), CD(9)),
"postcognition": L(T(84,18,30), [("x", circ(0,-36,9))], D(36,5), O(0,62,4), gD(78,7), CD(12)),
"clairvoyance": L(O(28,13,5), O(54,11,4), O(74,8,3), D(88,4), gM(66,22,11), [("x", circ(47,-47,5))], CD(10)),
"supernatural-sensing": L(H(58,30,4), H(68,22,4), H(76,14,4), D(40,9), gT(52,80,4), CO(24,4), CD(8)),
"finding": L(T(34,92,9), O(34,13,6), gB(20,44,2), gO(60,12,5), gD(60,3), CO(16,6)),
"lie-detection": L(sr(-7,70,14,20), sr(11,48,14,20), sr(29,70,14,20), gM(72,10,10), CO(30,9), CD(9)),
"appraisal": L(M(58,30,26), [("x", tri((-16,-58),(16,-58),(0,-72)))], T(36,58,8), gT(66,86,6), gT(66,50,6), CS(14), cut(6)),
"omnilingualism": L(D(72,15), [("x", rect(-6,-78,12,12))], so(20,42,13), gS(58,10), gO(82,7,3), CO(20,6), CD(7)),
"super-intelligence": L(B(14,44,3), st((0,40),(3,46),(30,64)), sr(26,62,9,9), sd(0,56,7), B(44,82,2), D(86,6), gB(14,58,2), gO(68,10,4), CS(15)),
"perfect-memory": L(sr(-24,28,14,14), sr(-7,28,14,14), sr(10,28,14,14), sr(-16,46,14,14), sr(2,46,14,14), sr(-24,64,14,14), sr(-7,64,14,14), sr(10,64,14,14), gS(78,7), CS(13)),
"instant-learning": L(T(22,48,22), T(54,80,22), gT(30,54,11), gT(60,84,11), CO(14,6)),
"combat-mastery": L(T(14,92,7), sr(-18,28,36,7), D(20,6), gT(18,86,6), gB(30,38,13), CO(13,5)),
# travel
"flight": L(V(18,48,44,13), V(40,70,32,12), V(62,93,20,11), sd(30,72,4), CD(11)),
"teleportation": L(O(70,21,8), D(70,7), D(42,4), D(30,3), D(18,2), gD(66,10), CD(8)),
"dimension-travel": L(sr(-40,66,80,7), sr(-28,50,56,6), sr(-18,36,36,5), sr(-10,24,20,4), sr(-32,84,64,8), gB(16,90,2), CS(8)),
"pocket-dimension": L(S(56,24), [("x", rect(-17,-73,34,34))], S(56,9), H(80,10,4), gS(76,6), CS(18), cut(12)),
"omnipresence": L(D(80,8), sd(24,66,8), D(52,8), sd(24,38,8), D(24,8), sd(48,56,6), gD(84,5), CD(9)),
"time-control": L(T(46,18,24), T(46,76,24), sr(-28,76,56,7), D(90,4), gD(60,6), gO(60,13,3), CD(6)),
# creation
"conjuration": L(M(72,13,17), sd(18,50,4), sd(12,36,3), gM(56,11,9), CS(22), cut(12), CD(5)),
"transmutation": L(O(70,18,7), S(40,11), T(12,28,11), gT(44,70,16), [("x", circ(37,-37,6))], CD(7)),
"erasure": L(sr(-15,16,30,26), sr(-15,48,13,13), sr(2,48,13,13), sr(-10,67,8,8), sr(2,67,8,8), sr(-6,82,4,4), sr(2,82,4,4), gD(60,4)),
"decay": L(sr(-26,18,52,22), st((-26,44),(-4,44),(-18,62)), st((6,50),(26,56),(10,68)), sr(-14,70,9,9), sr(12,78,6,6), sd(-4,88,3), gM(52,10,7), CS(10)),
"repair": L(T(48,20,26), T(56,86,26), B(46,58,3), gB(34,62,9), [("x", rect(32,-36,6,6))], CD(12), cut(5)),
"animation": L(sr(-34,82,68,7), B(58,78,1.5), sr(18,58,3,20), D(52,8), B(20,44,4), gD(62,6), gB(12,56,1.5), CO(14,6)),
"technopathy": L(B(20,60,3), S(66,7), sr(14,20,3,30), sr(14,50,20,3), sd(34,52,6), gB(24,60,3), gS(66,6), CS(22), [("x", rect(-10,-10,20,20))], CS(5)),
"hardness-change": L(S(30,14), O(64,18,18), [("x", circ(0,-64,7))], T(82,95,9), gS(62,11), gD(84,5), CS(9)),
"structure-control": L(sr(-44,30,36,12), sr(8,30,36,12), sr(-18,50,36,12), sr(-32,70,26,12), sr(6,70,26,12), gS(76,8), CS(16)),
"enchanting": L(T(26,90,10), sr(-22,26,44,6), D(52,4), D(66,3), gM(58,20,7), sd(22,62,3), CO(18,7)),
"picture-crossing": L(sr(-30,32,60,40), [("x", rect(-23,-65,46,26))], T(20,92,10), gS(62,9), [("x", rect(41,-47,6,6))], CD(10)),
"mirror-control": L(M(60,16,32), [("x", circ(0,-60,8))], D(60,4), so(30,58,9,4), gM(62,20,12), CX(18), cut(7)),
# soul
"soul-control": L(O(52,30,5), B(22,82,2), sr(-16,32,3,40), sr(13,32,3,40), gO(62,11,4), CD(20), cut(12), CD(6)),
"necromancy": L(H(58,24,24), B(44,58,13), [("x", circ(-10,-68,6))], sr(-4,18,8,22), sr(-22,30,6,22), gB(18,62,2), gS(70,5), CD(12)),
"mediumship": L(H(56,34,4), H(56,24,4), D(56,11), T(14,40,7), gD(66,5), sd(12,88,3), CO(12,4)),
"astral-projection": L(D(28,13), D(72,19), [("x", circ(0,-72,12))], D(72,5), B(40,52,1.5), gD(56,4), CD(9)),
"possession": L(O(46,34,7), D(34,9), T(92,58,14), gT(84,34,7), CO(14,5)),
"reincarnation": L(H(58,22,9), st((14,58),(30,58),(22,42)), D(58,6), gD(66,12), [("x", circ(47,-47,6))], CO(30,5)),
"summoning": L(T(70,40,22), T(30,60,14), O(78,14,4), D(78,5), gB(30,76,1.5), gD(80,6), CO(26,5), CD(11)),
"sealing": L(sr(-38,62,76,10), sr(-26,44,52,8), gS(64,10), [("x", rect(42,-49,7,7))], CS(24), cut(17), CS(8)),
"curses": L(st((-8,34),(8,30),(20,72)), st((-20,56),(-6,66),(-28,90)), D(30,0), gT(30,78,7), CO(34,6), CD(12), cut(5)),
"purification": L(D(88,4), D(72,7), D(50,12), [("x", circ(0,-50,6))], gM(64,24,6), so(22,68,5,2), CO(22,4), CD(12)),
# powers over powers
"power-copying": L(so(17,56,17,6), sd(17,56,5), gS(68,8), gS(40,8), CO(12,5)),
"power-theft": L(H(62,26,8), sr(-26,40,8,22), D(52,9), B(14,42,1.5), gT(60,26,9), CO(12,6)),
"power-nullification": L(O(56,24,8), gB(0,92,6), [("x", rect(-2,-92,4,92))], CO(30,7), CD(10)),
"power-granting": L(D(78,12), D(56,8), D(38,5), D(24,3), st((8,70),(30,70),(19,90)), gD(70,7), CD(14)),
"power-scaling": L(S(20,4), S(34,7), S(52,9), S(76,13), gD(30,3), gD(48,6), gD(72,10), CD(8)),
"energy-absorption": L(T(62,30,14), T(92,66,20), gT(90,44,13), gD(36,5), CO(22,11)),
"reflection": L(sr(-34,46,68,7), T(46,26,8), st((8,56),(20,56),(30,88)), st((-4,56),(4,56),(0,70)), gD(68,6), CS(13)),
# fate
"luck-and-fate": L(so(11,60,14,6), T(56,30,22), gS(62,9), [("x", circ(44,-44,3.5))], CD(8)),
"causality": L(O(24,11,5), O(42,11,5), O(60,11,5), O(78,11,5), gM(56,16,8), CS(9)),
"contracts": L(sr(-26,70,52,40), [("x", rect(-18,-60,36,4))], [("x", rect(-18,-50,36,4))], D(34,9), gD(66,10), [("x", circ(47,-47,4))], CS(14)),
"word-power": L(H(12,18,6), H(30,26,6), H(52,32,6), H(74,26,6), gT(62,86,8), CD(9)),
"rule-imposition": L(sr(-48,70,96,6), sr(-30,52,60,4), B(0,70,2), gS(48,6), gB(64,76,14), CS(18), cut(9)),
"linking": L(so(16,62,11,5), B(14,60,2), sr(0,60,16,3), gO(56,11,5), gB(14,50,2), CO(16,6)),
"intangible-trade": L(T(40,66,12), so(30,60,9,3), sd(0,80,7), gS(62,8), st((14,78),(26,72),(26,86)), CO(30,3), CD(10)),
"inversion": L(T(20,54,26), T(88,56,26), [("x", tri((-10,-27),(10,-27),(0,-42)))], gM(64,12,12), CX(14)),
"quantity-change": L(D(22,9), sd(9,44,7), sd(9,64,6), sd(27,64,6), sd(6,82,4), sd(20,82,4), sd(34,82,4), CS(9)),
"severing": L(B(10,90,9), [("x", tri((-20,-42),(20,-56),(20,-44)))], [("x", tri((-20,-44),(-20,-30),(20,-56)))], gT(24,84,5), CD(12)),
"opening-and-locking": L(O(64,22,9), B(14,44,6), sr(6,18,14,7), sr(6,32,10,7), gS(62,10), [("x", circ(44,-44,5))], CD(8)),
"fourth-wall-awareness": L(sr(-52,66,38,8), sr(14,66,38,8), M(66,9,15), T(30,88,6), gS(74,6), CO(24,6), CD(9)),
# umbrella
"reality-warping": L(st((-34,34),(12,50),(-6,88)), so(20,64,10,4), gT(26,80,16), [("x", circ(30,-30,10))], CO(20,7)),
"omniscience": L(M(46,40,20), [("x", circ(0,-46,14))], D(46,9), T(68,95,4), sr(20,68,3,20), gB(56,90,1.5), CO(14,5)),
"matter-manipulation": L(S(20,7), S(38,9), S(60,11), S(84,8), sr(18,30,16,16), sr(18,50,18,18), gS(72,9), CS(9)),
"energy-manipulation": L(so(0,44,40,3), O(44,40,3), gD(62,8), D(84,6), CD(17), CO(28,3)),
"biological-manipulation": L(so(9,30,14,4), so(9,52,14,4), so(9,74,14,4), B(16,88,1.5), gO(58,12,5), gD(58,4), CD(12)),
"space-manipulation": L(sr(-46,28,92,2), sr(-34,50,68,2), sr(-22,70,44,2), sr(-12,86,24,2), sr(-1,20,2,70), sr(20,14,2,56), sr(42,42,2,8), CS(14), cut(9)),
"psionics": L(M(50,16,34), so(20,38,12,4), D(88,4), gM(56,26,12), [("x", circ(40,-40,6))], CO(20,6), CD(8)),
"magic": L(T(40,92,14), T(88,44,14), O(66,8,3), gT(20,70,8), gT(84,44,8), CO(32,4), CD(12)),
"concept-manipulation": L(V(22,88,44,12), V(46,70,18,8), gO(62,18,4), CX(22), cut(8)),
"power-creation": L(T(24,44,10), O(60,13,5), sd(20,76,6), S(84,6), gT(28,54,8), gS(68,8), gO(88,6,2), CD(19), cut(8), CD(3)),
}

def read_list():
    cats, current = {}, None
    for line in pathlib.Path("../superpowers.md").read_text().splitlines():
        if line.startswith("## "):
            current = line[3:].split(" (")[0]
        elif line.startswith("- **") and current != "Judgment calls":
            cats.setdefault(current, []).append(re.match(r"- \*\*(.+?)\*\*", line)[1])
    return cats

cats = read_list()
names = [n for ps in cats.values() for n in ps]
assert list(cats) == list(CATEGORIES)
assert {slug(n) for n in names} == set(POWERS), set(POWERS) ^ {slug(n) for n in names}

def outline(d, m):
    """One primitive's path, under one mirror matrix, as a polygon."""
    n = [float(v) for v in re.findall(r"-?\d+(?:\.\d+)?", d)]
    arc = lambda x, y, r, start, sweep: [(x + r*math.cos(start + sweep*i/96), y + r*math.sin(start + sweep*i/96)) for i in range(97)]
    if "a" in d:                       # circle
        pts = arc(n[0] + n[2], n[1], n[2], 0, 2*math.pi)
    elif "A" in d:                     # upper half disc
        pts = arc(0, n[1], n[2], math.pi, math.pi)
    elif "h" in d:                     # rectangle
        x, y, w, h = n[:4]
        pts = [(x, y), (x+w, y), (x+w, y+h), (x, y+h)]
    else:                              # triangle
        pts = list(zip(n[::2], n[1::2]))
    a, b, c, e = map(int, m.split())
    return Polygon([(a*x + c*y, b*x + e*y) for x, y in pts]).buffer(0)

def flatten(shapes):
    """Add and cut in drawing order into one path, so no edge is left to show as a hairline."""
    g = Polygon()
    for kind, d in shapes:
        for m in D4:
            g = g.union(outline(d, m)) if kind == "a" else g.difference(outline(d, m))
    sharp = dict(join_style="mitre", mitre_limit=8)
    g = g.buffer(.15, **sharp).buffer(-.15, **sharp)                     # close hairline gaps
    g = g.intersection(g.buffer(-.4, **sharp).buffer(.4, **sharp))       # drop slivers under 0.8 wide
    parts = [p for p in getattr(g, "geoms", [g]) if p.area > 1]
    rings = [r for p in parts for r in (p.exterior, *p.interiors)]
    return "".join("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in r.simplify(.05).coords[:-1]) + "Z" for r in rings)

def svg(label, color, shapes, reverse=False):
    ink, paper = (BG, color) if reverse else (color, BG)
    disc = f'<circle r="99" fill="{color}" stroke="none"/>' if reverse else ""
    body = f'<path class="s" fill-rule="evenodd" d="{flatten(shapes)}"/>' + "".join(
        f'<path class="l" transform="matrix({m} 0 0)" d="{d}"/>' for _, d in shapes for m in D4)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-100 -100 200 200" role="img" aria-label="{html.escape(label)}" '
            f'style="--i:{ink};--p:{paper}">{disc}{body}</svg>')

logos, sections = {}, []
for color, (cat, powers) in zip(COLORS, cats.items()):
    head = logos[f"category-{slug(cat)}"] = svg(cat, color, CATEGORIES[cat], reverse=True)
    cards = []
    for n in powers:
        logos[f"power-{slug(n)}"] = s = svg(n, color, POWERS[slug(n)])
        cards.append(f"<figure>{s}<figcaption>{html.escape(n)}</figcaption></figure>")
    sections.append(f'<section><h2 style="color:{color}">{head}{html.escape(cat)} <small>{len(powers)}</small></h2><div class="grid">{"".join(cards)}</div></section>')
assert len(set(logos.values())) == len(logos), "duplicate logos"

# The line/solid switch is CSS only: the page has no script.
LOOK = "path.s{fill:var(--i)}path.l{display:none}"
STYLE = f"""body{{margin:0 auto;max-width:980px;padding:20px;background:{BG};color:#222;font:15px system-ui,sans-serif}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:22px}}
figure{{margin:0;text-align:center}}figure svg{{width:112px;height:112px}}
h2{{display:flex;align-items:center;gap:14px;margin-top:40px}}h2 svg{{width:110px;height:110px}}small{{opacity:.6}}
label{{margin-right:18px;font-weight:600;cursor:pointer}}{LOOK}
#line:checked~main path.s{{display:none}}#line:checked~main path.l{{display:inline;fill:none;stroke:var(--i);stroke-width:2.2;stroke-linejoin:round}}"""
pathlib.Path("geo.html").write_text(
    f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
    f'<title>Superpower mandalas</title><style>{STYLE}</style><h1>Superpower mandalas: {len(cats)} categories, {len(names)} powers</h1>'
    f'<input type="radio" name="look" id="solid" checked><label for="solid">Solid</label>'
    f'<input type="radio" name="look" id="line"><label for="line">Line</label><main>{"".join(sections)}</main>')

RENDER = """
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const dir = process.argv[1];
  const logos = JSON.parse(fs.readFileSync(dir + '/logos.json', 'utf8'));
  const look = fs.readFileSync(dir + '/look.css', 'utf8');
  const b = await chromium.launch();
  const one = await b.newPage({ viewport: { width: 300, height: 300 } });
  for (const [n, s] of Object.entries(logos)) {
    await one.setContent('<style>body{margin:0;background:#f6f1e7}svg{width:300px;height:300px;display:block}' + look + '</style>' + s);
    await one.screenshot({ path: dir + '/' + n + '.png' });
  }
  const page = await b.newPage({ viewport: { width: 1000, height: 800 } });
  await page.setContent(fs.readFileSync('geo.html', 'utf8'));
  for (const id of ['solid', 'line']) {
    await page.check('#' + id);
    const sections = await page.$$('section');
    for (let i = 0; i < sections.length; i++) await sections[i].screenshot({ path: `${dir}/${id}${i}.png` });
  }
  await b.close();
})();
"""
with tempfile.TemporaryDirectory() as tmp:
    out = sys.argv[1] if len(sys.argv) > 1 else tmp
    pathlib.Path(out, "logos.json").write_text(json.dumps(logos))
    pathlib.Path(out, "look.css").write_text(LOOK)
    subprocess.run(["node", "-e", RENDER, out], check=True)
    T, bad, thumbs = Image.Transpose, [], {}
    for name in logos:
        im = Image.open(f"{out}/{name}.png").convert("L")
        worst = max(ImageStat.Stat(ImageChops.difference(im, im.transpose(o))).mean[0]
                    for o in (T.FLIP_LEFT_RIGHT, T.FLIP_TOP_BOTTOM, T.TRANSPOSE, T.TRANSVERSE))
        if worst >= 1.2:
            bad.append((name, round(worst, 2)))
        thumbs[name] = im.resize((40, 40))
    assert not bad, bad
    # report look-alikes so they can be judged by eye
    keys = [k for k in logos if k.startswith("power")]
    pairs = sorted((ImageStat.Stat(ImageChops.difference(thumbs[a], thumbs[b])).mean[0], a[6:], b[6:])
                   for i, a in enumerate(keys) for b in keys[i+1:])
print(f"{len(logos)} logos, 4 mirrors ok")
print("closest pairs:", [(round(d, 1), a, b) for d, a, b in pairs[:8]])
