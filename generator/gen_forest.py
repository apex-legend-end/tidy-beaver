import random, math
W,H=1600,900
def shade(h,f):
    h=h.lstrip('#'); r,g,b=[int(h[i:i+2],16) for i in (0,2,4)]
    return '#%02x%02x%02x'%tuple(max(0,min(255,int(c*f))) for c in (r,g,b))
def pine(cx,base,h,lit,dark,rnd,trunk):
    out=[]
    tiers=rnd.randint(8,10)
    w=h*rnd.uniform(.12,.16)         # base half width
    th=h*.12
    tr_h=h*.09
    out.append(f'<path fill="{trunk}" d="M{cx-w*.07:.0f} {base:.0f}L{cx-w*.05:.0f} {base-tr_h-h*.05:.0f}H{cx+w*.05:.0f}L{cx+w*.07:.0f} {base:.0f}Z"/>')
    y0=base-tr_h
    step=(h-tr_h-th*.4)/tiers
    for i in range(tiers):
        f=1-i/tiers
        hw=w*(.25+.75*f)
        yb=y0-i*step
        yt=yb-th*(.9+.5*f)
        # drooping jagged hem on both halves
        def hem(sign):
            pts=[]
            n=5
            for k in range(n+1):
                t=k/n
                x=cx+sign*hw*(1-t)
                droop=(1-abs(2*t-1))*0  # flat base line variation
                y=yb+rnd.uniform(-2,5)+ (0 if k in (0,n) else rnd.uniform(0,step*.28))
                pts.append((x,y))
            return pts
        right=hem(1); left=hem(-1)
        # right (lit side, ray from upper right)
        pr=f'M{cx:.1f} {yt:.1f}L'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in right)+f'L{cx:.1f} {yb:.1f}Z'
        pl=f'M{cx:.1f} {yt:.1f}L'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in left)+f'L{cx:.1f} {yb:.1f}Z'
        out.append(f'<path fill="{shade(dark,.8)}" d="{pl}"/><path fill="{shade(lit,1.28)}" d="{pr}"/>')
        # underside shadow strip for depth
        out.append(f'<path fill="{shade(dark,.62)}" opacity=".55" d="M{cx-hw:.1f} {yb+2:.1f}L{cx:.1f} {yb-step*.25:.1f}L{cx+hw:.1f} {yb+2:.1f}L{cx+hw*.8:.1f} {yb+step*.18:.1f}L{cx:.1f} {yb+step*.05:.1f}L{cx-hw*.8:.1f} {yb+step*.18:.1f}Z"/>')
    return ''.join(out)
layers=[ # n, hmin,hmax, base_min,base_max, lit, dark, trunk, edge
 (34,230,360,735,775,'#86a897','#6d8f7d','#4e6a5c',False),
 (24,360,500,790,820,'#648f79','#4b735f','#3a5446',False),
 (17,500,680,830,860,'#477a5d','#33604a','#2a4538',False),
 (11,680,900,870,900,'#2f5d46','#214536','#1b3328',False),
 (6,1000,1350,930,990,'#1d4332','#112c21','#0e2018',True),
]
for idx,(n,hmin,hmax,b0,b1,lit,dark,trunk,edge) in enumerate(layers,1):
    rnd=random.Random(40+idx)
    parts=[]
    xs=[]
    for i in range(n):
        if edge:
            x=rnd.choice([rnd.uniform(-60,330),rnd.uniform(1270,1660),rnd.uniform(560,1040)]) if i>1 else (rnd.uniform(40,200) if i==0 else rnd.uniform(1400,1560))
        else:
            x=(i+rnd.uniform(.1,.9))*W/n
        xs.append(x)
    order=sorted(xs,key=lambda x:rnd.random())
    for x in order:
        h=rnd.uniform(hmin,hmax); base=rnd.uniform(b0,b1)
        parts.append(pine(x,base,h,lit,dark,rnd,trunk))
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMax slice">'+''.join(parts)+'</svg>'
    open(f'src/img/forest-{idx}.svg','w').write(svg)
    print(idx,len(svg)//1024,'KB')
