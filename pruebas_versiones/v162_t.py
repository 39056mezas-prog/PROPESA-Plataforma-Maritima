"""v1.62.0 · Débiles en tinas con seguimiento (pedido del usuario, 29/nov/2026; plan claude/PLAN_DEBILES_v1.62.0.md).
Respuestas: la débil SÍ cuenta en los kilos recibidos; al recuperarse se vuelve a pesar y lo que falte es merma; la muerta del
proveedor va a la mortalidad del lote y la de PROPESA aparte; la campana avisa a los 2 días sin revisar.
Uso: python3 -m http.server 8765 (en la carpeta) y luego python3 -I pruebas_versiones/v162_t.py"""
import os, json
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/index.html?modo=local')
fails, errs = [], []


def chk(c, m):
    print(('PASS ' if c else 'FAIL ') + m)
    if not c:
        fails.append(m)


USERS = "[{id:1,name:'Ana Torres',email:'admin@propesa.mx',role:'admin',notify:true}]"
FIX = "localStorage.clear();localStorage.setItem('propesa-kp','0');localStorage.setItem('propesa-v4',JSON.stringify({PK:1,BN:0,L:[],N:0,R:[],B:{},P:[],O:[],M:{},OR:[],ORc:1,E0:1,T:[],RN:120,U:%s}))"
J = lambda pg, x: pg.evaluate(x)
L = 'WLRCO291126'
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': 1280, 'height': 900}); pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE); pg.evaluate(FIX % USERS); pg.reload()
    pg.fill('#le', 'admin@propesa.mx'); pg.fill('#lp', 'x'); pg.click('[data-a=lg]'); pg.wait_for_timeout(250)
    # ---------- 1 · Recepción: «Débil» es un botón morado y la débil se pesa en su tina ----------
    J(pg, "go('recepcion')"); pg.click('[data-a=nf]'); pg.wait_for_timeout(200)
    chk(pg.locator(f'[data-rt="z:{99}"]').count() == 1 and 'Débil' in pg.inner_text('[data-rt="z:99"]'), 'Recepción: botón «Débil» junto a las tallas')
    chk('rgb(124, 58, 237)' in J(pg, "getComputedStyle(document.querySelector('[data-rt=\"z:99\"] .dot')).backgroundColor"), 'el botón Débil es morado')
    chk(pg.locator('#rt_db').count() == 0, 'la casilla «Langosta débil (kg)» de «Lo que no entra a tinas» ya no sale')
    pg.select_option('#rt_fo', '1'); pg.fill('#rt_fl', L)
    t1 = J(pg, 'RT.act'); pg.fill(f'#tn_k{t1}', '20'); pg.click('[data-rt="z:0"]'); pg.wait_for_timeout(80)
    t2 = J(pg, 'RT.act'); pg.fill(f'#tn_k{t2}', '10'); pg.click('[data-rt="z:99"]'); pg.wait_for_timeout(80)
    pg.fill('#rt_ttT1', '58'); pg.fill('#rt_tpn', '57'); pg.fill('#rt_tpx', '60'); pg.fill('#rt_hf', '09:30')
    pg.click('[data-rt=sv]'); pg.wait_for_timeout(200)
    r = J(pg, f"R_('{L}')")
    chk(r is not None and [x[1] for x in r['tn']] == [J(pg, 'S[0]'), 'deb'], f'se guarda la tina de débil: {r and r["tn"]}')
    chk(J(pg, f"rcv('{L}')") == 20000 and J(pg, f"ST.L.every(x=>x.size!=='deb')"), 'la débil no entra al saldo por talla (no se empaca ni está disponible)')
    chk(J(pg, f"debRec(R_('{L}'))") == 10000, 'la débil del proveedor cuenta como recibida (10 kg)')
    pdf = J(pg, f"(async()=>{{const d=await pdfMake('rec','{L}');let s='';for(const b of d.u8)s+=String.fromCharCode(b);return s}})()")
    chk('Débil' in pdf and '30.00 kg en 2 tinas' in pdf and 'Viva 20.00' in pdf and 'Débil 10.00' in pdf, 'Formato 02: Débil en su columna; viva 20, débil 10 y 30 kg recibidos en 2 tinas')
    chk(J(pg, "dispCalc().z.length") == J(pg, "S.length"), 'la hoja de los compradores no lleva débil')
    # ---------- 2 · Lote: seguimiento ----------
    J(pg, f"go('lote:{L}')"); J(pg, f"FOLD['lot-tn:{L}']=true;render()"); pg.wait_for_timeout(150)
    chk(pg.locator('#debcard').count() == 1 and 'débil del proveedor' in pg.inner_text('#debcard') and 'Revisada hoy' in pg.inner_text('#debcard'), 'el lote enseña la tina de débil con sus días')
    occ = J(pg, f"(()=>{{const o=tnOcc().get({t2});return o?[o.z,o.zn,o.col,o.deb]:null}})()")
    chk(occ == ['deb', 'Débil', '#7C3AED', 1], f'3D: la tina de débil sale morada (un listón) {occ}')
    J(pg, f"(()=>{{const r=R_('{L}');r.rdate=dLoc(new Date(Date.now()-3*864e5));save();render()}})()")
    nt = J(pg, "ntFalta().filter(x=>/débil sin revisar/.test(x.ti)).map(x=>x.tx)")
    chk(len(nt) == 1 and 'hace 3 días' in nt[0], f'la campana avisa a los 2 días o más sin revisar: {nt}')
    hx = J(pg, "(async()=>{const d=await pdfMake('hexi','');let s='';for(const b of d.u8)s+=String.fromCharCode(b);return s})()")
    chk('bil en tinas' in hx and '10.00' in hx, 'la hoja de existencia trae la débil aparte (10 kg)')
    # ---------- 3 · Revisar: recuperada (se vuelve a pesar), muerta y merma ----------
    pg.click(f'[data-dbr="open:{t2}"]'); pg.wait_for_timeout(100)
    pg.fill('#dbr_s', '10'); pg.fill('#dbr_r', '8'); pg.select_option('#dbr_z', '0'); pg.fill('#dbr_m', '1'); pg.click('[data-dbr=sv]'); pg.wait_for_timeout(150)
    ts = J(pg, f"ST.TS.filter(x=>x.lot==='{L}').map(x=>[x.k,x.g,!!x.p])")
    chk(sorted(ts) == sorted([['r', 8000, False], ['m', 1000, False], ['x', 1000, False]]), f'revisión: 8 kg recuperados, 1 muerta, 1 de merma {ts}')
    now = J(pg, f"[...tnNow(R_('{L}')).values()].filter(s=>s.g>0).map(s=>[s.z,s.g])")
    chk(sorted(now) == sorted([[J(pg, 'S[0]'), 20000], [J(pg, 'S[0]'), 8000]]), f'la recuperada está en una tina nueva de su talla y la de débil quedó vacía {now}')
    chk(J(pg, f"rcv('{L}',S[0])") == 28000, 'la recuperada del proveedor entra como recibida de su talla (se puede empacar)')
    chk(not J(pg, "ntFalta().some(x=>/débil sin revisar/.test(x.ti))"), 'ya no avisa')
    # ---------- 4 · Se debilitó (débil de PROPESA, doble morado) ----------
    pg.click('[data-dbs=open]'); pg.wait_for_timeout(80); pg.select_option('#dbs_n', str(t1)); pg.fill('#dbs_g', '5'); pg.click('[data-dbs=sv]'); pg.wait_for_timeout(150)
    dn = J(pg, f"debOf(R_('{L}')).map(x=>[x.g,debPn(R_('{L}'),x.n)])")
    chk(dn == [[5000, True]], f'Se debilitó: 5 kg a una tina de débil de PROPESA {dn}')
    chk(J(pg, f"bal('{L}',S[0])") == 23000, 'esos 5 kg salen de lo que se puede empacar (DEBIL −5)')
    n3 = J(pg, f"debOf(R_('{L}'))[0].n")
    chk(J(pg, f"tnOcc().get({n3}).deb") == 2 and 'débil de PROPESA' in pg.inner_text('#debcard'), '3D y lote: doble morado (débil de PROPESA)')
    pg.click(f'[data-dbr="open:{n3}"]'); pg.wait_for_timeout(80)
    pg.fill('#dbr_r', '4'); pg.select_option('#dbr_z', '0'); pg.fill('#dbr_m', '0.5'); pg.click('[data-dbr=sv]'); pg.wait_for_timeout(150)
    chk(J(pg, f"bal('{L}',S[0])") == 27000, 'la recuperada de PROPESA regresa a lo que se puede empacar (DEBIL +4)')
    # ---------- 5 · Mortalidad: la del proveedor al lote, la de PROPESA aparte ----------
    c = J(pg, f"(()=>{{const r=R_('{L}');r.final=27;const c=calc('{L}');r.final=null;return c}})()")
    chk(abs(J(pg, f"prKg('{L}')") - 30) < 1e-6, f'el precio de compra cuenta la débil como se pesó: 30 kg ({J(pg, f"prKg(\'{L}\')")})')
    chk(c['rec'] == 30000, f'recibido = 20 viva + 10 débil ({c["rec"]})')
    chk(c['dead'] == 2000, f'mortalidad del lote = 1 muerta + 1 merma de la débil del proveedor ({c["dead"]})')
    chk(J(pg, f"debSum('{L}',['m','x'],1)") == 1000 and 'de PROPESA (aparte): 1 kg' in J(pg, "document.getElementById('debcard').textContent"), 'la de PROPESA (0.5 muerta + 0.5 merma) va aparte')
    J(pg, "go('cierre')"); pg.wait_for_timeout(150)
    chk(pg.locator('#debpm').count() == 1 and L in pg.inner_text('#debpm') and '20.00%' in pg.inner_text('#debpm'), 'v1.62.1: Mortalidad final trae la débil de PROPESA como renglón aparte (1 de 5 kg = 20%)')
    mp = J(pg, "(async()=>{const d=await pdfMake('mort','');let s='';for(const b of d.u8)s+=String.fromCharCode(b);return s})()")
    chk('no es mortalidad del proveedor' in mp, 'y en el PDF de Mortalidad final')
    # v1.62.2 (usuario, pregunta 9: «solo del cliente»): en otra maquila se llama «débil en planta» y es pérdida del cliente
    J(pg, "MQ=2;render()"); pg.wait_for_timeout(120)
    t2 = pg.inner_text('#debpm')
    mp2 = J(pg, "(async()=>{const d=await pdfMake('mort','');let s='';for(const b of d.u8)s+=String.fromCharCode(b);return s})()")
    chk('Débil en planta' in t2 and 'pérdida del cliente' in t2 and 'Pérdida del cliente' in t2 and 'PROPESA' not in t2, 'v1.62.2: en otra maquila, Mortalidad final dice «Débil en planta (pérdida del cliente)»')
    chk('rdida del cliente, aparte de la mortalidad del proveedor' in mp2 and 'no es mortalidad del proveedor' not in mp2, 'y su PDF también')
    J(pg, f"go('lote:{L}')"); pg.wait_for_timeout(120)
    chk('de PROPESA' not in J(pg, "document.getElementById('debcard').textContent") and 'en planta (pérdida del cliente)' in J(pg, "document.getElementById('debcard').textContent"), 'en el lote de otra maquila: su muerta en planta es pérdida del cliente (no dice PROPESA)')
    J(pg, "MQ=1;go('cierre')"); pg.wait_for_timeout(120)
    chk('Débil de PROPESA' in pg.inner_text('#debpm'), 'en PROPESA sigue diciendo «Débil de PROPESA»')
    J(pg, f"go('lote:{L}')"); pg.wait_for_timeout(150)
    # ---------- 6 · Sigue débil (sin cambios) y validaciones ----------
    pg.click('[data-dbs=open]'); pg.select_option('#dbs_n', str(t1)); pg.fill('#dbs_g', '2'); pg.click('[data-dbs=sv]'); pg.wait_for_timeout(120)
    n4 = J(pg, f"debOf(R_('{L}'))[0].n"); pg.click(f'[data-dbr="open:{n4}"]'); pg.fill('#dbr_r', '3'); pg.click('[data-dbr=sv]'); pg.wait_for_timeout(100)
    chk('no puede pasar de lo que sacas' in pg.inner_text('#dbrf') or 'Elige la talla' in pg.inner_text('#dbrf'), 'no deja recuperar más de lo que se saca o sin talla')
    pg.click('[data-dbr=same]'); pg.wait_for_timeout(100)
    chk(J(pg, f"ST.TS.some(x=>x.lot==='{L}'&&x.k==='v')") and J(pg, f"debOf(R_('{L}'))[0].g") == 2000, '«Sigue débil» deja la tina igual y cuenta como revisada')
    # ---------- 7 · Se comparte entre equipos ----------
    w = J(pg, f"ST.TS.filter(x=>x.lot==='{L}').map(x=>WN.TS(x)).filter(Boolean).map(x=>[x.k||'',x.z||'',x.p||0])")
    chk(['d', 'deb', 1] in w and ['r', J(pg, 'S[0]'), 0] in w and len(w) == J(pg, f"ST.TS.filter(x=>x.lot==='{L}').length"), 'los movimientos de débil viajan con su tipo, talla y PROPESA')
    for vw in [390, 820]:
        pg.set_viewport_size({'width': vw, 'height': 900}); pg.wait_for_timeout(120)
        chk(J(pg, "document.documentElement.scrollWidth<=document.documentElement.clientWidth+1"), f'{vw} px: el lote con débiles sin scroll de lado')
    b.close()
chk(not errs, 'sin errores de JavaScript ' + str(errs[:3]))
print('\n' + ('TODO BIEN' if not fails else f'{len(fails)} FALLAS'))
raise SystemExit(1 if fails else 0)
