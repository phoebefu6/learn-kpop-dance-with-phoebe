"""Stage plans for the page figures. Shapes come from dl_reference so drawings and lab agree."""
from pagelib import *
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    from dl_reference import places, assign, nearest, quick
def pt(x0, y0, k, p): return x0 + p[0] * k, y0 - p[1] * k
def deck(x0, y0, k, w=8, d=6): return box(x0 - w*k/2, y0 - d*k, w*k, d*k, "#FFFFFF", SOFT, 6)
def dot(x, y, col=None, r=11, hollow=False):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{"#FFFFFF" if hollow else (col or DEEP)}" stroke="{CLAY if hollow else (col or DEEP)}"' + (' stroke-dasharray="4 3"' if hollow else "") + '/>'
def plan(x0, y0, k, A, B=None, q=None, r=11, hot=(), hollow=(), at=1):
    """(shapes, texts): numbered dots of A, or A walking to B by assignment q, dots drawn at the end"""
    s = [deck(x0, y0, k)]; t = []; n = len(A); P = A
    if B:
        P = [B[q[i]] for i in range(n)]
        for i in range(n):
            a, b = pt(x0, y0, k, A[i]), pt(x0, y0, k, P[i]); s += [ln(f"M{a[0]:.1f} {a[1]:.1f} L{b[0]:.1f} {b[1]:.1f}", SOFT if i not in hot else CLAY, 2.4), f'<circle cx="{a[0]:.1f}" cy="{a[1]:.1f}" r="3.5" fill="#FFFFFF" stroke="{MID}" stroke-width="1.5"/>']
    for i, p in enumerate(P):
        a = pt(x0, y0, k, p); s.append(dot(*a, CLAY if i in hot else DEEP, r, i in hollow)); t.append(T("B" if i in hollow else "W", a[0], a[1] + 4.5, str(i + 1), "middle"))
    return s, t
