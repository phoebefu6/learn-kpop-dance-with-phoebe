"""This course's own poses. Same format as build_rig.py; optional keys h, toe, back are described in rig.py."""
def LOCAL(P, OUT, SIDE):
    return {
        # Sorry, Sorry: wide base, hands rubbed at chest height, swept from one side to the other
        "sorry_a":  P(OUT, [62, 94], [[34, 62], [40, 67]], [[38, 145], [84, 145]], lean=-9),
        "sorry_b":  P(OUT, [58, 94], [[80, 67], [86, 62]], [[36, 145], [82, 145]], lean=9),
        # Gee: forearm up and pumping over close legs, then a hip and a pointing arm
        "gee_a":    P(OUT, [60, 86], [[44, 78], [91, 24]], [[54, 145], [68, 145]], lean=7, k=[-1, -1], e=[1, 1], shoe=[1, 1]),
        "gee_b":    P(OUT, [52, 82], [[36, 72], [95, 12]], [[42, 145], [82, 145]], lean=5, k=[1, -1], e=[1, 1]),
        # Gangnam Style: crossed reins with a knee up, then the lasso
        "rein":     P(OUT, [58, 84], [[66, 66], [54, 66]], [[54, 145], [80, 122]], lean=-3, toe=[0, 12]),
        "lasso":    P(OUT, [62, 84], [[58, 66], [88, 4]], [[40, 122], [66, 145]], lean=3, toe=[12, 0]),
        # Abracadabra: folded arms, hips swing across
        "abra_a":   P(OUT, [48, 86], [[75, 58], [50, 63]], [[42, 145], [80, 145]], lean=13, k=[1, -1]),
        "abra_b":   P(OUT, [72, 86], [[70, 58], [45, 63]], [[40, 145], [78, 145]], lean=-13, k=[1, -1]),
        # Bar Bar Bar: engine cylinders, one down while the next is up
        "pist_up":  P(OUT, [60, 64], [[40, 62], [80, 62]], [[53, 129], [67, 129]], e=[1, -1], toe=[25, 25]),
        "pist_dn":  P(OUT, [60, 106], [[40, 100], [80, 100]], [[46, 145], [74, 145]]),
        # TT: thumb and finger under each eye, elbows out
        "tt":       P(OUT, [60, 83], [[53, 29], [66, 29]], [[53, 145], [69, 145]], k=[1, 1], head=[-2, 0], lean=-3, e=[-1, 1]),
        # Next Level: elbow lifted to the side, forearm folded back in, a C on its side
        "next":     P(OUT, [60, 84], [[40, 82], [80, 14]], [[46, 145], [74, 145]], e=[1, 1], h=[0, 1]),
        # gestures
        "heart":    P(OUT, [60, 82], [[42, 80], [90, 26]], [[52, 145], [72, 145]], lean=-4, e=[1, 1]),
        "sing":     P(OUT, [60, 86], [[34, 60], [66, 34]], [[44, 145], [76, 145]], h=[1, 0], e=[-1, 1]),
        "ending":   P(OUT, [58, 84], [[42, 76], [75, 30]], [[46, 145], [72, 145]], lean=6, head=[3, 1], e=[1, 1]),
        # angles and levels
        "diag":     P(OUT, [60, 84], [[24, 64], [94, 10]], [[44, 145], [78, 145]], e=[1, 1]),
        "diag_hi":  P(OUT, [60, 84], [[34, 74], [82, 2]], [[44, 145], [78, 145]], e=[1, 1]),
        "diag_x":   P(OUT, [60, 84], [[26, 76], [104, 18]], [[44, 145], [78, 145]], e=[1, 1]),
        "diag_lo":  P(OUT, [60, 84], [[20, 48], [107, 24]], [[44, 145], [78, 145]], e=[1, 1]),
        "kneel":    P(OUT, [58, 112], [[34, 96], [90, 48]], [[36, 145], [96, 145]], k=[1, 1], e=[1, 1], toe=[0, 40]),
        "mid":      P(OUT, [60, 98], [[32, 84], [96, 34]], [[40, 145], [80, 145]], e=[1, 1]),
        "high":     P(OUT, [60, 79], [[26, 14], [94, 14]], [[53, 145], [67, 145]], e=[-1, 1]),
        # formation walking, and the tree
        "go_a":     P(SIDE, [58, 82], [[76, 70], [44, 74]], [[40, 143], [78, 145]], lean=4, toe=[35, -15]),
        "go_b":     P(SIDE, [60, 80], [[54, 78], [66, 77]], [[58, 145], [56, 134]], lean=3, toe=[0, 30]),
        "tree_l":   P(OUT, [66, 84], [[8, 30], [52, 4]], [[52, 145], [76, 145]], lean=-22, e=[-1, -1], h=[1, 1]),
        "tree_r":   P(OUT, [54, 84], [[68, 4], [112, 30]], [[44, 145], [68, 145]], lean=22, e=[1, 1], h=[1, 1]),
        "tree_c":   P(OUT, [60, 82], [[32, 6], [88, 6]], [[50, 145], [70, 145]], e=[-1, 1], h=[1, 1]),
        "lift_cam": P(SIDE, [56, 84], [[84, 40], [86, 44]], [[46, 145], [68, 145]], lean=2, e=[1, 1]),
    }
