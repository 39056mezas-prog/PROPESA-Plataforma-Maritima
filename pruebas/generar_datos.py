"""Prueba PROPESA (generar_datos). Uso: python3 -m http.server 8765 en la carpeta del proyecto y luego python3 -I pruebas/generar_datos.py"""
import json
from playwright.sync_api import sync_playwright
import os,shutil,tempfile,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from recep import recibir
BASE=os.environ.get('BASE','http://localhost:8765/index.html?modo=local')  # modo local: nunca toca la base real
OUT=os.environ.get('OUT') or tempfile.mkdtemp(prefix='propesa-');os.makedirs(OUT,exist_ok=True)
_D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'datos')
for _f in os.listdir(_D):shutil.copy(os.path.join(_D,_f),OUT)
T=OUT.rstrip('/')+'/'
FIX="localStorage.clear();localStorage.setItem('propesa-v4',JSON.stringify({PK:1,BN:0,L:[],N:0,R:[],B:{},P:[],O:[],M:{},OR:[],ORc:1,E0:1,T:[],RN:120,U:[{id:1,name:'Ana Torres',email:'admin@propesa.mx',pw:'admin123',role:'admin',notify:true},{id:2,name:'Luis Meza',email:'piso@propesa.mx',pw:'piso123',role:'piso',notify:true},{id:3,name:'Dirección',email:'consulta@propesa.mx',pw:'ver123',role:'consulta',notify:false}]}))"  # usuarios SOLO para pruebas

with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1180,'height':820})
    pg.goto(BASE);pg.evaluate(FIX);pg.reload()
    pg.fill('#le','admin@propesa.mx');pg.fill('#lp','admin123');pg.click('[data-a=lg]')
    # v1.43.0: recepción por tinas (pruebas/recep.py), como una persona
    for lot,pv in [('WLRCO051026A','1'),('WLRCO061026B','2')]:
        recibir(pg,lot,pv=pv,kz=[120.5,300,410.25,95],tank='T1',tt='58.5',tpn='59',tpx='62',por=95)
    for etd,rows in [('2026-10-12',[('HXH',3),('ZSM',2)]),('2026-10-13',[('RSK',2)])]:
        pg.click('.sb [data-go=ordenes]');pg.fill('#no_etd',etd);pg.click('[data-oa=new]')
        for j,(cli,n) in enumerate(rows):
            (pg.locator('[data-oa=add]').count() and pg.click('[data-oa=add]'));pg.select_option('#ol_city','PVG');pg.select_option('#ol_cons',index=j);pg.fill('#ol_n',str(n));pg.fill('#ol_z0',str(n));pg.click('[data-oa=ln]')
    pg.click('main .shp [data-go^="emb:"] >> nth=0');pg.click('[data-shq^="ask:join"] >> nth=0');pg.click('#shq [data-shq=ok]')  # v1.24.0: se junta en el embarque
    pg.click('.sb [data-go=empaque]')
    for _ in range(8):
        btns=pg.locator('[data-go^="empacar:"]:has-text("Empacar"), [data-go^="empacar:"]:has-text("Seguir")')
        if btns.count()==0:break
        btns.first.click()
        pg.click('[data-pk^="lot:"] >> nth=0')
        r=0  # v1.60.0: solo salen la hielera que se llena y la siguiente; cada una se guarda sola al completarla
        while pg.locator('#pk_c0').count() and r<200:
            pg.fill('#pk_c0',str(18+(r%6)*3));pg.click(f'#pkr0 [data-pk^="k:"] >> nth={r%3}');pg.wait_for_timeout(60);r+=1
        pg.click('[data-pk=addall]');pg.wait_for_timeout(80)
        pg.fill('#ntx','Hielera con 2 piezas débiles, revisar al llegar.');pg.click('[data-ev^=save]')
        pg.click('.sb [data-go=empaque]')
    open(T+'seed.json','w').write(pg.evaluate("localStorage.getItem('propesa-v4')"))
    b.close()
print(len(open(T+'seed.json').read()))
