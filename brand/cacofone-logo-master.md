# Cacofone logo: construction

A thick **C** (ring with a parallel slot on its left and an opening on its right) crossed by a stroked three-spike **wave**, the whole mark tilted 26.7° counter-clockwise like a ringed planet. Every dimension derives from the few primitives in §1. `cacofone-logo-gen.py` implements this document and reproduces the SVG in §8 byte for byte.

Colour `#b4532a`, background transparent. Units are SVG user units.

## 1. Primitives

| symbol | value | meaning |
|---|---|---|
| R | 206.1 | outer circle radius |
| r | 130.8 | inner circle radius (r/R = 0.6347) |
| p | 15.7 | wave pen = stroke width (p/R = 0.0762) |
| θ | 26.7° | tilt, counter-clockwise |
| O | (277.2, 222.5) | centre of the logo square |
| D | 7.5 | shift of the artwork to the right of O |
| α_o, α_i | 37.7°, 39.3° | polar angles of the opening's outer and inner corners |

The logo square has side 2R = 412.2, centred on O, upright (not tilted): `viewBox="71.1 16.4 412.2 412.2"`.

## 2. Derived rules

One unit of spacing, **the pen p, is used for every gap**:

| symbol | formula | value | role |
|---|---|---|---|
| s | 1.5p | 23.55 | slot half-height. The wave (half-width p/2) sits in the slot with a clear gap s − p/2 = **p** on each side. |
| A | r − 1.5p | 107.25 | height of the centre spike. Its round tip reaches A + p/2 = r − p, so the gap to the inner circle is **p**. |
| B | 5A/8 | 67.03125 | height of the two side spikes (62.5 % of A) |
| δ | 5 | | horizontal run of each steep stroke |
| w | 56.5 | | horizontal run of each long stroke |
| x0 | w + 1.5δ | 64 | half-width of the zigzag |
| m | (A + B)/w | 3.0846 | slope of the long strokes |
| t_L | (R − p/2 + D)/cos θ | 230.31 | left tail end distance from the origin |
| t_R | (R − p/2 − D)/cos θ | 213.52 | right tail end distance from the origin |

## 3. Frame and transform

Construct everything in a **local frame**: origin = centre of the circles, x to the right, y up. The mark is placed on the canvas with

`transform="translate(O.x + D, O.y) rotate(−θ) scale(1 −1)"` = `translate(284.7 222.5) rotate(-26.7) scale(1 -1)`

`scale(1 −1)` flips y so the frame is y-up; `rotate(−θ)` in SVG's y-down canvas turns the drawing counter-clockwise by θ. The circles are centred on (O.x + D, O.y), D to the right of the square's centre. D is chosen so the C's rightmost point lands on the square's right side (§7).

## 4. The C

The C is the ring between the circles |P| = R and |P| = r, with two cuts:

- **Slot** on the left: the band |y| < s, x < 0 is removed. Its edges are the horizontal lines y = ±s, parallel, spacing 2s = 3p.
- **Opening** on the right: the wedge is closed by a straight cut from the outer corner Vo = R(cos α_o, sin α_o) = (163.07, 126.04) to the inner corner Vi = r(cos α_i, sin α_i) = (101.22, 82.85) (upper half; the lower half mirrors y → −y). The cut is not radial: the polar angles differ by 1.6° (37.7° vs 39.3°), which leans the terminal slightly.

The C is mirror-symmetric about y = 0 (the slot axis, which becomes the tilted axis of the mark).

Slot corner points (upper half): Sso = (−√(R² − s²), s) = (−204.75, 23.55) on the outer circle, Ssi = (−√(r² − s²), s) = (−128.66, 23.55) on the inner circle.

**Outline, upper half**, clockwise: Sso → outer arc (radius R) → Vo → cut → Vi → inner arc (radius r) → Ssi → slot edge → Sso. The lower half is the mirror image, with arc sweep flags flipped. Circles stay exact: arcs are true SVG `A` arcs of radius R and r.

## 5. C corner curves

Each of the four corners of a half (Sso, Vo, Vi, Ssi) is rounded by one cubic Bézier that is tangent to both edges (G1), so it blends into the arcs and lines without a kink.

For a corner V between an incoming edge and an outgoing edge, with unit tangents tA (incoming) and tB (outgoing):

1. Points A = point on the incoming edge a distance ρ_in **before** V; B = point on the outgoing edge a distance ρ_out **after** V (distance measured along the edge: arc length on circles).
2. X = intersection of the tangent line at A (direction tA) with the tangent line at B (direction tB).
3. Cubic from A to B with control points A + h_in(X − A) and B + h_out(X − B).

h is the handle fraction: h = 0.5523 approximates a circular fillet for a right angle; the larger values below give a slightly fuller, "squircle" curve.

| corner | ρ_in | ρ_out | h_in | h_out |
|---|---|---|---|---|
| slot–outer (Sso), slot–inner (Ssi) | 2.6 | 2.6 | 0.55 | 0.55 |
| Vo (outer arc → cut) | 27 | 16 | 0.675 | 0.74 |
| Vi (cut → inner arc) | 16 | 27 | 0.74 | 0.675 |

The opening's corners carry the large radius on the arc side (27) and the small one on the cut side (16 ≈ p), so the terminal reads as one softly rounded end. The slot corners are nearly sharp (2.6) so the slot stays crisp.

## 6. The wave

One open path, stroked with pen p, round caps and round joins, **point-symmetric about the origin**: (x, y) → (−x, −y) maps the path onto itself.

### 6.1 Zigzag

Vertices: V0 (−64, B), V1 (−59, −B), V2 (−2.5, A), V3 (2.5, −A), V4 (59, B), V5 (64, −B).

Strokes alternate between steep drops (run δ = 5, V0→V1, V2→V3, V4→V5, falling 2B or 2A) and long rises (run w = 56.5: V1→V2, V3→V4 rising to a spike, slope m). Spike heights are B, A, B (side, centre, side).

**As a function.** For |x| ≤ 64 the zigzag is

y = a·x + k1·(|x + 59| − |x − 59|) − k2·(|x + 2.5| − |x − 2.5|)

with a = −2B/δ = −26.8125, k1 = (m − a)/2 = 14.9486, k2 = (m + 2A/δ)/2 = 22.9923. It passes exactly through all six vertices (y(−64) = B, y(−59) = −B, y(−2.5) = A, y(2.5) = −A, y(59) = B, y(64) = −B). Outside |x| ≤ 64 the wave is the end bends and tails of §6.2.

### 6.2 Ends

Each end leaves the zigzag, bends smoothly, and runs flat on the axis y = 0.

Right end: from V5 the stroke continues up the long-stroke slope m to
P0 = V5 + u·(1, m), u = (B − 2p)/m → P0 = (75.55, −2p) = (75.55, −31.4).
Then one cubic Bézier P0, P1, P2, P3 with
P1 = (P0.x + (2p − 0.7p)/m, −0.7p) = (82.17, −10.99),
P2 = (P1.x + 1.25p, 0) = (101.79, 0),
P3 = (P2.x + 1.25p, 0) = (121.42, 0).
The curve starts along slope m (tangent-continuous with the long stroke, since P0→P1 has slope m) and arrives horizontal (P2→P3 is horizontal), so it merges with the tail without a corner. Then a straight line to (t_R, 0).

Left end: the point reflection of the right end. The curve is mirrored through O and the straight tail runs from (−121.42, 0) to (−t_L, 0).

Path (local frame):
`M-t_L 0 H-121.42 C(−P2)(−P1)(−P0) L V0 … V5 L P0 C P1 P2 P3 H t_R`

### 6.3 Tail lengths

Left tail from P3: t_L − 121.42 = 108.89. Right tail from P3: t_R − 121.42 = 92.10. Their difference comes from the alignment rules in §7.

## 7. Alignment and tilt

**Tilt.** θ = 26.7° counter-clockwise. The long strokes have direction atan(m) = 72.0° in the local frame, i.e. 98.7° on screen (8.7° from vertical); the steep drops lean by atan(δ/2B) ≈ 2° more.

**Constraints that fix D, t_L, t_R** (all in screen coordinates relative to the square):

1. Circle top and bottom are tangent to the square's top and bottom (the circle's vertical extent 2R equals the square).
2. The C's rightmost point (the lower terminal's outer corner after tilt) lies on the square's right side. The C extends to x = 404.7 of 412.2 when centred, so D = 412.2 − 404.7 = 7.5.
3. The left wave tip's round cap touches the square's left side: the tail end sits p/2 inside, at screen x = −(R − p/2) from O, so t_L cos θ − D = R − p/2 ⇒ t_L = (R − p/2 + D)/cos θ.
4. The right wave tip's round cap touches the square's right side: t_R cos θ + D = R − p/2 ⇒ t_R = (R − p/2 − D)/cos θ.

## 8. SVG

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="71.1 16.4 412.2 412.2">
<g transform="translate(284.7 222.5) rotate(-26.7) scale(1 -1)">
<path fill="#b4532a" d="M-204.44 26.13A206.1 206.1 0 0 0 145.21 146.26C158.26 133.3 160.75 124.41 149.95 116.88L114.34 92.01C106.38 86.45 96.6 90.13 82.09 101.83A130.8 130.8 0 0 1 -128.17 26.1C-128.45 24.7 -129.85 23.55 -131.26 23.55L-202.15 23.55C-203.59 23.55 -204.62 24.71 -204.44 26.13ZM-204.44 -26.13A206.1 206.1 0 0 1 145.21 -146.26C158.26 -133.3 160.75 -124.41 149.95 -116.88L114.34 -92.01C106.38 -86.45 96.6 -90.13 82.09 -101.83A130.8 130.8 0 0 0 -128.17 -26.1C-128.45 -24.7 -129.85 -23.55 -131.26 -23.55L-202.15 -23.55C-203.59 -23.55 -204.62 -24.71 -204.44 -26.13Z"/>
<path fill="none" stroke="#b4532a" stroke-width="15.7" stroke-linecap="round" stroke-linejoin="round" d="M-230.31 0H-121.42C-101.79 0 -82.17 10.99 -75.55 31.4L-64 67.03L-59 -67.03L-2.5 107.25L2.5 -107.25L59 67.03L64 -67.03L75.55 -31.4C82.17 -10.99 101.79 0 121.42 0H213.52"/>
</g>
</svg>
```

## 9. Rebuild checklist

1. Place primitives (§1), derive (§2).
2. Draw the C halves with exact arcs and the four cubic fillets (§4, §5); mirror for the lower half.
3. Draw the wave centreline (§6) with stroke p, round caps and joins.
4. Wrap in the transform of §3; set the viewBox to the square (§1).
5. Check: gap between wave and slot edge = p; centre-spike tip to inner circle = p; wave tips and C touch the square sides.
