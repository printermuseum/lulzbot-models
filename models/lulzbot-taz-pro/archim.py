"""Archim2 by UltiMachine. Modified 2027-01-01 by Printer Museum.
CERN OHL v1.2. See CREDITS.md and cern_ohl_v_1_2.md.
Independent packages in PcbDoc coordinates. No embedded STEP solids.
"""
import csv
import json
import re
import struct
from pathlib import Path
import numpy as np

HERE = Path(__file__).parent
SRC = Path('inputs/archim2')
PROD = Path('inputs/lulzbot-release/production_parts')
BOARD = 'PC-BD0113 Archim2'
SINK = 'PP-MP0234 Archim heat sink'
THICK = 1.5756636
BACK = 89.6
FACE = BACK-THICK
GOLD, TIN, DARK, CASE = '#e6bc62','#c6c9ca','#22232a','#353538'
MASK = '#126044'
DATA = json.loads((SRC/'read.json').read_text())
PART = {p['name']:p for p in DATA['parts']}
ROT = np.array([[0,0,-1],[-1,0,0],[0,1,0]])
OFFSET = np.array([FACE,31.126,269.215])


def xyz(x,y,z=0):
    return OFFSET + ROT @ [x,y,z]


def circles(path):
    text=path.read_text().replace('\n','')
    entities=dict(re.findall(r'#(\d+)\s*=\s*([^;]+);',text))
    def first(s):
        return entities[re.search(r'#(\d+)',s)[1]]
    for value in entities.values():
        if value.startswith('CIRCLE('):
            point=first(first(value))
            if point.count(',')==3:
                yield (*map(float,point.split('(')[2].split(')')[0].split(',')),
                       float(value.split(',')[-1][:-1]))


def extent(path):
    pts=re.findall(r"CARTESIAN_POINT\('',\(([^)]+)\)",path.read_text())
    v=np.array([s.split(',') for s in pts if s.count(',')==2],float)
    if path.name=='board.step':
        v=v[:8]
    return v.min(0),v.max(0)


drills=sorted(set((x,y,r) for x,y,z,r in circles(SRC/'package/board.step') if z==0))
low,high=extent(SRC/'package/board.step')
sink_file=PROD/'machined_parts/board_heatsink/Archim_board_heatsink.step'
a,b=extent(sink_file)
sink_size=(b-a)[[2,0,1]]
sink_pos=xyz(73.65,33.595,-THICK-4.75)


def verify():
    assert np.allclose(high-low,[104.14,102.87,THICK])
    assert np.allclose(sink_size,[8.5,55,13])
    chassis=next(PROD.glob('machined_parts/electronics_chassis/*touch*/*.step'))
    seats=np.array([(u,v) for u,v,w,r in circles(chassis)
                    if abs(w-98.6)<.001 and abs(r-1.5)<.001 and 280<v<390])
    mount=np.array([xyz(x,y)[1:] for x,y,r in drills if abs(r-1.5)<.001])
    def errors(pos):
        return np.linalg.norm(pos[:,None]-seats,axis=2).min(axis=1)
    assert errors(mount+1).max()>1
    assert len(mount)==len(seats)==4 and errors(mount).max()<.027
    print('PCB seats',mount.tolist(),'case',seats.tolist(),'errors',errors(mount))
    # The Altium pad records include the pad number, net index and X,Y in 0.1 microinch.
    raw=(PROD/'electronics/Archim/Archim.PcbDoc').read_bytes()
    nets=re.findall(rb'\|NAME=([^|]+)\|VISIBLE=TRUE\|COLOR=',raw)
    pins={}
    for match in re.finditer(b'\x4a\x0c\x00',raw):
        i=match.start()+13
        x,y=np.array(struct.unpack_from('<ii',raw,i))*.00000254
        for key,(u,v) in PADS.items():
            if abs(x-u)+abs(y-v)<.0001:
                pins[key]=(chr(raw[i-37]),nets[struct.unpack_from('<H',raw,i-10)[0]].decode())
    for ref,names in [('J3',['VMOT_IN','GND','VPWR_IN','GND','VBED_IN','GND']),
                      ('J2',['NetC17_2','VPWR'])]:
        for j,name in enumerate(names,1):
            assert pins[ref+'.'+str(j)]==(str(j),name)
    print(pins)


PADS={'J3.'+str(i+1):(131.080002,73.214992+i*5.08) for i in range(6)}
PADS.update({'J2.1':(38.4556,102.743),'J2.2':(40.9956,102.743)})


def fitments():
    with next(SRC.glob('*BOM.txt')).open(encoding='cp1252') as f:
        skip={ref for row in csv.reader(f,delimiter='\t') if len(row)>7 and row[7]=='DNI' for ref in row[0].split(', ')}
    with next(SRC.glob('*csv')).open(encoding='cp1252') as f:
        for _ in range(13):
            next(f)
        for row in csv.reader(f):
            if row and row[0] not in skip and not row[0].startswith('FD'):
                yield row[0],row[3]


def population():
    # Each entry is a solid centre, extents in board coordinates, finish and shape.
    for ref,foot in fitments():
        part=PART[ref]
        transform=np.array(part['transform'])
        x,y=transform[:2,3]
        rot=transform[:2,:2]
        # These two land patterns reference the final pin instead of the centroid.
        if ref in ('P1','J20'):
            x-=(3 if ref=='P1' else 11)*1.27
            y-=1.27
        pieces=[]
        def add(u,v,h,w,d,t,c=DARK,shape='box'):
            dx,dy=rot@[u,v]
            a,b=abs(rot)@[w,d]
            pieces.append(((x+dx,y+dy,h+t/2),(a,b,t),c,shape))
        def can(u,v,h,d,t,c):
            add(u,v,h,d,d,t,c,'round')
        def chip(w,d,t,pins,pitch,quad=False):
            add(0,0,.1,w,d,t-.1)
            can(.5-w/2,d/2-.5,t,.45,.03,'#575655')
            for sign in [-1,1]:
                for i in range(pins):
                    k=(i-(pins-1)/2)*pitch
                    lead=.45 if ref=="U10" else .6
                    add(sign*(w/2+lead/2),k,0,lead,pitch*.52,t*.45,TIN)
                    if quad:
                        add(k,sign*(d/2+.3),0,pitch*.52,.6,t*.45,TIN)
        def header(cols,rows=1,pitch=2.54,height=8):
            span=cols*pitch
            add(0,0,0,span,rows*pitch,2)
            if rows==1 or ref in ('J12','J13','J28'):
                depth=5.6 if rows==1 else 8.7
                for sign in [-1,1]:
                    add(sign*(span/2+.4),0,0,.8,depth,height+.5)
                    add(0,sign*(depth/2-.35),0,span,.7,height+.5)
                add(0,-depth/2-.3,2,3,.6,3,CASE)
            for i in range(cols):
                for j in range(rows):
                    base=0 if ref=="J4" else -3
                    add((i-(cols-1)/2)*pitch,(j-(rows-1)/2)*pitch,base,
                        .62,.62,height+.5-base,GOLD)
        if ref=='J8':
            rot=-rot
            x-=1.2789
            # USB B, folded shield around the rear opening and insulator tongue.
            add(0,-5,.4,11.2,5,10.1,CASE)
            for u in (-1.27,1.27):
                for v in (-4,-6):
                    add(u,v,-3,.55,.55,3.4,TIN)
            for s in [-1,1]:
                add(5.8*s,-.25,0,.4,14.5,10.9,TIN)
                add(0,-.25,5.25+s*5.25,11.2,14.5,.4,TIN)
                add(s*6,-1.2789,-3,.4,2,3,TIN)
                for h in [4.2,6.35]:
                    add(s*1.25,2,h,.7,8,.22,GOLD)
            add(0,2,4.42,5.6,9,1.93,'#eee5d7')
        elif ref=='J18':
            rot=np.eye(2)
            # Short, open-backed microSD cage. The ESD network is just behind it.
            x,y=38.7,55.2
            add(0,0,0,7,11.7,.45)
            for s in [-1,1]:
                add(0,5.65*s,.45,7,.4,1.45,TIN)
                add(0,4.4*s,1.9,7,2.9,.22,TIN)
            add(1.4,0,1.9,4.2,5.9,.22,TIN)
            for i in range(8):
                add(.5,(i-3.5)*1.1,.45,6,.55,.22,GOLD)
        elif ref=='J3':
            # Right-angle opening in +board X, local -Y.
            add(0,1.1,0,31.902,2,8.3)
            for s in [-1,1]:
                add(s*15.55,-4.45,0,.8,9.1,8.3)
                add(0,-4.45,3.75+s*3.75,30.3,9.1,.8)
            for k in range(6):
                add((k-2.5)*5.08,0,-3,1,1,7,GOLD)
                add((k-2.5)*5.08,-4.5,3.65,1,9,1,GOLD)
        elif ref=='J1':
            add(0,0,0,52.146,8.534,2)
            for s in [-1,1]:
                add(s*25.65,0,2,.84,8.53,10)
                add(0,s*3.86,2,50.46,.81,10)
            for k in range(10):
                add((k-4.5)*5.08,0,-3,1,1,13,GOLD)
                add((k-4.5)*5.08,3.1,2,2,.7,10,CASE)
        elif ref=='J4':
            header(5,2,1.27,5)
        elif ref.startswith(('J','P')):
            if foot.startswith('HDR'):
                header(int(foot.split('X')[1].split('_')[0]),2)
            else:
                header(4 if '4POL' in foot else 3 if '543-02' in foot else 2)
        elif ref in ('F1','F2','F3'):
            add(0,0,0,19,7,3)
            for s in [-1,1]:
                add(s*6.73,0,3,3,4.3,4,TIN)
                for offset in (-1.7018,1.7018):
                    add(s*6.73,offset,-2,1,1,5,TIN)
                add(s*6.73,0,7,2,.75,7,GOLD)
            add(0,0,7,18,5.2,7,'#598aca' if ref=='F1' else '#ac6944')
            for s in [-1,1]:
                add(s*6.73,0,14,2,.75,.3,TIN)
        elif ref=='U11':
            chip(20,20,1.6,36,.5,True)
        elif 'QFN36' in foot:
            add(0,0,.08,5,6,.82)
            for s in [-1,1]:
                for i in range(10):
                    add(s*2.4,(i-4.5)*.5,0,.6,.25,.15,TIN)
                for i in range(8):
                    add((i-3.5)*.5,s*2.9,0,.25,.6,.15,TIN)
            can(-1.85,2.4,.9,.45,.03,CASE)
        elif foot.startswith('CAP-ELEC'):
            add(0,0,0,6.4,6.4,.9)
            can(0,0,.9,6.3,6.6,TIN)
            add(0,2,7.5,3.8,.6,.04,CASE)
        elif ref in ('S1','S2'):
            rot=np.eye(2)
            if ref=='S1':
                x=38.7
            add(0,0,0,4,5,2,TIN)
            can(0,0,2,2.6,1.2,DARK)
        elif ref=='L1':
            add(0,0,0,10,10,4,CASE)
            can(0,0,4,8,1,DARK)
        elif ref.startswith(('U','Q')) or foot=='SOT886':
            sizes={'U1':(4,5,1.7,4,1.27),'U9':(7.5,10.3,2.5,8,1.27),
                   'U12':(5.3,5.3,2,4,1.27),'U10':(3.5,3.5,1,7,.45),
                   'SOT669':(4.5,5.7,1,4,1.27),'U8':(1.6,1.6,1,3,.5),
                   'U19':(2,2,1,4,.5),'D27':(1.45,1, .6,3,.38),
                   'Q8':(1.2,1.6,.8,2,.65),'SOT26P285X140-6L':(1.6,2.8,1.1,3,.95)}
            chip(*sizes.get(ref,sizes.get(foot,(2.4,2.8,1.1,3,.8))))
        else:
            w,d,t=next((s for k,s in [('0201',(.6,.3,.3)),('0402',(1,.5,.4)),
                ('0603',(1.6,.8,.75)),('0805',(2,1.25,.6)),('1206',(3.2,1.6,.7)),
                ('1210',(3.2,2.5,2)),('SMA',(5,2.6,2)),('SMB',(5.4,3.6,2)),
                ('SMF',(3.6,1.8,1)),('923',(1,.4,.4)),('CRYS',(3.2,2.5,.9))]
                if k in foot),(2,1.2,.85))
            colour='#bf9871' if ref.startswith('C') else TIN if ref=='X1' else DARK
            if 'LED' in foot:
                colour='#fff1b4'
            add(0,0,0,.64*w,d,t,colour)
            for s in [-1,1]:
                add(s*.41*w,0,0,.18*w,d,t,TIN)
        yield ref,foot,pieces
