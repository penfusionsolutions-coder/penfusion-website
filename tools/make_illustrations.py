import math, random
exec(open('tools/illustrations_base.py').read())
random.seed(7)
imgs={}

# 1 AI & tech: neural network feeding a pipeline
s='<circle cx="600" cy="300" r="420" fill="url(#glow)"/>'
layers=[(250,[150,250,350,450]),(450,[110,210,300,390,490]),(650,[170,300,430]),(850,[230,370])]
nodes=[]
for x,ys in layers: nodes.append([(x,y) for y in ys])
for a,b in zip(nodes,nodes[1:]):
    for p in a:
        for q in b:
            s+=f'<line x1="{p[0]}" y1="{p[1]}" x2="{q[0]}" y2="{q[1]}" stroke="#A78BFA" stroke-opacity="{random.uniform(.08,.35):.2f}" stroke-width="1.5"/>'
for i,l in enumerate(nodes):
    for x,y in l:
        hot=random.random()<.4
        s+=f'<circle cx="{x}" cy="{y}" r="{18 if hot else 13}" fill="#1E293B" stroke="{"#C4B5FD" if hot else "#64748B"}" stroke-width="2.5"/>'
        if hot: s+=f'<circle cx="{x}" cy="{y}" r="6" fill="#A78BFA"/><circle cx="{x}" cy="{y}" r="26" fill="#7C3AED" opacity=".25" filter="url(#blur)"/>'
for y,lbl,c in [(230,"Classify","#34D399"),(370,"Route","#A78BFA")]:
    s+=f'<line x1="868" y1="{y}" x2="960" y2="{y}" stroke="#A78BFA" stroke-width="2" stroke-dasharray="6 6"/>'
    s+=f'<rect x="960" y="{y-34}" width="170" height="68" rx="14" fill="#1E293B" stroke="#334155" stroke-width="2"/><circle cx="992" cy="{y}" r="7" fill="{c}"/><text x="1010" y="{y+7}" fill="#E2E8F0" font-size="22" font-weight="600">{lbl}</text>'
for y in [150,300,450]:
    s+=f'<rect x="70" y="{y-30}" width="120" height="60" rx="12" fill="#1E293B" stroke="#334155" stroke-width="2"/><rect x="90" y="{y-8}" width="80" height="6" rx="3" fill="#475569"/><rect x="90" y="{y+6}" width="50" height="6" rx="3" fill="#334155"/><line x1="190" y1="{y}" x2="235" y2="{y}" stroke="#64748B" stroke-width="2"/>'
imgs['ai']=s

# 2 Consulting: analytics dashboard
s='<circle cx="900" cy="120" r="380" fill="url(#glow)"/><circle cx="150" cy="560" r="300" fill="url(#glow2)"/>'
s+='<rect x="120" y="70" width="960" height="460" rx="24" fill="#111C33" stroke="#334155" stroke-width="2"/>'
for i,(lbl,val,c) in enumerate([("Revenue","+18.4%","#FFFFFF"),("Margin","32.1%","#FFFFFF"),("Cycle time","−41%","#C4B5FD")]):
    x=160+i*300
    s+=f'<rect x="{x}" y="110" width="270" height="110" rx="16" fill="#1E293B" stroke="#334155"/><text x="{x+24}" y="150" fill="#94A3B8" font-size="18" font-weight="600" letter-spacing="1.5">{lbl.upper()}</text><text x="{x+24}" y="198" fill="{c}" font-size="40" font-weight="800" font-family="Plus Jakarta Sans, Inter">{val}</text>'
s+='<rect x="160" y="250" width="570" height="240" rx="16" fill="#1E293B" stroke="#334155"/>'
pts=[(190,440),(250,425),(310,430),(370,395),(430,400),(490,350),(550,340),(610,300),(700,285)]
d='M'+' L'.join(f'{x} {y}' for x,y in pts)
s+=f'<path d="{d} L700 470 L190 470 Z" fill="url(#fade)"/><path d="{d}" fill="none" stroke="#A78BFA" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>'
s+='<circle cx="700" cy="285" r="8" fill="#FFFFFF" stroke="#7C3AED" stroke-width="4"/>'
for y in [320,370,420]: s+=f'<line x1="190" y1="{y}" x2="700" y2="{y}" stroke="#334155" stroke-dasharray="4 6"/>'
s+='<rect x="760" y="250" width="280" height="240" rx="16" fill="#1E293B" stroke="#334155"/>'
for i,(w,c) in enumerate([(200,"#7C3AED"),(160,"#8B5CF6"),(120,"#A78BFA"),(80,"#475569")]):
    y=290+i*48
    s+=f'<rect x="790" y="{y}" width="{w}" height="22" rx="6" fill="{c}"/>'
imgs['consulting']=s

# 3 Real estate: skyline with data pins
s='<circle cx="600" cy="620" r="520" fill="url(#glow)"/>'
random.seed(3); x=60
while x<1140:
    w=random.choice([70,90,110,130]); h=random.randint(140,380)
    s+=f'<rect x="{x}" y="{520-h}" width="{w}" height="{h}" fill="#16213A" stroke="#475569" stroke-width="2"/>'
    for wy in range(520-h+24,500,34):
        for wx in range(x+14,x+w-14,24):
            on=random.random()<.22
            s+=f'<rect x="{wx}" y="{wy}" width="10" height="14" fill="{"#C4B5FD" if on else "#334155"}" opacity="{1 if on else .7}"/>'
    x+=w+random.randint(8,22)
s+='<line x1="0" y1="520" x2="1200" y2="520" stroke="#64748B" stroke-width="2"/><rect x="0" y="521" width="1200" height="80" fill="#0B1120"/>'
for px,py,lbl in [(250,190,"Yield 7.2%"),(640,120,"Occupancy 96%"),(960,210,"NOI +12%")]:
    s+=f'<line x1="{px}" y1="{py+24}" x2="{px}" y2="{py+90}" stroke="#A78BFA" stroke-width="2" stroke-dasharray="4 5"/><circle cx="{px}" cy="{py+94}" r="6" fill="#A78BFA"/>'
    tw=len(lbl)*12+40
    s+=f'<rect x="{px-tw/2}" y="{py-24}" width="{tw}" height="48" rx="24" fill="#7C3AED"/><text x="{px}" y="{py+7}" text-anchor="middle" fill="#FFFFFF" font-size="20" font-weight="700">{lbl}</text>'
imgs['realestate']=s

# 4 Freight: route network map
s='<circle cx="700" cy="300" r="440" fill="url(#glow)"/>'
random.seed(11)
for i in range(260):
    x=random.randint(80,1120); y=random.randint(60,540)
    s+=f'<circle cx="{x}" cy="{y}" r="2" fill="#475569" opacity=".6"/>'
hubs={'A':(170,420),'B':(420,180),'C':(610,380),'D':(860,150),'E':(1030,400),'F':(330,520)}
for a,b in [('A','B'),('B','D'),('A','C'),('C','E'),('D','E'),('F','C'),('B','C')]:
    (x1,y1),(x2,y2)=hubs[a],hubs[b]; cx=(x1+x2)/2; cy=min(y1,y2)-60
    s+=f'<path d="M{x1} {y1} Q{cx} {cy} {x2} {y2}" fill="none" stroke="#64748B" stroke-width="2" stroke-dasharray="6 8"/>'
(x1,y1),(x2,y2)=hubs['A'],hubs['C']; s+=f'<path d="M{x1} {y1} Q{(x1+x2)/2} {min(y1,y2)-60} {x2} {y2}" fill="none" stroke="#A78BFA" stroke-width="5" stroke-linecap="round"/>'
(x1,y1),(x2,y2)=hubs['C'],hubs['E']; s+=f'<path d="M{x1} {y1} Q{(x1+x2)/2} {min(y1,y2)-60} {x2} {y2}" fill="none" stroke="#A78BFA" stroke-width="5" stroke-linecap="round"/>'
for k,(x,y) in hubs.items():
    s+=f'<circle cx="{x}" cy="{y}" r="30" fill="#7C3AED" opacity=".22" filter="url(#blur)"/><circle cx="{x}" cy="{y}" r="13" fill="#0F172A" stroke="#C4B5FD" stroke-width="4"/>'
# truck card
s+='<g transform="translate(470,230)"><rect width="260" height="84" rx="16" fill="#1E293B" stroke="#334155" stroke-width="2"/><g transform="translate(22,22)" fill="none" stroke="#C4B5FD" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M0 6h26v22H0z"/><path d="M26 12h9l7 8v8H26z"/><circle cx="8" cy="32" r="4"/><circle cx="34" cy="32" r="4"/></g><text x="86" y="38" fill="#E2E8F0" font-size="19" font-weight="700">Load #4821</text><text x="86" y="62" fill="#34D399" font-size="16" font-weight="600">On time · ETA 2h 10m</text></g>'
imgs['freight']=s

# 5 About: fusion
s='<circle cx="600" cy="300" r="460" fill="url(#glow)"/><circle cx="820" cy="300" r="300" fill="url(#glow2)"/>'
for r in [90,150,210,270]:
    s+=f'<circle cx="600" cy="300" r="{r}" fill="none" stroke="#475569" stroke-opacity=".5" stroke-dasharray="{3 if r%120 else 8} 10"/>'
s+='<circle cx="520" cy="300" r="150" fill="none" stroke="url(#vg)" stroke-width="6"/><circle cx="680" cy="300" r="150" fill="none" stroke="#F0ABFC" stroke-opacity=".7" stroke-width="6"/>'
s+='<path d="M600 175 A150 150 0 0 1 600 425 A150 150 0 0 1 600 175Z" fill="#7C3AED" opacity=".5"/>'
for ang,lbl in [(200,"Strategy"),(330,"AI"),(90,"Execution")]:
    a=math.radians(ang); x=600+270*math.cos(a); y=300+270*math.sin(a)*0.85
    tw=len(lbl)*13+44
    s+=f'<rect x="{x-tw/2}" y="{y-24}" width="{tw}" height="48" rx="24" fill="#1E293B" stroke="#7C3AED" stroke-width="2"/><text x="{x}" y="{y+7}" text-anchor="middle" fill="#E2E8F0" font-size="20" font-weight="700">{lbl}</text>'
imgs['about']=s

for k,v in imgs.items():
    open(f'build/illustrations/{k}.html','w').write(HEAD+v+TAIL)
print(list(imgs))
