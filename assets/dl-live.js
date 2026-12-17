/* dl-live.js - the Formation Lab for learn-kpop-dance-with-phoebe (session 5)
 *
 * WHAT IS REAL: walking speeds. Healthy adults walking at a normal pace average 94 to 143 cm a second, by age and
 * sex (Bohannon and Williams Andrews 2011, 41 articles). Distances, times and sight lines are exact geometry.
 * WHAT IS CONSTRUCTED: the 8 x 6 m stage, the shapes and their spacing, a 0.5 m wide body, the 0.6 m near-miss line,
 * a seat 5 m from the front edge, and straight paths walked by everyone at once at an even speed.
 *
 * Metres. x = 0 is the middle of the stage, y = 0 the front edge, y grows away from the audience.
 * Places in a shape are numbered from the front to the back, then from the viewer's left to right.
 */
(function (root) {
  "use strict";
  var C = { w: 8, d: 6, body: .5, near: .6, seatY: -5, seats: { middle: 0, side: -4 }, walk: 1.43, slow: .94, hidden: .5 };
  var NAMES = { line: "Line", vee: "Arrow", rows: "Two rows", diamond: "Diamond", circle: "Circle", diagonal: "Diagonal" };
  function r3(v) { return Math.round(v * 1000) / 1000; }
  function shape(name, n) {
    var P = [], i, k, a, h = (n - 1) / 2;
    if (name === "line") for (i = 0; i < n; i++) P.push([(i - h) * 1.1, 2]);
    if (name === "vee") for (i = 0; i < n; i++) { k = i - h; P.push([k * 1.1, 1 + Math.abs(k) * .9]); }
    if (name === "diagonal") for (i = 0; i < n; i++) P.push([i - h, 1 + i * .7]);
    if (name === "rows") {
      var f = Math.floor(n / 2), b = n - f; if (n === 5) { f = 3; b = 2; }
      for (i = 0; i < f; i++) P.push([(i - (f - 1) / 2) * 1.8, 1.4]);
      for (i = 0; i < b; i++) P.push([(i - (b - 1) / 2) * 1.8, 3]);
    }
    if (name === "diamond") P = n === 7 ? [[0, .8], [-1.3, 2], [1.3, 2], [0, 2.9], [-1.3, 3.8], [1.3, 3.8], [0, 5]] : [[0, .8], [-1.3, 2.2], [1.3, 2.2], [0, 2.2], [0, 3.6]];
    if (name === "circle") for (i = 0; i < n; i++) { a = 2 * Math.PI * i / n; P.push([1.7 * Math.sin(a), 3 - 1.7 * Math.cos(a)]); }
    return P.map(function (p) { return [r3(p[0]), r3(p[1])]; }).sort(function (p, q) { return p[1] - q[1] || p[0] - q[0]; });
  }
  function dist(p, q) { return Math.sqrt((p[0] - q[0]) * (p[0] - q[0]) + (p[1] - q[1]) * (p[1] - q[1])); }
  /* exact smallest total walk, by dynamic programming over sets of filled places; ties go to the lowest place number */
  function shortest(A, B) {
    var n = A.length, full = (1 << n) - 1, best = new Array(1 << n), i, m, j, c;
    best[full] = 0;
    for (m = full - 1; m >= 0; m--) {
      for (i = 0, j = m; j; j &= j - 1) i++;
      best[m] = Infinity;
      for (j = 0; j < n; j++) if (!(m >> j & 1)) { c = dist(A[i], B[j]) + best[m | 1 << j]; if (c < best[m]) best[m] = c; }
    }
    var out = [];
    for (m = 0, i = 0; i < n; i++) for (j = 0; j < n; j++) if (!(m >> j & 1) && dist(A[i], B[j]) + best[m | 1 << j] < best[m] + 1e-9) { out.push(j); m |= 1 << j; break; }
    return out;
  }
  /* nearest two people ever get, if both walk straight and at an even speed */
  function closest(a0, a1, b0, b1) {
    var px = a0[0] - b0[0], py = a0[1] - b0[1], vx = a1[0] - b1[0] - px, vy = a1[1] - b1[1] - py, v = vx * vx + vy * vy;
    var t = v < 1e-12 ? 0 : Math.max(0, Math.min(1, -(px * vx + py * vy) / v));
    return { d: Math.sqrt(Math.pow(px + t * vx, 2) + Math.pow(py + t * vy, 2)), t: t };
  }
  /* share of each body that the seat can see past the people in front, 0 to 1 */
  function visible(P, seat) {
    var sx = C.seats[seat], H = C.body / 2;
    function cut(p) { var dy = p[1] - C.seatY; return [(p[0] - sx - H) / dy, (p[0] - sx + H) / dy]; }
    return P.map(function (p, i) {
      var me = cut(p), gaps = [], end = me[0], open = 0;
      P.forEach(function (q, j) { if (j !== i && q[1] < p[1] - 1e-9) { var c = cut(q), lo = Math.max(c[0], me[0]), hi = Math.min(c[1], me[1]); if (hi > lo) gaps.push([lo, hi]); } });
      gaps.sort(function (a, b) { return a[0] - b[0]; });
      gaps.forEach(function (g) { if (g[0] > end) open += g[0] - end; if (g[1] > end) end = g[1]; });
      return (open + me[1] - end) / (me[1] - me[0]);
    });
  }
  function centre(P) { var b = 0; P.forEach(function (p, i) { var q = P[b]; if (Math.abs(p[0]) < Math.abs(q[0]) - 1e-9 || (Math.abs(Math.abs(p[0]) - Math.abs(q[0])) < 1e-9 && p[1] < q[1])) b = i; }); return b; }
  function move(A, B, rule) { return rule === "short" ? shortest(A, B) : A.map(function (_, i) { return i; }); }
  function run(o) {
    var A = shape(o.from, o.n), B = shape(o.to, o.n), to = move(A, B, o.rule), i, j, time = 60 / o.bpm * o.counts;
    var walks = A.map(function (p, i) { return dist(p, B[to[i]]); }), long = Math.max.apply(null, walks), near = [], min = Infinity;
    for (i = 0; i < o.n; i++) for (j = i + 1; j < o.n; j++) { var c = closest(A[i], B[to[i]], A[j], B[to[j]]); if (c.d < min) min = c.d; if (c.d < C.near - 1e-9) near.push([i, j, c.t]); }
    var vis = visible(B, o.seat), hid = []; A.forEach(function (_, i) { if (vis[to[i]] < C.hidden - 1e-9) hid.push(i); });
    /* who is in the centre over five shapes, eight counts each: from, to, arrow, circle, from */
    var who = A.map(function (_, i) { return i; }), time8 = A.map(function () { return 0; }), seq = [o.from, o.to, "vee", "circle", o.from];
    seq.forEach(function (s, k) { var P = shape(s, o.n); if (k) { var m = move(shape(seq[k - 1], o.n), P, o.rule); who = who.map(function (p) { return m[p]; }); } time8[who.indexOf(centre(P))]++; });
    return { A: A, B: B, to: to, walks: walks, total: walks.reduce(function (a, b) { return a + b; }, 0), long: long, time: time, speed: long / time, min: min, near: near, vis: vis, hidden: hid, centre: time8 };
  }
  var RUNGS = [
    { name: "1 An easy change", from: "line", to: "rows", n: 7, counts: 8, bpm: 100, rule: "short", seat: "middle", note: "Seven people, one line, and a full eight to become two rows. Plenty of time." },
    { name: "2 Too fast", from: "line", to: "diagonal", n: 7, counts: 2, bpm: 130, rule: "short", seat: "middle", note: "A wider change, a faster song and only two counts. Look at the speed." },
    { name: "3 Near misses", from: "line", to: "vee", n: 7, counts: 8, bpm: 100, rule: "number", seat: "middle", note: "Back to an easy tempo, but now everyone walks to their own place number. Watch the middle." },
    { name: "4 Somebody is hidden", from: "line", to: "diamond", n: 7, counts: 8, bpm: 100, rule: "short", seat: "middle", note: "Nobody hurries and nobody touches. Now look at the view from the seat." },
    { name: "5 The fixed version", from: "line", to: "vee", n: 7, counts: 8, bpm: 100, rule: "short", seat: "middle", note: "The same arrow as rung 3 with the same counts. Only who goes where has changed." }
  ];
  var DL = { C: C, names: NAMES, rungs: RUNGS, shape: shape, shortest: shortest, closest: closest, visible: visible, centre: centre, run: run };
  root.DL = DL;
  if (typeof module !== "undefined") module.exports = DL;

  /* ---------- widget ---------- */
  if (typeof document === "undefined") return;
  var Rig = root.DanceRig, Beat = root.DanceBeat;
  function el(t, c, x) { var e = document.createElement(t); if (c) e.className = c; if (x != null) e.textContent = x; return e; }
  function say(v, d) { return v.toFixed(d == null ? 1 : d); }
  function list(a) { a = a.map(function (i) { return i + 1; }); return a.length < 2 ? "" + a[0] : a.slice(0, -1).join(", ") + " and " + a[a.length - 1]; }

  function mount(host) {
    var st = { rung: 0, sound: true }, res, beat = null;
    function load(r) { ["from", "to", "n", "counts", "bpm", "rule", "seat"].forEach(function (k) { st[k] = r[k]; }); }
    load(RUNGS[0]); host.innerHTML = "";
    var bar = el("div", "dl-bar"); host.appendChild(bar);
    RUNGS.forEach(function (r, i) { var b = el("button", "dl-rung", r.name); b.type = "button"; b.addEventListener("click", function () { DL.setRung(i); }); bar.appendChild(b); });
    var note = el("p", "dl-note"); host.appendChild(note);
    var views = el("div", "dl-views"); host.appendChild(views);
    views.innerHTML = '<div class="dl-stage"><p class="dl-viewcap">From the seat</p><svg viewBox="0 0 440 206" role="img" aria-label="The dancers as seen from the chosen seat"><path class="dl-deck" d="M60 92 H380 L440 200 H0 Z"/><g class="dl-men"></g></svg><p class="dl-now"></p></div>' +
      '<div class="dl-stage"><p class="dl-viewcap">From above, with every path</p><svg viewBox="0 0 440 340" role="img" aria-label="The stage from above with numbered dancers and their paths"><rect class="dl-deck" x="20" y="10" width="400" height="300" rx="6"/><g class="dl-plan"></g><text class="dl-cap" x="220" y="330" text-anchor="middle">audience this side</text></svg></div>';
    var men = views.querySelector(".dl-men"), plan = views.querySelector(".dl-plan"), nowcap = views.querySelector(".dl-now");
    var row = el("div", "dl-playrow"), play = el("button", "dl-play", "\u25b6 Play"); play.type = "button"; row.appendChild(play);
    var count = el("div", "dl-count"); for (var c = 1; c <= 8; c++) count.appendChild(el("span", null, c)); row.appendChild(count); host.appendChild(row);
    var read = el("div", "dl-read"); host.appendChild(read);
    var verdict = el("p", "dl-say"); verdict.setAttribute("aria-live", "polite"); host.appendChild(verdict);
    var side = el("div", "dl-side"); host.appendChild(side);
    function field(label, node) { var w = el("div", "dl-field"); w.appendChild(el("span", "dl-lab", label)); w.appendChild(node); side.appendChild(w); }
    function choice(key, opts) {
      var g = el("div", "dl-choice"); g.setAttribute("role", "group"); g.dataset.key = key;
      opts.forEach(function (o) { var b = el("button", null, o[1]); b.type = "button"; b.dataset.v = o[0]; b.addEventListener("click", function () { st[key] = o[0]; if (key === "sound") marks(); else own(); }); g.appendChild(b); });
      return g;
    }
    var shapes = Object.keys(NAMES).map(function (k) { return [k, NAMES[k]]; });
    field("Start shape", choice("from", shapes)); field("Next shape", choice("to", shapes));
    field("Members", choice("n", [[5, "5"], [7, "7"]])); field("Counts to move", choice("counts", [[2, "2"], [4, "4"], [8, "8"]]));
    var tempo = el("input"); tempo.type = "range"; tempo.min = 80; tempo.max = 160; tempo.step = 5; tempo.setAttribute("aria-label", "Tempo in beats per minute");
    var tv = el("b", "dl-tv"), tw = el("div", "dl-tempo"); tw.appendChild(tempo); tw.appendChild(tv); field("Tempo", tw);
    tempo.addEventListener("input", function () { st.bpm = +tempo.value; own(); });
    field("Who goes where", choice("rule", [["short", "Shortest walks"], ["number", "Own place number"]]));
    field("Seat", choice("seat", [["middle", "Front, middle"], ["side", "Front, far left"]]));
    field("Sound", choice("sound", [[true, "On"], [false, "Off"]]));
    var cen = el("div", "dl-centre"); host.appendChild(cen);
    var cmp = el("button", "dl-ramp", "Compare: own number or shortest walk"); cmp.type = "button"; host.appendChild(cmp);
    var rout = el("div", "dl-rout"); host.appendChild(rout);
    cmp.addEventListener("click", compare);
    host.appendChild(el("p", "dl-rail", "Measured by others: normal walking speed, 0.94 to 1.43 metres a second on average. Exact: distances, times and sight lines. Constructed: an 8 by 6 metre stage, the shapes, half-metre bodies, the 0.6 metre near-miss line, a seat 5 metres away, and straight walks at an even speed. Beats are generated in your browser; no recording is used."));

    function own() { st.rung = -1; draw(); }
    function marks() { side.querySelectorAll(".dl-choice").forEach(function (g) { Array.prototype.forEach.call(g.children, function (b) { var on = b.dataset.v === String(st[g.dataset.key]); b.classList.toggle("on", on); b.setAttribute("aria-pressed", on); }); }); }
    function px(p) { return [220 + p[0] * 50, 310 - p[1] * 50]; }
    function bad(i) { return res.hidden.indexOf(i) >= 0; }
    /* t = share of the move done. pose(i) = what each person is doing */
    function paint(t, pose) {
      var f = 400, sx = C.seats[st.seat], mid = -sx / 8, P = res.A.map(function (a, i) { var b = res.B[res.to[i]]; return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t]; });
      men.innerHTML = P.map(function (p, i) { return i; }).sort(function (a, b) { return P[b][1] - P[a][1]; }).map(function (i) {
        var d = P[i][1] - C.seatY, x = 220 + f * ((P[i][0] - sx) / d - mid), g = 22 + f * 2.2 / d, s = f * 1.65 / d / 145, q = pose(i);
        return '<g class="' + (i % 2 ? "dr-alt" : "") + '" transform="translate(' + (x - (q.flip ? -60 : 60) * s).toFixed(1) + " " + (g - 152 * s).toFixed(1) + ") scale(" + (q.flip ? -s : s).toFixed(3) + " " + s.toFixed(3) + ')">' + Rig.svg(q.pose) + '</g><text class="dl-num" x="' + x.toFixed(1) + '" y="' + (g + 12).toFixed(1) + '" text-anchor="middle">' + (i + 1) + "</text>";
      }).join("");
      var o = "";
      res.A.forEach(function (a, i) { var p = px(a), q = px(res.B[res.to[i]]), dx = q[0] - p[0], dy = q[1] - p[1], n = Math.sqrt(dx * dx + dy * dy), u = n > 1 ? Math.min(13, n * 0.42) / n : 0; if (n > 1) o += '<path class="dl-path" d="M' + (p[0] + dx * u).toFixed(1) + " " + (p[1] + dy * u).toFixed(1) + " L" + (q[0] - dx * u).toFixed(1) + " " + (q[1] - dy * u).toFixed(1) + '"/>'; o += '<circle class="dl-from" cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="4"/>'; });
      P.forEach(function (p, i) { var q = px(p); o += '<g class="dl-dot' + (bad(i) && t === 1 ? " hid" : "") + '"><circle cx="' + q[0].toFixed(1) + '" cy="' + q[1].toFixed(1) + '" r="12.5"/><text x="' + q[0].toFixed(1) + '" y="' + (q[1] + 4.5).toFixed(1) + '" text-anchor="middle">' + (i + 1) + "</text></g>"; });
      res.near.forEach(function (n) { var a = res.A[n[0]], b = res.B[res.to[n[0]]], c = res.A[n[1]], d = res.B[res.to[n[1]]], k = n[2], q = px([(a[0] + (b[0] - a[0]) * k + c[0] + (d[0] - c[0]) * k) / 2, (a[1] + (b[1] - a[1]) * k + c[1] + (d[1] - c[1]) * k) / 2]); o += '<circle class="dl-near" cx="' + q[0].toFixed(1) + '" cy="' + q[1].toFixed(1) + '" r="17"/>'; });
      plan.innerHTML = o;
    }
    function hold(x) { var k = Math.floor(x) % 4, t = Math.min(1, (x - Math.floor(x)) * 4), S = ["stand", "diag", "mid", "diag"]; var q = { pose: Rig.mix(S[(k + 3) % 4], S[k], t) }; return function () { return q; }; }
    function walk(t) {
      return function (i) {
        var a = res.A[i], b = res.B[res.to[i]], d = res.walks[i] * t, ph = d / .7, u = Math.abs(ph % 2 - 1);
        if (res.walks[i] < .05) return { pose: "stand" };
        return Math.abs(b[0] - a[0]) > .3 ? { pose: Rig.mix("go_a", "go_b", u), flip: b[0] < a[0] } : { pose: Rig.mix("step_l", "step_r", u) };
      };
    }
    function rest() { paint(1, function () { return { pose: "diag" }; }); nowcap.textContent = "Showing the next shape: " + NAMES[st.to].toLowerCase(); Array.prototype.forEach.call(count.children, function (e) { e.classList.remove("on"); }); }
    function draw() {
      halt(); res = run(st);
      Array.prototype.forEach.call(bar.children, function (b, i) { b.classList.toggle("on", i === st.rung); });
      note.textContent = st.rung >= 0 ? RUNGS[st.rung].note : "Your own setting."; tempo.value = st.bpm; tv.textContent = st.bpm + " bpm"; marks(); rout.innerHTML = ""; read.innerHTML = "";
      [["Longest walk, in " + say(res.time) + " seconds", say(res.long) + " m"], ["Speed that person needs", say(res.speed, 2) + " m/s"], ["Closest two people get", say(res.min, 2) + " m"], ["Hidden from this seat", res.hidden.length + " of " + st.n]].forEach(function (x) { var k = el("div", "dl-stat"); k.appendChild(el("span", "dl-v", x[1])); k.appendChild(el("span", "dl-k", x[0])); read.appendChild(k); });
      verdict.textContent = judge();
      cen.innerHTML = ""; cen.appendChild(el("p", "dl-lab", "Eights in the centre over five shapes: " + [st.from, st.to, "vee", "circle", st.from].map(function (s) { return NAMES[s].toLowerCase(); }).join(", ")));
      var cr = el("div", "dl-crow"); res.centre.forEach(function (v, i) { var d = el("span", v ? "got" : ""); d.appendChild(el("b", null, "No. " + (i + 1))); d.appendChild(el("i", null, v)); cr.appendChild(d); }); cen.appendChild(cr);
      rest();
    }
    function judge() {
      var o = [];
      if (st.from === st.to) o.push("Nobody changes shape, so nobody has to hurry.");
      else if (res.speed > C.walk) o.push("Too fast to walk: " + say(res.speed, 2) + " metres a second is above the quickest average for normal walking, 1.43. Give it more counts or a nearer place.");
      else o.push("Everyone can get there at a walk.");
      if (res.near.length) o.push(res.near.length === 1 ? "One pair passes closer than 0.6 metres." : res.near.length + " pairs pass closer than 0.6 metres.");
      if (res.hidden.length) o.push("From this seat number" + (res.hidden.length > 1 ? "s " : " ") + list(res.hidden) + (res.hidden.length > 1 ? " are" : " is") + " more than half hidden.");
      if (!res.near.length && !res.hidden.length) o.push("Nobody comes close and everyone can be seen.");
      return o.join(" ");
    }
    function compare() {
      rout.innerHTML = ""; var R = ["number", "short"].map(function (r) { var o = {}; Object.keys(st).forEach(function (k) { o[k] = st[k]; }); o.rule = r; return run(o); }), g = el("div", "dl-cmp");
      R.forEach(function (r, i) { var d = el("div", "dl-stat"); d.appendChild(el("span", "dl-lab", ["Own place number", "Shortest walks"][i])); d.appendChild(el("span", "dl-v", say(r.total) + " m in all")); d.appendChild(el("span", "dl-k", "longest walk " + say(r.long) + " m, closest pair " + say(r.min, 2) + " m, near misses " + r.near.length)); g.appendChild(d); });
      rout.appendChild(g);
      var save = R[0].total - R[1].total;
      rout.appendChild(el("p", "dl-say", save < .05 ? "Here the two rules give the same amount of walking." : "Same shapes, same music: " + say(save) + " metres less walking, only because people were sent to different places." + (R[0].near.length && !R[1].near.length ? " The near misses go too." : "")));
    }
    function halt() { if (beat) { var b = beat; beat = null; b.stop(); } play.textContent = "\u25b6 Play"; }
    function go() {
      var n = st.counts, total = 16 + n; play.textContent = "\u25a0 Stop";
      beat = Beat.start({ bpm: st.bpm, beats: total, pattern: "pop", sound: function () { return st.sound; },
        onFrame: function (x) {
          if (!beat) return;
          var k = Math.floor(x), t = (x - 8) / n;
          if (x < 8) { paint(0, hold(x)); nowcap.textContent = "Holding the start shape: " + NAMES[st.from].toLowerCase(); }
          else if (t < 1) { paint(t, walk(t)); nowcap.textContent = "Moving: count " + (k - 7) + " of " + n; }
          else { paint(1, hold(x - 8 - n)); nowcap.textContent = "Arrived: " + NAMES[st.to].toLowerCase(); k -= n; }
          Array.prototype.forEach.call(count.children, function (e, i) { e.classList.toggle("on", i === k % 8); });
        },
        onStop: function () { beat = null; play.textContent = "\u25b6 Play"; rest(); } });
    }
    play.addEventListener("click", function () { if (beat) halt(); else go(); });
    DL.setRung = function (i) { st.rung = i; load(RUNGS[i]); draw(); };
    draw();
  }
  function boot() { var h = document.getElementById("dl-bench"); if (h) mount(h); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot); else boot();
})(typeof window !== "undefined" ? window : globalThis);
