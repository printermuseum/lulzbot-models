"""Archim2 by UltiMachine, CERN OHL v1.2. See cern_ohl_v_1_2.md.
Modified 2027-01-01 by Printer Museum for display with independent packages and simplified artwork.
"""
import csv
import gzip
import json
import re
import struct
from collections import defaultdict
import manifold3d as mf
import numpy as np
import archim as pcb


def solids():
    groups=defaultdict(list)
    with (pcb.HERE/'packages.csv').open('w') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['ref','footprint','layout_model','source','width_mm','depth_mm','height_mm'])
        for ref,foot,parts in pcb.population():
            bounds=[]
            for p,size,c,kind in parts:
                if kind=='round':
                    body=mf.Manifold.cylinder(size[2],size[0]/2,quality=20,center=True)
                else:
                    body=mf.Manifold.cube(size,center=True)
                mesh=body.to_mesh()
                v=mesh.vert_properties[:,:3]+p
                groups[c].append((v,mesh.tri_verts))
                bounds.extend((v.min(0),v.max(0)))
            part=pcb.PART[ref]
            writer.writerow([ref,foot,part['model'],part['model_source'],*np.ptp(bounds,axis=0).round(3)])
    for c,items in groups.items():
        yield c,*join(items)


def join(items):
    p,t=zip(*items)
    offsets=np.cumsum([0]+[len(v) for v in p])
    return np.vstack(p),np.vstack([tri+i for tri,i in zip(t,offsets)]).astype('i')


def artwork():
    # Solder mask is the base. Reveal the routing under it in a lighter green.
    for layer in pcb.DATA['overlays']:
        name=layer['name']
        if name.startswith('Copper'):
            colour='#257954'
        elif name.startswith('Finish'):
            colour=pcb.GOLD
        elif name.startswith('Silkscreen'):
            colour='#f7f8ef'
        else:
            continue
        sign=1 if 'top' in name else -1
        z=(0 if sign==1 else -pcb.THICK)+sign*{'C':.015,'F':.033,'S':.052}[name[0]]
        items=[]
        for region in layer['areas']:
            rings=[np.array(v) for v in [region['outer'],*region['holes']]]
            if len(rings[0])<3 or rings[0][:,0].min()>pcb.high[0] or rings[0][:,0].max()<pcb.low[0]:
                continue
            rings=mf.CrossSection(rings).simplify(.045 if sign==1 else .085).to_polygons()
            if not rings:
                continue
            cells=mf.triangulate(rings)
            if not len(cells):
                continue
            p=np.rint(np.vstack(rings)*32)/32
            items.append((np.column_stack((p,np.full(len(p),z))),cells[:,::sign]))
        yield colour,*join(items)


def exact(p,tri):
    # Each rendered triangle uses its own geometric normal. Only share
    # corners whose coordinates and packed normals agree exactly.
    a,b,c=p.astype(float)[tri].transpose(1,0,2)
    normals=np.cross(b-a,c-a)
    norm=np.linalg.norm(normals,axis=1)
    good=norm>1e-10
    normals=normals[good]/norm[good,None]
    slots=np.rint(127*normals).astype(np.int64)+127
    key=tri[good].astype(np.int64)*2**24+(slots@[65536,256,1])[:,None]
    _,first,ids=np.unique(key.ravel(),return_index=True,return_inverse=True)
    order=np.argsort(first)
    pick=first[order]
    return p[tri[good].ravel()[pick]],normals[pick//3],np.argsort(order)[ids].reshape(-1,3)


def draw_meshes():
    # Keep indices local to each short block. Derive normals after float32 rounding.
    from itertools import chain
    for c,points,indices in chain(solids(),artwork(),marks()):
        points=(points@pcb.ROT.T+pcb.OFFSET).astype('<f4')
        for offset in range(0,len(indices),20000):
            t=indices[offset:offset+20000]
            p,n,t=exact(points,t)
            if len(t):
                yield c,p,n,t


def pack(path,step):
    import compact6
    compact6.omit=re.compile('^PCB (?!spacer )')
    g,data,_,measurements=compact6.pack(path,step)
    raw=bytearray(data[28+struct.unpack_from('<I',data,12)[0]:])
    node,=[n for n in g['nodes'] if n.get('name')==pcb.BOARD]
    mesh=g['meshes'][node['mesh']]
    # AS-PR0120 specifies black oxide for both HD-BT0137 and HD-WA0038.
    oxide=len(g['materials'])
    g['materials'].append(dict(name='Black oxide',pbrMetallicRoughness=dict(
        baseColorFactor=[.045,.048,.055,1],metallicFactor=.45,roughnessFactor=.48)))
    # All four spacers travel with the board tile.
    for item in g['nodes']:
        if 'mesh' in item and item.get('name','').startswith(('HD-BT0137 Archim','HD-WA0038 Archim')):
            for pr in g['meshes'][item['mesh']]['primitives']:
                pr['material']=oxide
        if item.get('name','').startswith('PCB spacer '):
            mesh['primitives'].extend(g['meshes'][item['mesh']]['primitives'])
            item.clear()
    def put(arr,kind,code):
        view=dict(buffer=0,byteOffset=len(raw),byteLength=arr.nbytes)
        acc=dict(bufferView=len(g['bufferViews']),componentType=code,count=len(arr),type=kind)
        if code==5120:
            view.update(byteStride=4,target=34962)
            acc.update(normalized=True)
        if code==5126:
            acc.update(min=arr.min(0).tolist(),max=arr.max(0).tolist())
        g['bufferViews'].append(view)
        g['accessors'].append(acc)
        raw.extend(arr.tobytes())
        raw.extend(bytes(-len(raw)%4))
        return len(g['accessors'])-1
    palette={}
    for colour,p,n,t in draw_meshes():
        if colour not in palette:
            palette[colour]=len(g['materials'])
            metal=colour in (pcb.TIN,pcb.GOLD)
            rgba=[(k/255)**2.2 for k in bytes.fromhex(colour[1:])]+[1]
            g['materials'].append(dict(name='Archim '+colour,pbrMetallicRoughness=dict(
                baseColorFactor=rgba,metallicFactor=.38 if metal else 0,roughnessFactor=.44 if metal else .7)))
        normals=np.zeros((len(n),4),'i1')
        normals[:,:3]=np.rint(n*127)
        assert t.max()<65536
        attrs=dict(POSITION=put(p,'VEC3',5126),NORMAL=put(normals,'VEC3',5120))
        mesh['primitives'].append(dict(attributes=attrs,material=palette[colour],
            indices=put(t.astype('<u2').ravel(),'SCALAR',5123)))
    # Include the laminate, mounting bores, spacers, attributes and primitive records.
    board=bytearray(json.dumps(mesh).encode())
    for pr in mesh['primitives']:
        for i in [pr['indices'],*pr['attributes'].values()]:
            a=g['accessors'][i]
            view=g['bufferViews'][a['bufferView']]
            k=view['byteOffset']
            board.extend(json.dumps([a,view]).encode())
            board.extend(raw[k:k+view['byteLength']])
    size=len(gzip.compress(board,mtime=0))
    print('Archim board',size)
    assert size<2000000
    raw=share_buffers(g,raw)
    g['buffers'][0]['byteLength']=len(raw)
    g['asset']['copyright']+=' / Archim2 by UltiMachine, CERN OHL v1.2, modified 2027-01-01 by Printer Museum'
    meta=json.dumps(g,separators=(',',':')).encode()
    meta+=b' '*(-len(meta)%4)
    result=struct.pack('<4sIII4s',b'glTF',2,len(meta)+len(raw)+28,len(meta),b'JSON')+meta+struct.pack('<I4s',len(raw),b'BIN\0')+raw
    packed=compress(result)
    print(len(packed),'bytes')
    return g,result,packed,measurements

def marks():
    # Small stencil marks on the processor and drivers, from the component list.
    glyphs={
        'A':'2557555','T':'7222222','S':'7447117','M':'5775555',
        '3':'7117117','X':'5552555','8':'7557557','E':'7447447',
        'C':'7444447','2':'7117447','1':'2622227','0':'7555557',
    }
    for ref,words,h,unit in [('U11',['ATSAM','3X8EA'],1.62,.57)]+[
            ('U'+str(i),['TMC','2130'],.92,.105) for i in range(13,18)]:
        x,y=np.array(pcb.PART[ref]['transform'])[:2,3]
        items=[]
        for j,line in enumerate(words):
            for i,char in enumerate(line):
                for row,bits in enumerate(glyphs[char]):
                    for col in range(3):
                        if int(bits)&(4>>col):
                            a=x+(i*4+col-len(line)*2+.5)*unit
                            b=y+(7.5-row-9*j)*unit
                            points=np.array([[a,b,h],[a+unit,b,h],[a+unit,b+unit,h],[a,b+unit,h]])
                            items.append((points,np.array([[0,1,2],[0,2,3]])))
        yield '#a8a498',*join(items)


def share_buffers(g,raw):
    """Reuse identical buffer ranges without changing any coordinates or indices."""
    from hashlib import sha256
    packed=bytearray()
    offsets={}
    for view in g['bufferViews']:
        start=view['byteOffset']
        chunk=raw[start:start+view['byteLength']]
        key=sha256(chunk).digest()
        if key not in offsets:
            offsets[key]=len(packed)
            packed.extend(chunk)
            packed.extend(bytes(-len(packed)%4))
        view['byteOffset']=offsets[key]
        assert chunk==packed[view['byteOffset']:view['byteOffset']+len(chunk)]
    return packed


def compress(data):
    # libdeflate writes a standard gzip member. Verify it with the standard library.
    import ctypes as c
    try:
        lib=c.CDLL('libdeflate.so.0')
    except OSError:
        return gzip.compress(data,compresslevel=9,mtime=0)
    alloc=lib.libdeflate_alloc_compressor
    alloc.argtypes=[c.c_int]
    alloc.restype=c.c_void_p
    release=lib.libdeflate_free_compressor
    release.argtypes=[c.c_void_p]
    release.restype=None
    write=lib.libdeflate_gzip_compress
    write.argtypes=[c.c_void_p,c.c_char_p,c.c_size_t,c.c_void_p,c.c_size_t]
    write.restype=c.c_size_t
    compressor=alloc(12)
    if not compressor:
        raise MemoryError()
    try:
        buf=c.create_string_buffer(len(data))
        n=write(compressor,data,len(data),buf,len(buf))
        packed=buf[:n]
        assert n and gzip.decompress(packed)==data
        return packed
    finally:
        release(compressor)
