# Parafusos visiveis no 3D (Rodrigo 2026-11-30: "o cliente pensa que nao existem parafusos").
# 1) Furos que existem no modelo do Fusion -> cabeca sextavada + anilha em cada saida visivel.
# 2) Produtos sem furos no Fusion -> parafusos nas unioes de lado entre perfis (perna/travessa).
# Nunca no tampo: so saidas horizontais (dos lados); nada virado para cima ou para baixo.
import numpy as np

def _prism(c, ax, R, h, n=6, rot=0.0):
    """Prisma de n lados com base em c, eixo ax (unitario), raio R, altura h. Devolve P,N,I."""
    ax = np.asarray(ax, float); ax /= np.linalg.norm(ax)
    t = np.cross(ax, [0, 1, 0]) if abs(ax[1]) < 0.9 else np.cross(ax, [1, 0, 0]); t /= np.linalg.norm(t)
    b = np.cross(ax, t)
    ang = rot + np.arange(n) * 2 * np.pi / n
    ring = [np.asarray(c) + R * (np.cos(a) * t + np.sin(a) * b) for a in ang]
    top = [p + h * ax for p in ring]
    P = []; N = []; I = []
    def quad(q, nr):
        k = len(P); P.extend([list(map(float, p)) for p in q]); N.extend([list(map(float, nr))] * 4); I.extend([k, k + 1, k + 2, k, k + 2, k + 3])
    for i in range(n):
        j = (i + 1) % n
        nr = np.cross(ring[j] - ring[i], ax); nr /= np.linalg.norm(nr)
        q = [ring[i], ring[j], top[j], top[i]]
        if np.dot(np.cross(q[1] - q[0], q[2] - q[0]), nr) < 0: q = q[::-1]
        quad(q, nr)
    for cap, nr in ((top, ax), (ring, -ax)):
        cc = np.mean(cap, 0); k = len(P)
        P.append(list(map(float, cc))); N.append(list(map(float, nr)))
        for p in cap: P.append(list(map(float, p))); N.append(list(map(float, nr)))
        for i in range(n):
            a, b2 = k + 1 + i, k + 1 + (i + 1) % n
            tri = [k, a, b2]
            if np.dot(np.cross(np.array(P[a]) - P[k], np.array(P[b2]) - P[k]), nr) < 0: tri = [k, b2, a]
            I.extend(tri)
    return P, N, I

def _star(c, ax, ro, ri, h, n=6):
    """Estrela (impressao torx) plana, n pontas, sobre c no eixo ax."""
    ax = np.asarray(ax, float); ax /= np.linalg.norm(ax)
    t = np.cross(ax, [0, 1, 0]) if abs(ax[1]) < 0.9 else np.cross(ax, [1, 0, 0]); t /= np.linalg.norm(t)
    b = np.cross(ax, t); top = np.asarray(c) + ax * h
    P = [list(map(float, top))]; N = [list(map(float, ax))]; I = []
    for i in range(2 * n):
        r = ro if i % 2 == 0 else ri; a = i * np.pi / n
        P.append(list(map(float, top + r * (np.cos(a) * t + np.sin(a) * b)))); N.append(list(map(float, ax)))
    for i in range(2 * n):
        p, q = 1 + i, 1 + (i + 1) % (2 * n); tri = [0, p, q]
        if np.dot(np.cross(np.array(P[p]) - P[0], np.array(P[q]) - P[0]), ax) < 0: tri = [0, q, p]
        I.extend(tri)
    return P, N, I

def hole(c, out, d):
    """Furo escareado sem parafuso (Rodrigo 2026-12-08: 'nao me importo que nao haja parafusos mas pelo menos os furos'):
    anel do escareado (cinza) + furo escuro no centro, rentes a face."""
    ring = _prism(c, out, d, 0.0006, n=24)
    core = _prism(c, out, d * 0.5, 0.0009, n=20)
    return ring, core

def fastener(c, out, d):
    """Parafuso de aglomerado, cabeca de embeber (rente ao perfil) com impressao torx.
    Devolve (geo da cabeca, geo da impressao)."""
    head = _prism(c, out, d, 0.0007, n=20)                 # cabeca rente a face (diametro 2d)
    rec = _star(c, out, d * 0.42, d * 0.24, 0.0010)        # impressao torx escura
    return head, rec

def _hidden(p, boxes, eps=0.002, skip=-1):
    for q, b in enumerate(boxes):
        if q == skip: continue
        if all(b[0][a] + eps < p[a] < b[1][a] - eps for a in range(3)): return True
    return False

def from_holes(bodies, rmax=0.012):
    """Furos do Fusion (eixos X/Y/Z do produto). bodies: lista de (w Nx3 m, n Nx3, idx).
    Devolve lista (ponto, normal_saida, diametro) com as duas saidas de cada furo."""
    out = []
    E = np.eye(3)
    for bi, (w, n, idx) in enumerate(bodies):
        used = np.zeros(len(w), bool)
        for a in range(3):
            if a == 1: continue                                   # furo vertical: nao se ve (tampo/chao)
            ax = E[a]
            sel = np.where((np.abs(n @ ax) < 0.1) & (np.abs(n).max(1) < 0.99) & ~used)[0]
            if len(sel) < 4: continue
            o = [q for q in range(3) if q != a]
            uv = w[sel][:, o]
            # agrupar no plano perpendicular ao eixo
            lab = -np.ones(len(sel), int); L = 0
            for i in range(len(sel)):
                if lab[i] >= 0: continue
                st = [i]; lab[i] = L
                while st:
                    k = st.pop(); dd = np.linalg.norm(uv - uv[k], axis=1)
                    for m in np.where((dd < rmax) & (lab < 0))[0]: lab[m] = L; st.append(m)
                L += 1
            for l in range(L):
                ids = sel[lab == l]
                if len(ids) < 4: continue
                p2 = w[ids][:, o]; c2 = p2.mean(0); rad = p2 - c2
                r = np.linalg.norm(rad, axis=1).mean()
                if r < 0.002 or r > rmax: continue
                n2 = n[ids][:, o]
                if np.mean(np.sum(n2 * rad, 1)) > 0: continue     # varao/aresta arredondada, nao furo
                ev = np.linalg.eigvalsh(n2.T @ n2 / len(ids))
                if ev[0] < 0.15: continue                          # normais nao dao a volta: nao e furo
                t = w[ids][:, a]
                c = np.zeros(3); c[o[0]], c[o[1]] = c2
                lo, hi = w[:, a].min(), w[:, a].max()
                for s, tt in ((1, t.max()), (-1, t.min())):
                    p = c.copy(); p[a] = tt
                    edge = hi if s > 0 else lo                       # embeber: a cabeca fica rente a face
                    if abs(edge - tt) < 0.008: p[a] = edge
                    out.append((p, ax * s, 2 * r, bi))
                used[ids] = True
    return out

def from_contacts(boxes, axes_long, minov=0.03):
    """Unioes de lado entre perfis retos com eixos compridos diferentes -> parafusos passantes."""
    res = []
    nb = len(boxes)
    for a in range(nb):
        for b in range(nb):
            if a == b: continue
            A, B = boxes[a], boxes[b]
            for k in (0, 2):
                if abs(A[1][k] - B[0][k]) > 0.0015: continue
                if axes_long[a] == axes_long[b]: continue
                o = [k2 for k2 in range(3) if k2 != k]
                lo = [max(A[0][q], B[0][q]) for q in o]; hi = [min(A[1][q], B[1][q]) for q in o]
                if min(h - l for l, h in zip(lo, hi)) < minov: continue
                du, dv = hi[0] - lo[0], hi[1] - lo[1]
                if du >= 0.08 and dv >= 0.08: uv = [(0.3, 0.7), (0.7, 0.3)]
                elif du >= 0.08: uv = [(0.25, 0.5), (0.75, 0.5)] if du > dv * 1.6 else [(0.5, 0.5)]
                elif dv >= 0.08: uv = [(0.5, 0.25), (0.5, 0.75)] if dv > du * 1.6 else [(0.5, 0.5)]
                else: uv = [(0.5, 0.5)]
                for fu, fv in uv:
                    p = [0, 0, 0]; p[o[0]] = lo[0] + fu * du; p[o[1]] = lo[1] + fv * dv
                    e0 = list(p); e0[k] = A[0][k]; e1 = list(p); e1[k] = B[1][k]
                    dneg = [0, 0, 0]; dneg[k] = -1; dpos = [0, 0, 0]; dpos[k] = 1
                    ta = A[1][k] - A[0][k]; tb = B[1][k] - B[0][k]
                    useA = ta < tb - 1e-4 or (abs(ta - tb) <= 1e-4 and abs(e0[k]) >= abs(e1[k]))
                    res.append((np.array(e0), np.array(dneg, float), 0.006) if useA else (np.array(e1), np.array(dpos, float), 0.006))
    return res

def build(items, boxes, ground=0.0, look="screw"):
    """Filtra saidas escondidas/duplicadas e devolve geometria (P,N,I) e numero de pecas."""
    keep = []
    for it in items:
        p, o, d = it[:3]; own = it[3] if len(it) > 3 else -1
        if p[1] < ground + 0.02: continue
        if _hidden(p + o * 0.004, boxes, skip=own): continue
        if any(np.linalg.norm(p - q) < 0.045 and np.dot(o, oo) > 0.9 for q, oo, _ in keep): continue
        keep.append((p, o, d))
    G = [[[], [], []], [[], [], []]]
    for p, o, d in keep:
        for g, (pp, nn, ii) in zip(G, (hole if look == "hole" else fastener)(p, o, d)):
            k = len(g[0]); g[0] += pp; g[1] += nn; g[2] += [x + k for x in ii]
    return [(g[0], g[1], None, g[2]) for g in G], len(keep)
