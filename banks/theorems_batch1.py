"""Batch 1 of the Theorem-of-the-day bank. Run: python3 banks/theorems_batch1.py
Writes/updates entries in banks/theorem_bank.json (keyed by id). Diagrams are computed exactly."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geo_svg import *

BANK = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'theorem_bank.json')
bank = json.load(open(BANK)) if os.path.exists(BANK) else {}

def close(p, q, tol=1e-6): assert dist(p, q) < tol, (p, q)
def on(p, circ, tol=1e-6): assert abs(dist(p, circ[0]) - circ[1]) < tol

# ---------- 1. Miquel's theorem (triangle)
A, B, C = P(0.6, 3.2), P(-2.4, -1.0), P(3.4, -1.0)
D, E, F = lerp(B, C, 0.62), lerp(C, A, 0.45), lerp(A, B, 0.38)
cA, cB, cC = circum(A, E, F), circum(B, F, D), circum(C, D, E)
M = other_meet(cA, cB, F); on(M, cC)
f = Fig(); f.poly([A, B, C])
for c in (cA, cB, cC): f.circle(c, soft=True)
f.poly([D, E, F], accent=True)
f.pt(A, 'A', 'n'); f.pt(B, 'B', 'sw'); f.pt(C, 'C', 'se'); f.pt(D, 'D', 's'); f.pt(E, 'E', 'ne'); f.pt(F, 'F', 'nw')
f.pt(M, 'M', 'e', accent=True)
svg1 = f.svg(340)

bank['G-miquel-1'] = {
 "subject": "Geometry", "series": "Miquel point (1 of 6)", "title": "Miquel's theorem",
 "statement": "Let $D, E, F$ be points on the sides $BC$, $CA$, $AB$ of triangle $ABC$ (or on their extensions). Then the circles $(AEF)$, $(BFD)$ and $(CDE)$ pass through one common point $M$, the <b>Miquel point</b>.",
 "diagram": svg1, "caption": "Each grey circle goes through one vertex and the two chosen points next to it. All three meet at M.",
 "proof": "Let $M$ be the second meeting point of $(AEF)$ and $(BFD)$. With directed angles mod $180^\\circ$: $\\angle(MD, ME) = \\angle(MD, MF) + \\angle(MF, ME) = \\angle(BD, BF) + \\angle(AF, AE) = \\angle(BC, BA) + \\angle(AB, AC) = \\angle(BC, AC) = \\angle(CD, CE)$. So $M$ lies on $(CDE)$ too.",
 "spot": [
  "Three circles, each through a vertex of a triangle and two points on the sides next to it.",
  "A point is defined as the meeting point of two circles, and you need it on a third circle.",
  "Feet of perpendiculars from a point $M$: then the circles have diameters $AM$, $BM$, $CM$ and $M$ is their Miquel point.",
  "If $D, E, F$ happen to be collinear, you're really in the complete-quadrilateral setting (number 2 in this series)."],
 "inspire": [
  "Default move: <b>define</b> $M$ as the intersection of two of the circles, then angle-chase it onto the third. This 'pivot' argument is the whole proof, and it reuses well.",
  "Use directed angles so one argument covers every configuration (the official solutions do this constantly).",
  "Keep $M$ fixed and move $D$, $E$, $F$: all the triangles $DEF$ you get are similar, and $M$ is their common spiral-similarity centre. This is where Miquel and spiral similarity meet."],
 "seen": [{"ref": "2019 G8", "how": "Miquel's theorem (or the same angle chase) shows the third circle $g(C)$ also passes through $P$."}],
 "try": {"q": "With $D, E, F$ on the sides and $M$ inside the triangle, show that $\\angle BMC = \\angle A + \\angle EDF$.",
         "a": "$\\angle BMC = \\angle BMD + \\angle DMC = \\angle BFD + \\angle DEC$ (cyclic $BFDM$, $CDEM$). Now $\\angle BFD = 180^\\circ - \\angle AFD$ and $\\angle DEC = 180^\\circ - \\angle AED$, and in quadrilateral $AFDE$, $\\angle AFD + \\angle AED = 360^\\circ - \\angle A - \\angle EDF$. So $\\angle BMC = \\angle A + \\angle EDF$."}}

# ---------- 2. LTE, odd p
bank['N-lte-odd'] = {
 "subject": "Number theory", "series": "Lifting the exponent (1 of 2)", "title": "Lifting the exponent lemma (odd primes)",
 "statement": "Let $p$ be an odd prime and $a, b$ integers with $p \\mid a - b$ but $p \\nmid a$, $p \\nmid b$. Then for every $n \\ge 1$: $$v_p(a^n - b^n) = v_p(a - b) + v_p(n).$$ If also $n$ is odd and $p \\mid a + b$, then $v_p(a^n + b^n) = v_p(a + b) + v_p(n)$.",
 "proof": "Two steps. (1) If $p \\nmid n$: $\\frac{a^n - b^n}{a - b} = a^{n-1} + a^{n-2}b + \\dots + b^{n-1} \\equiv n a^{n-1} \\not\\equiv 0 \\pmod p$. (2) For $n = p$: the same sum is $\\equiv pa^{p-1} \\pmod{p^2}$ (write $b = a + kp$ and expand), so it has exactly one factor of $p$. Combine by writing $n = p^k m$.",
 "spot": [
  "You need the exact power of a prime in $a^n \\pm b^n$, e.g. $p^k \\mid 2^n - 1$, or $a^n - 1 = p^k$-type equations.",
  "Both sides of an equation can be compared prime by prime ($v_p$ of a factorial vs $v_p$ of a power difference).",
  "Expressions like $(2^n - 1)(2^n - 2)\\cdots$ or $10^k - 1$ (repunits)."],
 "inspire": [
  "Check the hypothesis $p \\mid a - b$ first. If it fails, use the <b>order</b>: $p \\mid a^n - b^n$ iff $d = \\mathrm{ord}_p(a/b)$ divides $n$, then apply LTE to $(a^d)^{n/d} - (b^d)^{n/d}$.",
  "Pair it with Legendre's formula: $v_p(n!) \\approx n/(p-1)$ grows linearly, while $v_p(a^n - b^n)$ only grows like $\\log n$. That mismatch kills equations like 2019 N1 and 2021 N5.",
  "For $p = 2$ the formula changes (see number 2 in this series)."],
 "seen": [
  {"ref": "2017 N4", "how": "$v_p(10^{\\ell\\alpha} - 1) = v_p(10^\\alpha - 1) + v_p(\\ell)$ controls which $m$-tastic numbers exist."},
  {"ref": "2019 N1", "how": "compare $v_3$ (and $v_2$) of $\\prod (2^n - 2^i)$ with $v_3(m!)$ via LTE and Legendre."},
  {"ref": "2021 N5", "how": "$v_p(n!)$ is forced to match $v_p$ of the power sum, then LTE gives a contradiction for large $n$."},
  {"ref": "2022 N4", "how": "$v_q(p^p - p)$ for an odd prime $q \\mid p + 1$."}],
 "try": {"q": "Find the largest $k$ with $7^k \\mid 2^{2058} - 1$.",
         "a": "$\\mathrm{ord}_7(2) = 3$ and $2058 = 3 \\cdot 686$, so $2^{2058} - 1 = 8^{686} - 1$ with $7 \\mid 8 - 1$. LTE: $v_7 = v_7(7) + v_7(686) = 1 + 3 = 4$ (since $686 = 2 \\cdot 7^3$). So $k = 4$."}}

# ---------- 3. Miquel point of a complete quadrilateral
A, B, C, D = P(-2.2, 0.0), P(1.4, 0.0), P(1.9, 2.0), P(-0.9, 2.6)
E, F = meet(A, B, C, D), meet(A, D, B, C)
c1, c2, c3, c4 = circum(E, B, C), circum(E, A, D), circum(F, A, B), circum(F, C, D)
M = other_meet(c1, c4, C); on(M, c2); on(M, c3)
f = Fig()
f.line(A, E, ext=0.08); f.line(D, E, ext=0.12); f.line(A, F, ext=0.08); f.line(B, F, ext=0.12)
for c in (c1, c2, c3, c4): f.circle(c, soft=True)
for p, l, s in ((A, 'A', 'sw'), (B, 'B', 's'), (C, 'C', 'e'), (D, 'D', 'nw'), (E, 'E', 'e'), (F, 'F', 'n')): f.pt(p, l, s)
f.pt(M, 'M', 'ne', accent=True)
svg3 = f.svg(360)
bank['G-miquel-2'] = {
 "subject": "Geometry", "series": "Miquel point (2 of 6)", "title": "Miquel point of a complete quadrilateral",
 "statement": "Four lines in general position form four triangles (leave out one line at a time). The four circumcircles pass through one common point $M$. For a quadrilateral $ABCD$ with $E = AB \\cap CD$ and $F = AD \\cap BC$, the circles are $(EBC)$, $(EAD)$, $(FAB)$, $(FCD)$.",
 "diagram": svg3, "caption": "Lines AB, BC, CD, DA and the four circumcircles of the triangles they make. All four pass through M.",
 "proof": "It's Miquel's theorem (yesterday's) in disguise. In triangle $EAD$ the points $B \\in EA$, $C \\in ED$, $F \\in AD$ give circles $(EBC)$, $(ABF)$, $(DCF)$ through one point. Doing the same in triangle $FAB$ adds the fourth circle.",
 "spot": [
  "Opposite sides of a quadrilateral extended to meet at $E$ and $F$.",
  "Four lines, and circles through triples of their intersection points.",
  "You need two circles through $E$ and $F$ respectively to meet on a third or fourth circle."],
 "inspire": [
  "Name $M$ early, even if the problem doesn't. Many 'show these circles concur' or 'show this point lies on that circle' problems are 'this is the Miquel point'.",
  "$M$ has a family of properties (the rest of this series): it's a spiral-similarity centre, and for cyclic $ABCD$ it lies on $EF$ and is the inverse of $AC \\cap BD$.",
  "The feet of the perpendiculars from $M$ to all four lines are collinear: one Simson line shared by all four triangles."],
 "seen": [
  {"ref": "2018 G4", "how": "$K$ is the Miquel point of four lines, which gives the needed concurrency."},
  {"ref": "2018 G7", "how": "$P$ is the Miquel point of $\\ell_a$, $\\ell_b$, $\\ell_c$ and $O_AO_B$."},
  {"ref": "2020 G6", "how": "$T$ is the Miquel point of $BC$, $BI_A$, $CI_A$, $DEF$, so it lies on the needed circle."},
  {"ref": "2021 G4", "how": "$D$ is the Miquel point of any four of the five lines."},
  {"ref": "2022 G4", "how": "$Z$ is the Miquel point of $AC$, $BC$, $BA$, $DY$, giving two cyclic quadrilaterals."},
  {"ref": "2024 G1", "how": "$T$ is the Miquel point of $BCFE$, lying on $(EFP)$ and $(ABCD)$."}],
 "try": {"q": "Show that the feet of the perpendiculars from $M$ to the four lines $AB$, $BC$, $CD$, $DA$ are collinear.",
         "a": "$M$ lies on the circumcircle of triangle $EBC$ (lines $AB$, $CD$, $BC$), so its feet on those three lines are collinear (Simson line). It also lies on $(FAB)$ (lines $AB$, $BC$, $DA$), so its feet on those three are collinear. The two Simson lines share the feet on $AB$ and $BC$, so they are the same line, and it contains all four feet."}}

# ---------- 4. Cauchy–Schwarz, Engel form
bank['A-cs-engel'] = {
 "subject": "Algebra", "series": "Cauchy–Schwarz (1 of 2)", "title": "Cauchy–Schwarz in Engel form (Titu's lemma)",
 "statement": "For real $x_i$ and positive $y_i$: $$\\frac{x_1^2}{y_1} + \\frac{x_2^2}{y_2} + \\dots + \\frac{x_n^2}{y_n} \\ \\ge\\ \\frac{(x_1 + x_2 + \\dots + x_n)^2}{y_1 + y_2 + \\dots + y_n},$$ with equality iff $x_1/y_1 = x_2/y_2 = \\dots = x_n/y_n$.",
 "proof": "Cauchy–Schwarz on the vectors $(x_i/\\sqrt{y_i})$ and $(\\sqrt{y_i})$: $\\left(\\sum \\frac{x_i^2}{y_i}\\right)\\left(\\sum y_i\\right) \\ge \\left(\\sum x_i\\right)^2$.",
 "spot": [
  "A sum of fractions you need to bound <b>below</b>, especially with a square (or something you can make a square) on top.",
  "Weighted sums of squares like $\\sum c_i x_i^2$ with a constraint on $\\sum x_i$ (write $c_i x_i^2 = x_i^2/(1/c_i)$).",
  "Cyclic sums like $\\sum \\frac{a}{b + c}$."],
 "inspire": [
  "The creative step is <b>multiplying top and bottom</b> to make a square: $\\frac{a}{b+c} = \\frac{a^2}{ab + ac}$. Choose the multiplier so the denominators sum to something you control.",
  "Check the equality case before committing: the ratios $x_i/y_i$ must all be equal at the extremal point. If they can't be, try a different multiplier.",
  "To minimise $\\sum c_i x_i^2$ given $\\sum x_i = n$, the bound is $n^2 / \\sum (1/c_i)$. That's 2024 A2 in one line (when integrality isn't the issue)."],
 "seen": [
  {"ref": "2024 A2", "how": "$(\\sum 2^{-i})(\\sum 2^i x_i^2) \\ge (\\sum x_i)^2$ gives the lower bound on $\\sum 2^i x_i^2$."},
  {"ref": "2023 A3", "how": "$(x_1 + x_2)(1/x_1 + 1/x_2) > 4$ gives $a_2 \\ge 3$, then a step-by-step version."},
  {"ref": "2016 A8", "how": "bounds the partial sums of the weighted fractions."},
  {"ref": "2019 A2", "how": "compares $\\sum u_i^2$ over the positive and negative terms."}],
 "try": {"q": "Prove Nesbitt's inequality: for positive $a, b, c$, $\\frac{a}{b+c} + \\frac{b}{c+a} + \\frac{c}{a+b} \\ge \\frac32$.",
         "a": "$\\sum \\frac{a^2}{ab + ac} \\ge \\frac{(a + b + c)^2}{2(ab + bc + ca)} \\ge \\frac32$, using $(a + b + c)^2 \\ge 3(ab + bc + ca)$."}}

# ---------- 5. x^2 + 1 primes
bank['N-qr-minus1'] = {
 "subject": "Number theory", "series": "Quadratic residues (1 of 3)", "title": "Primes dividing $x^2 + 1$ and $x^2 + y^2$",
 "statement": "For an odd prime $p$, $-1$ is a quadratic residue mod $p$ iff $p \\equiv 1 \\pmod 4$. Consequences: (i) every odd prime factor of $x^2 + 1$ is $\\equiv 1 \\pmod 4$; (ii) if $p \\equiv 3 \\pmod 4$ and $p \\mid x^2 + y^2$, then $p \\mid x$ and $p \\mid y$.",
 "proof": "If $x^2 \\equiv -1$ then $x^4 \\equiv 1$ and $x^2 \\not\\equiv 1$, so $x$ has order exactly 4 mod $p$, and $4 \\mid p - 1$. (Or Euler's criterion: $(-1)^{(p-1)/2}$.) Conversely, for $p \\equiv 1 \\pmod 4$, $x = ((p-1)/2)!$ works by Wilson's theorem. For (ii): if $p \\nmid y$ then $(x y^{-1})^2 \\equiv -1$, which is impossible.",
 "spot": [
  "$n^2 + 1$, $x^2 + y^2$, $x^2 + 4$, or anything that factors into one of these.",
  "A number $\\equiv 3 \\pmod 4$: it must have a prime factor $\\equiv 3 \\pmod 4$. That's the bridge to (i).",
  "Diophantine equations with a square on one side and a cubic or product on the other."],
 "inspire": [
  "Classic combo: rearrange to $y^2 + 1 = (\\text{stuff})$, show one factor of the stuff is $\\equiv 3 \\pmod 4$, take its prime factor $q \\equiv 3 \\pmod 4$, and get a contradiction with (i).",
  "The same idea works for other residues: $-2$ is a QR iff $p \\equiv 1, 3 \\pmod 8$; $-3$ is a QR iff $p \\equiv 1 \\pmod 3$ (that's for $x^2 + x + 1$).",
  "Also gives infinitely many primes $\\equiv 1 \\pmod 4$: look at $(2 \\cdot p_1 \\cdots p_k)^2 + 1$."],
 "seen": [
  {"ref": "2020 N2", "how": "for $p \\equiv -1 \\pmod 4$, $-1$ is a non-residue, so some $x^2 + 1 \\equiv -a$ has no solution and the islands disconnect."},
  {"ref": "2017 N8", "how": "the comment notes the case $p \\equiv 1 \\pmod 4$ is easier, because of exactly this fact."},
  {"ref": "2022 N8", "how": "a related obstruction: $3b^2 - 5a^2 \\not\\equiv 1 \\pmod 4$."}],
 "try": {"q": "Show that $y^2 = x^3 + 7$ has no integer solutions.",
         "a": "If $x$ is even, $y^2 \\equiv 7 \\pmod 8$: impossible. So $x$ is odd and $y^2 + 1 = x^3 + 8 = (x + 2)(x^2 - 2x + 4)$. Now $x^2 - 2x + 4 = (x - 1)^2 + 3 \\equiv 3 \\pmod 4$, so it has a prime factor $q \\equiv 3 \\pmod 4$. Then $q \\mid y^2 + 1$, contradicting (i)."}}

# ---------- 6. Spiral similarity centre
A, B = P(0.0, 0.0), P(2.2, 0.4)
C, D = P(4.2, 2.2), P(3.2, 4.4)
X = meet(A, C, B, D); k1, k2 = circum(X, A, B), circum(X, C, D)
O = other_meet(k1, k2, X)
import cmath
z = lambda p: complex(*p)
assert abs((z(C) - z(O)) / (z(A) - z(O)) - (z(D) - z(O)) / (z(B) - z(O))) < 1e-9
f = Fig()
f.line(A, C, ext=0.05, soft=True); f.line(B, D, ext=0.05, soft=True)
f.circle(k1, soft=True); f.circle(k2, soft=True)
f.seg(A, B, accent=True); f.seg(C, D, accent=True)
f.poly([O, A, B], fill=True); f.poly([O, C, D], fill=True)
for p, l, s in ((A, 'A', 'sw'), (B, 'B', 'se'), (C, 'C', 'e'), (D, 'D', 'n'), (X, 'X', 'e')): f.pt(p, l, s)
f.pt(O, 'O', 'w', accent=True)
svg6 = f.svg(340)
bank['G-spiral-1'] = {
 "subject": "Geometry", "series": "Spiral similarity (1 of 3)", "title": "Where the spiral similarity centre is",
 "statement": "Let $AB$ and $CD$ be segments, and let lines $AC$ and $BD$ meet at $X$. Then the circles $(XAB)$ and $(XCD)$ meet again at the centre $O$ of the spiral similarity that sends $A \\to C$ and $B \\to D$ (so $\\triangle OAB \\sim \\triangle OCD$). The same $O$ is also the centre of the spiral similarity sending $A \\to B$ and $C \\to D$ ($\\triangle OAC \\sim \\triangle OBD$).",
 "diagram": svg6, "caption": "The shaded triangles OAB and OCD are directly similar. O is the second intersection of the two circles through X.",
 "proof": "From the two circles, $\\angle OAX = \\angle OBX$ and $\\angle OCX = \\angle ODX$ (directed), which gives $\\angle OAC = \\angle OBD$ and $\\angle OCA = \\angle ODB$. So $\\triangle OAC \\sim \\triangle OBD$. Then $OA/OB = OC/OD$ and $\\angle AOC = \\angle BOD$, so $\\angle AOB = \\angle COD$ and $\\triangle OAB \\sim \\triangle OCD$.",
 "spot": [
  "Two segments that 'correspond' (two similar triangles sharing a vertex, or a ratio $AB/CD$ that matters).",
  "Two circles through a common point $X$, each with a chord on a line through $X$.",
  "A point that should be fixed as something moves: it's often a spiral centre."],
 "inspire": [
  "To prove a point lies on two circles, show it's the spiral centre of the right segments (and vice versa).",
  "Similar triangles come in pairs: once you have $\\triangle OAB \\sim \\triangle OCD$, you get $\\triangle OAC \\sim \\triangle OBD$ for free.",
  "The Miquel point of $AB$, $CD$, $AD$, $BC$ is exactly this kind of centre (Miquel series, number 3)."],
 "seen": [
  {"ref": "2016 G5", "how": "$D$ is the centre of the spiral similarity mapping $XY$ to $X'Y'$."},
  {"ref": "2019 G6", "how": "the centre mapping $FE \\to BC$ is $(ABC) \\cap (AEF)$."},
  {"ref": "2022 G4", "how": "$Z$ is the centre of the $90^\\circ$ spiral similarity mapping $BC$ to $YX$."},
  {"ref": "2023 G6", "how": "$P$ is the centre taking $CD \\to XA$, so $\\triangle PXC \\sim \\triangle PAD$ too."},
  {"ref": "2024 G1", "how": "$T$ is the centre taking $BE$ to $CF$; since $BE = CF$ it's a rotation."},
  {"ref": "2024 G8", "how": "$A$ is the centre for $ABE \\to ADC$, hence also for the paired segments."}],
 "try": {"q": "In the setup, suppose $AB = CD$. Show that $O$ lies on the perpendicular bisectors of $AC$ and $BD$.",
         "a": "With $AB = CD$ the similarity has ratio 1, so it's a rotation about $O$ taking $A \\to C$ and $B \\to D$. A rotation keeps distances to its centre: $OA = OC$ and $OB = OD$."}}

json.dump(bank, open(BANK, 'w'), ensure_ascii=False, indent=1)
print(len(bank), 'entries')
