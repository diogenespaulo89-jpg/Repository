"""Estudio de render das maquetes. Uso: python -I studio.py cena.json
A cena aponta para um arquivo exportado (--built) e descreve camera, estilo e afastamentos."""
import bpy, json, sys, base64, math, time
import numpy as np
from mathutils import Matrix, Vector
from bpy_extras.object_utils import world_to_camera_view

cfg = json.load(open(sys.argv[-1]))
R = np.random.default_rng(cfg.get('seed', 7))

def lin(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple(x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in c) + (1.,)

bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
S.render.engine = 'CYCLES'
S.cycles.device = 'CPU'
S.cycles.samples = cfg.get('samples', 96)
S.cycles.use_adaptive_sampling = True
S.cycles.adaptive_threshold = cfg.get('noise', .02)
S.cycles.use_denoising = True
S.cycles.max_bounces = 8; S.cycles.transparent_max_bounces = 24
S.cycles.caustics_reflective = False; S.cycles.caustics_refractive = False
S.render.resolution_x, S.render.resolution_y = cfg['res']
S.render.film_transparent = bool(cfg.get('transparent'))
S.view_settings.view_transform = cfg.get('view', 'Khronos PBR Neutral')
S.view_settings.exposure = cfg.get('exposure', 0)
S.render.image_settings.file_format = 'PNG'
S.render.image_settings.color_mode = 'RGBA' if cfg.get('transparent') else 'RGB'

# ---------- materiais ----------
mats = {}
def node_mat(name):
    m = bpy.data.materials.new(name); m.use_nodes = True
    return m, m.node_tree.nodes, m.node_tree.links

def plastic(hexc, rough=.52, grain=0.0, bump=.02):
    k = ('p', hexc, rough, grain, bump)
    if k in mats: return mats[k]
    m, n, l = node_mat(str(k)); b = n['Principled BSDF']
    b.inputs['Roughness'].default_value = rough
    b.inputs['Base Color'].default_value = lin(hexc)
    tc = n.new('ShaderNodeTexCoord')
    if grain:
        mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.02, .55, .55)
        nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.0; nz.inputs['Detail'].default_value = 5
        mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'
        c = lin(hexc); mx.inputs[6].default_value = tuple(x*(1-grain) for x in c[:3])+(1,); mx.inputs[7].default_value = tuple(min(1, x*(1+grain)) for x in c[:3])+(1,)
        l.new(tc.outputs['Object'], mp.inputs[0]); l.new(mp.outputs[0], nz.inputs['Vector']); l.new(nz.outputs[0], mx.inputs[0]); l.new(mx.outputs[2], b.inputs['Base Color'])
    if bump:
        nz2 = n.new('ShaderNodeTexNoise'); nz2.inputs['Scale'].default_value = 2.2; nz2.inputs['Detail'].default_value = 3
        bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump*4; bp.inputs['Distance'].default_value = .05
        l.new(tc.outputs['Object'], nz2.inputs['Vector']); l.new(nz2.outputs[0], bp.inputs['Height']); l.new(bp.outputs[0], b.inputs['Normal'])
    mats[k] = m; return m

def acrylic(tint='#9fb6bd', opacity=.35, rough=.02):
    k = ('g', tint, opacity)
    if k in mats: return mats[k]
    m, n, l = node_mat(str(k)); n.remove(n['Principled BSDF']); out = n['Material Output']
    t = n.new('ShaderNodeBsdfTransparent'); c = lin(tint); t.inputs[0].default_value = tuple(1-(1-x)*opacity for x in c[:3])+(1,)
    g = n.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value = rough; g.inputs[0].default_value = (1, 1, 1, 1)
    f = n.new('ShaderNodeFresnel'); f.inputs[0].default_value = 1.49
    ge = n.new('ShaderNodeNewGeometry'); mu = n.new('ShaderNodeMath'); mu.operation = 'MULTIPLY_ADD'; mu.inputs[1].default_value = -1; mu.inputs[2].default_value = 1; l.new(ge.outputs['Backfacing'], mu.inputs[0]); m2 = n.new('ShaderNodeMath'); m2.operation = 'MULTIPLY'; l.new(f.outputs[0], m2.inputs[0]); l.new(mu.outputs[0], m2.inputs[1]); mx = n.new('ShaderNodeMixShader'); l.new(m2.outputs[0], mx.inputs[0]); l.new(t.outputs[0], mx.inputs[1]); l.new(g.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], out.inputs[0])
    mats[k] = m; return m

def foliage(hexc):
    k = ('f', hexc)
    if k in mats: return mats[k]
    m, n, l = node_mat(str(k)); b = n['Principled BSDF']; b.inputs['Roughness'].default_value = .8
    oi = n.new('ShaderNodeObjectInfo'); g = n.new('ShaderNodeNewGeometry'); hs = n.new('ShaderNodeHueSaturation')
    hs.inputs['Color'].default_value = lin(hexc); hs.inputs['Saturation'].default_value = .82
    mr = n.new('ShaderNodeMapRange'); mr.inputs[3].default_value = .72; mr.inputs[4].default_value = 1.3
    l.new(g.outputs['Random Per Island'], mr.inputs[0]); l.new(mr.outputs[0], hs.inputs['Value'])
    hr = n.new('ShaderNodeMapRange'); hr.inputs[3].default_value = .485; hr.inputs[4].default_value = .515
    l.new(oi.outputs['Random'], hr.inputs[0]); l.new(hr.outputs[0], hs.inputs['Hue']); l.new(hs.outputs[0], b.inputs['Base Color'])
    mats[k] = m; return m

# ---------- geometria ----------
def mesh_obj(name, P, F, mat, smooth_normals=None, col=None):
    me = bpy.data.meshes.new(name)
    me.vertices.add(len(P)); me.vertices.foreach_set('co', np.asarray(P, np.float32).ravel())
    F = np.asarray(F, np.int32)
    me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.ravel())
    me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(0, F.size, 3, dtype=np.int32))
    me.update(calc_edges=True); me.validate()
    if smooth_normals is not None:
        me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool))
        try: me.normals_split_custom_set_from_vertices([tuple(x) for x in smooth_normals])
        except Exception as e: print('normais', name, e)
    me.materials.append(mat)
    o = bpy.data.objects.new(name, me); S.collection.objects.link(o); return o

def tree_mesh(kind, seed):
    """Copa de arvore de maquetismo: tufos de espuma cobertos de flocos."""
    r = np.random.default_rng(seed); cl = []
    if kind == 'round':
        cl.append((np.array([0, 0, .64]), .27))
        for i in range(13):
            a = i*2.4+r.uniform(-.3, .3); e = r.uniform(-.55, 1.2); q = .23*r.uniform(.8, 1.08)
            cl.append((np.array([math.cos(a)*math.cos(e)*q, math.sin(a)*math.cos(e)*q, .62+math.sin(e)*.2]), r.uniform(.14, .2)))
    else:
        for i in range(9):
            z = .2+.72*i/8; cl.append((np.array([0, 0, z])+r.normal(0, .015, 3), .25*(1-z)+.06))
    n = 9000; w = np.array([c[1]**2 for c in cl]); w /= w.sum(); j = r.choice(len(cl), n, p=w)
    C0 = np.array([c[0] for c in cl])[j]; Rd = np.array([c[1] for c in cl])[j][:, None]
    d = r.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; p = C0+d*Rd*r.uniform(.9, 1.1, (n, 1))
    a = r.normal(size=(n, 3)); a -= (a*d).sum(1)[:, None]*d*.6; a /= np.linalg.norm(a, axis=1)[:, None]; b = np.cross(d, a); b /= np.linalg.norm(b, axis=1)[:, None]+1e-9
    s = r.uniform(.013, .026, (n, 1)); Q = np.empty((3*n, 3)); Q[0::3] = p+a*s; Q[1::3] = p-a*s*.5+b*s*.9; Q[2::3] = p-a*s*.5-b*s*.9
    P = [Q]; F = [np.arange(3*n).reshape(-1, 3)]; k = 3*n; th = np.linspace(0, math.pi, 7); ph = np.linspace(0, 2*math.pi, 11)[:-1]
    for c, rad in cl:   # nucleo que fecha a copa
        g = np.array([[math.sin(t)*math.cos(f), math.sin(t)*math.sin(f), math.cos(t)] for t in th for f in ph])*rad*.95+c; P.append(g)
        for i in range(6):
            for m in range(10):
                q = k+i*10+m; q2 = k+i*10+(m+1) % 10; F.append(np.array([[q, q+10, q2+10], [q, q2+10, q2]]))
        k += len(g)
    return np.concatenate(P), np.concatenate(F)

_tree = {}
def add_tree(x, y, z, h, w=None, kind='round', color='#5f7f3f', trunk='#6b4a32'):
    w = w or h*.78; v = int(R.integers(4)); key = (kind, v, color)
    if key not in _tree:
        P, F = tree_mesh(kind, 100+v+(10 if kind != 'round' else 0)); o = mesh_obj(f'arvore_{key}', P, F, foliage(color)); _tree[key] = o.data; bpy.data.objects.remove(o)
    o = bpy.data.objects.new('copa', _tree[key]); S.collection.objects.link(o)
    o.matrix_world = Matrix.Translation((x, y, z)) @ Matrix.Rotation(R.uniform(0, 6.28), 4, 'Z') @ Matrix.Diagonal((w, w, h, 1))
    bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=h*.035, radius2=h*.018, depth=h*.55, location=(x, y, z+h*.27)); bpy.context.object.data.materials.append(plastic(trunk, .8, 0, 0))

def grass(P, F, height, density, color, limit=90000):
    """Fibras curtas sobre as faces viradas para cima."""
    a, b, c = P[F[:, 0]], P[F[:, 1]], P[F[:, 2]]; nr = np.cross(b-a, c-a); ar = np.linalg.norm(nr, axis=1)/2
    up = (nr[:, 2]/(2*ar+1e-12)) > .7; a, b, c, ar = a[up], b[up], c[up], ar[up]
    if not len(ar): return
    n = int(min(limit, ar.sum()*density)); i = R.choice(len(ar), n, p=ar/ar.sum()); u = np.sqrt(R.random(n)); v = R.random(n)
    p = a[i]*(1-u)[:, None]+b[i]*(u*(1-v))[:, None]+c[i]*(u*v)[:, None]
    th = R.random(n)*6.283; wd = height*.16; d = np.c_[np.cos(th), np.sin(th), np.zeros(n)]*wd
    tip = p+np.c_[R.normal(0, .35*height, n), R.normal(0, .35*height, n), height*R.uniform(.6, 1.15, n)]
    Q = np.empty((3*n, 3)); Q[0::3] = p-d; Q[1::3] = p+d; Q[2::3] = tip
    mesh_obj('grama', Q, np.arange(3*n).reshape(-1, 3), foliage(color))

def hedge(P, F, color, flake=.55, density=26):
    a, b, c = P[F[:, 0]], P[F[:, 1]], P[F[:, 2]]; nr = np.cross(b-a, c-a); ar = np.linalg.norm(nr, axis=1)/2; nn = nr/(2*ar[:, None]+1e-12)
    ok = nn[:, 2] > -.5; a, b, c, ar, nn = a[ok], b[ok], c[ok], ar[ok], nn[ok]
    n = int(min(120000, ar.sum()*density)); i = R.choice(len(ar), n, p=ar/ar.sum()); u = np.sqrt(R.random(n)); v = R.random(n)
    p = a[i]*(1-u)[:, None]+b[i]*(u*(1-v))[:, None]+c[i]*(u*v)[:, None]+nn[i]*R.uniform(-.12, .3, (n, 1))
    d = nn[i]+R.normal(0, .5, (n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]
    t = R.normal(size=(n, 3)); t -= (t*d).sum(1)[:, None]*d*.6; t /= np.linalg.norm(t, axis=1)[:, None]; q = np.cross(d, t); q /= np.linalg.norm(q, axis=1)[:, None]+1e-9
    s_ = R.uniform(.5, 1., (n, 1))*flake; Q = np.empty((3*n, 3)); Q[0::3] = p+t*s_; Q[1::3] = p-t*s_*.5+q*s_*.9; Q[2::3] = p-t*s_*.5-q*s_*.9
    mesh_obj('cerca', Q, np.arange(3*n).reshape(-1, 3), foliage(color))

def load(built):
    d = json.load(open(built)); shp = {}
    for k, s in d['shapes'].items():
        g = lambda f, t: np.frombuffer(base64.b64decode(s[f]), t)
        shp[k] = (g('positions', '<f4').reshape(-1, 3), g('normals', '<f4').reshape(-1, 3), g('indices', '<u4').reshape(-1, 3).astype(np.int64))
    out = []
    for b in d['bodies']:
        P, N, F = shp[b['shape']]; M = np.array(b['matrix'], float).reshape(4, 4)
        if abs(M[3, :3]).sum() > 1e-9 or abs(M[:3, 3]).sum() < 1e-12: M = M.T
        P2 = P@M[:3, :3].T+M[:3, 3]; N2 = N@M[:3, :3].T
        if np.linalg.det(M[:3, :3]) < 0: F = F[:, ::-1]
        out.append(dict(id=b['id'], P=P2, N=N2, F=F, color=b.get('color') or '#cccccc', material=b.get('material') or ''))
    return out

def match(name, pats): return any(p.lower() in name.lower() for p in pats)

bodies = load(cfg['built']); show = cfg.get('show'); hide = cfg.get('hide', [])
kept = []; diagram = cfg.get('style') == 'diagram'
for b in bodies:
    i = b['id']
    if show and not match(i, show): continue
    if match(i, hide): continue
    xr = cfg.get('xrange'); xm = float(b['P'][:, 0].min()+b['P'][:, 0].max())/2
    if xr and not xr[0] <= xm <= xr[1]: continue
    off = np.zeros(3)
    for pat, v in cfg.get('explode', []):
        if match(i, [pat]): off = off+np.array(v, float)
    for x0, x1, v, rz in cfg.get('arrange', []):
        if x0 <= xm <= x1:
            c = np.array([(x0+x1)/2, 0, 0.]); a = math.radians(rz); Rz = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1.]])
            b['P'] = (b['P']-c)@Rz.T+np.array(v, float); b['N'] = b['N']@Rz.T; break
    b['P'] = b['P']+off; b['off'] = off; kept.append(b)
    rule = {}
    for pat, r in cfg.get('look', []):
        if match(i, [pat]): rule = {**rule, **r}
    col = rule.get('color', b['color']); kind = rule.get('kind'); mt = b['material'].lower()
    if not kind: kind = 'glass' if 'acryl' in mt or 'glass' in mt else 'plastic'
    if kind == 'skip': continue
    if kind == 'tree':
        lo, hi = b['P'].min(0), b['P'].max(0); c = (lo+hi)/2
        add_tree(c[0], c[1], lo[2]+rule.get('sink', 0), hi[2]-lo[2]-rule.get('sink', 0), max(hi[0]-lo[0], hi[1]-lo[1])*rule.get('wide', 1.0), rule.get('shape', 'round'), col); continue
    if cfg.get('ghost') is not None and not match(i, cfg['ghost']):
        kind = 'plastic' if kind != 'glass' else 'glass'; col = ('#d3dde0' if 'acryl' in mt else cfg.get('ghost_color','#e4ded2')) if kind == 'plastic' else '#dfe6e8'; rule = {**rule, 'grain': 0, 'opacity': .25}
    m = foliage(col) if kind == 'hedge' else acrylic(col, rule.get('opacity', .4), rule.get('rough', .02)) if kind == 'glass' else plastic(col, rule.get('rough', .55), rule.get('grain', 0), 0 if diagram else rule.get('bump', .02))
    mesh_obj(i, b['P'], b['F'], m, b['N'])
    if kind == 'hedge': hedge(b['P'], b['F'], col)
    if kind == 'grass': grass(b['P'], b['F'], rule.get('height', 1.0), rule.get('density', 6), col, rule.get('limit', 90000))
allP = np.concatenate([b['P'] for b in kept]); lo, hi = allP.min(0), allP.max(0); C = (lo+hi)/2; size = float(np.linalg.norm(hi-lo))
print('corpos', len(kept), 'caixa', lo.round(1), hi.round(1))

# ---------- palco ----------
floor = cfg.get('floor', '#FBF3E2'); zf = float(cfg.get('floor_z', lo[2]))
if not cfg.get('transparent') and cfg.get('stage', True):
    r = size*14
    bpy.ops.mesh.primitive_plane_add(size=r, location=(C[0], C[1], zf-.02)); bpy.context.object.data.materials.append(plastic(floor, .75, 0, 0))
elif cfg.get('shadow'):
    bpy.ops.mesh.primitive_plane_add(size=size*8, location=(C[0], C[1], zf-.02)); bpy.context.object.is_shadow_catcher = True
W = bpy.data.worlds.new('w'); S.world = W; W.use_nodes = True
W.node_tree.nodes['Background'].inputs[0].default_value = lin(cfg.get('sky', floor)); W.node_tree.nodes['Background'].inputs[1].default_value = cfg.get('ambient', .75)

az, el = map(math.radians, cfg['camera'].get('angle', [-35, 28]))   # azimute 0 = frente (-Y)
def direction(a, e): return Vector((math.sin(a)*math.cos(e), -math.cos(a)*math.cos(e), math.sin(e)))
def lamp(a, e, dist, sz, power, color='#ffffff'):
    L = bpy.data.lights.new('l', 'AREA'); L.size = sz*size; L.energy = power*size*size*4*math.pi/10; L.color = lin(color)[:3]
    o = bpy.data.objects.new('l', L); S.collection.objects.link(o); d = direction(a, e); o.location = Vector(C)+d*dist*size; o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
k = cfg.get('light', 1.0)
lamp(az+math.radians(cfg.get('key_side', -55)), math.radians(cfg.get('key_height', 48)), 2.2, cfg.get('key_size', .7), 9.0*k, '#fffaf4')
lamp(az+math.radians(70), math.radians(30), 2.6, 1.6, 2.6*k, '#eaf0ff')
lamp(az+math.radians(180), math.radians(42), 2.4, 1.0, 3.0*k, '#fffdf9')

# ---------- camera ----------
cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); S.collection.objects.link(co); S.camera = co
prumo = bool(cfg['camera'].get('prumo'))      # verticais paralelas: camera na horizontal, altura pelo deslocamento da lente
d = direction(az, 0 if prumo else el); co.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
cam.clip_end = size*60; cam.clip_start = size*.005
fit = cfg['camera'].get('fit', 1.06); tgt = Vector(cfg['camera'].get('target', list(C)))
box = cfg['camera'].get('box'); pts = np.array([[x, y, z] for x in (box[0], box[3]) for y in (box[1], box[4]) for z in (box[2], box[5])], float) if box else allP
asp = S.render.resolution_x/S.render.resolution_y
Rm = np.array(co.rotation_euler.to_matrix()); q = (pts-np.array(tgt))@Rm
if cfg['camera'].get('ortho'):
    cam.type = 'ORTHO'; cx = (q[:, 0].min()+q[:, 0].max())/2; cy = (q[:, 1].min()+q[:, 1].max())/2
    w = (q[:, 0].max()-q[:, 0].min())*fit; h = (q[:, 1].max()-q[:, 1].min())*fit; cam.ortho_scale = max(w, h*asp) if asp >= 1 else max(h, w/asp)
    co.location = tgt+Vector(Rm@np.array([cx, cy, 0]))+d*size*3
else:
    cam.lens = cfg['camera'].get('lens', 70); cam.sensor_width = 36
    tx = 18/cam.lens; ty = tx/asp
    if asp < 1: ty = 18/cam.lens; tx = ty*asp
    cx = cy = 0.; dist = size*2; sy0 = 0.
    if prumo:
        my = (q[:, 1].min()+q[:, 1].max())/2      # altura contada a partir do meio do assunto
        for _ in range(80):
            cy = my+dist*math.tan(el); zz = dist-q[:, 2]; X = (q[:, 0]-cx)/zz; Y = (q[:, 1]-cy)/zz
            cx += (X.min()+X.max())/2*dist*.8; s = max((X.max()-X.min())/2/tx, (Y.max()-Y.min())/2/ty)*fit; dist *= (s-1)*.8+1
        sy0 = (Y.min()+Y.max())/2*cam.lens/36
    for _ in range(0 if prumo else 40):
        zz = dist-q[:, 2]; X = (q[:, 0]-cx)/zz; Y = (q[:, 1]-cy)/zz
        cx += (X.min()+X.max())/2*dist*.8; cy += (Y.min()+Y.max())/2*dist*.8
        s = max((X.max()-X.min())/2/tx, (Y.max()-Y.min())/2/ty)*fit; dist *= (s-1)*.8+1
    co.location = tgt+Vector(Rm@np.array([cx, cy, 0]))+d*dist
    if cfg['camera'].get('fstop'):
        cam.dof.use_dof = True; cam.dof.aperture_fstop = cfg['camera']['fstop']
        f = cfg['camera'].get('focus'); fp = Vector(f) if f else tgt
        cam.dof.focus_distance = (co.location-fp).dot(d)
sh = cfg['camera'].get('shift'); 
if sh: cam.shift_x, cam.shift_y = sh
if prumo: cam.shift_y += sy0
bpy.context.view_layer.update()

# ---------- pontos para as chamadas do desenho ----------
def project(p):
    v = world_to_camera_view(S, co, Vector(p)); return [round(v.x, 5), round(1-v.y, 5)]
anch = {}
for b in kept:
    pr = np.array([project(p) for p in b['P'][::max(1, len(b['P'])//160)]])
    anch[b['id']] = dict(center=project((b['P'].min(0)+b['P'].max(0))/2), box=[*pr.min(0).round(5).tolist(), *pr.max(0).round(5).tolist()], home=project((b['P'].min(0)+b['P'].max(0))/2-b['off']))
json.dump(anch, open(cfg['out'].rsplit('.', 1)[0]+'.pts.json', 'w'))
S.render.filepath = cfg['out']; t = time.time(); bpy.ops.render.render(write_still=True); print('render s', round(time.time()-t, 1), cfg['out'])
