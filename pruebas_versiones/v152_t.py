# v1.52.0 ponía tarjetas en renglones en tablet; v1.60.1 (pedido del usuario) regresa las columnas de 10 en todas las pantallas.
# v1.60.1: también en computadora grande (pedido del usuario). En celular siguen las columnas de 10 de arriba abajo (v1.48.0). Correr: python3 -I pruebas_versiones/v152_t.py → «TODO BIEN».
import os, sys, subprocess, time, socket
from playwright.sync_api import sync_playwright

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORT = int(os.environ.get('PORT_V152', '8793'))
OUT = os.environ.get('SALIDA', '/tmp/v152_t')
os.makedirs(OUT, exist_ok=True)
def libre(p):
    with socket.socket() as s:
        return s.connect_ex(('127.0.0.1', p)) != 0
srv = None
if libre(PORT):
    srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(PORT)], cwd=RAIZ, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(0.8)
MAL = []
def ok(c, t):
    print(('  ✔ ' if c else '  ✘ ') + t)
    if not c: MAL.append(t)

SEED = r"""
ST.U=[{id:1,name:'Admin',email:'admin@propesa.org',role:'admin',notify:true}];me=ST.U[0];
const l='LT1';ST.R.push({id:'R-'+uidS(),lot:l,origin:'Proveedor X',tank:'T1',rdate:dLoc(),time:'08:00',date:fd(dLoc()),tn:[[1,S[1],300000]],final:null,closed:false});ST.B[l]=[];post('RECEPCION',l,S[1],300);
const o={id:uidN(),etd:dLoc(),lines:[{id:1,city:'PVG',cons:0,boxes:%d,kp:16}],sh:{}};ST.OR.push(o);shipFor(o,'PVG',0);save();window.__k=o.id+'.1';go('empacar:'+o.id+'.1');"""
# Posición de las tarjetas: ¿la 2 está a la derecha de la 1 (fila) o abajo (columna)?
POS = """(()=>{const r=[...document.querySelectorAll('tbody.pkv10 tr:not(.pkcolh):not(.pkear)')].slice(0,2).map(t=>t.getBoundingClientRect());
 const h=document.querySelector('tbody.pkv10 tr.pkcolh');return {n:r.length,side:r.length==2&&Math.abs(r[0].top-r[1].top)<4&&r[1].left>r[0].left,below:r.length==2&&r[1].top>r[0].top+10,
 w:r.length?r[0].width:0,hw:h?h.getBoundingClientRect().width:0,tw:document.querySelector('tbody.pkv10').getBoundingClientRect().width}})()"""

with sync_playwright() as p:
    b = p.chromium.launch()
    errs = []
    def page(w, n, touch):
        pg = b.new_page(viewport={'width': w, 'height': 900}, has_touch=touch)
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(f'http://127.0.0.1:{PORT}/index.html?modo=local'); pg.wait_for_timeout(500)
        pg.evaluate(SEED % n); pg.wait_for_timeout(600)
        x = pg.locator('[aria-label="Cerrar teclado"]:visible')
        if x.count(): x.first.click(); pg.wait_for_timeout(300)
        return pg

    print('1 · v1.60.1 (pedido del usuario): columnas de 10 de arriba abajo en todas las pantallas, angostas')
    for w in (390, 768, 1024, 1280, 1440, 1600, 1920):
        pg = page(w, 28, w < 1300); d = pg.evaluate(POS)
        ok(d['below'], f'{w} px: la hielera 2 va abajo de la 1')
        if w > 640:
            c = pg.evaluate("(()=>{const r=[...document.querySelectorAll('tbody.pkv10 tr:not(.pkcolh)')].map(t=>t.getBoundingClientRect());return [r[0].left,r[10].left,r[0].width,r[10].top-r[0].top]})()")
            ok(c[1] > c[0] + 10 and abs(c[3]) < 4 and c[2] <= 14 * 16 + 1, f'{w} px: la 11 empieza otra columna junto a la 1 y la columna no se estira ({int(c[2])} px)')
        ok(pg.evaluate("document.documentElement.scrollWidth-innerWidth") <= 1, f'{w} px: sin desborde')
        if w in (1024, 1600): pg.screenshot(path=f'{OUT}/v152_{w}.png')
        pg.close()

    print('3 · Con el teclado abierto y 60 hieleras')
    pg = page(1024, 60, True)
    pg.click('[data-pkkp], .pkkpb') if pg.locator('.pkkpb').count() else None
    pg.wait_for_timeout(300)
    d = pg.evaluate(POS)
    ok(d['below'], 'Con el teclado abierto siguen en columna')
    hs = pg.evaluate("[...document.querySelectorAll('tbody.pkv10 tr.pkcolh')].map(t=>t.textContent.trim())")
    ok(hs[:2] == ['1–10', '11–20'] and len(hs) == 6, f'Un encabezado por cada 10, las 60 a la vista (v1.60.1): {hs}')
    for k in ['1', '2']: pg.locator('.kpk button', has_text=k).first.click()
    pg.locator('.kpc button', has_text='Rojo').first.click(); pg.wait_for_timeout(300)
    for k in ['9']: pg.locator('.kpk button', has_text=k).first.click()
    pg.locator('.kpc button', has_text='Verde').first.click(); pg.wait_for_timeout(300)
    pg.locator('.pkgo, [data-pk="addall"]').first.click(); pg.wait_for_timeout(500)
    bx = pg.evaluate("ordBoxes(ST.OR[0]).map(x=>[x.b.ps!=null?x.b.ps:null,x.b.c,x.b.k])")
    ok(len(bx) == 2 and bx[0][1] == 12 and bx[1][1] == 9, f'El teclado llena la 1 y luego la 2 ({bx})')
    pg.screenshot(path=f'{OUT}/v152_1024_teclado.png')
    pg.close()

    ok(not errs, 'Sin errores de JavaScript' + (': ' + '; '.join(errs) if errs else ''))
    b.close()
if srv: srv.terminate()
print('TODO BIEN' if not MAL else f'FALLAS: {len(MAL)}')
sys.exit(1 if MAL else 0)
