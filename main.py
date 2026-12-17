"""Writes entry.png: the world's worst alarm clock throws everything it has at
an orange cat who will not wake up. No text anywhere. Standard library only."""

import math
import os
import sys

# the grader runs `python3 -P`, which leaves this folder off sys.path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from draw import (Canvas, arc, blob, circle, curve, ellipse, hexc, linear,
                  move, radial, rrect, stroke, taper)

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


# ------------------------------------------------------------ the bedroom

def room(c):
    c.full(linear((0, 0), (0, 700), [hexc('6F6AA8'), hexc('A98DB8'), hexc('F1BFA6')]))
    # window with the sun already up
    c.fill(rrect(690, 70, 960, 330, 18), hexc('5D4E78'))
    c.fill(rrect(704, 84, 946, 316, 10),
           linear((0, 84), (0, 316), [hexc('FFD9A0'), hexc('FFB48A'), hexc('F78E7C')]))
    win = c.mask(rrect(704, 84, 946, 316, 10))
    c.fill(circle(825, 300, 70), hexc('FFF1C4'), clip=win)
    for k in range(9):
        a = math.radians(200 + k * 17.5)
        c.line([(825 + 85 * math.cos(a), 300 + 85 * math.sin(a)),
                (825 + 140 * math.cos(a), 300 + 140 * math.sin(a))], 7,
               hexc('FFF1C4'), alpha=0.8, clip=win)
    c.fill([(818, 84), (832, 84), (832, 316), (818, 316)], hexc('5D4E78'))
    c.fill([(704, 194), (946, 194), (946, 206), (704, 206)], hexc('5D4E78'))
    # morning glow on the wall
    c.fill(circle(825, 200, 260), hexc('FFD8A8'), alpha=0.18, blur=60)
    # floor
    c.fill([(0, 760), (W, 760), (W, H), (0, H)],
           linear((0, 760), (0, H), [hexc('C98A6A'), hexc('A8694F')]))
    c.fill([(0, 754), (W, 754), (W, 766), (0, 766)], hexc('8F5843'))


# ---------------------------------------------------------------- the cat

def cat(c):
    # cushion
    c.fill(ellipse(600, 868, 390, 70), hexc('5B3A3A'), alpha=0.35, blur=14)
    c.fill(ellipse(600, 820, 380, 92), hexc('4F8F9A'))
    c.fill(ellipse(600, 800, 360, 70), radial(600, 790, 360, hexc('8FD0CF'), hexc('5FA6AE'), ry=70))
    # body: a big contented loaf
    body = blob([(470, 760), (540, 640), (700, 590), (850, 610), (950, 690),
                 (960, 780), (860, 830), (640, 836), (500, 820)])
    c.fill(body, ORANGE)
    bm = c.mask(body)
    c.fill(ellipse(760, 600, 260, 80), hexc('FFC27A'), alpha=0.5, blur=30, clip=bm)
    for k in range(4):
        x = 690 + k * 62
        c.fill(taper(curve([(x, 600), (x + 18, 650), (x + 8, 700)]), 26),
               ORANGE_D, clip=bm)
    c.fill(ellipse(720, 840, 260, 40), hexc('B85F22'), alpha=0.35, blur=16, clip=bm)
    # tail wrapping round the front
    tail = curve([(930, 770), (900, 840), (760, 856), (600, 852), (520, 838)])
    c.line(tail, 54, ORANGE)
    for t in (0.35, 0.55, 0.75):
        i = int(len(tail) * t)
        x, y = tail[i]
        c.line([(x - 4, y - 25), (x + 6, y + 25)], 14, ORANGE_D)
    c.fill(circle(520, 838, 28), ORANGE_D)
    # front paws tucked under the chin
    c.fill(ellipse(470, 806, 60, 32), CREAM)
    c.fill(ellipse(560, 812, 56, 30), CREAM)
    for x in (450, 472, 494):
        c.line([(x, 818), (x, 832)], 4, hexc('D8B58E'))
    # head resting on the paws
    hx, hy = 505, 700
    c.fill(blob([(hx - 112, hy + 30), (hx - 98, hy - 50), (hx - 40, hy - 92),
                 (hx + 50, hy - 92), (hx + 108, hy - 50), (hx + 118, hy + 30),
                 (hx + 60, hy + 92), (hx - 60, hy + 92)]), ORANGE)
    # ears drooping sideways, utterly relaxed
    for sx in (-1, 1):
        ear = [(hx + sx * 60, hy - 80), (hx + sx * 140, hy - 96), (hx + sx * 100, hy - 30)]
        c.fill(blob(ear, 6), ORANGE)
        inner = [(hx + sx * 72, hy - 72), (hx + sx * 124, hy - 86), (hx + sx * 98, hy - 46)]
        c.fill(blob(inner, 6), PINK)
    hm = c.mask(blob([(hx - 112, hy + 30), (hx - 98, hy - 50), (hx - 40, hy - 92),
                      (hx + 50, hy - 92), (hx + 108, hy - 50), (hx + 118, hy + 30),
                      (hx + 60, hy + 92), (hx - 60, hy + 92)]))
    for dx in (-26, 0, 26):
        c.fill(taper(curve([(hx + dx, hy - 92), (hx + dx * 0.8, hy - 60)]), 16), ORANGE_D, clip=hm)
    c.fill(ellipse(hx, hy + 44, 70, 44), CREAM, clip=hm)
    # blissful closed eyes
    for sx in (-1, 1):
        c.line(arc(hx + sx * 46, hy - 6, 28, 18, 20, 160), 8, INK)
        c.line([(hx + sx * 70, hy), (hx + sx * 80, hy + 8)], 4, INK)
    c.fill(ellipse(hx - 66, hy + 28, 22, 12), PINK, alpha=0.75, blur=4)
    c.fill(ellipse(hx + 66, hy + 28, 22, 12), PINK, alpha=0.75, blur=4)
    # nose and contented smile
    c.fill(blob([(hx - 12, hy + 22), (hx + 12, hy + 22), (hx, hy + 34)], 6), hexc('E9737E'))
    c.line(arc(hx - 13, hy + 38, 13, 11, 10, 170), 5, INK)
    c.line(arc(hx + 13, hy + 38, 13, 11, 10, 170), 5, INK)
    # whiskers
    for sx in (-1, 1):
        for k, dy in enumerate((-6, 6, 18)):
            c.line([(hx + sx * 60, hy + 34 + dy * 0.4), (hx + sx * 140, hy + 24 + dy * 1.6)], 3,
                   hexc('FFF4E0'), alpha=0.9)
    # the sleep bubble from the nose
    c.fill(circle(hx + 62, hy + 2, 52), hexc('D9F2FF'), alpha=0.45)
    c.line(circle(hx + 62, hy + 2, 52), 4, hexc('FFFFFF'), alpha=0.8, closed=True)
    c.line(arc(hx + 62, hy + 2, 38, 38, 200, 250), 7, hexc('FFFFFF'), alpha=0.9)


# -------------------------------------------------------------- the clock

class Pose:
    def __init__(self, cx, cy, tilt):
        self.cx, self.cy, self.tilt = cx, cy, tilt

    def __call__(self, pts):
        return move(pts, self.cx, self.cy, self.tilt)


def clock(c):
    P = Pose(250, 430, 14)
    # shadow on the floor (it is airborne)
    c.fill(ellipse(250, 790, 120, 18), hexc('5B3A3A'), alpha=0.35, blur=10)
    # legs, kicking
    c.line(P(curve([(-50, 120), (-80, 190), (-130, 230)])), 12, INK)
    c.fill(P(ellipse(-140, 236, 30, 15, -20)), INK)
    c.line(P(curve([(50, 125), (70, 200), (60, 260)])), 12, INK)
    c.fill(P(ellipse(78, 266, 30, 15, 10)), INK)
    # arms flung up in panic
    c.line(P(curve([(-120, -10), (-190, -60), (-210, -140)])), 12, INK)
    c.fill(P(circle(-212, -150, 22)), hexc('FFFFFF'))
    c.line(P(circle(-212, -150, 22)), 5, INK, closed=True)
    c.line(P(curve([(118, 10), (200, -20), (250, -90)])), 12, INK)
    c.fill(P(circle(254, -100, 22)), hexc('FFFFFF'))
    c.line(P(circle(254, -100, 22)), 5, INK, closed=True)
    # bells, rattling (ghost copies)
    for sx in (-1, 1):
        bx, by = sx * 92, -128
        for g, a in ((-12, 0.25), (12, 0.25), (0, 1.0)):
            dome = arc(bx, by, 62, 62, 180, 360) + [(bx + 62, by + 6), (bx - 62, by + 6)]
            dome = move(dome, 0, 0, sx * 35 + g, bx, by)
            c.fill(P(dome), GOLD, alpha=a)
            if a == 1.0:
                c.line(P(dome), 7, GOLD_D, alpha=1.0, closed=True)
                c.fill(P(move(ellipse(bx - 20, by - 26, 14, 9), 0, 0, sx * 35, bx, by)),
                       hexc('FFF1B8'))
    # hammer, a blur between the bells
    for ang, a in ((-30, 0.3), (30, 0.3), (0, 1.0)):
        arm = move([(0, -120), (0, -175)], 0, 0, ang, 0, -120)
        c.line(P(arm), 10, hexc('8C8C99'), alpha=a)
        c.fill(P(circle(arm[1][0], arm[1][1], 16)), hexc('8C8C99'), alpha=a)
    # body
    c.fill(P(circle(0, 0, 140)), RED_D)
    c.fill(P(circle(-6, -6, 132)), radial(P([(-40, -50)])[0][0], P([(-40, -50)])[0][1], 180, hexc('FF6E5E'), RED))
    c.fill(P(circle(0, 0, 106)), hexc('FFF8EC'))
    for k in range(12):
        a = math.radians(k * 30)
        c.line(P([(94 * math.cos(a), 94 * math.sin(a)), (82 * math.cos(a), 82 * math.sin(a))]),
               5, hexc('B9A99A'))
    # face: wild eyes and an enormous yell
    for sx, r in ((-1, 30), (1, 34)):
        c.fill(P(ellipse(sx * 38, -34, r, r + 6)), hexc('FFFFFF'))
        c.line(P(ellipse(sx * 38, -34, r, r + 6)), 5, INK, closed=True)
        c.fill(P(circle(sx * 38 + 12, -30, 9)), INK)
    c.line(P([(-70, -84), (-14, -70)]), 9, INK)
    c.line(P([(14, -72), (74, -88)]), 9, INK)
    mouth = blob([(-46, 20), (0, 6), (50, 18), (40, 76), (0, 92), (-36, 74)], 8)
    c.fill(P(mouth), hexc('7A1F2B'))
    mm = c.mask(P(mouth))
    c.fill(P(ellipse(6, 84, 30, 18)), hexc('F2727F'), clip=mm)
    c.fill(P([(-46, 14), (50, 14), (48, 32), (-44, 32)]), hexc('FFFFFF'), clip=mm)
    # rattle lines
    for sx in (-1, 1):
        for k in range(3):
            r = 165 + k * 22
            c.line(P(arc(0, 0, r, r, 180 + sx * 0 - 30 if sx < 0 else -30, 180 + 30 if sx < 0 else 30)),
                   6, INK, alpha=0.55)
    # popping parts: a spring and a cog fly out of its back
    spring = [(-150 - k * 7 + 14 * math.sin(k * 1.3), 40 - k * 9 + 14 * math.cos(k * 1.3))
              for k in range(18)]
    c.line(P(spring), 6, hexc('9AA0AE'))
    gx, gy = P([(-240, -20)])[0]
    cog = []
    for k in range(24):
        r = 30 if (k // 2) % 2 == 0 else 22
        a = math.radians(k * 15)
        cog.append((gx + r * math.cos(a), gy + r * math.sin(a)))
    c.fill(cog, hexc('9AA0AE'))
    c.fill(circle(gx, gy, 9), hexc('6F6AA8'))
    # sweat
    for x, y, s in ((120, -150, 1.0), (150, -110, 0.8)):
        d = P([(x, y)])[0]
        c.fill(blob([(d[0], d[1] - 18 * s), (d[0] + 11 * s, d[1] + 4 * s),
                     (d[0], d[1] + 14 * s), (d[0] - 11 * s, d[1] + 4 * s)], 6), hexc('BFE8FF'))


def shout(c):
    """Sound waves from the clock's mouth hitting the cat and doing nothing."""
    for k in range(3):
        r = 70 + k * 46
        c.line(arc(330, 520, r, r, -40, 40), 9, hexc('FFF6D6'), alpha=0.9 - k * 0.15)


def main():
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    c = Canvas(W, H)
    room(c)
    cat(c)
    shout(c)
    clock(c)
    data = c.png()
    with open(os.path.join(out_dir, 'entry.png'), 'wb') as f:
        f.write(data)


if __name__ == '__main__':
    main()
