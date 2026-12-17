from pagelib import *
from build_rig import POSES
def mix(a,b,t):
    a,b=POSES[a],POSES[b]; m=lambda x,y:[m(p,q) for p,q in zip(x,y)] if isinstance(x,list) else x+(y-x)*t
    return {**a,**{k:m(a[k],b[k]) for k in ("hip","hands","feet","lean","head")}}
SEC=[("Intro",2,40),("Verse",6,62),("Pre-chorus",4,92),("Chorus",8,132),("Verse",4,70),("Pre-chorus",4,96),("Chorus",8,132),("Break",4,118),("Last chorus",8,142)]
assert sum(n for _,n,_ in SEC)==48
x=40;k=800/48;sh=[];tx=[]
for a,n,h in SEC:
    c="horus" in a and "Pre" not in a
    sh.append(box(x+1,214-h,n*k-2,h,PRI if c else CLAY if a=="Break" else TINT,DEEP if c else CLAYI if a=="Break" else SOFT,4))
    tx+= [T("W" if c or a=="Break" else "S",x+n*k/2,206,a,"middle"),T("S",x+n*k/2,232,str(n),"middle")]; x+=n*k
at=lambda e:40+e*k
f1=fig("t2a",288,"A map of a constructed song of 48 eights. Intro 2, verse 6, pre-chorus 4, chorus 8, verse 4, pre-chorus 4, chorus 8, break 4, last chorus 8. The choruses are tallest.","ONE SONG, 48 EIGHTS: WHERE THE DANCE GETS BIG",
 sh+[ln("M36 214 H844",INK,2)],tx+[T("A",at(16),74,"point move","middle"),T("A",at(32),74,"point move","middle"),T("A",at(44),64,"point move","middle"),T("L",40,252,"Numbers are eights. At 120 beats a minute one eight lasts 4 seconds, so this song lasts 3 minutes 12.")],
 "Constructed map. Height is a drawing of energy, not a measurement.","the three choruses fill 24 of the 48 eights, so half of the dancing is something you meet again")
seq=["sorry_a",mix("sorry_a","sorry_b",.5),"sorry_b",mix("sorry_a","sorry_b",.5)]
f2=fig("t2b",292,"One eight of the Sorry, Sorry hand rub. Count 1 hands left, count 3 middle, count 5 right, count 7 middle again.","A POINT MOVE IS SMALL ENOUGH TO FIT IN ONE EIGHT",
 [box(34+206*i,44,194,166,(TINT,CLAYT)[i%2],(PRI,CLAY)[i%2]) for i in range(4)]+[D(p,76+206*i,46,.96,alt=i%2==1) for i,p in enumerate(seq)]+[f'<circle cx="{80+103*i}" cy="234" r="13" fill="{PRI if i%2==0 else "#FFFFFF"}" stroke="{PRI}"/>' for i in range(8)],
 [T("W" if i%2==0 else "A",80+103*i,238.5,str(i+1),"middle") for i in range(8)],
 "The hands rub all the way across in four counts and come back in four. Drawn from a dance teacher's guide.","learn one eight and you can join in three times in a song")
rw=[("Double-time",16,"every quarter second",PRI),("Normal",8,"every half second",PRI),("Half-time",4,"once a second",CLAY)]
f3=fig("t2c",268,"The same eight counts with three speeds of movement: double-time sixteen moves, normal eight moves, half-time four moves.","THE BEAT STAYS THE SAME. THE BODY CHANGES GEAR.",
 [ln(f"M{240+60*i} 50 V216",FAINT,1.8) for i in range(9)]+[f'<circle cx="{240+480/n*j}" cy="{84+50*r}" r="{(7,10,13)[r]}" fill="{c}" stroke="{DEEP if c==PRI else CLAYI}"/>' for r,(a,n,b,c) in enumerate(rw) for j in range(n)],
 [T("L",40,82+50*r,a) for r,(a,n,b,c) in enumerate(rw)]+[T("S",40,98+50*r,f"{n} moves in one eight") for r,(a,n,b,c) in enumerate(rw)]+[T("S",740,88+50*r,b) for r,(a,n,b,c) in enumerate(rw)]+[T("A",240+60*i,228,str(i+1),"middle") for i in range(8)],
 "Times are for 120 beats a minute. Thin lines are the beats.","when a fast song suddenly feels heavy, look for half-time before you blame the tempo")
def grid(x0,on): return [f'<circle cx="{x0+26*c}" cy="{76+19*r}" r="7" fill="{PRI if on(r,c) else "#FFFFFF"}" stroke="{DEEP if on(r,c) else SOFT}" stroke-width="1.6"/>' for r in range(7) for c in range(8)]
f4=fig("t2d",268,"Three ways for seven people to share eight counts. All together: every dot filled. A wave: each person starts one count after the last. One voice: only one person moves.","SEVEN PEOPLE, EIGHT COUNTS, THREE WAYS TO SHARE THEM",
 grid(74,lambda r,c:True)+grid(350,lambda r,c:c in (r,r+1))+grid(626,lambda r,c:r==3),
 [T("L",165,222,"All together","middle"),T("L",441,222,"A wave","middle"),T("L",717,222,"One voice","middle"),T("S",165,58,"counts 1 to 8","middle"),T("S",441,58,"counts 1 to 8","middle"),T("S",717,58,"counts 1 to 8","middle")]+[T("S",44,80+19*r,str(r+1)) for r in range(7)],
 "Each row is one person, each column one count. A filled dot means that person is moving.","the third picture is how a killing part works: six people make one person visible")
sr=[("EIGHT","SONG","WHAT THE BODY DOES","SHAPE"),("1 - 2","intro","walk in, heads down","line"),("3 - 8","verse 1","small steps, one voice at a time","two rows"),("9 - 12","pre-chorus","arms grow, counts 5 to 8: move","two rows to arrow"),("13 - 20","chorus","POINT MOVE, all together","arrow")]
X=[58,150,270,586]
f5=fig("t2e",270,"A count sheet with four columns: eight, song, what the body does, shape. Four rows filled in from intro to chorus.","A COUNT SHEET: THE WHOLE DANCE ON ONE PAGE",
 [box(40,46,800,32,DEEP,DEEP,8)]+[box(40,82+36*i,800,32,(TINT,"#FFFFFF")[i%2] if i<3 else CLAYT,SOFT if i<3 else CLAY,8) for i in range(4)],
 [T("W" if r==0 else ("B" if r==4 else ("A" if c==0 else "S")),X[c],(67 if r==0 else 103+36*(r-1)),v) for r,row in enumerate(sr) for c,v in enumerate(row)],
 "Juni's sheet (constructed), first twenty eights. The last column is what most beginners forget to write.","four columns, and the fourth is where people bump into each other")
page(2,'The song and <span class="accent">the point</span>',
 "How a K-pop song shapes its dance: intro, verse, pre-chorus, chorus, dance break and ending, where the point move lands, double-time and half-time, the killing part, and how to write a count sheet.",
 "Song map, point move, half-time, killing part: how the music decides what K-pop dancers do.",
 "How the song decides what the dancers do.",
 "Here is a small surprise. When the music is at its biggest, the dance is often at its simplest. Tonight you learn why, how to hear the gears change, and how to put a three-minute dance on one sheet of paper.",
 "Sound on if you can","Map, gears, sharing","a count sheet",
 "It is week two. Juni (constructed) has watched the students' chosen song nine times and still loses their place. The students say \"it is the bit after the bit\". Juni is a librarian. This is a cataloguing problem, and they know how to solve those.",
 "Tonight is mostly listening and writing. If you try the hand rub, keep your knees soft and comfortable, and stop if your back or knees complain.",
 "A map you can draw for any K-pop song, the place where the point move lands, and a count sheet that tells seven people where to be.",
 part(1,"song sections and the point move","The map, and the eight everyone learns",
  "Most K-pop songs are built from sections that return. The dance follows them: small in the verse, rising in the pre-chorus, and then the part that everybody remembers.",f1,
  card("The point move",3,[f2.strip(),'In Korean this is <strong>pointeu anmu</strong> (point choreography): the most recognisable move of the dance, usually in the chorus and often tied to the words. It is short and it repeats. Groups teach it on television, and fans learn it from a phone.','So it has to be simple. A chorus that only professionals can do would leave nobody to join in.'],open_=True),
  card("How moves come out of words",2,['The choreographer May J. Lee told <em>The Korea Herald</em> in 2018 that makers begin by acting out the lyrics, then turn those gestures into bigger movement. She also said that one dance is often put together from pieces by several people. That is one reason why a K-pop routine can change style every few seconds.']))+
 part(2,"tempo, double-time and half-time","Changing gear without changing speed",
  "Counts of eight are the same here as in other dance styles. If they are new to you, <a href=\"https://phoebefu6.github.io/learn-hiphop-dance-with-phoebe/courses/02-the-beat-and-the-groove.html\">Hip-hop Dance, session 2</a> teaches them. K-pop adds sudden changes of gear.",f3,
  card("Three songs, three clocks",3,['Wikipedia lists <strong>Sorry, Sorry</strong> at 130 beats a minute and <strong>Next Level</strong> at 109. A music analysis site puts <strong>Gangnam Style</strong> at 126. One eight therefore lasts about 3.7, 4.4 and 3.8 seconds. That is how long a group has for a full-eight change of shape.','In <strong>half-time</strong> the body, and often the drums, move as if the song were half as fast. The clock has not changed. In <strong>double-time</strong> they move twice as often. Dancers call both "feel", because you feel them in the knees.']),
  card("The dance break",2,['Somewhere after the second chorus the singing may stop and the dancing takes over. This is the <strong>dance break</strong>: often the hardest section, and the one where an older style such as hip-hop or waacking is easiest to spot. For a cover club it is also the first thing to make shorter.'],live=False))+
 part(3,"center, killing part and ending","Who gets the eyes?",
  "Seven people cannot all be looked at. The dance decides who is seen, and when.",f4,
  card("Three words fans use",3,['The <strong>center</strong> is the member who stands in the middle most often, though a routine can pass the place around. The <strong>killing part</strong> is the few seconds that people replay: one line, one look, one move. Nothing violent is meant. The <strong>ending fairy</strong> is the member that the camera stops on at the very end, still breathing hard, holding a pose.','Fans disagree about who the first ending fairy was. Some say Xiumin of EXO, others say a member of BTS. Leave that one unsettled.']),
  card("Your club needs this too",2,['If the same student is in the middle for every chorus, everyone in the room notices, and so do six parents. Plan who gets the middle just as you plan the steps. Session 5 counts it for you.']),
  real("The relative who always gets it right.","At a family party somebody plays Gangnam Style. One relative has never learned a single step of the verse. They wait, smiling, and at the chorus they ride the horse with everybody else. They understand song structure perfectly."))+
 demo("Write a count sheet","Juni makes one page that the whole club can read. You need a song, a pencil and a way to pause.",f5,
  [("Count the eights.","Play the song once and make a mark for every eight. Do not look at the dancers yet.","Juni's tally (constructed)","48 marks, 3 min 12 s, about 120 beats a minute"),
   ("Draw lines between sections.","Where do new words, a new sound or a big change begin?","sections","intro 2 | verse 6 | pre 4 | CHORUS 8 | verse 4 | pre 4\nCHORUS 8 | break 4 | LAST CHORUS 8"),
   ("Mark the point move.","Write it in capital letters. It will come back.","point move","eights 13-20, 29-36 and 41-48"),
   ("Add the gear.","Normal, half-time or double-time?","gear","verse: normal   break: half-time, then double"),
   ("Add the shape.","Line, arrow, two rows, circle. Write when it changes, in counts.","shape","pre-chorus, last eight: counts 5-8, two rows to arrow"),
   ("Now yours.","One song, only as far as the end of the first chorus.","your count sheet","SONG: ________________  EIGHTS: ____\nEIGHTS | SECTION | WHAT THE BODY DOES | SHAPE\n______ | _______ | __________________ | _______\n______ | _______ | __________________ | _______\n______ | _______ | __________________ | _______\nPOINT MOVE IS IN EIGHTS: ____ to ____")],
  tip("Learn the chorus first.","In Juni's song the chorus fills half of all the eights. A club that knows only the chorus already knows half of the show.")),
 [("Map one song.","Any K-pop song. Count the eights and mark the choruses."),("Find the gear change.","Listen for a place where the drums suddenly feel half as fast."),("Learn one point move.","One eight, at half speed, until you can do it and smile."),("Watch an ending.","Find a music show stage and look at the last three seconds. Who holds the camera, and what do they do?")],
 [("Why is the point move usually simple?",["Because the dancers are tired by then","So that people watching can learn it and join in","Because choruses are always slow","Because the law asks for it"],1,"It is short, it repeats and it belongs to the chorus. Groups teach it so that others can copy it."),
  ("A song stays at 120 beats a minute but the dancers now move once every two beats. What is this?",["A slower song","A mistake","Half-time","A killing part"],2,"The beat has not changed. The body moves half as often, so it feels heavier."),
  ("How long is one eight at 120 beats a minute?",["4 seconds","8 seconds","2 seconds","1 second"],0,"120 beats a minute is two beats a second, so eight beats take four seconds.")],
 [(1,"Refinery29, K-pop glossary","Point dance, killing point, comeback"),(1,"The Korea Herald, May J. Lee, 2018","Moves begin with the words; several makers"),(0,"Wikipedia, song pages","130 and 109 beats a minute"),(0,"Hit Songs Deconstructed","Gangnam Style at 126 (search extract)"),(0,"Fan glossaries","Center, killing part, ending fairy and its disputed start"),(1,"Arithmetic","60 divided by the tempo, times eight")],
 [("Point move","Short, simple, in the chorus."),("One eight","4 seconds at 120 beats a minute."),("Half-time","Same beat, half as many moves."),("Dance break","Singing stops, dancing leads."),("Killing part","The seconds people replay."),("Count sheet","Eights, section, body, shape.")],
 "You can read the song. Session 3 looks at bodies: why seven arms at one angle look like a knife, how a stop is made, and what the studies really say about moving together.")
