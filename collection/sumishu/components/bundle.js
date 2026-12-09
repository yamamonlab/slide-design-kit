/* @ds-bundle: {"format":4,"namespace":"Sumizu","components":[{"name":"Slide"},{"name":"SlideHeader"},{"name":"TitleSlide"},{"name":"Diagram"},{"name":"Node"},{"name":"BarChart"},{"name":"Waterfall"},{"name":"Callout"},{"name":"RuledList"},{"name":"Tag"},{"name":"Seal"},{"name":"Person"},{"name":"SpeechBubble"},{"name":"Equation"}]} */
(function () {
  var React = window.React;
  var h = React.createElement;
  var useLayoutEffect = React.useLayoutEffect || React.useEffect;

  var BASE_W = 1920, BASE_H = 1080;
  var ELBOW = 12, HEAD_L = 14, HEAD_W = 10, LABEL_GAP = 12, DASH = '10 8';
  var TONES = { ink: 'var(--ink)', shu: 'var(--shu)', ai: 'var(--ai)', usu: 'var(--usu)' };

  var PEOPLE = {
    'ai-bust': '5a88af46696025f3783b46033f66c109',
    'ai-idea': 'd8d04e24c8d1d805ff88013739df0e55',
    'ai-laptop': 'e27d7cad6f83d1a2a158562555644848',
    'ai-offer': '809a3fd8eb9e68341bba7b2d4babf853',
    'boss-calm': '62479a4d14ccb71ff2a908bba87d8137',
    'boss-fear': 'd09a4cdac0b9743766453cdcfad4cb76',
    'boss-happy': 'fb092325511a50ffbf771e0ef233d9e8',
    'boss-hectic': '7e6c13fc8c170b2a3a0f14ed5164a7e3',
    'boss-tired': '8f86a9a9672ce1028068581185ab600e',
    'senpai-offer': '0b663d39fce0174edc5fdc49d6822aba',
    'senpai-rest': '1a31dfc07241f99014719f27885962f0',
    'you-bust': '016ad4377eb7d5dc79a8affe888e4e84',
    'you-cross': '3e678e1319653943bf76d2699b488840',
    'you-happy': '7437ebe4120d427f94aa34271424f304',
    'you-idea': 'cca01ca46df581754802f6ba7095a0b4',
    'you-offer': '32521fb6cfcb77329daa3689e5015575',
    'you-phone': 'a6815950e3b1b7ef0b5ce59da8036136',
    'you-point': '7723151da4a28c7b4b79a5f9db67171c',
    'you-rest': '0cb2607b7cd97b8fa55f18a5d56b84a5',
    'you-smile': 'd751efd11d29e08e1e95eeb95e77a3f6',
    'you-walk': 'd81d92bb747a0552ecfa05eb55ad8458'
  };
  var PEOPLE_ALT = { ai: 'AI', boss: '判断する人', senpai: '説明する人', you: '読み手' };

  function cx() { return Array.prototype.filter.call(arguments, Boolean).join(' '); }
  function g4(v) { return Math.round(v / 4) * 4; }

  function useFitScale(baseWidth, enabled) {
    var ref = React.useRef(null);
    var st = React.useState(1);
    var scale = st[0], setScale = st[1];
    useLayoutEffect(function () {
      if (!enabled) return;
      var el = ref.current;
      if (!el) return;
      function fit() { if (el.clientWidth) setScale(el.clientWidth / baseWidth); }
      fit();
      if (typeof ResizeObserver === 'undefined') return;
      var ro = new ResizeObserver(fit);
      ro.observe(el);
      return function () { ro.disconnect(); };
    }, [baseWidth, enabled]);
    return [ref, scale];
  }

  function Fit(p) {
    var fit = useFitScale(p.width, true);
    return h('div', { ref: fit[0], className: 'sz-fit', style: { aspectRatio: p.width + ' / ' + p.height } },
      h('div', { className: 'sz-fit-inner', style: { width: p.width, height: p.height, transform: 'scale(' + fit[1] + ')' } }, p.children));
  }

  /* ---------- Slide frame ---------- */

  function SlideHeader(p) {
    return h('header', { className: cx('sz-head', p.className) },
      (p.no || p.role) ? h('div', { className: 'sz-role' },
        h('span', { className: 'sz-role-rule', 'aria-hidden': 'true' }),
        p.no ? h('span', { className: 'sz-role-no' }, p.no) : null,
        p.role ? h('span', { className: 'sz-role-name' }, p.role) : null) : null,
      h('div', { className: 'sz-head-text' },
        p.title ? h('h2', { className: 'sz-title' }, p.title) : null,
        p.message ? h('p', { className: 'sz-message' }, p.message) : null));
  }

  function SlideInner(p) {
    return h('section', { className: cx('sz-slide', p.className) },
      h(SlideHeader, { no: p.no, role: p.role, title: p.title, message: p.message }),
      h('div', { className: 'sz-body', style: p.bodyStyle }, p.children),
      h('footer', { className: 'sz-foot' },
        h('p', { className: 'sz-source' }, p.source || ''),
        p.page ? h('span', { className: 'sz-page' }, p.page) : null));
  }

  function Slide(p) {
    if (p.fit === false) return h(SlideInner, p);
    return h(Fit, { width: BASE_W, height: BASE_H }, h(SlideInner, p));
  }

  function TitleSlide(p) {
    var inner = h('section', { className: cx('sz-slide', 'sz-cover', p.className) },
      h('div', { className: 'sz-cover-text' },
        p.kicker ? h('p', { className: 'sz-cover-kicker' }, p.kicker) : null,
        h('h1', { className: 'sz-cover-title' }, p.title),
        p.subtitle ? h('p', { className: 'sz-cover-sub' }, p.subtitle) : null,
        p.meta ? h('p', { className: 'sz-cover-meta' }, p.meta) : null),
      p.visual ? h('div', { className: 'sz-cover-visual' }, p.visual) : null);
    if (p.fit === false) return inner;
    return h(Fit, { width: BASE_W, height: BASE_H }, inner);
  }

  /* ---------- Node ---------- */

  function Node(p) {
    var variant = p.variant || 'default';
    var style = Object.assign({}, p.style || {});
    if (p.x != null) { style.position = 'absolute'; style.left = p.x; style.top = p.y; }
    if (p.w != null) style.width = p.w;
    if (p.h != null) style.height = p.h;
    return h('div', { className: cx('sz-node', 'sz-node-' + variant, p.className), style: style },
      p.tag ? h('span', { className: 'sz-node-tag' }, p.tag) : null,
      p.name ? h('span', { className: 'sz-node-name' }, p.name) : null,
      p.sub ? h('span', { className: 'sz-node-sub' }, p.sub) : null,
      p.children);
  }

  /* ---------- Diagram geometry ---------- */

  function sidePoint(n, side, at) {
    var a = at == null ? 0.5 : at;
    if (side === 'r') return [n.x + n.w, g4(n.y + n.h * a)];
    if (side === 'l') return [n.x, g4(n.y + n.h * a)];
    if (side === 't') return [g4(n.x + n.w * a), n.y];
    return [g4(n.x + n.w * a), n.y + n.h];
  }

  function autoSides(a, b) {
    var dx = (b.x + b.w / 2) - (a.x + a.w / 2);
    var dy = (b.y + b.h / 2) - (a.y + a.h / 2);
    if (Math.abs(dx) >= Math.abs(dy)) return dx >= 0 ? ['r', 'l'] : ['l', 'r'];
    return dy >= 0 ? ['b', 't'] : ['t', 'b'];
  }

  function isH(side) { return side === 'l' || side === 'r'; }

  function route(e, a, b) {
    var sides = autoSides(a, b);
    var fs = e.fromSide || sides[0], ts = e.toSide || sides[1];
    var s = sidePoint(a, fs, e.fromAt), t = sidePoint(b, ts, e.toAt);
    var pts = [s];
    if (e.via) { e.via.forEach(function (v) { pts.push(v); }); }
    else if (isH(fs) && isH(ts)) {
      if (s[1] !== t[1]) { var mx = g4((s[0] + t[0]) / 2); pts.push([mx, s[1]], [mx, t[1]]); }
    } else if (!isH(fs) && !isH(ts)) {
      if (s[0] !== t[0]) { var my = g4((s[1] + t[1]) / 2); pts.push([s[0], my], [t[0], my]); }
    } else if (isH(fs)) { pts.push([t[0], s[1]]); }
    else { pts.push([s[0], t[1]]); }
    pts.push(t);
    return pts;
  }

  function toward(p, q, d) {
    var dx = q[0] - p[0], dy = q[1] - p[1];
    var len = Math.sqrt(dx * dx + dy * dy) || 1;
    return [p[0] + dx / len * d, p[1] + dy / len * d];
  }

  function pathFor(pts, arrow) {
    var last = pts[pts.length - 1], prev = pts[pts.length - 2];
    var end = arrow ? toward(last, prev, HEAD_L - 1) : last;
    var d = 'M' + pts[0][0] + ' ' + pts[0][1];
    for (var i = 1; i < pts.length - 1; i++) {
      var p = pts[i], a = pts[i - 1], b = pts[i + 1];
      var la = Math.abs(p[0] - a[0]) + Math.abs(p[1] - a[1]);
      var lb = Math.abs(p[0] - b[0]) + Math.abs(p[1] - b[1]);
      var r = Math.min(ELBOW, la / 2, lb / 2);
      var p1 = toward(p, a, r), p2 = toward(p, b, r);
      d += ' L' + p1[0] + ' ' + p1[1] + ' Q' + p[0] + ' ' + p[1] + ' ' + p2[0] + ' ' + p2[1];
    }
    d += ' L' + end[0] + ' ' + end[1];
    return d;
  }

  function headFor(pts) {
    var t = pts[pts.length - 1], p = pts[pts.length - 2];
    var dx = t[0] - p[0], dy = t[1] - p[1];
    var len = Math.sqrt(dx * dx + dy * dy) || 1;
    var ux = dx / len, uy = dy / len;
    var bx = t[0] - ux * HEAD_L, by = t[1] - uy * HEAD_L;
    var hw = HEAD_W / 2;
    return [t[0] + ',' + t[1], (bx - uy * hw) + ',' + (by + ux * hw), (bx + uy * hw) + ',' + (by - ux * hw)].join(' ');
  }

  function textWidth(s, size) {
    var w = 0;
    String(s).split('').forEach(function (ch) { w += ch.charCodeAt(0) > 0x2e7f ? 1 : 0.6; });
    return Math.ceil(w * size);
  }

  function labelBox(pts, text) {
    var best = 0, bi = 0;
    for (var i = 0; i < pts.length - 1; i++) {
      var l = Math.abs(pts[i + 1][0] - pts[i][0]) + Math.abs(pts[i + 1][1] - pts[i][1]);
      if (l > best) { best = l; bi = i; }
    }
    var a = pts[bi], b = pts[bi + 1];
    var tw = textWidth(text, 24) + 16, th = 36;
    if (a[1] === b[1]) {
      var mx = (a[0] + b[0]) / 2;
      return { x: mx - tw / 2, y: a[1] - LABEL_GAP - th, w: tw, h: th };
    }
    var my = (a[1] + b[1]) / 2;
    return { x: a[0] + LABEL_GAP, y: my - th / 2, w: tw, h: th };
  }

  function DiagramInner(p) {
    var W = p.width || 1728, H = p.height || 640;
    var id = p.id || 'sz-diagram';
    var byId = {};
    (p.nodes || []).forEach(function (n) { byId[n.id] = n; });
    var edges = (p.edges || []).map(function (e, i) {
      var a = byId[e.from], b = byId[e.to];
      if (!a || !b) return null;
      var pts = route(e, a, b);
      var tone = TONES[e.tone || 'ink'] || TONES.ink;
      var width = e.tone === 'shu' ? 3 : 2;
      var arrow = e.arrow !== false;
      return h('g', { key: 'e' + i },
        h('path', { d: pathFor(pts, arrow), fill: 'none', stroke: tone, strokeWidth: width, strokeDasharray: e.dashed ? DASH : null, strokeLinejoin: 'round' }),
        arrow ? h('polygon', { points: headFor(pts), fill: tone }) : null,
        e.label ? (function () {
          var lb = labelBox(pts, e.label);
          return h('g', null,
            h('rect', { x: lb.x, y: lb.y, width: lb.w, height: lb.h, fill: 'var(--washi)' }),
            h('text', { x: lb.x + lb.w / 2, y: lb.y + lb.h / 2, textAnchor: 'middle', dominantBaseline: 'central', className: 'sz-edge-label' }, e.label));
        })() : null);
    });
    var zones = (p.zones || []).map(function (z, i) {
      return h('g', { key: 'z' + i },
        h('rect', { x: z.x, y: z.y, width: z.w, height: z.h, fill: 'var(--sunk)', stroke: 'var(--kei)', strokeWidth: 1 }),
        z.label ? h('text', { x: z.x + 16, y: z.y + 32, className: 'sz-zone-label' }, z.label) : null);
    });
    var leaders = (p.notes || []).filter(function (n) { return n.from && n.to; }).map(function (n, i) {
      var f = n.from, t = n.to;
      var d = (f[0] === t[0] || f[1] === t[1]) ? 'M' + f[0] + ' ' + f[1] + ' L' + t[0] + ' ' + t[1] : 'M' + f[0] + ' ' + f[1] + ' L' + t[0] + ' ' + f[1] + ' L' + t[0] + ' ' + t[1];
      return h('g', { key: 'l' + i },
        h('path', { d: d, fill: 'none', stroke: 'var(--tan)', strokeWidth: 2, strokeDasharray: '4 6' }),
        h('circle', { cx: t[0], cy: t[1], r: 5, fill: 'var(--tan)' }));
    });
    return h('div', { className: cx('sz-diagram', p.className), style: { width: W, height: H } },
      h('svg', { className: 'sz-diagram-svg', width: W, height: H, viewBox: '0 0 ' + W + ' ' + H, role: 'img', 'aria-labelledby': id + '-title ' + id + '-desc' },
        h('title', { id: id + '-title' }, p.title || '図'),
        h('desc', { id: id + '-desc' }, p.desc || ''),
        zones, edges, leaders),
      (p.nodes || []).map(function (n) {
        return h(Node, { key: n.id, x: n.x, y: n.y, w: n.w, h: n.h, name: n.name, sub: n.sub, tag: n.tag, variant: n.variant });
      }),
      (p.notes || []).map(function (n, i) {
        return h('p', { key: 'n' + i, className: 'sz-note', style: { left: n.x, top: n.y, width: n.w } }, n.text);
      }));
  }

  function Legend(p) {
    return h('div', { className: 'sz-legend' }, p.items.map(function (it, i) {
      var tone = TONES[it.tone || 'ink'];
      var sw = it.box
        ? h('span', { className: 'sz-legend-box sz-node-' + it.box })
        : h('svg', { width: 56, height: 12, viewBox: '0 0 56 12', 'aria-hidden': 'true' },
          h('line', { x1: 0, y1: 6, x2: 42, y2: 6, stroke: tone, strokeWidth: it.tone === 'shu' ? 3 : 2, strokeDasharray: it.dashed ? DASH : null }),
          h('polygon', { points: '56,6 42,1 42,11', fill: tone }));
      return h('span', { key: i, className: 'sz-legend-item' }, sw, it.label);
    }));
  }

  function Diagram(p) {
    var W = p.width || 1728, H = p.height || 640;
    var body = h(DiagramInner, p);
    var legend = p.legend ? h(Legend, { items: p.legend }) : null;
    if (p.fit) {
      var extra = p.legend ? 88 : 0;
      return h(Fit, { width: W, height: H + extra }, body, legend);
    }
    return h('div', { className: 'sz-diagram-wrap', style: { width: W } }, body, legend);
  }

  /* ---------- Charts ---------- */

  var SERIES_TONE = { ai: 'var(--ai)', base: 'var(--chart-base)', ink: 'var(--ink)', shu: 'var(--shu)' };

  function leaderPaths(notes) {
    return (notes || []).filter(function (n) { return n.from && n.to; }).map(function (n, i) {
      var f = n.from, t = n.to;
      var d = (f[0] === t[0] || f[1] === t[1]) ? 'M' + f[0] + ' ' + f[1] + ' L' + t[0] + ' ' + t[1] : 'M' + f[0] + ' ' + f[1] + ' L' + t[0] + ' ' + f[1] + ' L' + t[0] + ' ' + t[1];
      return h('g', { key: 'l' + i },
        h('path', { d: d, fill: 'none', stroke: 'var(--tan)', strokeWidth: 2, strokeDasharray: '4 6' }),
        h('circle', { cx: t[0], cy: t[1], r: 5, fill: 'var(--tan)' }));
    });
  }

  function noteTexts(notes) {
    return (notes || []).map(function (n, i) {
      return h('p', { key: 'n' + i, className: 'sz-note', style: { left: n.x, top: n.y, width: n.w, textAlign: n.align || 'left' } }, n.text);
    });
  }

  function chartFrame(p, W, H, layer, children) {
    var body = h('div', { className: cx('sz-chart', p.className), style: { width: W, height: H }, role: 'img', 'aria-label': (p.title || '') + (p.desc ? '。' + p.desc : '') },
      children,
      h('svg', { className: 'sz-chart-svg', width: W, height: H, viewBox: '0 0 ' + W + ' ' + H, 'aria-hidden': 'true' }, layer));
    return p.fit ? h(Fit, { width: W, height: H }, body) : body;
  }

  function BarChart(p) {
    var W = p.width || 1136, H = p.height || 520;
    var data = p.data || [];
    var series = p.series || [{ name: '', tone: 'ai' }];
    var k = series.length, n = data.length || 1;
    var vals = [];
    data.forEach(function (d) { (Array.isArray(d.value) ? d.value : [d.value]).forEach(function (v) { vals.push(v); }); });
    var max = p.max || Math.max.apply(null, vals.concat([1]));
    var top = p.plotTop != null ? p.plotTop : 64;
    var hasSub = data.some(function (d) { return d.sub; });
    var axisY = H - (hasSub ? 96 : 56);
    var plotH = axisY - top;
    var groupW = W / n;
    var barW = p.barWidth || (k === 1 ? Math.min(120, groupW - 48) : 72);
    var gap = 8, inner = k * barW + (k - 1) * gap;
    var els = [], geo = [];
    data.forEach(function (d, i) {
      var vs = Array.isArray(d.value) ? d.value : [d.value];
      var gx = i * groupW + (groupW - inner) / 2;
      var focus = p.highlight === i;
      geo[i] = [];
      vs.forEach(function (v, s) {
        var bh = Math.round(v / max * plotH), x = Math.round(gx + s * (barW + gap)), y = axisY - bh;
        var tone = (k === 1 && focus) ? 'var(--shu)' : (SERIES_TONE[series[s].tone] || 'var(--ai)');
        geo[i][s] = { x: x, y: y, w: barW, h: bh };
        els.push(h('div', { key: 'b' + i + '-' + s, className: 'sz-bar', style: { left: x, top: y, width: barW, height: bh, background: tone } }));
        var shown = d.display != null ? (Array.isArray(d.display) ? d.display[s] : d.display) : String(v);
        els.push(h('p', { key: 'v' + i + '-' + s, className: cx('sz-bar-value', focus ? 'is-focus' : null), style: { left: x - 32, top: y - 40, width: barW + 64, color: (k === 1 && focus) ? 'var(--shu)' : (s === 0 ? 'var(--ink)' : 'var(--tan)') } }, shown));
      });
      els.push(h('p', { key: 'c' + i, className: cx('sz-bar-cat', focus ? 'is-focus' : null), style: { left: i * groupW, top: axisY + 12, width: groupW, color: focus ? 'var(--shu)' : null } }, d.label));
      if (d.sub) els.push(h('p', { key: 's' + i, className: 'sz-bar-sub', style: { left: i * groupW, top: axisY + 52, width: groupW } }, d.sub));
    });
    els.push(h('div', { key: 'axis', className: 'sz-chart-axis', style: { left: 0, top: axisY, width: W } }));
    var layer = leaderPaths(p.notes);
    if (p.delta && geo[p.delta.from] && geo[p.delta.to]) {
      var a = geo[p.delta.from][0], b = geo[p.delta.to][0];
      var x1 = a.x + a.w, x2 = b.x, mx = Math.round((x1 + x2) / 2);
      layer = layer.concat([
        h('path', { key: 'dl', d: 'M' + x1 + ' ' + a.y + ' L' + x2 + ' ' + a.y, stroke: 'var(--tan)', strokeWidth: 2, strokeDasharray: '10 8', fill: 'none' }),
        h('path', { key: 'da', d: 'M' + mx + ' ' + a.y + ' L' + mx + ' ' + (b.y + 14), stroke: 'var(--shu)', strokeWidth: 3, fill: 'none' }),
        h('polygon', { key: 'dh', points: mx + ',' + b.y + ' ' + (mx - 6) + ',' + (b.y + 14) + ' ' + (mx + 6) + ',' + (b.y + 14), fill: 'var(--shu)' })
      ]);
      var dw = p.delta.w || 256;
      els.push(h('p', { key: 'dt', className: 'sz-delta-text', style: { left: p.delta.x != null ? p.delta.x : mx - 16 - dw, top: p.delta.y != null ? p.delta.y : Math.max(0, a.y - 140), width: dw } }, p.delta.text));
    }
    return chartFrame(p, W, H, layer, els.concat(noteTexts(p.notes)));
  }

  function Waterfall(p) {
    var W = p.width || 1000, H = p.height || 560;
    var steps = p.steps || [];
    var cum = 0, segs = [];
    steps.forEach(function (s) {
      if (s.total) { segs.push({ from: 0, to: cum, s: s }); }
      else { segs.push({ from: cum, to: cum + s.value, s: s }); cum += s.value; }
    });
    var lo = 0, hi = 0;
    segs.forEach(function (g) { lo = Math.min(lo, g.from, g.to); hi = Math.max(hi, g.from, g.to); });
    var top = 48, bottom = H - 96;
    var scale = (bottom - top) / ((hi - lo) || 1);
    function yOf(v) { return Math.round(top + (hi - v) * scale); }
    var n = segs.length || 1, colW = W / n, barW = p.barWidth || Math.min(120, colW - 48);
    var els = [];
    segs.forEach(function (g, i) {
      var focus = p.highlight === i;
      var y1 = yOf(Math.max(g.from, g.to)), y2 = yOf(Math.min(g.from, g.to));
      var x = Math.round(i * colW + (colW - barW) / 2);
      var up = g.to >= g.from;
      var tone = focus ? 'var(--shu)' : g.s.total ? 'var(--ink)' : (up ? 'var(--ai)' : 'var(--chart-base)');
      els.push(h('div', { key: 'b' + i, className: 'sz-bar', style: { left: x, top: y1, width: barW, height: Math.max(2, y2 - y1), background: tone } }));
      var raw = g.s.total ? g.to : g.s.value;
      var val = g.s.display != null ? g.s.display : (raw > 0 ? '+' : '') + String(raw).replace('-', '−');
      var below = !up && !g.s.total || (g.s.total && g.to < 0);
      els.push(h('p', { key: 'v' + i, className: cx('sz-bar-value', focus ? 'is-focus' : null), style: { left: x - 32, top: below ? y2 + 8 : y1 - 40, width: barW + 64, color: focus ? 'var(--shu)' : 'var(--ink)' } }, val));
      els.push(h('p', { key: 'c' + i, className: cx('sz-bar-cat', 'sz-bar-cat-text', focus ? 'is-focus' : null), style: { left: i * colW, top: H - 44, width: colW, color: focus ? 'var(--shu)' : null } }, g.s.label));
    });
    els.push(h('div', { key: 'zero', className: 'sz-chart-axis', style: { left: 0, top: yOf(0) - 1, width: W } }));
    return chartFrame(p, W, H, leaderPaths(p.notes), els.concat(noteTexts(p.notes)));
  }

  /* ---------- Text parts ---------- */

  function Callout(p) {
    return h('div', { className: cx('sz-callout', p.className), style: p.style },
      h('span', { className: 'sz-callout-label' }, p.label || '要点'),
      h('p', { className: 'sz-callout-text' }, p.children));
  }

  function RuledList(p) {
    var items = p.items || [];
    return h(p.numbered ? 'ol' : 'ul', { className: cx('sz-ruled', p.numbered ? 'sz-ruled-num' : null, p.className), style: p.style },
      items.map(function (it, i) {
        return h('li', { key: i },
          p.numbered ? h('span', { className: 'sz-ruled-no' }, String(i + 1).padStart(2, '0')) : null,
          h('span', { className: 'sz-ruled-text' }, it));
      }));
  }

  var TAG_MARK = { up: '▲', down: '▼', hold: '◆', done: '', plain: '' };
  function Tag(p) {
    var tone = p.tone || 'plain';
    return h('span', { className: cx('sz-tag', 'sz-tag-' + tone, p.className) },
      TAG_MARK[tone] ? h('span', { 'aria-hidden': 'true' }, TAG_MARK[tone]) : null,
      p.children);
  }

  function Seal(p) {
    var size = p.size || 64;
    return h('span', { className: cx('sz-seal', p.className), role: 'img', 'aria-label': p.label || p.children, style: { width: size, height: size, fontSize: Math.round(size * 0.6) } }, p.children || '要');
  }

  /* ---------- People ---------- */

  function Person(p) {
    var id = PEOPLE[p.who];
    if (!id) return null;
    var alt = p.alt || PEOPLE_ALT[String(p.who).split('-')[0]] || '';
    return h('img', { className: cx('sz-person', p.flip ? 'sz-person-flip' : null, p.className), src: '/_blob/' + id, alt: alt, height: p.height || 240, style: p.style });
  }

  function SpeechBubble(p) {
    var bubble = h('div', { className: 'sz-bubble' },
      h('span', { className: 'sz-bubble-tail', 'aria-hidden': 'true' }),
      h('p', { className: 'sz-bubble-text' }, p.children));
    if (!p.who) return h('div', { className: cx('sz-bubble-row', p.className), style: p.style }, bubble);
    return h('div', { className: cx('sz-bubble-row', p.className), style: p.style },
      h(Person, { who: p.who, height: p.height || 160 }), bubble);
  }

  function Term(t) {
    return h('div', { className: 'sz-eq-term' },
      h(Person, { who: t.who, height: t.height || 300 }),
      h('span', { className: 'sz-eq-rule', 'aria-hidden': 'true' }),
      h('b', { className: 'sz-eq-label' }, t.label),
      t.sub ? h('span', { className: 'sz-eq-sub' }, t.sub) : null);
  }

  function Equation(p) {
    var r = p.result || {};
    return h('div', { className: cx('sz-eq', p.className), style: p.style },
      h(Term, p.left || {}),
      h('span', { className: 'sz-eq-op', 'aria-label': 'と' }, '＋'),
      h(Term, p.right || {}),
      h('span', { className: 'sz-eq-op', 'aria-label': 'で' }, '＝'),
      h('div', { className: 'sz-eq-result' },
        r.eyebrow ? h('p', { className: 'sz-eq-eyebrow' }, r.eyebrow) : null,
        h('p', { className: 'sz-eq-title' }, r.title, r.seal ? h(Seal, { size: 56 }, r.seal) : null),
        h('span', { className: 'sz-eq-rule sz-eq-rule-short', 'aria-hidden': 'true' }),
        r.body ? h('p', { className: 'sz-eq-body' }, r.body) : null));
  }

  window.Sumizu = {
    Slide: Slide,
    SlideHeader: SlideHeader,
    TitleSlide: TitleSlide,
    Diagram: Diagram,
    Node: Node,
    BarChart: BarChart,
    Waterfall: Waterfall,
    Callout: Callout,
    RuledList: RuledList,
    Tag: Tag,
    Seal: Seal,
    Person: Person,
    SpeechBubble: SpeechBubble,
    Equation: Equation,
    people: Object.keys(PEOPLE)
  };
})();
