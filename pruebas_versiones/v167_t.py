"""v1.67.0 · Acceso en celular con el teléfono inclinado (pantalla de inicio de Modo piso), saludo, «Iniciar sesión» con enlace al
lado y el flujo con íconos. v1.67.1: el teléfono también en tablet y computadora, delante de la vista previa. Uso: python3 -I pruebas_versiones/v167_t.py"""
import os, json
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/index.html?modo=local'); fails = []; errs = []
def chk(c, m):
    print(('PASS ' if c else 'FAIL ') + m)
    if not c: fails.append(m)
U = {'PK': 1, 'BN': 0, 'L': [], 'N': 0, 'R': [], 'B': {}, 'P': [], 'O': [], 'M': {}, 'OR': [], 'ORc': 1, 'E0': 1,
     'U': [{'id': 7, 'name': 'Jefe de planta', 'email': 'jefe@x.mx', 'role': 'admin', 'notify': True}]}
def abrir(b, w, h, cs='light', fs=None):
    pg = b.new_page(viewport={'width': w, 'height': h}, color_scheme=cs); pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    pg.goto(BASE); pg.evaluate('localStorage.clear()'); pg.evaluate('d=>localStorage.setItem("propesa-v4",d)', json.dumps(U))
    if fs: pg.evaluate(f'localStorage.setItem("propesa-fs","{fs}")')
    pg.reload(); pg.wait_for_selector('#le'); pg.wait_for_timeout(300); return pg
vis = lambda pg, s: pg.evaluate(f"(()=>{{const e=document.querySelector('{s}');return !!e&&getComputedStyle(e).display!='none'&&e.getBoundingClientRect().height>0}})()")
with sync_playwright() as p:
    b = p.chromium.launch()
    for w, h, cs, fs in [(390, 844, 'light', None), (390, 844, 'dark', None), (375, 667, 'light', None), (430, 932, 'dark', '20'), (360, 740, 'light', '20')]:
        pg = abrir(b, w, h, cs, fs); t = f'{w}×{h} {cs} {fs or ""}'
        chk(vis(pg, '.aum .aph') and not vis(pg, '.aum .mk'), f'{t}: el teléfono inclinado en lugar de la vista previa de computadora')
        chk(pg.evaluate("getComputedStyle(document.querySelector('.aph')).transform") != 'none' and pg.evaluate("[...document.querySelectorAll('.aum *')].filter(e=>getComputedStyle(e).transformStyle=='preserve-3d').length") == 0, f'{t}: inclinado con un solo transform, sin capas 3D')
        txt = pg.evaluate("document.querySelector('.aph').textContent")
        chk('¿Qué vas a hacer?' in txt and 'Empacar hieleras' in txt and 'Registrar recepción' in txt, f'{t}: la pantalla del teléfono es el inicio de Modo piso')
        o = pg.evaluate("(()=>{const r=s=>document.querySelector(s).getBoundingClientRect();return {h2:r('.aut h2').bottom,ph:r('.aum').top,pb:r('.aum').bottom,g:r('.aug').top,gb:r('.aug').bottom,bt:r('.aubt').top,btb:r('.aubt').bottom,q:document.querySelector('.auq')&&getComputedStyle(document.querySelector('.auq')).display!='none'?r('.auq').top:null}})()")
        chk(o['h2'] <= o['ph'] + 1 and o['pb'] <= o['g'] + 1 and o['gb'] <= o['bt'] + 1 and (o['q'] is None or o['btb'] <= o['q'] + 1), f'{t}: en orden: título, teléfono, saludo, botones, flujo {o}')
        chk(pg.evaluate("document.documentElement.scrollHeight<=innerHeight+1") and pg.evaluate("document.documentElement.scrollWidth<=innerWidth"), f'{t}: cabe sin desplazarse')
        bt = pg.locator('.auo').bounding_box(); sc = pg.locator('.aus').bounding_box()
        chk(bt['height'] >= 48 and sc['height'] >= 44, f'{t}: «Iniciar sesión» de 48 px y el enlace de 44 px o más')
        chk(pg.locator('.aum a,.aum button,.aum input,.aum [tabindex]').count() == 0, f'{t}: el teléfono no tiene nada que se pueda enfocar')
        pg.close()
    pg = abrir(b, 390, 844)
    g = pg.inner_text('.aug').lower()
    chk(g.startswith('hola') and any(x in g for x in ('buenos días', 'buenas tardes', 'buenas noches')), f'saludo según la hora ({g!r})')
    sb = pg.evaluate("getComputedStyle(document.querySelector('.aphs')).backgroundColor"); pg.close()
    pg = abrir(b, 390, 844, 'dark'); sbd = pg.evaluate("getComputedStyle(document.querySelector('.aphs')).backgroundColor")
    chk(sb == 'rgb(233, 240, 245)' and sbd == 'rgb(14, 22, 38)', f'la pantalla del teléfono sigue el tema ({sb} / {sbd})')
    pg.click('.auo'); pg.wait_for_timeout(700)
    chk(pg.locator('.au.op').count() == 1 and pg.evaluate("document.activeElement.id") == 'le', '«Iniciar sesión» abre el cajón listo para escribir el correo')
    pg.fill('#le', 'jefe@x.mx'); pg.fill('#lp', 'x'); pg.click('[data-a=lg]'); chk(pg.locator('.sb').count() == 1, 'entra igual que antes'); pg.close()
    pg = abrir(b, 390, 844); pg.evaluate("window.matchMedia=(q)=>({matches:/standalone/.test(q),media:q,addListener(){},removeListener(){},addEventListener(){},removeEventListener(){}})")
    lab = pg.inner_text('.aus'); chk(lab in ('Instalar la app', '¿Olvidaste tu contraseña?'), f'enlace al lado del botón: {lab!r}')
    pg.evaluate("document.querySelector('.aus').outerHTML='<button type=\"button\" class=\"aus\" data-a=\"auolv\">¿Olvidaste tu contraseña?</button>'")
    pg.click('.aus'); pg.wait_for_timeout(200); chk('Administrador' in pg.inner_text('#toast'), '«¿Olvidaste tu contraseña?» dice que la pide al Administrador'); pg.close()
    # v1.67.1 (usuario: «también incluye el phone mockup en desktop»): en tablet y computadora el teléfono va delante de la vista previa de siempre
    for w, h, cs in [(768, 1024, 'light'), (820, 1180, 'dark'), (1180, 820, 'light'), (1440, 900, 'dark'), (1920, 1080, 'light')]:
        pg = abrir(b, w, h, cs)
        chk(vis(pg, '.aum .mk') and vis(pg, '.aum .aph') and not vis(pg, '.aug') and not vis(pg, '.aus') and not vis(pg, '.auq') and not vis(pg, '.aue2'), f'{w}: vista previa de siempre y el teléfono delante (sin saludo ni enlace de celular)')
        r = pg.evaluate("(()=>{const p=document.querySelector('.aph').getBoundingClientRect(),t=document.querySelector('.aut h2').getBoundingClientRect(),o=document.querySelector('.auo').getBoundingClientRect();const ov=(a,b)=>a.left<b.right&&b.left<a.right&&a.top<b.bottom&&b.top<a.bottom;return {w:Math.round(p.width),in:p.left>=0&&p.right<=innerWidth&&p.top>=0&&p.bottom<=innerHeight+2,tx:ov(p,t)||ov(p,o)}})()")
        chk(r['w'] >= 150 and r['in'] and not r['tx'], f'{w}: el teléfono se ve completo y no tapa el título ni «Iniciar sesión» {r}')
        chk(pg.evaluate("document.documentElement.scrollHeight<=innerHeight+1"), f'{w}: sin desplazarse')
        pg.click('.auo'); pg.wait_for_timeout(700); chk(pg.locator('.au.op').count() == 1 and pg.evaluate("document.activeElement.id") == 'le', f'{w}: «Iniciar sesión» abre el cajón igual que antes')
        pg.close()
    b.close()
print('ERRS', errs); print('RESULTADO:', 'TODO BIEN' if not fails and not errs else f'{len(fails)} fallas')
import sys; sys.exit(1 if fails or errs else 0)
