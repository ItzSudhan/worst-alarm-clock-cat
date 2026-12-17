"""Writes entry.png: the world's worst alarm clock throws everything it has at
an orange cat who will not wake up. No text anywhere. Standard library only."""

import math
import os
import sys

# the grader runs `python3 -P`, which leaves this folder off sys.path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from draw import (Canvas, arc, blob, circle, curve, ellipse, hexc, linear,
                  move, radial, rrect, taper)

W = H = 1024

INK = hexc('3A2430')
ORANGE = hexc('F39A3C')
ORANGE_D = hexc('D9732A')
CREAM = hexc('FCE6C6')
PINK = hexc('F4A0A6')
RED = hexc('E5483E')
RED_D = hexc('B8312C')
GOLD = hexc('F7C548')
GOLD_D = hexc('D49A26')
STEEL = hexc('9AA0AE')
WHITE = hexc('FFFFFF')


# ------------------------------------------------------------ the bedroom

def room(c):
    c.full(linear((0, 0), (0, 720), [hexc('6C67A6'), hexc('A68BB8'), hexc('F0BEA6')]))
    # the window: the sun is well and truly up
    c.fill(rrect(700, 60, 970, 320, 18), hexc('5D4E78'))
    pane = rrect(714, 74, 956, 306, 10)
    c.fill(pane, linear((0, 74), (0, 306), [hexc('FFE0A6'), hexc('FFB88A'), hexc('F7907C')]))
    win = c.mask(pane)
    for k in range(9):
        a = math.radians(196 + k * 18.5)
        c.line([(835 + 88 * math.cos(a), 270 + 88 * math.sin(a)),
                (835 + 150 * math.cos(a), 270 + 150 * math.sin(a))], 8,
               hexc('FFF3C8'), alpha=0.85, clip=win)
    c.fill(circle(835, 270, 72), hexc('FFF3C8'), clip=win)
    c.fill([(828, 74), (842, 74), (842, 306), (828, 306)], hexc('5D4E78'))
    c.fill([(714, 184), (956, 184), (956, 196), (714, 196)], hexc('5D4E78'))
    c.fill(circle(835, 190, 280), hexc('FFD8A8'), alpha=0.16, blur=60)
    # floor
    c.fill([(0, 770), (W, 770), (W, H), (0, H)],
           linear((0, 770), (0, H), [hexc('C98A6A'), hexc('A3654C')]))
    c.fill([(0, 764), (W, 764), (W, 776), (0, 776)], hexc('8F5843'))


# ---------------------------------------------------------------- the cat

HX, HY = 560, 700          # centre of the cat's head
CLOCK = (238, 455, 16)     # where the clock is and how far it leans
MEG_ANGLE = 22             # the megaphone's aim, relative to the clock


def head_outline():
    return blob([(HX - 114, HY + 28), (HX - 100, HY - 50), (HX - 42, HY - 92),
                 (HX + 50, HY - 92), (HX + 110, HY - 50), (HX + 120, HY + 28),
                 (HX + 62, HY + 92), (HX - 62, HY + 92)])


def cat(c):
    # a fat cushion, squashed flat by the weight of a very committed nap
    c.fill(ellipse(650, 880, 380, 60), hexc('5B3A3A'), alpha=0.35, blur=14)
    c.fill(ellipse(650, 832, 372, 88), hexc('4F8F9A'))
    c.fill(ellipse(650, 812, 352, 66), radial(650, 800, 352, hexc('94D4D2'), hexc('62A9B0'), ry=66))
    # body: a big contented loaf
    body = blob([(520, 760), (600, 640), (740, 594), (880, 612), (975, 690),
                 (985, 782), (890, 836), (680, 842), (540, 826)])
    c.fill(body, ORANGE)
    bm = c.mask(body)
    c.fill(ellipse(790, 604, 250, 80), hexc('FFC27A'), alpha=0.5, blur=26, clip=bm)
    for k in range(4):
        x = 720 + k * 62
        c.fill(taper(curve([(x, 600), (x + 18, 650), (x + 8, 700)]), 26), ORANGE_D, clip=bm)
    c.fill(ellipse(760, 846, 260, 40), hexc('B85F22'), alpha=0.35, blur=14, clip=bm)
    # the cushion's front lip rises round the sunken cat
    c.fill(arc(650, 812, 352, 66, 20, 160) + arc(650, 830, 372, 86, 160, 20),
           radial(650, 830, 372, hexc('7CC1C2'), hexc('4F8F9A'), ry=86))
    # tail curled round the front
    tail = curve([(960, 800), (900, 858), (760, 872), (640, 866), (580, 852)])
    c.line(tail, 50, ORANGE)
    tm = c.mask([pt for pt in move(tail, 0, -25)] + list(reversed(move(tail, 0, 25))))
    for t in (0.3, 0.5, 0.7):
        x, y = tail[int(len(tail) * t)]
        c.line([(x - 6, y - 30), (x + 6, y + 30)], 14, ORANGE_D, clip=tm)
    # front paws tucked under the chin
    c.fill(ellipse(512, 806, 62, 32), CREAM)
    c.fill(ellipse(612, 812, 58, 30), CREAM)
    for x in (492, 514, 536):
        c.line([(x, 818), (x, 832)], 4, hexc('D8B58E'))
    # ears: drooped and relaxed
    for sx in (-1, 1):
        c.fill(blob([(HX + sx * 58, HY - 80), (HX + sx * 142, HY - 100), (HX + sx * 104, HY - 28)], 6), ORANGE)
        c.fill(blob([(HX + sx * 72, HY - 72), (HX + sx * 126, HY - 88), (HX + sx * 100, HY - 46)], 6), PINK)
    c.fill(head_outline(), ORANGE)
    hm = c.mask(head_outline())
    for dx in (-26, 0, 26):
        c.fill(taper(curve([(HX + dx, HY - 92), (HX + dx * 0.8, HY - 58)]), 16), ORANGE_D, clip=hm)
    c.fill(ellipse(HX, HY + 46, 72, 44), CREAM, clip=hm)
    # deeply, blissfully shut eyes
    for sx in (-1, 1):
        c.line(arc(HX + sx * 46, HY - 8, 28, 16, 15, 165), 8, INK)
        c.line([(HX + sx * 72, HY - 2), (HX + sx * 84, HY + 6)], 4, INK)
        c.fill(ellipse(HX + sx * 70, HY + 26, 22, 12), PINK, alpha=0.8, blur=4)
    # nose and a smug little smile
    c.fill(blob([(HX - 12, HY + 22), (HX + 12, HY + 22), (HX, HY + 34)], 6), hexc('E9737E'))
    c.line(arc(HX - 13, HY + 38, 13, 11, 10, 170), 5, INK)
    c.line(arc(HX + 13, HY + 38, 13, 11, 10, 170), 5, INK)
    # a trickle of drool
    c.fill(blob([(HX + 22, HY + 50), (HX + 30, HY + 50), (HX + 32, HY + 70), (HX + 26, HY + 78),
                 (HX + 20, HY + 70)], 6), hexc('CFEFFF'), alpha=0.9)
    # whiskers
    for sx in (-1, 1):
        for dy in (-6, 6, 18):
            c.line([(HX + sx * 62, HY + 34 + dy * 0.4), (HX + sx * 140, HY + 24 + dy * 1.6)], 3,
                   hexc('FFF4E0'), alpha=0.9)
    # an enormous sleep bubble from the nose
    bx, by, br = HX + 60, HY + 72, 52
    c.fill(circle(bx, by, br), hexc('D9F2FF'), alpha=0.42)
    c.line(circle(bx, by, br), 4, WHITE, alpha=0.85, closed=True)
    c.line(arc(bx, by, br - 15, br - 15, 200, 250), 8, WHITE, alpha=0.95)
    c.fill(circle(bx + 24, by + 26, 6), WHITE, alpha=0.9)


# -------------------------------------------------------------- the clock

class Pose:
    def __init__(self, cx, cy, tilt):
        self.cx, self.cy, self.tilt = cx, cy, tilt

    def __call__(self, pts):
        return move(pts, self.cx, self.cy, self.tilt)

    def pt(self, x, y):
        return self((( x, y),))[0]


def glove(c, P, x, y, r=24):
    c.fill(P(circle(x, y, r)), WHITE)
    c.line(P(circle(x, y, r)), 5, INK, closed=True)


def clock(c):
    P = Pose(*CLOCK)
    # shadow on the floor: every foot is off the ground
    c.fill(ellipse(245, 800, 130, 18), hexc('5B3A3A'), alpha=0.35, blur=10)
    # legs mid-leap
    c.line(P(curve([(-56, 118), (-92, 180), (-128, 206)])), 13, INK)
    c.fill(P(ellipse(-138, 208, 32, 16, -10)), INK)
    c.line(P(curve([(48, 128), (64, 190), (40, 250)])), 13, INK)
    c.fill(P(ellipse(58, 258, 32, 16, 8)), INK)
    # left arm flung back in despair
    c.line(P(curve([(-124, -20), (-186, -70), (-200, -150)])), 13, INK)
    glove(c, P, -202, -160)
    # bells rattling hard (ghost copies either side)
    for sx in (-1, 1):
        bx, by = sx * 94, -126
        for g, a in ((-14, 0.28), (14, 0.28), (0, 1.0)):
            dome = arc(bx, by, 62, 62, 180, 360) + [(bx + 62, by + 6), (bx - 62, by + 6)]
            dome = move(dome, 0, 0, sx * 35 + g, bx, by)
            c.fill(P(dome), GOLD, alpha=a)
            if a == 1.0:
                c.line(P(dome), 7, GOLD_D, closed=True)
                c.fill(P(move(ellipse(bx - 20, by - 26, 14, 9), 0, 0, sx * 35, bx, by)), hexc('FFF1B8'))
    for ang, a in ((-32, 0.3), (32, 0.3), (0, 1.0)):
        stick = move([(0, -122), (0, -176)], 0, 0, ang, 0, -122)
        c.line(P(stick), 10, hexc('8C8C99'), alpha=a)
        c.fill(P(circle(stick[1][0], stick[1][1], 16)), hexc('8C8C99'), alpha=a)
    # the body
    c.fill(P(circle(0, 0, 142)), RED_D)
    hx, hy = P.pt(-40, -54)
    c.fill(P(circle(-6, -6, 133)), radial(hx, hy, 190, hexc('FF7262'), RED))
    c.fill(P(circle(0, 0, 108)), hexc('FFF8EC'))
    for k in range(12):
        a = math.radians(k * 30)
        c.line(P([(96 * math.cos(a), 96 * math.sin(a)), (84 * math.cos(a), 84 * math.sin(a))]),
               5, hexc('C2B2A2'))
    # face: bulging, bloodshot eyes fixed on the cat
    for sx, r in ((-1, 31), (1, 35)):
        ex, ey = sx * 40, -40
        c.fill(P(ellipse(ex, ey, r, r + 6)), WHITE)
        for k in range(3):
            a = math.radians(150 + k * 25 if sx < 0 else 20 + k * 25)
            c.line(P([(ex + r * 0.95 * math.cos(a), ey + (r + 6) * 0.95 * math.sin(a)),
                      (ex + r * 0.55 * math.cos(a + 0.2), ey + (r + 6) * 0.55 * math.sin(a + 0.2))]),
                   2.5, hexc('E25A5A'))
        c.line(P(ellipse(ex, ey, r, r + 6)), 5, INK, closed=True)
        c.fill(P(circle(ex + 13, ey + 12, 8)), INK)
    # desperate brows, inner ends hiked right up
    c.fill(P(taper([(-76, -76), (-44, -88), (-12, -106)], 15, 0.5, 0.6)), INK)
    c.fill(P(taper([(14, -108), (48, -92), (82, -82)], 15, 0.6, 0.5)), INK)
    # the scream
    mouth = blob([(-34, 14), (6, 6), (46, 18), (54, 62), (30, 96), (-8, 100), (-38, 66)], 8)
    c.fill(P(mouth), hexc('6E1A27'))
    mm = c.mask(P(mouth))
    c.fill(P(ellipse(14, 96, 34, 20)), hexc('F2727F'), clip=mm)
    c.fill(P([(-40, 6), (56, 6), (54, 24), (-38, 24)]), WHITE, clip=mm)
    c.fill(P(blob([(6, 22), (14, 22), (12, 40), (8, 40)], 4)), hexc('F2727F'), clip=mm)
    c.line(P(mouth), 5, INK, closed=True)
    # right arm jams a megaphone at the cat's ear
    c.line(P(curve([(122, 20), (168, 44), (196, 46)])), 13, INK)
    def meg(pts):
        return P(move(pts, 196, 46, MEG_ANGLE))
    cone = [(0, -12), (18, -14), (120, -58), (120, 58), (18, 14), (0, 12)]
    c.fill(meg(cone), hexc('F7F0E6'))
    c.fill(meg([(26, -17), (40, -23), (40, 23), (26, 17)]), RED)
    c.line(meg(cone), 6, INK, closed=True)
    c.fill(meg(ellipse(120, 0, 14, 58)), hexc('D8CFC4'))
    c.line(meg(ellipse(120, 0, 14, 58)), 5, INK, closed=True)
    glove(c, P, 198, 52, 22)
    # the spring has gone boing out of the top of its head
    spring = [(-8 + 16 * math.sin(k * 1.2), -150 - k * 8) for k in range(16)]
    c.line(P(spring), 6, STEEL)
    c.fill(P(circle(spring[-1][0], spring[-1][1], 9)), STEEL)
    # a cog and a screw flying off
    for (x, y, r0, r1, n) in ((-190, -250, 26, 18, 10),):
        gx, gy = P.pt(x, y)
        cog = []
        for k in range(n * 2):
            rr = r0 if k % 2 == 0 else r1
            for j in range(2):
                a = math.radians((k + j * 0.9) * 360 / (n * 2))
                cog.append((gx + rr * math.cos(a), gy + rr * math.sin(a)))
        c.fill(cog, STEEL)
        c.fill(circle(gx, gy, 8), hexc('807CB0'))
    sx_, sy_ = P.pt(150, -230)
    c.line(move([(0, -16), (0, 16)], sx_, sy_, 35), 8, STEEL)
    c.line(move([(-11, -16), (11, -16)], sx_, sy_, 35), 9, STEEL)
    # flying sweat
    for x, y, s in ((-150, -100, 1.0), (-176, -46, 0.8), (128, -176, 0.9)):
        dx, dy = P.pt(x, y)
        c.fill(blob([(dx, dy - 18 * s), (dx + 11 * s, dy + 4 * s), (dx, dy + 14 * s),
                     (dx - 11 * s, dy + 4 * s)], 6), hexc('BFE8FF'))
    # rattle lines
    for side in (-1, 1):
        for k in range(3):
            r = 170 + k * 22
            a0 = 150 if side < 0 else -30
            c.line(P(arc(0, 0, r, r, a0, a0 + 60)), 6, INK, alpha=0.55)


def blast(c):
    """Sound waves from the megaphone, breaking harmlessly over the cat."""
    P = Pose(*CLOCK)
    mx, my = P(move([(124, 0)], 196, 46, MEG_ANGLE))[0]
    aim = CLOCK[2] + MEG_ANGLE
    for k in range(3):
        r = 34 + k * 30
        c.line(arc(mx, my, r, r, aim - 48, aim + 48), 12 - 2 * k, WHITE, alpha=1.0 - k * 0.12)


def main():
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    c = Canvas(W, H)
    room(c)
    cat(c)
    clock(c)
    blast(c)
    data = c.png()
    with open(os.path.join(out_dir, 'entry.png'), 'wb') as f:
        f.write(data)


if __name__ == '__main__':
    main()
