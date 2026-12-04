"""v1.64.2 · Acceso: la vista previa al estilo iOS sigue el tema del sistema y Enter para entrar desde el correo. Uso: python3 -I pruebas_versiones/v1642_t.py"""
import os, json
from playwright.sync_api import sync_playwright
BASE = os.environ.get('BASE', 'http://localhost:8765/index.html?modo=local'); fails = []; errs = []
def chk(c, m):
    print(('PASS ' if c else 'FAIL ') + m)
    if not c: fails.append(m)
U = {'PK': 1, 'BN': 0, 'L': [], 'N': 0, 'R': [], 'B': {}, 'P': [], 'O': [], 'M': {}, 'OR': [], 'ORc': 1, 'E0': 1,
     'U': [{'id': 7, 'name': 'Jefe de planta', 'email': 'jefe@x.mx', 'role': 'admin', 'notify': True}]}
def abrir(b, w, h, theme=None, cs='light'):
    pg = b.new_page(viewport={'width': w, 'height': h}, color_scheme=cs); pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE); pg.evaluate('localStorage.clear()'); pg.evaluate('d=>localStorage.setItem("propesa-v4",d)', json.dumps(U))
    if theme: pg.evaluate(f'localStorage.setItem("propesa-theme","{theme}")')
    pg.reload(); pg.wait_for_selector('#le'); pg.wait_for_function("(()=>{const i=document.querySelector('.aum .mkimg');return i&&i.complete&&i.naturalWidth>0})()", timeout=5000); return pg
ST = "(()=>{const c=(s,k)=>getComputedStyle(document.querySelector(s))[k];return {sb:c('.aum .mks','backgroundColor'),hb:c('.aum .mkh','borderBottomWidth'),ti:c('.aum .mkti i','display'),cb:c('.aum .mkc','borderTopWidth'),ink:c('.aum .mki b','color'),src:document.querySelector('.aum .mkimg').getAttribute('src')}})()"
with sync_playwright() as p:
    b = p.chromium.launch()
    # el tema del sistema manda; lo elegido en Ajustes gana
    for t, th, cs, dk in [('sistema claro', None, 'light', 0), ('sistema oscuro', None, 'dark', 1), ('Ajustes: claro con sistema oscuro', 'light', 'dark', 0), ('Ajustes: oscuro con sistema claro', 'dark', 'light', 1)]:
        pg = abrir(b, 1440, 900, th, cs); st = pg.evaluate(ST)
        chk(st['hb'] == '0px' and st['ti'] == 'none' and st['cb'] == '0px', f'{t}: barra sin la línea azul ni el cuadrito azul marino; tarjetas sin marco')
        if dk: chk(st['sb'].startswith('rgba(36, 46, 66') and st['ink'] == 'rgb(242, 245, 250)' and st['src'] == 'acceso-planta-oscuro.png', f'{t}: vista previa en oscuro, con la planta oscura ({st})')
        else: chk(st['sb'].startswith('rgba(248, 250, 252') and st['ink'] == 'rgb(0, 0, 0)' and st['src'] == 'acceso-planta.png', f'{t}: vista previa en claro ({st})')
        pg.close()
    pg = abrir(b, 1440, 900, None, 'light'); pg.emulate_media(color_scheme='dark'); pg.wait_for_timeout(200)
    chk(pg.evaluate(ST)['src'] == 'acceso-planta-oscuro.png', 'si el sistema cambia a oscuro con el acceso abierto, la planta cambia sola'); pg.close()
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
