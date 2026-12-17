"""A small vector painter in pure Python: anti-aliased polygon fills,
gradients, soft blur, clipping and a PNG encoder. Standard library only."""

import math
import struct
import zlib


# ---------------------------------------------------------------- shapes

def ellipse(cx, cy, rx, ry, rot=0.0, n=None):
    """Ellipse outline; rot in degrees."""
    if n is None:
        n = max(24, int(2 * math.pi * max(rx, ry) / 3))
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    out = []
    for i in range(n):
        t = 2 * math.pi * i / n
        x, y = rx * math.cos(t), ry * math.sin(t)
        out.append((cx + x * c - y * s, cy + x * s + y * c))
    return out


def circle(cx, cy, r, n=None):
    return ellipse(cx, cy, r, r, 0.0, n)


def arc(cx, cy, rx, ry, a0, a1, n=None):
    """Points along an elliptical arc; degrees, y axis down."""
    if n is None:
        n = max(6, int(abs(a1 - a0) / 360 * 2 * math.pi * max(rx, ry) / 3))
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n)))
            for i in range(n + 1)]


def rrect(x0, y0, x1, y1, r):
    r = min(r, (x1 - x0) / 2, (y1 - y0) / 2)
    out = []
    for cx, cy, a0 in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0),
                       (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        out += arc(cx, cy, r, r, a0, a0 + 90, max(4, int(r / 2)))
    return out


def move(pts, dx=0.0, dy=0.0, rot=0.0, ox=0.0, oy=0.0, sx=1.0, sy=1.0):
    """Scale and rotate (degrees) about (ox, oy), then translate."""
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    out = []
    for x, y in pts:
        x, y = (x - ox) * sx, (y - oy) * sy
        out.append((ox + x * c - y * s + dx, oy + x * s + y * c + dy))
    return out


def _cr(p0, p1, p2, p3, t):
    t2, t3 = t * t, t * t * t
    return tuple(0.5 * (2 * p1[k] + (-p0[k] + p2[k]) * t +
                        (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t2 +
                        (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * t3)
                 for k in (0, 1))


def blob(points, n=10):
    """Closed smooth curve through the points (Catmull-Rom)."""
    m = len(points)
    out = []
    for i in range(m):
        q = [points[(i + j) % m] for j in (-1, 0, 1, 2)]
        out += [_cr(*q, j / n) for j in range(n)]
    return out


def curve(points, n=10):
    """Open smooth curve through the points."""
    m = len(points)
    out = []
    for i in range(m - 1):
        q = [points[max(i - 1, 0)], points[i], points[i + 1], points[min(i + 2, m - 1)]]
        out += [_cr(*q, j / n) for j in range(n)]
    out.append(points[-1])
    return out


def stroke(pts, width, closed=False):
    """Contours covering a thick polyline with round joins and caps."""
    r = width / 2
    out = []
    m = len(pts)
    for i in range(m if closed else m - 1):
        (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % m]
        L = math.hypot(x1 - x0, y1 - y0)
        if L < 1e-9:
            continue
        nx, ny = -(y1 - y0) / L * r, (x1 - x0) / L * r
        out.append([(x0 + nx, y0 + ny), (x1 + nx, y1 + ny),
                    (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)])
    if r > 0.8:
        k = max(8, int(r * 1.5))
        out += [circle(x, y, r, k) for x, y in pts]
    return out


def taper(pts, width, start=0.15, end=1.0):
    """A stroke that swells from the start to the middle and thins again."""
    n = len(pts)
    a_side, b_side = [], []
    for i, (x, y) in enumerate(pts):
        p, q = pts[max(i - 1, 0)], pts[min(i + 1, n - 1)]
        dx, dy = q[0] - p[0], q[1] - p[1]
        L = math.hypot(dx, dy) or 1
        t = i / (n - 1)
        w = width / 2 * (start + (1 - start) * math.sin(math.pi * t) ** 0.7) if t < 0.5 else \
            width / 2 * (end + (1 - end) * math.sin(math.pi * t) ** 0.7)
        a_side.append((x - dy / L * w, y + dx / L * w))
        b_side.append((x + dy / L * w, y - dx / L * w))
    return a_side + b_side[::-1]


def _area(c):
    s = 0.0
    for i in range(len(c)):
        x0, y0 = c[i]
        x1, y1 = c[(i + 1) % len(c)]
        s += x0 * y1 - x1 * y0
    return s / 2


# ------------------------------------------------------------- rasterise

def raster(contours, w, h, ss=4):
    """Coverage mask {y: (x0, [coverage...])}, nonzero winding with every
    contour oriented the same way (so overlapping pieces union)."""
    if contours and isinstance(contours[0][0], (int, float)):
        contours = [contours]
    edges = []
    xs_all = []
    for c in contours:
        if len(c) < 3:
            continue
        flip = _area(c) < 0
        n = len(c)
        for i in range(n):
            x0, y0 = c[i]
            x1, y1 = c[(i + 1) % n]
            xs_all.append(x0)
            if y0 == y1:
                continue
            d = 1
            if y0 > y1:
                x0, y0, x1, y1 = x1, y1, x0, y0
                d = -1
            if flip:
                d = -d
            edges.append((y0, y1, x0, (x1 - x0) / (y1 - y0), d))
    if not edges:
        return {}
    ymin = max(0, int(math.floor(min(e[0] for e in edges))))
    ymax = min(h - 1, int(math.ceil(max(e[1] for e in edges))))
    xmin = max(0, int(math.floor(min(xs_all))))
    xmax = min(w - 1, int(math.ceil(max(xs_all))))
    if ymin > ymax or xmin > xmax:
        return {}
    buckets = {}
    for e in edges:
        for y in range(max(ymin, int(e[0])), min(ymax, int(math.ceil(e[1]))) + 1):
            buckets.setdefault(y, []).append(e)
    W = xmax - xmin + 1
    inv = 1.0 / ss
    rows = {}
    for py in range(ymin, ymax + 1):
        es = buckets.get(py)
        if not es:
            continue
        acc = [0.0] * (W + 1)
        diff = [0.0] * (W + 2)
        hit = False
        for s in range(ss):
            sy = py + (s + 0.5) * inv
            xs = [(x0 + (sy - y0) * k, d) for (y0, y1, x0, k, d) in es if y0 <= sy < y1]
            if len(xs) < 2:
                continue
            xs.sort()
            wnd = 0
            for j in range(len(xs) - 1):
                wnd += xs[j][1]
                if wnd == 0:
                    continue
                a = max(0.0, xs[j][0] - xmin)
                b = min(float(W), xs[j + 1][0] - xmin)
                if b <= a:
                    continue
                hit = True
                ia, ib = int(a), int(b)
                if ia == ib:
                    acc[ia] += (b - a) * inv
                else:
                    acc[ia] += (ia + 1 - a) * inv
                    diff[ia + 1] += inv
                    diff[ib] -= inv
                    if ib < W:
                        acc[ib] += (b - ib) * inv
        if not hit:
            continue
        run = 0.0
        row = [0.0] * W
        for i in range(W):
            run += diff[i]
            v = acc[i] + run
            row[i] = 1.0 if v > 1.0 else v
        rows[py] = (xmin, row)
    return rows


def blur_mask(mask, radius, w, h):
    """Three box passes, close to a gaussian."""
    if not mask or radius <= 0:
        return mask
    pad = int(radius * 2) + 2
    y0 = max(0, min(mask) - pad)
    y1 = min(h - 1, max(mask) + pad)
    x0 = max(0, min(v[0] for v in mask.values()) - pad)
    x1 = min(w - 1, max(v[0] + len(v[1]) for v in mask.values()) + pad)
    W, H = x1 - x0 + 1, y1 - y0 + 1
    grid = [[0.0] * W for _ in range(H)]
    for y, (mx, row) in mask.items():
        g = grid[y - y0]
        off = mx - x0
        for i, v in enumerate(row):
            if 0 <= off + i < W:
                g[off + i] = v
    r = max(1, int(round(radius / 1.7)))
    k = 2 * r + 1

    def box(line, n):
        p = [0.0] * (n + 1)
        acc = 0.0
        for i in range(n):
            acc += line[i]
            p[i + 1] = acc
        return [(p[min(n, i + r + 1)] - p[max(0, i - r)]) / k for i in range(n)]

    for _ in range(3):
        grid = [box(g, W) for g in grid]
        cols = [box([grid[y][x] for y in range(H)], H) for x in range(W)]
        grid = [[cols[x][y] for x in range(W)] for y in range(H)]
    out = {}
    for j in range(H):
        if max(grid[j]) > 1e-4:
            out[y0 + j] = (x0, grid[j])
    return out


def intersect(m1, m2):
    out = {}
    for y, (xa, ra) in m1.items():
        if y not in m2:
            continue
        xb, rb = m2[y]
        lo, hi = max(xa, xb), min(xa + len(ra), xb + len(rb))
        if hi > lo:
            out[y] = (lo, [ra[x - xa] * rb[x - xb] for x in range(lo, hi)])
    return out


# ---------------------------------------------------------------- paints

def hexc(s):
    s = s.lstrip('#')
    return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16))


def mix(a, b, t):
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t)


def linear(p0, p1, cols):
    """Linear gradient through evenly spaced colour stops."""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L2 = dx * dx + dy * dy
    n = len(cols) - 1

    def f(x, y):
        t = ((x - p0[0]) * dx + (y - p0[1]) * dy) / L2
        t = 0.0 if t < 0 else 1.0 if t > 1 else t
        k = min(n - 1, int(t * n))
        return mix(cols[k], cols[k + 1], t * n - k)
    return f


def radial(cx, cy, r, c0, c1, ry=None):
    ry = ry or r

    def f(x, y):
        t = math.hypot((x - cx) / r, (y - cy) / ry)
        return mix(c0, c1, 1.0 if t > 1 else t)
    return f


# ---------------------------------------------------------------- canvas

class Canvas:
    def __init__(self, w, h, bg=(255, 255, 255)):
        self.w, self.h = w, h
        self.r = [float(bg[0])] * (w * h)
        self.g = [float(bg[1])] * (w * h)
        self.b = [float(bg[2])] * (w * h)

    def mask(self, contours):
        return raster(contours, self.w, self.h)

    def fill(self, contours, paint, alpha=1.0, blur=0, clip=None, mask=None):
        m = mask if mask is not None else raster(contours, self.w, self.h)
        if blur:
            m = blur_mask(m, blur, self.w, self.h)
        if clip is not None:
            m = intersect(m, clip)
        self.paint(m, paint, alpha)
        return m

    def line(self, pts, width, paint, alpha=1.0, closed=False, blur=0, clip=None):
        return self.fill(stroke(pts, width, closed), paint, alpha, blur, clip)

    def paint(self, m, paint, alpha=1.0):
        R, G, B, w = self.r, self.g, self.b, self.w
        func = callable(paint)
        if not func:
            pr, pg, pb = paint
        for y, (x0, row) in m.items():
            base = y * w + x0
            for i, c in enumerate(row):
                if c <= 0.0005:
                    continue
                a = c * alpha
                j = base + i
                if func:
                    pr, pg, pb = paint(x0 + i + 0.5, y + 0.5)
                R[j] += (pr - R[j]) * a
                G[j] += (pg - G[j]) * a
                B[j] += (pb - B[j]) * a

    def full(self, paint):
        w = self.w
        for y in range(self.h):
            for x in range(w):
                j = y * w + x
                self.r[j], self.g[j], self.b[j] = paint(x + 0.5, y + 0.5)

    def png(self):
        w, h = self.w, self.h
        R, G, B = self.r, self.g, self.b
        raw = bytearray()
        prev = bytes(w * 3)
        for y in range(h):
            row = bytearray(w * 3)
            base = y * w
            for x in range(w):
                j = base + x
                row[3 * x] = max(0, min(255, int(R[j] + 0.5)))
                row[3 * x + 1] = max(0, min(255, int(G[j] + 0.5)))
                row[3 * x + 2] = max(0, min(255, int(B[j] + 0.5)))
            raw.append(2)  # filter "Up": smooth artwork compresses well
            raw += bytes((row[k] - prev[k]) & 255 for k in range(w * 3))
            prev = row

        def chunk(t, d):
            return (struct.pack('>I', len(d)) + t + d +
                    struct.pack('>I', zlib.crc32(t + d) & 0xffffffff))
        return (b'\x89PNG\r\n\x1a\n' +
                chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0)) +
                chunk(b'IDAT', zlib.compress(bytes(raw), 9)) + chunk(b'IEND', b''))
