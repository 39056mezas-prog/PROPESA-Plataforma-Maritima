"""v1.60.1 · «Producto y empaque» en un solo plegable (pedido del usuario, 29/nov/2026).
1. Cerrado enseña el resumen: «16 kg por hielera · 18.9 kg llena · sin tarimas · sin cajas».
2. Abierto: cuatro casillas para escribir (sin lista), con «Ej.» de ejemplo; vacío = lo de siempre.
3. El resumen y «Vacío = … kg (calculado)» cambian mientras se escribe.
4. Un error abre el plegable y deja el cursor en la casilla; kg vacío = 16 al guardar.
5. Empaque (vista completa): salen las 28 hieleras en columnas de 10. Piso va en la 9 y le dictan la 15: la 15 se escribe y espera
   en su lugar (no se guarda como «hielera 9»); al llenar de la 9 a la 14 se guarda como la 15.
Uso: python3 -m http.server 8765 en la carpeta del proyecto y luego python3 -I pruebas_versiones/v1601_t.py"""
import os
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/index.html?modo=local')
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
seed = open(os.path.join(R, 'pruebas', 'datos', 'seed.json')).read()
SHOT = os.environ.get('SHOT')
fails, errs = [], []
def chk(c, m):
    print(('PASS ' if c else 'FAIL ') + m)
    if not c: fails.append(m)
with sync_playwright() as p:
    b = p.chromium.launch()
    for w, h in [(1280, 900), (768, 1024), (390, 844)]:
        pg = b.new_page(viewport={'width': w, 'height': h}); pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(BASE)
        pg.evaluate('s=>{localStorage.clear();localStorage.setItem("propesa-v4",s);localStorage.setItem("propesa-piso","0");localStorage.setItem("propesa-kp","1")}', seed); pg.reload()
        pg.fill('#le', 'admin@propesa.mx'); pg.fill('#lp', 'admin123'); pg.click('[data-a=lg]'); pg.wait_for_timeout(300); pg.evaluate("mqSet(2);render()")
        pg.evaluate("go('ordenes')"); pg.fill('#no_etd', '26/11/2026'); pg.keyboard.press('Escape'); pg.click('[data-oa=new]'); pg.wait_for_timeout(250)
        for i, n in enumerate([19, 6, 3]): pg.fill(f'#ol_z{i}', str(n))
        fd = 'details[data-fold=ln-emp]'
        chk(pg.locator(fd).count() == 1 and not pg.evaluate(f"document.querySelector('{fd}').open"), f'{w} «Producto y empaque» es un plegable cerrado')
        chk(pg.inner_text('#ol_es') == '16 kg por hielera · 18.9 kg llena · sin tarimas · sin cajas', f'{w} resumen cerrado: {pg.inner_text("#ol_es")}')
        chk(pg.locator('#ol_kp').evaluate('e=>e.tagName') == 'INPUT', f'{w} kg de producto se escribe (no es lista)')
        if SHOT: pg.locator('#ol_f').screenshot(path=f'{SHOT}/cerrado_{w}.png')
        pg.click(f'{fd}>summary'); pg.wait_for_timeout(100)
        ph = [pg.get_attribute(f'#ol_{k}', 'placeholder') for k in ('kp', 'bw', 'tar', 'cc')]
        chk(all(x and x.startswith('Ej.') for x in ph), f'{w} las cuatro casillas llevan ejemplo: {ph}')
        chk(pg.inner_text('#ol_bwh').startswith('Vacío = 18.9 kg'), f'{w} vacío = 18.9 kg calculado')
        pg.fill('#ol_kp', '15'); pg.wait_for_timeout(80)
        chk(pg.inner_text('#ol_bwh').startswith('Vacío = 17.9 kg') and pg.inner_text('#ol_es').startswith('15 kg por hielera'), f'{w} con 15 kg el calculado cambia a 17.9')
        pg.fill('#ol_kp', ''); pg.fill('#ol_bw', '19,5'); pg.fill('#ol_tar', '1'); pg.wait_for_timeout(80)
        chk(pg.inner_text('#ol_es') == '16 kg por hielera · 19.5 kg llena (pesada) · 1 tarima · sin cajas', f'{w} resumen al escribir: {pg.inner_text("#ol_es")}')
        ov = pg.evaluate("(()=>{const f=document.getElementById('ol_f');return f.scrollWidth>f.clientWidth+1})()")
        chk(not ov, f'{w} sin desborde')
        if SHOT: pg.locator('#ol_f').screenshot(path=f'{SHOT}/abierto_{w}.png')
        pg.fill('#ol_kp', 'abc'); pg.click(f'{fd}>summary'); pg.wait_for_timeout(80); pg.click('[data-oa=ln]'); pg.wait_for_timeout(200)
        chk(pg.evaluate(f"document.querySelector('{fd}').open") and pg.evaluate("document.activeElement.id") == 'ol_kp' and pg.evaluate("ST.OR[0].lines.length") == 0, f'{w} error: abre el plegable y va a la casilla')
        pg.fill('#ol_kp', ''); pg.click('[data-oa=ln]'); pg.wait_for_timeout(400)
        chk(pg.evaluate("(l=>[l.kp,l.bw,l.tar])(ST.OR[0].lines[0])") == [16, 19.5, 1] and pg.evaluate("ordG(ST.OR[0])") == 555.9, f"{w} guardado: 16 kg, 19.5 llena, 1 tarima = 555.9 kg")
        pg.close()
    # ---------- 5 · empaque: brincar a la 15 ----------
    SEED = r"""
ST.U=[{id:1,name:'Admin',email:'admin@propesa.org',role:'admin',notify:true}];me=ST.U[0];
const l='LT1';ST.R.push({id:'R-'+uidS(),lot:l,origin:'Proveedor X',tank:'T1',rdate:dLoc(),time:'08:00',date:fd(dLoc()),tn:[[1,S[1],300000]],final:null,closed:false});ST.B[l]=[];post('RECEPCION',l,S[1],300);
const o={id:uidN(),etd:dLoc(),lines:[{id:1,city:'PVG',cons:0,boxes:28,kp:16}],sh:{}};ST.OR.push(o);shipFor(o,'PVG',0);save();go('empacar:'+o.id+'.1');"""
    for w, h in [(1568, 900), (1024, 768)]:
        pg = b.new_page(viewport={'width': w, 'height': h}); pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(BASE); pg.wait_for_timeout(500); pg.evaluate(SEED); pg.wait_for_timeout(600)
        chk(pg.locator('.pkrow').count() == 28 and pg.locator('.pkmore').count() == 0, f'{w} empaque: salen las 28 hieleras')
        for n in [25, 26, 26, 27, 26, 25, 25, 26]:
            pg.keyboard.type(str(n)); pg.keyboard.press('b'); pg.keyboard.press('Enter'); pg.wait_for_timeout(200)
        pg.evaluate("document.getElementById('mlroot')&&(document.getElementById('mlroot').innerHTML='')")
        chk(pg.evaluate("ordBoxes(ST.OR[0]).length") == 8, f'{w} 8 hieleras guardadas')
        pg.click('#pk_c6'); pg.wait_for_timeout(400); pg.keyboard.type('24'); pg.keyboard.press('r'); pg.wait_for_timeout(300)
        chk(pg.evaluate("ordBoxes(ST.OR[0]).length") == 8 and pg.input_value('#pk_c6') == '24' and 'Hielera 15' in pg.inner_text('#pkr6'), f'{w} la 15 espera escrita en su lugar (no se guarda como la 9)')
        chk('15' in pg.inner_text('#toast') and 'de la 9 a la 14' in pg.inner_text('#toast'), f'{w} aviso: {pg.inner_text("#toast")}')
        chk(pg.inner_text('.pkn') == 'Guardar hieleras', f'{w} el botón no cuenta la 15 como para guardar')
        pg.evaluate("document.querySelector('[data-pk=addall]').click()"); pg.wait_for_timeout(300)
        chk(pg.evaluate("ordBoxes(ST.OR[0]).length") == 8 and pg.input_value('#pk_c6') == '24', f'{w} «Guardar hieleras» tampoco la brinca')
        pg.evaluate("document.getElementById('mlroot')&&(document.getElementById('mlroot').innerHTML='')")
        pg.click('#pk_c0'); pg.wait_for_timeout(300)
        for n in [25, 25, 26, 26, 25, 26]:
            pg.keyboard.type(str(n)); pg.keyboard.press('b'); pg.keyboard.press('Enter'); pg.wait_for_timeout(200)
        bx = pg.evaluate("ordBoxes(ST.OR[0]).map(x=>x.b.c+x.b.k)")
        chk(len(bx) == 15 and bx[14] == '24R' and bx[8:14] == ['25B', '25B', '26B', '26B', '25B', '26B'], f'{w} al llenar de la 9 a la 14, la 15 se guarda como la 15: {bx[8:]}')
        pg.close()
    b.close()
chk(not errs, 'sin errores de página ' + ' | '.join(errs[:3]))
print('TODO BIEN' if not fails else f'{len(fails)} FALLAS')
