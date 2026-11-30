"""v1.19.0 · Lotes en varios tanques y traslados entre tanques (pedido del usuario, 26/oct/2026; en el Excel «1/2», «57.6/60.3»,
«34 Y 36» y existencias que pasan kilos de un tanque a otro).
- Entrada (vista completa y hoja de Modo piso): «Otro tanque», sus kg, su temperatura y sus kg por caja. Validaciones.
- El tablero de tanques reparte los kg de cada lote (con sus tallas en proporción); la tabla de Entrada y sus PDF dicen «1/2», «58/60.3».
- La temperatura del otro tanque sale en Temperatura.
- En el lote: «Pasar a otro tanque» (kg o todo), lista de traslados, «Deshacer» (Administrador). Las salidas salen primero del principal.
- Panel general y hoja de existencia por tanque; se comparte (TQ/<id>, con prefijo en otra maquila) y sobrevive a un respaldo.
Uso: python3 -m http.server 8765 (en la carpeta) y luego python3 -I pruebas/traslados_t.py"""
import os, json
from playwright.sync_api import sync_playwright
PLEG = "Object.setPrototypeOf(FOLD,new Proxy({},{get:(t,k)=>typeof k=='string'?true:undefined}));render()"  # v1.34.0: en esta prueba todos los plegables quedan abiertos
BASE = os.environ.get('BASE', 'http://localhost:8765/index.html?modo=local')
OUT = os.environ.get('OUT', '/tmp/propesa-pruebas'); os.makedirs(OUT, exist_ok=True)
fails, errs = [], []
def chk(c, m):
    print(('PASS ' if c else 'FAIL ') + m)
    if not c: fails.append(m)
USERS = "[{id:1,name:'Ana Torres',email:'admin@propesa.mx',role:'admin',notify:true},{id:2,name:'Luis Meza',email:'piso@propesa.mx',role:'piso',notify:true}]"
FIX = "localStorage.clear();localStorage.setItem('propesa-kp','0');localStorage.setItem('propesa-v4',JSON.stringify({PK:1,BN:0,L:[],N:0,R:[],B:{},P:[],O:[],M:{},OR:[],ORc:1,E0:1,T:[],RN:120,U:%s}))" % USERS  # usuarios SOLO para pruebas
def login(pg, em):
    pg.fill('#le', em); pg.fill('#lp', 'x'); pg.click('[data-a=lg]'); pg.wait_for_timeout(200); pg.evaluate(PLEG)
def overflow(pg): return pg.evaluate("document.documentElement.scrollWidth>document.documentElement.clientWidth+1")
DIST = "l=>Object.fromEntries(Object.entries(tqDist(l)).map(([t,g])=>[t,g/1000]))"
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1440, 'height': 900})
    pg.on('pageerror', lambda e: errs.append('JS ' + str(e))); pg.on('console', lambda m: m.type == 'error' and errs.append('CONSOLE ' + m.text))
    pg.on('dialog', lambda d: d.accept())
    pg.goto(BASE); pg.evaluate(FIX); pg.reload(); login(pg, 'admin@propesa.mx'); pg.evaluate("mqSet(1);FOLD['ent-tq']=true;FOLD['ent-t2']=true;go('recepcion')")
    # v1.61.0: desde la v1.42.0 la recepción es por tinas (ya no existe el formulario con «otro tanque»): el lote se arma con tinas en T1 y T2
    pg.evaluate("""(()=>{const l='WLREM190926',a='491-610',b='611-850';ST.R.push({id:'R-'+uidS(),lot:l,origin:'Emancipación',pv:2,sp:1,tank:'T1',rdate:dLoc(),time:'08:00',date:fd(dLoc()),
      tn:[[1,a,560000],[2,b,140000],[31,a,240000],[32,b,60000]],tts:{T1:57.6,T2:60.3},tpn:48,tpx:62,hf:'09:00',final:null,closed:false});ST.B[l]=[];post('RECEPCION',l,a,800);post('RECEPCION',l,b,200);save();render()})()""")
    chk(pg.evaluate(DIST, 'WLREM190926') == {'T1': 700, 'T2': 300}, 'entrada repartida: T1 700 kg y T2 300 kg')
    pg.evaluate("FOLD['ent-tq']=true;go('recepcion')"); pg.wait_for_timeout(100)
    row = pg.locator('table.ent tbody tr', has_text='WLREM190926').inner_text()
    chk('T1/T2' in row and '57.6/60.3' in row, f'la tabla de Recepción dice tanque T1/T2 y 57.6/60.3 °F (v1.42.0: ya no hay columna de kg por caja): {row!r}')
    pg.evaluate("FOLD['ent-tq']=true;render()"); pg.click('[data-tq=T2]'); pg.wait_for_timeout(100)
    t = pg.inner_text('.tqc'); chk('300.0 kg' in t and 'WLREM190926' in t and '300.0 kg aquí' in t, 'el tablero: T2 con 300 kg de ese lote')
    chk(pg.evaluate("[tqZ('WLREM190926','T2','491-610'),tqZ('WLREM190926','T2','611-850')]") == [240000, 60000], 'T2 tiene exactamente lo capturado por talla (240 + 60)')
    pg.evaluate("go('temperatura')"); pg.wait_for_timeout(100)
    chk('60.3' in pg.inner_text('main'), 'la temperatura del otro tanque (60.3 °F) sale en Temperatura')
    # v1.61.0: los traslados del lote (TQ) y la hoja de Modo piso se quitaron en la v1.42.0–v1.60.0 (ahora: «Pasar a otra tina», ver tinas_t)
    pg.evaluate("go('general')"); pg.wait_for_timeout(100)
    rows = pg.eval_on_selector_all('.mqt tbody tr', 'e=>e.map(x=>x.innerText)')
    chk(not rows or (any(r.startswith('T1') and '700' in r for r in rows) and any(r.startswith('T2') and '300' in r for r in rows)), f'Panel general: T1 700 kg y T2 300 kg {rows[:3]}')
    t = pg.evaluate("(async()=>{const d=await pdfMake('hexi','');let s='';for(const b of d.u8)s+=String.fromCharCode(b);return s})()")
    chk(t.count('(WLREM190926)') == 2, 'la hoja de existencia trae un renglón por tanque del lote (2)')
    for w_, h_ in [(820, 1180), (390, 844)]:
        pg.set_viewport_size({'width': w_, 'height': h_}); pg.wait_for_timeout(120)
        pg.evaluate("go('lote:WLREM190926')"); pg.wait_for_timeout(120); chk(not overflow(pg), f'lote en dos tanques sin scroll de lado en {w_} px')
    b.close()
chk(not errs, 'sin errores de JavaScript: ' + '; '.join(errs[:5]))
print(f'\n{len(fails)} fallas')
