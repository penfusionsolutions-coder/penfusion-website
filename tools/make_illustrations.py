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

# 3 Talent: candidate shortlist with match scores
s='<circle cx="760" cy="260" r="420" fill="url(#glow)"/><circle cx="160" cy="560" r="300" fill="url(#glow2)"/>'
rows=[("Senior AI Engineer",96,"#A78BFA"),("Cloud Architect",91,"#8B5CF6"),("Business Analyst",88,"#7C3AED")]
for i,(role,score,c) in enumerate(rows):
    y=90+i*150; x=180+i*40
    s+=f'<rect x="{x}" y="{y}" width="760" height="120" rx="20" fill="#1E293B" stroke="{"#7C3AED" if i==0 else "#334155"}" stroke-width="2"/>'
    s+=f'<circle cx="{x+64}" cy="{y+60}" r="34" fill="#334155"/><circle cx="{x+64}" cy="{y+50}" r="13" fill="#64748B"/><path d="M{x+40} {y+86} a24 20 0 0 1 48 0" fill="#64748B"/>'
    s+=f'<text x="{x+122}" y="{y+52}" fill="#F1F5F9" font-size="26" font-weight="700" font-family="Plus Jakarta Sans, Inter">{role}</text>'
    s+=f'<rect x="{x+122}" y="{y+70}" width="120" height="10" rx="5" fill="#475569"/><rect x="{x+252}" y="{y+70}" width="80" height="10" rx="5" fill="#334155"/>'
    s+=f'<rect x="{x+480}" y="{y+52}" width="160" height="14" rx="7" fill="#334155"/><rect x="{x+480}" y="{y+52}" width="{160*score/100:.0f}" height="14" rx="7" fill="{c}"/>'
    s+=f'<text x="{x+660}" y="{y+68}" fill="#FFFFFF" font-size="26" font-weight="800">{score}%</text>'
s+='<g transform="translate(1000,80)"><rect width="150" height="56" rx="28" fill="#34D399" fill-opacity=".14" stroke="#34D399" stroke-opacity=".5"/><text x="75" y="36" text-anchor="middle" fill="#6EE7B7" font-size="20" font-weight="700">Shortlisted</text></g>'
imgs['talent']=s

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
