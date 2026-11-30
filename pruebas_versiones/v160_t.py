"""v1.60.0 · Tinas sin número, solo lo que se usa, guardar las completas, listones en el 3D y rangos del letrero (usuario, 29/nov/2026).
1. Tinas: «T2 · tina 3» (tnNm); 30 de base y hasta 47 por tanque (las extra usan lugares 181–282); tnClean acepta hasta 282.
2. Recepción: solo las tinas de esta recepción + una vacía; las de otros lotes se cuentan, no se dibujan; con una a medias se guardan
   las completas y la de a medias queda en rojo; tanque con sus 30: aviso, «+ Agregar tina extra» (31, 32…) y «Seguir en T…».
3. Empaque (Modo piso): solo la hielera que se llena y la siguiente (vista completa: todas desde la v1.60.1, en orden); guardar con una a medias guarda las completas.
4. 3D: cada tina lleva el listón del proveedor y el de la talla (Chica sin listón); leyenda; tanque con extras en 3 filas.
5. Proveedores: «Color del listón» en Catálogos; colores de inicio del letrero.
6. Rangos del letrero (Chica 0-650 …); una lista vieja de maquila se pasa sola; lo que escribe el administrador se respeta.
7. Tablero de tanques: T4 arriba, T1 abajo (igual que el 3D). Pasar a otra tina: por tanque («tina nueva»).
Uso: python3 -m http.server 8765 en la carpeta del proyecto y luego python3 -I pruebas_versiones/v160_t.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'pruebas'))
from recep import recibir
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/index.html?modo=local')
fails, errs = [], []
def chk(c, m):
    print(('PASS ' if c else 'FAIL ') + m)
    if not c: fails.append(m)
USERS = "[{id:1,name:'Ana Torres',email:'admin@propesa.mx',role:'admin',notify:true}]"  # usuarios SOLO para pruebas
FIX = "localStorage.clear();localStorage.setItem('propesa-kp','%s');localStorage.setItem('propesa-v4',JSON.stringify({PK:1,BN:0,L:[],N:0,R:[],B:{},P:[],O:[],M:{},OR:[],ORc:1,E0:1,T:[],RN:120,U:%s}))"
def entrar(pg, kp='0'):
    pg.goto(BASE); pg.evaluate(FIX % (kp, USERS)); pg.reload()
    pg.fill('#le', 'admin@propesa.mx'); pg.fill('#lp', 'x'); pg.click('[data-a=lg]'); pg.wait_for_timeout(250)
    pg.evaluate("ST.NE={rec:{m:'btn'},emp:{m:'btn'},emb:{m:'btn'}};save()")  # sin borrador de correo al guardar (no es lo que se prueba)
J = lambda pg, x: pg.evaluate(x)
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': 1280, 'height': 1000}); pg.on('pageerror', lambda e: errs.append(str(e))); entrar(pg)
    # ---------- 1 · modelo ----------
    chk(J(pg, "[tnTk(1),tnPos(1),tnTk(30),tnTk(31),tnPos(31),tnTk(181),tnPos(181),tnTk(197),tnPos(197),tnTk(198),tnPos(198),tnTk(282),tnPos(282)]") ==
        ['T1', 1, 'T1', 'T2', 1, 'T1', 31, 'T1', 47, 'T2', 31, 'T6', 47], 'lugares: 1–180 de base (30 por tanque) y 181–282 extra (17 por tanque)')
    chk(J(pg, "tnOf('T3').length") == 47 and J(pg, "tnOf('T3')[0]") == 61 and J(pg, "tnOf('T3')[30]") == 215 and J(pg, "tnAt('T3',31)") == 215, 'T3: 47 lugares, la extra 31 es el 215')
    chk(J(pg, "tnNm(62)") == 'T3 · tina 2' and J(pg, "tnNm(181)") == 'T1 · tina 31', 'una tina se llama por su lugar: «T3 · tina 2», «T1 · tina 31»')
    chk(J(pg, "tnClean([[181,'491-610',100],[282,'491-610',100],[283,'491-610',100]])") == [[181, '491-610', 100], [282, '491-610', 100]], 'se guardan tinas extra (hasta 282)')
    # ---------- 2 · recepción ----------
    J(pg, "RT=null;go('rtin')"); pg.wait_for_timeout(200)
    chk(pg.locator('#tngrid .tnt').count() == 1 and J(pg, "RT.act") == 1 and 'Tina 1' in pg.inner_text('#tnt1'), 'nueva recepción: solo una tina vacía (Tina 1 de T1), no las 180')
    pg.select_option('#rt_fo', '3'); pg.fill('#rt_fl', 'WLRLE01')
    pg.fill('#tn_k1', '30'); pg.click('[data-rt="z:0"]'); pg.wait_for_timeout(60)
    chk(pg.locator('#tngrid .tnt').count() == 2 and J(pg, "RT.act") == 2, 'al terminar la tina 1 aparece la siguiente (2 en pantalla)')
    pg.fill('#tn_k2', '25'); pg.wait_for_timeout(30)  # a medias: kg sin talla
    pg.fill('#rt_ttT1', '58'); pg.fill('#rt_tpn', '57'); pg.fill('#rt_tpx', '60'); pg.click('[data-rt=sv]'); pg.wait_for_timeout(300)
    r = J(pg, "R_('WLRLE01')")
    chk(r is not None and r['tn'] == [[1, J(pg, 'S[0]'), 30000]], f'con una tina a medias se guarda la completa ({r and r.get("tn")})')
    chk(J(pg, "V.v+':'+V.id") == 'rtin:WLRLE01' and pg.locator('#tnt2.is-bad').count() == 1 and pg.locator('#nzt').count() == 1, 'la de a medias se queda en pantalla, en rojo, con su aviso para terminarla')
    pg.click('#nzt [data-rt="nz:1"]'); pg.wait_for_timeout(100); pg.click('[data-rt=sv]'); pg.wait_for_timeout(300)
    chk(J(pg, "R_('WLRLE01').tn.length") == 2 and J(pg, "V.v") == 'lote', 'al tocar su talla y guardar, ya son 2 tinas y va al lote')
    # otro lote: las tinas ocupadas no se dibujan, solo se cuentan
    J(pg, "RT=null;go('rtin')"); pg.wait_for_timeout(150)
    chk(pg.locator('#tngrid .tnocc').count() == 0 and J(pg, "RT.act") == 3 and '2 tinas de otros lotes' in pg.inner_text('#tnocl') and '28 libres de 30' in pg.inner_text('#tnocl'), 'las tinas de otros lotes no salen: «2 tinas de otros lotes · 28 libres de 30»')
    # llenar T1 (28 más) y pasar a las extra
    recibir(pg, 'WLRCO02', pv='1', kz=[28 * 34], tank='T1', por=34)
    chk(J(pg, "R_('WLRCO02').tn.length") == 28 and all(J(pg, f"tnTk({x[0]})") == 'T1' for x in J(pg, "R_('WLRCO02').tn")), 'T1 se llena con sus 30')
    J(pg, "RT=null;go('rtin')"); pg.wait_for_timeout(150); pg.click('[data-rt="tk:T1"]'); pg.wait_for_timeout(100)
    chk(J(pg, "RT.act") is None and pg.locator('.tnfull').count() == 1 and 'ya tiene sus 30 tinas' in pg.inner_text('.tnfull'), 'T1 con sus 30: aviso, sin tina activa')
    chk('Agregar tina extra en T1' in pg.inner_text('.tnadd') and 'Seguir en T2' in pg.inner_text('.tnadd'), '«+ Agregar tina extra en T1» y «Seguir en T2 ›»')
    pg.select_option('#rt_fo', '2'); pg.fill('#rt_fl', 'WLREM03')
    pg.click('[data-rt=add]'); pg.wait_for_timeout(120)
    chk(J(pg, "RT.act") == 181 and 'Tina 31' in pg.inner_text('#tnt181') and 'extra' in pg.inner_text('#tnt181').lower(), 'agregar: T1 · tina 31 (extra)')
    pg.fill('#tn_k181', '20'); pg.click('[data-rt="z:1"]'); pg.wait_for_timeout(80)
    chk(J(pg, "RT.act") == 182, 'ya en las extra, la siguiente es la tina 32')
    pg.fill('#tn_k182', '15'); pg.click('[data-rt="z:3"]'); pg.wait_for_timeout(80)
    pg.fill('#rt_ttT1', '58'); pg.fill('#rt_tpn', '57'); pg.fill('#rt_tpx', '60'); pg.click('[data-rt=sv]'); pg.wait_for_timeout(300)
    chk(J(pg, "JSON.stringify(R_('WLREM03').tn.map(x=>x[0]))") == '[181,182]' and J(pg, "JSON.stringify(tqDist('WLREM03'))") == '{"T1":35000}', 'las extra se guardan y cuentan en T1')
    J(pg, "RT=null;go('rtin')"); pg.wait_for_timeout(150)
    chk('30 de 30 · 15 extra' in pg.inner_text('[data-rt="tk:T1"]'), 'el botón de T1 dice «30 de 30 · 15 extra»')
    # pasar a otra tina: por tanque
    J(pg, "go('lote:WLRLE01')"); pg.wait_for_timeout(150); J(pg, "document.querySelector('[data-tnp=open]').click()"); pg.wait_for_timeout(80); pg.select_option('#tnp_n', '1'); pg.wait_for_timeout(80)
    op = J(pg, "[...document.querySelectorAll('#tnp_a optgroup')].map(g=>g.label+': '+[...g.querySelectorAll('option')].map(o=>o.textContent).join(' | '))")
    chk(len(op) == 6 and op[1].startswith('T2: T2 · tina nueva') and 'tina nueva (extra, 33 de 47)' in op[0], f'pasar: se elige el tanque (tina nueva; en T1 una extra): {op[:2]}')
    pg.fill('#tnp_g', '5'); pg.select_option('#tnp_a', str(J(pg, "tnAt('T4',1)"))); pg.click('[data-tnp=sv]'); pg.wait_for_timeout(120)
    chk('T1 · tina 1' in pg.inner_text('#toast') and 'T4 · tina 1' in pg.inner_text('#toast'), 'el aviso dice de qué tina a qué tina («T1 · tina 1» → «T4 · tina 1»)')
    # ---------- 4 y 5 · 3D, listones y color del proveedor ----------
    J(pg, "go('inicio')"); pg.wait_for_timeout(900)
    lg = pg.inner_text('.t3leg') if pg.locator('.t3leg').count() else ''
    chk('Leyes' in lg and 'Ensenada' in lg and 'Emancipación' in lg and 'sin listón' in lg, f'leyenda de listones: proveedores y tallas ({lg[:90]!r})')
    cs = J(pg, "T3.M.O.find(o=>o.tk==='T1').C")
    chk(len(cs) == 32 and cs[0]['d'] == 70 and all(c['o']['pvc'] for c in cs), 'T1 con extras: 32 tinas en 3 filas, cada una con el color de su proveedor')
    chk(J(pg, "pvCol(pvBy(3))") == '#F08A24' and J(pg, "pvCol(pvBy(1))") == '#1F7FD1' and J(pg, "pvCol(pvBy(2))") == '#E0457B', 'colores de inicio del letrero (Leyes naranja, Ensenada azul, Emancipación rosa)')
    chk(J(pg, "t3Rib(SZC[0][1])") is False and J(pg, "t3Rib(SZC[1][1])") is True, 'la Chica (blanca) no lleva listón de talla; la Mediana sí')
    pg.locator('.t3v').scroll_into_view_if_needed(); sp = J(pg, "t3Spot('T1')"); pg.mouse.click(sp['x'], sp['y']); pg.wait_for_timeout(900)
    sp = J(pg, "t3Spot('T1',0)"); pg.mouse.click(sp['x'], sp['y']); pg.wait_for_timeout(200)
    pk = pg.inner_text('.t3pick') if pg.locator('.t3pick').count() else ''
    chk('T1 · tina 1' in pk and 'Leyes' in pk and pg.locator('.t3pick .t3sw').count() == 1, f'tarjeta de la tina: «T1 · tina 1», proveedor con su listón ({pk[:60]!r})')
    J(pg, "go('admin:cat')"); pg.wait_for_timeout(250); pg.click('[data-pva="ed:3"]'); pg.wait_for_timeout(120)
    chk(pg.locator('.pvcb').count() == 7 and pg.get_attribute('.pvcb[data-pva="col:F08A24"]', 'aria-checked') == 'true', 'Catálogos → proveedor: «Color del listón», Leyes en naranja')
    pg.click('.pvcb[data-pva="col:8B5A2B"]'); pg.click('[data-pva=sv]'); pg.wait_for_timeout(150)
    chk(J(pg, "pvBy(3).c") == '#8B5A2B' and 'Café' in pg.inner_text('#provs'), 'se guarda el color (Café) y la lista lo enseña')
    chk(J(pg, "tnOcc().get(1).pvc") == '#8B5A2B', 'las tinas de Leyes ya llevan el listón café')
    # ---------- 6 · rangos ----------
    chk(J(pg, "[szT(0),szT(1),szT(2),szT(3)]") == ['0-650', '651-850', '851-1250', '1251-UP'], 'rangos del letrero en las tallas de siempre')
    chk(J(pg, "szCleanL([{id:'491-610',k:'B',n:'Chica',r:'491-610',c:'#FFFFFF'}])[0].r") == '0-650', 'una lista vieja de la maquila se pasa sola al rango nuevo')
    chk(J(pg, "szCleanL([{id:'491-610',k:'B',n:'Chica',r:'491-610',c:'#FFFFFF',v:1}])[0].r") == '491-610', 'si el administrador escribe otro rango, se respeta')
    # ---------- 7 · tablero ----------
    J(pg, "go('inicio')"); pg.wait_for_timeout(500)
    ys = J(pg, "['T4','T3','T2','T1'].map(t=>Math.round(document.querySelector('.tqmap [data-tq='+t+']').getBoundingClientRect().top))") if pg.locator('.tqmap').count() else []
    chk(len(ys) == 4 and ys[0] < ys[1] < ys[2] < ys[3], f'tablero: T4 arriba … T1 abajo, como el 3D ({ys})')
    pg.close()
    # ---------- 3 · empaque ----------
    for piso, vw in (('0', (1280, 1000)), ('1', (1180, 820))):
        tag = 'piso' if piso == '1' else 'completa'
        pg = b.new_page(viewport={'width': vw[0], 'height': vw[1]}); pg.on('pageerror', lambda e: errs.append(str(e))); entrar(pg, '1' if piso == '1' else '0')
        recibir(pg, 'WLRCO10', pv='1', kz=[400, 300], tank='T1')
        oid = J(pg, "(()=>{const o={id:uidN(),etd:dLoc(),lines:[{id:1,city:'PVG',cons:0,boxes:8,z:[4,4,0,0]}],sh:{}};ST.OR.push(o);shipFor(o,'PVG',0);save();return o.id})()")
        if piso == '1':
            J(pg, f"setPiso(true);go('pemp:{oid}.1')"); pg.wait_for_timeout(400)
            chk(pg.locator('.pbx').count() == 8 and pg.locator('#hlscr .pbxs.pbx10').count() == 1, f'{tag}: v1.61.0 (usuario: «Modo piso en columnas»): las 8 hieleras en columnas de 10')
            for n, k in ((20, 'R'), (21, 'B')):
                for ch in str(n): pg.click(f'#kpad [data-kp="d:{ch}"]')
                pg.click(f'#kpad [data-kp="k:{k}"]'); pg.wait_for_timeout(250)
            chk(pg.locator('.pbx.sv').count() == 2 and pg.locator('.pbx:not(.sv)').count() == 6, f'{tag}: 2 guardadas y las 6 que faltan (v1.61.0: todas a la vista)')
        else:
            J(pg, f"go('empacar:{oid}.1')"); pg.wait_for_timeout(400)
            chk(pg.locator('.pkrow').count() == 8 and pg.locator('.pkmore').count() == 0, f'{tag}: v1.60.1 salen las 8 hieleras en columnas (el usuario lo pidió)')
            pg.fill('#pk_c0', '18'); pg.wait_for_timeout(30); pg.fill('#pk_c1', '22'); pg.click('[data-pk="k:1:B"]'); pg.wait_for_timeout(250)
            chk(len(J(pg, f"ordPk(ST.OR[0],ST.OR[0].lines[0])")) == 0, f'{tag}: v1.60.1 la 2 espera a la 1 (se guardan en orden)')
            pg.evaluate("document.querySelector('[data-pk=addall]').click()"); pg.wait_for_timeout(250)
            chk(pg.locator('.pkrow.is-bad').count() == 1 and pg.locator('#nzt').count() == 1 and pg.input_value('#pk_c0') == '18', f'{tag}: «Guardar» con una a medias: se queda en rojo con su aviso, sin perder lo escrito')
            pg.click('#nzt [data-pk^="nz:"] >> nth=0'); pg.wait_for_timeout(250)
            chk(J(pg, f"ordPk(ST.OR[0],ST.OR[0].lines[0]).map(x=>x.b.c)") == [18, 22], f'{tag}: al tocar su categoría se guarda, y la 2 que esperaba se guarda detrás')
        chk(J(pg, "document.documentElement.scrollWidth<=innerWidth"), f'{tag}: sin desbordes')
        pg.close()
    b.close()
print('Errores JS:', errs if errs else 'ninguno')
print('RESULTADO:', 'TODO BIEN' if not fails and not errs else f'{len(fails)} fallas')
