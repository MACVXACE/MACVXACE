#!/usr/bin/env python3
"""Generate the profile README header plates.

    python3 assets/generate_hero.py            # writes assets/hero-dark.svg and assets/hero-light.svg
    python3 assets/generate_hero.py OUT_DIR    # writes into OUT_DIR

Plate I - Signal / Structure / Proof. A 1200 x 300 plate in three panels:

  I   a multi-harmonic wave and its noisy raw trace; a cursor tracks the wave's minimum
  II  an octahedral complex inside an icosahedral shell, in 3-D perspective
  III a small finite-state machine with one packet tracing its accepted cycle

Every coordinate is computed here; nothing is hand-placed. Standard library only.
Motion: CSS @keyframes for panels I and III, SMIL <animate> for the 3-D rotation in
panel II (a perspective projection cannot be written as a CSS transform). Loop
periods are the primes 11 s, 17 s and 13 s. Under prefers-reduced-motion every
animation stops and the plate shows one fixed composed frame.
"""

import math
import os
import random
import sys

W, H = 1200, 300
FONT = 'ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono","DejaVu Sans Mono",monospace'

THEMES = {
    "dark": dict(bg="#0d1117", rule="#21262d", ink="#e6edf3", ink2="#8b949e",
                 ghost="rgba(230,237,243,0.05)", tick="rgba(230,237,243,0.22)",
                 blue="#79c0ff", red="#e06c53"),
    "light": dict(bg="#ffffff", rule="#d0d7de", ink="#1f2328", ink2="#57606a",
                  ghost="rgba(31,35,40,0.06)", tick="rgba(31,35,40,0.26)",
                  blue="#0969da", red="#cf3a28"),
}

# Plate grid -----------------------------------------------------------------
PANELS = [(40, 390), (425, 775), (810, 1160)]
DIVIDERS = [407.5, 792.5]
TOP_TEXT_Y = 33
HEAD_RULE_Y = 44.5
CONTENT_TOP, CONTENT_BOT = 56, 232
DATUM_Y = 240.5
CAPTION_Y = 262
P1, P2, P3 = 11, 17, 13          # loop periods, seconds (primes)


def f(v):
    """Compact number formatting: at most 2 decimals, no trailing zeros."""
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def g(v):
    """One decimal, for dense path data."""
    s = f"{v:.1f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def pct(p):
    return f"{p * 100:.3f}".rstrip("0").rstrip(".") + "%"


# ---------------------------------------------------------------------------
# Plate furniture: frame, ticks, marginalia, dividers, datum, captions
# ---------------------------------------------------------------------------
def furniture():
    out = []
    out.append(f'<rect class="bg" width="{W}" height="{H}"/>')
    out.append('<rect class="plate" x="10.5" y="10.5" width="1179" height="279"/>')
    # millimetre-style scale along the top and bottom edges, inside the plate rule
    d = []
    for i, x in enumerate(range(40, 1161, 8)):
        L = 5 if i % 5 == 0 else 2.5
        d.append(f"M{x}.5 10.5v{f(L)}M{x}.5 289.5v-{f(L)}")
    out.append(f'<path class="tick" d="{"".join(d)}"/>')
    # registration crosses in the four corners of the plate
    d = []
    for cx, cy in ((22, 22), (1178, 22), (22, 278), (1178, 278)):
        d.append(f"M{cx - 4}.5 {cy}.5h8M{cx}.5 {cy - 4}.5v8")
    out.append(f'<path class="tick" d="{"".join(d)}"/>')
    # marginalia
    out.append(f'<text class="mg" x="40" y="{TOP_TEXT_Y}">PLATE 01 // EMPIRICAL VERIFICATION</text>')
    out.append(f'<text class="mg" x="600" y="{TOP_TEXT_Y}" text-anchor="middle">SIGNALS · STRUCTURES · COMPILERS</text>')
    out.append(f'<text class="mg mgk" x="1160" y="{TOP_TEXT_Y}" text-anchor="end">MACVXACE</text>')
    out.append(f'<path class="hair" d="M40 {HEAD_RULE_Y}H1160"/>')
    # panel dividers and the continuous datum
    out.append('<path class="hair" d="' + "".join(f"M{x} 52V272" for x in DIVIDERS) + '"/>')
    out.append(f'<path class="datum" d="M40 {DATUM_Y}H1160"/>')
    # datum end ticks and panel boundary ticks
    d = []
    for a, b in PANELS:
        d.append(f"M{a}.5 {DATUM_Y - 3}v6M{b - 1}.5 {DATUM_Y - 3}v6")
    out.append(f'<path class="tick" d="{"".join(d)}"/>')
    caps = [("01 / SIGNAL &amp; PHASE", "PHASELOCK · BDN-04"),
            ("02 / STRUCTURAL PARITY", "ATOMPARITY"),
            ("03 / FORMAL VERIFICATION", "GRAMMARDIFF · VERDICTLINT")]
    for (a, b), (cap, tag) in zip(PANELS, caps):
        out.append(f'<text class="cap" x="{a}" y="{CAPTION_Y}">{cap}</text>')
        out.append(f'<text class="tag" x="{b}" y="{CAPTION_Y}" text-anchor="end">{tag}</text>')
    return "\n".join(out)


# ---------------------------------------------------------------------------
# Panel I: signal and phase
# ---------------------------------------------------------------------------
LAM = 140.0                       # wavelength, px
YC = 145.0
AMP = 40.0
DRIFT = 14.0                      # phase breathing, +/- px


def wave(theta):
    return math.sin(theta) + 0.34 * math.sin(2 * theta + 0.62) + 0.11 * math.sin(3 * theta + 1.9)


def dwave(theta):
    return math.cos(theta) + 0.68 * math.cos(2 * theta + 0.62) + 0.33 * math.cos(3 * theta + 1.9)


def panel1():
    x0, x1 = PANELS[0]
    # normalise amplitude and locate the minimum on one period
    ths = [i * 2 * math.pi / 20000 for i in range(20000)]
    vals = [wave(t) for t in ths]
    peak = max(abs(v) for v in vals)
    k = AMP / peak
    tmin = ths[vals.index(min(vals))]
    # refine with Newton on the derivative
    for _ in range(30):
        h = 1e-6
        d2 = (dwave(tmin + h) - dwave(tmin - h)) / (2 * h)
        tmin -= dwave(tmin) / d2
    # place the minimum at the panel centre
    xt = (x0 + x1) / 2
    phase = tmin - 2 * math.pi * xt / LAM        # theta(x) = 2 pi x / LAM + phase
    yt = YC - k * wave(tmin)

    def th(x):
        return 2 * math.pi * x / LAM + phase

    # smooth curve: cubic Hermite segments from the analytic derivative
    xs = x0 - DRIFT - 8
    xe = x1 + DRIFT + 8
    step = 7.0
    n = int(math.ceil((xe - xs) / step))
    pts = [xs + i * (xe - xs) / n for i in range(n + 1)]
    hstep = (xe - xs) / n
    dpath = [f"M{g(pts[0])} {g(YC - k * wave(th(pts[0])))}"]
    for a, b in zip(pts, pts[1:]):
        ya, yb = YC - k * wave(th(a)), YC - k * wave(th(b))
        sa = -k * dwave(th(a)) * 2 * math.pi / LAM
        sb = -k * dwave(th(b)) * 2 * math.pi / LAM
        c1 = (a + hstep / 3, ya + sa * hstep / 3)
        c2 = (b - hstep / 3, yb - sb * hstep / 3)
        dpath.append(f"C{g(c1[0])} {g(c1[1])} {g(c2[0])} {g(c2[1])} {g(b)} {g(yb)}")
    clean = "".join(dpath)

    # raw traces: the same wave plus band interference and seeded noise (two realisations)
    def raw(seed):
        rnd = random.Random(seed)
        comps = [(kk, 1.0 / kk ** 0.55 * rnd.uniform(0.6, 1.0), rnd.uniform(0, 2 * math.pi))
                 for kk in range(5, 29)]
        norm = sum(c[1] for c in comps)
        pts = []
        x = xs
        while x <= xe + 1e-9:
            v = wave(th(x)) * k
            ii = sum(a * math.sin(kk * 2 * math.pi * x / LAM + p) for kk, a, p in comps) / norm
            v += 12.5 * ii + 3.4 * math.sin(2 * math.pi * x / 9.3 + seed)
            pts.append((x, YC - v))
            x += 2.2
        return "M" + " ".join(f"{g(px)} {g(py)}" for px, py in pts)

    rawA, rawB = raw(7), raw(19)

    out = ['<g id="p1">']
    out.append(f'<clipPath id="c1"><rect x="{x0}" y="{CONTENT_TOP}" width="{x1 - x0}" height="{CONTENT_BOT - CONTENT_TOP}"/></clipPath>')
    # ghost graticule
    d = [f"M{x0 + i * 35} {CONTENT_TOP + 4}V{CONTENT_BOT - 4}" for i in range(1, 10)]
    d += [f"M{x0} {f(YC + o)}H{x1}" for o in (-56, 56)]
    out.append(f'<path class="ghost" d="{"".join(d)}"/>')
    out.append(f'<path class="g2" d="M{x0} {f(YC)}H{x1}"/>')
    out.append('<g clip-path="url(#c1)"><g class="drift">')
    out.append(f'<path class="raw rawA" d="{rawA}"/>')
    out.append(f'<path class="raw rawB" d="{rawB}"/>')
    out.append(f'<path class="sig" d="{clean}"/>')
    # trough cursor: hairline, crosshair ticks, vermilion point
    out.append(f'<path class="cur" d="M{f(xt)} {CONTENT_TOP + 6}V{CONTENT_BOT - 6}"/>')
    out.append(f'<path class="xh" d="M{f(xt - 9)} {f(yt)}h5M{f(xt + 4)} {f(yt)}h5M{f(xt)} {f(yt + 4)}v5"/>')
    out.append(f'<circle class="pt" cx="{f(xt)}" cy="{f(yt)}" r="2.5"/>')
    out.append('</g></g>')
    out.append('</g>')
    return "\n".join(out), dict(xt=xt, yt=yt)


# ---------------------------------------------------------------------------
# Panel II: octahedral complex in an icosahedral shell, true perspective
# ---------------------------------------------------------------------------
C2 = (600.0, 146.0)
R_OUT = 76.0
R_IN = 44.0
TILT = math.radians(-21.0)        # tip the vertical axis toward the viewer
CAM = 520.0                        # camera distance
FRAMES = 10                        # keyframes per loop for each body
OUT_SWEEP = 72.0                   # icosahedron 5-fold symmetry: seamless after 72 deg
IN_SWEEP = -90.0                   # octahedron 4-fold symmetry: seamless after 90 deg
OUT_START, IN_START = 9.0, 21.0


def icosa(R):
    v = [(0.0, R, 0.0)]
    yr, rr = R / math.sqrt(5), 2 * R / math.sqrt(5)
    for i in range(5):
        a = math.radians(72 * i)
        v.append((rr * math.cos(a), yr, rr * math.sin(a)))
    for i in range(5):
        a = math.radians(72 * i + 36)
        v.append((rr * math.cos(a), -yr, rr * math.sin(a)))
    v.append((0.0, -R, 0.0))
    e = []
    for i in range(5):
        u, un = 1 + i, 1 + (i + 1) % 5
        lo, lon = 6 + i, 6 + (i + 1) % 5
        e += [(0, u), (u, un), (u, lo), (un, lo), (lo, lon), (lo, 11)]
    return v, e


def octa(r):
    v = [(0.0, r, 0.0), (r, 0.0, 0.0), (0.0, 0.0, r), (-r, 0.0, 0.0), (0.0, 0.0, -r), (0.0, -r, 0.0)]
    e = [(0, i) for i in range(1, 5)] + [(5, i) for i in range(1, 5)] + [(i, 1 + i % 4) for i in range(1, 5)]
    return v, e


def project(p, yaw_deg):
    x, y, z = p
    a = math.radians(yaw_deg)
    x, z = x * math.cos(a) + z * math.sin(a), -x * math.sin(a) + z * math.cos(a)
    y, z = y * math.cos(TILT) - z * math.sin(TILT), y * math.sin(TILT) + z * math.cos(TILT)
    s = CAM / (CAM - z)
    return C2[0] + x * s, C2[1] - y * s, z


def depth_op(z, R, lo, hi):
    t = (z + R) / (2 * R)
    t = max(0.0, min(1.0, t))
    return lo + (hi - lo) * t


def yaws(start, sweep):
    return [start + sweep * i / FRAMES for i in range(FRAMES + 1)]


def smil(attr, values, dur):
    return (f'<animate attributeName="{attr}" dur="{dur}s" repeatCount="indefinite" '
            f'values="{";".join(values)}"/>')


def panel2(static_frac=0.35):
    vo, eo = icosa(R_OUT)
    vi, ei = octa(R_IN)
    yo, yi = yaws(OUT_START, OUT_SWEEP), yaws(IN_START, IN_SWEEP)
    so = OUT_START + OUT_SWEEP * static_frac
    si = IN_START + IN_SWEEP * static_frac

    def edge_items(verts, edges, yawlist, R, lo, hi):
        items = []
        for a, b in edges:
            ds, ops, zs = [], [], []
            for yw in yawlist:
                pa, pb = project(verts[a], yw), project(verts[b], yw)
                ds.append(f"M{g(pa[0])} {g(pa[1])} {g(pb[0])} {g(pb[1])}")
                z = (pa[2] + pb[2]) / 2
                zs.append(z)
                ops.append(f(depth_op(z, R, lo, hi)))
            items.append((sum(zs) / len(zs), a, b, ds, ops))
        items.sort(key=lambda t: t[0])        # painter's order: far first
        return items

    def static_edge(verts, a, b, yw, R, lo, hi):
        pa, pb = project(verts[a], yw), project(verts[b], yw)
        z = (pa[2] + pb[2]) / 2
        return f"M{g(pa[0])} {g(pa[1])} {g(pb[0])} {g(pb[1])}", f(depth_op(z, R, lo, hi))

    anim, stat = [], []
    # ghost equatorial orbit, the projected circle the shell turns inside
    orb = []
    for i in range(0, 361, 4):
        p = project((1.24 * R_OUT * math.cos(math.radians(i)), 0, 1.24 * R_OUT * math.sin(math.radians(i))), 0)
        orb.append(f"{g(p[0])} {g(p[1])}")
    ghost = f'<path class="orbit" d="M{" ".join(orb)}Z"/>'
    axis_top = project((0, R_OUT * 1.12, 0), 0)
    axis_bot = project((0, -R_OUT * 1.12, 0), 0)
    ghost += f'<path class="axis" d="M{g(axis_top[0])} {g(axis_top[1])}L{g(axis_bot[0])} {g(axis_bot[1])}"/>'

    # outer shell
    for _, a, b, ds, ops in edge_items(vo, eo, yo, R_OUT, 0.16, 0.9):
        anim.append(f'<path class="sh" d="{ds[0]}">{smil("d", ds, P2)}{smil("stroke-opacity", ops, P2)}</path>')
        sd, so_ = static_edge(vo, a, b, so, R_OUT, 0.16, 0.9)
        stat.append(f'<path class="sh" d="{sd}" stroke-opacity="{so_}"/>')
    for i, v in enumerate(vo):
        cx, cy, ops = [], [], []
        for yw in yo:
            p = project(v, yw)
            cx.append(g(p[0])); cy.append(g(p[1])); ops.append(f(depth_op(p[2], R_OUT, 0.2, 0.95)))
        p0 = project(v, yo[0])
        anim.append(f'<circle class="sv" cx="{cx[0]}" cy="{cy[0]}" r="1.3">'
                    f'{smil("cx", cx, P2)}{smil("cy", cy, P2)}{smil("fill-opacity", ops, P2)}</circle>')
        ps = project(v, so)
        stat.append(f'<circle class="sv" cx="{g(ps[0])}" cy="{g(ps[1])}" r="1.3" fill-opacity="{f(depth_op(ps[2], R_OUT, 0.2, 0.95))}"/>')

    # inner coordination polyhedron (faint) and bonds (central atom to ligands)
    for _, a, b, ds, ops in edge_items(vi, ei, yi, R_IN, 0.12, 0.5):
        anim.append(f'<path class="co" d="{ds[0]}">{smil("d", ds, P2)}{smil("stroke-opacity", ops, P2)}</path>')
        sd, so_ = static_edge(vi, a, b, si, R_IN, 0.12, 0.5)
        stat.append(f'<path class="co" d="{sd}" stroke-opacity="{so_}"/>')
    centre = (0.0, 0.0, 0.0)
    vc = vi + [centre]
    bonds = [(6, i) for i in range(1, 6)]                     # ligand 0 (apex) is the audited one
    for n, (_, a, b, ds, ops) in enumerate(edge_items(vc, bonds, yi, R_IN, 0.35, 1.0)):
        delay = -P2 / 2 if b == 5 else 0      # axial and equatorial bonds pulse in counter-phase; equatorial bonds share one phase so the 90-degree hand-off is seamless
        anim.append(f'<path class="bd" style="animation-delay:{f(delay)}s" d="{ds[0]}">'
                    f'{smil("d", ds, P2)}{smil("stroke-opacity", ops, P2)}</path>')
        sd, so_ = static_edge(vc, a, b, si, R_IN, 0.35, 1.0)
        stat.append(f'<path class="bd" d="{sd}" stroke-opacity="{so_}"/>')
    for i in range(1, 6):
        cx, cy, ops = [], [], []
        for yw in yi:
            p = project(vi[i], yw)
            cx.append(g(p[0])); cy.append(g(p[1])); ops.append(f(depth_op(p[2], R_IN, 0.35, 1.0)))
        anim.append(f'<circle class="lg" cx="{cx[0]}" cy="{cy[0]}" r="2.1">'
                    f'{smil("cx", cx, P2)}{smil("cy", cy, P2)}{smil("fill-opacity", ops, P2)}</circle>')
        ps = project(vi[i], si)
        stat.append(f'<circle class="lg" cx="{g(ps[0])}" cy="{g(ps[1])}" r="2.1" fill-opacity="{f(depth_op(ps[2], R_IN, 0.35, 1.0))}"/>')

    # fixed elements: central atom, the audited apex ligand (on the rotation axis)
    c = project(centre, 0)
    apex = project(vi[0], 0)
    fixed = []
    fixed.append(f'<path class="miss" d="M{g(c[0])} {g(c[1] - 4)}L{g(apex[0])} {g(apex[1] + 4.5)}"/>')
    fixed.append(f'<circle class="atom" cx="{g(c[0])}" cy="{g(c[1])}" r="3.4"/>')
    for n in range(2):
        fixed.append(f'<circle class="ring r{n}" cx="{g(apex[0])}" cy="{g(apex[1])}" r="4"/>')
    fixed.append(f'<circle class="vac" cx="{g(apex[0])}" cy="{g(apex[1])}" r="3.2"/>')

    out = ['<g id="p2">', ghost,
           '<g class="breathe">',
           '<g class="anim3d">' + "\n".join(anim) + '</g>',
           '<g class="static3d">' + "\n".join(stat) + '</g>',
           '</g>',
           "\n".join(fixed), '</g>']
    return "\n".join(out), dict(apex=apex)


# ---------------------------------------------------------------------------
# Panel III: deterministic automaton
# ---------------------------------------------------------------------------
NR = 9.5          # node radius
ACC_R = 13.0      # accepting outer ring
NODES = {
    "q0": (852.0, 150.0), "q1": (925.0, 108.0), "q2": (925.0, 192.0),
    "q3": (1005.0, 108.0), "q4": (1005.0, 192.0), "q5": (1085.0, 150.0),
    "q6": (1134.0, 205.0),
}


class Seg:
    """A straight segment or a circular arc between two points (bulge = sagitta, signed)."""

    def __init__(self, p, q, bulge=0.0):
        self.p, self.q, self.b = p, q, bulge
        if abs(bulge) > 1e-9:
            c = math.dist(p, q)
            self.R = (c * c / 4 + bulge * bulge) / (2 * abs(bulge))
            mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
            nx, ny = -(q[1] - p[1]) / c, (q[0] - p[0]) / c       # left normal (screen coords)
            off = self.R - abs(bulge)
            sgn = 1 if bulge > 0 else -1
            # bulge > 0 bows toward the left normal; the centre lies on the other side
            self.c = (mx - sgn * nx * off, my - sgn * ny * off)
            self.a0 = math.atan2(p[1] - self.c[1], p[0] - self.c[0])
            a1 = math.atan2(q[1] - self.c[1], q[0] - self.c[0])
            # choose the sweep that passes through the bulge point
            bx, by = mx + sgn * nx * abs(bulge), my + sgn * ny * abs(bulge)
            ab = math.atan2(by - self.c[1], bx - self.c[0])
            d1 = (a1 - self.a0) % (2 * math.pi)
            db = (ab - self.a0) % (2 * math.pi)
            self.da = d1 if db < d1 else d1 - 2 * math.pi
            self.length = self.R * abs(self.da)
        else:
            self.length = math.dist(p, q)

    def at(self, t):
        if abs(self.b) > 1e-9:
            a = self.a0 + self.da * t
            return (self.c[0] + self.R * math.cos(a), self.c[1] + self.R * math.sin(a))
        return (self.p[0] + (self.q[0] - self.p[0]) * t, self.p[1] + (self.q[1] - self.p[1]) * t)

    def tangent(self, t):
        if abs(self.b) > 1e-9:
            a = self.a0 + self.da * t
            s = 1 if self.da > 0 else -1
            return (-math.sin(a) * s, math.cos(a) * s)
        L = self.length
        return ((self.q[0] - self.p[0]) / L, (self.q[1] - self.p[1]) / L)

    def t_at_dist(self, centre, rad, from_end):
        """Parameter where the segment leaves (or enters) a circle of radius rad."""
        lo, hi = (0.0, 1.0)
        inside = lambda t: math.dist(self.at(t), centre) < rad
        if from_end:
            lo, hi = 0.0, 1.0
            for _ in range(60):
                m = (lo + hi) / 2
                if inside(m):
                    hi = m
                else:
                    lo = m
            return lo
        for _ in range(60):
            m = (lo + hi) / 2
            if inside(m):
                lo = m
            else:
                hi = m
        return hi

    def svg_from(self, t0, t1, move=True):
        a, b = self.at(t0), self.at(t1)
        head = f"M{g(a[0])} {g(a[1])}" if move else ""
        if abs(self.b) > 1e-9:
            large = 1 if abs(self.da * (t1 - t0)) > math.pi else 0
            sweep = 1 if self.da > 0 else 0
            return head + f"A{f(self.R)} {f(self.R)} 0 {large} {sweep} {g(b[0])} {g(b[1])}"
        return head + f"L{g(b[0])} {g(b[1])}"


def arrow(tip, tan, size=5.0, half=0.46):
    tx, ty = tan
    pts = []
    for s in (1, -1):
        c, sn = math.cos(s * half), math.sin(s * half)
        bx, by = -(tx * c - ty * sn), -(tx * sn + ty * c)
        pts.append((tip[0] + bx * size, tip[1] + by * size))
    return f"M{g(pts[0][0])} {g(pts[0][1])}L{g(tip[0])} {g(tip[1])}L{g(pts[1][0])} {g(pts[1][1])}"


def panel3(static_frac=None):
    N = NODES
    rad = lambda n: (ACC_R if n == "q5" else NR) + 2.2
    edges = {
        ("q0", "q1"): 9.0, ("q0", "q2"): -9.0, ("q1", "q3"): 0.0, ("q2", "q4"): 0.0,
        ("q3", "q5"): 9.0, ("q4", "q5"): -9.0, ("q1", "q4"): 0.0, ("q4", "q6"): -5.0,
    }
    accepted = {("q0", "q1"), ("q1", "q3"), ("q3", "q5")}
    out = ['<g id="p3">']
    # ghost dot grid
    out.append('<pattern id="dg" width="20" height="20" patternUnits="userSpaceOnUse" x="820" y="58">'
               '<circle class="dot" cx="10" cy="10" r=".55"/></pattern>')
    out.append('<rect fill="url(#dg)" x="820" y="58" width="340" height="174"/>')

    segs, flash = {}, None
    for (a, b), bulge in edges.items():
        s = Seg(N[a], N[b], bulge)
        segs[(a, b)] = s
        t0 = s.t_at_dist(N[a], rad(a), from_end=False)
        t1 = s.t_at_dist(N[b], rad(b), from_end=True)
        cls = "acc" if (a, b) in accepted else "tr"
        path = s.svg_from(t0, t1) + arrow(s.at(t1), s.tangent(t1))
        out.append(f'<path class="{cls}" d="{path}"/>')
        if (a, b) == ("q1", "q4"):
            flash = f'<path class="rej" d="{path}"/>'
    # self loop on q4: a teardrop below the node, two cubic Beziers' worth in one curve
    cx, cy = N["q4"]
    def polar(r_, deg):
        a = math.radians(deg)
        return (cx + r_ * math.cos(a), cy + r_ * math.sin(a))
    ps, pe = polar(NR + 2.2, 124), polar(NR + 2.2, 56)
    c1, c2 = polar(NR + 31, 138), polar(NR + 31, 42)
    tl = math.dist(pe, c2)
    tan_e = ((pe[0] - c2[0]) / tl, (pe[1] - c2[1]) / tl)
    loop = (f"M{g(ps[0])} {g(ps[1])}C{g(c1[0])} {g(c1[1])} {g(c2[0])} {g(c2[1])} {g(pe[0])} {g(pe[1])}"
            + arrow(pe, tan_e))
    out.append(f'<path class="tr" d="{loop}"/>')
    # start arrow into q0
    sx = N["q0"][0] - NR - 2.2
    out.append(f'<path class="tr" d="M{g(sx - 20)} {g(N["q0"][1])}H{g(sx)}{arrow((sx, N["q0"][1]), (1, 0))}"/>')
    # reset arc q5 -> q0 over the top: the packet's way home
    reset = Seg(N["q5"], N["q0"], 78.0)
    t0 = reset.t_at_dist(N["q5"], rad("q5"), False)
    t1 = reset.t_at_dist(N["q0"], rad("q0"), True)
    out.append(f'<path class="rst" d="{reset.svg_from(t0, t1)}{arrow(reset.at(t1), reset.tangent(t1), 4.2)}"/>')
    out.append(flash)

    # nodes
    for n, (x, y) in N.items():
        out.append(f'<circle class="halo h{n}" cx="{g(x)}" cy="{g(y)}" r="{f((ACC_R if n == "q5" else NR) + 4)}"/>')
    for n, (x, y) in N.items():
        cls = "sink" if n == "q6" else "nd"
        out.append(f'<circle class="{cls}" cx="{g(x)}" cy="{g(y)}" r="{f(NR)}"/>')
    x5, y5 = N["q5"]
    out.append(f'<circle class="accr" cx="{g(x5)}" cy="{g(y5)}" r="{f(ACC_R)}"/>')
    x6, y6 = N["q6"]
    out.append(f'<path class="sinkx" d="M{g(x6 - 3)} {g(y6 - 3)}l6 6M{g(x6 + 3)} {g(y6 - 3)}l-6 6"/>')

    # packet path through node centres: q0 -> q1 -> q3 -> q5 -> (reset) -> q0
    route = [segs[("q0", "q1")], segs[("q1", "q3")], segs[("q3", "q5")], reset]
    d = route[0].svg_from(0, 1)
    for s in route[1:]:
        d += s.svg_from(0, 1, move=False)
    lengths = [s.length for s in route]
    L = sum(lengths)
    cum = [0.0]
    for l in lengths:
        cum.append(cum[-1] + l)
    # time split: equal dwell rhythm, proportional to length, reset arc a little quicker
    weights = [lengths[0], lengths[1], lengths[2], lengths[3] * 0.62]
    tw = sum(weights)
    times = [0.0]
    for w_ in weights:
        times.append(times[-1] + w_ / tw)
    tail = 34.0
    return out, dict(d=d, L=L, cum=cum, times=times, tail=tail, route_nodes=["q0", "q1", "q3", "q5", "q0"],
                     static_frac=static_frac)


def panel3_finish(out, info):
    L = info["L"]
    out.append(f'<path class="pk tail" d="{info["d"]}" pathLength="{f(L)}" '
               f'stroke-dasharray="{f(info["tail"])} {f(L - info["tail"])}"/>')
    out.append(f'<path class="pk head" d="{info["d"]}" pathLength="{f(L)}" '
               f'stroke-dasharray="0 {f(L)}"/>')
    out.append('</g>')
    return "\n".join(out)


def panel3_css(info):
    L, cum, times, tail = info["L"], info["cum"], info["times"], info["tail"]
    ease = "cubic-bezier(.45,0,.55,1)"
    head = ["@keyframes pkh{"]
    tl = ["@keyframes pkt{"]
    for c, t in zip(cum, times):
        head.append(f"{pct(t)}{{stroke-dashoffset:{f(-c)};animation-timing-function:{ease}}}")
        tl.append(f"{pct(t)}{{stroke-dashoffset:{f(tail - c)};animation-timing-function:{ease}}}")
    head.append("}")
    tl.append("}")
    css = ["".join(head), "".join(tl)]
    # node halos light on arrival
    arr = {"q1": times[1], "q3": times[2], "q5": times[3]}
    for n, t in arr.items():
        css.append(f"@keyframes a{n}{{0%,{pct(max(t - 0.03, 0))}{{opacity:0}}{pct(t)}{{opacity:.85}}"
                   f"{pct(min(t + 0.09, 1))},100%{{opacity:0}}}}")
        css.append(f".h{n}{{animation:a{n} {P3}s linear infinite}}")
    css.append("@keyframes aq0{0%{opacity:.85}9%,97%{opacity:0}100%{opacity:.85}}")
    css.append(f".hq0{{animation:aq0 {P3}s linear infinite}}")
    t1 = times[1]
    css.append(f"@keyframes rej{{0%,{pct(t1 + 0.01)}{{opacity:0}}{pct(t1 + 0.04)}{{opacity:.95}}"
               f"{pct(t1 + 0.14)},100%{{opacity:0}}}}")
    # reduced-motion static frame: packet between q3 and q5, q3 halo lit softly
    sf = (times[2] + times[3]) / 2          # midway along q3 -> q5
    k = 1
    while times[k] < sf:
        k += 1
    u = (sf - times[k - 1]) / (times[k] - times[k - 1])
    s = cum[k - 1] + (cum[k] - cum[k - 1]) * u
    static = dict(head=f(-s), tail=f(tail - s))
    return "\n".join(css), static


# ---------------------------------------------------------------------------
# Style
# ---------------------------------------------------------------------------
def css(th, p3css, p3static):
    c = THEMES[th]
    return f"""
.bg{{fill:{c['bg']}}}
.plate{{fill:none;stroke:{c['rule']};stroke-width:1}}
.tick{{fill:none;stroke:{c['tick']};stroke-width:1}}
.hair{{fill:none;stroke:{c['rule']};stroke-width:1}}
.datum{{fill:none;stroke:{c['ink2']};stroke-opacity:.55;stroke-width:1}}
text{{font-family:{FONT};font-weight:400}}
.mg{{font-size:9.5px;letter-spacing:2.1px;fill:{c['ink2']}}}
.mgk{{fill:{c['ink']}}}
.cap{{font-size:9px;letter-spacing:1.8px;fill:{c['ink']}}}
.tag{{font-size:8px;letter-spacing:1.2px;fill:{c['ink2']};fill-opacity:.8}}
.ghost{{fill:none;stroke:{c['ghost']};stroke-width:1}}
.g2{{fill:none;stroke:{c['ink2']};stroke-opacity:.22;stroke-width:.75;stroke-dasharray:1 3}}
.raw{{fill:none;stroke:{c['ink2']};stroke-width:.6;stroke-linejoin:round}}
.rawA{{stroke-opacity:.55;animation:rawA {P1}s ease-in-out infinite}}
.rawB{{stroke-opacity:0;animation:rawB {P1}s ease-in-out infinite}}
.sig{{fill:none;stroke:{c['blue']};stroke-width:1.35;stroke-linecap:round}}
.cur{{fill:none;stroke:{c['ink2']};stroke-opacity:.7;stroke-width:.75;stroke-dasharray:1.5 2.5}}
.xh{{fill:none;stroke:{c['red']};stroke-width:.8}}
.pt{{fill:{c['red']}}}
.drift{{animation:drift {P1}s cubic-bezier(.37,0,.63,1) infinite}}
@keyframes drift{{0%,100%{{transform:translateX(-{f(DRIFT)}px)}}50%{{transform:translateX({f(DRIFT)}px)}}}}
@keyframes rawA{{0%,100%{{stroke-opacity:.55}}50%{{stroke-opacity:.12}}}}
@keyframes rawB{{0%,100%{{stroke-opacity:.08}}50%{{stroke-opacity:.46}}}}
.orbit{{fill:none;stroke:{c['ink2']};stroke-opacity:.2;stroke-width:.75;stroke-dasharray:1 3}}
.axis{{fill:none;stroke:{c['ink2']};stroke-opacity:.18;stroke-width:.75;stroke-dasharray:3 4}}
.sh{{fill:none;stroke:{c['ink2']};stroke-width:.8;stroke-linecap:round}}
.sv{{fill:{c['ink2']}}}
.co{{fill:none;stroke:{c['blue']};stroke-width:.6}}
.bd{{fill:none;stroke:{c['ink']};stroke-width:1.1;stroke-linecap:round;animation:pulse {P2}s ease-in-out infinite}}
@keyframes pulse{{0%,100%{{opacity:1}}50%{{opacity:.42}}}}
.lg{{fill:{c['ink']}}}
.atom{{fill:{c['bg']};stroke:{c['ink']};stroke-width:1.1}}
.miss{{fill:none;stroke:{c['red']};stroke-width:.9;stroke-dasharray:2 2.4;stroke-opacity:.85}}
.vac{{fill:{c['bg']};stroke:{c['red']};stroke-width:1.1}}
.ring{{fill:none;stroke:{c['red']};stroke-width:.7;opacity:0;transform-box:fill-box;transform-origin:center;animation:ping {P2}s cubic-bezier(.2,.6,.35,1) infinite}}
.r1{{animation-delay:-{f(P2 / 2)}s}}
@keyframes ping{{0%{{opacity:0;transform:scale(1)}}3%{{opacity:.8;transform:scale(1.15)}}44%{{opacity:0;transform:scale(4.6)}}100%{{opacity:0;transform:scale(4.6)}}}}
.breathe{{transform-origin:600px 146px;animation:breathe {P2}s ease-in-out infinite}}
@keyframes breathe{{0%,100%{{transform:scale(1)}}50%{{transform:scale(1.03)}}}}
.static3d{{display:none}}
.dot{{fill:{c['ink2']};fill-opacity:.4}}
.tr{{fill:none;stroke:{c['ink2']};stroke-width:.85;stroke-linejoin:round;stroke-linecap:round}}
.acc{{fill:none;stroke:{c['blue']};stroke-opacity:.8;stroke-width:1;stroke-linejoin:round;stroke-linecap:round}}
.rst{{fill:none;stroke:{c['ink2']};stroke-opacity:.6;stroke-width:.75;stroke-dasharray:1.5 3;stroke-linejoin:round;stroke-linecap:round}}
.rej{{fill:none;stroke:{c['red']};stroke-width:1.5;stroke-linejoin:round;stroke-linecap:round;opacity:0;animation:rej {P3}s linear infinite}}
.nd{{fill:{c['bg']};stroke:{c['ink']};stroke-width:1}}
.sink{{fill:{c['bg']};stroke:{c['ink2']};stroke-width:.9;stroke-dasharray:2 2}}
.sinkx{{fill:none;stroke:{c['ink2']};stroke-width:.9}}
.accr{{fill:none;stroke:{c['ink']};stroke-width:1}}
.halo{{fill:none;stroke:{c['blue']};stroke-width:.9;opacity:0}}
.pk{{fill:none;stroke:{c['blue']};stroke-linecap:round}}
.head{{stroke-width:4.6;animation:pkh {P3}s linear infinite}}
.tail{{stroke-width:1.6;stroke-opacity:.55;animation:pkt {P3}s linear infinite}}
{p3css}
@media (prefers-reduced-motion:reduce){{
*{{animation:none!important}}
.anim3d{{display:none}}.static3d{{display:inline}}
.drift{{transform:none}}
.rawA{{stroke-opacity:.42}}.rawB{{stroke-opacity:.1}}
.r0{{opacity:.5;transform:scale(2)}}.r1{{opacity:.18;transform:scale(3.4)}}
.head{{stroke-dashoffset:{p3static['head']}}}.tail{{stroke-dashoffset:{p3static['tail']}}}
.hq3{{opacity:.35}}
}}
"""


def build(theme):
    p1, _ = panel1()
    p2, _ = panel2()
    p3out, p3info = panel3()
    p3css, p3static = panel3_css(p3info)
    p3 = panel3_finish(p3out, p3info)
    title = "Plate I: Signal, Structure, Proof"
    desc = ("Three animated scientific studies on one plate. Left: a raw noisy signal behind a smooth "
            "multi-harmonic wave whose minimum is tracked by a cursor. Centre: an octahedral complex "
            "turning inside an icosahedral shell, with one ligand position marked as missing. Right: a "
            "finite-state machine whose accepted path is traced by a moving packet.")
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">
<title id="t">{title}</title>
<desc id="d">{desc}</desc>
<style>{css(theme, p3css, p3static)}</style>
{furniture()}
{p1}
{p2}
{p3}
</svg>
"""
    return svg


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = sys.argv[1] if len(sys.argv) > 1 else here
    os.makedirs(out_dir, exist_ok=True)
    for th in THEMES:
        path = os.path.join(out_dir, f"hero-{th}.svg")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(build(th))
        print(f"{path}: {os.path.getsize(path):,} bytes")


if __name__ == "__main__":
    main()
