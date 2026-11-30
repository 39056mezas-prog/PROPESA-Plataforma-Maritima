"""Prueba PROPESA (entradas_t): la hoja de varias recepciones de Modo piso («pent») ya no existe desde la v1.43.0.
v1.61.0: la prueba vieja de esa hoja se quitó; queda que «Registrar recepción» abre la recepción por tinas y que «pent» (guardada en una tablet) lleva al inicio.
Uso: python3 -m http.server 8765 en la carpeta del proyecto y luego python3 -I pruebas/entradas_t.py"""
import json
from playwright.sync_api import sync_playwright
import os,shutil,tempfile
BASE=os.environ.get('BASE','http://localhost:8765/index.html?modo=local')  # modo local: nunca toca la base real
OUT=os.environ.get('OUT') or tempfile.mkdtemp(prefix='propesa-');os.makedirs(OUT,exist_ok=True)
_D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'datos')
for _f in os.listdir(_D):shutil.copy(os.path.join(_D,_f),OUT)
T=OUT.rstrip('/')+'/'
seed=open(T+'seed.json').read();errs=[]
def chk(c,m):print(('PASS ' if c else 'FAIL ')+m)
def st(pg):return json.loads(pg.evaluate("localStorage.getItem('propesa-v4')"))
def login(pg,vw,sch='light',fs=None):
    pg.goto(BASE);pg.evaluate('s=>{localStorage.clear();localStorage.setItem("propesa-v4",s)}',seed)
    if fs:pg.evaluate(f"localStorage.setItem('propesa-fs','{fs}')")
    pg.reload();pg.fill('#le','piso@propesa.mx');pg.fill('#lp','piso123');pg.click('[data-a=lg]');pg.click('.pt.p2')
    # v1.42.0: «Registrar recepción» abre la recepción por tinas; la hoja de varias recepciones queda solo para terminar las que ya estaban empezadas
    chk(pg.evaluate("V.v")=='rtin','Modo piso: «Registrar recepción» abre la recepción por tinas');pg.evaluate("go('pent')")
EXTRA={'tempT':'58','tempP':'59-61','kgbox':'18','desp':'0'}
def extra(pg,u,vals=EXTRA):
    """v1.8.2: los datos de «Más» son obligatorios: los llena abriendo «Más» y lo deja como estaba."""
    was=pg.evaluate(f"!!(PEN.rows.find(r=>r.u=={u})||{{}}).open")
    if not was:pg.click(f'[data-pa="more:{u}"]')
    for k,v in vals.items():pg.fill(f'[data-pr="{u}:{k}"]',v)
    if not was:pg.click(f'[data-pa="more:{u}"]')
def fill_row(pg,u,prov,tank,lot,kgs,more=True):
    pg.select_option(f'[data-pr="{u}:origin"]',{'Emancipación':'2','Leyes de Reforma':'3'}.get(prov,'1'))
    if tank:pg.select_option(f'[data-pr="{u}:tank"]',tank)
    pg.fill(f'[data-pr="{u}:lot"]',lot)
    for i,k in enumerate(kgs):
        if k!='':pg.fill(f'[data-pr="{u}:k{i}"]',str(k))
    if more:extra(pg,u)
with sync_playwright() as p:
    b=p.chromium.launch()
    pg=b.new_page(viewport={'width':1180,'height':820});pg.on('pageerror',lambda e:errs.append(str(e)))
    login(pg,(1180,820));pg.wait_for_timeout(200)
    chk(pg.evaluate("V.v")=='piso','«pent» (pantalla que ya no existe) lleva al inicio de Modo piso')
    chk(not errs,'sin errores de JavaScript '+str(errs[:3]))
    b.close()
