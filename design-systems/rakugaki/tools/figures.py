"""スライド共通の土台（Kiban）の「図とグラフ」の型を、らくがき図解の手描きと動きで組む道具。

型の選び方・箱の意味・上限（ノード7・強調2・注記2）は土台の決まりのまま。見た目だけを手描きにし、
土台にはない「拍」を足す（どの関数も、要素を Scene の拍に足す。クリックのたびに次の要素が描かれる）。

どの関数も (sc, …, step=始める拍) を受け取り、次に使える拍の番号を返す。座標は図の領域（1728×660）の中。
"""
import sketch as S
from stage import p

KINDS = ('normal', 'focus', 'ai', 'store', 'external', 'tbd')


def fs(n, lh=1.36):
    return f'font-size:{n}px;line-height:{n * lh:.0f}px;'


def node(x, y, w, h, kind='normal', ch=1, seed=1):
    """箱の意味（土台の「ノードの意味」）を、らくがき図解の見た目にする。戻り値は SVG。
    normal ふつう／focus 焦点（2つまで）／ai AIが担う工程／store 置き場／external 外部／tbd 任意・未確定。
    色だけで伝えないよう、焦点・外部・未確定にはラベルに語を添える（呼ぶ側で書く）。"""
    tint, deep = S.CH[ch]
    if kind == 'focus':
        return S.box(x, y, w, h, seed=seed, fill=tint, stroke=S.ACCENT, sw=5)
    if kind == 'ai':
        return S.box(x, y, w, h, seed=seed, fill=tint) + S.icon('spark', x + w - 52, y + 10, 40, deep)
    if kind == 'store':
        return S.box(x, y, w, h, seed=seed, fill=S.SUNK, stroke=S.INK) + S.icon('database', x + w - 52, y + 10, 40, S.INK)
    if kind == 'external':
        return S.box(x, y, w, h, seed=seed, fill='none', stroke=S.MID, sw=2.5, dash='12 10')
    if kind == 'tbd':
        return S.box(x, y, w, h, seed=seed, fill=S.SUNK, stroke=S.MID, sw=2.5, dash='12 10')
    return S.box(x, y, w, h, seed=seed, fill=S.SURFACE)


def callout(sc, step, tx, ty, tw_, text, px, py, seed=1):
    """図の中の注記：短い文と、対象を指す点線。1つの図に2つまで。数字か判断を書く。"""
    sx, sy = tx + tw_ / 2, ty + (46 if py > ty else 0)
    sc.add(step, S.line(sx, sy + (8 if py > ty else -8), px, py, seed=seed, stroke=S.INK3, sw=2.5, double=False, dash='6 9'),
           [p('tx', tx, ty, tw_, text, 'color:#1F1E1C;')], 'fade', bb=(tx, min(ty, py), tx + tw_, max(ty + 46, py)))


def flow(sc, nodes, y=180, h=260, ch=1, step=1, kinds=None, beat=True, seed=100, x=0, w=1728):
    """流れ（手順・工程）：左→右、ノード7つまで。nodes は ラベル か (ラベル, 下の1行)。beat=True で1ノード1拍。"""
    n = len(nodes)
    assert 2 <= n <= 7, '流れのノードは7つまで'
    gap = 72 if n <= 5 else 56
    nw = (w - gap * (n - 1)) / n
    for i, nd in enumerate(nodes):
        lab, sub = (nd, None) if isinstance(nd, str) else nd
        nx = x + i * (nw + gap)
        st = step + (i if beat else 0)
        if i:
            sc.add(st, S.arrow([(nx - gap + 10, y + h / 2), (nx - 12, y + h / 2)], seed=seed + 50 + i), [], 'draw')
        size = 40 if nw >= 250 else (34 if nw >= 200 else 30)
        L = [p('lb', nx + 6, y + h / 2 - size * 0.68 - (22 if sub else 0), nw - 12, lab, fs(size))]
        if sub:
            L.append(p('tx', nx + 6, y + h / 2 + 14, nw - 12, sub, fs(28) + 'color:#1F1E1C;'))
        sc.add(st, node(nx, y, nw, h, (kinds or {}).get(i, 'normal'), ch, seed + i), L, 'pop', bb=(nx, y, nx + nw, y + h))
    return step + (n if beat else 1)


def stage_flow(sc, stages, bottleneck=None, note=None, y=230, h=230, ch=1, step=1, seed=200):
    """段階の流れ：数字が生まれるまでの段階。stages は (名前, 数字, 単位・補足)。数字を箱の中に大きく。
    bottleneck（速さを決める段の番号、0始まり）は最後の拍で赤鉛筆の枠になり、note が上から指す。"""
    n = len(stages)
    assert 2 <= n <= 5
    gap = 96
    nw = (1728 - gap * (n - 1)) / n
    for i, (name, num, unit) in enumerate(stages):
        nx = i * (nw + gap)
        st = step + i
        if i:
            sc.add(st, S.arrow([(nx - gap + 12, y + h / 2), (nx - 14, y + h / 2)], seed=seed + 50 + i), [], 'draw')
        L = [p('lb', nx, y + 18, nw, name, fs(32)), p('lb', nx, y + 66, nw, num, fs(76, 1.2)), p('tx', nx, y + h - 62, nw, unit, fs(28) + 'color:#3B3936;')]
        sc.add(st, S.box(nx, y, nw, h, seed=seed + i, fill=S.CH[ch][0]), L, 'pop', bb=(nx, y, nx + nw, y + h))
    st = step + n
    if bottleneck is not None:
        nx = bottleneck * (nw + gap)
        sc.add(st, S.box(nx - 8, y - 8, nw + 16, h + 16, seed=seed + 90, fill='none', stroke=S.ACCENT, sw=5), [], 'draw')
        if note:
            tw_ = max(nw + 200, 520)
            tx = min(max(0, nx + nw / 2 - tw_ / 2), 1728 - tw_)
            callout(sc, st, tx, y - 150, tw_, note, nx + nw / 2, y - 18, seed=seed + 91)
        st += 1
    return st


def bars(sc, items, compare=None, unit='', y=0, h=580, ch=1, step=1, focus=None, seed=300, x=0, w=1728):
    """棒グラフ：量や変化。0から始める。items は (名前, 値)。らくがき図解では6本まで。
    compare=(比べる元, 比べる先, 文) を渡すと、次の拍で、元の高さの破線と赤鉛筆の矢印で差を見せる。
    focus は赤鉛筆で囲む棒の番号。値の文字は棒の上、名前は下。"""
    n = len(items)
    assert 2 <= n <= 6, '棒は6本まで（細かいグラフはデータ図解スライドで）'
    side = 300 if compare else 0
    base = y + h - 64
    top = y + 70
    mx = max(v for _, v in items)
    slot = (w - side) / n
    bw = min(200, slot * 0.56)
    sc.add(step, S.line(x, base, x + w - side, base, seed=seed), [], 'draw')
    tops = []
    for i, (name, v) in enumerate(items):
        bx = x + slot * i + (slot - bw) / 2
        bh = max(6, (base - top) * v / mx)
        tops.append((bx, base - bh))
        hot = focus == i
        sc.add(step, S.box(bx, base - bh, bw, bh, seed=seed + i, fill=S.CH[ch][0], stroke=S.ACCENT if hot else None, sw=5 if hot else S.SW, r=8),
               [p('lb', bx - 60, base - bh - 60, bw + 120, f'{v:,}{unit}', fs(40)), p('tx', bx - 70, base + 10, bw + 140, name, 'color:#1F1E1C;')],
               'pop', bb=(bx, base - bh - 60, bx + bw, base + 56))
    step += 1
    if compare:
        a, b, text = compare
        (ax, ay), (bx, by) = tops[a], tops[b]
        ex = bx + bw + 56
        sc.add(step, S.line(ax + bw + 8, ay, ex + 16, ay, seed=seed + 40, stroke=S.INK3, sw=2.5, double=False, dash='8 9'), [], 'fade')
        sc.add(step, S.arrow([(ex, ay - 6), (ex, by + 8)], seed=seed + 41, stroke=S.ACCENT, sw=5, head=22),
               [p('lb l', ex + 26, (ay + by) / 2 - 56, 230, text, fs(44, 1.25) + 'color:#C23A22;')], 'draw', bb=(ex, by, ex + 250, ay))
        step += 1
    return step


def waterfall(sc, items, unit='', y=0, h=580, ch=1, step=1, seed=400):
    """滝グラフ：量の出入りと残り。items は (名前, 値, 種類)。種類は 'in'（入り）'out'（出）'net'（差し引き＝ここまでの合計）。
    各棒は前の棒の終わりから始める。入りは章の色、出は灰、差し引きは赤鉛筆の枠。1本ずつ1拍。"""
    n = len(items)
    assert 2 <= n <= 6
    run, lo, hi, spans = 0, 0, 0, []
    for name, v, kind in items:
        if kind == 'net':
            spans.append((0, run))
        else:
            spans.append((run, run + v))
            run += v
        lo, hi = min(lo, run), max(hi, run)
    top, bot = y + 70, y + h - 70
    k = (bot - top) / (hi - lo)
    zero = top + hi * k
    slot = 1728 / n
    bw = min(200, slot * 0.56)
    sc.add(step, S.line(0, zero, 1728, zero, seed=seed), [], 'draw')
    for i, ((name, v, kind), (s0, s1)) in enumerate(zip(items, spans)):
        bx = slot * i + (slot - bw) / 2
        y0, y1 = zero - max(s0, s1) * k, zero - min(s0, s1) * k
        fill, stroke, sw = (S.CH[ch][0], None, S.SW) if kind == 'in' else ((S.SUNK, S.INK, S.SW) if kind == 'out' else (S.CH[ch][0], S.ACCENT, 5))
        val = (s1 - s0) if kind != 'net' else s1
        txt = f'{val:+,}{unit}' if kind != 'net' else f'{val:,}{unit}'
        ly = y0 - 58 if val >= 0 else y1 + 6
        st = step + i
        if i and kind != 'net':
            sc.add(st, S.line(bx - (slot - bw) - 2, zero - s0 * k, bx - 4, zero - s0 * k, seed=seed + 60 + i, stroke=S.INK3, sw=2.5, double=False, dash='6 9'), [], 'fade')
        sc.add(st, S.box(bx, y0, bw, max(8, y1 - y0), seed=seed + i, fill=fill, stroke=stroke, sw=sw, r=8),
               [p('lb', bx - 60, ly, bw + 120, txt, fs(40)), p('tx', bx - 70, bot + 14, bw + 140, name, 'color:#1F1E1C;')], 'pop')
    return step + n


def contrast(sc, left, right, ch=1, step=1, pick=None, seed=500, y=0, h=620):
    """対比：2つを同じ構成で左右に。left / right は (見出し, [行…])。右は次の拍で出る。
    pick='right'（または 'left'）で、推す側を章の色と赤鉛筆の枠にする。行は4つまで。"""
    W, G = 820, 88
    for i, (side, (title, rows)) in enumerate((('left', left), ('right', right))):
        assert len(rows) <= 4
        bx = i * (W + G)
        on = pick == side
        g = S.box(bx, y, W, h, seed=seed + i, fill=S.CH[ch][0] if on else S.SURFACE, stroke=S.ACCENT if on else None, sw=5 if on else S.SW)
        g += S.line(bx + 40, y + 112, bx + W - 40, y + 112, seed=seed + 10 + i, stroke=S.CH[ch][1] if on else S.INK, sw=2.5, double=False)
        L = [p('lb', bx + 20, y + 30, W - 40, title, fs(46, 1.3))]
        rh = (h - 150) / max(len(rows), 1)
        for k, r in enumerate(rows):
            L.append(p('tx l', bx + 56, y + 136 + k * rh + (rh - 50) / 2, W - 100, r, fs(34, 1.4) + 'color:#1F1E1C;'))
        sc.add(step + i, g, L, 'pop', bb=(bx, y, bx + W, y + h))
    return step + 2


def tree(sc, root, children, ch=1, step=1, seed=600):
    """ツリー（要因・目標の分解）：3階層・各2〜4分岐。children は (ラベル, [下の階層の語…])。枝ごとに1拍。"""
    n = len(children)
    assert 2 <= n <= 4
    rw, rh = 520, 120
    rx = (1728 - rw) / 2
    sc.add(step, S.box(rx, 0, rw, rh, seed=seed, fill=S.CH[ch][0]), [p('lb', rx, 32, rw, root, fs(42))], 'pop', bb=(rx, 0, rx + rw, rh))
    gap = 48
    cw = (1728 - gap * (n - 1)) / n
    for i, (lab, leaves) in enumerate(children):
        assert len(leaves) <= 4
        cx = i * (cw + gap)
        st = step + 1 + i
        sc.add(st, S.curve_arrow(rx + rw * (i + 1) / (n + 1), rh + 10, cx + cw / 2, 218, bend=0.12 * (1 if i < n / 2 else -1) if n > 1 else 0, seed=seed + 20 + i), [], 'draw')
        L = [p('lb', cx + 8, 256, cw - 16, lab, fs(36 if cw > 380 else 32))]
        g = S.box(cx, 230, cw, 110, seed=seed + 1 + i, fill=S.SURFACE)
        for k, lf in enumerate(leaves):
            ly = 384 + k * 66
            g += S.line(cx + 30, 346 if k == 0 else ly - 40, cx + 30, ly + 22, seed=seed + 40 + i * 5 + k, sw=2.5, double=False)
            g += S.line(cx + 30, ly + 22, cx + 56, ly + 22, seed=seed + 70 + i * 5 + k, sw=2.5, double=False)
            L.append(p('tx l', cx + 68, ly, cw - 76, lf, fs(32) + 'color:#1F1E1C;'))
        sc.add(st, g, L, 'pop', bb=(cx, 230, cx + cw, 384 + len(leaves) * 66))
    return step + 1 + n


def tiles(sc, items, ch=1, step=1, focus=None, seed=700, beat=False):
    """数字のタイル：見るべき数字を3×2で。items は (見る項目, 数字, 1文)。focus の番号のタイルは赤鉛筆の枠。"""
    assert 3 <= len(items) <= 6
    W, H, GX, GY = 544, 280, 48, 36
    for i, (lab, num, line_) in enumerate(items):
        tx, ty = (i % 3) * (W + GX), (i // 3) * (H + GY)
        hot = focus == i
        g = S.box(tx, ty, W, H, seed=seed + i, fill=S.SURFACE, stroke=S.ACCENT if hot else None, sw=5 if hot else S.SW)
        g += S.ellipse(tx + 50, ty + 52, 14, 14, seed=seed + 20 + i, fill=S.CH[ch][0], stroke=S.CH[ch][1], sw=3.5)
        L = [p('lb l', tx + 80, ty + 28, W - 100, lab, fs(32)),
             p('lb l', tx + 36, ty + 94, W - 60, num, fs(72, 1.2)), p('tx l', tx + 36, ty + 194, W - 60, line_, fs(28, 1.4))]
        sc.add(step + (i if beat else 0), g, L, 'pop', bb=(tx, ty, tx + W, ty + H))
    return step + (len(items) if beat else 1)


def kpi(sc, label, number, unit, basis, ch=1, step=1, seed=800):
    """主要指標：1つの数字を印象づける。数字＋単位＋比べる基準。数字の下に蛍光ペン、基準は次の拍で。"""
    n = sum(0.6 if ord(c) < 128 else 1 for c in number)
    nw = n * 220
    x0 = (1728 - nw - 40 - len(unit) * 72) / 2
    sc.add(step, '', [p('lb', 0, 40, 1728, label, fs(44))], 'fade')
    sc.add(step, S.marker(x0 - 10, 330, nw + 20, 56, seed=seed), [p('lb l', x0, 120, nw + 40, number, fs(220, 1.2))], 'pop')
    sc.add(step, '', [p('lb l', x0 + nw + 30, 262, 500, unit, fs(72))], 'fade')
    sc.add(step + 1, S.underline(564, 520, 600, color=S.ACCENT, seed=seed + 1, sw=5), [p('lb', 264, 452, 1200, basis, fs(44))], 'draw')
    return step + 2
