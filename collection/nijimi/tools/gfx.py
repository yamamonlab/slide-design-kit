# 図解と小物（手描き風）。すべて 200×200 の座標で描き、prop() で揺らす
import sys
sys.path.insert(0, '/home/claude/yuru')
from hand import *

S = f'stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'
S3 = f'stroke="{INK}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"'
W = '#ffffff'
BEER = '#f2d19a'


def prop(sz, label, body, seed=5, vb=200):
    fid = uid('g')
    return (f'<svg width="{sz}" height="{sz}" viewBox="0 0 {vb} {vb}" role="img" aria-label="{label}" style="flex:none;display:block">'
            f'<defs>{wobble_filter(fid, scale=5, freq=0.035, seed=seed)}</defs><g filter="url(#{fid})">{body}</g></svg>')


def eyes(cx, cy, gap=26, r=7):
    return f'<circle cx="{cx-gap/2}" cy="{cy}" r="{r}" fill="{INK}"/><circle cx="{cx+gap/2}" cy="{cy}" r="{r}" fill="{INK}"/>'


# ---- AI同僚の顔（3体）：線で描いた淡い色の顔。キャラ（塗りの5体）と区別する
def av_kanji(sz):
    b = (f'<rect x="30" y="44" width="140" height="132" rx="48" fill="{T["kirari"]}" {S}/>'
         f'<path d="M30 82 Q100 66 170 82" fill="none" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>'
         f'<path d="M30 82 Q100 66 170 82" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round"/>'
         f'<path d="M168 80 L188 64 M168 80 L192 92" fill="none" {S}/>'
         f'{eyes(100,118,40,8)}<path d="M84 146 Q100 158 116 146" fill="none" {S}/>')
    return prop(sz, 'カンジ（幹事・まとめ係）', b, seed=101)


def av_nori(sz):
    pts = []
    import math
    for i in range(16):
        a = math.pi * 2 * i / 16 - math.pi / 2
        r = 78 if i % 2 == 0 else 66
        pts.append(f'{100+math.cos(a)*r:.1f} {110+math.sin(a)*r:.1f}')
    b = (f'<path d="M{" L".join(pts)} Z" fill="{T["hyoi"]}" {S}/>'
         f'{eyes(100,100,40,8)}<path d="M74 122 Q100 156 126 122 Z" fill="{INK}" {S3}/>'
         f'<path d="M168 22 V46 M156 34 H180" fill="none" {S}/><path d="M24 160 V176 M16 168 H32" fill="none" {S}/>')
    return prop(sz, 'ノリ（盛り上げ係）', b, seed=102)


def av_hiyari(sz):
    b = (f'<path d="M100 26 C128 70 168 98 168 132 C168 166 138 184 100 184 C62 184 32 166 32 132 C32 98 72 70 100 26 Z" fill="{T["pico"]}" {S}/>'
         f'<path d="M68 114 L90 106 M132 114 L110 106" fill="none" {S}/>'
         f'{eyes(100,132,40,7)}<path d="M82 160 Q91 152 100 160 Q109 168 118 160" fill="none" {S}/>'
         f'<path d="M168 60 C176 74 180 80 180 88 C180 96 174 100 168 100 C162 100 156 96 156 88 C156 80 160 74 168 60 Z" fill="#ffffff" {S3}/>')
    return prop(sz, 'ヒヤリ（現実チェック係）', b, seed=103)


AV = {'カンジ': av_kanji, 'ノリ': av_nori, 'ヒヤリ': av_hiyari}


# ---- 小物
def mugs(sz):
    def one(x, r, left):
        hx = (f'M{x} 92 H{x-18} Q{x-28} 92 {x-28} 104 V126 Q{x-28} 138 {x-16} 138 H{x}' if left
              else f'M{x+68} 92 H{x+86} Q{x+96} 92 {x+96} 104 V126 Q{x+96} 138 {x+84} 138 H{x+68}')
        return (f'<g transform="rotate({r} {x+34} 110)"><path d="{hx}" fill="none" {S}/><rect x="{x}" y="70" width="68" height="96" rx="10" fill="{BEER}" {S}/>'
                f'<path d="M{x-4} 74 Q{x+8} 50 {x+22} 62 Q{x+34} 44 {x+48} 60 Q{x+62} 48 {x+72} 74 Z" fill="#ffffff" {S}/></g>')
    b = one(30, -12, True) + one(102, 12, False)
    b += f'<path d="M100 22 V40 M80 30 L88 44 M120 30 L112 44" fill="none" {S}/>'
    return prop(sz, '乾杯', b, seed=111)


def screen(sz):
    b = (f'<rect x="20" y="36" width="160" height="108" rx="12" fill="#ffffff" {S}/>'
         f'<path d="M88 70 L120 90 L88 110 Z" fill="{T["hyoi"]}" {S}/><path d="M100 144 V170 M64 172 H136" fill="none" {S}/>')
    return prop(sz, '紹介と実演', b, seed=112)


def pencil(sz):
    b = (f'<g transform="rotate(40 100 100)"><rect x="80" y="20" width="40" height="128" rx="6" fill="{T["kirari"]}" {S}/>'
         f'<path d="M80 148 L100 184 L120 148 Z" fill="#ffffff" {S}/><path d="M94 172 L100 184 L106 172" fill="{INK}" {S3}/>'
         f'<path d="M80 44 H120" fill="none" {S}/></g>')
    return prop(sz, '書く', b, seed=113)


def mic(sz):
    b = (f'<rect x="72" y="20" width="56" height="92" rx="28" fill="#ffffff" {S}/><path d="M72 66 H128" fill="none" {S3}/>'
         f'<path d="M52 84 Q52 136 100 136 Q148 136 148 84" fill="none" {S}/><path d="M100 136 V172 M70 174 H130" fill="none" {S}/>')
    return prop(sz, 'マイク', b, seed=114)


def talk(sz):
    b = (f'<path d="M20 40 Q20 26 34 26 H118 Q132 26 132 40 V86 Q132 100 118 100 H62 L40 120 V100 H34 Q20 100 20 86 Z" fill="#ffffff" {S}/>'
         f'<path d="M68 104 Q68 92 82 92 H166 Q180 92 180 106 V150 Q180 164 166 164 H160 V184 L138 164 H82 Q68 164 68 150 Z" fill="{T["moku"]}" {S}/>'
         f'<circle cx="104" cy="128" r="6" fill="{INK}"/><circle cx="126" cy="128" r="6" fill="{INK}"/><circle cx="148" cy="128" r="6" fill="{INK}"/>')
    return prop(sz, '会話', b, seed=115)


def camera(sz):
    b = (f'<path d="M24 66 Q24 56 34 56 H62 L74 38 H126 L138 56 H166 Q176 56 176 66 V154 Q176 164 166 164 H34 Q24 164 24 154 Z" fill="#ffffff" {S}/>'
         f'<circle cx="100" cy="108" r="36" fill="{T["pico"]}" {S}/><circle cx="100" cy="108" r="16" fill="#ffffff" {S3}/>'
         f'<path d="M146 74 H158" fill="none" {S}/>'
         f'<path d="M178 22 L170 40 M190 44 L176 50 M156 18 L158 34" fill="none" {S3}/>')
    return prop(sz, 'カメラ', b, seed=116)


def hand(sz):
    f = '#ffffff'
    b = (f'<rect x="56" y="48" width="24" height="84" rx="12" fill="{f}" {S}/><rect x="82" y="28" width="24" height="100" rx="12" fill="{f}" {S}/>'
         f'<rect x="108" y="34" width="24" height="96" rx="12" fill="{f}" {S}/><rect x="134" y="54" width="22" height="80" rx="11" fill="{f}" {S}/>'
         f'<g transform="rotate(-38 58 150)"><rect x="46" y="96" width="24" height="70" rx="12" fill="{f}" {S}/></g>'
         f'<path d="M56 112 H156 V150 Q156 186 110 188 Q60 188 56 150 Z" fill="{f}" {S}/>'
         f'<path d="M34 50 L46 64 M20 90 H38 M48 20 L56 36" fill="none" {S3}/>')
    return prop(sz, '手を挙げる', b, seed=117)


def board(sz, filled=4):
    notes = ''
    pos = [(40, 46, 'kirari'), (108, 46, 'hyoi'), (40, 108, 'lime'), (108, 108, 'pico')]
    for i, (x, y, c) in enumerate(pos):
        if i < filled:
            notes += (f'<rect x="{x}" y="{y}" width="54" height="48" rx="4" fill="{T[c]}" {S3}/>'
                      f'<path d="M{x+10} {y+18} H{x+44} M{x+10} {y+32} H{x+34}" fill="none" {S3}/>')
        else:
            notes += f'<rect x="{x}" y="{y}" width="54" height="48" rx="4" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 7"/>'
    b = (f'<rect x="22" y="28" width="156" height="144" rx="12" fill="#ffffff" {S}/>{notes}'
         f'<path d="M62 172 L50 192 M138 172 L150 192" fill="none" {S}/>')
    return prop(sz, 'まとめボード', b, seed=118)


def trophy(sz):
    b = (f'<path d="M60 30 H140 V82 Q140 124 100 124 Q60 124 60 82 Z" fill="{T["kirari"]}" {S}/>'
         f'<path d="M60 46 H34 Q34 88 64 94 M140 46 H166 Q166 88 136 94" fill="none" {S}/>'
         f'<path d="M100 124 V150 M70 172 H130 V156 Q130 150 124 150 H76 Q70 150 70 156 Z" fill="#ffffff" {S}/>'
         f'<path d="M100 56 L106 70 L120 70 L109 79 L113 93 L100 85 L87 93 L91 79 L80 70 L94 70 Z" fill="#ffffff" {S3}/>')
    return prop(sz, 'よかったこと', b, seed=119)


def mug(sz):
    b = (f'<path d="M46 76 H146 V150 Q146 176 120 176 H72 Q46 176 46 150 Z" fill="{T["lime"]}" {S}/>'
         f'<path d="M146 96 H160 Q176 96 176 116 Q176 136 160 136 H146" fill="none" {S}/>'
         f'<path d="M78 58 Q68 44 78 32 Q88 20 78 8 M110 58 Q100 44 110 32 Q120 20 110 8" fill="none" {S3}/>'
         f'<path d="M78 122 Q86 114 94 122 M106 122 Q114 114 122 122" fill="none" {S3}/><path d="M88 142 Q100 152 112 142" fill="none" {S3}/>')
    return prop(sz, 'ラクにしたいこと', b, seed=120)


def phone(sz):
    b = (f'<rect x="54" y="14" width="92" height="172" rx="16" fill="#ffffff" {S}/><path d="M88 28 H112" fill="none" {S3}/>'
         f'<rect x="66" y="48" width="48" height="22" rx="10" fill="{T["hyoi"]}" {S3}/><rect x="86" y="80" width="48" height="22" rx="10" fill="{T["kirari"]}" {S3}/>'
         f'<rect x="66" y="112" width="56" height="22" rx="10" fill="{T["pico"]}" {S3}/><circle cx="100" cy="166" r="7" fill="none" {S3}/>')
    return prop(sz, '今日試したAIツール', b, seed=121)


def lifebuoy(sz):
    b = (f'<circle cx="100" cy="100" r="74" fill="#ffffff" {S}/><circle cx="100" cy="100" r="34" fill="#fbfaf7" {S}/>'
         f'<path d="M48 48 L76 76 M152 48 L124 76 M48 152 L76 124 M152 152 L124 124" fill="none" stroke="{T["hyoi"]}" stroke-width="26"/>'
         f'<circle cx="100" cy="100" r="74" fill="none" {S}/><circle cx="100" cy="100" r="34" fill="none" {S}/>')
    return prop(sz, '助けられた', b, seed=122)


def spill(sz):
    b = (f'<path d="M40 162 Q60 140 100 150 Q150 136 176 160 Q160 178 110 176 Q60 182 40 162 Z" fill="{T["pico"]}" {S}/>'
         f'<g transform="rotate(-70 80 120)"><path d="M50 60 H112 L104 150 H58 Z" fill="#ffffff" {S}/></g>'
         f'<path d="M150 40 Q158 56 150 66 M170 54 Q176 66 170 74" fill="none" {S3}/>')
    return prop(sz, 'やらかした', b, seed=123)


def pushbox(sz):
    b = (f'<path d="M30 88 L100 64 L170 88 V160 L100 184 L30 160 Z" fill="{T["sunk"]}" {S}/><path d="M30 88 L100 112 L170 88 M100 112 V184" fill="none" {S}/>'
         f'<path d="M100 54 V12 M82 30 L100 12 L118 30" fill="none" {S}/>')
    return prop(sz, 'AIに押しつけたい仕事', b, seed=124)


def ticket(w, h, tint, seed=1):
    """切り取り線のある券の形（次回の告知）"""
    fid = uid('t')
    r = 22
    d = (f'M8 8 H{w-8} V{h/2-r} A{r} {r} 0 0 0 {w-8} {h/2+r} V{h-8} H8 V{h/2+r} A{r} {r} 0 0 0 8 {h/2-r} Z')
    cut = int(w * 0.30)
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="position:absolute;left:0px;top:0px" aria-hidden="true">'
            f'<defs>{wobble_filter(fid, 4, 0.03, seed)}</defs><g filter="url(#{fid})"><path d="{d}" fill="{T[tint]}" {S}/>'
            f'<path d="M{cut} 22 V{h-22}" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="10 10" stroke-linecap="round"/></g></svg>')


def sparkle(x, y, s=1.0, color=INK):
    return f'<path d="M{x} {y-18*s} Q{x+3*s} {y-3*s} {x+18*s} {y} Q{x+3*s} {y+3*s} {x} {y+18*s} Q{x-3*s} {y+3*s} {x-18*s} {y} Q{x-3*s} {y-3*s} {x} {y-18*s} Z" fill="{color}"/>'


def garland(w, h, seed=7):
    """小旗の飾り（表紙）"""
    import random
    R = random.Random(seed)
    cols = [T['kirari'], T['hyoi'], T['lime'], T['pico'], T['moku']]
    n = 9
    pts = []
    d = f'M8 16'
    sag = h * 0.45
    for i in range(n + 1):
        t = i / n
        x = 8 + (w - 16) * t
        y = 16 + sag * 4 * t * (1 - t)
        pts.append((x, y))
    d = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)
    flags = ''
    for i in range(n):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        mx = (x0 + x1) / 2
        my = (y0 + y1) / 2
        flags += f'<path d="M{x0+6:.1f} {y0+2:.1f} L{x1-6:.1f} {y1+2:.1f} L{mx:.1f} {my+52:.1f} Z" fill="{cols[i % 5]}" {S3}/>'
    fid = uid('gl')
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true" style="position:absolute;left:0px;top:0px">'
            f'<defs>{wobble_filter(fid, 4, 0.03, seed)}</defs><g filter="url(#{fid})"><path d="{d}" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>{flags}</g></svg>')


# ---- 会の時間（全体の帯）。例：90分の交流会
EVENING = [('19:00', '乾杯', 5, 'kirari'), ('19:05', '紹介・実演', 15, 'hyoi'), ('19:20', 'グループワーク', 30, 'lime'),
           ('19:50', '共有', 10, 'lime'), ('20:00', '自由交流', 25, 'moku'), ('20:25', '締め', 5, 'moku')]


def ribbon(w, h, now=None, seed=31, total=90, segs=EVENING, sw=3):
    """時間に比例した帯。now に入れた番号の区間だけ太い線で囲み、ほかは薄くする"""
    fid = uid('r')
    out = ''
    x = 0.0
    for i, (t, l, m, c) in enumerate(segs):
        sw_ = w * m / total
        fill = T[c]
        op = '1' if (now is None or i in now) else '0.45'
        out += f'<rect x="{x+3:.1f}" y="4" width="{sw_-6:.1f}" height="{h-8}" rx="{min(16,(h-8)/2)}" fill="{fill}" fill-opacity="{op}" stroke="{INK}" stroke-width="{sw+2 if (now and i in now) else sw}" stroke-opacity="{op}"/>'
        x += sw_
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true" style="position:absolute;left:0px;top:0px">'
            f'<defs>{wobble_filter(fid, 3, 0.03, seed)}</defs><g filter="url(#{fid})">{out}</g></svg>')


def ring(sz, parts, hot, seed=41):
    """30分のワークを円で。parts=[(分, 色)]、hot は強調する番号"""
    import math
    fid = uid('rg')
    cx = cy = sz / 2
    r = sz / 2 - 16
    tot = sum(p for p, _ in parts)
    a0 = -math.pi / 2
    out = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffffff" {S}/>'
    for i, (m, c) in enumerate(parts):
        a1 = a0 + 2 * math.pi * m / tot
        large = 1 if (a1 - a0) > math.pi else 0
        x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        fill = T[c] if i != hot else MARKER
        out += f'<path d="M{cx} {cy} L{x0:.1f} {y0:.1f} A{r} {r} 0 {large} 1 {x1:.1f} {y1:.1f} Z" fill="{fill}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
        a0 = a1
    out += f'<circle cx="{cx}" cy="{cy}" r="{r*0.56:.1f}" fill="#fbfaf7" {S3}/>'
    return (f'<svg width="{sz}" height="{sz}" viewBox="0 0 {sz} {sz}" aria-hidden="true" style="position:absolute;left:0px;top:0px">'
            f'<defs>{wobble_filter(fid, 3, 0.03, seed)}</defs><g filter="url(#{fid})">{out}</g></svg>')


def arrow_svg(w, h, seed=51, dashed=False, color=INK):
    """横向きの手描きの矢印（流れ）"""
    fid = uid('a')
    dash = ' stroke-dasharray="12 10"' if dashed else ''
    y = h / 2
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true" style="flex:none;display:block">'
            f'<defs>{wobble_filter(fid, 3, 0.03, seed)}</defs><g filter="url(#{fid})">'
            f'<path d="M6 {y} Q{w/2} {y-8} {w-14} {y}" fill="none" stroke="{color}" stroke-width="4" stroke-linecap="round"{dash}/>'
            f'<path d="M{w-30} {y-14} L{w-10} {y} L{w-30} {y+14}" fill="none" stroke="{color}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></g></svg>')


def blurline(w, h, seed=61):
    """ぼかした名前（塗りをぼかした帯）"""
    fid = uid('b')
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true" style="flex:none;display:block">'
            f'<defs><filter id="{fid}" x="-20%" y="-60%" width="140%" height="220%"><feGaussianBlur stdDeviation="7"/></filter></defs>'
            f'<rect x="14" y="{h/2-14}" width="{w-28}" height="28" rx="14" fill="#8c857d" filter="url(#{fid})"/></svg>')


def table_top(sz, seats=4, tint='kirari', seed=71):
    """上から見た丸テーブルと席"""
    import math
    b = ''
    for i in range(seats):
        a = 2 * math.pi * i / seats - math.pi / 4
        b += f'<circle cx="{100+math.cos(a)*78:.1f}" cy="{100+math.sin(a)*78:.1f}" r="18" fill="#ffffff" {S3}/>'
    b += f'<circle cx="100" cy="100" r="52" fill="{T[tint]}" {S}/>'
    return prop(sz, 'テーブル', b, seed=seed)
