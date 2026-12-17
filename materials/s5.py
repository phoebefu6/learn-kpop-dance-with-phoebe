from pagelib import *
from stagefig import plan, places, assign, quick, pt, deck, dot
import math
# view of a shape from the middle seat, same camera idea as the lab
def seat_view(P,x0,y0,f,pose="stand"):
    o=[];t=[]
    for i,(x,y) in sorted(enumerate(P),key=lambda p:-p[1][1]):
        d=y+5; s=f*1.65/d/145; gx=x0+f*x/d; gy=y0+f*2.2/d
        o.append(D(pose,gx-60*s,gy-152*s,s,alt=i%2==1,ground=False)); t.append((gx,gy,i))
    return o,t
DI=places("diamond",7); k=15.5; sx,sy=170,149+0
pl,tl=plan(170,44+6*k,k,DI,r=7,hollow=(3,6)); tl=[(a,x,y-1.5,s,m) for a,x,y,s,m in tl]
seat=(170,44+11*k)
vs,_=seat_view(DI,588,34,520)
f1=fig("t5a",288,"Left: a diamond seen from above with a seat in the middle of the front row. A straight line from the seat passes through number 1 and reaches numbers 4 and 7 behind. Right: what that seat sees. Two dancers are covered.","WHY SOMEBODY DISAPPEARS: ONE STRAIGHT LINE",
 pl[:1]+[ln(f"M{seat[0]} {seat[1]-9} V48",CLAY,2,dash=True)]+pl[1:]+[f'<circle cx="{seat[0]}" cy="{seat[1]:.1f}" r="7" fill="{CLAY}" stroke="{CLAYI}"/>',box(330,44,516,190,CLAYT,CLAY)]+vs,
 tl+[T("B",186,seat[1]+4,"your seat"),T("B",588,252,"What the seat sees: most of 4 and 7 is covered","middle"),T("S",170,252,"seen from above","middle")],
 "Constructed stage: 8 by 6 metres, seat 5 metres from the front edge. Same shape on both sides.","move one step sideways, and the person comes back")
L=quick("line","diagonal",7,"short","middle",8,100)["long"]
TE=(100,130,160); CO=(8,4,2)
f2=fig("t5b",268,"Speed needed to walk 3.2 metres in 8, 4 or 2 counts at 100, 130 and 160 beats a minute. With two counts every tempo is faster than a normal walk.","SAME WALK, 3.2 METRES. HOW FAST IS THAT?",
 [box(200+170*c,66+50*r,160,42,(CLAY if (v:=L*t/60/n)>1.43 else TINT),(CLAYI if v>1.43 else PRI),8) for r,n in enumerate(CO) for c,t in enumerate(TE)]+[D("go_a",734,72,.9)],
 [T("L",280+170*c,58,f"{t} beats a minute","middle") for c,t in enumerate(TE)]+[T("L",40,92+50*r,f"{n} counts to move") for r,n in enumerate(CO)]+[T("W" if L*t/60/n>1.43 else "A",280+170*c,92+50*r,f"{L*t/60/n:.2f} m/s","middle") for r,n in enumerate(CO) for c,t in enumerate(TE)]+[T("S",40,230,"Blue boxes are quicker than 1.43 metres a second, the fastest average for normal walking in a large review.")],
 "The walk is the longest one when a line of seven becomes a diagonal in the lab.","halving the counts doubles the speed, and the song does not care")
A,B=places("line",7),places("vee",7); qn,qs=assign(A,B,"number"),assign(A,B,"short")
p1,t1=plan(236,222,27,A,B,qn,r=10); p2,t2=plan(644,222,27,A,B,qs,r=10)
n_=quick("line","vee",7,"number","middle",8,100); s_=quick("line","vee",7,"short","middle",8,100)
f3=fig("t5c",302,"Two plans of a line becoming an arrow. On the left everybody goes to their own place number and the paths cross. On the right everybody takes the shortest total walk and no paths cross.","THE SAME CHANGE, TWO WAYS TO SEND PEOPLE",
 p1+p2,t1+t2+[T("L",236,54,"Own place number","middle"),T("L",644,54,"Shortest walks","middle"),T("B",236,244,f"{n_['total']:.1f} m of walking, {n_['near']} near misses","middle"),T("A",644,244,f"{s_['total']:.1f} m of walking, no near misses","middle"),T("S",236,262,"1 walks from the far left to the tip","middle"),T("S",644,262,"4 is already in the middle and steps forward","middle")],
 "Small circles show the start. Numbers are people. Computed by the lab.","nobody danced better on the right, they were only sent to better places")
f4=fig("t5d",276,"Time in the centre over five shapes. With own place number, person 1 has three eights and person 4 has two. With shortest walks, person 4 has all five.","THE PRICE OF SHORT WALKS: ONE PERSON KEEPS THE CENTRE",
 [box(x0+50*i,204-26*v-(0 if v else 3),40,26*v or 3,(PRI if x0<400 else CLAY),(DEEP if x0<400 else CLAYI),4) for x0,r in ((70,n_),(490,s_)) for i,v in enumerate(r["centre"])]+[ln("M60 206 H424",INK,2),ln("M480 206 H844",INK,2)],
 [T("L",242,60,"Own place number","middle"),T("L",662,60,"Shortest walks","middle")]+[T("S",x0+20+50*i,222,f"No. {i+1}","middle") for x0 in (70,490) for i in range(7)]+[T("W",x0+20+50*i,200,str(v),"middle") for x0,r in ((70,n_),(490,s_)) for i,v in enumerate(r["centre"]) if v]+[T("S",40,242,"Eights in the centre over line, arrow, arrow, circle, line, as counted by the lab.")],
 "In the lab's 60 possible changes of shape, short walks gave one person every centre 41 times.","fair and efficient are two different plans, and you have to choose")
k2=30; pj,tj=plan(260,236,k2,B,r=12)
f5=fig("t5e",290,"A floor sheet. The stage is drawn from above with metre marks along the front edge, zero in the middle. Seven numbered people stand in an arrow. A list gives each person's place.","A FLOOR SHEET THAT ANYONE CAN READ",
 pj[:1]+[ln(f"M{260+k2*m} 236 V228",MID,2) for m in range(-4,5)]+[ln(f"M{260+k2*m} 60 V226",FAINT,1.2) for m in range(-3,4)]+pj[1:]+[box(440,50+29*i,400,25,(TINT,"#FFFFFF")[i%2],SOFT,5) for i in range(7)],
 tj+[T("S",260+k2*m,250,str(abs(m)),"middle") for m in range(-4,5)]+[T("A",454,67+29*i,f"No. {i+1}") for i in range(7)]+[T("S",510,67+29*i,(f"{abs(x):.1f} m {'left' if x<0 else 'right'}" if x else "middle")+f", {y:.1f} m from the front edge") for i,(x,y) in enumerate(B)],
 "Metres from the middle, as the audience sees it. Some real stages have small numbers along the front edge.","start with a piece of tape on the zero")
bench='''
  <section class="section" id="bench">
    <div class="section-kicker">
      <span class="klabel">The lab</span>
      <h2>Move seven people without a crash</h2>
    </div>
    <p class="lede">Choose a rung and press Play. The group holds the first shape for one eight, walks to the next shape, and holds that. On the left you see what one seat sees. On the right you see the stage from above. Then change anything.</p>
    <div id="dl-bench" class="dl-bench"><p class="dl-note">The lab needs JavaScript to run.</p></div>
  </section>
'''
page(5,'The <span class="accent">formation lab</span>',
 "An interactive K-pop formation lab: move five or seven dancers between shapes, see the longest walk and the speed it needs, find near misses and hidden members, and compare two ways of assigning places.",
 "Move seven dancers between shapes and see who runs, who nearly crashes and who is hidden.",
 "Who runs, who nearly crashes, and who cannot be seen.",
 "In a K-pop routine the hardest step is often an ordinary walk. Seven people leave seven places and arrive in seven others, in time, without looking down. Tonight you plan that walk with a calculator that can dance.",
 "Sound on, if you can","Seeing, walking, choosing","a floor sheet",
 "Week five. At the pre-chorus the club has to go from a line into an arrow. Number 3 and number 4 (constructed, like all of the club and Juni) bump shoulders every single time. They have started to apologise in advance. Juni suspects that the problem is the plan, not the people.",
 "The sound starts at a moderate level, so check your volume first. If you try a change of shape in a real room, walk it slowly without music first, clear the floor of bags, and agree on a word that means stop.",
 "A way to test any change of shape before anyone moves, the reason why people collide, and a floor sheet that your group can pin to the wall.",
 part(1,"sight lines","Can everyone be seen?",
  "Someone in the audience has one seat. From that seat a person in front can cover a person behind.",f1,
  card("Two repairs, both cheap",3,['If three people stand on one straight line from the eye, you see one of them. The diamond looks lovely from above, and from the middle seat it hides two of its seven members.','First repair: <strong>shift sideways</strong>, so that people at the back look through the gaps, as in two rows. Second repair: <strong>change level</strong>, as in session 3. The front kneels and the back stands tall. Choreographers sometimes hide a person on purpose, so that they can appear.'],open_=True),
  card("Every seat is different",2,['A shape that is clear from the middle can hide someone from the side. In the lab, load rung 1 and change the seat to the far left. Number 5 goes missing, though everyone was fine before. Cameras have the same problem, and a video has only one seat.'],live=False))+
 part(2,"distance, counts and speed","Can everyone get there?",
  "A change of shape has a length in metres and a time in counts. Divide one by the other and you have a speed.",f2,
  card("What is a normal walk?",3,['In 2011 Richard Bohannon and Williams Andrews combined 41 studies, with 23,111 healthy adults. Average normal walking speed ran from 0.94 metres a second, for women over eighty, to 1.43, for men in their forties. The authors add that the figures may not fit very short walks or walks with a turn, and a stage has both.','So the lab uses 1.43 as a warning line, not as a limit. You can go faster. You will just be running, and a run has to look like part of the dance.']),
  card("Use the whole eight",2,['If a change is too fast, you have three choices: more counts, nearer places or a slower song. The song is usually fixed. Beginners often wait for the last two counts and then rush. Start on count 1 and the same walk needs a quarter of the speed.']))+bench+
 part(3,"who goes where","The plan causes the crash",
  "The line and the arrow are the same in both pictures below. The music is the same too. Only the answer to \"who goes where?\" is different.",f3,
  card("Why short walks do not cross",3,['Suppose two straight paths cross. Swap the two people\'s targets, and both paths together become shorter. So the plan with the least walking in total can never contain a crossing. That is geometry, and it is true for any two shapes.','People can still pass close to each other without crossing. In the lab\'s 60 changes of shape it never happened with short walks: the closest pair stayed 0.67 metres apart. With fixed place numbers, 36 of the 60 had a near miss.'],open_=True),
  card("But who gets the middle?",3,[f4.strip(),'Short walks have a side effect. The person who starts in the middle tends to stay there. If you want everyone to have a turn, somebody has to walk further. Real choreography spends steps on this all the time. The lab also shows that the shortest total is not always kindest to the person with the longest walk: from two rows to a diagonal, one person walks a little further than they would with fixed numbers.']),
  card("What the lab cannot show you",2,['Real dancers curve, turn, dance while they travel and make eye contact. The lab walks in straight lines at one speed. The stage, the shapes, the half-metre bodies and the 0.6 metre near-miss line are constructed. Distances, times and sight lines are exact for that stage.'],live=False),
  real("The airport queue.","Two queues at an airport merge into one. Nobody collides, because everyone takes the nearest free place. Now imagine that each person had to find the spot with their own seat number on it. That is what the club was doing."))+
 demo("Draw a floor sheet","You need paper, tape and a space. Juni uses the hall stage, which is 8 metres by 6.",f5,
  [("Load rung 3, then rung 5.","Same line, same arrow, same counts. Write down both results.","Juni's lab notes","Rung 3, own number:    17.9 m, 5 near misses\nRung 5, shortest walk:  6.2 m, 0 near misses"),
   ("Mark the zero.","Put a cross of tape at the middle of the front edge, and small marks every metre.","on the floor","tape: 0 in the middle, then 1, 2, 3, 4 on both sides"),
   ("Give every person a place.","Say it in metres from the middle and from the front edge.","places","No. 4 -> tip of the arrow: middle, 1.0 m from the front\nNo. 3 -> 1.1 m left, 1.9 m   No. 5 -> 1.1 m right, 1.9 m"),
   ("Walk it without music.","Slowly. Then count aloud. Then add arms.","three tries (constructed)","slow: fine   counted: fine   with arms: No. 2 forgot"),
   ("Check the seat.","Sit in the middle of the front row, then at the far end. Who is missing?","seat check","middle: all seven   far left: all seven"),
   ("Now yours.","One change of shape. Any number of people; coins on a table will do.","your floor sheet","FROM: ____________  TO: ____________\nCOUNTS: ____  TEMPO: ____\nLONGEST WALK: ____ m  = ____ m a second\nANYONE CLOSER THAN AN ARM? ________\nHIDDEN FROM THE MIDDLE SEAT: ______\nWHO IS IN THE MIDDLE THIS TIME: ____")],
  tip("No. 3 and No. 4 never bumped again.","Juni did not ask them to be more careful. Juni sent number 4 straight forward and left number 3 almost where they were. It took one minute.")),
 [("Break the lab.","Find a change with a near miss, then repair it by changing only one control."),("Try both seats.","Load two rows. Who disappears from the far left?"),("Use coins.","Put seven coins in a line on a table and move them into a circle with the least sliding."),("Watch feet.","In a fixed-camera practice video, follow one member for a whole chorus. How many metres do they travel?")],
 [("Two people keep colliding in a change of shape. What should you check first?",["Who is sent to which place","Their shoes","The volume of the music","Their height"],0,"In the lab the same two shapes gave five near misses or none, depending only on who went where."),
  ("A walk of 3.2 metres has to fit in fewer counts: 2 instead of 8. What happens to the speed?",["It stays the same","It halves","It becomes four times as high","It doubles"],2,"A quarter of the time means four times the speed."),
  ("What is the side effect of always choosing the shortest walks?",["People cross more often","The same person tends to stay in the centre","Everyone is hidden","The song gets faster"],1,"The person who starts in the middle is usually nearest to the next middle. Sharing the centre costs extra steps.")],
 [(1,"Bohannon and Williams Andrews 2011 (abstract)","41 studies, 23,111 adults; 94 to 143 cm a second"),(1,"The Korea Times, September 2026","Performance directors plan formations and what the audience sees"),(1,"Geometry","Distance, time, sight lines; why least walking has no crossings"),(0,"The lab","Constructed stage and shapes, checked by a second program on 14,688 settings"),(0,"A working dancer's guide to new stages","Small numbers along the front edge (search extract)")],
 [("Hidden","Two people on one line from the eye."),("Speed","Metres divided by seconds."),("1.43 m/s","The quickest average normal walk."),("Crossing paths","Swap two people and they go."),("The centre","Short walks keep one person there."),("Floor sheet","Number, metres left or right, metres back.")],
 "The club can change shape without a crash. Session 6 takes it out of the library: the showcase, filming, permission, and how to be a good guest in K-pop.",
 scripts="".join(f'<script src="../assets/{f}?v={V}"></script>\n' for f in ("dance-poses.js","dance-rig.js","dance-beat.js","dl-live.js")))
