# 手描きの形を作る小さな道具（決まった乱数で、毎回同じ形）
import math, random
INK='#352f2b'
T={'lime':'#dfeed5','kirari':'#fae7c8','hyoi':'#fee0d8','pico':'#d9e8f9','moku':'#fbdee1','sunk':'#f3eee6'}
MARKER='#f2d19a'
_n=[0]
def uid(p='w'):
    _n[0]+=1; return f'{p}{_n[0]}'
def wobble_filter(fid, scale=4, freq=0.03, seed=3):
    return f'<filter id="{fid}" x="-4%" y="-4%" width="108%" height="108%"><feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="2" seed="{seed}" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="{scale}" xChannelSelector="R" yChannelSelector="G"/></filter>'
def _smooth(pts):
    n=len(pts); d=f'M{pts[0][0]:.1f} {pts[0][1]:.1f}'
    for i in range(n):
        p0,p1,p2,p3=pts[i-1],pts[i],pts[(i+1)%n],pts[(i+2)%n]
        c1=(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6); c2=(p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6)
        d+=f' C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}'
    return d+' Z'
def blob_path(w,h,seed=1,k=9,amp=0.08,pad=6):
    r=random.Random(seed); cx,cy=w/2,h/2; rx,ry=w/2-pad,h/2-pad; pts=[]
    for i in range(k):
        a=2*math.pi*i/k+r.uniform(-0.12,0.12); f=1-r.uniform(0,amp)
        pts.append((cx+math.cos(a)*rx*f, cy+math.sin(a)*ry*f))
    return _smooth(pts)
def blob(left,top,w,h,fill,seed=1,alt=''):
    """キャラの後ろのにじみ面（区切りの飾り）"""
    return f'<svg class="blob" width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="left:{left}px;top:{top}px" aria-hidden="true"><path d="{blob_path(w,h,seed)}" fill="{fill}"/></svg>'
def rough_rect_path(w,h,seed=1,r=26,j=3.0,pad=6):
    """角の丸さと辺が少しずつ違う四角"""
    R=random.Random(seed); x0,y0,x1,y1=pad,pad,w-pad,h-pad
    def jj(): return R.uniform(-j,j)
    rs=[r+R.uniform(-8,10) for _ in range(4)]
    pts=[]
    def edge(ax,ay,bx,by,steps):
        for s in range(1,steps):
            t=s/steps; pts.append((ax+(bx-ax)*t+(jj() if ay==by else jj()*0.6), ay+(by-ay)*t+(jj() if ax==bx else jj()*0.6)))
    st=lambda L: max(2,int(L/140))
    d=f'M{x0+rs[0]:.1f} {y0+jj():.1f}'
    seg=[]
    # top edge
    pts=[]; edge(x0+rs[0],y0,x1-rs[1],y0,st(x1-x0)); d+=''.join(f' L{x:.1f} {y:.1f}' for x,y in pts)+f' L{x1-rs[1]:.1f} {y0+jj():.1f} Q{x1+jj():.1f} {y0+jj():.1f} {x1+jj():.1f} {y0+rs[1]:.1f}'
    pts=[]; edge(x1,y0+rs[1],x1,y1-rs[2],st(y1-y0)); d+=''.join(f' L{x:.1f} {y:.1f}' for x,y in pts)+f' L{x1+jj():.1f} {y1-rs[2]:.1f} Q{x1+jj():.1f} {y1+jj():.1f} {x1-rs[2]:.1f} {y1+jj():.1f}'
    pts=[]; edge(x1-rs[2],y1,x0+rs[3],y1,st(x1-x0)); d+=''.join(f' L{x:.1f} {y:.1f}' for x,y in pts)+f' L{x0+rs[3]:.1f} {y1+jj():.1f} Q{x0+jj():.1f} {y1+jj():.1f} {x0+jj():.1f} {y1-rs[3]:.1f}'
    pts=[]; edge(x0,y1-rs[3],x0,y0+rs[0],st(y1-y0)); d+=''.join(f' L{x:.1f} {y:.1f}' for x,y in pts)+f' L{x0+jj():.1f} {y0+rs[0]:.1f} Q{x0+jj():.1f} {y0+jj():.1f} {x0+rs[0]:.1f} {y0+jj():.1f} Z'
    return d
def pane(w,h,tint,inner,seed=1,cls='',style='',pad='36px 40px',gap=16,align='stretch'):
    """にじみ面：にじんだ縁の色の面に、中身を重ねる（幅と高さを決めて置く）"""
    fid=uid('p')
    svg=(f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="position:absolute;left:0px;top:0px" aria-hidden="true">'
         f'<defs>{wobble_filter(fid,scale=7,freq=0.045,seed=seed)}</defs>'
         f'<path d="{rough_rect_path(w,h,seed)}" fill="{T[tint]}" filter="url(#{fid})"/></svg>')
    return (f'<div class="{cls}" style="position:relative;flex:none;width:{w}px;height:{h}px;{style}">{svg}'
            f'<div style="position:absolute;left:0px;top:0px;width:{w}px;height:{h}px;box-sizing:border-box;padding:{pad};display:flex;flex-direction:column;gap:{gap}px;align-items:{align}">{inner}</div></div>')
def hline(w,seed=1,sw=3,color=INK):
    """手描きの区切り線（流れの中に置く）"""
    R=random.Random(seed); h=12; y=6
    d=f'M2 {y+R.uniform(-1,1):.1f}'
    n=max(3,int(w/260))
    for i in range(1,n+1):
        x=w*i/n-2 if i==n else w*i/n; d+=f' Q{x-w/n/2:.1f} {y+R.uniform(-2.2,2.2):.1f} {x:.1f} {y+R.uniform(-1.2,1.2):.1f}'
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="flex:none;display:block" aria-hidden="true"><path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round"/></svg>'
def ground(left,top,w,seed=2):
    """キャラが立つ地面の線（4px、少し波打つ）"""
    R=random.Random(seed); h=12; y=6
    d=f'M2 {y:.1f}'; n=max(2,int(w/180))
    for i in range(1,n+1):
        x=w*i/n-2 if i==n else w*i/n; d+=f' Q{x-w/n/2:.1f} {y+R.uniform(-2.5,2.5):.1f} {x:.1f} {y+R.uniform(-1,1):.1f}'
    return f'<svg class="ground" width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="left:{left}px;top:{top-4}px" aria-hidden="true"><path d="{d}" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/></svg>'
def pgnum(no,n):
    return (f'<div class="pg"><svg width="120" height="56" viewBox="0 0 120 56" style="position:absolute;left:0px;top:0px" aria-hidden="true"><path d="{blob_path(120,56,seed=no+40,k=7,amp=0.1,pad=2)}" fill="{T["sunk"]}"/></svg>'
            f'<p style="position:absolute;left:0px;top:0px;width:120px;height:56px;display:flex;align-items:center;justify-content:center;font-family:\'DotGothic16\',\'Zen Maru Gothic\',monospace;font-size:24px;letter-spacing:1px;color:#4d4642;margin:0px">{no:02d} / {n}</p></div>')
def marker(text,cls='lab',style=''):
    """マーカー：短い1行の下半分に黄色の面（1枚に1〜2か所）"""
    return f'<p class="{cls}" style="display:inline-block;align-self:flex-start;padding:0px 10px;background:linear-gradient(180deg, rgba(242,209,154,0) 0%, rgba(242,209,154,0) 50%, #f2d19a 50%, #f2d19a 94%, rgba(242,209,154,0) 94%);{style}">{text}</p>'
