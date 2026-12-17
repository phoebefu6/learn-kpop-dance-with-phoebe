"""Build index.html from the donor's head/style block + this course's body. Mindmap data via json.dumps."""
import json, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
donor = (R.parent / "learn-yoga-with-phoebe" / "index.html").read_text()
style = donor[donor.index("<style>"):donor.index("</style>") + 8]
U = "https://phoebefu6.github.io/learn-kpop-dance-with-phoebe/"
head = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<!-- social:start -->
<meta name="description" content="Six illustrated theory sessions on K-pop dance for complete beginners: where it came from, how a song shapes a routine, angles and levels, nine famous point moves and who made them, a formation lab you can play with, and covers and credit. Free, by Phoebe Fu.">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Learn with Phoebe">
<meta property="og:title" content="Learn K-pop Dance with Phoebe">
<meta property="og:description" content="The story, the song, the body, the point moves and the formation. K-pop dance explained for people who have never danced it.">
<meta property="og:url" content="{U}">
<meta property="og:image" content="{U}assets/og-cover.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Learn K-pop Dance with Phoebe">
<meta name="twitter:description" content="The story, the song, the body, the point moves and the formation.">
<meta name="twitter:image" content="{U}assets/og-cover.png">
<!-- social:end -->
<title>Learn K-pop Dance with Phoebe</title>
<link rel="stylesheet" href="assets/style.css?v=1">
{style}
</head>
'''
from pagelib import D, T, INK, SOFT, TINT, CLAY, DEEP
S = [
 ("01-where-it-came-from.html", "📻", "Session 1 · foundations", "Where it came from", "A club in Itaewon, a TV talent show, the agencies that build groups, and the choreographers whose names took so long to appear.", "#34D399", '<span class="pill amber">▶ Start here</span>', ["The club and the agency", "What is borrowed", "Who made the dance"]),
 ("02-the-song-and-the-point.html", "🎧", "Session 2 · foundations", "The song and the point", "Map a song in eights, find the move that everybody learns, hear the gears change, and write a count sheet.", "#34D399", '<span class="pill">one eight at a time</span>', ["The song map", "Half-time", "The killing part"]),
 ("03-how-the-body-moves.html", "📐", "Session 3 · foundations", "How the body moves", "Matching angles, stops that wait, three levels, and what studies really found about moving together.", "#34D399", '<span class="pill">arrive, then wait</span>', ["Seven arms, one angle", "Stops and levels", "Moving together"]),
 ("04-point-moves-and-key-poses.html", "🫰", "Session 4 · core", "Point moves and key poses", "Sorry Sorry, Gee, Gangnam Style, TT, Next Level and more: how to spot each one, and who made it.", "#FBBF24", '<span class="pill">drawn, named, credited</span>', ["2009 and a horse", "Held pictures", "Group moves"]),
 ("05-the-formation-lab.html", "🎛️", "Session 5 · lab night", "The formation lab", "Move seven people from one shape to another. See who runs, who nearly crashes and who cannot be seen, then repair it.", "#F87171", '<span class="pill amber">★ the lab</span>', ["Sight lines", "Walking speed", "Who goes where"]),
 ("06-covers-crews-and-credit.html", "🎬", "Session 6 · deeper", "Covers, crews and credit", "Random play dance, filming in public, who owns a dance, how to tell K-pop from hip-hop, and a fair showcase.", "#FB923C", '<span class="pill amber">🎟️ your showcase plan</span>', ["Random play dance", "Song, dance, people", "Guest manners"]),
]
_n = [("sorry_a",0),("gee_b",1),("rein",0),("tt",1),("next",0),("heart",1),("diag",0)]
strip = '<svg viewBox="0 0 980 216" role="img" aria-label="Seven dancers in a row, each in a different key pose: Sorry Sorry, Gee, Gangnam Style, TT, Next Level, finger heart and a matched chorus pose" style="width:100%;display:block">' + "".join(f'<g fill="none" stroke="{INK}" stroke-linecap="round" stroke-linejoin="round">{D(n,14+138*i,8,1.1,alt=bool(a))}</g><text x="{80+138*i}" y="202" text-anchor="middle" font-family="Inter,Helvetica,Arial,sans-serif" font-size="13.5" font-weight="700" fill="{DEEP}">{l}</text>' for i,((n,a),l) in enumerate(zip(_n,["Sorry, Sorry","Gee","Gangnam Style","TT","Next Level","Finger heart","One angle"]))) + "</svg>"
cards = "\n".join(f'''      <a class="course-card" href="courses/{f}" style="--diff:{c}">
        <span class="cicon">{i}</span>
        <span class="cnum">{n}</span>
        <h3>{t}</h3>
        <p>{d}</p>
        <span class="meta">{m}</span>
      </a>''' for f, i, n, t, d, c, m, _ in S)
def step(k): return f'<a class="pstep" href="courses/{S[k-1][0]}">{k}</a>'
arr = '<span class="parr">→</span>'
body = f'''<body>
<header class="masthead">
  <div class="wrap">
    <div class="eyebrow">Learn with Phoebe · Dance</div>
    <h1>Learn <span class="accent">K-pop Dance</span> with Phoebe</h1>
    <p class="sub">Seven people walk on, and for three minutes nobody bumps into anybody. How? Six illustrated sessions on the theory of K-pop dance for people who have never danced it: who built it, how the song decides the moves, why matching arms look so sharp, which point moves to know, and how a shape becomes another shape. In K-pop, the group is the dancer.</p>
    <div class="stats-row">
      <div class="stat"><b data-count="6">6</b><span>sessions</span></div>
      <div class="stat"><b data-count="9">9</b><span>famous moves by name</span></div>
      <div class="stat"><b data-count="6">6</b><span>shapes in the lab</span></div>
      <div class="stat"><b data-count="7">7</b><span>people to place</span></div>
      <div class="stat"><b data-count="45">45</b><span>min per session</span></div>
    </div>
  </div>
</header>
<main class="wrap">
  <section class="section">
    <div style="margin-top:28px;border:1px solid var(--hairline);border-radius:var(--radius);background:var(--indigo-50);padding:18px 18px 10px">{strip}</div>
  </section>
  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>The six sessions 🎧 <span style="font-size:.85rem;font-weight:600;color:var(--muted)">· from a club in Itaewon to a school hall</span></h2>
      <p class="plede">The running case is <strong>Juni, a constructed school librarian</strong>. Seven students have asked Juni to supervise a cover dance club, and there is a showcase in six weeks. Juni has never danced. Juni, the students and everything they write down are invented for teaching, and every page says so. The songs, the choreographers and the studies are real.</p>
      <p class="plede"><strong>Theory, not a dance class.</strong> You will understand K-pop dance and be able to try the basics. A web page cannot see you, so for technique find a teacher, and dance with other people.</p>
    </div>
    <div class="course-grid">
{cards}
    </div>
    <div class="diff-legend">
      <span><i style="background:#34D399"></i>foundations</span>
      <span><i style="background:#FBBF24"></i>core</span>
      <span><i style="background:#FB923C"></i>deeper</span>
      <span><i style="background:#F87171"></i>lab night</span>
    </div>
  </section>
  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Your passport 🎫</h2>
      <p class="plede">Clear all three quiz questions in a session and it gets stamped. Six stamps means you can say who made the dance, map a song, check an angle, name nine moves, change a shape without a crash, and put the right names on the screen. Stamps live in this browser only.</p>
    </div>
    <div class="pp-strip"></div>
  </section>
  <section class="section">
    <div class="paths">
      <h2>Choose your path 🗺️</h2>
      <p class="plede">Three doors onto the same stage.</p>
      <div class="path"><b>🎟️ I am going to a concert or a showcase soon</b>
        {step(1)}{arr}
        {step(4)}{arr}
        {step(6)}
        <span style="font-size:.82rem;color:var(--muted)">the story, the moves, the manners</span>
      </div>
      <div class="path"><b>🎛️ I have a group to organise</b>
        {step(2)}{arr}
        {step(3)}{arr}
        {step(5)}
        <span style="font-size:.82rem;color:var(--muted)">a count sheet, an angle check, a floor sheet</span>
      </div>
      <div class="path"><b>⭐ The whole show</b>
        {step(1)}{arr}{step(2)}{arr}{step(3)}{arr}{step(4)}{arr}{step(5)}{arr}{step(6)}
        <span style="font-size:.82rem;color:var(--muted)">from no idea to a fair showcase</span>
      </div>
    </div>
  </section>
  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>What is certain and what is argued 🧾</h2>
      <p class="plede">Some of this is well recorded and some is fan memory. Here is how solid each big claim is.</p>
    </div>
    <table class="clean">
      <tr><th>Claim</th><th>Status</th></tr>
      <tr><td>"K-pop began with Seo Taiji and Boys in 1992"</td><td><strong>Partly.</strong> A common starting point, but dancers were learning hip-hop in a Seoul club before that. Session 1</td></tr>
      <tr><td>"The members make up their own dances"</td><td><strong>Sometimes.</strong> Most routines in these sessions come from outside choreographers, often several. Sessions 1 and 4</td></tr>
      <tr><td>"The more exactly a group moves together, the more people enjoy it"</td><td><strong>Not that simple.</strong> A study found a link in two of four shows, and not always upwards. No music, and not K-pop. Session 3</td></tr>
      <tr><td>"Moving in time with others makes you feel closer"</td><td><strong>Supported, with limits.</strong> 264 students, one place, one short session. Session 3</td></tr>
      <tr><td>"One person invented the finger heart"</td><td><strong>Disputed.</strong> At least three claims. Session 4</td></tr>
      <tr><td>"If people keep colliding, they need more practice"</td><td><strong>Check the plan first.</strong> In the lab, only who goes where made the difference. Session 5</td></tr>
      <tr><td>"You can copyright a point move"</td><td><strong>Not one single movement</strong>, says the Korean guide. A creative sequence can be protected. Session 6</td></tr>
    </table>
  </section>
  <section class="section">
    <div class="not-this">
      <h3>If you wanted something else 🧭</h3>
      <table class="clean">
        <tr><th>If your question is</th><th>Go here instead</th></tr>
        <tr><td>I want someone to teach me to dance</td><td>a local teacher or studio; ask for a beginners' K-pop class</td></tr>
        <tr><td>I want the hip-hop underneath it</td><td><a href="https://phoebefu6.github.io/learn-hiphop-dance-with-phoebe/">Hip-hop Dance ↗</a></td></tr>
        <tr><td>I want to make my own routine</td><td><a href="https://phoebefu6.github.io/learn-choreography-with-phoebe/">Choreography ↗</a></td></tr>
        <tr><td>My legs give out before the chorus does</td><td><a href="https://phoebefu6.github.io/learn-strength-at-home-with-phoebe/">Strength at Home ↗</a></td></tr>
        <tr><td><strong>I want to understand what I am watching.</strong></td><td><strong>you are in the right place</strong></td></tr>
      </table>
    </div>
  </section>
  <section class="section mm-section">
    <h2>The knowledge map 🧠</h2>
    <p class="mm-lede">The whole path at a glance - hover a session to spotlight its concepts, click any node to jump in.</p>
    <div class="mm-wrap"><div id="mindmap"></div></div>
  </section>
  <footer class="pagefoot">
    <span>learn-kpop-dance-with-phoebe · by Phoebe Fu &nbsp;·&nbsp; 📚 <a href="https://phoebefu6.github.io/learn-with-phoebe/">Learn with Phoebe ↗</a></span>
    <span>Neighbours on the shelf: <a href="https://phoebefu6.github.io/learn-hiphop-dance-with-phoebe/">Hip-hop Dance ↗</a> &nbsp;·&nbsp; <a href="https://phoebefu6.github.io/learn-tiktok-dance-with-phoebe/">TikTok Dance ↗</a></span>
  </footer>
</main>
'''
labels = ["Where it\ncame from", "The song and\nthe point", "How the\nbody moves", "Point moves\nand key poses", "The formation\nlab", "Covers, crews\nand credit"]
mm = {"title": "K-pop\nDance", "centerColor": "#860061", "sessions": [
    {"label": labels[k], "href": "courses/" + s[0], "color": s[5],
     "concepts": [{"label": c, "href": "courses/" + s[0]} for c in s[7]]} for k, s in enumerate(S)]}
tail = f'''<script>
window.MINDMAP_DATA = {json.dumps(mm, indent=1, ensure_ascii=False)};
</script>
<script src="assets/mindmap.js?v=1"></script>
<script src="assets/app.js?v=1"></script>
</body>
</html>
'''
(R / "index.html").write_text(head + body + tail)
print("ok")
