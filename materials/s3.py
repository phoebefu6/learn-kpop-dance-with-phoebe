from pagelib import *
import math
L=65; gap=lambda d:2*L*math.sin(math.radians(d/2))
f1=fig("t3a",352,"Two rows of five dancers doing the same move. In the top row every arm is at a different angle. In the bottom row all the angles match.","THE SAME MOVE TWICE. WHICH ROW LOOKS SHARPER?",
 [D(n,180+118*i,46,.78) for i,n in enumerate(["diag_lo","diag","diag_hi","mid","diag_x"])]+[D("diag",180+118*i,184,.78,alt=True) for i in range(5)],
 [T("L",40,108,"Five people,"),T("L",40,125,"five angles"),T("B",40,246,"Five people,"),T("B",40,263,"one angle"),T("S",790,108,"good dancers,"),T("S",790,124,"one by one"),T("S",790,246,"one picture")],
 "Nobody in the bottom row is dancing better alone. They are only dancing the same.","cover the top row with your hand, then the bottom row")
def fan(x0,d):
    a=math.radians(35); b=a+math.radians(d); R=150
    p=lambda t,r=R:(x0+r*math.cos(t),212-r*math.sin(t)); q=p(a);w=p(b);m=p((a+b)/2,R+16)
    return [ln(f"M{x0} 212 L{w[0]:.1f} {w[1]:.1f}",SOFT,9),ln(f"M{x0} 212 L{q[0]:.1f} {q[1]:.1f}",PRI,9),f'<circle cx="{x0}" cy="212" r="7" fill="#FFFFFF"/>',f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="7" fill="{SKIN}"/>',f'<circle cx="{w[0]:.1f}" cy="{w[1]:.1f}" r="7" fill="{SKIN}"/>'],[T("V",x0+60,224,f"{d}°"),T("B",x0+60,68,f"{gap(d):.0f} cm apart")]
fa=[fan(60+275*i,d) for i,d in enumerate((5,10,20))]
f2=fig("t3b",272,"Two arms that differ by 5, 10 and 20 degrees. With an arm of 65 centimetres the hands are 6, 11 and 23 centimetres apart.","A SMALL MISTAKE AT THE SHOULDER IS A BIG ONE AT THE HAND",
 [s for a in fa for s in a[0]],[t for a in fa for t in a[1]],
 "Geometry for an arm of 65 cm from shoulder to hand. A longer arm makes a wider gap.","agree on the angle and the hands look after themselves")
W=360
def pos(u,sh):
    b=int(u); f=u-b; e=min(1,f/(.28 if sh else 1)); e=e*e*(3-2*e); lv=[0,1,.25,.85,.1]; return lv[b]+(lv[b+1]-lv[b])*e
cv=lambda x0,sh:"M"+" L".join(f"{x0+W*k/160:.1f} {190-112*pos(min(3.999,k/40),sh):.1f}" for k in range(161))
f3=fig("t3c",270,"Two curves of a hand moving to four positions. On the left the hand arrives early and waits. On the right it drifts all the way to the next beat.","SHARP IS NOT FASTER MUSIC. IT IS ARRIVING EARLY AND WAITING.",
 [box(40,48,W+20,160,TINT,PRI),box(460,48,W+20,160,CLAYT,CLAY)]+[ln(f"M{x0+90*i} 58 V200",SOFT,1.6,dash=True) for x0 in (50,470) for i in range(5)]+[ln(cv(50,True),PRI,4),ln(cv(470,False),CLAY,4)],
 [T("A",230,228,"sharp: move, stop, wait","middle"),T("B",650,228,"soft: always travelling","middle")],
 "Illustration. Dashed lines are beats, height is where the hand is. Both hands visit the same places.","most of the sharpness is in the part where nothing happens")
f4=fig("t3d",300,"Seven dancers on three levels: two kneeling in front, two in a half squat, three standing tall behind.","THREE LEVELS: HOW SEVEN PEOPLE FIT IN ONE PICTURE",
 [box(34,44,812,196,TINT,PRI)]+[D("high",250+135*i,48,.94,alt=True,ground=False) for i in range(3)]+[D("mid",104,66,.94,ground=False),D("mid",666,66,.94,ground=False)]+[D("kneel",324,98,.86,ground=False),D("kneel",459,98,.86,ground=False)],
 [T("L",160,260,"Middle: knees half bent","middle"),T("L",441,260,"High behind, low in front","middle"),T("L",722,260,"Middle: knees half bent","middle")],
 "Height goes up as you go back. Group photographs use the same trick.","levels are the cheapest way to stop someone being hidden")
def grp(x,y,same,seat):
    P=(["mid"]*3 if same else ["mid","high","diag"]); return [D(p,x+62*i,y,.5,alt=i==1) for i,p in enumerate(P)]
f5=fig("t3e",330,"The four groups in a study in Brazil. Same moves and full body. Different moves and full body. Same moves, seated hand gestures. Different moves, seated hand gestures.","ONE STUDY, FOUR WAYS TO DANCE IN THREES",
 [box(150,62,300,104,TINT,PRI),box(470,62,300,104,"#FFFFFF",SOFT),box(150,178,300,104,TINT,PRI),box(470,178,300,104,"#FFFFFF",SOFT)]+grp(208,74,True,0)+grp(528,74,False,0)+[c for x0,same in ((208,True),(528,False)) for i in range(3) for c in (box(x0+62*i+12,214,36,44,CLAYT,CLAYI,4),D({**__import__("build_rig").POSES["mid" if same else ["mid","high","diag"][i]],"hip":[60,104],"feet":[[46,145],[74,145]],"hands":[[46,70],[84,56]] if same else [[[46,70],[84,56]],[[34,60],[86,40]],[[60,58],[64,74]]][i]},x0+62*i,192,.5,alt=i==1,ground=False))],
 [T("L",300,56,"Same moves, same time","middle"),T("L",620,56,"Different moves, same time","middle"),T("L",40,110,"Standing,"),T("S",40,126,"whole body"),T("L",40,226,"Sitting,"),T("S",40,242,"hands only")],
 "Tarr and colleagues, 2015: 264 school students, about 15 years old, one island in Brazil.","both being in time and working hard made a difference, each on its own")
cx,cy,R=190,146,92
f6=fig("t3f",294,"A dancer inside a clock face. One hand points to about one o'clock and the other is bent towards nine o'clock.","NAME THE ANGLE WITH A CLOCK",
 [f'<circle cx="{cx}" cy="{cy}" r="{R+12}" fill="{TINT}" stroke="{PRI}"/>',D("diag",cx-60*.92,64,.92,ground=False)]+[box(400,56+44*i,440,36,(TINT,"#FFFFFF")[i%2],SOFT,8) for i in range(4)],
 [T("A",cx+R*math.sin(math.radians(30*h)),cy-R*math.cos(math.radians(30*h))+4,str(h),"middle") for h in range(1,13) if h not in (5,6,7)]+[T("A",416,79+44*i,a) for i,a in enumerate(["RIGHT ARM","LEFT ARM","KNEES","EYES"])]+[T("S",520,79+44*i,a) for i,a in enumerate(["hand at 1 o'clock, elbow at 3","elbow at 9 o'clock, hand straight down","half bent, over the toes","front, over the heads of the audience"])],
 "Left and right here are as you see them on the page. Agree on this in your club before you start.","four lines that seven people can check without a teacher")
page(3,'How the <span class="accent">body moves</span>',
 "The body theory of K-pop dance: matching angles, sharp stops, three levels, facial expression, singing while dancing, and what peer-reviewed studies say about moving in time together.",
 "Angles, stops and levels: what makes seven people look like one, and what the studies say.",
 "Angles, stops and levels: how seven people look like one.",
 "Koreans have a word for a group so exact that it seems to cut the air: <strong>kalgunmu</strong> (knife-like group dance). It sounds like magic. It is mostly angles, stopping and a great deal of checking.",
 "Room to lift both arms","Angles, stops, levels","an angle check",
 "Week three. Juni (constructed) films the club doing one eight. Every student is good. Together they look like a shelf of books that nobody has straightened. Juni pauses the video, holds a ruler to the screen, and finds seven arms at seven angles.",
 "Lift your arms only as high as feels comfortable, and warm up for at least six minutes first. Stop if a shoulder, knee or back hurts. Sharp does not mean hard: do not throw your joints to the end of their range.",
 "A way to name an angle so that everyone copies it, a clear idea of what a stop is, and an honest reading of three studies on moving together.",
 part(1,"kalgunmu, angles","Seven arms, one angle",
  "The Korea Herald explains the word as a mix of \"knife\" and \"group dance\", and says that Infinite and Teen Top, who both began in 2010, are often credited with making it popular.",f1,
  card("The gap you can see from the back row",3,[f2.strip(),'Ten degrees is hard to feel in your own shoulder. At the end of the arm it is eleven centimetres. That is why groups rehearse in front of a mirror or a camera. L of Infinite has described going through practice video frame by frame.'],open_=True),
  card("Is perfect always better?",3,['Not everybody wants a knife. The same newspaper wrote in 2026 that many girl groups were choosing looser dances that show each person, while many boy groups went the other way, towards harder and tighter ones. The short phone video is one reason given: it rewards a single person who stands out.','So treat exactness as a choice. For a first showcase, matching the arms in the chorus is plenty.'],live=False))+
 part(2,"stops, isolation and levels","Stopping is a skill",
  "Ask beginners to look sharper and they go faster. Then they are early, and tired.",f3,
  card("Arrive, then wait",3,['A sharp move reaches its place before the next beat and holds it. The eye gets time to see the shape. A soft move is still travelling, so the eye never gets a clear picture. Good routines use both: soft in the verse, sharp in the chorus.','Holding the rest of the body still while one part moves is called <strong>isolation</strong>. It is taught in <a href="https://phoebefu6.github.io/learn-hiphop-dance-with-phoebe/courses/03-how-the-body-moves.html">Hip-hop Dance, session 3</a>.']),
  card("Levels, faces and breath",3,[f4.strip(),'<strong>Faces count.</strong> A change of expression is planned like a step: where to look, and when to smile. <strong>So does breath.</strong> In a small student thesis, eight musical theatre students sang and danced at the same time, and for most of them it was moderate exercise. If your club sings live, give the long notes to someone who is standing still.']))+
 part(3,"what studies say about moving together","Does moving together bring people together?",
  "Every dance teacher says yes. Science says: probably, a little, in some conditions. Here is what was really tested.",f5,
  card("Dancing in threes",3,['In 2015 Bronwyn Tarr and colleagues published a study of 264 school students in Brazil. Groups of three did either the same moves or different moves, either standing or sitting. Those who moved in time with each other felt closer to their group afterwards, and a pressure cuff hurt them less. Working harder had the same two effects, separately.','It was one place, one age and one short session. It is still a good sign for a school club: you do not need to be skilled. You need to do the same thing at the same time.']),
  card("Watching is less simple",3,['In 2017 Staci Vicary and colleagues measured ten dancers and 83 people who watched them over four shows. How closely the dancers moved together did predict how much people enjoyed it, but only in two of the four shows, and not always in the same direction. The authors say that they cannot claim that more togetherness means more enjoyment. There was also no music.','A third study, in 2020, used computer figures. People judged groups that moved in unison to be closer to each other, and stronger, than groups whose moves were only coordinated. So unison seems to say "we belong together". Whether it is more fun to watch is another question.']),
  real("The school photograph.","Think of any class photograph. Tall people at the back, small ones in front, somebody on one knee, everyone looking the same way. The photographer used levels, angles and focus. K-pop does that too, then changes the photograph every four seconds."))+
 demo("Check the angles","Juni uses a clock face, so nobody has to say \"a bit higher\". You need a phone and one to seven people.",f6,
  [("Choose one picture.","Pick the moment in the chorus where everyone holds still.","Juni's choice","chorus, eight 13, count 4: one arm high, one arm down"),
   ("Name it with a clock.","Hands and elbows, as seen by the audience.","clock words","RIGHT ARM: hand at 1, elbow at 3\nLEFT ARM: elbow at 9, hand straight down"),
   ("Film from the front.","Put the phone at chest height, far enough back to see everyone.","settings","phone on a chair, 5 metres away, nobody zooms"),
   ("Freeze and compare.","Pause on the count. Who is different? Say the number, not \"wrong\".","first check (constructed)","1: 1 o'clock   2: 1   3: 2   4: 1   5: 12   6: 1   7: 2"),
   ("Fix one thing.","One angle, four tries, then film again.","second check","1: 1   2: 1   3: 1   4: 1   5: 1   6: 1   7: 2"),
   ("Now yours.","One picture, checked twice.","your angle check","MOMENT: ____________________\nRIGHT ARM: hand at ____  elbow at ____\nLEFT ARM:  hand at ____  elbow at ____\nFIRST FILM, WHO DIFFERS: ______________\nSECOND FILM, WHO DIFFERS: _____________")],
  tip("Match the arms first.","Feet are hard to see from row ten. Arms are not. If you have time to fix only one thing, fix the highest hand in the chorus.")),
 [("Make three stops.","Put on a slow song. Arrive on 1, 3 and 5, and hold each place until the next."),("Measure yourself.","Photograph your arm at what feels like two o'clock. Where is it really?"),("Find the levels.","Pause any group video. Who is low, middle and high?"),("Say one kind thing.","Tell someone in your group which of their moves you use as a guide.")],
 [("Two arms of 65 cm differ by ten degrees. How far apart are the hands?",["About 1 cm","About 50 cm","They touch","About 11 cm"],3,"Twice 65 times the sine of five degrees is 11.3 cm. You can see that from the back of a hall."),
  ("What makes a move look sharp?",["It reaches its place early and waits there","The music is louder","It never stops","The dancer is stronger"],0,"The hold gives the eye time to see the shape."),
  ("What did the 2017 study of ten dancers show?",["Perfect unison is always more enjoyable","Audiences cannot see dancers moving together","Togetherness predicted enjoyment in some shows, and not always upwards","Music matters more than movement"],2,"The link appeared in two of four shows. The authors did not claim that more unison means more enjoyment.")],
 [(1,"The Korea Herald, on kalgunmu","The word, Infinite and Teen Top, checking video"),(1,"The Korea Herald, 2026","Tighter boy groups, looser girl groups"),(1,"Tarr, Launay, Cohen and Dunbar 2015, Biology Letters","264 students; same moves together; closeness and pain"),(1,"Vicary et al. 2017, PLOS ONE","10 dancers, 83 spectators, mixed results"),(1,"Lee, Launay and Stewart 2020 (abstract)","Computer figures in unison look closer and stronger"),(0,"Pittman 2019, Trinity Laban thesis","Eight students singing and dancing (search extract)")],
 [("Kalgunmu","Knife-like group dance."),("Angles","10 degrees is 11 cm at the hand."),("Sharp","Arrive early, then wait."),("Levels","Low in front, high behind."),("The clock","Name the hour, not \"higher\"."),("Evidence","Moving together bonds dancers. For watchers it is mixed.")],
 "You can see why a picture works. Session 4 gives you nine famous ones: what they look like, which song they come from, and who made them.")
