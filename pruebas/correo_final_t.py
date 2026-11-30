# v1.61.0 · Los correos solo salen en su etapa final (pedido del usuario, 29/nov/2026):
#   «el correo debería ser la versión final del empaque, sin errores» · «en toda la app cualquier correo solo se mande en su etapa
#   final; no quiero recibir correos con su PDF con valores incompletos». También: cerrar el embarque pide la hoja completa,
#   la firma «Enviado por Admin el 29 de Noviembre, 7:37 p.m. desde PROPESA-APP.» y el correo con la marca (HTML).
# Modo local, sin internet ni base real; mlSendNow se finge (el servidor se prueba en correo_servidor_t.js).
# Correr:  python3 -I pruebas/correo_final_t.py  → debe terminar en «TODO BIEN».
import os, sys, subprocess, time, socket
from playwright.sync_api import sync_playwright

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORT = int(os.environ.get('PORT_CORREO_FINAL', '8796'))
OUT = os.environ.get('SALIDA', '/tmp/correo_final_t')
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
    if not c:
        MAL.append(t)


# Lote LF1: recepción sin hora final. Orden A: 2 hieleras pedidas, 1 guardada, hoja vacía.
SEED = r"""
ST.U=[{id:1,name:'Admin',email:'admin@propesa.org',role:'admin',notify:true}];me=ST.U[0];
const l='LF1';ST.R.push({id:'R-'+uidS(),lot:l,origin:'Proveedor X',tank:'T1',rdate:dLoc(),time:'08:00',date:fd(dLoc()),tn:[[1,S[1],30000],[2,S[1],28000]],final:null,closed:false,tts:{T1:58},tpn:57,tpx:59});
ST.B[l]=[];post('RECEPCION',l,S[1],58);
const o={id:uidN(),etd:dLoc(),lines:[{id:1,city:'PVG',cons:0,boxes:2,kp:16}],sh:{}};ST.OR.push(o);
const i=shipFor(o,'PVG',0);ST.B[l].push({c:10,k:'R',d:i,o:o.id+'.1',seq:uidN()});
syncShipIdx(i);save();window.__o=o.id;window.__i=i;window.__u=ST.P[i].u;
window.__sent=[];MLLOC=1;
window.mlSendNow=async(D,to,cc,s,b)=>{if(mlNRall(D).length)throw Object.assign(new Error('incompleto'),{local:1});window.__sent.push({n:D.att.map(a=>a.n),k:D.att.map(a=>a.k),s,b});return{ok:true}};
go('orden:'+o.id);"""

FULL = "{hi:'08:00',hf:'09:10',re:'Admin',ev:'S',pl:'ZRY68F3',ch:'Juan Pérez',tel:'646-294-1282',tp:'48 - 49 °F',to:'T1',tq:'T1 - 50 °F'}"

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': 1280, 'height': 900})
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(f'http://127.0.0.1:{PORT}/index.html?modo=local')
    pg.wait_for_timeout(600)
    pg.evaluate(SEED)
    pg.wait_for_timeout(300)
    abierto = lambda: pg.evaluate("!!document.querySelector('#mlroot .mlbox')")

    print('1 · Empaque: la última hielera ya no manda el correo si falta la hoja')
    ok(pg.evaluate("mlCfg('emp').m") == 'rev', 'Empaque terminado abre el borrador (lo de siempre)')
    pg.evaluate("const o=ST.OR.find(q=>q.id==window.__o);ST.B.LF1.push({c:11,k:'R',d:window.__i,o:o.id+'.1',seq:uidN()});f6Start(o);save();render()")
    pg.wait_for_timeout(800)
    ok(not abierto(), 'Con la hoja vacía no se abre el borrador')
    nr = pg.evaluate("mlNR('emp',String(window.__o)).map(x=>x.t)")
    ok(len(nr) == 1 and 'Hoja de empaque' in nr[0] and 'placas' in nr[0], 'Dice qué le falta: la hoja de empaque')

    print('2 · El botón «Enviar por correo» no deja mandar el packing list incompleto')
    pg.evaluate("mlOpen('emp',String(window.__o),null)")
    pg.wait_for_selector('#ml_nr .alb')
    ok(pg.locator('#ml_send').is_disabled(), '«Enviar» está apagado')
    ok('todavía no se puede enviar' in pg.locator('#ml_nr').inner_text().lower(), 'El borrador dice que todavía no se puede')
    ok(pg.locator('#ml_nr [data-mlfix]').count() == 1, 'Trae «Completar ›»')
    pg.screenshot(path=f'{OUT}/borrador_bloqueado.png')
    pg.evaluate("document.getElementById('ml_send').disabled=false;document.getElementById('ml_send').click()")
    pg.wait_for_timeout(300)
    ok(pg.evaluate("window.__sent.length") == 0, 'Aunque se fuerce el botón, no sale nada')
    pg.click('#ml_nr [data-mlfix]')
    pg.wait_for_timeout(400)
    ok(not abierto() and pg.evaluate("V.v") == 'orden' and pg.locator('#f6card').count() == 1, '«Completar ›» cierra el borrador y abre la hoja de empaque')

    print('3 · Al completar la hoja (lo último que faltaba) se abre el correo, una sola vez')
    pg.evaluate("const o=ST.OR.find(q=>q.id==window.__o);o.f=" + FULL + ";o.f.pl='';save();F6O=o.id;render()")
    pg.wait_for_timeout(200)
    pg.fill('#f6_pl', 'ZRY68F3')
    pg.click(f'[data-f6="sv:{pg.evaluate("window.__o")}"]')
    pg.wait_for_selector('#mlroot .mlbox', timeout=3000)
    ok(abierto(), 'Se abre el borrador de «Empaque terminado»')
    ok(not pg.locator('#ml_send').is_disabled() and pg.locator('#ml_nr .alb').count() == 0, 'Ya se puede enviar')
    body = pg.input_value('#ml_b')
    ok('Placas: ZRY68F3' in body and 'Piezas: 21' in body and 'Hieleras: 2 de 2' in body, 'El mensaje trae los datos finales (placas, piezas, hieleras)')
    import re
    ok(re.search(r'Enviado por Admin el \d{1,2} de [A-Z][a-z]+, \d{1,2}:\d\d [ap]\.m\. desde PROPESA-APP\.', body) is not None, 'Firma: «Enviado por Admin el 29 de Noviembre, 7:37 p.m. desde PROPESA-APP.»')
    pg.click('.mlhd [data-mlclose]')
    pg.wait_for_timeout(200)
    pg.evaluate("F6O=window.__o;render()")
    pg.click(f'[data-f6="sv:{pg.evaluate("window.__o")}"]')
    pg.wait_for_timeout(800)
    ok(not abierto(), 'Guardar la hoja otra vez no lo vuelve a abrir')

    print('4 · Recepción: el correo espera la hora final')
    pg.evaluate("ST.NE={...ST.NE,rec:{ev:'rec',m:'rev',to:['u:1'],cc:[],s:'',b:''}};mlRecChk('LF1',true)")
    pg.wait_for_timeout(800)
    ok(not abierto(), 'Sin hora final no se abre')
    ok(any('hora final' in x for x in pg.evaluate("mlNR('rec','LF1').map(x=>x.t)")), 'Dice que falta la hora final')
    pg.evaluate("R_('LF1').hf='10:30';save();mlRecChk('LF1')")
    pg.wait_for_selector('#mlroot .mlbox', timeout=3000)
    ok(abierto() and not pg.locator('#ml_send').is_disabled(), 'Con la hora final se abre y se puede enviar')
    ok('Horario: 8:00 a. m. a 10:30 a. m.' in pg.input_value('#ml_b'), 'El mensaje trae el horario')
    pg.click('#ml_send')
    pg.wait_for_function("!document.querySelector('#mlroot .mlbox')")
    ok(pg.evaluate("window.__sent.length") == 1, 'Sale el Formato 02 terminado')
    pg.evaluate("mlRecChk('LF1')")
    pg.wait_for_timeout(700)
    ok(not abierto(), 'Ya mandado, no se vuelve a abrir')

    print('5 · Recepción con una tina sin terminar (en rojo)')
    pg.evaluate("RT=rtNew(R_('LF1'));RT.inc=[3];RT.tn[3]={g:'12',z:''}")
    ok(any('sin terminar' in x for x in pg.evaluate("mlNR('rec','LF1').map(x=>x.t)")), 'No está lista mientras haya una tina en rojo')
    pg.evaluate("RT=null")

    print('6 · «+ Agregar PDF» solo ofrece PDF terminados')
    pg.evaluate("const l='LF2';ST.R.push({id:'R-'+uidS(),lot:l,origin:'Y',tank:'T1',rdate:dLoc(),time:'08:00',date:fd(dLoc()),tn:[[5,S[1],10000]],final:null,closed:false,tts:{T1:58},tpn:57,tpx:59});ST.B[l]=[];const o=ST.OR.find(q=>q.id==window.__o);ST.B[l].push({c:9,k:'R',d:window.__i,o:o.id+'.1',seq:uidN()});o.lines[0].boxes=3;save()")
    pg.evaluate("ST.OR.find(q=>q.id==window.__o).lines[0].boxes=2;ST.B.LF2[0].o='x';save()")
    pg.evaluate("mlOpen('emp',String(window.__o),null)")
    pg.wait_for_selector('#ml_atts')
    rest = pg.evaluate("mlRest(MLD).map(c=>c.k+'|'+c.arg)")
    ok('rec|LF1' in rest, 'Ofrece el Formato 02 terminado')
    pg.evaluate("R_('LF1').hf='';save()")
    rest = pg.evaluate("mlRest(MLD).map(c=>c.k+'|'+c.arg)")
    ok('rec|LF1' not in rest, 'No ofrece uno sin terminar')
    pg.evaluate("R_('LF1').hf='10:30';save()")
    pg.click('.mlhd [data-mlclose]')

    print('7 · Cerrar el embarque pide la hoja completa')
    pg.evaluate("ST.OR.find(q=>q.id==window.__o).f.tel='';save()")
    pg.evaluate("closeP(window.__i)")
    pg.wait_for_timeout(300)
    ok(not pg.evaluate("ST.P[window.__i].closed"), 'Con la hoja incompleta no se cierra')
    ok(pg.evaluate("V.v") == 'orden' and pg.evaluate("F6O") == pg.evaluate("window.__o"), 'Lleva a la hoja de empaque de la orden')
    ok('teléfono' in pg.locator('#toast').inner_text().lower(), 'El aviso dice qué falta')
    ok(any('Hoja de empaque' in x['t'] for x in pg.evaluate("shipIssues(window.__i)")), 'Sale en los pendientes del embarque, con a dónde ir')
    pg.evaluate("ST.OR.find(q=>q.id==window.__o).f.tel='646-294-1282';save();mlOpen('embu',window.__u,null)")
    pg.wait_for_selector('#ml_nr')
    ok(pg.locator('#ml_send').is_disabled() and 'todavía no se cierra' in pg.locator('#ml_nr').inner_text(), 'El informe de un embarque abierto no se manda')
    pg.click('.mlhd [data-mlclose]')
    pg.evaluate("ST.NE={...ST.NE,emb:{ev:'emb',m:'rev',to:['u:1'],cc:[],s:'',b:''}};closeP(window.__i)")
    pg.wait_for_selector('#mlroot .mlbox', timeout=3000)
    ok(pg.evaluate("ST.P[window.__i].closed") and not pg.locator('#ml_send').is_disabled(), 'Con la hoja completa se cierra y el informe se puede mandar')
    pg.click('.mlhd [data-mlclose]')

    print('8 · Modo piso: el paso «Cerrar» con la hoja incompleta')
    pg.evaluate("const p=ST.P[window.__i];p.closed=false;ST.OR.find(q=>q.id==window.__o).f.ch='';save();PISO=true;go('pcer:'+p.u);PCE.s=3;render()")
    t = pg.locator('#main').inner_text()
    ok('Falta la hoja de empaque' in t and pg.locator('[data-pce="cerrar"]').count() == 0, 'No ofrece «Cerrar embarque» y dice que falta la hoja')
    ok(pg.locator('[data-go^="f6:"]').count() >= 1, 'Ofrece «Completar hoja»')
    pg.evaluate("PISO=false")

    print('9 · Firma vieja guardada en Administración → Correos')
    pg.evaluate("ST.NE={...ST.NE,emp:{ev:'emp',m:'rev',to:[],cc:[],s:'x',b:'Hola\\n\\nEnviado por {quien} el {fecha} desde PROPESA — Procesos y Operaciones.'}}")
    ok(pg.evaluate("mlCfg('emp').b").endswith('desde PROPESA-APP.'), 'Se cambia sola a «desde PROPESA-APP.»')
    ok(pg.evaluate("mlFecha(new Date(2026,10,29,19,37))") == '29 de Noviembre, 7:37 p.m.', 'Fecha como la pidió el usuario')
    ok(pg.evaluate("mlFecha(new Date(2026,0,5,9,5))") == '5 de Enero, 9:05 a.m.', 'Mañana: a.m.')

    print('10 · Sin errores de JavaScript')
    ok(not errs, 'Sin errores: ' + '; '.join(errs[:3]))
    b.close()

if srv:
    srv.terminate()
print('TODO BIEN' if not MAL else f'FALLARON {len(MAL)}: ' + '; '.join(MAL))
