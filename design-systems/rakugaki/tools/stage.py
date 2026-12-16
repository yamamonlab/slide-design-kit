"""場面（Scene）を拍（step）に分け、1拍＝1枚のスライドにして、その拍で足された要素だけを動かす道具。

動画の「名詞が出た瞬間に要素が出る」を、スライドでは「クリックするたびに次の1枚へ進み、足された要素だけが
描かれる」に置き換える。前の拍までの要素は同じ場所に止まったままなので、見た目は1枚の絵が育っていく。

動きの種類（その拍で足された要素にだけ付く）:
  draw  線を始点から終点へ引く（矢印・下線・囲み・チェック・取り消し線）
  pop   薄い状態から、わずかに大きくなりながら現れる（箱・吹き出し・棒人間・アイコン）
  fade  ふわっと現れる（破線の枠など）
  out   その拍で消える（地図のカードへ寄るとき、ほかのカードを消して、はみ出しを出さない）。
        消える時刻はその拍の cam_delay（なければ 0.5 秒）で、ほかの要素の順番には数えない
文字は、要素が出た直後に現れる。見出しは1文字ずつ打たれ、そのあと下線が引かれる。
cam=True の場面は、要素が増えるたびにカメラが少し引く（図全体が縮んで中心を合わせ直す）。

止まった姿（編集画面・PDF・縮小画像）は、いつも出し終えた姿になる。
"""
import math
import re

import sketch as S

FIG_W, FIG_H = 1728, 660
STEP_MS = 50          # 遅れの刻み。deck.css の .d1〜.d60 と合わせる
MAX_D = 60


class P:
    """図の上に重ねる文字（HTML の <p>）。"""

    def __init__(self, cls, x, y, w, text, style='', h=None):
        self.cls, self.x, self.y, self.w, self.text, self.style, self.h = cls, x, y, w, text, style, h

    def html(self, extra=''):
        c = (self.cls + ' ' + extra).strip()
        return (f'<p class="{c}" style="left:{self.x:.0f}px;top:{self.y:.0f}px;width:{self.w:.0f}px;{self.style}">'
                f'{self.text}</p>')

    def bb(self):
        h = self.h or 54 * (1 + self.text.count('<br>'))
        return (self.x, self.y, self.x + self.w, self.y + h)


def p(cls, x, y, w, text, style='', h=None):
    return P(cls, x, y, w, text, style, h)


class Raw:
    """文字以外の重ね（本物のロゴの <img> など）。"""

    def __init__(self, html, bb=None):
        self._html, self._bb = html, bb

    def html(self, extra=''):
        if not extra:
            return self._html
        return self._html.replace('<img ', f'<img class="{extra}" ', 1)

    def bb(self):
        return self._bb


def tw(t, size=52):
    """文字列のおよその幅（px）。英数字は和文の 0.58 倍で数える。"""
    return int(sum((0.58 if ord(c) < 128 else 1.0) for c in t) * size) + 12


def _hold(t0, dur):
    """SMIL の values と keyTimes：t0 秒までは出さず、そこから dur 秒で出し切る。"""
    total = t0 + dur
    return f'keyTimes="0;{t0 / total:.3f};1" dur="{total:.2f}s" begin="0s"'


def _draw(svg, t0, first=0.36, rest=0.12):
    """塗りのない線に「引く」動きを付ける。複数の線は順に引く。戻り値は（svg, かかった秒数）。
    動きは SVG の中の SMIL で書く。止まった姿（編集・PDF・縮小画像）は要素そのものの属性＝引き終えた線になる。"""
    t = [t0]

    def sub(m):
        tag = m.group(0)
        if 'stroke-dasharray' in tag or 'fill="none"' not in tag:
            return tag
        dur = first if t[0] == t0 else rest
        out = (tag[:-2] + ' pathLength="1" stroke-dasharray="1 2">'
               f'<animate attributeName="stroke-dashoffset" values="1.05;1.05;0" {_hold(t[0], dur)}/></path>')
        t[0] += dur
        return out

    out = re.sub(r'<path [^>]*/>', sub, svg)
    return out, t[0] - t0


def _pop(svg, t0, dur=0.24):
    return f'<g><animate attributeName="opacity" values="0;0;1" {_hold(t0, dur)}/>{svg}</g>'


def _fade(svg, t0):
    return _pop(svg, t0, 0.3)


def _out(svg, t0, dur=0.3):
    """消える：t0 秒まで見えていて、そこから dur 秒で消える。止まった姿では見えない。"""
    return f'<g opacity="0"><animate attributeName="opacity" values="1;1;0" {_hold(t0, dur)}/>{svg}</g>'


SVG_STYLE = ''


def dcls(t):
    n = max(1, min(MAX_D, round(t * 1000 / STEP_MS)))
    return f'in d{n}'


class Scene:
    def __init__(self, sid, ch, title, msg, cam=False, zoom_max=1.35, aria='', note='', progress=None, pad=(40, 10),
                 extra_html=''):
        self.sid, self.ch, self.title, self.msg = sid, ch, title, msg
        self.cam, self.zoom_max, self.aria, self.note = cam, zoom_max, aria, note
        self.progress = progress      # (名前の列, いまの番号) を渡すと右上に章の中の現在地
        self.pad = pad
        self.extra_html = extra_html  # 図の外に置く注記など（毎拍そのまま出す）
        self.items = []
        self.cam_fix = {}             # 拍 → (倍率, 中心x, 中心y)。地図のカードへ寄るときなど
        self.cam_delay = {}
        self.head_out = set()         # この拍では見出しを消す（カードへ大きく寄るとき）
        self.cam_from = None          # 1拍目でもカメラを動かすときの、動き出しの姿
        self.bare = False             # 表紙など：見出しと足元なしで、スライド全面（1920×1080）を図にする

    def add(self, step, svg='', labels=(), anim='pop', bb=None, until=None, dur=None):
        """step 拍目から出す要素。until を渡すと、その拍の手前まで（空き枠など）。"""
        self.items.append(dict(step=step, svg=svg, labels=list(labels), anim=anim, bb=bb, until=until, dur=dur))
        return self

    @property
    def n(self):
        return max(i['step'] for i in self.items)

    def _visible(self, k):
        return [i for i in self.items if i['step'] <= k and (i['until'] is None or k < i['until'])]

    def _camera(self, k):
        if k in self.cam_fix:
            s, bx, by = self.cam_fix[k]
        elif not self.cam:
            return None
        else:
            bbs = []
            for i in self._visible(k):
                if i['until'] is not None:
                    continue
                if i['anim'] == 'out':
                    continue
                if i['bb']:
                    bbs.append(i['bb'])
                bbs += [l.bb() for l in i['labels'] if l.bb()]
            x0, y0 = min(b[0] for b in bbs), min(b[1] for b in bbs)
            x1, y1 = max(b[2] for b in bbs), max(b[3] for b in bbs)
            s = min(self.zoom_max, FIG_W / (x1 - x0 + 2 * self.pad[0]), FIG_H / (y1 - y0 + 2 * self.pad[1]))
            bx, by = (x0 + x1) / 2, (y0 + y1) / 2
        tx, ty = s * (FIG_W / 2 - bx), s * (FIG_H / 2 - by)
        return f'translate({tx:.1f}px, {ty:.1f}px) scale({s:.3f})'

    def render(self, k, head_html, foot_html, sid=None):
        """k 拍目の1枚。戻り値は (スライドの id, <section> の HTML, 足す CSS)。"""
        sid = sid or (self.sid if self.n == 1 else f'{self.sid}-{k}')
        first = k == 1
        t = 0.1 if (self.bare or not first) else 0.55     # 最初の拍は、見出しを打ち終えてから図を出す
        body, labels = '', []
        new = [i for i in self._visible(k) if i['step'] == k]
        total = sum({'draw': 0.4, 'pop': 0.14, 'fade': 0.08}.get(i['anim'], 0) for i in new)
        t_out = self.cam_delay.get(k, 0.5)
        squeeze = min(1.0, 1.6 / total) if total else 1.0
        for i in self._visible(k):
            svg = i['svg']
            if i['step'] == k and i['anim'] == 'out':
                svg = _out(svg, t_out) if svg else svg
                n = max(1, min(MAX_D, round(t_out * 1000 / STEP_MS)))
                labels += [l.html(f'out d{n}') for l in i['labels']]
            elif i['step'] == k and i['anim']:
                if i['anim'] == 'draw':
                    svg, used = _draw(svg, t, first=i['dur'] or 0.36)
                    lt = t + used * 0.8
                    t += max(used, 0.3) * squeeze
                elif i['anim'] == 'pop':
                    svg = _pop(svg, t) if svg else svg
                    lt = t + 0.12
                    t += 0.14 * squeeze
                else:
                    svg = _fade(svg, t) if svg else svg
                    lt = t + 0.05
                    t += 0.08 * squeeze
                labels += [l.html(dcls(lt)) for l in i['labels']]
            else:
                labels += [l.html() for l in i['labels']]
            body += svg
        assert len(labels) <= 22, (sid, len(labels), '1つの重ねに置く文字は22個まで')
        fw, fh = (1920, 1080) if self.bare else (FIG_W, FIG_H)
        svg = S.svg(fw, fh, SVG_STYLE + body, label=self.aria or None)
        assert len(svg) < 50000, (sid, len(svg))
        cam = self._camera(k)
        css = ''
        cls = 'full' if self.bare else 'cam'
        sec_cls = ''
        if cam:
            sec_cls = f'c-{sid}'
            prev = self._camera(k - 1) if k > 1 else self.cam_from
            rule = f'section.{sec_cls} .cam {{ transform:{cam}; }}\n'
            if prev and prev != cam:
                delay = self.cam_delay.get(k, 0)
                big = k in self.cam_fix
                rule = (f'@keyframes cam-{sid} {{ from {{ transform:{prev}; }} }}\n'
                        f'section.{sec_cls} .cam {{ transform:{cam}; animation:cam-{sid} {0.7 if big else 0.5}s {delay}s both ease-in-out; }}\n')
            css += rule
        fig = f'<div class="fig {cls}">{svg}{"".join(labels)}</div>'
        head = '' if self.bare else head_html(self, animate=first, out=k in self.head_out)
        if self.bare:
            t0 = 0.1
            foot_html = lambda s: ''
        attr = f' class="{sec_cls}"' if sec_cls else ''
        html = f'<section id="{sid}"{attr}>\n{head}\n{fig}{self.extra_html}{foot_html(self)}\n<aside>{self.note}</aside>\n</section>\n'
        return sid, html, css


def head(sc, animate=False, out=False):
    """見出し：章の番号の丸＋1文字ずつ打たれるタイトル＋あとから引かれる章の色の下線＋メッセージ。"""
    ch, title = sc.ch, sc.title
    deep = S.CH[ch][1] if ch else S.INK
    w = tw(title, 56)
    left = 192 if ch else 96
    n = len(re.sub(r'<[^>]+>', '', title))
    type_s = n / 30
    ul = S.underline(4, 10, w, color=deep, seed=(ch or 9) * 3 + len(title), sw=6)
    if animate:
        ul, _ = _draw(ul, type_s + 0.1, first=0.3)
        ul = SVG_STYLE + ul
    ul = S.svg(w + 8, 20, ul, style=f'left:{left}px;top:140px;').replace('<svg ', '<svg class="ul" ', 1)
    no = ''
    if ch:
        num = S.ellipse(36, 36, 31, 31, seed=ch * 7, fill=S.CH[ch][0], stroke=deep, sw=4)
        if animate:
            num = SVG_STYLE + _pop(num, 0)
        no = f'<div class="no">{S.svg(72, 72, num)}<p>{ch}</p></div>'
    cv = f'<div class="cv t{min(n, 30)}"></div>' if animate else ''
    st = ''
    if sc.progress:
        names, now = sc.progress
        st = '<div class="st">' + S.svg(524, 60, S.steps(82, 30, len(names), now, gap=120, fill=S.CH[ch][0], color=S.CH[ch][1]))
        st += ''.join(f'<p class="{"on" if i + 1 == now else ""}" style="left:{22 + i * 120}px;top:62px;width:120px;">{nm}</p>'
                      for i, nm in enumerate(names)) + '</div>'
    o = ' out' if out else ''
    m = f' {dcls(type_s + 0.3)}' if animate else ''
    return (f'<div class="hd{o}">{no}<div class="tyw"><h2>{title}</h2>{cv}</div></div>'
            f'{ul if not out else ""}{st if not out else ""}'
            f'<p class="msg{o}{m}">{sc.msg}</p>')


def motion_css():
    """deck.css の末尾に足す、遅れと文字打ちのクラス（plain な値だけ）。"""
    out = ['/* 動き：遅れ（50ms 刻み）と、見出しを1文字ずつ打つ速さ（1秒に30字） */']
    out += [f'section .d{i} {{ animation-delay:{i * STEP_MS}ms; }}' for i in range(1, MAX_D + 1)]
    out += [f'section .cv.t{i} {{ animation:ty {i * 33}ms steps({i}) both; }}' for i in range(1, 31)]
    return '\n'.join(out) + '\n'


class Deck:
    def __init__(self, foot_text, total_label=True):
        self.foot_text = foot_text
        self.scenes = []          # (scene, セクションのキー)
        self.files, self.order, self.css = {}, [], ''
        self.first_of = {}

    def add(self, sc):
        self.scenes.append(sc)
        return sc

    def build(self):
        total = len(self.scenes)
        for idx, sc in enumerate(self.scenes):
            def foot(s, idx=idx):
                return f'<p class="ft">{self.foot_text}</p><p class="pg">{idx + 1} / {total}</p>' if self.foot_text is not None else ''
            if getattr(sc, 'raw_html', None):       # 表紙など、自分で組んだ1枚
                self.files[sc.sid] = sc.raw_html
                self.order.append(sc.sid)
                self.first_of[sc.sid] = sc.sid
                continue
            for k in range(1, sc.n + 1):
                sid, html, css = sc.render(k, head, foot)
                self.files[sid] = html
                self.order.append(sid)
                self.css += css
                if k == 1:
                    self.first_of[sc.sid] = sid
        return self
