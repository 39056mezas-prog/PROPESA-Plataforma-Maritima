"""v1.59.0 · El README enseña la versión arriba (pedido del usuario: «que se vea la versión en la página principal de GitHub»).
Revisa que el distintivo, el texto «Versión actual» y APPV de index.html sean la primera versión del CHANGELOG.
Uso: python3 -I pruebas/readme_version_t.py (no necesita servidor)."""
import os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rd = lambda f: open(os.path.join(R, f), encoding='utf-8').read()
v = re.search(r'^## (\d+\.\d+\.\d+)', rd('CHANGELOG.md'), re.M).group(1)
md, ix = rd('README.md'), rd('index.html')
def chk(c, m): print(('PASS ' if c else 'FAIL ') + m)
top = md[:1500]
chk(f'versi%C3%B3n-{v}-' in top, f'distintivo de versión {v} arriba del README')
chk(f'**Versión actual: {v}**' in top, f'«Versión actual: {v}» arriba del README')
chk(f"APPV='{v}'" in ix, f"APPV de index.html es {v}")
chk(len(set(re.findall(r'versi%C3%B3n-(\d+\.\d+\.\d+)-', md))) == 1, 'una sola versión en los distintivos')
