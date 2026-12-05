# gera site/cfg/<id>.json a partir de products5.json
# Cada produto tem ate 3 formas de instalacao (Rodrigo 2026-11-28): sem fixacao, chumbada, bucha segmentada (sempre com base de betao).
# A forma "nativa" (mode) e a do desenho do Fusion; as outras sao geradas aqui.
# Listas de caixas [x0,x1,y0,y1,z0,z1] em metros: cov (betao, fixo), fixS (aco fixo no chao), mov (plastico que desce com o produto), movS (aco que desce com o produto)
import json, os
os.makedirs('cfg', exist_ok=True)
R = 0.006

def bucha_native(p):
    cov = [[f[0], f[1], -0.3, -0.002, f[2], f[3]] for f in p['fp']]
    fixS = [[h[0]-R, h[0]+R, -0.09, 0.012, h[1]-R, h[1]+R] for h in p.get('holes', [])]
    return dict(key='b', label='Bucha + base de betão', anim='b', native=True, steps=p['steps'], req=p['req'],
                zoom=p.get('zoom'), dropAt=2, fixAt=1, geo=dict(cov=cov, fixS=fixS, mov=[], movS=[]))

def chumbada_native(p):
    mov, cov = [], []
    for f in p['fp']:
        cx, cz = (f[0]+f[1])/2, (f[2]+f[3])/2
        B = p.get('bury', 0.4)   # profundidade enterrada (Fusion manda)
        mov.append([f[0], f[1], 0.01-B, 0, f[2], f[3]]); cov.append([cx-0.15, cx+0.15, -B, -0.002, cz-0.15, cz+0.15])
    return dict(key='c', label='Chumbada', anim='c', native=True, steps=p['steps'], req=p['req'], dropAt=1,
                geo=dict(cov=cov, fixS=[], mov=mov, movS=[]))

def chumbada_from_feet(p):
    # produto com pes metalicos ja furados: covas debaixo de cada pe e varao roscado chumbado em cada furo
    cov = []
    for f in p['fp']:
        cx, cz = (f[0]+f[1])/2, (f[2]+f[3])/2
        hx, hz = max((f[1]-f[0])/2, 0.15), max((f[3]-f[2])/2, 0.15)
        cov.append([cx-hx, cx+hx, -0.4, -0.002, cz-hz, cz+hz])
    movS = [[h[0]-R, h[0]+R, -0.32, 0.03, h[1]-R, h[1]+R] for h in p['holes']]
    n, nh, m = len(p['fp']), len(p['holes']), p.get('bolt', 'M10')
    size = '%d x %d cm' % (round((cov[0][1]-cov[0][0])*100), round((cov[0][5]-cov[0][4])*100))
    return dict(key='c', label='Chumbada', anim='c', native=False, dropAt=1, geo=dict(cov=cov, fixS=[], mov=[], movS=movS),
                steps=['Abrir uma cova com 40 cm de fundo debaixo de cada pé',
                       'Pousar o produto e meter um varão roscado %s em cada furo, a descer para a cova' % m,
                       'Encher as covas com betão até ao nível do chão',
                       'Depois do betão ganhar presa, colocar anilha e porca e apertar'],
                req=['O que é preciso', '%d covas com 40 cm de fundo, uma debaixo de cada pé (%s na primeira).' % (n, size),
                     '%d varões roscados %s em aço, com 35 cm, um em cada furo, com anilha e porca.' % (nh, m),
                     'Betão para encher as covas.'])

def bucha_from_legs(p):
    # produto com pes em plastico: base de betao 40x40 em cada pe, cantoneira em L em aço aparafusada ao pe, bucha segmentada M10x90
    cov, fixS, movS = [], [], []
    for f in p['fp']:
        cx, cz = (f[0]+f[1])/2, (f[2]+f[3])/2
        sx = 1 if cx >= 0 else -1; hx = (f[1]-f[0])/2
        x0 = sx*p['legout'] if p.get('legout') else cx+sx*hx   # face exterior do pe/apoio
        def xs(a, b):
            return sorted([x0+sx*a, x0+sx*b])
        cov.append([cx-0.2, cx+0.2, -0.3, -0.002, cz-0.2, cz+0.2])
        a = xs(0, 0.004); movS.append([a[0], a[1], 0, 0.1, cz-0.04, cz+0.04])        # aba vertical (aparafusada ao pe)
        a = xs(0, 0.06); movS.append([a[0], a[1], 0, 0.004, cz-0.04, cz+0.04])        # aba no chao
        bx = x0+sx*0.035; fixS.append([bx-R, bx+R, -0.09, 0.015, cz-R, cz+R])          # bucha
    n = len(p['fp']); f0 = p['fp'][0]; cx, cz = (f0[0]+f0[1])/2, (f0[2]+f0[3])/2
    zoom = ['%.3fm 0.05m %.3fm' % (cx, cz), '%ddeg 60deg 1.8m' % (-60 if cx < 0 else 60)]
    return dict(key='b', label='Bucha + base de betão', anim='b', native=False, dropAt=1, fixAt=3, zoom=zoom,
                geo=dict(cov=cov, fixS=fixS, mov=[], movS=movS),
                steps=['Fazer uma base de betão de 40 x 40 cm com 30 cm de espessura debaixo de cada pé',
                       'Aparafusar uma cantoneira em L em aço a cada pé e pousar o produto',
                       'Furar o betão pelo furo de cada cantoneira',
                       'Colocar as buchas segmentadas M10 x 90, anilha e porca e apertar'],
                req=['O que é preciso', '%d bases de betão de 40 x 40 cm com 30 cm de espessura, uma debaixo de cada pé.' % n,
                     '%d cantoneiras em L em aço, aparafusadas aos pés.' % n,
                     '%d buchas segmentadas M10 x 90, uma por cantoneira.' % n])

def chumbada_from_plastic_legs(p):
    # produto pousado com pes em plastico: na versao chumbada os pes sao 40 cm mais compridos e ficam enterrados em covas com betao
    mov, cov = [], []
    for f in p['fp']:
        cx, cz = (f[0]+f[1])/2, (f[2]+f[3])/2
        mov.append([f[0], f[1], -0.39, 0, f[2], f[3]]); cov.append([cx-0.15, cx+0.15, -0.4, -0.002, cz-0.15, cz+0.15])
    n = len(p['fp'])
    return dict(key='c', label='Chumbada', anim='c', native=False, dropAt=1, geo=dict(cov=cov, fixS=[], mov=mov, movS=[]),
                steps=['Abrir uma cova de 30 x 30 cm com 40 cm de fundo debaixo de cada pé',
                       'Pousar o banco com os pés dentro das covas e nivelar',
                       'Encher as covas com betão até ao nível do chão',
                       'Deixar o betão ganhar presa antes de usar'],
                req=['O que é preciso', '%d covas de 30 x 30 cm com 40 cm de fundo, uma em cada pé.' % n,
                     'Na versão para chumbar, os pés são 40 cm mais compridos, para ficarem enterrados.',
                     'Betão para encher as covas.'])

def bucha_from_frames(p):
    # apoios em plastico (pes + travessa no chao): uma base de betao 40x40 por apoio e bucha segmentada M10 a atravessar
    # a travessa de baixo, por dentro do perfil, sem cantoneiras (Rodrigo 2026-11-30: sempre que possivel a bucha dentro do perfil)
    cov, fixS = [], []
    TOP = 0.1   # altura da travessa de baixo (perfil de 100 mm deitado)
    for fr in p['fpb']:
        cx, cz = (fr[0]+fr[1])/2, (fr[2]+fr[3])/2
        cov.append([cx-0.2, cx+0.2, -0.3, -0.002, cz-0.2, cz+0.2])
        legs = [f for f in p['fp'] if fr[0]-1e-6 <= f[0] and f[1] <= fr[1]+1e-6]
        lx0, lx1 = min(f[0] for f in legs), max(f[1] for f in legs)
        r0, r1 = (lx1, fr[1]) if fr[1]-lx1 > lx0-fr[0] else (fr[0], lx0)   # travessa = parte do apoio sem pes
        rx = (r0+r1)/2
        for f in legs:
            lz = (f[2]+f[3])/2
            fixS.append([rx-R, rx+R, -0.09, TOP+0.008, lz-R, lz+R])                  # bucha dentro do perfil
            fixS.append([rx-0.015, rx+0.015, TOP, TOP+0.003, lz-0.015, lz+0.015])    # anilha
    nb, nc = len(p['fpb']), len(fixS)//2
    f0 = p['fpb'][0]; cx, cz = (f0[0]+f0[1])/2, (f0[2]+f0[3])/2
    zoom = ['%.3fm 0.05m %.3fm' % (cx, cz), '%ddeg 55deg 2.2m' % (-60 if cx < 0 else 60)]
    return dict(key='b', label='Bucha + base de betão', anim='b', native=False, dropAt=1, fixAt=3, zoom=zoom,
                geo=dict(cov=cov, fixS=fixS, mov=[], movS=[]),
                steps=['Fazer uma base de betão de 40 x 40 cm com 30 cm de espessura debaixo de cada apoio',
                       'Pousar o banco com cada apoio em cima da sua base',
                       'Furar a travessa de baixo de cada apoio e o betão, junto a cada pé',
                       'Meter as buchas segmentadas M10 pelos furos, colocar anilha e porca e apertar'],
                req=['O que é preciso', '%d bases de betão de 40 x 40 cm com 30 cm de espessura, uma debaixo de cada apoio.' % nb,
                     '%d buchas segmentadas M10, compridas para atravessar o perfil de 100 mm e entrar no betão.' % nc,
                     'A bucha fica dentro do perfil: sem cantoneiras nem ferragens de lado.'])

def bucha_through_feet(p):
    # produto com pes deitados no chao (perfis de 30 mm): base de betao debaixo de cada pe e bucha segmentada a atravessar o pe
    # (Rodrigo 2026-11-30: sempre que possivel a bucha dentro do perfil, sem cantoneiras)
    cov, fixS = [], []
    for f in p['feet']:
        x0, x1, z0, z1, top = f
        cx, cz, L = (x0+x1)/2, (z0+z1)/2, z1-z0
        cov.append([cx-0.15, cx+0.15, -0.3, -0.002, z0-0.055, z1+0.055])
        for bz in (z0+0.1, z1-0.1):
            fixS.append([cx-R, cx+R, -0.07, top+0.008, bz-R, bz+R])
            fixS.append([cx-0.015, cx+0.015, top, top+0.003, bz-0.015, bz+0.015])
    sizes = sorted(set(round((c[5]-c[4])*100) for c in cov), reverse=True)
    nb, nc = len(cov), len(fixS)//2
    f0 = p['feet'][0]; cx, cz = (f0[0]+f0[1])/2, (f0[2]+f0[3])/2
    zoom = p.get('bzoom') or ['%.3fm 0.05m %.3fm' % (cx, cz), '%ddeg 55deg 2.2m' % (-60 if cx < 0 else 60)]
    return dict(key='b', label='Bucha + base de betão', anim='b', native=False, dropAt=1, fixAt=3, zoom=zoom,
                geo=dict(cov=cov, fixS=fixS, mov=[], movS=[]),
                steps=['Fazer uma base de betão com 30 cm de espessura debaixo de cada pé',
                       'Pousar o produto com cada pé em cima da sua base',
                       'Furar cada pé e o betão, 10 cm antes de cada ponta',
                       'Meter as buchas segmentadas M10 x 90 pelos furos, colocar anilha e porca e apertar'],
                req=['O que é preciso', '%d bases de betão com 30 cm de espessura, uma debaixo de cada pé (%s cm).' % (nb, ' e '.join('30 x %d' % s for s in sizes)),
                     '%d buchas segmentadas M10 x 90, 2 em cada pé.' % nc,
                     'A bucha fica dentro do perfil do pé: sem cantoneiras nem ferragens de lado.'])

def sem_fixacao(p):
    return dict(key='n', label='Sem fixação', anim='n', native=p['mode'] == 'n', dropAt=1, geo=dict(cov=[], fixS=[], mov=[], movS=[]),
                steps=['Escolher um piso firme e nivelado: betão, pavê ou terra bem compactada',
                       'Pousar o produto no sítio',
                       'Confirmar que fica nivelado e não abana'],
                req=['Quando faz sentido', 'Em espaços privados ou vigiados, ou quando quer poder mudar o produto de sítio.',
                     'Sem fixação o produto pode ser arrastado ou levado. Em espaços públicos recomendamos fixar ao chão.',
                     'O produto vai sem a parte dos pés que fica enterrada.' if p['mode'] == 'c' else 'Não precisa de obra nem de ferramentas.'])

for p in json.load(open('products5.json')):
    if p['mode'] == 'b':
        opts = [sem_fixacao(p), chumbada_from_feet(p), bucha_native(p)]
    elif p['mode'] == 'n':
        opts = [sem_fixacao(p), chumbada_from_plastic_legs(p), bucha_through_feet(p) if p.get('feet') else bucha_from_frames(p)]
    else:
        opts = [sem_fixacao(p), chumbada_native(p), bucha_through_feet(p) if p.get('feet') else bucha_from_legs(p)]
    opts = [o for o in opts if o['key'] not in p.get('no_fix', [])]
    out = {k: v for k, v in p.items() if k not in ('id', 'steps', 'req', 'zoom', 'holes', 'fpb', 'feet')}
    out['fix'] = opts; out['fixDefault'] = p['mode']
    json.dump(out, open('cfg/%d.json' % p['id'], 'w'), ensure_ascii=False, indent=1)
print(sorted(p['id'] for p in json.load(open('products5.json'))))
