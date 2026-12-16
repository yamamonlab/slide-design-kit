"""らくがき図解スライドの手描きの形を作る道具（標準ライブラリだけ・決まった乱数で毎回同じ形）。

どの関数も SVG の要素の文字列を返す。1枚の図は svg() で1つの <svg> に包む。
文字は SVG に入れず、HTML の文字（24px 以上）を図の上に重ねる（読みやすさのため揺らさない）。

線の描き方：1本の線を、少しずらして2回引く（鉛筆で2度なぞった線）。曲がりは長さの 2% ほど。
箱の2度目の線は、描き始めを少し通り越して終える（角で線が重なる）。
"""
import math
import random

INK = '#1F1E1C'
INK3 = '#63605B'
MID = '#8C8984'
SOFT = '#D9D6CF'
SURFACE = '#FFFFFF'
SUNK = '#F2F0EB'
ACCENT = '#C23A22'
MARKER = '#FBE38E'
CH = {  # 章の色：面（tint）と、下線・番号の縁（deep）
    1: ('#FFEC99', '#C99700'),
    2: ('#B2F2BB', '#3F9A4A'),
    3: ('#A5D8FF', '#3F78C9'),
    4: ('#D0BFFF', '#7D5BC4'),
    5: ('#FFC9C9', '#CF4F6B'),
    6: ('#FFD8A8', '#D9772B'),
}
SW = 3  # 線の太さ（スライドの実寸）。細く軽い線（Excalidraw の線に近い）
DEEP_OF = {v[0]: v[1] for v in CH.values()}  # 章の色で塗った箱は、枠も同じ色の濃いほうで描く


def _r(seed):
    return random.Random(seed)


def _stroke_line(x1, y1, x2, y2, R, bow=0.02, jit=2.6):
    """1本の線を、少し曲げて引く（3次ベジエ1本）。"""
    L = math.hypot(x2 - x1, y2 - y1) or 1
    nx, ny = -(y2 - y1) / L, (x2 - x1) / L
    b = L * bow
    j = lambda: R.uniform(-jit, jit)
    c1 = (x1 + (x2 - x1) * 0.3 + nx * R.uniform(-b, b), y1 + (y2 - y1) * 0.3 + ny * R.uniform(-b, b))
    c2 = (x1 + (x2 - x1) * 0.7 + nx * R.uniform(-b, b), y1 + (y2 - y1) * 0.7 + ny * R.uniform(-b, b))
    return (f'M{x1 + j():.1f} {y1 + j():.1f} C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} '
            f'{x2 + j():.1f} {y2 + j():.1f}')


def line(x1, y1, x2, y2, seed=1, stroke=INK, sw=SW, double=True, dash=None):
    """2度なぞった線。"""
    R = _r(seed)
    d = _stroke_line(x1, y1, x2, y2, R)
    if double:
        d += ' ' + _stroke_line(x1, y1, x2, y2, R, jit=3.6)
    da = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"{da}/>'


def _round_rect_pts(x, y, w, h, r, R, jit):
    """角の丸い四角の輪郭を点列で（手の揺れつき）。"""
    arcs = []
    corners = [(x + w - r, y + r, -90), (x + w - r, y + h - r, 0), (x + r, y + h - r, 90), (x + r, y + r, 180)]
    for cx, cy, a0 in corners:
        arc = []
        for k in range(4):
            a = math.radians(a0 + k * 30)
            arc.append((cx + math.cos(a) * r + R.uniform(-jit * 0.5, jit * 0.5), cy + math.sin(a) * r + R.uniform(-jit * 0.5, jit * 0.5)))
        arcs.append(arc)
    pts = []
    for i, arc in enumerate(arcs):
        pts += arc
        (ax, ay), (bx, by) = arc[-1], arcs[(i + 1) % 4][0]
        L = math.hypot(bx - ax, by - ay)
        n = max(2, int(L / 120))
        for k in range(1, n):  # 辺の途中にも点を置き、角で線がはみ出さないようにする
            t = k / n
            pts.append((ax + (bx - ax) * t + R.uniform(-jit, jit), ay + (by - ay) * t + R.uniform(-jit, jit)))
    return pts


def _poly_path(pts, close=True):
    d = f'M{pts[0][0]:.1f} {pts[0][1]:.1f}'
    n = len(pts)
    for i in range(1, n + (1 if close else 0)):
        p0, p1, p2, p3 = pts[(i - 2) % n], pts[(i - 1) % n], pts[i % n], pts[(i + 1) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f' C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}'
    return d + (' Z' if close else '')


def box(x, y, w, h, seed=1, fill=SURFACE, stroke=None, sw=SW, r=18, dash=None, wob=1.0):
    """手描きの箱：少しずれた面の上に、2度なぞった角丸の枠。2度目は描き始めを通り越して終える。wob を上げると縁の揺れが強くなる（全体の地図のカードは 2.4）。"""
    R = _r(seed)
    out = []
    stroke = stroke or DEEP_OF.get(fill, INK)
    if fill and fill != 'none':
        fp = _round_rect_pts(x + R.uniform(-5, 5), y + R.uniform(-5, 5), w, h, r, R, 1.4)
        out.append(f'<path d="{_poly_path(fp)}" fill="{fill}" stroke="none"/>')
    da = f' stroke-dasharray="{dash}"' if dash else ''
    p = _round_rect_pts(x, y, w, h, r, R, 2.2 * wob)
    out.append(f'<path d="{_poly_path(p)}" fill="none" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"{da}/>')
    if not dash:
        q = _round_rect_pts(x, y, w, h, r, R, 3.4 * wob)
        k = R.randint(0, len(q) - 1)
        q = q[k:] + q[:k]
        q = q + [(q[0][0] + R.uniform(-4, 4), q[0][1] + R.uniform(-4, 4)), (q[1][0] + R.uniform(-5, 5), q[1][1] + R.uniform(-5, 5))]
        out.append(f'<path d="{_poly_path(q, close=False)}" fill="none" stroke="{stroke}" stroke-width="{sw * 0.8:.1f}" stroke-linejoin="round" stroke-linecap="round"/>')
    return ''.join(out)


def ellipse(cx, cy, rx, ry, seed=1, fill='none', stroke=INK, sw=SW, passes=2, open_gap=0.0):
    """手描きの丸。open_gap>0 で描き始めと終わりを少し重ねる（囲みの印）。"""
    R = _r(seed)
    out = []
    if fill != 'none':
        out.append(f'<ellipse cx="{cx + R.uniform(-2, 2):.1f}" cy="{cy + R.uniform(-2, 2):.1f}" rx="{rx}" ry="{ry}" fill="{fill}"/>')
    for k in range(passes):
        a0 = R.uniform(0, math.tau)
        n = 10
        span = math.tau * (1 + open_gap)
        pts = []
        for i in range(n + 1):
            a = a0 + span * i / n
            f = 1 + R.uniform(-0.045, 0.045)
            pts.append((cx + math.cos(a) * rx * f, cy + math.sin(a) * ry * f))
        out.append(f'<path d="{_poly_path(pts, close=open_gap == 0)}" fill="none" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"/>')
    return ''.join(out)


def arrow(points, seed=1, stroke=INK, sw=SW, head=16, dash=None):
    """手描きの矢印。points は折れ線の点列。最後の点に開いた矢じり。"""
    R = _r(seed)
    out = []
    for i in range(len(points) - 1):
        (x1, y1), (x2, y2) = points[i], points[i + 1]
        out.append(line(x1, y1, x2, y2, seed=R.randint(1, 9999), stroke=stroke, sw=sw, double=False, dash=dash))
    (x1, y1), (x2, y2) = points[-2], points[-1]
    a = math.atan2(y2 - y1, x2 - x1)
    for s in (1, -1):
        b = a + math.pi - s * math.radians(28 + R.uniform(-4, 4))
        hx, hy = x2 + math.cos(b) * head, y2 + math.sin(b) * head
        out.append(line(x2, y2, hx, hy, seed=R.randint(1, 9999), stroke=stroke, sw=sw, double=False))
    return ''.join(out)


def curve_arrow(x1, y1, x2, y2, bend=0.25, seed=1, stroke=INK, sw=SW, head=16):
    """ゆるく曲がった矢印（人の群れからサーバーへ、など）。"""
    R = _r(seed)
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    L = math.hypot(x2 - x1, y2 - y1)
    nx, ny = -(y2 - y1) / L, (x2 - x1) / L
    cx, cy = mx + nx * L * bend, my + ny * L * bend
    out = [f'<path d="M{x1:.1f} {y1:.1f} Q{cx:.1f} {cy:.1f} {x2:.1f} {y2:.1f}" fill="none" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"/>']
    a = math.atan2(y2 - cy, x2 - cx)
    for s in (1, -1):
        b = a + math.pi - s * math.radians(28 + R.uniform(-4, 4))
        out.append(line(x2, y2, x2 + math.cos(b) * head, y2 + math.sin(b) * head, seed=R.randint(1, 9999), stroke=stroke, sw=sw, double=False))
    return ''.join(out)


# ---- 棒人間（名前のない人。顔は描かない） ----

POSES = ('stand', 'walk', 'hand', 'sit')


def stick(x, foot, h=120, pose='stand', seed=1, stroke=INK, sw=None):
    """棒人間。x は体の中心、foot は足元の y、h は背の高さ。顔・表情は描かない。線は背に合わせて太くする。"""
    if sw is None:
        sw = 2.5 if h < 100 else (3 if h < 260 else 3.5)
    R = _r(seed)
    s = h / 120
    hr = 13 * s
    hy = foot - h + hr
    neck = hy + hr
    hip = foot - 48 * s
    sh = neck + 12 * s
    j = lambda v=1.2: R.uniform(-v, v) * s
    out = [ellipse(x, hy, hr, hr, seed=R.randint(1, 9999), stroke=stroke, sw=sw, passes=1)]
    L = lambda a, b, c, d: line(a, b, c, d, seed=R.randint(1, 9999), stroke=stroke, sw=sw, double=False)
    if pose == 'sit':
        hip = foot - 36 * s
        out.append(L(x, neck, x + j(), hip))
        out.append(L(x, hip, x + 30 * s, hip + j()))
        out.append(L(x + 30 * s, hip, x + 30 * s + j(), foot))
        out.append(L(x, sh, x + 26 * s, sh + 18 * s))
        out.append(L(x, sh, x - 16 * s, sh + 22 * s))
        return ''.join(out)
    out.append(L(x, neck, x + j(), hip))
    if pose == 'walk':
        out.append(L(x, hip, x - 20 * s, foot + j()))
        out.append(L(x, hip, x + 18 * s, foot + j()))
        out.append(L(x, sh, x - 20 * s, sh + 24 * s))
        out.append(L(x, sh, x + 22 * s, sh + 20 * s))
    else:
        out.append(L(x, hip, x - 16 * s + j(), foot))
        out.append(L(x, hip, x + 16 * s + j(), foot))
        if pose == 'hand':
            out.append(L(x, sh, x + 20 * s, sh - 34 * s))
        else:
            out.append(L(x, sh, x + 20 * s, sh + 28 * s))
        out.append(L(x, sh, x - 20 * s, sh + 28 * s))
    return ''.join(out)


def crowd(x, y, w, h, n, fig=90, seed=1, pose_mix=('stand', 'walk', 'stand', 'hand')):
    """棒人間の群れ。人数で量を見せる。x,y,w,h は群れを置く範囲（足元が h の中に収まる）。"""
    R = _r(seed)
    cols = max(1, int(round(math.sqrt(n * w / max(h, 1)))))
    rows = math.ceil(n / cols)
    dx = w / cols
    dy = (h - fig) / max(rows - 1, 1) if rows > 1 else 0
    out = []
    k = 0
    for r in range(rows):
        for c in range(cols):
            if k >= n:
                break
            cx = x + dx * (c + 0.5) + R.uniform(-dx * 0.18, dx * 0.18)
            foot = y + fig + dy * r + R.uniform(-6, 6)
            out.append(stick(cx, foot, fig, pose_mix[k % len(pose_mix)], seed=seed * 100 + k))
            k += 1
    return ''.join(out)


# ---- 手描きの強調（1枚に1つまで） ----

def underline(x, y, w, color=INK, seed=1, sw=4):
    """見出しの下の手描きの線（章の色）。"""
    R = _r(seed)
    d = f'M{x:.1f} {y + R.uniform(-1, 1):.1f} C{x + w * 0.3:.1f} {y + R.uniform(-3, 3):.1f} {x + w * 0.7:.1f} {y + R.uniform(-3, 3):.1f} {x + w:.1f} {y + R.uniform(-2, 2):.1f}'
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round"/>'


def marker(x, y, w, h, seed=1, color=MARKER):
    """蛍光ペン：語の下半分にかかる、端の揺れた帯。"""
    R = _r(seed)
    pts = [(x + R.uniform(-4, 2), y + R.uniform(-2, 2)), (x + w + R.uniform(-2, 6), y + R.uniform(-3, 1)),
           (x + w + R.uniform(-2, 4), y + h + R.uniform(-2, 2)), (x + R.uniform(-2, 4), y + h + R.uniform(-1, 3))]
    d = 'M' + ' L'.join(f'{a:.1f} {b:.1f}' for a, b in pts) + ' Z'
    return f'<path d="{d}" fill="{color}"/>'


def circle_mark(x, y, w, h, seed=1, color=ACCENT, sw=4):
    """語をぐるりと囲む印（描き終わりが少し重なる）。"""
    return ellipse(x + w / 2, y + h / 2, w / 2 + 16, h / 2 + 12, seed=seed, stroke=color, sw=sw, passes=1, open_gap=0.12)


def strike(x, y, w, seed=1, color=ACCENT, sw=5):
    """取り消し線（古い考えを消す）。"""
    return line(x - 8, y + 3, x + w + 8, y - 3, seed=seed, stroke=color, sw=sw, double=False)


def scribble(x, y, w, h, seed=1, color=INK, sw=3):
    """ぐしゃぐしゃの線（混乱・手に負えない）。"""
    R = _r(seed)
    pts = [(x + R.uniform(0, w), y + R.uniform(0, h)) for _ in range(14)]
    return f'<path d="{_poly_path(pts, close=False)}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'


def check(x, y, s=28, seed=1, color=INK, sw=4):
    """済みのチェック。"""
    return (line(x, y + s * 0.5, x + s * 0.38, y + s * 0.9, seed=seed, stroke=color, sw=sw, double=False)
            + line(x + s * 0.38, y + s * 0.9, x + s, y, seed=seed + 1, stroke=color, sw=sw, double=False))


# ---- 吹き出し・ボード・章の中の現在地 ----

def bubble(x, y, w, h, seed=1, fill=SURFACE, stroke=None, sw=SW, tail='bl'):
    """吹き出し：角の丸い箱に、短いしっぽ。tail は bl（左下）・br（右下）・l（左）・r（右）・None。"""
    R = _r(seed)
    stroke = stroke or DEEP_OF.get(fill, INK)
    out = [box(x, y, w, h, seed=seed, fill=fill, stroke=stroke, sw=sw, r=30)]
    t = {'bl': ((x + 70, y + h), (x + 40, y + h + 44), (x + 120, y + h)),
         'br': ((x + w - 70, y + h), (x + w - 40, y + h + 44), (x + w - 120, y + h)),
         'l': ((x, y + h / 2 - 22), (x - 44, y + h / 2 + 6), (x, y + h / 2 + 22)),
         'r': ((x + w, y + h / 2 - 22), (x + w + 44, y + h / 2 + 6), (x + w, y + h / 2 + 22))}.get(tail)
    if t:
        (ax, ay), (bx, by), (cx, cy) = t
        out.append(f'<path d="M{ax:.1f} {ay:.1f} L{bx:.1f} {by:.1f} L{cx:.1f} {cy:.1f} Z" fill="{fill}" stroke="none"/>')
        out.append(line(ax, ay, bx, by, seed=R.randint(1, 9999), stroke=stroke, sw=sw, double=False))
        out.append(line(bx, by, cx, cy, seed=R.randint(1, 9999), stroke=stroke, sw=sw, double=False))
    return ''.join(out)


def board(x, y, w, h, seed=1, fill=SURFACE, stroke=None, sw=SW, rows=3):
    """書きかけのボード：箱の中に、長さの違う手描きの行。成果物（まとめ・一覧）を表す。"""
    R = _r(seed)
    stroke = stroke or DEEP_OF.get(fill, INK)
    out = [box(x, y, w, h, seed=seed, fill=fill, stroke=stroke, sw=sw, r=14)]
    for k in range(rows):
        yy = y + h * (k + 1) / (rows + 1)
        ww = (w - 2 * w * 0.16) * (1 - 0.22 * k)
        out.append(line(x + w * 0.16, yy, x + w * 0.16 + ww, yy, seed=R.randint(1, 9999), stroke=stroke, sw=max(2.5, sw * 0.7), double=False))
    return ''.join(out)


def steps(x, y, n, now, gap=120, r=14, color=INK, fill=MARKER):
    """章の中の現在地：小さな丸を n 個並べ、now 番目（1から）だけ塗る。済みは墨で塗る。語は HTML で下に添える。"""
    out = [line(x, y, x + gap * (n - 1), y, seed=n * 11 + now, stroke=MID, sw=2.5, double=False)]
    for i in range(n):
        f = fill if i + 1 == now else (MID if i + 1 < now else SURFACE)
        out.append(ellipse(x + gap * i, y, r, r, seed=70 + i, fill=f, stroke=color if i + 1 <= now else MID, sw=3, passes=1))
    return ''.join(out)


# ---- 整った線のアイコン（手描きにしない。章の色で、角の丸い 2px 相当の線） ----

ICONS = {  # 24×24 の格子。このキットのために描いた、単純な形だけ
    'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
    'chat': '<path d="M4 5h16v11H10l-4 4v-4H4z"/>',
    'users': '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.4 2.7-6 6-6s6 2.6 6 6"/><circle cx="17.5" cy="9" r="2.4"/><path d="M16.5 14.2c2.6.4 4.5 2.6 4.5 5.8"/>',
    'calendar': '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M8 3v4M16 3v4"/>',
    'glass': '<path d="M6 4h12l-1.4 8.2a4.7 4.7 0 0 1-9.2 0z"/><path d="M12 16.5V20M8 20h8"/>',
    'bulb': '<path d="M12 3a6 6 0 0 0-3.5 10.9V16h7v-2.1A6 6 0 0 0 12 3z"/><path d="M9.5 19h5M10.5 21.5h3"/>',
    'flag': '<path d="M5 21V4M5 5h13l-2.6 4 2.6 4H5"/>',
    'share': '<circle cx="6" cy="12" r="2.6"/><circle cx="18" cy="6" r="2.6"/><circle cx="18" cy="18" r="2.6"/><path d="M8.3 10.8l7.4-3.6M8.3 13.2l7.4 3.6"/>',
    'board': '<rect x="5" y="5" width="14" height="16" rx="2"/><rect x="9" y="3" width="6" height="4" rx="1"/><path d="M9 12h6M9 16h4"/>',
    'mic': '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M6 11a6 6 0 0 0 12 0M12 17v4M9 21h6"/>',
    'spark': '<path d="M12 3l2.2 6.8L21 12l-6.8 2.2L12 21l-2.2-6.8L3 12l6.8-2.2z"/>',
    'database': '<ellipse cx="12" cy="6" rx="7" ry="3"/><path d="M5 6v12c0 1.7 3.1 3 7 3s7-1.3 7-3V6M5 12c0 1.7 3.1 3 7 3s7-1.3 7-3"/>',
    'server': '<rect x="4" y="4" width="16" height="7" rx="2"/><rect x="4" y="13" width="16" height="7" rx="2"/><path d="M8 7.5h.01M8 16.5h.01"/>',
    'split': '<path d="M4 12h6M10 12l8-6M10 12l8 6M10 12h8"/><path d="M15 4.5l3 1.5-1.5 3M15 19.5l3-1.5-1.5-3M16 10l2 2-2 2"/>',
    'steps': '<path d="M3 19h5v-5h5V9h5V4h3"/>',
    'box': '<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z"/><path d="M4 7.5l8 4.5 8-4.5M12 12v9"/>',
    'check': '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l3 3 5-6"/>',
    'camera': '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7l1.5-3h5L16 7"/><circle cx="12" cy="13.5" r="3.5"/>',
    'qr': '<rect x="4" y="4" width="6" height="6" rx="1"/><rect x="14" y="4" width="6" height="6" rx="1"/><rect x="4" y="14" width="6" height="6" rx="1"/><path d="M14 14h2v2M20 14v2M14 20h2M18 18h2v2"/>',
}


def icon(name, x, y, size=48, color=INK, sw=2):
    """整った線のアイコン。左上が (x, y)。色は章の色（deep-n）か墨。意味は必ずラベルの語でも言う。"""
    s = size / 24
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.3f})" fill="none" stroke="{color}" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</g>')


def flow_dot(points, dur=1.6, r=8, color='#3F78C9', begin=0.0):
    """線の上を流れ続ける小さな点（発表の画面だけ動く。書き出しでは線の始点に止まる）。points は折れ線の点列。"""
    (x0, y0) = points[0]
    d = 'M0 0' + ''.join(f' L{x - x0:.1f} {y - y0:.1f}' for x, y in points[1:])
    return (f'<circle cx="{x0:.1f}" cy="{y0:.1f}" r="{r}" fill="{color}">'
            f'<animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite" path="{d}"/></circle>')


# ---- 本物の素材の枠 ----

def real_slot(x, y, w, h, seed=1):
    """本物（ロゴ・写真・画面）を置く場所の見本：灰の破線の枠。デッキでは本物の画像に差し替える。"""
    return box(x, y, w, h, seed=seed, fill=SUNK, stroke=MID, sw=2.5, r=12, dash='10 8')


def avatar(cx, cy, r=56, seed=1, ring=INK):
    """名前のある人の丸枠。中は本物の人物の線画（Open Peeps など）に差し替える。見本は胸像の線だけ。"""
    s = r / 56
    out = [ellipse(cx, cy, r, r, seed=seed, fill=SURFACE, stroke=ring, sw=SW)]
    out.append(f'<circle cx="{cx}" cy="{cy - 12 * s:.1f}" r="{14 * s:.1f}" fill="none" stroke="{MID}" stroke-width="2.5"/>')
    out.append(f'<path d="M{cx - 28 * s:.1f} {cy + 34 * s:.1f} C{cx - 26 * s:.1f} {cy + 12 * s:.1f} {cx + 26 * s:.1f} {cy + 12 * s:.1f} {cx + 28 * s:.1f} {cy + 34 * s:.1f}" fill="none" stroke="{MID}" stroke-width="2.5"/>')
    return ''.join(out)


def svg(w, h, body, label=None, style=''):
    a = f'aria-label="{label}"' if label else 'aria-hidden="true"'
    st = f' style="{style}"' if style else ''
    return f'<svg {a} width="{w}" height="{h}" viewBox="0 0 {w} {h}"{st}>{body}</svg>'
