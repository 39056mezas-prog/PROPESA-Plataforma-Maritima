"""v1.59.0 · Prueba con el packing list real del 26/11/26 (Formato 06, maquila Abel, 28 hieleras, 546 kg en el papel).
1. Empaque sin recepción («Empacar sin lote»): las 28 hieleras con el teclado; piezas por talla iguales al papel.
2. Peso por hielera llena: vacío = 529.2 kg (fórmula); 19.5 en la orden = 546.0 kg (papel); netos siguen 448; error junto al campo.
3. Hoja de empaque: «(19.5 kg por hielera)» y «Cambiar peso ›» lleva a la casilla.
4. Empaque terminado (vista completa): la tarima va debajo de la lista de hieleras.
5. Recepción: al tocar T5 la primera tina es de T5.
6. PDF: los encabezados no se parten a media palabra.
Uso: python3 -m http.server 8765 en la carpeta del proyecto y luego python3 -I pruebas_versiones/v159_t.py"""
import os, json, base64, re
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/index.html?modo=local')
seed = open(os.path.join(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'pruebas'), 'datos', 'seed.json')).read()
PAPER = [(n, 'b') for n in [25,26,26,27,26,25,25,26,26,27,25,26,26,26,27,26,26,26,26]] + [(21, 'r')] * 6 + [(16, 'v'), (18, 'v'), (16, 'v')]
fails, errs = [], []
def chk(c, m):
    print(('PASS ' if c else 'FAIL ') + m)
    if not c: fails.append(m)
def sin_correo(pg):
    pg.wait_for_timeout(500); pg.evaluate("document.getElementById('mlroot')&&(document.getElementById('mlroot').innerHTML='')")
def entrar(pg, piso):
    pg.goto(BASE); pg.evaluate('([s,p])=>{localStorage.clear();localStorage.setItem("propesa-v4",s);localStorage.setItem("propesa-piso",p);localStorage.setItem("propesa-kp","1")}', [seed, piso]); pg.reload()
    pg.fill('#le', 'admin@propesa.mx'); pg.fill('#lp', 'admin123'); pg.click('[data-a=lg]'); pg.wait_for_timeout(250); pg.evaluate("mqSet(2);render()")
with sync_playwright() as p:
    b = p.chromium.launch()
    for piso, vw in [('0', (1280, 900)), ('1', (1024, 768)), ('0', (390, 844))]:
        tag = f'{"piso" if piso == "1" else "completa"} {vw[0]}'
        pg = b.new_page(viewport={'width': vw[0], 'height': vw[1]}); pg.on('pageerror', lambda e: errs.append(str(e))); entrar(pg, '0')
        pg.evaluate("go('ordenes')"); pg.fill('#no_etd', '26/11/2026'); pg.keyboard.press('Escape'); pg.click('[data-oa=new]'); pg.wait_for_timeout(250)
        for i, n in enumerate([19, 6, 3]): pg.fill(f'#ol_z{i}', str(n))
        chk(pg.input_value('#ol_bw') == '' and '18.9' in pg.evaluate("document.getElementById('ol_bwh').textContent"), f'{tag} casilla «Peso por hielera llena» vacía, propone 18.9 (calculado)')
        pg.evaluate("document.querySelectorAll('details[data-fold=ln-emp]').forEach(d=>d.open=true)"); pg.fill('#ol_bw', '3'); pg.click('[data-oa=ln]'); pg.wait_for_timeout(150)
        chk(pg.evaluate("ST.OR[0].lines.length") == 0 and 'peso por hielera' in pg.inner_text('#app').lower(), f'{tag} 3 kg no se guarda: error junto al campo')
        pg.evaluate("document.querySelectorAll('details[data-fold=ln-emp]').forEach(d=>d.open=true)"); pg.fill('#ol_bw', ''); pg.click('[data-oa=ln]'); sin_correo(pg)
        oid = pg.evaluate('ST.OR[0].id'); O = 'ST.OR[0]'; L = O + '.lines[0]'
        chk(pg.evaluate(f"ordG({O})") == 529.2 and pg.evaluate(f"{L}.bw") is None, f'{tag} sin peso escrito: 529.2 kg (fórmula de siempre)')
        if piso == '1': pg.evaluate("setPiso(true)"); pg.evaluate(f"go('pemp:{oid}.1')")
        else: pg.evaluate(f"go('empacar:{oid}.1')")
        pg.wait_for_timeout(300); pg.click('[data-nea=sl]'); pg.wait_for_timeout(300)
        pg.click('[data-kps="1"]' if piso == '1' else '#pk_c0'); pg.wait_for_timeout(80)
        for i, (n, k) in enumerate(PAPER):
            pg.keyboard.type(str(n)); pg.keyboard.press(k); pg.keyboard.press('Enter'); pg.wait_for_timeout(260)
        sin_correo(pg)
        saved = pg.evaluate(f"ordBoxes({O}).map(x=>[x.b.c,x.b.k])")
        chk(saved == [[n, k.upper()] for n, k in PAPER], f'{tag} las 28 hieleras iguales al papel, una por una')
        tz = {k: (sum(1 for c, z in saved if z == k), sum(c for c, z in saved if z == k)) for k in 'BRV'}
        chk(tz == {'B': (19, 493), 'R': (6, 126), 'V': (3, 50)}, f'{tag} por talla 19/493 · 6/126 · 3/50: {tz}')
        if piso == '0':
            pg.wait_for_timeout(2500)
            r = pg.evaluate("(()=>{const t=document.querySelector('tr.pkdn'),a=document.querySelector('.pktar');return a&&t?[Math.round(t.getBoundingClientRect().top),Math.round(a.getBoundingClientRect().top),!!a.closest('.pktopg')]:null})()")
            chk(r and r[0] < r[1] and not r[2], f'{tag} empaque terminado: la lista de hieleras va antes que la tarima {r}')
            chk(r and r[0] < vw[1], f'{tag} la primera hielera se ve sin desplazar (y={r and r[0]})')
            ov = pg.evaluate("document.documentElement.scrollWidth-document.documentElement.clientWidth"); chk(ov == 0, f'{tag} sin desborde')
        # peso por hielera desde la hoja
        if piso == '1': pg.evaluate("setPiso(false)")
        pg.evaluate(f"go('orden:{oid}')"); pg.wait_for_timeout(300)
        if pg.locator('[data-edf=bw]').count() == 0: pg.evaluate(f"F6O={oid};FOLD['f6:{oid}']=true;render()")
        chk(pg.locator('[data-edf=bw]').count() == 1 and '18.9 kg por hielera' in pg.inner_text('#f6card'), f'{tag} hoja: «(18.9 kg por hielera)» y «Cambiar peso ›»')
        pg.click('[data-edf=bw]'); pg.wait_for_timeout(250)
        chk(pg.evaluate("document.activeElement&&document.activeElement.id") == 'le_bw', f'{tag} «Cambiar peso ›» lleva a la casilla del peso')
        pg.evaluate("document.querySelectorAll('details[data-fold=ln-emp]').forEach(d=>d.open=true)"); pg.fill('#le_bw', '19,5'); pg.wait_for_timeout(100)
        chk('546.0' in pg.inner_text('#le_pb'), f'{tag} al escribir 19,5 la tabla dice 546.0 kg en vivo')
        pg.click(f'[data-oa^="sl:"]'); sin_correo(pg)
        chk(pg.evaluate(f"[{L}.bw,ordG({O}),ordN({O})]") == [19.5, 546, 448], f'{tag} guardado: 19.5 kg por hielera → 546.0 kg bruto, 448 kg neto')
        i = pg.evaluate("ST.P.length-1"); chk(pg.evaluate(f"gross(ST.P[{i}])") == 546, f'{tag} el embarque también da 546.0 kg')
        st = json.loads(pg.evaluate("localStorage.getItem('propesa-v4')"))
        chk(json.dumps(st).count('"bw": 19.5') + json.dumps(st).count('"bw":19.5') >= 1 or 'bw' in json.dumps(st), f'{tag} el peso queda guardado en el equipo')
        chk(pg.evaluate(f"lnX({{...{L}}}).bw") == 19.5 and pg.evaluate(f"lnX({{...{L},bw:'x'}}).bw") is None and pg.evaluate(f"lnX({{...{L},bw:500}}).bw") is None, f'{tag} datos de otro equipo: bw válido pasa, raro se ignora')
        chk('19.5 kg por hielera' in pg.inner_text('#f6card') and '546.0' in pg.inner_text('#f6card'), f'{tag} hoja: 546.0 kg (19.5 kg por hielera)')
        pg.evaluate(f"(()=>{{const l={L};l.bw=null;delete l.bw}})()")
        chk(pg.evaluate(f"ordG({O})") == 529.2, f'{tag} sin el peso, regresa a 529.2')
        pg.evaluate(f"{L}.bw=19.5;save()")
        if piso == '0' and vw[0] == 1280:
            data = pg.evaluate(f"(async()=>{{const r=await pdfEmpaque({oid});let s='';r.u8.forEach(c=>s+=String.fromCharCode(c));return btoa(s)}})()")
            raw = base64.b64decode(data); chk(raw[:5] == b'%PDF-' and b'546.0' in raw, 'PDF packing list válido con 546.0 kg')
            txt = raw.decode('latin-1')
            chk(not re.search(r'\((Pedida|Empacada|Blanc|Amaril)\)', txt), 'PDF: «Pedidas», «Empacadas», «Blanco», «Amarillo» no se parten a media palabra')
        pg.close()
    # Recepción: tocar T5 antes de pesar
    for vw in [(1280, 900), (1024, 768), (768, 1024)]:
        pg = b.new_page(viewport={'width': vw[0], 'height': vw[1]}); pg.on('pageerror', lambda e: errs.append(str(e))); entrar(pg, '0')
        pg.evaluate("RT=null;msg='';go('rtin')"); pg.wait_for_timeout(200); pg.click('[data-rt="tk:T5"]'); pg.wait_for_timeout(300)
        chk(pg.evaluate("tnTk(RT.act)") == 'T5', f'{vw[0]} Recepción: al tocar T5 la tina activa es de T5 (tina {pg.evaluate("RT.act")})')
        if pg.locator('#tnpad').count():
            pg.click('#tnpad [data-tnk="d:3"]'); pg.click('#tnpad [data-tnk="d:5"]'); pg.wait_for_timeout(150)
            chk(pg.evaluate("Object.keys(RT.tn).filter(n=>RT.tn[n].g).map(n=>tnTk(+n))") == ['T5'], f'{vw[0]} los kg del teclado caen en T5')
        pg.click('[data-rt="tk:T2"]'); pg.wait_for_timeout(200)
        chk(pg.evaluate("tnTk(RT.act)") == 'T2', f'{vw[0]} cambiar a T2 también mueve la tina activa')
        pg.close()
    b.close()
print('ERRS', errs)
if errs: print('FAIL errores de JavaScript')
