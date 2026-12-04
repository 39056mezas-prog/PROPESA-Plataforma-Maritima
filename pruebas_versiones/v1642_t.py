"""v1.64.2 · Acceso: la vista previa al estilo iOS y Enter para entrar desde el correo. Uso: python3 -I pruebas_versiones/v1642_t.py"""
import os, json
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/index.html?modo=local'); fails = []; errs = []
def chk(c, m):
    print(('PASS ' if c else 'FAIL ') + m)
    if not c: fails.append(m)
U = {'PK': 1, 'BN': 0, 'L': [], 'N': 0, 'R': [], 'B': {}, 'P': [], 'O': [], 'M': {}, 'OR': [], 'ORc': 1, 'E0': 1,
     'U': [{'id': 7, 'name': 'Jefe de planta', 'email': 'jefe@x.mx', 'role': 'admin', 'notify': True}]}
def abrir(b, w, h, theme=None):
    pg = b.new_page(viewport={'width': w, 'height': h}); pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE); pg.evaluate('localStorage.clear()'); pg.evaluate('d=>localStorage.setItem("propesa-v4",d)', json.dumps(U))
    if theme: pg.evaluate(f'localStorage.setItem("propesa-theme","{theme}")')
    pg.reload(); pg.wait_for_selector('#le'); return pg
with sync_playwright() as p:
    b = p.chromium.launch()
    for th in (None, 'dark'):
        pg = abrir(b, 1440, 900, th); t = th or 'claro'
        st = pg.evaluate("""(()=>{const c=(s,k)=>getComputedStyle(document.querySelector(s))[k];return {sb:c('.aum .mks','backgroundColor'),hb:c('.aum .mkh','borderBottomWidth'),ti:c('.aum .mkti i','display'),cb:c('.aum .mkc','borderTopWidth'),ink:c('.aum .mki b','color')}})()""")
        chk(st['sb'].startswith('rgba(36, 46, 66'), f'{t}: el menú de la vista previa es vidrio oscuro de la app, ya no el azul marino viejo ({st["sb"]})')
        chk(st['hb'] == '0px' and st['ti'] == 'none', f'{t}: la barra no lleva la línea azul ni el cuadrito azul marino junto a «Centro»')
        chk(st['cb'] == '0px' and st['ink'] == 'rgb(242, 245, 250)', f'{t}: tarjetas sin marco y letra clara (la vista previa va siempre en oscuro)')
        pg.close()
    pg = abrir(b, 1440, 900); pg.click('.auo'); pg.wait_for_timeout(600)
    pg.fill('#le', 'jefe@x.mx'); pg.keyboard.press('Enter')
    chk(pg.evaluate('document.activeElement.id') == 'lp' and pg.locator('#le').count() == 1, 'Enter en el correo con la contraseña vacía pasa a la contraseña (no entra todavía)')
    pg.fill('#lp', 'cualquiera1'); pg.focus('#le'); pg.keyboard.press('Enter'); pg.wait_for_timeout(700)
    chk(pg.locator('#le').count() == 0, 'Enter en el correo con la contraseña escrita entra, sin el mouse')
    pg.close(); pg = abrir(b, 1440, 900); pg.click('.auo'); pg.wait_for_timeout(600)
    pg.fill('#le', 'jefe@x.mx'); pg.fill('#lp', 'cualquiera1'); pg.keyboard.press('Enter'); pg.wait_for_timeout(700)
    chk(pg.locator('#le').count() == 0, 'Enter en la contraseña sigue entrando')
    b.close()
chk(not errs, 'sin errores en la consola ' + str(errs[:3]))
print('TODO BIEN' if not fails else f'{len(fails)} FALLAS')
