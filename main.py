"""Writes entry.png: the world's worst alarm clock rings and screams with
everything it has, and the orange cat it is meant to wake has simply cuddled it like a teddy bear
and gone on sleeping. No text anywhere. Standard library only."""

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
OUTLINE = hexc('9E4E1E')


class Pose:
    """Local drawing coordinates: scale, then rotate (degrees), then place."""

    def __init__(self, cx, cy, tilt, scale=1.0):
        self.cx, self.cy, self.tilt, self.s = cx, cy, tilt, scale

    def __call__(self, pts):
        return move(move(pts, sx=self.s, sy=self.s), self.cx, self.cy, self.tilt)

    def pt(self, x, y):
        return self(((x, y),))[0]


CLOCK = Pose(352, 588, -12, 1.15)
HEAD = Pose(588, 472, -26, 1.05)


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

def cushion(c):
    c.fill(ellipse(590, 890, 420, 56), hexc('5B3A3A'), alpha=0.35, blur=14)
    c.fill(ellipse(590, 846, 412, 86), hexc('4F8F9A'))
    c.fill(ellipse(590, 826, 392, 64), radial(590, 812, 392, hexc('94D4D2'), hexc('62A9B0'), ry=64))


def cat_body(c):
    body = blob([(476, 700), (540, 596), (680, 552), (830, 560), (946, 632),
                 (974, 756), (892, 832), (660, 848), (504, 820)])
    c.fill(body, ORANGE)
    c.line(body, 5, OUTLINE, closed=True)
    bm = c.mask(body)
    c.fill(ellipse(780, 590, 230, 70), hexc('FFC27A'), alpha=0.5, blur=26, clip=bm)
    for k in range(4):
        x = 700 + k * 64
        c.fill(taper(curve([(x, 566), (x + 20, 622), (x + 10, 676)]), 28), ORANGE_D, clip=bm)
    # a round haunch
    c.line(arc(852, 748, 96, 78, 150, 330), 5, OUTLINE)
    c.fill(ellipse(760, 852, 260, 40), hexc('B85F22'), alpha=0.35, blur=14, clip=bm)
    # the cushion's front lip rises round the sunken cat
    c.fill(arc(590, 826, 392, 64, 22, 158) + arc(590, 844, 412, 86, 158, 22),
           radial(590, 844, 412, hexc('7CC1C2'), hexc('4F8F9A'), ry=86))
    # tail curled round the front
    tail = curve([(960, 792), (920, 852), (820, 872), (720, 866), (664, 850)])
    c.line(tail, 46, OUTLINE)
    c.line(tail, 36, ORANGE)
    for t in (0.25, 0.5, 0.75):
        x, y = tail[int(len(tail) * t)]
        c.line([(x - 4, y - 16), (x + 4, y + 16)], 12, ORANGE_D)


def leg(c, pts, width, toes_at, toes_rot):
    """A furry foreleg ending in a soft cream paw."""
    c.line(pts, width + 10, OUTLINE)
    c.line(pts, width, ORANGE)
    for t in (0.35, 0.6):
        x, y = pts[int(len(pts) * t)]
        c.line(move([(0, -width * 0.4), (0, width * 0.4)], x, y, toes_rot), 10, ORANGE_D)
    x, y = toes_at
    c.fill(ellipse(x, y, 40, 32, toes_rot), OUTLINE)
    c.fill(ellipse(x, y, 35, 27, toes_rot), CREAM)
    for k in (-1, 0, 1):
        c.line(move([(-18, k * 11), (-32, k * 13)], x, y, toes_rot), 4, hexc('D8B58E'))


def cat_head(c):
    P = HEAD
    # ears, relaxed
    for sx in (-1, 1):
        ear = P([(sx * 40, -78), (sx * 112, -150), (sx * 112, -30)])
        ear = blob(ear, 6)
        c.fill(ear, ORANGE)
        c.line(ear, 5, OUTLINE, closed=True)
        c.fill(blob(P([(sx * 62, -76), (sx * 100, -124), (sx * 100, -52)]), 6), PINK)
    outline = P(blob([(-124, 26), (-108, -52), (-46, -94), (46, -94), (108, -52),
                      (124, 26), (66, 92), (-66, 92)], 10))
    c.fill(move(outline, 10, 14), hexc('8A4418'), alpha=0.4, blur=12)
    c.fill(outline, ORANGE)
    c.line(outline, 5, OUTLINE, closed=True)
    hm = c.mask(outline)
    for dx in (-26, 0, 26):
        c.fill(taper(curve(P([(dx, -94), (dx * 0.8, -58)])), 16), ORANGE_D, clip=hm)
    c.fill(P(ellipse(0, 46, 76, 46)), CREAM, clip=hm)
    # deeply, blissfully shut eyes
    for sx in (-1, 1):
        c.line(P(arc(sx * 48, -10, 30, 18, 15, 165)), 8, INK)
        c.line(P([(sx * 76, -4), (sx * 88, 4)]), 4, INK)
        c.fill(P(ellipse(sx * 74, 28, 24, 13)), PINK, alpha=0.85, blur=4)
    # nose and a smug, contented smile
    c.fill(blob(P([(-13, 20), (13, 20), (0, 33)]), 6), hexc('E9737E'))
    c.line(P(arc(-14, 38, 14, 12, 10, 170)), 5, INK)
    c.line(P(arc(14, 38, 14, 12, 10, 170)), 5, INK)
    # whiskers
    for k in (-1, 0, 1):
        c.line(P(curve([(-66, 40 + k * 10), (-110, 34 + k * 18), (-140, 30 + k * 26)])), 3,
               hexc('FFF4E0'), alpha=0.9)
        c.line(P(curve([(66, 40 + k * 10), (110, 34 + k * 18), (140, 30 + k * 26)])), 3,
               hexc('FFF4E0'), alpha=0.9)


def drool_and_bubble(c):
    P = HEAD
    # a long, happy trickle of drool
    x, y = P.pt(-22, 52)
    c.fill(blob([(x - 5, y), (x + 5, y), (x + 6, y + 40), (x + 11, y + 56),
                 (x, y + 66), (x - 10, y + 56), (x - 6, y + 40)], 6), hexc('CFEFFF'), alpha=0.9)
    # a fat, perfectly round sleep bubble out of one nostril
    bx, by = P.pt(10, 24)
    bx, by = bx + 52, by + 40
    c.fill(circle(bx, by, 32), hexc('D9F2FF'), alpha=0.45)
    c.line(circle(bx, by, 32), 4, WHITE, alpha=0.9, closed=True)
    c.line(arc(bx, by, 22, 22, 200, 260), 6, WHITE, alpha=0.95)
    c.fill(circle(bx + 12, by + 14, 4), WHITE, alpha=0.9)


# -------------------------------------------------------------- the clock

def glove(c, P, x, y, r=24):
    c.fill(P(circle(x, y, r)), WHITE)
    c.line(P(circle(x, y, r)), 5, INK, closed=True)


def clock(c):
    P = CLOCK
    # legs kicking hopelessly in the air
    c.line(P(curve([(-60, 118), (-118, 150), (-176, 140)])), 14, INK)
    c.fill(P(ellipse(-190, 134, 34, 16, -20)), INK)
    c.line(P(curve([(10, 132), (-30, 196), (-96, 226)])), 14, INK)
    c.fill(P(ellipse(-110, 228, 34, 16, 10)), INK)
    # both arms flailing for help
    c.line(P(curve([(-124, -24), (-196, -60), (-230, -140)])), 14, INK)
    glove(c, P, -232, -152, 26)
    c.line(P(curve([(-130, 40), (-200, 50), (-252, 10)])), 14, INK)
    glove(c, P, -262, 2, 26)
    # the far bell, ringing itself silly (ghost copies either side)
    bx, by = -94, -126
    for g, a in ((-18, 0.28), (18, 0.28), (0, 1.0)):
        dome = arc(bx, by, 64, 64, 180, 360) + [(bx + 64, by + 6), (bx - 64, by + 6)]
        dome = move(dome, 0, 0, -35 + g, bx, by)
        c.fill(P(dome), GOLD, alpha=a)
        if a == 1.0:
            c.line(P(dome), 7, GOLD_D, closed=True)
            c.fill(P(move(ellipse(bx - 20, by - 26, 14, 9), 0, 0, -35, bx, by)), hexc('FFF1B8'))
    # the near bell, squashed flat and muffled under a furry cheek
    nb = move(arc(94, -118, 66, 40, 180, 360) + [(160, -114), (28, -114)], 0, 0, 30, 94, -118)
    c.fill(P(nb), GOLD)
    c.line(P(nb), 7, GOLD_D, closed=True)
    # the hammer, a blur
    for ang, a in ((-40, 0.3), (-20, 0.3), (-30, 1.0)):
        stick = move([(0, -128), (0, -182)], 0, 0, ang, 0, -128)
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
    # face: bulging, bloodshot eyes rolled round at the cat
    for sx, r in ((-1, 31), (1, 35)):
        ex, ey = sx * 40, -46
        c.fill(P(ellipse(ex, ey, r, r + 6)), WHITE)
        for k in range(3):
            a = math.radians(150 + k * 25 if sx < 0 else 20 + k * 25)
            c.line(P([(ex + r * 0.95 * math.cos(a), ey + (r + 6) * 0.95 * math.sin(a)),
                      (ex + r * 0.55 * math.cos(a + 0.2), ey + (r + 6) * 0.55 * math.sin(a + 0.2))]),
                   2.5, hexc('E25A5A'))
        c.line(P(ellipse(ex, ey, r, r + 6)), 5, INK, closed=True)
        c.fill(P(circle(ex + 14, ey - 14, 8)), INK)
    # desperate brows, inner ends hiked right up
    c.fill(P(taper([(-76, -82), (-44, -94), (-12, -112)], 15, 0.5, 0.6)), INK)
    c.fill(P(taper([(14, -114), (48, -98), (82, -88)], 15, 0.6, 0.5)), INK)
    # the scream: jaw dropped as far as a clock face allows
    mouth = blob([(-34, -4), (6, -10), (46, 0), (56, 40), (40, 86), (4, 98),
                  (-30, 88), (-48, 44)], 8)
    c.fill(P(mouth), hexc('5E1522'))
    mm = c.mask(P(mouth))
    c.fill(P(ellipse(6, 92, 36, 22)), hexc('F2727F'), clip=mm)
    c.fill(P([(-44, -14), (58, -14), (56, 4), (-44, 4)]), WHITE, clip=mm)
    c.fill(P(blob([(0, 2), (12, 2), (10, 22), (6, 30), (2, 22)], 6)), hexc('D9556A'))
    c.line(P(mouth), 5, INK, closed=True)


def burst(c):
    """A jagged comic bang behind the ringing bell: the loudest thing in the house."""
    P = CLOCK
    bx, by = -94, -126
    pts = []
    for k in range(28):
        a = math.radians(k * 360 / 28 + 4)
        r = 182 if k % 2 == 0 else 118
        pts.append((bx + r * math.cos(a), by + r * math.sin(a)))
    c.fill(P(pts), hexc('FFFDF2'))
    c.line(P(pts), 8, hexc('E5483E'), closed=True)


def ghost(c):
    """Doubled outlines of the clock body, a frame behind: it is rattling."""
    P = CLOCK
    for dx, dy, a in ((-30, 12, 0.6), (-54, 22, 0.3)):
        c.line(P(circle(dx, dy, 142)), 7, RED_D, alpha=a, closed=True)


def shake(c):
    """Rattle lines, flying sweat and a sprung spring: it is giving everything."""
    P = CLOCK
    for k in range(3):
        r = 168 + k * 24
        c.line(P(arc(0, 0, r, r, 98, 128)), 6, INK, alpha=0.55)
        c.line(P(arc(0, 0, r, r, 150, 200)), 6, INK, alpha=0.55)
    # little shock strokes round the ringing bell
    bx, by = -94, -126
    for k in range(5):
        a = math.radians(200 + k * 26)
        c.line(P([(bx + 82 * math.cos(a), by + 82 * math.sin(a)),
                  (bx + 112 * math.cos(a), by + 112 * math.sin(a))]), 7, INK, alpha=0.8)
    for x, y, s in ((-170, -90, 1.0), (-200, -30, 0.8), (-40, -200, 0.9),
                    (-150, 90, 0.9), (60, -190, 0.8), (-250, -100, 0.7)):
        dx, dy = P.pt(x, y)
        c.fill(blob([(dx, dy - 18 * s), (dx + 11 * s, dy + 4 * s), (dx, dy + 14 * s),
                     (dx - 11 * s, dy + 4 * s)], 6), hexc('BFE8FF'))


def main():
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    c = Canvas(W, H)
    room(c)
    cushion(c)
    burst(c)
    cat_body(c)
    ghost(c)
    clock(c)
    shake(c)
    cat_head(c)
    # the other foreleg wrapped right round the clock, holding it tight
    leg(c, curve([(604, 640), (500, 690), (396, 716), (286, 724)]), 60, (268, 722), 184)
    drool_and_bubble(c)
    data = c.png()
    with open(os.path.join(out_dir, 'entry.png'), 'wb') as f:
        f.write(data)


if __name__ == '__main__':
    main()
