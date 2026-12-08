#!/usr/bin/env python3
"""Reference generator for the Cacofone logo. Output: SVG on stdout (or to argv[1])."""
import math, sys

# ---- primitives ----------------------------------------------------------
R, r, p = 206.1, 130.8, 15.7          # outer radius, inner radius, pen
O = (277.2, 222.5)                      # circle centre in the SVG canvas
theta = 26.7                            # tilt, degrees counter-clockwise
D = 7.5                                 # artwork shift right: C's rightmost point touches the square
alpha_o, alpha_i = 37.7, 39.3           # polar angles (deg) of the opening's outer/inner corners
rho_arc, rho_cut, h_arc, h_cut = 27.0, 16.0, 0.675, 0.74   # opening-corner rounding
rho_slot, h_slot = 2.6, 0.55            # slot-corner rounding
delta, w = 5.0, 56.5                    # drop run, rise run
e0, e1, k = 2*p, 0.7*p, 1.25*p          # bend: P0 height, P1 height, horizontal handle step

# ---- derived -------------------------------------------------------------
s = 1.5*p                               # slot half-height (gap = p)
A = r - 1.5*p                           # tall spike height (tip gap = p)
B = 5*A/8                               # side spike height
m = (A + B)/w                           # rise slope
x0 = w + 1.5*delta
t_right = (R - p/2 - D)/math.cos(math.radians(theta))  # right tail end: tip on the square
t_left = (R - p/2 + D)/math.cos(math.radians(theta))   # left tail end: tip on the square

def f(v): 
    t = f"{v:.2f}".rstrip('0').rstrip('.')
    return '0' if t in ('-0','') else t
P = lambda x, y: f"{f(x)} {f(y)}"

# ---- C (frame: origin O, x right, y up; upper half, then mirrored) --------
def pol(rad, deg): return (rad*math.cos(math.radians(deg)), rad*math.sin(math.radians(deg)))
def ang(v): return math.atan2(v[1], v[0])
def unit(v): n = math.hypot(*v); return (v[0]/n, v[1]/n)
Vo, Vi = pol(R, alpha_o), pol(r, alpha_i)
Sso, Ssi = (-math.sqrt(R*R - s*s), s), (-math.sqrt(r*r - s*s), s)
class Line:
    def __init__(S, d): S.d = unit(d)
    def at(S, V, dist, fwd):
        q = 1 if fwd else -1
        return (V[0] + q*dist*S.d[0], V[1] + q*dist*S.d[1]), S.d
class Arc:
    def __init__(S, rad, sgn): S.rad, S.sgn = rad, sgn
    def at(S, V, dist, fwd):
        a = ang(V) + (1 if fwd else -1)*S.sgn*dist/S.rad
        return (S.rad*math.cos(a), S.rad*math.sin(a)), (-S.sgn*math.sin(a), S.sgn*math.cos(a))
dcut = unit((Vi[0]-Vo[0], Vi[1]-Vo[1]))
E = [Line((-1, 0)), Arc(R, -1), Line(dcut), Arc(r, +1)]     # slot edge, outer arc, cut, inner arc
V = [Sso, Vo, Vi, Ssi]
runs = [(rho_slot, rho_slot, h_slot, h_slot), (rho_arc, rho_cut, h_arc, h_cut),
        (rho_cut, rho_arc, h_cut, h_arc), (rho_slot, rho_slot, h_slot, h_slot)]
fil = []
for i in range(4):
    ein, eout = E[i], E[(i+1) % 4]; di, do, hi, ho = runs[i]
    A_, tA = ein.at(V[i], di, False); B_, tB = eout.at(V[i], do, True)
    det = tA[0]*(-tB[1]) - tA[1]*(-tB[0])
    rx, ry = B_[0]-A_[0], B_[1]-A_[1]
    sp = (rx*(-tB[1]) - ry*(-tB[0]))/det
    X = (A_[0] + sp*tA[0], A_[1] + sp*tA[1])
    fil.append((A_, (A_[0]+hi*(X[0]-A_[0]), A_[1]+hi*(X[1]-A_[1])),
                    (B_[0]+ho*(X[0]-B_[0]), B_[1]+ho*(X[1]-B_[1])), B_))
def half(mirror):
    T = (lambda q: (q[0], -q[1])) if mirror else (lambda q: q)
    sw = (lambda a: 1-a) if mirror else (lambda a: a)
    cc = lambda i: "C" + " ".join(P(*T(q)) for q in fil[i][1:])
    return (f"M{P(*T(fil[0][3]))}A{f(R)} {f(R)} 0 0 {sw(0)} {P(*T(fil[1][0]))}{cc(1)}"
            f"L{P(*T(fil[2][0]))}{cc(2)}A{f(r)} {f(r)} 0 0 {sw(1)} {P(*T(fil[3][0]))}{cc(3)}"
            f"L{P(*T(fil[0][0]))}{cc(0)}Z")

# ---- wave (same frame) -----------------------------------------------------
V5 = (x0, -B); dirv = (1, m)
u = (B - e0)/m;  P0 = (V5[0] + u, -e0)
hh = (e0 - e1)/m; P1 = (P0[0] + hh, -e1)
P2 = (P1[0] + k, 0); P3 = (P2[0] + k, 0)
zig = [(-x0, B), (-x0+delta, -B), (-delta/2, A), (delta/2, -A), (x0-delta, B), (x0, -B)]
neg = lambda q: (-q[0], -q[1])
wave = (f"M{f(-t_left)} 0H{f(-P3[0])}C{P(*neg(P2))} {P(*neg(P1))} {P(*neg(P0))}"
        + "".join(f"L{P(*q)}" for q in zig)
        + f"L{P(*P0)}C{P(*P1)} {P(*P2)} {P(*P3)}H{f(t_right)}")

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{f(O[0]-R)} {f(O[1]-R)} {f(2*R)} {f(2*R)}">\n'
       f'<g transform="translate({f(O[0]+D)} {f(O[1])}) rotate({f(-theta)}) scale(1 -1)">\n'
       f'<path fill="#b4532a" d="{half(False)}{half(True)}"/>\n'
       f'<path fill="none" stroke="#b4532a" stroke-width="{f(p)}" stroke-linecap="round" stroke-linejoin="round" d="{wave}"/>\n'
       f'</g>\n</svg>\n')
if __name__ == '__main__':
    out = open(sys.argv[1], 'w') if len(sys.argv) > 1 else sys.stdout
    out.write(svg)
    if len(sys.argv) > 2:
        print(dict(A=A, B=B, m=m, x0=x0, s=s, t_left=t_left, t_right=t_right, P0=P0, P1=P1, P2=P2, P3=P3, Vo=Vo, Vi=Vi, Sso=Sso, Ssi=Ssi), file=sys.stderr)
