"""Independent Python reference for assets/dl-live.js.
python3 materials/dl_reference.py            prints the five rungs and what holds across every setting
python3 materials/dl_reference.py --check    compares with node on every setting, then proves a planted fault is caught
Different methods on purpose: every one of the 5! or 7! assignments is tried, sight lines are sampled ray by ray,
and the closest approach is searched step by step, then refined."""
import itertools as I, json, math, pathlib, subprocess, sys
R = pathlib.Path(__file__).resolve().parent.parent
SHAPES = ["line", "vee", "rows", "diamond", "circle", "diagonal"]
def places(s, n):
    c = n // 2
    if s == "line": P = [(1.1 * (i - c), 2) for i in range(n)]
    elif s == "vee": P = [(1.1 * (i - c), 1 + .9 * abs(i - c)) for i in range(n)]
    elif s == "diagonal": P = [(i - c, 1 + .7 * i) for i in range(n)]
    elif s == "rows":
        front, back = {5: ((-1.8, 0, 1.8), (-.9, .9)), 7: ((-1.8, 0, 1.8), (-2.7, -.9, .9, 2.7))}[n]
        P = [(x, 1.4) for x in front] + [(x, 3) for x in back]
    elif s == "diamond":
        P = {5: [(0, .8), (-1.3, 2.2), (0, 2.2), (1.3, 2.2), (0, 3.6)], 7: [(0, .8), (-1.3, 2), (1.3, 2), (0, 2.9), (-1.3, 3.8), (1.3, 3.8), (0, 5)]}[n]
    else: P = [(1.7 * math.cos(math.radians(360 * i / n - 90)), 3 + 1.7 * math.sin(math.radians(360 * i / n - 90))) for i in range(n)]
    return sorted([(round(x, 3) + 0., round(y, 3)) for x, y in P], key=lambda p: (p[1], p[0]))
def assign(A, B, rule):
    n = len(A)
    if rule == "number": return tuple(range(n))
    D = [[math.dist(a, b) for b in B] for a in A]; best, who = 1e9, None
    for q in I.permutations(range(n)):
        t = sum(D[i][j] for i, j in enumerate(q))
        if t < best - 1e-9: best, who = t, q
    return who
def nearest(p, q, r, s):
    gap = lambda t: math.hypot(p[0] + (q[0]-p[0])*t - r[0] - (s[0]-r[0])*t, p[1] + (q[1]-p[1])*t - r[1] - (s[1]-r[1])*t)
    k = min(range(101), key=lambda k: gap(k / 100)); lo, hi = max(0, (k-1)/100), min(1, (k+1)/100)
    for _ in range(60):
        a, b = lo + (hi-lo)/3, hi - (hi-lo)/3
        if gap(a) <= gap(b): hi = b
        else: lo = a
    return gap((lo + hi) / 2)
def seen(P, seat, N=2000):
    sx = {"middle": 0, "side": -4}[seat]; out = []
    for i, (x, y) in enumerate(P):
        ok = 0
        for k in range(N):
            m = (x - .25 + .5 * (k + .5) / N - sx) / (y + 5)          # slope of one ray from the seat to this body
            ok += not any(v < y - 1e-9 and abs(sx + m * (v + 5) - u) < .25 for j, (u, v) in enumerate(P) if j != i)
        out.append(ok / N)
    return out
def mid(P): return min(range(len(P)), key=lambda i: (round(abs(P[i][0]), 6), P[i][1]))
S = {(s, n): places(s, n) for s in SHAPES for n in (5, 7)}
M = {(a, b, n, r): assign(S[a, n], S[b, n], r) for a in SHAPES for b in SHAPES for n in (5, 7) for r in ("short", "number")}
V = {(s, n, seat): seen(S[s, n], seat) for s in SHAPES for n in (5, 7) for seat in ("middle", "side")}
def run(a, b, n, rule, seat, counts, bpm):
    A, B, q = S[a, n], S[b, n], M[a, b, n, rule]
    W = [math.dist(A[i], B[q[i]]) for i in range(n)]
    g = [nearest(A[i], B[q[i]], A[j], B[q[j]]) for i, j in I.combinations(range(n), 2)]
    at, c, seq = list(range(n)), [0] * n, [a, b, "vee", "circle", a]
    for k, s in enumerate(seq):
        if k: at = [M[seq[k-1], s, n, rule][p] for p in at]
        c[at.index(mid(S[s, n]))] += 1
    return dict(to=list(q), long=max(W), total=sum(W), speed=max(W) * bpm / 60 / counts, min=min(g), near=sum(x < .6 - 1e-7 for x in g), hidden=[i for i in range(n) if V[b, n, seat][q[i]] < .5 - 1e-9], vis=V[b, n, seat], centre=c)
CASES = [(a, b, n, r, seat, c, t) for a in SHAPES for b in SHAPES for n in (5, 7) for r in ("short", "number") for seat in ("middle", "side") for c in (2, 4, 8) for t in range(80, 161, 5)]
CACHE = {}
def quick(a, b, n, r, seat, c, t):
    k = (a, b, n, r, seat)
    if k not in CACHE: CACHE[k] = run(*k, 8, 60)
    return {**CACHE[k], "speed": CACHE[k]["long"] * t / 60 / c}
def same(x, y):
    return x["to"] == y["to"] and x["near"] == y["near"] and x["hidden"] == y["hidden"] and x["centre"] == y["centre"] and all(abs(x[k] - y[k]) < 1e-6 for k in ("long", "total", "speed", "min")) and all(abs(p - q) < .003 for p, q in zip(x["vis"], y["vis"]))
def crosses(p, q, r, s):
    o = lambda a, b, c: (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])
    return o(p, q, r) * o(p, q, s) < -1e-9 and o(r, s, p) * o(r, s, q) < -1e-9
if "--check" in sys.argv:
    js = "const D=require('./assets/dl-live.js');const c=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(c.map(([from,to,n,rule,seat,counts,bpm])=>{const r=D.run({from,to,n,rule,seat,counts,bpm});return {to:r.to,long:r.long,total:r.total,speed:r.speed,min:r.min,near:r.near.length,hidden:r.hidden,vis:r.vis,centre:r.centre}})))"
    node = json.loads(subprocess.run(["node", "-e", js], input=json.dumps(CASES), cwd=R, capture_output=True, text=True, check=True).stdout)
    bad = [(c, n, quick(*c)) for c, n in zip(CASES, node) if not same(n, quick(*c))]
    assert len(node) == len(CASES) and not bad, (len(bad), bad[:2])
    for k, v in (("long", node[300]["long"] + .01), ("hidden", [0, 1, 2]), ("to", node[300]["to"][::-1]), ("near", node[300]["near"] + 1)):
        assert not same({**node[300], k: v}, quick(*CASES[300])), k
    print("agree on", len(CASES), "settings; four planted faults caught")
pairs = [(a, b, n) for a in SHAPES for b in SHAPES if a != b for n in (5, 7)]
sh = {p: quick(*p, "short", "middle", 8, 100) for p in pairs}; nu = {p: quick(*p, "number", "middle", 8, 100) for p in pairs}
cross = sum(crosses(S[a, n][i], S[b, n][sh[a, b, n]["to"][i]], S[a, n][j], S[b, n][sh[a, b, n]["to"][j]]) for a, b, n in pairs for i, j in I.combinations(range(n), 2))
print(len(pairs), "shape changes. Shortest walks: crossing paths", cross, "| changes with a near miss", sum(x["near"] > 0 for x in sh.values()), "| smallest gap", round(min(x["min"] for x in sh.values()), 2))
print("Own number: changes with a near miss", sum(x["near"] > 0 for x in nu.values()))
print("Shortest walks, but a longer longest walk than own number:", [p for p in pairs if sh[p]["long"] > nu[p]["long"] + 1e-6])
print("One person has the centre for all five eights: shortest", sum(max(x["centre"]) == 5 for x in sh.values()), "| own number", sum(max(x["centre"]) == 5 for x in nu.values()))
for k in V: print(k, "hidden places", [i + 1 for i, v in enumerate(V[k]) if v < .5])
for r in [("line","rows",7,"short","middle",8,100),("line","diagonal",7,"short","middle",2,130),("line","vee",7,"number","middle",8,100),("line","diamond",7,"short","middle",8,100),("line","vee",7,"short","middle",8,100)]:
    x = quick(*r); print(r, {k: round(v, 2) if isinstance(v, float) else v for k, v in x.items() if k != "vis"})
