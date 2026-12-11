# HISTORIAL.md · Bitácora completa del proyecto

> Registro cronológico de todas las rondas de trabajo (antes `PROYECTO_PROPESA.md`). Las secciones 0–15 son la foto del proyecto al inicio; las rondas con fecha van al final, de la más vieja a la más nueva.
> **La información vigente está en los demás archivos de `docs/`.** Si algo de aquí los contradice, valen ellos y el código. Agrega cada ronda nueva al final.

---

## 0. Cómo usar este archivo

1. Abre una conversación nueva (o un proyecto de Claude) y sube **este .md** y **`index.html`** (el código es la fuente de verdad; está dentro de `propesa-procesos-y-operaciones.zip`).
2. Pega un primer mensaje como este:

   > Lee `PROYECTO_PROPESA.md` e `index.html`. Vamos a seguir con PROPESA — Procesos y Operaciones. Antes de cambiar nada, dime en 5 líneas qué entendiste del proceso y qué tarea del To-do vamos a atacar. No cambies el flujo ni los textos sin confirmármelo.

3. Pide **un cambio a la vez**, con una prueba al final. Los cambios grandes se validan primero con el equipo de piso (ver sección 9).
4. Después de cada sesión actualiza las secciones **4 (Estado)**, **12 (Decisiones abiertas)** y **13 (To-do)** de este archivo.

---

## 1. Qué es PROPESA y qué hace la plataforma

- **Empresa:** Proveedor del Pescador S.A. de C.V. (PROPESA), Ensenada, B.C. Langosta roja viva en almacenaje húmedo (tanques) y exportación por vía aérea a China.
- **Objetivo de la plataforma:** seguir cada lote de langosta desde que entra hasta que se envía y se calcula su mortalidad, en una tablet, por personal de piso con poca experiencia técnica (manos mojadas o con guantes, poca luz).
- **Principio de diseño:** quien mire la pantalla debe entender **dónde está, qué sigue y qué falta**.

### Flujo final (decidido por el usuario)

**Entrada → Órdenes → Empaque → Embarque → Mortalidad final**

| # | Paso | Qué se hace | Quién |
|---|---|---|---|
| 1 | **Entrada** | Se captura el formato de recepción del lote: fecha, hora, proveedor, tanque, temperaturas, lote (mayúsculas automáticas), kg por caja en tanque, kg por talla, kg total, kg desperdicio. | Administrador |
| 2 | **Órdenes** | Pedido de un empaque: ciudad destino → consignatario → cliente final → cajas. | Administrador |
| 3 | **Empaque** | Al empacar cada pedido se cuentan las langostas de cada caja (lote, piezas vivas, categoría). La caja se numera ahí. | Administrador y encargado de piso |
| 4 | **Embarque** | Un embarque puede juntar varias órdenes (mismo destino y consignatario). Por cada consignación: tallas, peso bruto, plan de carga, cierre del empaque e informe por correo. | Administrador |
| 5 | **Mortalidad final** | Conteo final por lote y langostas vivas al llegar; se calcula la pérdida. | Administrador y piso (captura); admin cierra |

**Hecho clave del negocio (corregido por el usuario):** en los tanques las cajas **no se numeran ni se cuentan**. Solo se conocen los **kilos por talla** del lote. El conteo de piezas por caja se hace **al empacar cada pedido**.

### Glosario

- **Lote:** una entrada de producto. Código tipo `WLRCO170926` = `WLR` (langosta roja) + proveedor (`CO` Cooperativa/SCPP Ensenada, `EM` Emancipación, `LE` Leyes de Reforma) + fecha `ddmmyy`. *(Inferido de los PDFs; confirmar.)*
- **Tallas (gramos):** 491-610, 611-850, 851-1220, 1221-UP. En el papel también aparecen como 0-650, 651-850, 851-1250, 1251-UP.
- **Caja / hielera:** en la plataforma se tratan como lo mismo. Una caja lleva 16 kg netos y 20 kg brutos (según la orden a proveedor).
- **Consignatario:** a quién se factura en China (lista oficial de 7).
- **Cliente final:** código de 3 letras (HXH, ZSM, ZYX, RSK, LHD, HSF, HYG, HJX, LMD, MXH). Una orden a PVG se reparte entre varios clientes.
- **Consignación:** en la plataforma, cada grupo (orden + ciudad + consignatario) genera una consignación en Embarque, llamada p. ej. `PVG · YISHUNHAI · 07/10`.
- **ETD:** fecha de empaque/salida de la orden.
- **PVG / HKG / XMN / SZX / CAN / SIN:** Shanghái, Hong Kong, Xiamen, Shenzhen, Guangzhou, Singapur.

---

## 2. Documentos de origen (los PDFs que dio el usuario)

| Documento | Qué contiene | ¿Ya está en la plataforma? |
|---|---|---|
| `PROPESA_Control_Recepcion.pdf` | Registro de control de recepción y tallas (fecha, hora, proveedor, tanque, T°F tanque, T°F producto, lote, kg por caja, kg por talla, total, desperdicio) | **Sí**: es el formulario de Entrada |
| `control_de_pesos_y_tallas.pdf` (Formato 02, FL 003) | Pesos por tina (1-180), totales por talla, cajas completas/incompletas, observaciones, temperatura 57.7–62.2 °F | **No** |
| `Recepcion_Variedades.pdf` | Registro de envío/logística: fecha, destino, consignatario, color de tape, proveedor, tanque, temperaturas, lotes mezclados, kg por talla, cajas, % mortalidad, temp. de arribo | **No** (solo se calcula mortalidad) |
| `orden_a_proveedor.pdf` | Orden con ETD, cliente, destino, cajas por cliente, cajas total por destino, peso neto y bruto | **Sí**: base del módulo Órdenes |
| `tabla_logistica.pdf` | Registro por cliente y destino (PVG, XMN, HKG) con cantidad de cajas y kg neto | Parcial (no se cargó) |
| `lista_de_consignatarios.pdf` | Lista oficial de 7 consignatarios con dirección, contacto y USCI | **Sí** (constante `CONS`) |
| `packing_list.pdf` (Formato 06) | Packing list por caja: número, piezas vivas, cliente; encabezado con placas, chofer, horas, temperaturas, peso bruto | Parcial (packing list sí; encabezado no) |
| Fotos | Tanques, langostas, pesaje, tarima (ya no están en la demo) | Solo como "Fotos y notas" |

Los nombres chinos de los clientes vienen ocultos (■■■) en los PDFs.

---

## 3. Estructura del proyecto

```
propesa-procesos-y-operaciones/
├── index.html              ← TODA la aplicación (HTML + CSS + JS, ~100 KB, sin dependencias)
├── manifest.webmanifest    ← "Agregar a pantalla de inicio" en tablet
├── favicon.svg · icon-192.png · icon-512.png · apple-touch-icon.png
├── vercel.json             ← encabezados de seguridad y caché
├── .gitignore
└── README.md               ← flujo, primer uso, despliegue, pruebas y vuelta atrás
├── CHANGELOG.md            ← cambios por versión
```

- **Sin build, sin npm.** Se abre con doble clic o con `python3 -m http.server`.
- **Despliegue:** GitHub + Vercel (Framework Preset: *Other*, sin comando de compilación ni carpeta de salida).
- **Archivo suelto:** `PROPESA_Procesos_y_Operaciones.html` es la misma app en un solo archivo.

---

## 4. Estado actual (qué funciona y qué falta)

**Funciona (todo en el navegador):**
- Acceso con 3 usuarios y 3 roles.
- Entrada: formulario con los campos del formato en papel, tabla igual al formato, detalle de lote, edición y eliminación.
- Órdenes: crear orden, agregar/eliminar líneas, totales netos/brutos, avance de empaque, packing list y descarga CSV.
- Empaque: agregar cajas por cliente (lote, piezas, categoría), numeración automática, quitar cajas, bloqueo si el empaque está cerrado.
- Embarque: consignaciones creadas por las órdenes, plano de camión dinámico (210 hieleras), distribución por talla editable, peso bruto calculado, avisos, cierre con informe (PDF en Administración → Informes de cierre).
- Mortalidad final: conteo final por lote, cierre de lote, langostas vivas por envío, gráficas.
- Fotos y notas (hasta 6 por nota, cámara o galería) en Entrada, lote, Empaque, Embarque, Mortalidad final y Temperatura.
- Panel con "Tu siguiente paso", totales, tablero de lotes y actividad.
- Accesibilidad básica: foco visible, saltar al contenido, tamaño de letra (3 botones A), objetivos táctiles grandes, menú lateral que se oculta en teléfono.
- Los formularios **conservan lo escrito** si hay un error.

**Límites de la v1.0 / no existe todavía:**
- **Los datos viven solo en `localStorage` de cada navegador.** Nada se comparte entre dispositivos (respaldo `.json` para pasarlos).
- Usuarios creados en la app (Configuración inicial + Administración); contraseñas con hash SHA-256, validadas en el navegador (no es seguridad de servidor).
- «Enviar por correo» = menú de compartir / `mailto:`; no hay servidor de correo.
- **Temperatura:** bitácora real `ST.T` (ya no hay datos de ejemplo).
- No hay captura de: Formato 02 (pesos por tina), encabezado del packing list (placas, chofer, horas), color de tape, temperatura de arribo.
- El logo es una **recreación en SVG** (no el archivo original).

La plataforma **inicia vacía y sin usuarios**: pide crear el Administrador (`setupView`). «Borrar los datos de este equipo» (Administración, escribir BORRAR) la regresa a ese punto.

---

## 5. Arquitectura técnica

### Patrón general
- **Una sola página** con JavaScript vanilla. Render por plantillas de texto (`` `...${x}...` ``) que se escriben en `#app.innerHTML`.
- Estado global `ST` (objeto). `render()` vuelve a dibujar todo; `save()` guarda `ST` en `localStorage` con la clave **`propesa-v4`**. El tamaño de letra se guarda aparte en `propesa-z`.
- `go('ruta:parámetro')` cambia de página (`V = {v, id}`) y llama a `render()`.
- `E()` escapa texto antes de ponerlo en HTML. **Usar siempre `E()` con texto del usuario.**

### Rutas (`PG`) y paso del menú (`STEP`)
`inicio, recepcion, lote:<lote>, ordenes, orden:<id>, empaque, empacar:<ordenId>.<lineaId>, embarques, emb:<índice>, cierre, temperatura, admin, buscar:<texto>`

| Paso del menú | Rutas |
|---|---|
| 1 Entrada | `recepcion`, `lote` |
| 2 Órdenes | `ordenes`, `orden` |
| 3 Empaque | `empaque`, `empacar` |
| 4 Embarque | `embarques`, `emb` |
| 5 Mortalidad final | `cierre` |

*Los nombres internos de ruta no se cambiaron (p. ej. `recepcion` y `cierre`); solo cambiaron los textos visibles.*

### Eventos
Un manejador de clic principal usa atributos `data-*`: `data-go` (navegar), `data-a` (acciones: `sv`, `nf`, `el`, `dl`, `mv`, `cl`, `su`…). Hay manejadores propios (se registran con `document.addEventListener`) para: notas y fotos (`data-ev`), órdenes (`data-oa`), empaque (`data-pk`), tamaño de letra (`data-z`), tallas del embarque (`data-zs`).

### Funciones clave
`render, go, save, load, seed, migratePK, cleanOrders` · páginas: `inicio, recepcion, lote, ordenes, orden, empaque, empacar, embarques, emb, cierre, temperatura, admin` · lógica: `post` (movimientos), `bal` (existencia en gramos), `calc` (mortalidad por lote), `gross` (peso bruto), `shipFor / syncShip` (consignaciones desde órdenes), `ordAssigned / ordBoxes / ordTot / ordAsg`, `shipIssues / shipAlert` (alertas), `closeP / closeLot`, `saveLot / saveU` (formularios), `renderKeep / fail` (conservan lo escrito), `evid` (fotos y notas), `truck` (plano del camión), `nxt` (siguiente paso), `iconize` (convierte ⚠ ✔ ✕ ☰ ● en íconos SVG).

### Constantes
`KGN=16` kg netos/caja · `KGB=20` kg brutos/caja · `S` tallas · `SL` etiquetas de talla del formato · `TK` tanques T1–T6 · `RC` categorías · `CONS` consignatarios · `PORTS` ciudades · `CLI0` códigos de cliente · `STG` etapas del lote · `ROLE` · `PAL`/`XC` colores.

### Convenciones
- Los kilos se guardan en **gramos** (`m`), se muestran en kg con `f()`.
- Fechas: `rdate` ISO (`YYYY-MM-DD`) y `date` en `dd/mm/aaaa`. Las órdenes usan `etd` ISO.
- Cualquier cambio de estructura de datos debe traer **migración** con una bandera (`PK`, `ORc`, `E0`) para no romper los datos ya guardados en el navegador.
- Mantener la página en un solo archivo hasta tener backend.

---

## 6. Modelo de datos (`ST`)

```js
ST = {
  PK:1, BN:0, ORc:1, E0:1,          // banderas de migración y contador de cajas (BN)
  U:[{id,name,email,pw,role,notify}],// usuarios; role: 'admin' | 'piso' | 'consulta'
  R:[{                              // lotes (entradas)
    id,'R-0121', lot, origin /*proveedor*/, tank, rdate, time, date,
    tempT /*°F tanque*/, tempP /*°F producto, texto/rango*/, kgbox, desp /*kg desperdicio*/,
    final /*kg conteo final|null*/, closed
  }],
  L:[{id,t,type,lot,size,m /*gramos*/,rev,rc}],   // movimientos de existencia por talla (RECEPCION, SALIDA_EMBARQUE…)
  B:{ [lot]:[{ c /*piezas vivas*/, k /*'R'|'V'|'B'*/, d /*índice en P*/, o /*'ordenId.lineaId'*/, seq }] }, // SOLO cajas ya empacadas
  OR:[{ id, etd, lines:[{id,city,cons /*índice en CONS*/,cli,boxes}], sh:{ 'CIUDAD|cons': índiceEnP } }],
  P:[{ n, z0, col, exp, h /*hieleras*/, z:[4 tallas en hieleras], c:[[nombre,kgUnit,cantidad]], alive, closed }], // consignaciones
  O:[{subject,t,…}],                // informes de cierre
  T:[{id,t,tank,a,s,p,by}],         // lecturas de temperatura (°F)
  M:{ [clave]:[{id,t,by,text,ref,imgs:[dataURL]}] } // fotos y notas; claves: 'recepcion','lote:<l>','emp:<oid.lid>','emb:<i>','cierre','temp'
}
```

---

## 7. Reglas de negocio implementadas

- **Existencia por lote** = suma de movimientos (`L`). La entrada crea un movimiento `RECEPCION` por talla. La salida a embarque se registra como movimiento **manual** en la página del lote. *Empacar una caja NO descuenta kilos.*
- **Kg total de entrada** = suma de las 4 tallas (solo lectura, se calcula). **Desperdicio** es un dato informativo; no resta existencia.
- **Orden:** neto = cajas × 16 kg; bruto = cajas × 20 kg. Una línea no admite más cajas empacadas que las pedidas.
- **Consignación:** se crea una por (orden + ciudad + consignatario). Sus hieleras = cajas de la orden. Peso bruto = hieleras × (1.4 hielera + 1.5 gel + 16 producto + 0.7 caja de cartón) = **19.6 kg/hielera**.
- **Alertas de embarque (rojo):** peso bruto ≠ formato, tallas ≠ hieleras (con tallas en 0 también avisa), cajas sin cantidad/categoría, sin cajas empacadas.
- **Cerrar empaque (solo admin):** requiere al menos una caja empacada; guarda el informe de cierre (Administración → Informes de cierre, con PDF).
- **Mortalidad por lote:** esperado (existencia) − conteo final, y su %. El conteo final no puede exceder lo esperado. **Por envío:** enviadas − vivas al llegar.
- **Bloqueos:** con el empaque cerrado no se agregan ni quitan cajas de ese destino. No se elimina un lote con cajas empacadas para envíos. No se elimina una línea con cajas.
- **Plano del camión:** 10 celdas (2 filas × 5 columnas) de 15/20/20/25/25 hieleras = 210. Se llena desde la cabina; avisa si se excede.

---

## 8. Roles y permisos

| Acción | Administrador | Encargado de piso | Consulta |
|---|---|---|---|
| Ver todo | Sí | Sí | Sí |
| Empacar cajas, capturar conteos finales (`can('box')`, `can('fin')`) | Sí | Sí | No |
| Fotos y notas | Sí | Sí | No |
| Crear/editar/eliminar entradas y órdenes (`can('lot')`) | Sí | No | No |
| Cerrar empaques y lotes | Sí | No | No |
| Usuarios y administración | Sí | No | No |

Sin usuarios precargados. Las pruebas automáticas crean sus propios usuarios de prueba (solo dentro de `pruebas/`).

---

## 9. Diseño y preferencias del usuario (importante: ya se discutieron)

### Lo que el usuario pidió y se mantiene
- **Logo PROPESA** en el menú lateral y en el acceso; **pequeño** (≈128 px en el menú); **blanco** sobre fondos oscuros.
- **Menú lateral azul marino** con los pasos numerados e íconos de dibujo (no emojis).
- **Campos de captura con relleno blanco**, menús desplegables con flecha propia, números sin flechitas, teclado numérico en tablet, texto seleccionado al tocar.
- **Azul solo en secciones de marca** (menú, encabezado, banner, acceso). Fondo y textos neutros.
- **Pendientes y discrepancias en rojo y llamativos**, con ícono y texto (no solo color).
- **Cierre/Mortalidad final NO va en rojo como faltante** (es el último paso).
- **Colores de consignaciones PVG/HKG parecidos a los originales** (verde azulado, dorado, violeta).
- **Optimizado para tablet:** objetivos táctiles grandes, rejillas que se adaptan, menú fijo en tablet y desplegable en teléfono.
- **Los formularios no deben borrar lo escrito** cuando hay un error.
- Un usuario no técnico debe poder usarla: textos simples, un paso a la vez, mensajes claros.

### Lo que el usuario RECHAZÓ (no volver a hacerlo sin preguntar)
- El **sistema de color semántico oscuro** (cian/verde/ámbar/rojo/morado sobre fondo negro-navy, números gigantes, estados en el menú). Se revirtió por completo.
- La **galería de fotos de lotes en el Panel**. Se revirtió.
- **Cambiar muchas cosas sin validarlas**: el equipo sintió que se trabajaba "sin rumbo".

### Cómo trabajar con este proyecto
1. Confirmar el entendimiento del proceso **antes** de programar.
2. Un cambio a la vez, con prueba (ver sección 10).
3. Validar cambios de flujo con el compañero de piso (existe una hoja de una página con el proceso).
4. No inventar reglas de negocio: si falta un dato, preguntar (sección 12).

---

## 10. Pruebas

No hay suite formal. Se probó con **Playwright (Python)** sirviendo la carpeta con `python3 -m http.server` y recorriendo flujos: login → crear entrada → crear orden → empacar → embarque → mortalidad, además de un barrido de todas las páginas buscando `NaN` o `undefined`.

Pendiente: convertir esas pruebas en un archivo `tests/` dentro del repositorio y correrlas en CI.

---

## 11. Despliegue

```bash
cd propesa-procesos-y-operaciones
git init && git add . && git commit -m "PROPESA plataforma"
git branch -M main
git remote add origin https://github.com/TU-USUARIO/propesa-procesos-y-operaciones.git
git push -u origin main
```

Vercel: <https://vercel.com/new> → importar el repositorio → *Framework: Other* → Deploy. Cada `git push` a `main` vuelve a desplegar. Sin variables de entorno por ahora.

---

## 12. Decisiones abiertas (preguntar al usuario antes de implementar)

1. **Peso bruto:** la orden usa **20 kg/caja** y la consignación calcula **19.6 kg/hielera**. ¿Con cuál se trabaja y cómo se compone?
2. **Categorías:** la app usa Rojo/Verde/Blanco por caja; el packing list en papel muestra R/V/A y D (despatada) ligadas a la talla. ¿La categoría debe ser en realidad la **talla**? ¿Existe "Azul"?
3. **Inventario:** empacar no descuenta kilos del tanque. ¿Debe descontar? Eso exige capturar la **talla** (y quizá el peso real) de cada caja.
4. **Desperdicio:** ¿resta de la existencia o es solo informativo?
5. **Varios tanques por lote** (en el papel aparecen "1/2", "3 y 1"). Hoy es un solo tanque.
6. **Lotes mezclados en un envío** (en el papel un envío lleva 2-3 lotes): ya se permite al empacar; ¿se necesita verlo por envío?
7. **Cajas = hieleras:** ¿siempre equivalen?
8. **Mortalidad:** ¿la definición actual (esperado − conteo final por lote; enviadas − vivas por envío) es la que usan? El papel reporta "% mortalidad" y "temperatura de arribo" por envío.
9. **Encabezado del packing list:** placas, chofer, teléfono, horas, temperatura del producto, tanque y temperatura. ¿Se captura en la plataforma?
10. **Color de tape** por consignatario (aparece en el control de envío).
11. **Temperatura:** ¿quién captura, cada cuánto y con qué alertas? (rango de almacenamiento visto: 57.7–62.2 °F; transporte 48–49 °F).
12. **Pedidos de varios días hacia la misma ciudad y consignatario:** RESUELTO en parte (oct 2026): se pueden unir varias órdenes en un embarque (`shipLinks`, `moveGroup`, `dropShip`). Pendiente confirmar si se unen órdenes de fechas distintas y cómo se factura.
13. **Idioma:** ¿se necesita versión en inglés/chino para los socios?
14. **Logo oficial:** subir el archivo original para reemplazar la recreación.

---

## 13. To-do priorizado

### P0 · Antes de programar más
- [ ] Probar el flujo completo con el compañero de piso (usar la hoja de una página y el manual).
- [ ] Contestar las decisiones abiertas 1–4 (afectan el modelo de datos).
- [ ] Subir el logo original y fotos de pantalla/papel reales para ajustar textos.

### P1 · Convertirla en una herramienta real (sin esto no se puede usar en producción)
- [ ] **Backend y datos compartidos** (recomendado: Supabase — Postgres + Auth + Storage). Pasar `ST` a tablas: `lotes`, `movimientos`, `ordenes`, `lineas_orden`, `cajas`, `consignaciones`, `usuarios`, `notas`, `fotos`.
- [ ] **Inicio de sesión real** (Supabase Auth) y permisos por rol con políticas de seguridad en la base (RLS). Quitar contraseñas del código.
- [ ] **Fotos** a almacenamiento (hoy son base64 en el navegador).
- [ ] **Correo real** del informe de empaque (p. ej. Resend o SendGrid) en lugar del simulado.
- [ ] **Importar** los datos históricos de los PDFs/Excel (recepciones y envíos ya registrados).
- [ ] **Respaldo y registro de auditoría** (quién cambió qué y cuándo).

### P2 · Funciones del proceso que aún están en papel
- [ ] **Formato 02 · Control de pesos y tallas:** captura por tina (1–180), totales por talla, cajas completas e incompletas, observaciones, temperatura.
- [ ] **Encabezado del packing list** (placas, chofer, horas, temperaturas, peso bruto) y exportarlo a **PDF/Excel** con el formato oficial.
- [ ] **Temperatura:** captura de lecturas por tanque, con alertas fuera de rango.
- [ ] **Control de recepción y envío** (el registro por envío con % mortalidad y temperatura de arribo).
- [ ] **Editar/eliminar órdenes completas**, editar cajas ya empacadas y reordenar el packing list.
- [ ] **Descontar kilos al empacar** (según decisión 3) y conciliación de existencias.
- [ ] Alertas: lote sin movimiento, empaque con peso fuera de tolerancia, tallas que no suman.
- [ ] Reportes: mortalidad por proveedor/mes, productividad de empaque, existencias por tanque.

### P3 · Calidad y experiencia
- [ ] **Modo sin conexión** (PWA con service worker) para zonas con mala señal.
- [ ] Escaneo de código de barras/QR para lote y cajas; impresión de etiquetas.
- [ ] Pruebas automáticas (carpeta `tests/`) y CI en GitHub.
- [ ] Separar el código en módulos (cuando haya backend) o migrar a un framework solo si se justifica.
- [ ] Prueba de usabilidad con personal de piso (guantes, poca luz) y ajuste de tamaños.
- [ ] Auditoría de accesibilidad con lector de pantalla y contraste real en tablet.
- [ ] Versión en otros idiomas.

---

## 14. Historial resumido (para no repetir errores)

1. Se partió de un HTML ya funcional de PROPESA (lotes, cajas, envíos y mortalidad) y se le agregó logo, menú lateral, paleta del logo y campos blancos.
2. Se quitó el exceso de azul, se restauraron colores de PVG/HKG y se hicieron alertas rojas.
3. Se optimizó para tablet, se agregaron íconos de dibujo, fotos y notas, y la barra "contando el lote".
4. Se pulió con la guía de diseño Impeccable (contraste, íconos, sin franjas laterales). Un rediseño oscuro con colores semánticos fue **rechazado** y revertido.
5. Se agregó el módulo de **Órdenes** (consignatarios, clientes finales, packing list).
6. Se vació toda la demo (inicio desde cero) y se hizo dinámico el plano del camión.
7. **Cambio de modelo (el más importante):** se eliminaron las cajas numeradas en tanque; las langostas se cuentan en **Empaque**. Se renombró el flujo a *Entrada → Órdenes → Empaque → Embarque → Mortalidad final* y se rehizo la **Entrada** con los campos del formato en papel.
8. Se escribieron un manual de usuario y una hoja de una página (la hoja de una página **aún describe el flujo viejo**; actualizar).

---

## 15. Prompts útiles para continuar

- "Lee `PROYECTO_PROPESA.md` e `index.html`. Resume el flujo y dime qué entendiste antes de tocar código."
- "Vamos con la decisión abierta #3: propón las opciones para descontar kilos al empacar, con pros y contras, sin implementar todavía."
- "Implementa solo el encabezado del packing list (placas, chofer, horas, temperaturas) en la página de la orden, con migración de datos y una prueba de punta a punta."
- "Diseña el esquema de base de datos en Supabase para el modelo de la sección 6 y muéstrame las tablas antes de crearlas."
- "Actualiza el manual de usuario y este archivo con lo que cambió hoy."

---

*Última actualización: octubre 2026 · versión de la plataforma: 1.0.0 con flujo Entrada → Órdenes → Empaque → Embarque → Mortalidad final.*

## Cambios de la ronda del 10/oct/2026
- Lote de recepción se escribe en MAYÚSCULAS en vivo; el campo de Entrada ahora se llama **Kg por caja en tanque** (clave interna `kgbox`).
- **Empaque:** una fila por cada caja que falta (piezas vivas, categoría, lote), se guardan todas a la vez (`pkGrid`, `data-pk="addall"`); solo notas, sin fotos (`evid(key,title,1)`).
- **Embarque con varias órdenes:** `o.sh['CIUDAD|cons']` puede apuntar al mismo índice de `ST.P`; `syncShipIdx` suma hieleras de todas las órdenes; `moveGroup` une/separa (mueve también `b.d` de las cajas); `dropShip` borra embarques vacíos y reindexa. UI: «Unir» en la orden, «Agregar otra orden»/«Separar» en el embarque. El nombre del embarque junta las fechas (`PVG · YISHUNHAI · 12/10 + 13/10`).
- Ícono de Embarque = el de Recepción (camión). Entrada y Embarque hoy se ven iguales.
- Bug corregido: las notas de Empaque y Embarque no se guardaban (la clave con `:` se cortaba en `data-ev`).

## Ronda del 10/oct/2026 (tarde): PDF, vistas y plan de sincronización
**Decisiones del usuario:** la copia web será **Supabase** (**no conectar la cuenta todavía**); capturan **varias tablets** y además hay gente que **solo consulta** (computadora o celular, la vista debe adaptarse); hay internet **casi siempre**; el archivo final de cada paso es un **PDF**, y **ese mismo PDF es el que se manda por correo**.

**Hecho:**
- Generador de PDF propio (`PdfRep`, `pdfEntrada/Ordenes/Empaque/Embarque/Embarques/Mort`; Helvetica WinAnsi con métricas reales, logo en JPEG, tablas con encabezado repetido, paginación). Botones `data-pdf="dl|mail:<tipo>:<arg>"` en cada paso (`pdfBar`). `Enviar por correo` usa Web Share con archivo (tablet/celular) y, si no existe, descarga + `mailto:` con los usuarios marcados «Recibe informes».
- El correo simulado del cierre trae `pn` (nombre del embarque) y `att` (nombre del PDF); Administración permite descargar ese PDF.
- Vistas: revisadas a 390, 820 y 1440 px; en celular las filas de Empaque se vuelven tarjetas.
- Administración → «Datos y respaldo»: respaldo y restauración `.json`.
- `supabase/schema.sql`: tablas con UUID, RLS por rol (admin/piso/consulta), realtime y bucket privado `reportes`. **No se ha aplicado.**

### Sincronización (pendiente, requiere conectar la cuenta)
Hoy cada tablet tiene sus propios datos. Para compartir hay que cambiar antes el modelo de la app:
1. **IDs estables:** hoy los embarques se identifican por su posición en `ST.P`, las órdenes/líneas con `max+1` y las cajas con `++BN`; dos tablets chocarían. Pasar a UUID (o `Date.now()+aleatorio`) y que `b.d` y `o.sh` apunten a ids, no a índices.
2. **Local primero:** seguir guardando en localStorage y mandar los cambios a una cola; subirlos cuando haya internet (casi siempre) y marcar «pendiente de sincronizar».
3. **Conflictos:** cajas, movimientos y notas solo se agregan (no chocan); órdenes, embarques y lotes se editan por campo con «último cambio gana» y `updated_at`.
4. **Usuarios reales:** reemplazar los usuarios demo (contraseña en claro) por Supabase Auth + tabla `profiles`.
5. **Vista de consulta:** la misma página, en solo lectura, con Realtime.
6. **Correo con PDF:** al cerrar un embarque, subir el PDF al bucket `reportes` y mandarlo con una Edge Function (Resend o SMTP) a los usuarios con «Recibe informes». Hace falta decidir remitente/dominio.
**Preguntas abiertas:** ¿quién puede editar una orden ya empacada? ¿Se permite capturar sin internet y sincronizar después (ya se asume que sí)? ¿Dominio y remitente del correo? ¿Los de consulta entran con correo y contraseña?

## Paleta de color (10/oct/2026)
Se aplicó `PROPESA_Color_System_Refinement.md` solo como cambio de colores (sin tocar layout ni lógica). Tokens nuevos en `:root`: `--brand-navy #0B1D59`, `--brand-blue #087DBA`, `--brand-cyan #16A6D1`, `--ok/--okb/--okf` (verde de éxito). Tema oscuro: `--bg #111827`, `--cd #1C2638`, `--ln #2D3B50`, `--ink #F1F5F9`, `--mut #A9B7CA`, `--in #243249`, `--hl #2D3B50`. `--ac` (botones, chips seleccionados) pasó de turquesa a azul océano; el verde de «Completa» ya no usa el color de marca; progreso, línea de tiempo e íconos de notas usan cian; el item activo del menú lleva una barra cian sobre un navy más claro (`#1B3680`). El encabezado, que era blanco fijo, ahora es pizarra en tema oscuro. Contrastes medidos: texto principal 13.9:1 sobre tarjeta, secundario 7.5:1, blanco sobre azul 4.5:1, cian sobre tarjeta 5.4:1, verde 6.7:1. Rojo/ámbar/verde se dejaron como estados, no como marca. Pendiente: el logo (`LGP`) conserva sus azules originales (`#0a2373`, `#0583c3`), que difieren un poco de los tokens.

## Ronda del 12/oct/2026: error corregido, colores de talla y Modo piso
- **Bug grave corregido:** las filas de Empaque usaban el atributo `data-r`, el mismo que el botón «Revertir» de movimientos. Tocar el campo de piezas de la caja 2, 3… **revertía un movimiento de recepción** (bajaba el inventario sin avisar) y la caja 1 causaba el error `reading 'lot'`. Ahora es `data-row`, `rev()` valida, y en la página del lote hay **«Anular reversa»** (admin) para deshacer reversas que no se hicieron a propósito.
- **Colores de talla** (`SZC`, `szDot`): 491-610 Blanco · 611-850 Rojo · 851-1220 Verde · 1221-UP Amarillo; borde de 4 px en los campos y punto de color en etiquetas y encabezados.
- **Modo piso** (`PISO`, `pisoShell`, `pisoHome`, `pisoEmp`, `pisoEnt`; rutas `piso`, `pemp[:orden.línea]`, `pent`): inspirado en la investigación de McDonald's (cero fricción, botones grandes, revelación progresiva, a prueba de errores, colores que se reconocen sin leer). El rol piso entra directo; el admin lo activa desde el menú. Preferencia por equipo en `localStorage['propesa-piso']`.
- **Permiso nuevo `ent`:** el Encargado de piso ya puede registrar entradas (editar/eliminar lotes sigue siendo solo del admin).
- Pendiente de validar con el piso: si prefieren capturar caja por caja con teclado (modo piso) o varias filas a la vez (vista completa); si «Cerrar embarque» y «Conteo final» también necesitan su propio flujo paso a paso (hoy abren la pantalla normal sin menú).
- **12/oct (cont.):** el aviso rojo «X de Y cajas empacadas» (orden, Empaque, Panel) ahora es un botón que lleva al primer cliente con cajas pendientes (`pendKey`, `goPend`, `pendChip`); al completar un cliente aparece «Siguiente cliente que falta». El Modo piso ya **no es una caja a la vez**: muestra una tarjeta grande por cada caja pendiente y guarda todas juntas (reutiliza `PKD` y `data-pk="addall"`); «Poner a todas las vacías» (`data-pe="all:K"`, marca `auto`) no obliga a llenar las cajas que siguen vacías. Se quitó el teclado numérico.
- **12/oct (cont. 2):** Modo piso → cada cliente muestra **todas** sus cajas como tarjetas en lugares fijos (`peSlots`, campo nuevo `b.ps` = lugar 1..N del cliente). Una caja se guarda sola cuando tiene piezas y categoría (`peTry`), queda en gris con ✔ y sigue en pantalla: se corrigen piezas (`.psc`, al salir del campo) o categoría (`data-pe="sk:seq:K"`) ahí mismo, o se quita con confirmación (`cf`/`rm`) y el lugar queda libre. Al completar, aparece un aviso arriba y las tarjetas no desaparecen. Ya no hay botón «Guardar cajas» en piso. La vista completa sigue con su tabla + «Guardar cajas».
- **12/oct (cont. 3):** el logo es un botón de inicio en ambos modos (`.lgb`: vista completa → `inicio`, piso → `piso`). El cambio de modo es un interruptor estilo iOS (`.iosrow`/`.iossw`, `role="switch"`, verde #34C759 encendido) en el menú lateral y en el encabezado de piso; al tocarlo, la perilla se desliza y luego toda la pantalla cambia con una transición suave (`switchMode`, View Transitions API; sin animación si el equipo pide movimiento reducido). Encabezado de piso translúcido con desenfoque, título grande y tarjetas con degradado y cuadros de ícono al estilo iOS.
- **12/oct (cont. 4):** al iniciar sesión, el Administrador siempre entra a la vista completa y el Encargado de piso al Modo piso (antes la preferencia del equipo hacía que el admin entrara en piso).
- **12/oct (cont. 5):** todos los avisos rojos llevan a donde se resuelven: chips «Faltan N · Empacar ›» (Panel, Empaque, Orden, Órdenes del embarque → cliente con cajas pendientes; `goLine`, `lineSt(n,t,go)`), «Sin líneas · Agregar ›» para órdenes vacías (antes decía «Faltan 0»), tarjetas KPI rojas del Panel con «Resolver ›», y cada renglón de la alerta del embarque con «Resolver ›» (`shipIssues` ahora devuelve `{t,go|jump}`; `data-jump` hace scroll al campo, lo enfoca y lo resalta). Los chips «NO SUMA» y «DISCREPANCIA» también llevan al campo a corregir.

## Correcciones del /review (12/oct/2026)
1. **Guardado fallido visible:** `save()` devuelve true/false; si la memoria se llena, aparece un aviso rojo fijo con «Descargar respaldo» y «Reintentar guardar», y ningún mensaje dice «Guardado» mientras falle (`SAVE_ERR`, `topBanners`).
2. **Acceso:** se quitaron los botones demo del inicio de sesión; las contraseñas se guardan como hash SHA-256 con el id del usuario (`pwHash`, `migrateUsers`, migración automática de datos viejos); aviso rojo mientras haya contraseñas de prueba; mínimo 6 caracteres; no se puede dejar sin Administrador. *Sigue siendo seguridad del lado del navegador: la protección real requiere Supabase Auth.*
3. **Fechas locales:** `dLoc()` reemplaza `toISOString()` (fecha de recepción, ETD sugerida, nombres de PDF, entrada en Modo piso).
4. **Respaldo seguro:** `E()` escapa también la comilla simple; el tanque se escapa al mostrarse; `cleanST()` revisa campo por campo cualquier respaldo antes de cargarlo (descarta código, imágenes no válidas, índices fuera de rango, respaldos sin administrador).
5. **Embarque cerrado:** ya no se pueden agregar líneas a un destino cuyo embarque está cerrado (aviso para reabrirlo o crear otra orden).
6. **Número de lote:** `newLotId()` con contador `ST.RN` que solo crece.
Pendientes sugeridos por la revisión: mover fotos a IndexedDB, índice de cajas por cliente (rendimiento), dividir `index.html` en módulos, guardar las pruebas automáticas en el repositorio.

## Rendimiento (/webperf, 12/oct/2026)
**Medición:** Lighthouse (lab) 99 celular / 100 computadora en la pantalla de entrada. Con datos simulados de un año (500 lotes, 37,400 cajas, 250 órdenes y embarques) y CPU frenada 4× (≈ tablet): Panel 7,943 → **37 ms**, Empaque 5,669 → **30 ms**, Modo piso 3,223 → **20 ms**, guardar una caja en piso 1,662 → **130 ms**.
**Cambios:**
- Índices por dibujo (`RX`, `rxLine`, `rxShip`, `rxMov`, `rxLinks`, `rxLot`, `rxRvd`): `render()` crea los índices una vez y `ordAssigned`, `boxesOf`, `bal`, `rcv`, `rvd`, `calc`, `shipLinks` y `R_` los usan; fuera del dibujo siguen calculando directo (los manejadores ven siempre datos frescos). Verificado: resultados idénticos al cálculo original con un año de datos. Se corrigió además un cálculo cuadrático en `calc()` (`rvd()` se rehacía por cada movimiento).
- Listas activas (`histList`, `HIST`, `data-hist`): Entrada, Órdenes, Panel, Empaque, Embarque y Mortalidad muestran solo lo abierto o reciente (lotes 30 días, órdenes y embarques 14 días); «Ver historial» abre de 100 en 100. El tablero de lotes muestra 12 por columna. El plan de carga del camión cuenta solo embarques abiertos. Las gráficas de mortalidad muestran los últimos 20.
**Pendiente:** `save()` reescribe todo (≈80 ms en tablet con un año): archivo de cerrados / IndexedDB / Supabase. Fotos a IndexedDB.

## Panel de Ajustes (12/oct/2026, con /spec)
Especificación aprobada en `SPEC.md`, plan en `tasks/plan.md`, pruebas en `pruebas/ajustes_t.py` (88 verificaciones) y `pruebas/e2e.py`.
- Botón **Ajustes** en el encabezado (vista completa y Modo piso); panel lateral `#setp` fuera de `#app` (abrirlo no redibuja ni borra lo capturado), foco atrapado, Esc / ✕ / tocar fuera cierran y el foco regresa al botón.
- **Tema:** `PREF.theme` → `data-theme` en `<html>`; sin elección sigue al equipo; script temprano en `<head>` evita el parpadeo; `color-scheme` por tema.
- **Texto:** `html{font-size:var(--app-font-size)}` (12–20 px, inicial 15); los ~105 `font-size` en px pasaron a `rem`; se quitó el `zoom` y los botones A A A (se migra `propesa-z`); campos de captura ≥16 px; íconos y logo no cambian. Se corrigieron desbordes a 20 px (avisos largos, tarjetas de embarque, selector de consignatario).
- **Ajustes (cambio):** la pantalla de atrás ya no se oscurece al abrir Ajustes (panel translúcido con desenfoque; en celular, hoja desde abajo de máx. 66% de alto). El tamaño del texto vuelve a 3 tamaños con deslizador: Normal 15 · Grande 17 · Muy grande 20 px (`FS_STEPS`, `fsSnap`); los valores guardados se ajustan al más cercano. 100 verificaciones en `pruebas/ajustes_t.py`.
- **Menú de perfil (12/oct):** la barra superior ya solo tiene el buscador y un círculo con la inicial (`avatarBtn`). Al tocarlo abre `#pmenu` (fuera de `#app`): nombre, correo y rol; *Usuarios y permisos* (solo admin → Administración), *Ajustes* y *Cerrar sesión*. Igual en Modo piso. Accesible (role=menu, flechas, Esc, foco de regreso). Pruebas: `pruebas/menu_t.py`.
- **Corrección:** el botón **Ajustes** regresa a la barra (junto al círculo) por accesibilidad; el menú del círculo queda con **Administración** (solo admin: usuarios, permisos, correos y respaldo) y **Cerrar sesión**.

## /ship · versión 1.0.0 (12/oct/2026)
Se preparó la app como versión final con el método /ship del plugin agent-skills (lista previa + revisiones de código, seguridad y pruebas).
- **Sin rastros de demo:** sin usuarios precargados (`seed()` con `U:[]`); primer uso = **Configuración inicial** (`setupView`/`setupSave`, `data-a="s0"`) que crea el Administrador o restaura un respaldo. Se quitaron textos «demo/simulado», la tabla técnica de PostgreSQL y los datos inventados de temperatura. «Restablecer demo» → «Borrar los datos de este equipo» (escribir BORRAR). Versión visible en el menú del perfil (`Versión 1.0.0`).
- **Temperatura real:** `ST.T`, formulario (`saveTemp`, 20–110 °F, al menos un valor), últimos 7 días con `histList('temp')`, admin elimina (`data-tqdel`), `cleanST` valida `T`.
- **Seguridad:** `vercel.json` con CSP (`default-src 'self'`, `object-src 'none'`, `connect-src 'self'`, `base-uri 'none'`…), HSTS, Permissions-Policy (cámara solo propia), COOP, `no-cache` para `index.html`. Verificado en `pruebas/csp_t.py` (sin violaciones; un script externo de prueba sí se bloquea). Lista de contraseñas fáciles prohibidas ampliada.
- **Accesibilidad:** Lighthouse 100 en 14 pantallas (`pruebas/accesibilidad.mjs`): botón rojo #b8321f, `--cor` #c23a26, `<th aria-label="Acciones">`, `aria-label` en conteo final, títulos h2 donde saltaban de h1 a h3.
- **Pruebas:** todo en `pruebas/` con usuarios de prueba propios (`FIX`); `sh pruebas/correr_todo.sh` = 12 grupos, 322 verificaciones, TODO BIEN. Rendimiento con un año de datos sin cambios (Panel 36 ms, guardar caja 138 ms con CPU 4×).
- **Documentos:** README de producción (primer uso, pruebas, actualizar y volver atrás, límites), `CHANGELOG.md`, manual de usuario actualizado (sin usuarios demo; Configuración inicial; Ajustes y menú del perfil; Temperatura; Informes de cierre; sección «Límites de la versión 1.0»).
- **Volver atrás:** Vercel → Deployments → versión anterior → Promote to Production. Respaldo `.json` antes de cada actualización.

## Documentación del repositorio (12/oct/2026)
Se agregaron `CLAUDE.md`, `AGENTS.md`, `.claude/settings.json` (plugin agent-skills) y la carpeta `docs/`: `PRODUCTO`, `UX`, `BRAND`, `ARQUITECTURA`, `DATOS`, `DECISIONES`, `ROADMAP`, `PRUEBAS`, `SEGURIDAD`, `SUPABASE`, `FLUJO_DE_TRABAJO`, este `HISTORIAL` y `referencias/` (formatos en papel y documentos del usuario). Objetivo: que cualquier conversación nueva tenga el mismo contexto que la original.

## Ronda del 13/oct/2026 · v1.1.0: Entrada en Modo piso como hoja de varias entradas
Pedido del usuario: dejar de abrir una ventana por cada Entrada en Modo piso; capturar varias a la vez, con mucha información visible y pocos toques.
- `pisoEnt` reemplaza el asistente de 5 pasos (`PSTEPS`, `penCheck`, `data-pn`) por una tabla editable: `PEN={n,rows:[{u,st,er,open,d}],cf,cur,busy}`; filas con `penRow()`, celdas `data-pr="<u>:<campo>"`, acciones `data-pa` (`add`, `save`, `jump`, `more:u`, `rm:u`, `rmy:u`, `rmn:u`, `clear`).
- Columnas visibles: #/estado, Proveedor (`datalist` con proveedores recientes), Tanque (`select`), Lote (mayúsculas en vivo), 4 tallas con su color, Kg total en vivo, Más/Quitar. En «Más»: temperaturas, kg por caja en tanque, desperdicio, fecha y hora.
- `penSave` valida cada fila con `penVal` (mismas reglas que `saveLot`; además lote repetido dentro de la hoja y kg negativos) y guarda las válidas en un solo `save()`; las inválidas quedan con `aria-invalid` + mensaje (`.perr`, `aria-describedby`). Solo se guardan filas no guardadas → un doble toque no duplica. `penJump` enfoca el primer error (abre «Más» si hace falta).
- `penLive` actualiza estado, total, conteo y aviso sin redibujar (no se pierde el foco). `focusin` resalta la fila actual. Enter avanza; Ctrl/⌘+Enter guarda.
- Diseño: tabla con `thead` fijo (`position:sticky` dentro de `main`); `@container pent (max-width:64rem)` → tarjetas (el umbral en `rem` sigue al tamaño de texto); `34rem` → tarjeta de 2 columnas. Filas guardadas se ven como texto bloqueado.
- `switchMode` ya no borra `PEN` (se conservan los borradores); el mosaico «Registrar entrada» muestra «N sin guardar». No cambió `ST` (sin migración).
- Pruebas: `pruebas/entradas_t.py` (58), `piso_t.py` y `correcciones_t.py` ajustados, `accesibilidad.mjs` incluye `piso_entradas` (100). Versión 1.1.0.

## Ronda del 13/oct/2026 · v1.1.1: tabla de Entrada legible
Pedido del usuario: la tabla de Entrada (vista completa) se veía «apachurrada»; los encabezados de talla se partían en 4-5 renglones (129 px de alto).
- `szHead(i)` (junto a `szDot`) parte `SL[i]` en rango principal (`.szh1`, negritas) y secundario (`.szh2`, gris), con el punto de color a la izquierda ocupando los dos renglones (`.szh-in` en rejilla). Un `<span class="vh"> / </span>` mantiene la lectura «0-650 / 491-610» para lector de pantalla. `SL` no cambió (lo usan el formulario y el PDF).
- La tabla lleva `class="lf ent"`: `min-width:max-content` (las columnas no se comprimen; `.tbl` ya desliza de lado), encabezados `nowrap` y alineados abajo, saltos fijos con `<br>` en «Kg por caja / en tanque», «T°F / tanque», «T°F / producto», «Kg / desperdicio»; columnas numéricas (`.num`) a la derecha; tallas (`th.szh`, `td.szv`) centradas con `min-width:6rem`; anchos mínimos en Proveedor y Etapa. El alto del encabezado bajó de 129 a 66 px.
- Sin cambios en `ST`, reglas, textos ni PDF. Prueba nueva `pruebas/tabla_entrada_t.py` (45). Versión 1.1.1.

## Ronda del 13/oct/2026 · v1.1.2: camión en el PDF del Plan de embarques
Pedido del usuario: al descargar el Plan de embarques, el mismo PDF debe traer el gráfico del camión.
- `truckPlan()` calcula el acomodo (embarques abiertos, capacidades 15/20/20/25/25, celdas, exceso); `truck()` (pantalla) y `pdfEmbarques()` lo usan, así que siempre coinciden.
- `PdfRep` suma figuras vectoriales: `RRECT` (rectángulo redondeado), `CIRC`, `POLY` (con curva); `rgb()` acepta colores de 3 dígitos. Métodos nuevos `R.truck(plan)` (el mismo dibujo de 800×235 escalado al ancho de la hoja, sin imagen) y `R.legend([[color,texto]])`.
- `pdfEmbarques()`: después de los totales va «Plan de carga (embarques abiertos) · N hieleras · kg», el camión, la leyenda y, si aplica, el aviso de exceso o «el camión está vacío»; luego la tabla de embarques como antes.
- Revisado en tres casos (normal, excedido, vacío). Sin cambios en `ST`. Versión 1.1.2.

## Ronda del 13/oct/2026 · v1.2.0: estado de cada caja y barra de avance en Empaque
Pedido del usuario (documento «EMPAQUE: COMPLETED BOX STATES + DYNAMIC PROGRESS»): ver de un vistazo qué cajas ya están, reabrirlas para corregir y que el botón de abajo crezca con el avance real.
- `pkGrid(d,o,l,key,bs,all,room,next,open)` ahora pinta **todas** las cajas de la línea en una sola tabla: primero las guardadas (`tr.pkdn.is-done`, número de packing list), luego las que faltan (`tr.pkrow`, igual que antes). La tabla aparte «Cajas de …» solo queda para quien no puede empacar (consulta o embarque cerrado).
- Estados (`PKS`): Pendiente / En captura (`pkRowSt`: piezas escritas o color tocado) / ✔ Completada (existe en `ST.B`) / Editando / ⚠ Incompleta (`pkEdOk`). Se actualizan en vivo (`pkLive`, `pkEdLive`) sin redibujar. «Completada» se deriva de los datos guardados: sin campos nuevos, sin migración.
- Corrección: `data-pk="ed:<seq>"` (fila o botón «Editar») abre la fila con `PKD.ed`/`PKD.ew`; acciones en un renglón debajo (`tr.pkear`: «Actualizar caja N», «Cancelar», «Quitar caja» con confirmación). `pkUpd()` valida (piezas ≥ 1, categoría, lote, embarque abierto) y cambia la misma caja; si cambia el lote, la mueve de `ST.B[a]` a `ST.B[b]` con el mismo `seq`. «Guardar» también guarda una corrección abierta. Enter = Actualizar, Esc = Cancelar.
- Barra (`.pkb` fija abajo): resumen `#pksum` + `.pktr` (contenedor estable) con el botón `.pkgo` de ancho `calc(min(100%,15rem) + (100% − min(100%,15rem)) × --p)`, donde `--p` = guardadas ÷ pedidas. `PKP` recuerda el último avance; `pkAnim()` (al final de `render0`) pasa de ese valor al nuevo con `transition:width` (sin animación si el equipo pide movimiento reducido). Al 100 % el botón se vuelve la franja verde «✔ N de N cajas completadas».
- Para no ensanchar la tabla en tablet vertical, el estado va bajo el número de caja cuando hay espacio y bajo las piezas cuando no (`.pktw` con `container-type:inline-size`, `@container (max-width:720px)`); en celular las etiquetas de las tarjetas usan clases (`td.pkno/.pkpz/.pkcat/.pklot`) en lugar de `nth-child`. Medido: mismo ancho que la v1.1.2 en 641/820/1024/1440 px, normal y 20 px.
- Modo piso: «Guardada» → «✔ Completada» (`.pdc`) con borde verde; «Editando» (`.pde`) al enfocar una tarjeta guardada; tarjeta empezada `.pbx.ip` (cian, `peLive`); encabezado «Completadas» + «N pendientes · N % completado».
- De paso: `.chain .chip.pk` puede partirse en dos renglones (los lotes se salían a 390 px con texto de 20 px).
- Prueba nueva `pruebas/estados_caja_t.py` (119). Rendimiento con un año de datos: `empacar` 76 ms con CPU 4×. Versión 1.2.0.

## Ronda del 13/oct/2026 · v1.2.1: Empaque con estilo sobrio (referencia iOS)
Pedido del usuario (documento «REFINED iOS-INSPIRED UI FOR EMPAQUE»): menos pastillas y colores, controles compactos, barra de avance delgada con botón de tamaño fijo.
- Todo el estilo nuevo vive bajo `.pkx` (la tarjeta de cajas); tokens locales `--pkac` (acento: #087DBA claro / #16A6D1 oscuro), `--pkat` (texto de acento), `--pksel`, `--pkok`, `--pkin` (ancho del campo de piezas, 7.5rem), `--pkln`. Modo piso y otras pantallas no cambian.
- `PKS` → `<span class="pkst s-pend|s-prog|s-done|s-edit|s-bad">` (indicador con `::before`, ✔/⚠ con `iconize`). `pkSeg(no,sel,act)` arma el segmentado (rejilla de 3 columnas iguales, `min-width:16.5rem`). Lotes: `.pklots` > `.pklb[aria-pressed]` (mismo `data-pk="lot:…"`). Caja completada: `button.pkvb.pked` («Editar» + número) en lugar de número + botón; categoría `.pkcv`, lote `.pklv`.
- Barra: `.pkb` = `.pkprog` (`#pksum` + `.pkbar[role=progressbar] > i` con `width:calc(var(--p)*100%)`) + `.pkgo` de ancho fijo (`min-width:12rem`) o `.pkall` al 100 %. `pkAnim()` además guarda `--pkbh` (alto de la barra) para `body:has(#pkb) #toast` y `main:has(#pkb){scroll-padding-bottom}`.
- Diseño adaptable con container queries sobre `.pktw` en rem (escala con el tamaño de letra): ≤ 47.9375rem → filas de dos renglones en rejilla (número · piezas · categoría / lote, `thead` oculto, el estado bajo las piezas, placeholder «Piezas» visible); ≤ 31.9375rem → una columna. Se quitaron las reglas `.pkt` del `@media(max-width:640px)` (las tarjetas con borde por fila). Sin soporte de container queries, la tabla se desliza de lado.
- Medido sin desbordes en 390/641/820/1024/1180/1440 px, normal y 20 px. Prueba `estados_caja_t.py` → 137. Versión 1.2.1.

## Ronda del 13/oct/2026 · v1.2.2: «Caja N» vs «N piezas» (lista estilo iOS)
Comentario del usuario: en celular no se distinguía el número de caja del conteo de langostas. Compartió una captura de iOS (Atajos → Diccionario: llave a la izquierda, valor a la derecha; barra flotante redondeada).
- `td.pkno` → `<span class="pkcj">Caja N</span>` + estado. Piezas: `<label class="pkf"><input class="pkc|pke"><span class="pku">piezas</span></label>` (el recuadro es la etiqueta; el input interno va sin borde: su regla necesita más especificidad que `input:not([type=checkbox])…` → `.pkx .pkt .pkf input:is(.pkc,.pke):not(.vh):not([type=range]):not([type=file])`). Completada: `button.pkvb.pked` = `<b class="pkv">N</b><span class="pku">piezas</span><span class="pkch">›</span>`. Se quitaron `.pks-a/.pks-b` (el estado siempre va bajo «Caja N») y el placeholder.
- `@container` ≤ 47.9375rem: rejilla `1fr auto` (título | valor), categoría y lote a lo ancho; completadas `1fr auto auto` (título | categoría | valor) con el lote abajo; `tbody` con borde y esquinas de 12 px. ≤ 23.9375rem: completadas en dos columnas (categoría bajo el título).
- `.pkb` flotante: `bottom:12px`, `border-radius:22px`, `--pkfl` / `--pkfs` (fondo y sombra por tema). Toast arriba en Empaque: `pkAnim()` guarda `--pkmt` (borde superior de `main`) y `body:has(#pkb) #toast{top:…}`.
- Prueba `estados_caja_t.py` → 143. Versión 1.2.2.

## Ronda del 13/oct/2026 · v1.2.3: nombre de la sección en la barra del celular
Pedido del usuario (captura del celular): entre ☰ y el engrane, mostrar en qué pestaña está. Primero se puso «Paso N de 5» debajo del nombre; el usuario pidió quitarlo: basta con el nombre.
- `hdTitle(steps,s)` (antes de `PG`) arma `<div class="hdt"><span class="hdti">ícono</span><span class="hdtt"><b>Nombre</b></span></div>` con el ícono y el nombre de `steps` del menú, o `inicio/temperatura/admin/buscar`. Va en `header.hd` después de `.mb`.
- `.hdt` está oculto y solo se muestra en `@media(max-width:700px)` (cuando aparece ☰), con `flex:1 1 0` y `text-overflow:ellipsis` para no partir la barra con letra de 20 px. Cuadro del ícono navy (claro) / azul de marca (oscuro).
- Modo piso no cambia (su encabezado y sus títulos grandes ya dicen dónde estás). Prueba nueva `titulo_t.py` (145). Versión 1.2.3.

## Ronda del 13/oct/2026 · v1.2.4: ícono de langosta
Pedido del usuario: mantener el logo en la app, pero que el favicon y los íconos sean una langosta («porque es de langostas»).
- Langosta original dibujada en SVG (vista de arriba: tenazas, antenas, caparazón, 3 patas por lado, 4 segmentos de cola, abanico), roja `#E8473D` sobre `#0B1D59`, con margen para que no toque las esquinas. Se revisó a 256/128/64/48/32/16 px: a 16 px se lee como la silueta roja con tenazas.
- Se reemplazaron `favicon.svg`, `icon-192.png`, `icon-512.png` y `apple-touch-icon.png` (mismos nombres y tamaños). `?v=2` en los `<link>` de `index.html` y en `manifest.webmanifest` para romper la caché de 1 día de `vercel.json`. Sin cambios de código ni de datos. Versión 1.2.4.

## Ronda del 13/oct/2026 · v1.2.5: recargar sin salir de la sesión
Pedido del usuario: «cuando le hago refresh a la página me saca; quiero que guarde justo donde estaba y los datos que estaba poniendo».
- `propesa-ses` (`{u,exp}`, 12 h desde `LAST_ACT`, el último toque o tecla) y `propesa-ui` (ruta `V`, borradores `form`/`uf`/`PKD`/`PE`/`PEN`/`OD`/`OA`/`HIST`/`ND` sin fotos, scroll y `f` = valores de los campos de `#app` por `#id` o atributos `data-*`).
- `uiSave` / `uiSoon` (tras cada `render()` y cada `input`/`change`/`click`/`keydown`, inmediato en `pagehide` y `visibilitychange`); `uiRestore()` al arrancar en lugar del `render()` final. `me=null` (cerrar sesión, borrar datos) borra ambas claves.
- La sesión vencida se mide desde la última actividad real (no desde el último guardado), para que una tablet olvidada abierta no se quede con la sesión para siempre.
- Prueba nueva `recarga_t.py`; `estados_caja_t.py` actualizado (antes esperaba que recargar pidiera entrar). Versión 1.2.5.
- Mockup del **teclado numérico fijo en Empaque** aprobado por el usuario (captura en iPad horizontal y vertical).

## Ronda del 13/oct/2026 · v1.3.0: teclado numérico fijo en Empaque
Pedido del cliente: «un teclado numérico siempre visible para capturar las langostas de cada caja». Respuestas del usuario: en **todas las vistas**; **no hay máximo** de piezas por caja (por ahora); no entendió la pregunta de «Poner a todas las vacías», así que **se dejó como estaba**.
- Mockup primero (captura de la app real con el teclado inyectado, iPad 1180×820 y 820×1180); el usuario lo aprobó.
- `kpPad(mode)` dibuja el teclado; `KPT.t` es la caja activa (`slot:N` en piso, `row:R` o `ed` en la vista completa). El teclado escribe en el campo de esa caja y dispara `input`, así que `PE.rows` / `PKD.rows` / `PKD.ew` y las reglas de guardado no cambiaron. `kpCatPress`: piso → `peTry(no,true)` (nuevo parámetro `quiet`: dibuja sin mover el foco) o corrección de la caja guardada; vista completa → marca la fila y avanza, o `pkUpd` si se está corrigiendo.
- Campos de piezas con `inputmode="none"` (el teclado de iPad no sale); `pointerdown` en los botones del teclado hace `preventDefault` para no quitar el foco; teclado físico sin foco → `keydown` global escribe en la caja activa.
- Disposición con container queries sobre `.kpwrap`: ≥ 56 rem → teclado a la derecha, `sticky top`, altura de botones `min(4.3rem, (100vh − 26rem)/5)` para que quepa en pantallas bajas; < 56 rem → abajo, `sticky bottom`; < 40 rem → versión compacta con las categorías a un lado de los números. Vista completa: `.kpdock` = teclado + barra «Guardar cajas».
- Modo piso: tarjetas compactas (`.kpp .pbx`: «Caja N», número grande sin recuadro, categoría o «Pendiente»/«Falta categoría», ✔ Completada); se quitaron los botones de categoría y «Quitar» de cada tarjeta (ahora en el teclado). Texto de ayuda nuevo (el del mockup aprobado).
- Errores encontrados y corregidos en el camino: (1) el teclado usaba `data-mode`, que es el atributo del interruptor de Modo piso → tocar una categoría cambiaba de modo; ahora `data-kpm`. (2) La clase `.kpl` ya existía (tarjetas KPI del Panel) → se renombró a `.kpcl`. (3) `scrollIntoView` con margen grande escondía la fila activa en celular → `kpReveal` calcula a mano dejando libre el espacio del teclado. (4) El «seleccionar al enfocar» de los campos numéricos (`select()` en un `setTimeout`) podía robar el foco y, en iPad, mostraría «Copiar/Pegar»: ahora no selecciona en campos `inputmode=none` con pantalla táctil (`selOk`) y solo si el campo sigue enfocado.
- Rendimiento (un año de datos, CPU 4×, misma máquina): guardar una caja en piso ~220 ms (antes ~175 ms; `save()` solo ya son ~135 ms). Se quitó una medición de altura que forzaba un cálculo de página extra y se elige la siguiente caja antes de guardar para dibujar una sola vez.
- Pruebas: `teclado_t.py` nueva (135); ajustadas `cajas_auto_t`, `estados_caja_t`, `recarga_t`, `rendimiento_t`. 18 grupos, 904 verificaciones, TODO BIEN. Versión 1.3.0.

## Ronda del 16/oct/2026 (noche) · v1.8.9: teclado de Android en Empaque
**Pedido del usuario** (captura de un Android con teclado Samsung, Empaque · RSK en vista completa con el teclado de la app abierto): «when I use the keypad on mobile it also opens the android keypad after completing a box».
- Causa: al tocar la categoría, `kpCatPress` → `kpGo`/`focus()` en la siguiente casilla (`.pkc`/`.ppc`); aunque tienen `inputmode="none"`, el teclado de Samsung se abría con el foco puesto por código. Arreglo: `KPRO()` = `(hover: none) and (pointer: coarse)`; en esos equipos `.pkc`/`.pke` (con el teclado de la app abierto) y `.ppc`/`.psc` (Modo piso, embarque abierto) llevan `readonly`. `kpType` cambia `el.value` directo, así que el teclado de la app sigue igual; el foco y el resaltado de la caja activa no cambian. En computadora (mouse) no se pone `readonly`.
- De paso: una prueba con teclado físico perdía el primer número porque escribía antes del `select()` que hace la app al enfocar (`setTimeout 0`); es solo de la prueba (una persona no escribe tan rápido) y ya pasaba en la 1.8.8.
- Pruebas: `teclado_movil_t.py` (13, contexto `is_mobile` + `has_touch`). 31 grupos, TODO BIEN.

## Ronda del 16/oct/2026 (tarde) · v1.8.8: editar una orden ya creada
**Pedido del usuario:** «also make sure you are able to edit an order after creating it». Antes solo se podían agregar líneas y quitar las que no tenían cajas.
- `orden()`: «Cambiar fecha» (`data-oa=ee` → `#oe_etd`, `se`) y «Editar» por línea (`el:<id>` → fila `.oled` a lo ancho con `#le_cli` y `#le_n`, `sl:<id>`). Estado en `OA.etd` / `OA.ed` (se conserva al recargar con `OA`). `se` llama `syncShipIdx` en los embarques de la orden (nombre con la fecha). `sl` limpia el cliente como al agregar (mayúsculas, A-Z0-9, 6), exige ≥ 1 y ≥ cajas ya empacadas, y llama `syncShip`. `el` se niega si el embarque del destino está cerrado. Todo detrás de `can('lot')`. Cambiar destino/consignatario no se hizo: se explica quitar y agregar la línea.
- Pruebas: `editar_orden_t.py` (31, en 1180 y 390 px; piso y consulta no pueden). 30 grupos, 1498 verificaciones, TODO BIEN.

## Ronda del 16/oct/2026 (tarde) · v1.8.7: peso estándar de la caja
**Pedido del usuario:** «no es claro para mí dónde edito cuánto pesa la caja, y todo eso». Se le explicó dónde estaba (tarjeta «Peso bruto: cantidad × peso unitario» al final de cada embarque, con casillas por componente; Órdenes con 16/19.6 fijos; «Kg por caja en tanque» en Entrada, que es otra cosa) y se preguntó: **«No pesan, usan el estándar»** y **«Solo el Administrador»** los cambia.
- `ST.W = {h, g, p, c}` (hielera, gel, producto, caja de cartón; kg). Sin `ST.W` vale `W0` (1.4/1.5/16/0.7). Se comparte como `W/pesos` (`WN.W`, `encodeST`, `decodeST` caso `W`) y va en el respaldo (`cleanST`). `KGN`/`KGB` pasaron de constantes a variables que `pesosSync()` calcula en cada `render()`. `syncShipIdx` arma `p.c` con `stdC(h)`.
- Administración: tarjeta `#pesos` (cuatro campos, total en vivo, `data-a=pw`, solo admin; valida 0–100 y producto > 0); al guardar recalcula los embarques abiertos con hieleras. Ruta `admin:pesos` baja hasta la tarjeta (moviendo solo `main`) y enfoca el primer campo.
- Embarque: «Peso del embarque» sin casillas (se quitó el manejador `data-k/data-j`); cerrado → «Pesos con los que se cerró»; abierto con pesos distintos al estándar → aviso y `pwfix:<i>` (admin). El aviso rojo de peso (`shipIssues`) ahora dice «peso estándar» y el salto enfoca ese botón.
- Pruebas: `pesos_t.py` (39, en 1180 y 390 px, piso no puede); `avisos_t` (el aviso de peso lleva a «Usar el peso estándar»); `sincronizacion_t` (el peso llega a otro equipo). 29 grupos, 1467 verificaciones, TODO BIEN.

## Ronda del 16/oct/2026 (tarde) · v1.8.6: vista previa al compartir el link
**Pedido del usuario** (con captura de la tarjeta de `propesa.vercel.app` sin imagen): «cuando comparto el link de mi deployment no me sale ninguna imagen ni nada. Quiero que por lo menos salga el logo de la empresa».
- La página publicada no tenía ninguna etiqueta `og:` (revisado con WebFetch). Se agregaron `og:*` y `twitter:*` con dirección completa, y `og-image.png` generada con Chromium a partir de `LOGOD` (1200×630, PNG sin pérdida de 175 KB; una versión de 128 colores pesaba 110 KB pero se veía un anillo en el degradado). Descripción sin «mortalidad final».
- En la captura del usuario, el favicon del link todavía era la langosta roja: el sitio publicado aún no tenía la 1.8.1 o el servicio de vista previa la tenía guardada.
- **Después, mismo día:** «make it that if I download the app it has a good loading icon or loading screen. I want the company logo to appear if it's loading… on Android… the icon all pixelated». Chrome en Android pide para la pantalla de inicio un ícono de ~192 dp (≈ 768 px en pantallas xxxhdpi) y el más grande era de 512: lo estiraba. Se agregó `icon-1024.png` (`any` y `maskable`), `?v=4` en todos los íconos y el manifiesto (`theme_color` también `#0B1D59`). Pantalla de carga propia `#boot` dentro del HTML (logo `LOGOD` estático en blanco, tres puntos animados, sin animación con movimiento reducido, `pointer-events:none`); `boot()` ahora envuelve a `boot0()` y siempre llama `bootDone()`, que la desvanece (mínimo 500 ms desde que abre la app instalada; inmediato en el navegador) y la borra.
- Pruebas: `vista_previa_t.py` (28: etiquetas, imagen, íconos del manifiesto con sus medidas reales, pantalla de carga que se quita sola). 28 grupos, TODO BIEN.

## Ronda del 16/oct/2026 (tarde) · v1.8.5: sin «Borrar todos los datos»
**Pedido del usuario** (minutos después de la 1.8.4): «ahora quita completamente el botón de Borrar todos los datos. No quiero que alguien lo pueda hacer; solo lo haría yo manualmente». También: «double check and update my records so my favicon is that new one white lobster one».
- Se quitaron `advCard`, `rstAll`, `rstReady`, `ADV`, `BK_T`, `RST_MSG`, `data-a=rst` y su CSS (`details.adv`, `.advb`, `.advs`, `.okc`). «Datos viejos de este equipo» (solo la copia local anterior a la 1.4.0) se queda. Cómo borrar todo a mano: `SUPABASE.md` §9 (`update app_records set v = null`, para que el borrado llegue a todos los equipos).
- Pruebas: `inicio_t`, `fotos_t`, `sincronizacion_t` revisan que ya no existe.
- Favicon revisado: `favicon.svg`, `icon-192/512.png` y `apple-touch-icon.png` del repositorio son la langosta blanca (los PNG idénticos byte por byte a los que se generaron en la 1.8.1), enlaces y manifiesto en `?v=3`. Registrado en `docs/BRAND.md` y en el documento del proyecto `claude/ESTADO_ACTUAL.md`.

## Ronda del 16/oct/2026 (tarde) · v1.8.4: Temperatura conectada, Mortalidad final aparte y borrado escondido
**Pedidos del usuario (tres mensajes seguidos):** «quiero que el sistema de temperatura esté conectado también con los inputs de las entradas… que se actualice solo y también tener ese input para agregar para tracking»; «la mortalidad final es algo que se calcula al final y es aparte… no quiero que sea parte del proceso a fuerzas»; «no me gustó el botón de Borrar todos los datos… que esté solo como en configuración avanzada, algo más difícil de hacer»; y «revisa que mi favicon sea la langosta blanca y actualiza mis registros».
- **Temperatura:** `tempAll()` combina `ST.T` con las temperaturas de `ST.R` (sin cambiar el modelo de datos ni copiar nada). Temperatura: columna «Origen» (Entrada · lote / Lectura · quién), filtro por tanque (`TFIL`, `data-tqf`), ruta `temperatura:<tanque>` que preselecciona el tanque; las de entrada no se eliminan ahí. Tablero de tanques: `ult` usa `tempAll`; «· Registrar ›». Lote: tarjeta con las lecturas de su tanque desde `rdate` (máx. 8) y «+ Registrar lectura».
- **Mortalidad final:** fuera de `steps` (menú con 4 pasos numerados) y de `STEP`; sección «Revisión» en el menú; `nxt()` ya no manda a `cierre`; Embarque sin botón siguiente; `guide()` «Paso N de 4» y acepta texto («Revisión aparte»); PDF «Revisión aparte · Mortalidad final». Modo piso conserva su mosaico «Conteo final» (es captura, no flujo). Actualizados `CLAUDE.md`, `AGENTS.md`, `PRODUCTO.md`, `README.md`, `DECISIONES.md`.
- **Borrar todos los datos:** `advCard()` dentro de `<details>` cerrado; `rstAll()` exige respaldo descargado en los últimos 15 min (`BK_T`, lo pone el botón de respaldo), BORRAR TODO y la contraseña (re-autentica con Supabase; en modo local no hay contraseña). Se quitaron los `prompt()`.
- `APPV` = una sola constante de versión (Administración decía 1.5.0).
- **Favicon:** verificado en el repo: `favicon.svg` es la langosta blanca (15 partes `#FFFFFF`, nada del rojo `#E8473D`), PNG 192/512/180 blancos, enlaces y manifiesto `?v=3`. No se encontró la dirección del sitio publicado para revisarlo en vivo. Se actualizó el estado en los documentos del proyecto de Claude.
- Pruebas: `temperatura_t.py` (47, en 1180 y 390 px). 27 grupos, 1401 verificaciones, TODO BIEN.

## Ronda del 16/oct/2026 · v1.8.3: eliminar una orden
**Pedido del usuario** (con captura del Panel, dos órdenes del 16/10/2026 sin líneas): «no sé cómo puedo eliminar un empaque que metí por accidente. They just stay there and I can't edit it or find where to remove it».
- No existía: solo `dl` (quitar línea sin cajas). Nuevo al final de `orden()`: tarjeta «Eliminar orden» para quien tiene `can('lot')`; con cajas empacadas solo explica; sin cajas, `dco` → confirmación en línea (`OA.cf='ord'`) → `dlo`. `dlo` vuelve a revisar `ordBoxes(o)`, vacía `o.lines` y llama `syncShip` por cada destino (borra embarques abiertos vacíos y recorre índices), quita `ST.M['emp:<orden>.<línea>']` (y sus fotos con `fotoDel`), saca la orden de `ST.OR`, `save()` y regresa a Órdenes. El registro `OR/<id>` se borra en la base por `syncStage`.
- Pruebas: `eliminar_orden_t.py` (33, en 1180 y 390 px; piso y consulta no ven el botón; con cajas no se puede ni forzando la acción). 26 grupos, TODO BIEN.

## Ronda del 15/oct/2026 (noche) · v1.8.2: datos de Entrada obligatorios y cambiar de modo sin perder nada
**Pedido del usuario:** «sí quiero que sean obligatorios para que no se le olviden al usuario anotarlos» (los de «Más»: temperaturas, kg por caja en tanque, desperdicio, fecha y hora) y «si estoy en modo piso registrando una entrada de langosta y apague el modo piso quiero mantenerme en la misma pestaña con los mismos datos sin perder nada».
- `lotErr` (una sola regla para `saveLot` y `penSave`) ahora pide también hora, temperatura del tanque (20–110 °F, el mismo rango de Temperatura), temperatura del producto (texto, puede ser rango), kg por caja en tanque (> 0) y desperdicio (≥ 0; 0 si no hubo). Solo al crear; la edición de lotes viejos no pasa por `lotErr`. `LOT_F` en el orden del formulario para que el foco vaya al primer dato que falta.
- Modo piso: `penMiss`/`penMc`: si la fila tiene algo y falta alguno de `PND`, el botón dice «Más · Faltan N» en rojo (`.pmx`, `.pmf`, `--cor`) y se actualiza al escribir (`penLive`). Al guardar ya se abría la fila con errores (`PND`).
- Cambio de modo: `modeDest()` decide a dónde ir: `pent` se queda en `pent` (la hoja también se dibuja en la vista completa, con «‹ Volver a Entrada» y `STEP.pent=1`); `pemp[:x]` ↔ `empacar:x`/`empaque`; Entrada con el formulario nuevo a medio llenar → `penFromForm()` pasa lo escrito a una fila. La hoja (`PEN`) ya vivía en memoria; antes solo se perdía de vista porque el cambio iba al inicio. Entrada (vista completa) avisa «Tienes N entradas sin guardar · Terminar de capturarlas ›». `switchMode` quita `sbo` (el menú ☰ del celular se quedaba abierto).
- Pruebas: `cambio_modo_t.py` (29, en 1180 y 390 px); `entradas_t.py` llena los datos de «Más» con `extra()` y prueba «Faltan», rango de temperatura y la vista completa; `e2e`, `correcciones_t`, `sincronizacion_t`, `piso_t` llenan los datos nuevos. 25 grupos, TODO BIEN.

## Ronda del 15/oct/2026 (noche) · v1.8.1: botón de atrás, ícono de langosta blanca y la contraseña de Samuel
**Pedido del usuario:** «si le doy al back button de android que me regrese a la window que estaba, no que me saque de la app»; «el logo de la app y también mi favicon sea como el icono de entrada, una langosta blanca»; y que explicara el botón «Más» de Entrada en Modo piso, sin cambiarlo.
- **Contraseña (antes, misma noche):** el usuario no podía entrar. Las dos cuentas de Administrador (Samuel Meza y Carlos Sandez, creadas el 12/oct desde el panel) **no tenían contraseña** y nunca habían entrado (registros de Supabase: «Invalid login credentials»). Con permiso del usuario se le puso a 39056mezas@gmail.com una contraseña temporal (bcrypt con `extensions.crypt`, verificada) y se le pidió cambiarla en Administración. La de Carlos sigue sin contraseña.
- **Atrás:** `navSync()` al final de `render()` guarda en el historial del navegador `[V.v, V.id, PISO]` (`pushState`; `replaceState` al entrar y al volver con atrás); `popstate` primero cierra lo que esté encima (`navOverlay`: foto, menú lateral `sbo`, Ajustes, menú del perfil) y vuelve a poner la entrada actual; si no, restaura pantalla y modo, limpia como `go()` y pasa por `fixRoute()`. La dirección de la página no cambia. Redibujar la misma pantalla no agrega pasos.
- **Ícono:** `favicon.svg` = langosta de `IC.recepcion` en blanco sobre `#0B1D59` con esquinas redondas; PNG 192/512/180 cuadrados completos con la langosta al 80 % (zona segura), sacados con Chromium; `icon-512` también `maskable`; `?v=3` en enlaces y manifiesto; `background_color` `#0B1D59`.
- **«Más» en Entrada (Modo piso), explicado sin cambios:** cada fila muestra lo que siempre se captura (proveedor, tanque, lote, kg por talla) y «Más» abre lo que no siempre se tiene a la mano (temperaturas, kg por caja en tanque, desperdicio, fecha y hora; fecha y hora ya vienen llenas). Si falta algo obligatorio ahí, la fila se abre sola. El número junto a «Más» dice cuántos de esos datos ya se llenaron.
- Pruebas: `atras_t.py` (41, en 1180 y 390 px). 24 grupos, TODO BIEN.

## Ronda del 15/oct/2026 (noche) · v1.8.0: fotos en Supabase Storage y base despierta en la veda
**Pedido del usuario:** «fix 1. Las fotos todavía viajan dentro de los datos… and fix 2. Antes del 15 de febrero hay que seguir la lista de la veda… I just want it to automatically do itself or just have it the way it is until I connect my own database server».
- **Fotos:** espacio de archivos privado `fotos` en `propesa_bc` (2 MB, solo imágenes; ver con perfil, subir y borrar Administrador y Piso, solo bajo `notas/`; sin regla de cambiar). La nota guarda `sb:notas/<id>/<n>.jpg`. Cola `FQ` en IndexedDB (`fotos-cola`), se sube en `syncNow()` antes de `flush()`; `outN()` la cuenta. Bajada con sesión y copia en IndexedDB (`F/<ruta>`). `fotoMigra` pasa fotos viejas dentro de notas (respaldo restaurado). Foto rechazada (4xx) se quita de su nota con aviso; 5xx o sin internet se reintenta y la nota se sube igual. `fotoDel` al eliminar nota y al borrar todo. Modo local sin cambios. `WN` y `cleanST` aceptan referencias.
- Reglas probadas en la base real dentro de una transacción que se deshizo (`raise exception` al final): el Administrador sube y ve; fuera de `notas/` se rechaza; una cuenta sin perfil y el anónimo no ven ni suben. La prueba con borrado se canceló en la confirmación de Supabase; la regla de borrar no se probó en la base real.
- **Veda:** `api/despierta.js` (Node, sin librerías) + `vercel.json` `crons` diario (`23 17 * * *`, el plan Hobby solo permite una vez al día, ±59 min). Consulta `rpc/has_admin` con la llave publicable (cuenta como uso para Supabase). `CRON_SECRET` opcional. README: la lista de 3 pasos se cambió por «se cuida solo» y cómo comprobarlo. El ambiente de trabajo no llega a supabase.co: la función se probó con el Supabase de mentira.
- Pruebas: `fotos_t.py` (34), `despierta_t.py` (8); el Supabase de mentira imita Storage (subir, bajar con sesión, borrar, duplicado 409, 2 MB, falla 500). 23 grupos, TODO BIEN.
- **Para que funcione hay que subir el zip a GitHub** (Vercel publica la app y la tarea diaria). El espacio de archivos ya está en Supabase.

## Ronda del 15/oct/2026 (tarde) · v1.7.1: verificación de la auditoría y tablas viejas fuera
**Pedido del usuario:** «revisa el zip y asegúrate de que todas las auditorías estén atendidas»; después, «aplicar `20261014d_quitar_tablas_viejas.sql` y la prueba manual con contraseña de 7 caracteres».
- Se revisó el código del zip contra los 20 puntos de las dos auditorías: todos presentes. Sin cambios al código. `correr_todo.sh` 21 grupos, 1197 verificaciones, TODO BIEN; `e2e.py` suelto sin dirección también pasa; `rendimiento_t.py` TODO BIEN; Lighthouse 100 en 15 pantallas. La función `usuarios` publicada (versión 3) es igual a la del repositorio.
- Lighthouse marca, sin bajar la nota, «label-content-name-mismatch» en los botones del mapa de tanques (Entrada) y en el botón de piezas de Empaque. No se tocó (cambia textos de pantalla).
- **Tablas viejas:** se verificó otra vez en `propesa_bc` (0 registros en las 9, ninguna vista ni otra pieza depende de ellas, `nuevo_perfil` vacía). El intento desde el asistente se canceló en la confirmación de Supabase (tercera vez); el usuario la aplicó él mismo. Verificado después: quedan `app_records`, `app_records_hist`, `profiles` (2), funciones `app_records_stamp`, `auth_user_id`, `has_admin`, `my_role`, `pull`, `push`, `solo_admin_cambia_rol`; disparadores `app_records_stamp` y `perfil_rol`. Los avisos de seguridad de Supabase ya no mencionan las tablas viejas.
- La cadena de archivos SQL del repo (schema → 20261014 → b → c → d) se probó en un Postgres 16 local y deja las mismas tablas y funciones, salvo `solo_admin_cambia_rol` / `perfil_rol`, que existían en la base (migraciones del 12/oct) pero no en ningún archivo del repo. Con permiso del usuario se copió de la base a `supabase/migrations/20261012b_solo_admin_cambia_rol.sql` (sin cambiar nada en Supabase). Probado en Postgres 16 local: con ese archivo la cadena deja lo mismo que `propesa_bc`; piso no puede cambiar su rol (rechazado), cambiar su nombre sí pasa, el Administrador y la llave de servicio sí cambian roles.
- Documentos: encabezados de `20261014d` y `schema.sql`, `SUPABASE.md` (con el orden para reconstruir la base), `ROADMAP.md`, `CHANGELOG.md`.
- **Pendiente:** la prueba manual con una contraseña de 7 caracteres en Administración (el usuario la hace el 16/oct).

## Ronda del 15/oct/2026 (tarde) · v1.7.1: código del lote completo en Modo piso
**Pedido del usuario:** «1. sí, mantenlo como tú dices: “Escribe el lote.” 2. El lote sale dependiendo su entrada» (respuesta a lo que se vio de paso en la 1.7.0).
- `.pk2` con `container-type:inline-size` y `.pk2 .cli{font-size:clamp(1.3rem,10cqi,2.6667rem)!important;overflow-wrap:anywhere}`: la letra (antes 40 px fijos, tarjetas de ~240 px) se ajusta al ancho; los códigos largos pasan a otro renglón. En tablet queda en ~21 px con texto normal. Opción no hecha (cambia el acomodo): que las tarjetas se estiren a todo el ancho cuando hay pocos lotes, para que el código salga más grande.
- Después el usuario dijo «sí, publícala»: función `usuarios` publicada en `propesa_bc` como versión 3 (antes versión 2), `verify_jwt:false` como estaba. Se comparó lo publicado con el repositorio: idéntico. No se pudo llamar a la función desde el ambiente de trabajo (sin salida a supabase.co); se pidió al usuario una prueba con una contraseña de 7 caracteres.

## Ronda del 15/oct/2026 (tarde) · v1.7.0: auditoría Parte 2, puntos 13 al 20
**Pedido del usuario:** «continúa hasta completar la auditoría» (después de la 1.6.0). Pausó a media ronda («pause») y luego «continue».
- 13 lista de la veda en el README (Supabase dice que una base pausada se reactiva hasta 1 año después, pero otra página suya dice 90 días: se pide no pasar de 90). También se corrigieron secciones viejas del README (conteo de pruebas, «Límites» de la v1.0).
- 15 y 20 en `supabase/functions/usuarios/index.ts` (`profiles()` cuenta todas las cuentas; `checkPw` 8). El Supabase de mentira hace lo mismo (`/__sin_admins`). Lo publicado en `propesa_bc` (versión 2) es igual al repo anterior; publicarlo queda a decisión del usuario.
- 16 `?modo=local` por omisión en 21 pruebas y en `accesibilidad.mjs` (un primer intento dejó el comentario tragándose el resto de la línea en 5 archivos; se corrigió). Lighthouse ahora mide 15 pantallas reales: acceso y configuración daban 98 (sin región principal) → `role="main"` → 100 en todas.
- 17 sin `opacity:.62` en `.pbx.sv`; token `--plk` (navy en claro, cian en oscuro) para `.plot span`. Contraste medido con script propio.
- 18 script que lista clases del CSS que no aparecen en el resto del archivo, excluye las que se arman con variables (`kc${q}`, `pc${q}`, `sz${i}`); dio las mismas 31 de la auditoría. Comparación de 252 capturas: con animaciones encendidas había diferencias en zonas animadas (también entre dos corridas del mismo código); con animaciones apagadas, 0 diferencias.
- 19 `.chipb` 44 px y `.alk` inline-block de 44 px (se probó alinear la viñeta arriba y se regresó: se veía mejor como antes).
- Visto de paso, sin tocar: en Modo piso, «¿De qué lote sacas las langostas?», el código del lote se corta dentro de su tarjeta en 1180 px.

## Ronda del 15/oct/2026 · v1.6.0: auditoría, puntos 3 al 12
**Pedido del usuario:** «make sure every fix is completed» de `AUDITORIA_PONYTAIL_v1.5.0.md` (después de la 1.5.1 con el 1 y el 2).
- La sesión se reanudó a media ronda: el #3 ya estaba en el código (ids fijos con `pIx`, `ensureIds()` al arrancar) con una prueba que fallaba por suponer la posición exacta del embarque; se cambió a «el embarque nuevo queda antes» y se quitó una línea de depuración.
- #4 `byCat`/`catTxt` (recorren `RC`) en Trazabilidad, `bsum`, Embarque, PDF de Empaque (6 recuadros y columna Amarillo), PDF de Embarque e informe de cierre. #5 `pu` en `ST.O` (`closeP`, `WN.O`, `cleanST`) y `pdfMake('embu')`. #6 aviso en `shipIssues` → `empacar:` (vista completa). #9 revisión de `bal` antes de anular y `mvNo`. #10 `lotErr` + `addLot` (`saveLot` y `penSave`); `penVal` agrega solo «Repetido en la fila».
- #7 IndexedDB: `idb/idbGet/idbPut`, `cacheST` en cadena (`CACHE_W`) con `{st,since}` en un registro, `SINCE` en memoria, `loadCache()` antes de `boot()` (la sesión necesita `ST.U` de la copia), paso de la copia vieja de `localStorage`, aviso `CACHE_ERR`. La cola `OUT` se queda en `localStorage`.
- #8 sin el camino `app_records?on_conflict` (también se quitó del Supabase de mentira, con `/__sin_push`); prueba nueva con `push` respondiendo 404. #11 fuera `hero`, `tl`, `col`/`PAL`, `shipCons`, `data-q`, `pison`/`pisoff`, ramas `k`/`sk` de `data-pe`, `m` en `buscar`, `BN`/`N`/`PK`/`ORc` y `seedM`/`seedOR`/`cleanOrders`/`migratePK`.
- #12: se probó guardar el texto de cada caja en caché (en vez de por lote) y no mejoró en este equipo (el tiempo se va en rearmar los 40 mil registros, no en convertirlos a texto); se dejó como estaba. `rendimiento_t.py` mide stage y apply con límites 200 / 320 ms (CPU 4×); con el caché por lote apagado da 302 / 355 y falla, así que el límite sí detecta.
- Se revisó en 390, 820 y 1440 px, texto Normal y Muy grande, claro y oscuro (Embarque, Administración, lote): sin desbordes. PDF del packing list revisado como imagen.
- Pendiente (de la Parte 2 de la auditoría, no pedida en esta ronda): 13 (veda y pausa de Supabase), 14 (Safari), 15 (`setup` en `usuarios`), 16 (`?modo=local` en las pruebas sueltas), 17 (contraste de cajas guardadas), 18 (CSS sin uso), 19 (avisos de 44 px), 20 (contraseñas de 8).

## Ronda del 15/oct/2026 · v1.5.1: auditoría #2, puntos 1 y 2
**Pedido del usuario:** «read my zip and fix 1 and 2» de `AUDITORIA_PONYTAIL_v1.5.0.md`.
- **1. Registro malo descompone pantallas.** Reproducido con la base de prueba: consignatario 99 (Empaque, orden, «Empacar cajas» de piso), fecha como número o vacía (`fd`/`fs` → Panel, Órdenes, Empaque), 0 cajas (Modo piso: «Invalid array length»). Además, después del error la tablet dejaba de sincronizar (`syncLoop` moría) y seguía rota aunque se borrara el registro. Arreglo: `WN` con las reglas de `cleanST` (`wd` fechas, `wt` texto que nunca es null, `wp` convierte números a texto, `LTYPES`, líneas con ciudad/consignatario válidos y ≥1 caja; `B`, `L`, `T` y `R` sin lote → `null` = se ignoran); `encodeST` salta los `null`; `syncLoop` con `try`. Se comprobó que lo válido no cambia: un año de datos (19,394 registros) normalizado por el `WN` viejo y el nuevo da exactamente lo mismo.
- **Consecuencia que se cuidó:** `OUTB` guarda la versión ya limpia; si `WN` arregla un registro viejo, la base lo tiene distinto y lo rechazaría para siempre. `flush()` ahora, si la base devuelve lo mismo que se esperaba (solo escrito distinto), vuelve a subir una vez con lo que hay de verdad en la base.
- **2. Segundo cambio perdido con internet lento.** Reproducido (tallas 1 → 2 con subida lenta: quedaba 1 y aviso falso). Arreglo en `flush()`: al terminar de subir, si el registro se volvió a cambiar y no hubo choque, `OUTB[k]` = lo que se acaba de subir; si hubo choque de verdad, se descarta también el cambio de en medio (gana la base, un solo aviso).
- **Pruebas:** `sincronizacion_t.py` +13 (registros sin sentido en A y Modo piso, orden arreglada en la base sin aviso falso, internet lento); `supabase_falso.py` `/__lento`. Las nuevas fallan con la v1.5.0. 20 grupos, 1114 verificaciones, TODO BIEN.
- Pendiente de la auditoría: 3 (vivas en otro embarque), 4 (Amarillo en packing list e informe), 5 (PDF de otro embarque) y del 6 al 12.

## Ronda del 14/oct/2026 (tarde) · v1.5.0: decisiones del cliente y Empaque por lote
**Pedido del usuario:** preguntas una por una para entregar (alcance = lo que ya hay; Supabase gratis; cuentas del desarrollador; piloto con papel; 19.6 kg; categoría = talla con Amarillo; empacar no resta; desperdicio resta del total; aviso semanal de respaldo; logo lo pide al cliente). Luego: «no me gusta que en cada caja tienes que elegir de qué lote es» y, con una captura, «dime dónde estoy y el lote que empaco, y pestañas por lote como Chrome».
- Hecho: peso bruto 19.6 (`KGB`, `kb()`); `RC.A` Amarillo (listas `Object.keys(RC)`, estilos, conteos, PDF, columna en Órdenes); teclado 2×2 en pantallas anchas (`--kpk` recalculado para la fila extra); filas de Empaque sin lote (la columna «Lote» se quitó; el selector solo al corregir, en la barra de acciones); pestañas `.pklots` fijas en tablet/computadora; título `.hdt` en todos los tamaños con `#hdsub` (cliente · lote) en `empacar`.
- Nota: mientras se trabajaba, alguien más editó `index.html` y `teclado_t.py` (quitó el selector de lote de las filas nuevas y agregó pruebas); se conservó y se terminó encima.
- Después: «no me gusta que se esté repitiendo el input de categoría… que el keypad sea mi herramienta principal, que se pueda cerrar y abrir» y «quiero que las cajas se miren así» (tarjetas de Modo piso). Hecho con estilos sobre la misma tabla (`.pkx .pktw .pkt` → rejilla de tarjetas; `td.pkno{display:contents}` para ordenar título, número, categoría y estado) sin tocar captura ni guardado; `.pkx.kpo` esconde los botones no elegidos; `kpPad('full')` solo con el teclado abierto; «Cerrar»/«Abrir teclado» (`data-kpo`).
- Otra vez alguien editó en paralelo (`sincronizacion_t.py`, `estados_caja_t.py`: abren Empaque con el teclado cerrado). Se conservó.
- Teclado: X para cerrar (esquina del teclado) y botón flotante con ícono de teclado numérico para abrir (anclado a la barra de «Guardar cajas»). Ícono de Entrada = langosta blanca (silueta de `favicon.svg`); Embarque conserva el camión.
- **Tablero de tanques** en Entrada (`tanques()`, estilos `.tq*`): pedido «quiero ver todos mis tanques y en vivo lo que tienen». Primero se hizo con tarjetas; el usuario mandó un dibujo del piso y quedó como mapa (`.tqmap` con `grid-template-areas`: «leg t1 / leg t2 / t6 t3 / t5 t4») más el detalle del tanque tocado. Prueba nueva `tanques_t.py` (20 grupos) y 3 verificaciones «en vivo» en `sincronizacion_t.py`. Pregunta nueva en el roadmap: capacidad de cada tanque.
- **Auditoría `/ponytail-audit` (tarde):** (1) `WN` ahora valida números con `wnn`/`wn0` — temperaturas, kg, desperdicio, vivas y peso de componentes ya no aceptan texto; un valor con código llegaba al tablero de tanques (primero de Entrada) y se probó el robo de sesión antes y después. (2) `inicio()`: «En tanques» suma solo lotes abiertos (`!R_(l).closed`), igual que el mapa; antes contaba los cerrados (1852 vs 925.8 kg). (3) pestañas de lote en Empaque: con cajas escritas sin guardar, no cambian de lote y avisan. Pruebas: +T/ y números con código en `sincronizacion_t.py`, Panel en `tanques_t.py`, pestaña bloqueada en `estados_caja_t.py`.
- Pendiente: desperdicio que resta del total del lote; aviso semanal de respaldo; aplicar `20261014d_quitar_tablas_viejas.sql`; quitar estilos muertos de la tabla vieja de Empaque; manual y acta de entrega.

## Ronda del 14/oct/2026 · v1.4.1: no pisar cambios de otros equipos
**Pedido del usuario:** después de una revisión de código (plugin ponytail, `/ponytail-review`), «arregla 1 y 2», luego «sí, continúa en propesa_bc, y arregla también 3, 4 y 5».
- **1. Un equipo sin internet ya no deshace lo que guardó otro.** Se reprodujo: piso sin internet captura las vivas de un embarque, el Administrador lo cierra, piso vuelve y el embarque se reabría en todos los equipos. Ahora cada cambio viaja con cómo estaba el registro (`propesa-outb`) y la función nueva `public.push` (`supabase/migrations/20261014b_sin_pisar.sql`) solo lo guarda si la base sigue igual; si no, gana la base y el equipo ve «No se guardó tu cambio: otro equipo lo cambió antes…». Se probó la función en un Postgres 16 local (10 casos). Si la migración no está aplicada, la app sube como la v1.4.0.
- **2. Consulta ya no borra lo pendiente de otro usuario.** Se reprodujo: piso captura sin internet, cierra sesión, entra Consulta en la misma tablet y lo pendiente se borraba. Ahora Consulta no anota ni vacía la cola; lo pendiente se sube cuando vuelve a entrar un Administrador o Piso.
- **Pruebas:** `sincronizacion_t.py` +27 verificaciones (choque de embarque cerrado, aviso, Consulta en la tablet de piso, subida rechazada, carácter nulo, existencia negativa, código escondido, base sin `push`); `correcciones_t.py` e `inicio_t.py` ajustadas al acceso sin contraseñas. 19 grupos, 972 verificaciones. `supabase_falso.py` imita `rpc/push`. Versión 1.4.1.
- **3. Una subida rechazada ya no deja al equipo sin recibir lo de los demás** (`syncNow` baja aunque `flush` falle) y `wp()` quita el carácter nulo que Postgres no acepta en `jsonb`.
- **4. Historial:** tabla `app_records_hist`, la llena el disparador `app_records_stamp` con la versión anterior en cada cambio. Solo Administrador la lee.
- **5.** Función `usuarios` v2 sin el borrado repetido del perfil. Quitar el disparador `al_crear_usuario` (no hace nada) fue cancelado por la base; se dejó.
- **Auditoría (`/ponytail-audit`) y «arregla los 5»:**
  1. Código escondido desde la base (comprobado: una cuenta de piso escribía un embarque con `<img onerror>` y se llevaba la sesión del Administrador). `WN` ahora revisa como `cleanST`: `wi` quita `< > " ' ` & \`, `wcolor` solo colores, `wimg` solo imágenes base64. Prueba que recorre 11 pantallas; falla con la versión anterior.
  2. `shrink()` a 800 px y calidad 0.6 (~120 mil caracteres por foto, antes ~250 mil): caben ~40 fotos en vez de ~20. Pendiente de fondo: fotos a Storage.
  3. Aviso «Existencia negativa» para el Administrador en `topBanners`, con «Ver lote ›». Prueba con dos Administradores (uno sin internet).
  4. Tablas viejas: verificadas vacías; el borrado se canceló en Supabase (pide confirmación). Queda `20261014d_quitar_tablas_viejas.sql` por aplicar.
  5. Se quitó `sha256`, `pwHash`, `PWD0`, `migrateUsers`, el aviso de contraseña de prueba y las contraseñas de `cleanST`. El modo local entra con el correo.
- **Supabase:** migraciones `sin_pisar` e `historial` aplicadas en `propesa_bc` y probadas ahí dentro de una transacción deshecha (0 registros quedaron). Antes se probaron en un Postgres 16 local.

## Ronda del 14/oct/2026 · v1.4.0: base compartida
**Pedido del usuario:** «que toda la información sea centralizada; quiero ver lo mismo en todos los equipos y todas las cuentas. Mientras probábamos, cada equipo tenía sus propios valores». Eligió usar el proyecto de Supabase **`propesa_bc`** (ya tenía aplicado `schema.sql` y dos Administradores creados desde el panel).
- **Supabase:** tabla `app_records` (un registro por lote, movimiento, caja, orden, embarque, informe, lectura y nota; `rev` que solo crece), `pull()`, `has_admin()`, `email` en `profiles`, perfiles ya no se crean solos, «ver» solo con perfil, perfiles solo los cambia el Administrador. Función Edge `usuarios` (alta, cambios, baja y primer Administrador). Se confirmó el correo de los dos Administradores existentes para que puedan entrar. Primer intento de migración con `drop policy` se canceló; se aplicó por partes con `alter policy`.
- **App:** acceso con Supabase Auth; usuarios desde `profiles`; local primero con cola de cambios y descarga cada 4 s; los embarques viajan con id fijo y se traducen a índices; ids que no chocan (`uidN`, `uidS`); avisos «Descargando…» y «Sin conexión»; Administración con estado de la base, respaldo/borrado para todos y «Datos viejos de este equipo». Modo local solo para pruebas (`?modo=local` en localhost).
- **Pruebas:** `sincronizacion_t.py` + `supabase_falso.py` (49). Todo el resto en modo local. 19 grupos, TODO BIEN. El ambiente de trabajo no puede llegar a supabase.co, así que las reglas se probaron con SQL directo en la base (como admin, sin perfil) y la app con el Supabase de mentira.
- **Pendiente:** que el usuario entre con los dos Administradores (si no recuerdan la contraseña, se cambia); desactivar en el panel el registro libre y activar la protección de contraseñas filtradas; fotos a Storage; correo real con PDF.

## Ronda del 17/oct/2026 · v1.9.0: hoja de empaque (Formato 06), indicaciones de carga y «hieleras»
**Pedido del usuario:** los datos del Formato 06 para cada orden (fecha, especie, horas, lotes, destino, consignatario, tanques de origen, placas, chofer, teléfono, peso bruto, temperatura del producto, tanque y temperatura, hieleras por talla, quién realizó, observaciones y connotaciones S/NS/N/D/N/A), «requerido por ley para tenerlo en archivo», y que todo salga en el PDF y el correo. En Empaque el término correcto es «hieleras». Después pidió «observaciones» del embarque y del camión que no se puedan pasar por alto (ej. «ECHAR 2 TARIMAS VACÍAS Y FLEJE»).
**Respuestas del usuario a las preguntas:** una hoja por orden (cada orden va a un solo destino; varios lotes y puede llevar varios consignatarios); las connotaciones son un estándar de monitoreo del empaque que se pide al terminar (un toque en S si todo fue normal); «hieleras» en toda la app; tanques de origen y tanque y temperatura los propone la app.
- **Datos:** `o.f` en cada orden (`hi, hf, re, ev, ob, pl, ch, tel, tp, to, tq`), limpiada por `f6Norm` en `cleanST` y `WN.OR`, copiada en `decodeST`. `p.ob` en cada embarque (hasta 500 letras) en `cleanST` y `WN.P`. No cambia Supabase (viajan dentro de los registros `OR/<id>` y `P/<u>`).
- **Código:** `f6`, `f6Prop`, `f6Miss`, `f6Lock`, `f6Start`, `f6Card`, `f6Chip`, `f6Txt`, `f6Pdf`, `obsBan`, `shipObs`; eventos `data-f6` (guardar y evaluación) y `data-obs` (indicaciones). La hora inicial la pone `f6Start` al guardar la primera hielera (vista completa y Modo piso). `shipIssues` avisa la hoja incompleta; `closeP` pregunta antes de cerrar con la hoja incompleta y agrega la hoja y las indicaciones al correo.
- **Decisión tomada sin preguntar (revisar con el usuario):** cerrar el embarque con la hoja incompleta no se bloquea, solo pregunta; el PDF la marca «FALTAN DATOS DE LA HOJA».
- **Pruebas:** `hoja_t.py` (110). Las pruebas existentes se pasaron a «hieleras».

## Ronda del 17/oct/2026 (2) · v1.10.0: órdenes como la hoja de PROPESA, hieleras de 15 kg y monitoreo de temperatura
**Pedido del usuario:** (1) en el tablero de tanques, cuántas hieleras de 15 kg hay por talla; (2) al crear una orden, por cada destino/consignatario: total de hieleras, cuántas por talla o color, y ahí se confirma el peso bruto (hieleras 1.4 · gel ice 1.5 · tarimas 9.9 · producto 16 · caja de cartón 0.9), similar a su «ORDER LIST»; (3) monitoreo de temperatura de tanques como control interno: fecha, hora, termómetro flotante, superficie del agua, interna del producto.
**Respuestas del usuario:** ya no se capturan clientes finales; lo que cambia por orden es el kg de producto (15 o 16); las tallas pedidas se revisan contra lo empacado (aviso rojo); rango de temperatura «48.4 °C y 56.6 °C» (se tomó como °F: la app mide en °F).
- **Datos:** línea de orden nueva = `{id, city, cons, boxes, z:[B,R,V,A], kp, tar, cc}` (sin `cli`); `lnX` la limpia en `cleanST` y `WN.OR`. Las líneas viejas conservan `cli` y su fórmula (cartón por hielera, sin tarimas). `W.t` (tarima 9.9). Sin cambios en Supabase.
- **Código:** `lnC`, `lnG`, `lnN`, `ordC`, `ordG`, `ordN`, `cMerge`, `lnPz`, `lnZdif`, `zTable`, `pbTable`, `lnForm`, `lnRead`, `lnBlock`, `shipC`, `shipZauto`, `h15`, `TRNG`, `tOut`, `tCell`, `pdfTemp`. Embarque: `p.c` = componentes de sus líneas (sin renglones en 0) y `p.z` = suma de tallas de sus líneas.
- **Decisiones tomadas sin preguntar (revisar con el usuario):** tarimas y cajas de cartón se escriben en cada orden (en su hoja cambian por consignatario); el rango aplica a las tres temperaturas; las temperaturas de entrada (58–60 °F en los datos de prueba) salen en rojo con ese rango.

## Ronda del 17/oct/2026 (3) · v1.10.1
**Pedidos del usuario:** quitar por ahora el rango de temperatura (dejarlo pendiente); la tarima se queda en 9.9 kg; con la cuenta de Consulta entró a Modo piso y no podía salir; regresar «Borrar todos los datos», solo para Administradores y escondido. También aclaró que un embarque puede llevar varias órdenes (ya se puede: «Unir» en la orden y «Agregar otra orden» en el embarque, para el mismo destino y consignatario; el plan del camión junta todos los embarques abiertos).
- `TRNG=null`: `tOut` siempre falso, sin aviso ni textos de rango; con `TRNG=[mín,máx]` vuelve todo.
- `pisoShell`: el interruptor sale para todos menos el Encargado de piso.
- `advCard` / `rstAll` / `BK_T` / `ADV` (como en la v1.8.4): `<details id="adv">` al final de Administración; respaldo en 15 min, BORRAR TODO y contraseña (`sbAuth('password')`); vacía R, L, B, OR, P, O, T, M y borra las fotos; cada registro se sube como borrado.

## Ronda del 17/oct/2026 (4) · v1.11.0: proveedores de una lista y lote sin entrada
**Contexto:** el usuario pidió probar la app con sus documentos reales (fotos de bitácora, Formatos 02 y 06, orden a proveedor, logística, control de envío y lista de consignatarios). Resultado y plan de transición en el proyecto (`PRUEBA_DOCUMENTOS_REALES.md`, `PLAN_TRANSICION_PAPEL_A_PLATAFORMA.md`). Decidió **cambio directo** del papel a la app y **empezar en cero**.
**Pedidos de esta ronda:** (1) el proveedor de una lista; (2) poder empezar un empaque sin entrada.
**Respuestas del usuario:** lista con los proveedores que hay hoy y un lugar en Administración para editarlos o agregar; la app propone el código del lote; solo el Administrador agrega proveedores; además del nombre y la clave se guardan RFC y permiso de pesca. Lote sin entrada: se anotan lote, proveedor y tanque; existe siempre, con aviso «Sin entrada · Completar ›»; lo hacen Administrador y Encargado de piso; no cuenta en mortalidad ni en el tablero.
- **Datos:** `ST.PV = [{id, n, k, rfc, per, off?}]` (sin `ST.PV` se usa `PV0`); registros `V/<id>` (`WN.V = pvClean`, `encodeST`, `decodeST`, `cleanST`). Lotes: `R.pv` (id del proveedor) y `R.ne` (sin entrada), solo cuando existen, así los lotes de antes se suben igual. Sin cambios en Supabase.
- **Código:** `PV0`, `pvAll`, `pvOn`, `pvBy`, `pvMatch` (lote de antes con el nombre exacto), `pvClean`, `lotProp` (WLR + clave + ddmmyy, + B, C…), `pvOpts`, `LPV`, `penD` (la hoja guarda el id del proveedor en `r.d.origin`), `provCard`, eventos `data-pva`; `neZone`, `neFormHtml`, `neSave`, `neBanner`, eventos `data-nea` y `data-ne`; `addLot` completa un lote `ne`; `lotErr` no marca como repetido un lote `ne`; `calc`, `cierre`, `pdfMort`, `pdfEntrada` y el inicio de Modo piso dejan fuera los lotes `ne`; `stc` dice «Sin entrada»; `lotForm` con `form.pre` (completar). Tocar un lote propuesto lo selecciona completo.
- **Corregido:** `ADV` también se toma al tocar el título de «Configuración avanzada» (el evento `toggle` llegaba después de un redibujo inmediato).
- **Decisiones tomadas sin preguntar (revisar con el usuario):** nombres de la lista inicial como en la bitácora («SCPP Leyes de Reforma» por «SCCP LEYES DE REFORMA»); RFC con formato de 12–13 caracteres; un lote sin entrada solo acepta letras, números y guion (3 a 30); si el lote escrito ya existe, se elige en vez de crear otro.
- **Pruebas:** `proveedores_t.py` (128). `ajustes_t`, `menu_t`, `correcciones_t`, `e2e`, `temperatura_t`, `sincronizacion_t`, `piso_t`, `entradas_t`, `cambio_modo_t`, `recarga_t`, `generar_datos` y `accesibilidad.mjs` eligen el proveedor de la lista; `inicio_t` (versión 1.11.0).
- **Pedido a media ronda (17/oct, 23:45):** «No me gusta que dentro de la app mencione indicios de que no está terminada o de los lotes escritos a mano o con la info que no está». Se quitaron de lo nuevo la sección «Nombres escritos a mano», «(escrito a mano, de antes)», los párrafos de explicación del lote sin entrada y el aviso en el PDF de Entrada. El usuario eligió además cambiar en toda la app los vacíos de «Todavía no hay…/Aún no hay…/Sin datos todavía» por textos cortos y quitar «(de una versión anterior)»; no eligió quitar las cajas de guía ni los faltantes de los PDF. Se quedan los mensajes de conexión. Prueba nueva: ninguna pantalla vacía dice «Todavía no hay», «versión anterior» ni «escrito a mano». 34 grupos, 1862 verificaciones, TODO BIEN.

## Ronda del 18/oct/2026 · v1.12.0: pedidos después de usarla en el celular
**Pedidos del usuario (16):** quitar «Revisión aparte / se calcula sola» de Mortalidad; editar pesos desde Embarque; ventana para descargar la app; total de hieleras automático y tarimas/cartón aparte en la orden; la hora inicial se trababa (reloj de Android): botón o casilla normal; en celular al terminar de empacar no pasaba nada, el teclado no se cerraba y decía «0 completadas»; aviso «Sin líneas» poco claro; la lista de órdenes se veía fuera de lugar (no tenía estilos); agregar proveedor desde la Entrada; quitar «Quitar guardadas de la lista» (perdió su avance por un toque); nada de calendario ni reloj del teléfono; los datos extra de la entrada solo aparecían al guardar; empacar sin entrada y conectarlo después; quitar el CSV; quitar «Eliminar orden» en Modo piso.
- **Fechas/horas:** `pD`, `pH`, `dIn`, `hIn`; formato al escribir (`data-dt`), «Hoy»/«Ahora» (`data-dtn`). Se leen con `pD`/`pH` en Entrada, hoja de Modo piso (`penD`), Órdenes (`new`, `se`), Temperatura y Formato 06. Por dentro todo sigue ISO.
- **Empaque:** `pkAuto`/`pkAutoV` (al tocar categoría con piezas, o Enter con categoría) guardan esa hielera y recorren `PKD.rows`; `PKD.fin` + `pkFinFx` (tarjeta «Esta línea ya tiene todas sus hieleras» con animación, se quita el foco); el teclado solo se dibuja con filas pendientes o corrigiendo (`padOn`).
- **Orden:** `zAny`, `zSum`; `lnRead` toma el total de las tallas o, sin tallas, el escrito (`z:null`); líneas sin `z`. `shipZauto`, `shipZpk`, `zLive` (en `save`): el embarque con líneas sin tallas toma las de lo empacado y no avisa de tallas.
- **Proveedor desde Entrada:** `NPV`, `npvHtml`, `pvNew`, opción `__new` en `pvOpts(…, add)`.
- **Sin lote:** `slLot` (R con `ne` y `sl`, sin proveedor ni tanque), `neJoinCard`, `neJoin` (pasa hieleras y notas; borra el provisional). `WN.R`/`cleanST` con `sl`; `cleanST` deja tanque vacío en lotes `ne`.
- **Pesos en Embarque:** `EWP`, `pwPanel` (mismos campos `pw_*` y la misma acción `pw`).
- **Instalar:** `INST`, `instShow`, `beforeinstallprompt`, `appinstalled`, `propesa-inst` (7 días); `sw.js` registrado solo con la base compartida; `vercel.json` con `no-cache` para `/sw.js`.
- **Quitado:** `ordCsv` y su botón; botón `data-pa=clear`; «Eliminar orden» con `PISO`.
- **Decisiones tomadas sin preguntar (revisar con el usuario):** «propesa.org» — la ventana sale en cualquier dirección donde esté la app; el dominio se conecta en Vercel. El grupo «Revisión» del menú se queda (solo se quitó «Se calcula sola»). La ventana de instalar vuelve a salir 7 días después de «Ahora no».
- **Pruebas:** `v112_t.py` (109). Ajustadas: `e2e`, `estados_caja_t`, `teclado_t`, `hoja_t`, `ordenes_t`, `editar_orden_t`, `recarga_t`, `pesos_t`, `temperatura_t`, `avisos_t`, `correcciones_t`, `piso_t`, `entradas_t`, `cambio_modo_t`, `proveedores_t`, `inicio_t`.

## Ronda del 22/oct/2026 · v1.13.0: compradores de fuera ven la disponibilidad en vivo
**Pedido del usuario:** «modo consulta» donde las cuentas de consultores entren y tengan los datos preparados. Al revisar: Consulta ya existía, pero entraba al Panel del operador y la base le dejaba leer todo. **Respuestas:** (1) son gente de fuera, como en China; (2) la semana; (3) lo que va entrando, en vivo: «lo que tengo en los tanques para tenerlo a mis consultores y hacer ventas». Decisiones: **1 A** (al cerrar el embarque la salida se registra sola; disponible = tanques − lo pedido que no sale), **2 No** (sin temperatura), **3 Inglés**, **4 Sí** (cambiar las reglas de seguridad).
- **Rol `cliente`** (`ROLE`, «Cliente (comprador)»). `render0` → `cliView()`: pantalla única en inglés (`lang="en"`), sin menú ni Ajustes: Available stock por talla (`ZEN`, `kgEN`, hieleras de 15 kg con `h15`), «Reserved, size not assigned yet», Total available, Received in the last 7 days (por el reloj de quien la ve), «Live · last change …» (`cliAgo`), «Sign out». Estilos `.cli*`.
- **Hoja `D/disp`:** `dispCalc()` en una pasada por `ST.L` (no usa `bal` por lote, para que `encodeST` siga rápido con un año de datos): tanques como el tablero (lotes abiertos con existencia, `max(0)` por talla) − líneas de órdenes cuyo embarque no está cerrado (`z` × `lnKp`; sin tallas → `u`); `e` = RECEPCION por fecha, 14 días hasta la entrada más reciente. **No depende de la fecha ni del equipo** para que todos calculen igual. `WN.D`, `encodeST` la agrega; `decodeST` la deja en `_orph`. `applyRows` llama a `syncStage` al final (la hoja cambia con lo que llega de otros; antes se quedaba vieja hasta el siguiente guardado). Consulta no la cuenta como cambio (si no, volvía a bajar todo). `flush` no avisa «otro equipo lo cambió antes» si solo chocó la hoja.
- **Cuenta Cliente en la base compartida:** `syncNow` → `dispNow()` (mismo `pull`, desde el último `rev` de la hoja; no baja ni sube `ST`); `flush` y `upFotos` no corren con Cliente; `signOut` limpia `DISP`/`DREV`.
- **Salida automática (`salidaAuto`)** en `closeP`: SALIDA_EMBARQUE por lote y talla (`TKEY`), kg de producto de la línea (`lineOf`, `lnKp`), `rc = 'E/<u>'`, recortada a la existencia; sin lotes cerrados ni sin entrada. Reabrir (`op`) quita los movimientos con ese `rc`. Aviso: «Salieron X kg de los tanques».
- **Base:** `migrations/20261022_cliente.sql` aplicada en `propesa_bc` (migración `cliente`): rol en `profiles_role_check`; «ver» de `app_records` (cliente solo `D/disp`), de `profiles` (cliente solo el suyo), «fotos ver» y «leer reportes» solo admin/piso/consulta. Comprobada en la base real dentro de una transacción que no se guardó: el Cliente solo recibe `D/disp` (también con `pull(0)`) y su perfil, 0 archivos; el Administrador ve todo. Función `usuarios` versión 4 (acepta `cliente`, `verify_jwt` apagado como antes). La base estaba vacía (0 registros con datos), así que no hubo embarques viejos que corregir.
- **Decisiones tomadas sin preguntar (revisar con el usuario):** hieleras de 15 kg en la pantalla del comprador (como el tablero de tanques); «últimos 7 días» en vez de lunes a domingo; tallas en inglés Small / Medium / Large / Jumbo con sus gramos; el desperdicio no resta de la disponibilidad (el tablero de tanques tampoco lo resta); acceso y ventana de instalar siguen en español.
- **Pruebas:** `disponible_t.py` (nueva, Supabase de mentira en el puerto 8792); `supabase_falso.py` con las reglas del Cliente.


## Ronda del 22/oct/2026 · v1.13.1: la hielera completada muestra su categoría

- **Pedido:** en Empaque, ver si la Hielera 1 quedó Verde o Roja en la misma tarjeta, no solo más abajo.
- **Causa:** con el teclado abierto, una regla de estilo ocultaba la categoría de toda tarjeta sin botón marcado; las completadas no tienen botones, así que también se ocultaba la suya.
- **Arreglo:** esa regla ya no aplica a las completadas (una línea de CSS). Sin cambios de texto, datos ni flujo. Prueba nueva `categoria_completada_t.py`.
- **Segundo pedido:** el avance (completadas · pendientes · %) flotaba debajo del teclado y no le gustaba. Ahora va arriba de las hieleras, quieto, debajo de «Hieleras de …»; «Guardar hieleras» sigue abajo. Ajustada `estados_caja_t.py` (el avance se lee de su nuevo lugar).

## Ronda del 22/oct/2026 · v1.13.2: dominio propesa.org y ROADMAP al día
**Revisión del usuario** (con la v1.12.0 de su zip): cinco grupos de pruebas bien, pero no se confirmó la suite completa; la vista previa del link apunta a `propesa.vercel.app`; y según `ROADMAP.md` faltaban base compartida, ids estables, correo con PDF, importar datos, bitácora de auditoría y las preguntas 3, 11 y 17.
- **Suite completa:** 37 grupos, 2050 verificaciones, TODO BIEN; `inicio_t` y `vista_previa_t` repetidas después del cambio.
- **Dominio:** `og:url`, `og:image`, `og:image:secure_url` y `twitter:image` → `https://propesa.org/`. `propesa.org` ya sirve la misma página que `propesa.vercel.app`. `vista_previa_t` lo vigila.
- **ROADMAP:** estaba en la v1.4.0. Base compartida, ids estables (`uidN`/`uidS`), historial (`app_records_hist`) y la pregunta 3 ya estaban hechos; se marcaron. La sincronización usa `pull` cada 4 s, no Realtime. Pendientes reales: correo con PDF (falta remitente y cuenta del servicio de correo, pregunta 16), importar datos (faltan los archivos), pantalla del historial, alertas de temperatura (pregunta 11), ocupación de tanques (pregunta 17).
- **Sin cambios** en Supabase, en pantallas ni en datos.

## Ronda del 23/oct/2026 · v1.13.3: los pesos se editan en Embarque

- **Pedido:** «No me gusta que esté en Administración; quiero que esté en el paso donde se necesita» (tarjeta «Peso de la hielera»).
- **Arreglo:** Embarque ya tenía «Editar pesos» (v1.12.0, `pwPanel`), así que se borró la tarjeta `#pesos` de Administración y su salto `admin:pesos` en `render()`. La línea del producto por omisión y el total por hielera (`#pw_n`, `#pw_tt`) pasó a `pwPanel`. Mismo guardado (`data-a=pw`), misma validación, mismo registro `W/pesos`.
- **Ojo:** el panel solo aparece en embarques abiertos; los pesos de siempre (`W0`) siguen valiendo mientras no haya ninguno.
- **Pruebas:** `pesos_t.py` ajustada; suite completa 37 grupos, TODO BIEN.

## Ronda del 23/oct/2026 · v1.14.0: varios camiones, mover hieleras y embarques cerrados aparte

- **Pedido:** «I want to be able to have different embarques and also move the boxes around inside the truck. After an embarque is done I want it to also go to its own window or section.» Se preguntó antes: varios camiones (no uno por consignación); tocar y mover, «pero a veces tienen que dividir UN pallet, entonces que cada box inside the truck sea editable a mano también»; los cerrados en una sección aparte dentro de Embarque.
- **Datos:** `p.tk` (camión, `uidS()`; sin tk = el primero) y `p.ly` (10 números: hieleras de la consignación en cada celda, índice fila×5+columna, columna 0 = cola). Sin `ly` en ninguna consignación del camión = acomodo automático (`tFill`, igual que el `truckPlan` de antes; la prueba lo compara con 300 combinaciones). Al intercambiar o escribir una celda, `tFix` fija el acomodo de todo ese camión.
- **Código:** `trucks`, `tName`, `truckPlan(tk)` (devuelve `cells`, `ly`, `dif`, `man`, `over`), `tIss` (avisos para pantalla y PDF), `truck(pl)`, `truckCard(tk)`, `bpCard`; eventos `data-ta` (`ed`, `fill`, `auto`), `data-tc` (celda), `data-tly` (hieleras a mano) y `data-tk` (Pasar a). `newShip` pone las nuevas en el Camión 1. `R.truck` del PDF pinta las celdas divididas en franjas.
- **Decisiones tomadas sin preguntar (revisar con el usuario):** «Pasar a» solo el Administrador; mover hieleras también el Encargado de piso (aunque hoy entra a Modo piso, que no tiene el camión). Los camiones se numeran por orden y se renumeran cuando uno se vacía. Una consignación cerrada sale del camión; si se reabre regresa a su camión.
- **Pruebas:** `camiones_t.py` nueva; suite completa 38 grupos.

## Ronda del 23/oct/2026 · v1.15.0: color de cada consignatario

- **Pedido:** «cada comprador tiene un color distinto; que se pueda cambiar el color del consignatario, en los ajustes de Administración». Resuelve la pregunta abierta 10 (color de tape).
- **Hecho:** tarjeta «Consignatarios» en Administración con un selector de color por consignatario (solo el Administrador). Los embarques abiertos de ese consignatario toman el color en Embarque, el plan del camión y los PDF; los nuevos nacen con él; los cerrados no cambian. `ST.CC`, registro `C/colores`, sin cambios en Supabase.
- **No se hizo:** color para proveedores (hoy no se pinta en ningún lado), editar nombres o datos de los consignatarios, quitar un color ya elegido.
- **Pruebas:** `colores_t.py` (nueva), 39 grupos.

## Ronda del 23/oct/2026 · v1.16.0: historial de cambios en Administración

- **Pedido:** «an admin panel where they can see who, when, and what value was changed… not taking up space on my database… short-term memory, to fix mistakes, or just a screen where I can see the history» (con `/ponytail ultra`).
- **Hecho:** tarjeta «Historial de cambios» en Administración (solo Administrador, solo con base compartida): últimos 200 cambios de 30 días con cuándo, quién, qué y el cambio campo por campo. Sin tabla nueva: reutiliza `app_records_hist`; migración `20261023_historial_corto.sql` (se borra solo a los 30 días, sin `D/disp`, función `cambios`).
- **No se hizo (a propósito):** botón para deshacer un cambio desde la pantalla; filtros por persona o por fecha; aviso en vivo. Con ver el valor anterior se corrige a mano; si hace falta, se agrega después.
- **Pruebas:** `historial_t.py` (nueva), 40 grupos.

## Ronda del 23/oct/2026 · v1.17.0: Temperatura en Modo piso

- **Pedido:** «add the temperature section en modo piso» (con `/ponytail ultra`).
- **Hecho:** botón «Temperatura» en el inicio de Modo piso con las lecturas de hoy; abre la pantalla de Temperatura de siempre dentro del Modo piso, igual que «Cerrar embarque» y «Conteo final». Sin cambios en datos ni en Supabase.
- **No se hizo (a propósito):** una pantalla nueva de botones grandes o teclado fijo solo para temperatura. La captura de siempre ya funciona con el Encargado de piso; si en el piso cuesta trabajo (casillas chicas, guantes), se hace después con lo que digan.
- **Pruebas:** `piso_t.py` (+7 verificaciones), 40 grupos.

## Ronda del 23/oct/2026 · v1.17.1: casillas grandes en Temperatura (Modo piso)

- **Pedido:** «si hazlas más grandes» (las casillas de «Nueva lectura» en Modo piso).
- **Hecho:** solo dentro de Modo piso, casillas y botones de 60 px, números de 1.4rem y casillas más anchas (`.pshell #main .tqn`; el `#main` hace falta para ganarle a la regla general `input:not(…)`). La vista completa no cambia.
- **No se hizo (a propósito):** teclado fijo como el de Empaque; se usa el teclado de la tablet.
- **Pruebas:** `piso_t.py` (+5 verificaciones).

## Ronda del 24/oct/2026 · v1.18.0: especie en cada entrada

- **Pedido:** «when I fill out an entradas I also need to have an input "especie" and for this to also be included in the final pdf. I want to be able to have different species in the tanks» (con `/ponytail ultra`). Respuestas del usuario: lista en Administración, especie en el PDF de Entrada y en la Hoja de empaque, kilos separados por especie.
- **Hecho:** Administración → Especies (como Proveedores); selector de especie en Entrada (vista completa y Modo piso); especie en tabla, lote y lotes del tanque; tablero de tanques y hoja de compradores por especie; columna en el PDF de Entrada; Formato 06 con la especie de los lotes empacados. Datos `ST.ES`, `R[].sp`, registros `E/<id>`, `D/disp.s`. Sin cambios en Supabase.
- **No se hizo (a propósito):** especie en las órdenes. Sin ella, lo pedido no se puede restar por especie: la pantalla de compradores lo dice («Orders not shipped yet are subtracted only from the sizes above, not by species»). Si se necesita disponible por especie, hay que agregar la especie a cada orden (pregunta 18 de `ROADMAP.md`). Tampoco tallas distintas por especie: todas usan las mismas 4.
- **Visto y no tocado:** en Modo piso con celular y texto «Muy grande», el botón «Más datos · Faltan N» se sale de la tarjeta; en 820 px, el ✕ de la fila también. Ya pasaba antes de esta ronda.
- **Pruebas:** `especies_t.py` (nueva), 41 grupos.

## 26/oct/2026 · v1.19.0 · Lo que faltaba del Excel de Martha
- Se probaron los dos Excel que usa la empresa contra la app (`claude/PRUEBA_EXCEL_REALES.md` en el proyecto). El usuario contestó las 7 preguntas: maquilas separadas (cambiar desde el logo, Panel general con todas), todas las salidas del Excel, despatada como talla, consignatarios y destinos editables, % del cliente y temperatura de arribo, precios. Pidió además tallas por maquila (rango y colores), el nombre de la maquila en lugar del logo y las hojas de Martha **en PDF para imprimir**, usando sus fórmulas como referencia.
- Se hizo todo en la v1.19.0 sin cambiar Supabase (los registros de otras maquilas llevan prefijo en su clave).
- `excel_reales_t.py` comprobó la app contra las fórmulas con los datos reales. Errores encontrados **en el Excel**: el balance 17–27 sep tiene 1,270.90 kg escritos a mano para WLREM270926 (su fórmula da 1,267.90), así que la diferencia a favor es 88.27 kg y no 85.27; la existencia de Abel del 24/oct suma `D82:D83` y `E82:E83` y deja fuera WLRCO211026 (58.75 y 169.5 kg); `LANGOSTA PARA CONGELAR!V17` tiene `#REF!`; la hoja de Luis Arce no suma los 8 kg de E25 ni la despatada recibida; el envío del 2/oct a HKG dice 17 kg en Jumbo (70 cajas = 1,120 kg).
- Las pruebas de la 1.18.0 tenían 2 grupos fallando antes de los cambios: `ordenes_t` (fecha fija vieja, corregida) y `fotos_t` (ver resultado de la corrida).
- El tape por envío se hizo y se quitó el mismo día: el usuario prefirió que el color sea solo el del consignatario.
- Después (mismo día): el usuario pidió precios solo para el Administrador (se cambiaron las reglas de Supabase con su permiso y se comprobó en la base real), mantener el logo de PROPESA en los PDF, y continuar con lotes en varios tanques y traslados entre tanques.

## 26/oct/2026 · v1.20.0 · Preguntas pendientes
- El usuario pidió las preguntas para seguir. Contestó: Luis Arce con la fórmula de PROPESA, los tres avisos (salida incompleta, fecha contra el código del lote, horas de madrugada), sin rango de temperatura por ahora, y especie en cada orden.
- Se hicieron los avisos (rojos, con «Corregir ›», «Está bien así» y «Volver a descontar del tanque») y la especie en la orden (empaque solo de esa especie; compradores por especie). Sin cambios en Supabase.
- Pruebas nuevas: `avisos_entrada_t.py`, `especie_orden_t.py`.

## 26/oct/2026 · v1.21.0 · Segunda tanda de preguntas
- El usuario pidió las preguntas para seguir. Contestó: cerrar con la hoja de empaque incompleta **solo pregunta** (como hoy); órdenes de fechas distintas en un embarque **sí, sin aviso**; lotes por envío **sí, en el envío y en el PDF**; paso a paso en Modo piso **para los dos** («Cerrar embarque» y «Conteo final»).
- Se hizo la tabla «Por lote» (pantalla, PDF y correo) y los dos paso a paso. El piso revisa el embarque pero solo el Administrador lo cierra (no se cambiaron los permisos).
- Visto y corregido: el estilo de la pantalla de compradores (`.cli`) pintaba un recuadro azul detrás del nombre del cliente y del código del lote en las tarjetas grandes de Modo piso.
- Prueba nueva: `piso_pasos_t.py`.

## 26/oct/2026 · v1.22.0 · PDF a color por talla
- Pedido: color y gramaje de cada talla en los PDF, según cada maquila, y que la tabla vaya del color de cada talla.
- Hecho: leyenda de tallas arriba de los 8 PDF con tallas; columnas de talla y categoría con el encabezado del color y teñidas; renglones de talla en Órdenes y celdas de categoría a color. Se probó con PROPESA y con Abel (Chica café «26-32 piezas»).
- Prueba nueva: `pdf_tallas_t.py`.

## 26/oct/2026 · v1.23.0 · Maquila en grande en los PDF
- Pedido: el nombre de la maquila en grande y fácil de distinguir. Hecho: banda azul marino con el nombre debajo del logo de PROPESA en cada PDF, y etiqueta «MAQUILA X» en las demás páginas. También se pintaron las tallas del Formato 06.

## 27/oct/2026 · v1.24.0 · Logotipo de maquila, vivas al llegar en Revisión, qué falta por empacar, juntar/separar y colores
- Pedidos: (1) un logotipo por maquila («maquila Abel») para reconocerla al cambiar; (2) «Langostas vivas al llegar al destino» aparte en Revisión, no en Embarque; (3) después de hacer una orden cuesta regresar a ver qué falta por empacar; (4) juntar y separar embarques se sentía como picar botones al azar; (5) **crítico:** los colores de las consignaciones no coincidían con los de Administración.
- Causa de (5): sin color elegido, `newShip` daba un color por turno (`XC[ST.P.length]`) y Administración enseñaba `XC[índice del consignatario]`; además los cerrados se quedaban con el color viejo y un color que llegaba de otro equipo no repintaba. Ahora `pCol(p)` toma el color del consignatario al dibujar (`consColor`).
- (4): antes había «Unir a otro embarque» (selector) y «Separar en su propio embarque» en la orden, y «Separar» y «Agregar otra orden» en el embarque; todo pasaba al tocar. Ahora solo en el embarque, con Ahora → Así queda, confirmación y Deshacer.
- También: el campo de temperatura de arribo usaba `data-ta`, el mismo atributo que los botones del camión, y al tocarlo volvía a dibujar la pantalla. Ahora es `data-tar`.
- Prueba nueva: `v124_t.py`.


## v1.25.0 · 27–28/oct/2026 · Prueba con los Excel por la pantalla y pedidos del usuario
- Se capturaron los Excel de Martha **por la pantalla** de la v1.24.0 (Playwright como usuaria): 77 recepciones, 54 envíos (3,728 hieleras), 62 salidas, 15 precios, % cliente y arribo. Cuadró lo recibido de las 4 maquilas, los envíos y las salidas. Fallas: salidas con fecha de hoy (Balance −6.41 en vez de 88.27 a favor), vivas al llegar solo 30, 29 salidas incompletas por reclasificación de tallas, código WLRCOO51026 sin aviso, cajas ÷16 en Abel. Todas atendidas.
- Pedidos: orden con varias maquilas, tanques juntos en el Panel general, kg por talla en el otro tanque, camión compartido y «Camión nuevo» que no hacía nada.
- 28/oct: despatada = merma en Mortalidad final; rangos de temperatura del almacenamiento con aviso arriba de 50 °F. Las 60 temperaturas de tanque del Excel (55.6–63.9 °F) caían todas en «Estrés»; el 29/oct el usuario pidió rangos internos sacados del Excel (agua y producto) y confirmó que el conteo final es de langostas enteras.

## v1.26.0 · 29/oct/2026 · Camiones en pestañas y notificaciones
- Pedido 1: «when I add a second camion it adds it to the same PDF… it should be like a different page I can switch back and forth with tabs like a chrome window tab». Hecho: con 2+ camiones, una pestaña por camión (`TTAB`, `tTab()`), con su PDF (`pdfEmbarques(tk)`) y sus consignaciones abiertas. «Camión nuevo» abre su pestaña. Con un camión no cambia nada (pantalla ni PDF).
- Pedido 2: «a notifications badge… with all the missing inputs and recent completed and recent created… click each one and it sends you where its needed». Hecho: campana con contador (`ntBtn`, `ntFalta`, `ntRecent`). Reusa los avisos que la app ya tenía (`lotWarn`, `shipIssues`, `pendLines`); no agrega nada a `ST` ni a la base. Lo visto vive en `localStorage` (`propesa-nt-<id>`).
- No se hizo (se puede pedir): botón «Descartar» en lo que falta (se quita al resolverlo, regla de avisos rojos), una pestaña «+» para un camión vacío (un camión existe mientras lleve un embarque abierto), notificaciones de otras maquilas, «lote cerrado» y «orden completa» en recientes (no guardan la hora en que pasó).
- Prueba nueva: `v126_t.py`.

## v1.27.0 · 29/oct/2026 · Lo más viejo primero, días por proveedor, orden variada y 35 por hielera
- Notas de la junta: FIFO al empacar; decidir tallas de la orden automáticamente o fijas; proveedores con días distintos en tanque; máximo 35 langostas por hielera; agregar consignatarios; un dashboard para todas; tallas distintas por cooperativa; no mezclar mortalidades; editar colores y tallas por maquila.
- Respuestas del usuario: cooperativa = maquila; lo más viejo «sugerido y ya elegido» (no obligado); orden variada = «primero lo más viejo»; lote que pasa sus días = aviso y sale primero.
- Ya existían (no se tocaron): consignatarios (Administración), Panel general, tallas y colores por maquila, Mortalidad final por maquila.
- Hecho: `fifo()`, `lotDue()`, `lotOld()`, `lotTag()`; `ordLots` ordenado; `lot1` elige el primero con kilos; `pv.dm`; `zAuto()` + botón `data-oa="za:ol|le"`; `PZMAX = 35`.
- Prueba nueva: `v127_t.py`.
- En Modo piso se sigue preguntando el lote cuando hay varios (pantalla de una tarea a la vez; varias pruebas de piso dependen de ella): el más viejo sale primero con «usar primero». En la vista completa ya queda elegido.
- El teclado de la app deja escribir más de 35; el aviso sale al guardar (bloquear al teclear rompía «máximo 4 números» y no aportaba).

---

## Ronda · 29/oct/2026 · v1.27.1 · Hieleras por talla visual

- **Pedido:** el usuario mandó captura de «Hieleras por talla de XINBANG» (tabla Pedidas/Empacadas) y pidió que sea más colorida y que diga qué falta empacar.
- **Hecho:** `zTable` ahora arma un aviso (`.zsum`, estados `z-pend` / `z-ok` / `z-bad`) con fichas de lo que falta (`.zneed`) y barra por talla (`.zseg`), y una tarjeta por talla (`.zrow` con `.zcells` o `.zbar` si pasa de 24). Colores de `SZC`/`ZFG` por maquila; `--ze` da borde gris a las tallas muy claras (Chica blanca). Se quitaron los estilos viejos `.zt td` y `.zr0–3`.
- **Pruebas:** `v1271_t.py` nueva; `ordenes_t.py` sigue pasando (`.zt` y «De más»).

---

## Ronda · 29/oct/2026 · v1.28.0 · Hieleras grises extra

- **Pedido:** «remove input in the keypad for gris hieleras; it should have somewhere else to add hieleras grises but extra» (con `/ponytail ultra`). Se le preguntó y decidió: las grises extra **van con el cliente** (packing list, peso, salida del tanque) y el cambio aplica **también en Modo piso**.
- **Hecho (sin cambiar `ST`):** la gris se reconoce por su categoría (`gxK()` = clave de la talla `desp`). `ordPk` = hieleras que cuentan para lo pedido (sin grises), `ordGx` = grises extra; todos los «van N de M» usan `ordPk`. `RCPK()` = categorías del teclado sin la gris. `gxCard`/`gxDo` = el lugar aparte (vista completa y piso). `shipC`/`syncShipIdx` suman las grises a hieleras, tallas y peso del embarque. `peSlots` y `lnPz` no las cuentan.
- **Ojo:** las grises empacadas antes ahora son extra. La numeración de hieleras sigue siendo la del packing list (una gris toma su número).
- **Pruebas:** `v128_t.py` nueva.

## Ronda · 1/nov/2026 · v1.29.0 · Pruebas del usuario: orden nueva, hoja de empaque, teclado y camión

- **Pedido** (con `/ponytail ultra`): hora en 12 h; placas en mayúsculas; tanques de origen para elegir; que la hoja «se quite de la cara» al terminar; el aviso de arriba se corta; llenar hieleras solo con teclado (número → letra del color → Enter); conteo de piezas; mover hieleras dentro del camión; difícil encontrar cómo editar la orden y cambiar el consignatario después de empacar; bug: «Crear orden» y ya no se puede capturar nada.
- **Bug de la orden:** `OA.ed` (línea en «Editar») se quedaba de otra orden (y se guarda con la sesión), y `orden()` solo enseñaba el formulario con `OA.ed==null`. Arreglo: `go()` limpia `OA`/`LED` al cambiar de pantalla u orden, y `orden()` ignora un `OA.ed` que no es de esa orden.
- **Aviso:** `--pkmt` (debajo de la barra) solo se medía con `#pkb`; en Modo piso valía 80 px fijos y la barra mide 130 px en celular. `toast()` la mide siempre; `z-index` 57.
- **Teclado:** `kpLet()` (letra → categoría, de `RCPK()` y `rcN`), `kpPick(q)` (elige sin guardar; `KPT.pk`), y Enter = `kpCatPress(kpCat())`. Escucha en captura para ganar al Enter de cada casilla. La letra del botón va en `data-kl` + `::after`, solo con `(hover:hover) and (pointer:fine)`.
- **Hoja:** `h12`/`h24`, `F6O` (orden con la hoja abierta otra vez; `'in'+id` = animación de entrada una vez), `f6up` (mayúsculas), botones `data-f6="to:…"` (guardan al tocar; `to` ya no se lee de una casilla; lo propuesto se guarda como antes).
- **Camión:** `tTruckEd()` reemplaza el dibujo con «Mover hieleras»; `.tsel` sale dentro.
- **Consignatario:** `lnForm` en «Editar» trae `le_cons`; al guardar, `shipFor` del nuevo, `b.d` de las hieleras de la línea (`lkey`) y `syncShip` del viejo (se quita si queda vacío), igual que `moveGroup`. Atajo `data-edl="orden.línea"`.
- **Sin cambios en `ST`** ni en Supabase.
- **Ojo:** el zip que subió el usuario es la 1.28.0; la 1.28.1 (aviso falso de memoria llena) no venía en él.
- **Pruebas:** `v129_t.py` nueva; `hoja_t.py` actualizada.
- **1/nov (tarde):** se volvió a meter el arreglo de la **1.28.1** (no venía en el zip): `idb()` suelta la conexión al cerrarse (`onclose`/`onversionchange`) e `idbTx()` abre otra y reintenta una vez si la transacción falla por conexión cerrada (`idbGet`/`idbPut`). Prueba en `v129_t.py`.

## Ronda · 1/nov/2026 · v1.30.0 · Cuenta de solo inventario (etapa 1 del plan)

- **Pedido:** «sí, por favor arreglar eso» (Consulta veía proveedores, consignatarios, informes y fotos). Decisiones del 1/nov: Consulta y Cliente = una sola cuenta, en español, con maquilas asignadas por el Administrador, sumadas sin nombre, sin nada sensible.
- **App:** `inv()` (cliente o consulta) manda a `cliView()`, ahora en español y con `dispMerge()` (suma por talla nombre+rango). `D/disp` se escribe por maquila (`q<id>:D/disp`, `encodeST`/`encodeAll`); `DISPK` las reconoce en `flush`, `syncStage` y `dispNow` (`DSH`). Perfiles con `mq` (`umq`); el Administrador las guarda con `PATCH /rest/v1/profiles` después de la función `usuarios` (la función no cambió). Local: `dispLocal()` con `withST`. `go()` ya no falla sin `main`.
- **Base:** `20261101_solo_inventario.sql` (`profiles.mq`, `my_mqs()`, reglas «ver» de registros y perfiles, fotos y reportes solo admin/piso, historial y `cambios()` sin ninguna hoja `D/disp`). Ensayo en `propesa_bc` dentro de una transacción deshecha con un error a propósito: Consulta 279 → 1 registro, 4 → 1 perfil, 0 fotos; piso y admin 279. **Al aplicarla, la confirmación se canceló sola; no se aplicó.** Es compatible con la versión publicada (la cuenta queda como Cliente de PROPESA).
- **Pruebas:** `v130_t.py`; `supabase_falso.py` (`INV`, `ve_hoja`, `PATCH` de perfiles).
- **Seguridad al publicar:** si la app nueva llega antes que la actualización de la base, `loadProfiles` vuelve a pedir los perfiles sin `mq` (`NO_MQ`) y nadie se queda fuera; al guardar una cuenta de solo inventario avisa que faltan sus maquilas. Prueba en `v130_t.py` (`/__sin_mq`).
- **Aplicada (1/nov, 19:10):** el usuario pidió «vuelve a intentarlo» y aprobó. Verificado entrando como cada cuenta (transacción deshecha): Consulta → `cliente` `{1}`, 1 registro (`D/disp`), 1 perfil, 0 fotos, `pull` 1 fila; piso y admin 279. Supabase avisa de `my_mqs()` como de `my_role()` (devuelve solo lo de quien llama).

## Ronda · 3/nov/2026 · v1.32.0 · Acceso nuevo: vista previa de la app y formulario de lado

- **Pedido:** acceso como el de otra plataforma (captura): marca con vista previa de la app a un lado, formulario al otro. Correcciones en la misma ronda: tanques no tan llenos, canastas como las reales, filtros y todo como en la plataforma, el lado blanco en azul, sin «Plataforma marítima», botón «Iniciar sesión» en vez de desplazarse y el formulario saliendo de lado.
- **Código:** `authShell(inner)` (lo usan `loginView` y `setupView`), `mockView()` (dibujo de Panel general, en em sobre el ancho del panel con `container-type`), `mkScene()` (llama `t3Inner` con datos de muestra `MKT` guardando y regresando `T3`), `mkMount()` (cámara fija con `t3Fit`, encuadra solo lo que se ve; letreros con la misma proyección que `t3Proj`), `pwBox` + acción `pwv` (ojo), `AUO` + `auSet(abierto, mover foco)` (cajón; acciones `auo`/`auc`, Escape, `focusin` dentro de `.aup` lo abre; `render0` lo cierra al entrar). CSS `.au*` y `.mk*`; `.mkp` redefine los tokens claros para que la planta se vea igual en tema oscuro.
- **Pruebas:** `acceso_t.py`.

## Ronda · 3/nov/2026 · v1.31.4 · La plataforma pasa a app.propesa.org

- **Pedido:** «el sitio vive en propesa.org y al darle Iniciar sesión manda a app.propesa.org».
- **Cambio:** `og:url`, `og:image`, `og:image:secure_url` y `twitter:image` → `https://app.propesa.org/`. `vista_previa_t` lo vigila. Nada más: la CSP usa `'self'`, el service worker y el manifiesto usan rutas relativas, `/api/despierta` va con el proyecto de Vercel y la app solo usa usuario y contraseña de Supabase (sin enlaces por correo), así que la «Site URL» de Supabase no afecta el inicio de sesión.
- **Ojo al mover el dominio:** cada dirección guarda aparte la sesión y lo que no se haya subido; antes del cambio, cada tablet debe decir «Todo lo de este equipo ya está arriba». Pasos en `claude/SITIO_PUBLICAR.md` del proyecto.

## Ronda · 3/nov/2026 · v1.31.3 · Lote elegido: se guardan los demás y la canasta cambia de color

- **Pedido:** «si selecciono un lote, que se guarden los demás… y que toda la caja también se cambie de color».
- **Cambio:** en `t3Inner`, con `T3.pick` (`pkk` = maquila:lote) las cajas cuyo lugar no tiene ninguna capa de ese lote no se dibujan, y sus letreros de maquila y lote tampoco. `.t3c.t3hl` pinta la tapa (y los lados, si hay capas) de azul #16A6D1 con contorno navy. Botón «Ver todas las canastas» (`data-t3a=unpick`) en la tarjeta.

## Ronda · 3/nov/2026 · v1.31.2 · Letreros de las cortinas en la pared

- **Pedido:** «que no sean anuncios flotantes; ponlo en la pared y que no se mueva».
- **Cambio:** los dos `t3BB` de las cortinas pasan a ser caras fijas `.t3dl` dentro del grupo de su pared (`data-w=n` y `data-w=w`), 8 px delante de la pared, a la izquierda de la cortina; mirando hacia adentro de la planta (`rotateX(-90deg)`, y la del oeste con `rotateZ(-90deg)`).

## Ronda · 3/nov/2026 · v1.31.1 · 3D primero en Panel general

- **Pedido:** «en el panel general el tanque 3D sea lo primero que se muestre».
- **Cambio:** `general()` llama `t3View(true)` justo después del título; `tanquesGen()` ya no lo lleva (solo el tablero plano y su detalle).
- **Pruebas:** `tanques3d_t.py` (el 3D arriba de totales y tablas); `inicio_t.py` (versión).

## Ronda · 2/nov/2026 · v1.31.0 · Tanques en 3D

- **Pedido:** tablero de tanques en 3D como el piso real, con las canastas adentro (listón del color de la talla de su maquila), días en tanque, filtros arriba de los tanques, cámara que se acerca al tocar un tanque y que se pueda girar y mover. En Entrada y Panel general.
- **Cómo se decidió:** plan y prototipo aparte con datos de ejemplo (https://claude.ai/artifact/TaH3nbXDFRR9XX1cVzKnug), con fotos de la planta. El usuario corrigió: color solo por talla (no por maquila), canastas con listón, filtros de T1–T4 al este, T6 sin filtro, una puerta en cada lado del área de recepción. Probado en su Android: se cortaba al girar y los filtros fallaban → piezas sin cruces, menos caras, recorte firme y profundidad que crece con el acercamiento.
- **Código:** `T3P` (planta fija), `T3` (cámara y estado), `t3Data` (por tanque: maquila, lote, gramos por talla, kg por caja, días, `lotDue`, tallas y colores de su maquila), `t3Crates`, `t3Inner` (escena), `t3View` (barra, avisos, escena, controles, tarjeta de canasta), `t3Fit`/`t3Frame`/`t3Go` (encuadre y animación), `t3Apply` (transformación, paredes que estorban, letreros con `t3Proj`), `t3Mount` (después de cada render; reusa la escena guardada en `T3.node` si `T3.html` no cambió). Tocar el agua: `data-t3t` → `TQSEL` + `T3.zoom`. Canasta: `data-t3c`. Botones: `data-t3a`.
- **Pendiente del plan:** Panel general para el Encargado de piso y el 3D en la pantalla de Solo inventario (con lo pedido restado del lote más viejo, `D/disp.t`). Capacidad de canastas por tanque.
- **Pruebas:** `tanques3d_t.py` (56 verificaciones); `rendimiento_t.py` con límite para el 3D.

## Ronda · 2/nov/2026 · v1.30.1 · Corregir con el teclado, vista previa de hojas y paquete por orden

- **Pedido:** «si edito hieleras ya llenas, la v + Enter solo selecciona Verde y no guarda»; «en Hojas para imprimir que muestre un preview de cada una»; «descargar el paquete completo de cada orden».
- **Bug:** el Enter de captura ignoraba la hielera en corrección de la vista completa (`pke`) y caía al Enter viejo, que guardaba `PKD.ew` sin el color elegido. Ahora `kpPick` pone `PKD.ew.k` y Enter llama `kpCatPress` también en `ed`.
- **Vista previa:** `PDFSVG` hace que cada primitiva de `PdfRep` (T, RECT, BOX, LN, RRECT, POLY, logo) dibuje también la página 1 en SVG; `pdfPrev(k,arg)`, `hjPrevFill()` (una por una, después de dibujar), caché `HJV` por datos, `HJX` = la agrandada.
- **Paquete:** `zipMake()` (zip sin comprimir, CRC32, sin librerías) y `paqOrden(id)`; `paqCard()` con `histList('hpaq')`.
- **Pruebas:** `v1301_t.py`.

## Ronda · 5/nov/2026 · v1.32.1 · Acceso: un clic menos, deslizamiento visible, menos azul marino

- **Pedido:** desde propesa.org había que picar «Iniciar sesión» (sitio) → «Iniciar sesión» (app) → Entrar; el cajón no parecía animarse; «demasiado azul marino, me deja empalagado». Se le mostraron tres opciones (cajón blanco, cajón azul océano, todo claro) y eligió **A · cajón blanco**.
- **Hecho:** `#entrar` (`AUH` en `authShell`, se limpia con `history.replaceState`); transición del cajón 0.55 s con curva pareja, marca recorrida 20 px en ≥900 px, contenido con retraso; fundido con «reducir movimiento» (sin `visibility:hidden`, para que el administrador de contraseñas siga pudiendo enfocar los campos); cajón blanco con `color-scheme:light`.
- **Por qué no se veía la animación:** la curva `cubic-bezier(.2,.8,.2,1)` en 0.32 s recorría ~90 % del cajón en el primer cuadro.
- **Pruebas:** `acceso_t.py` ampliada. Sitio: enlaces a `/#entrar`.


## 5/nov/2026 · v1.33.0 · La app como herramienta de formatos + iPad

**Pedido:** lista con capturas del iPad (teléfono del sitio, tallas como teléfono, instalar en iOS, hieleras completadas que no se dejaban corregir, teclado trabado, teclado que tapa las hieleras en iPad, editar/borrar órdenes y entradas, orden bloqueada, pantalla que no lleva a donde se tocó, peso bruto en el packing list) y después: «que la app sea una herramienta para llenar los formatos que ya existen, no un programa que me obliga a empezar por la entrada; se usa en diferentes niveles».
**Preguntas y respuestas:** inicio con tarjetas de formatos (sí) · menú sin números y avisos suaves (sí) · formatos por rol (sí) · todo en una versión (sí).
**Hecho:** ver `CHANGELOG.md` 1.33.0. Datos y Supabase sin cambios.
**Causas encontradas:** en iPad horizontal con menú el ancho del teclado (≈800 px) no llegaba al corte de 56rem y el teclado iba abajo, pegado, tapando las hieleras; el teclado cerrado con ✕ se recordaba y al corregir una hielera el iPad no abría su teclado; Safari de iPad no da «click» en un toque un poco largo y sin un `touchstart` no pinta `:active`.
**Pendiente / no hecho:** registrar muertas/congelación sigue dentro del lote (no es tarjeta de Formatos); falta probar en un iPad real.

## 5/nov/2026 · v1.34.0 · Pantallas limpias («demasiados campos, no se sabe por dónde empezar»)

**Pedido:** «usa /impeccable distill para despejar las secciones; hay demasiados campos y el usuario no sabe por dónde empezar. Necesitamos que la app sea más intuitiva porque está difícil encontrar las cosas».
**Revisión:** en casi todas las secciones lo que se viene a hacer quedaba debajo de un recuadro azul con explicación larga y de una tarjeta «Archivo de este paso» con otro botón azul. En Entrada, «+ Nueva entrada» estaba casi dos pantallas abajo (después de la planta 3D, el tablero y el detalle del tanque). En el lote había cuatro formularios abiertos a la vez. La orden repetía tres tablas de peso bruto. El menú tenía tres entradas que parecían inicio (Formatos, Panel, Panel general).
**Preguntas y respuestas:** encabezado corto, formularios plegados, menú más corto, menos tablas repetidas (todo sí) · Entrada: botón arriba y 3D plegado (sí) · juntar los inicios (sí).
**Hecho:** ver `CHANGELOG.md` 1.34.0. Datos, Supabase y Modo piso sin cambios.

## 5/nov/2026 · v1.35.0 · Detalles ordenados (/impeccable layout)

**Pedido:** «run /impeccable layout; quiero despejar las secciones, hay demasiados campos y el usuario no sabe por dónde empezar. Necesitamos que la app sea más intuitiva porque está difícil encontrar las cosas».
**Revisión (iPad 1180 px):** las listas ya estaban limpias desde la 1.34.0. Lo saturado eran los detalles: la orden medía ~3 pantallas (hoja de empaque de 12 campos abierta, PDF a media pantalla, «Eliminar orden» dos veces); el embarque empezaba con el formulario de indicaciones antes de lo que se corrige; Administración eran 9 secciones seguidas (~4 pantallas); en el lote el conteo final quedaba debajo de la temperatura.
**Pregunta y respuesta:** ¿qué pantallas reorganizar? → Orden, Embarque, Administración y Lote (todas).
**Hecho:** ver `CHANGELOG.md` 1.35.0. Datos, Supabase y Modo piso sin cambios.
**Ideas no hechas:** la tarjeta «Lo que falta por empacar» se queda aunque todo esté empacado (la pidió el usuario en la v1.24.0); la tabla de Entrada sigue deslizándose de lado en celular.

## 5/nov/2026 · v1.36.0 · Textos de los formularios (/impeccable clarify)

**Pedido:** «run /impeccable:impeccable clarify in all the forms on my platform to see what we can improve».
**Revisión:** se abrió cada formulario con los datos de prueba y se mandó vacío. Los mensajes en sí ya eran buenos; lo que fallaba era dónde salían (en Entrada, debajo del botón y fuera de la pantalla del iPad; en la Orden, en un aviso de 4 s; en el Lote, repetidos bajo «Guardar precio»), una talla con hasta cuatro nombres (0-650 / 491-610, Chica, 491-610, Rojo), opciones peligrosas ya elegidas (Salida a embarque, Administrador, p. m.) y ejemplos que parecían datos. Informe: `claude/CLARIFY_FORMULARIOS_v1.35.0.md` en el proyecto.
**Pregunta y respuesta:** ¿qué grupos aplicar? → los cuatro (avisos de error, un nombre por talla y tanque, opciones elegidas, detalles de texto).
**Hecho:** ver `CHANGELOG.md` 1.36.0. Datos, Supabase y reglas sin cambios.
**Ideas no hechas:** el tablero de tanques sigue nombrando las tallas solo por rango en su leyenda; los mensajes de los catálogos de Administración siguen debajo del botón cuando el error no es de un campo.

## 5/nov/2026 · v1.37.0 · iPad mini viejo (/impeccable adapt)

**Pedido:** «adapt: se va a usar sobre todo en un iPad mini viejo; optimiza la plataforma para que corra ahí».
**Pregunta y respuesta:** ¿qué iPad mini es? → no sabe; «hazlo para el más viejo posible» → desde iOS 12 (iPad mini 2/3).
**Revisión:** con herramientas que comparan el código contra lo que conoce Safari 12: un `??` (19 en total) bastaba para que Safari no pudiera leer el programa (app en blanco en iOS 12–13); 47 colores con `color-mix()` (iOS 16.2+), 8 bloques `@container` del Modo piso (iOS 16+), 169 reglas con `gap` en flex (iOS 14.1+), `:has`, `:is`, `:focus-visible`, `clamp()`, `inset`, sin Pointer Events (iOS 13+) para el teclado de piso y el 3D, descargas con «download» (iOS 13+), `Blob.text` y `dateStyle`.
**Hecho:** ver `CHANGELOG.md` 1.37.0. Se arregló el código (sin `??`, colores fijos antes de cada `color-mix`, `saveBlob`) y se agregó la capa `CPX`, que solo actúa en un navegador viejo. Comparado pixel a pixel contra la versión moderna en una simulación de Safari 12 (768×1024 y 1024×768, tema claro y oscuro, Modo piso y teclado): iguales. En equipo viejo, sin desenfoque y la planta 3D empieza apagada.
**Pendiente:** probar en el iPad mini de verdad (la simulación corre en Chromium, no en Safari 12). Si es iOS 9 (iPad mini 1), no corre.

## 7/nov/2026 · v1.38.3 · Acceso gris en el celular

**Pedido:** «La app.propesa.org está rota en móvil» (captura de un Android: debajo del título todo gris, solo la planta 3D, hasta mover la pantalla).

**Hecho:** ver `CHANGELOG.md` 1.38.3. La vista previa del acceso usaba ~300 capas de CSS 3D; en un celular con poca memoria de video Chrome dejaba sin pintar el resto. Ahora la planta del acceso es una imagen (`acceso-planta.png`) y las etiquetas siguen en texto.

## 6/nov/2026 · v1.38.2 · Pendientes de la 1.38.1

**Pedido:** «arregla esto: el espacio reportes sigue existiendo, dos etiquetas de la planta 3D se tapan, fotos_t falla en la corrida completa; y también quita las etiquetas de los tanques vacíos».
**Hecho:** ver `CHANGELOG.md` 1.38.2. El espacio «reportes» ya estaba borrado desde el panel cuando se revisó (no se tocó la base en esta ronda). Las pruebas que fallaban solo dentro de la corrida completa eran de la prueba, no de la app: `fotos_t` (lo más probable: ruta quitada con `unroute()` mientras había una petición esperando; no se pudo repetir a propósito) y `sincronizacion_t` (dependía del orden de los lotes).

## 6/nov/2026 · v1.38.1 · Auditoría Ponytail (base real, `usuarios`, pantallas) y sus arreglos

**Pedido:** «revisar la base real de Supabase y la función de usuarios, y a fondo Empaque, el teclado de Modo piso, la planta 3D, los PDF y el diseño, con /ponytail-review»; después «arregla 1-8».
**Revisión:** base real sana (reglas = migraciones del repositorio, `usuarios` publicada = archivo, sin errores en 24 h). Informe en el proyecto: `claude/AUDITORIA_PONYTAIL_v1.38.0.md`.
**Hecho:** ver `CHANGELOG.md` 1.38.1. En Supabase se aplicó `20261106_quitar_reportes.sql` (reglas de «reportes» fuera).
**Pendiente:** borrar a mano el espacio «reportes» (vacío) en el panel. En la vista general de la planta 3D, la etiqueta «T5 · Vacío» todavía queda en parte debajo de la de T6 con la cámara inicial.

## 6/nov/2026 · v1.38.0 · Auditoría Ponytail (sitio + plataforma) y sus arreglos

**Pedido:** «/ponytail-audit para el sitio y la plataforma juntos», y después «fix 1 through 7».
**Revisión:** 70 grupos de pruebas TODO BIEN; cada hallazgo reproducido con el Supabase de mentira y dos navegadores (informe en el proyecto: `claude/AUDITORIA_PONYTAIL_v1.37.0.md`). Plataforma: #1 tablet sin recargar borraba campos nuevos; #2 la misma hoja en dos equipos sumaba los kilos; #3 al entrar Piso se borraba lo pendiente del Administrador; #5 `rendimiento_t.py` fallaba sin que nadie lo viera. Sitio: #4 globo vacío al perder el 3D, #6 código sin uso, #7 dibujo continuo con «Reducir movimiento».
**Hecho:** ver `CHANGELOG.md` 1.38.0. Sitio: se recupera la foto fija si el teléfono quita el 3D, textura de 2048×1024 (284 KB, antes 734 KB), solo dibuja cuando algo cambia con «Reducir movimiento», 8 líneas sin uso borradas. Datos, Supabase y reglas sin cambios.
**Pendiente:** los lotes de antes de la v1.38.0 capturados dos veces no se pueden detectar (tenían el mismo id de contador).

---

## Ronda 7/nov/2026 · v1.39.0 «Actualización Ley de Hick»

- **Pedido:** lista de 13 puntos (texto más chico, Formatos con color, logo → inicio, Panel general con los números arriba, «‹ Atrás» tipo iOS, lote sin entrada que se bloqueaba, otro tanque plegado, corregir el color de 30 hieleras a la vez, datos oficiales en los PDF, Formatos debajo de Panel, el botón del 3D que se perdía, «Centro de operaciones», revisión Hick de toda la app). Con /ponytail full; plan escrito en el proyecto (`claude/PLAN_LEY_DE_HICK_v1.39.0.md`) y aprobado antes de probar.
- **A media ronda:** sin avisos en el Centro («por eso tenemos el ícono arriba»); formatos en una franja delgada debajo de los 4 cuadros y luego el 3D (después pidió quitarla del todo: «centro de mando, no otro menú»); menú navy más angosto en iPad; aplicar las 5 reglas de la Ley de Fitts (video de Instagram).
- **Resultado:** ver CHANGELOG 1.39.0. Sin cambios de datos ni de Supabase.
- **Pruebas:** /ponytail ultra sobre `pruebas/`: no había pruebas huérfanas ni de funciones que ya no existen (las 73 se corrían); lo que costaba era el tiempo y el mantenimiento: corrida en paralelo, lista automática, corridas por nombre, versión leída del CHANGELOG. Los archivos `vNNN_t` se quedan: prueban funciones vigentes y juntarlos no ahorra tiempo.

---

## Ronda 7/nov/2026 · v1.40.0 «Eliminar en Catálogos, sin Maquilas»

- **Pedido:** «en admin settings debería de poder eliminar proveedores y también las especies y las demás cosas también se pueden borrar… no vamos a poder agregar maquilas, eso va a estar fuera del programa; no agregar ni quitar maquilas» (captura de Proveedores con NEWPROV y provenew2 de prueba).
- **Plan y respuestas:** lo usado no se borra («todo lo demás sigue igual»); tallas y consignatarios «borrar solo si nunca se usó»; Maquilas: «quítame toda esa pestaña».
- **Resultado:** ver CHANGELOG 1.40.0. Sin cambios de esquema ni de reglas de Supabase; cómo dar de alta una maquila a mano en `SUPABASE.md` §10.
- **Pruebas:** nueva `catalogos_t.py` (97 verificaciones); actualizadas `maquilas_t`, `v124_t`, `v135_t`.

## Ronda v1.41.0 · 7/nov/2026 · «3D ligero en celular y app instalable»

- **Pedido:** «este tanque 3D está roto en escritorio; prueba todo en celular y iPad Safari; quiero poder descargar la app… es la 3ª vez que pido que la plataforma sirva en el celular. El tanque 3D es muy grande para dibujarse: cuando está abierto rompe todo lo demás. Hazlo más simple, no necesito tanto detalle en cada caja.» Capturas: escritorio con la planta gigante y corrida; celular con la página en blanco arriba y la planta pegada abajo.
- **Causa:** la planta eran cientos de capas de CSS 3D (`preserve-3d`). En celulares la tarjeta gráfica se quedaba sin memoria (Chrome deja en blanco o gris el resto de la página) y la perspectiva del navegador no coincidía con la de los letreros (CSS no escala la profundidad), por eso salía corrida o gigante.
- **Resultado:** ver CHANGELOG 1.41.0. La planta es un solo lienzo; «Instalar app» a la vista en el menú y en el acceso.
- **Pruebas:** nueva `v141_t.py`; `tanques3d_t`, `v1381_t` y `rendimiento_t` cuentan las canastas en el modelo y tocan con el dedo en su lugar. También se probó en **WebKit** (el motor de Safari, WebKitGTK) a 390, 768 y 1280 px: dibuja, toca tanque y canasta, sin errores.
- **Sitio (propesa.org), misma ronda:** se quitaron el avión grande, la lancha con la langosta, el garabato de langosta y los barquitos/langosta pintados en el globo; solo queda el avioncito de la ruta Ensenada → China continental. Los nombres ya no «brincan»: están quietos desde el inicio y toda la capa entra con un desvanecido suave.

## Ronda v1.42.0 · 8/nov/2026 · «Recepción por tinas»
- **Pedido:** renombrar Entrada → Recepción; tinas numeradas (30 por tanque) llenadas con su peso exacto y su talla como las hieleras; muerta, débil, rechazo y despatada aparte («quítala del keypad»); temperaturas de un número; calendario como Logixx (librería existente); teclado de números; PDF como el Formato 02; diccionario propio. Además en el sitio: nombre completo en la vista previa de Google y en una línea, tallas que no se vuelven teléfono, mapa satelital, globo que se gira y solo correo de contacto.
- **Plan:** `PLAN_RECEPCION_TINAS_v1.42.0.md` en el proyecto; aprobado con las respuestas del usuario (tina = un lote y una talla; 30 por tanque; kg exactos; inventario desde 0).
- **Resultado:** ver CHANGELOG 1.42.0. Pruebas pasadas a la recepción por tinas (`pruebas/recep.py`), `tinas_t.py` nueva.

## Ronda v1.42.1 – v1.43.0 · 9/nov/2026 · «Sin lo viejo»
- **Pedidos:** quitar del 3D las tinas vacías (1.42.1); revisar el repositorio y quitar lo viejo; crear el `.vercelignore`; ver los PDF de recepción; que cada tanque diga solo sus tinas; el PDF con solo las tinas usadas, que se lea fácil y no gaste papel.
- **Antes de borrar:** consulta de solo lectura a la base: 0 lotes, 0 hieleras y 0 movimientos vivos; quedaban 6 registros `TQ/…` de lotes ya borrados (la app ya no los lee).
- **PDF de recepción:** se probaron una cuadrícula como el papel y una rejilla con líneas gruesas; el usuario eligió las tarjetas por tanque.
- **Resultado:** ver CHANGELOG 1.43.0.


## 1.45.2 · 13/nov/2026
Solo inventario con el 3D en su pantalla (`D/disp.t`), pendientes cerrados (lote vencido con prueba, campana con lotes sin cerrar) y logo en la vista previa de los PDF (1.45.1). Plan aprobado: Centro de operaciones con tanques 3D primero, en todos los roles.


## 1.46.5 · 18/nov/2026
Pedido del usuario (captura del Centro con T1/T2 marcados): abrir y cerrar la ficha del tanque tocando la misma tarjeta, con animación en lugar de un corte. `TQCL` guarda «cerrada» (por maquila, en `DRX`); `tqShow` / `tqHide` animan el alto de `.tqcw` con transiciones de CSS (sin `element.animate`, por iOS 12). De paso se arregló un brinco de la pantalla en cada redibujo: `#t3slot` no tenía alto y la página se encogía un instante. Ver CHANGELOG 1.46.5.

## 1.46.6 · 18/nov/2026
Pedido del usuario: Guardar de la recepción «no hace nada» (se quedaba en las tinas) y que no pase en Empaque; mismas entradas y reglas de teclado en las dos; tarima 3D en las hieleras que faltan. Causa: `rtSave` rechazaba una tina con kg y sin talla con `fail(…,'tn_k'+n)`, que redibujaba y llevaba el cursor a esa tina (de solo lectura con el teclado de la app), aunque la tina prometía «Enter = talla». Decisiones del usuario (preguntadas): «no guardar y avisar claro» y «la letra guarda y pasa». Nuevo: `nztCard` / `nztShow` (aviso compartido), `rtNoZ` / `rtNzCard` / `rtNzSync` (`RT.nz`), `pkNoK` / `pkNzCard` (`PKD.nz`), `kpEnter` / `kpLastK` (`KPT.zl`), `rtLetI` (letras de `kpLet`), `zPal` / `zPalSvg` / `zHex` (`ZPP` = empacadas en el último dibujo, para la caída). Ver CHANGELOG 1.46.6.

## 1.48.0 · 18/nov/2026
Empaque enfocado en llenar hieleras (tres diseños del usuario en la misma ronda; queda el último, ajustado con /impeccable layout). `empacar()`: encabezado `.pkhd` (título + PDF a la derecha); avisos (cerrado, `#pkfin`) arriba; `.pklc` (contenedor `pklay`) → `.pklay` con `.pkL` (Tarima actual: `zTable(o,l,1)` = resumen `.zsum` + tarima, la tarima primero por CSS; etiqueta `.pkbdg`; conteo por color `.pkcc`) y `.pkR`; `.pkF` (hoja de empaque y notas) fuera de la cuadrícula. Desde 46rem: `1fr 3fr`; en una columna la tarima va arriba en chico (3D | conteo). `pkGrid`: `.pkwhd` (título + avance), lotes `.pklws` en una franja con `nebar`; teclado con `KPON` como antes: al abrirse va a un lado (contenedor `kpw` ≥ 34rem) o abajo, en su lugar (no encima); sin teclado, `.kpoff`. Barra `.pkbot` (`#pkb`) con «Abrir teclado» (`data-kpo=1`), ayuda `.pkbi` (se oculta si no cabe) y «Guardar hieleras». Hieleras en columnas de 10: `vCols(items,nos,hd)` pone `tr.pkcolh` cada 10; `tbody.pkv10` con `grid-auto-flow:column`. `pkSeg` lleva `.pksn` (nombre) y `.pksl` (letra, para tarjetas chicas). Barra de corregir `edBar`/`.pkeab` arriba de las columnas. `pkWsSee` deja a la vista la hielera activa si su caja se desliza. Solo para ver: `pkVList`. PDF: `pdfHie(R,items)` («Detalle por hielera» en columnas de 10 × 4, grupos por cliente y lote, total) y `pdfTin(R,lotes)` («Tinas de origen»: cada tina de cada lote, en columnas de 10) en `pdfEmpaque` (orden sola) y `pdfEmbarque`. Los plegables «Tina por tina» y «Salidas y pases» del lote ya no son perezosos (abrir varios plegables a la vez redibujaba y cerraba los demás). Primero se probó un teclado flotante fijo encima de las hieleras: tapaba hieleras y notas (lo encontraron las pruebas), por eso se abre en su lugar. Prueba `v148_t.py`.

## 1.47.0 · 18/nov/2026
Avisos con significado (el usuario: «como el foco de check engine»). **Tinas:** `tnNow` se partió en `tnRaw` (lo apuntado: recepción − salidas ± pases) y `tnNow` = `tnRaw` − `tnAuto(r)`, que reparte lo que ya no está en el saldo del lote (`tnLeft`: tinas − `bal`, sin contar lo empacado: los kilos salen del tanque al cerrar el embarque) con `tnSug(r,z,g,m)`. Una primera versión restaba también lo empacado (`tnPend`) y descuadraba el mapa contra «En tanques» (`tanques_t`, `ordenes_t`): se cambió. `tnPend` queda solo para precargar «Sacar de tinas» a mano. No se guarda nada nuevo; «Corregir» escribe `ST.TS` como antes, y `tnFix(r)` deja escrito lo automático antes de un pase de tina. Se quitaron el aviso de campana «Sacar de tinas», `#tnpend` y el aviso de Empaque. `tnCard`: resumen `.tnres` + plegables `lot-tnl:<lote>` y `lot-tnh:<lote>` (perezosos). **Campana:** cada item lleva `bt` (verbo), `fo` (plegable que abre) y `jump`; `ntRel` (hace N días); temperatura solo con lectura de hoy o ayer; `f6Falta` nombra los datos (solo en la campana: `shipIssues` lleva `tn`; el embarque sigue con el renglón corto de la v1.35.0); se arregló `jt` → `jump`. **Rangos de temperatura:** `ST.W.tz = {a:[4], p:[4]}` dentro de `W/pesos` (`tzClean` en `cleanST`/`WN.W`; los pesos conservan `tz` al guardar). `tzSync()` en cada `render()` pone los límites en `TZS` y `TRNG`. Tarjeta `tzAdm()` en Administración → Catálogos (`data-tzs`). Prueba `v147_t.py`.

## 1.46.7 · 18/nov/2026
El usuario pidió quitar las tarjetas por talla (`.zrows`, `zCells`) y dejar la tarima 3D en su lugar. `zTable` ya no las dibuja; `zPal` lleva debajo la leyenda `.zpleg` (una línea por talla con `zbdg`, «N de M» y `zst`) y `zPalSvg` recibe el tamaño (50 / 42 / 36 según 1, 2 o más tarimas). `zCells` y su CSS quedan sin uso. Ver CHANGELOG 1.46.7. Además: `<title>`, `application-name`, `og:title` y `manifest.webmanifest` (`name`) dicen «PROPESA APP — Procesos y Operaciones» (pedido del usuario); `short_name` sigue «PROPESA».

## 1.49.0 · 19/nov/2026
- Pedido: estructurar las preguntas para Martha (qué archivos se mandan y a quién en cada paso). Respuestas del usuario: PDF en cada correo a administración y ventas; también encargado de piso, patrón, contaduría y a veces el dueño de una maquila; perfiles y correos a mano en el mismo sistema, con grupos; primero revisar como en Gmail y después mandarlo solo; temperatura solo con botón; configura solo Administración.
- Hecho: Administración → Correos (pasos, contactos con maquila, grupos), borrador con fichas y sugerencias, disparadores al guardar una recepción nueva, al terminar el empaque de una orden y al cerrar un embarque; `api/send-email.js` con sesión, CC y Responder a quien envía.
- Revisado en navegador (modo local): contactos, grupos, editar paso, borrador en computadora y celular, los tres modos (botón, revisar, solo), aviso cuando no sale, ida y vuelta de los datos (encode/decode/respaldo).
- Pendiente: probar el envío real en Vercel con la llave de Resend y el dominio verificado; el candado de «solo Administrador» está en la app (la base deja escribir a piso, como los catálogos).

## Ronda 19/nov/2026 (tarde) · v1.50.0 · Un correo por paso con varios PDF, y Gmail como archivo
- Pedido: que los PDF de cada lote no se amontonen en la base ni en la pantalla; el archivo es Gmail (el correo que se mandó, con los PDF); ver en la app el grupo de PDF enviados por lote y orden. Respuestas: archivo = conectandoensenada@gmail.com (editable en la app); varios PDF por correo y elegir por paso qué se manda, prender y apagar; dominio propesa.org todavía sin verificar en Resend; sí al rojo con «Reintentar».
- Se planeó con ponytail ultra (`PLAN_CORREOS_PDF_v1.50.0.md`): sin API de Gmail (copia oculta en su lugar), sin guardar PDF en Supabase, sin visor de PDF en la app.
- Hecho: archivo en Gmail con copia oculta, casillas de PDF por paso, modo Apagado, borrador con varios PDF, registro de cada correo en `ST.O`, «Correos enviados» en lote y orden con «Ver en Gmail ›», rojo + Reintentar + campana, servidor con varios PDF. Se quitó la lista «Informes de cierre».
- Pruebas: `correo_t.py` (TODO BIEN) y `correo_servidor_t.js` (TODO BIEN). El zip no traía `pruebas/`: no se corrió la batería completa.
- Pendiente: verificar propesa.org en Resend (DNS en Cloudflare) y poner `EMAIL_FROM`; hasta entonces Resend solo manda al dueño de la cuenta.

## Ronda del 19/nov/2026 · v1.51.0 · Semanas

- **Pedido:** cómo empezar una semana nueva y tener un catálogo para ver lo de antes o ir al correo que se mandó con los detalles finales. Respuesta: no se reinicia nada (la langosta en tanques pasa de una semana a otra); lo cerrado sale solo de las listas de trabajo. Faltaba la vista por semana: «FIX THIS».
- **Hecho:** ruta `semanas` (menú → Control → «Semanas»): `wkAll` agrupa por lunes `ST.R` (rdate), `ST.OR` (etd), `ST.P` (ETD más nueva de sus órdenes, `wkPD`) y `ST.O` (fecha del correo, `wkOT`); `wkCard` = plegable por semana (lazy); `wkPend` = embarques abiertos, órdenes incompletas o sin destino y correos que no salieron, cada uno con su destino; `wkMl` = correos por lote/orden/embarque con «Ver en Gmail ›» (`mlGmail`); `wkGmail` = búsqueda `PROPESA after:… before:…` en el archivo; `data-wkhj` = Hojas para imprimir con las fechas de la semana. 6 semanas a la vista (`histList('sem')`).
- **Sin cambios** en `ST`, la base ni el servidor.
- **Pruebas:** `semanas_t.py` TODO BIEN (390/768/820/1440 px, letra 20 px, tema oscuro); `correo_t.py` TODO BIEN. El zip no trae la batería completa: correr `sh pruebas/correr_todo.sh` en el repo antes de publicar (sobre todo `ipad_viejo_t.py` y `menu_t.py`).

## Ronda del 19/nov/2026 · v1.52.0 · Empaque en tablet: hieleras una junto a otra

- **Pedido:** captura de Empaque a ~1160 px con un dibujo: las hieleras como tarjetas angostas lado a lado en tablet y pantallas chicas-medianas (antes la columna de 10 llenaba todo el ancho con pocas hieleras).
- **Hecho:** solo CSS. `@media (min-width:641px) and (max-width:1280px)`: `tbody.pkv10` pasa a `grid-auto-flow:row` con `repeat(auto-fill,minmax(12.5rem,1fr))` (8.5rem con el teclado abierto, `.kpo`); `tr.pkcolh` a todo lo ancho; igual `.pkvl` (solo para ver). Fuera de ese rango, las columnas de 10 de la v1.48.0.
- **Pruebas:** `v152_t.py` TODO BIEN; revisado con letra «Muy grande». El zip no trae la batería completa: correr `sh pruebas/correr_todo.sh` (sobre todo `v148_t`, `estados_caja_t`, `ipad_viejo_t`).

## Ronda del 19/nov/2026 · v1.53.0 · Planta 3D fuera del inicio de Modo piso

- **Pedido:** quitar la planta 3D del inicio de Modo piso; ponerla en su propio botón debajo de Temperatura; la sección de planta plegable; en Modo piso solo los accesos rápidos.
- **Hecho:** `pisoHome` sin `tanques()`; `ptile('ptq',IC.tq,'Tanques',…)` al final; ruta `ptq` → `pisoTq()` (PTIT «Tanques»; sin Modo piso manda a `inicio`); `tqFold(id,def)` = `fold(…, lazy)` con «Planta y tanques · kg · lotes», usado en `inicio()` (`ct-planta`) y en `pisoTq` (`ptq-planta`).
- **Pruebas:** `v153_t.py` TODO BIEN. Correr la batería completa en el repo (sobre todo las del Centro, Modo piso, `tanques_t`, `tanques3d_t`, `piso_t`, `ipad_viejo_t`).

## Ronda del 19/nov/2026 · v1.54.0 · Inventario dentro del Centro

- **Pedido:** quitar «Inventario» del menú lateral y ponerlo en el Centro de operaciones.
- **Hecho:** sin botón en el menú; `invPage(bare)` devuelve la tabla; plegable `ct-inv` en `inicio()` después de «Planta y tanques» (cerrado); `PG.inventario` abre el Centro con `FOLD['ct-inv']=true`.
- **Pruebas:** `v154_t.py` y `v153_t.py` TODO BIEN. Correr la batería completa (sobre todo `menu_t`, `inicio_t`, `ipad_viejo_t`).

## Ronda del 19/nov/2026 · v1.55.0 · «Tanques» en Modo piso = Centro de operaciones

- **Pedido:** «Tanques en Modo piso debe ser como el Centro de operaciones».
- **Hecho:** `inicio(pz)`; `pisoTq()` = `inicio(1)`: título «Tanques», sin «Todas las maquilas», números a `rtin` / `pemp` / `pcer`. Mismos plegables (`ct-planta`, `ct-inv`, `ct-ord`, `ct-lot`, `ct-act`).
- **Pruebas:** `v153_t.py` (actualizada) y `v154_t.py` TODO BIEN.

## Ronda del 19/nov/2026 · v1.55.1 · Probar el HTML en la computadora

- **Pedido:** «no puedo probar mi HTML en mi computadora».
- **Causa:** el modo local solo se prendía con `localhost?modo=local`; abierto como archivo (`file://`), la app iba a la base real (Supabase) y se quedaba en la entrada.
- **Hecho:** `FILEMODE=location.protocol==='file:'` también prende `LOCAL`; aviso «Copia de prueba en esta computadora» en `topBanners()` y en la Configuración inicial. Sin cambios en la versión publicada.
- **Pruebas:** `archivo_t.py` TODO BIEN; las de la ronda siguen en TODO BIEN.


---

## Ronda 19/nov/2026 (2) · v1.55.2 · Arreglos de la auditoría de seguridad

**Pedido:** «security audit this codebase» (con la skill `security-audit`) y después «fix all of them». Informe: `claude/AUDITORIA_SEGURIDAD_v1.55.1.md` en el proyecto.

**Hallazgo F1 (alto):** las claves de `app_records` se leían distinto en tres lugares. La regla de precios de la base y `mqSplit` reconocen una sola marca de maquila; `wnorm` elegía la revisión `WN` quitando una marca y, si no encontraba columna, devolvía el registro **sin limpiar**; `mqParts` + `decodeST` quitaban una segunda marca y lo armaban como envío o precio. Con `q1:q1:P/…` una cuenta de piso metía `<img onerror>` en el nombre de un envío (se pinta sin `E()`) y corría en la sesión del Administrador; con `q1:q1:$/<lote>` inventaba el precio de compra. Probado en local (Postgres 16 con las reglas de las migraciones + Chromium en modo archivo) y confirmado por un revisor independiente.

**Arreglos:**
- `index.html`: `KEYOK` (una marca `q<N>:` como máximo, N≥1 sin ceros a la izquierda, columna en mayúsculas) en `applyRows`, `applyRows0` y `wnorm`; `wnorm` devuelve `null` (se ignora) si la columna no tiene revisión en `WN`. `APPV` 1.55.2.
- `supabase/migrations/20261120_clave_canonica.sql`: borra claves con dos marcas y agrega `app_records_k_forma` (`NOT VALID`). Probada en Postgres 16 local. **No aplicada: espera permiso del usuario.**
- `vercel.json`: `script-src 'self'` + huellas sha256 de los 4 `<script>` (sin `'unsafe-inline'`); `pruebas/csp_hashes.py` las revisa o las escribe (`--escribir`). Probado: la app arranca y recorre 11 pantallas sin violaciones; un `onerror` metido a mano ya no corre.
- `api/send-email.js`: nombre del adjunto siempre `.pdf`, tope de 40 correos/10 min por persona (en memoria de cada copia de la función), registro de cada envío.
- `api/despierta.js`: `CRON_SECRET` obligatoria.
- `supabase/functions/usuarios/index.ts`: «setup» vuelve a contar después de crear y deshace la cuenta si otra llegó antes; error 500 sin detalle (va al registro). **No publicada: espera permiso del usuario.**

**Se quedó igual (decisión del usuario, v1.2.5):** la sesión sigue abierta hasta 12 h en el equipo.

**Después, el mismo día («sí aplica y continúa con lo pendiente»):**
- Base `propesa_bc`: 0 claves mal formadas (ni en el historial); aplicada `20261120_clave_canonica` (restricción validada). Probado como cuenta de piso en la base real, dentro de una transacción que se deshizo: dobles marcas rechazadas, claves normales aceptadas. Avisos de Supabase: los mismos de antes.
- Se descubrió que la base y la función publicada iban **adelante** del repositorio: la migración `20261117_reglas_por_registro` (v1.46.0, `push()` security definer + `puede_escribir()`) y la función `usuarios` versión 5 (rol obligatorio, `cerrar_sesiones`) no estaban en el zip. Con la `push()` real el ataque F1 también funcionaba (`puede_escribir('piso','q1:q1:$/LT1',…)` = true; igual con catálogos `q1:q1:K/…`). Se agregó el archivo de la migración al repositorio y los arreglos de la v1.55.2 se pusieron **encima** de la función publicada (versión 6), para no perder lo de la v1.46.0.
- Vercel: para poner `CRON_SECRET` hace falta que el usuario autorice el acceso del conector a su equipo.
- GitHub: el conector no ve el repositorio; el usuario sube el zip como siempre.
- Vercel: el usuario no tiene acceso hoy («skip that and leave it pending»). Para que el zip se pueda subir sin riesgo, `api/despierta.js` se regresó a como estaba (`CRON_SECRET` opcional). Pendiente: ponerla en Vercel.


---

## Ronda 19/nov/2026 (3) · v1.56.0 · «Cerrar sesiones» de una cuenta

**Pedido:** «fix next round with vercel pending» (el pendiente 4 de la v1.55.2).
**Hecho:** Administración → Usuarios, en cada fila que no es la tuya: «Cerrar sesiones» (`data-cs`) → confirma «Sí, cerrar sesiones» (`data-cs2`, `.btn.d`, `conf='s'+id`) → `fnUsers('cerrar_sesiones',{id})` → aviso con el nombre. Solo con la base compartida (`CLOUD`). La función `usuarios` publicada (versión 6) ya lo acepta y borra sus sesiones en Supabase Auth; su acceso dura máximo una hora y luego `sbToken` no puede renovarlo y la app le pide entrar.
**Probado:** `cerrar_sesiones_t.py` (12 ✔, base simulada), sin desbordes en 390/768/1440 px (botón de confirmar 44 px), CSP sin violaciones, y las pruebas de la v1.55.2 otra vez en TODO BIEN.
**Pendiente:** `CRON_SECRET` en Vercel.

---

## Ronda 19/nov/2026 (4) · v1.57.0 · Tinas y hieleras en un recuadro que se desliza

**Pedido:** a media auditoría UI/UX (skill ui-ux-pro-max), el usuario mandó captura del iPad vertical con las tinas aplastadas: «si pasa esto, quiero verlo en un recuadro donde pueda deslizar para ver los tanques que faltan»; luego «también con las hieleras».
**Hecho:** recuadro genérico `.scbox` > `.hsc` (estados `sc-ov`, `sc-l`, `sc-r`; ojo: `.scr`, `.cl` y `.ov` ya existían en la app). Tinas: `.tngrid`/`.tngrid-hd` con `minmax(7.5rem,1fr)` (antes `minmax(0,1fr)`), dentro de `#tnscr`. Hieleras: `.pktw` dentro de `#hlbox`, ahora `#hlscr`. `scShow(id,key,el)` recuerda el desplazamiento (`SCL`) por pantalla, lo restaura en cada `render()` (`scAll`) y se mueve lo justo para enseñar la tina activa (o la columna del tanque elegido) y la hielera activa (`kpGo` → `hlScrShow`). Flechitas ‹ › y desvanecido con `mask-image` (con `-webkit-`, iPad viejo). Sin cambios en tablet 641–1280 px para hieleras (tarjetas de la v1.52.0).
**Probado:** 390, 768, 1024, 1280, 1440 px; claro/oscuro; texto 20 px; tocar T6 lleva el recuadro a T6; escribir kg + talla se queda en T6; hielera 45 por teclado se ve; sin desbordes de página ni errores.
**Después (mismo día):** el usuario dibujó un recuadro amarillo en Empaque: «quiero que se llene la pantalla». La columna `.pkL` (tarima, ¼) quedaba vacía bajo la tarjeta. Ahora, con hieleras para empacar (`ab`), `.pklay.pkfull` es de una columna y la tarjeta de la tarima (`tar`) entra a `pkGrid(…,tar)` arriba: `.pktopg` = `.pktar` (¼, línea divisoria) | `.pktopr` (encabezado, avance y lotes, ¾); en el contenedor angosto (<46rem) va una debajo de otra. Las hieleras quedan a todo lo ancho hasta el teclado: 1440 px → 726 px de hieleras (antes 456; caben 60 sin deslizar), 1024 → 431 (antes 305). La vista de hieleras de una línea cerrada (sin `ab`) no cambia.
**Después (2):** «acomoda esto bien» (dibujo: tarima → arriba del teclado): `.pktopw{container:pktop/inline-size}` y `.pktopg` con la misma medida que `.kpw` (`minmax(0,1fr) min(26rem,max(14rem,44cqw))`, gap 16px): `.pktopr` (encabezado, avance, lotes) a la izquierda y `.pktar` (tarima, tarjeta con fondo `--in`) a la derecha, alineada con el teclado; angosto: tarima primero. «Esta zona se ve muy amontonada»: lotes `.pklb` en 2 líneas, `.nebar` como enlaces (`order:1`, a la derecha de «Lote»), sin `border-bottom`. Barra de abajo: `.pkkpb` círculo 52 px solo ícono (`aria-label`/`title` «Abrir teclado»), `.pkgo` 52 px. Luego «sin texto aquí»: se quitó la instrucción `.pkbi` de la barra (se probó en 3 pasos numerados y el usuario la quitó: no volver a ponerla).


---

## Ronda 19/nov/2026 (5) · v1.58.0 · Arreglos de la auditoría UI/UX y encabezado de Modo piso

**Pedido:** «fix everything, approved» (A1–A7, T1–T6, L1–L8, Y1–Y3, S1 de `claude/AUDITORIA_UIUX_v1.56.0.md`). A media ronda: imagen del encabezado de Modo piso («make it look like this»), «it's breaking» (la curva de la franja se descuadraba; se rehízo con SVG) y «make the curve more like this» (pestaña de fólder: escalón corto e inclinado de 18 px, `.psx svg`).
**Hecho:** ver CHANGELOG 1.58.0. Detalles técnicos:
- L8: «}» suelta tras `@container pklay (max-width:64rem){…}` → `parse()` de CPX regresaba en el nivel superior y tiraba ~70 KB de CSS en iOS < 16 (en Chrome solo se perdía `.tqd`). `pruebas/css_llaves_t.py` revisa las llaves; ya atrapó otra «}» que dejé al quitar reglas.
- Y2: `iconize()` (MutationObserver) ya cambiaba ⚠ ✔ ✕ ☰ ● por SVG; la auditoría los contó de más. Solo faltaban los botones de la cámara 3D.
- A4/L3: `tbEdge`/`tbAll` (en `scAll` y al abrir un `details`): `tabindex=0`, `role=region`, `aria-label` único con el título anterior; `.tbl.sc-r` desvanece a la derecha. `.srt` (texto oculto) va con `left:0;top:0`: sin eso estiraba la página de lado.
- L1: `.sqb` + `.hbr` + `SQO`; con `≤700px` el título va en el renglón 2 y `#sq` solo con `.sqo`.
- L7: `@container pklay (min-width:36.3rem){.pkx.pkws.kpo>.pkbot{margin-right:…}}`.
- Modo piso: `pisoShell` nuevo (`.phx`, `.phr`, `.phtt`, `.phmq`, `.phs`, `.pst`, `.psx`, `.p3d`); `ptile` con `.ptl`, `.ptx` y la flecha `.ptc`.
**Probado:** revisión completa con axe-core: 0 errores, sin botones <44 px (fuera de los interruptores, con área de 44), sin desbordes, sin errores de JS. Simulador de iPad viejo: el CSS se lee completo (176 KB). Todas las pruebas del zip en TODO BIEN.

## Ronda 27/nov/2026 · v1.59.0 · Peso por hielera editable y prueba con el packing list del 26/11

**Pedido:** probar la app contra el último empaque (Formato 06 del 26/11/26, Abel, 28 hieleras) y que dé lo mismo. Piezas iguales; peso bruto no (529.2 contra 546). El usuario: se usaron 19.5 kg por hielera y debe poder editarse; arreglar lo demás; que el README enseñe la versión.
**Hecho:** ver CHANGELOG 1.59.0. Detalles técnicos: `l.bw` en la línea (lnBw/lnHw, lnC, lnX, lnDraft, lnRead, OD/LED, `data-edf` en `data-edl`); `tTop` en `pkGrid`; `allFree` empieza por `RT.tk`; PdfRep `stats` (etiqueta en 1–2 renglones) y `table` (letra del encabezado por columna, `hf`/`hls`).
**Ojo:** la prueba se hace en Empaque, no en Recepción (el usuario lo aclaró: lo que manda es una lista de empaque).

---

### Ronda v1.60.1 · 29 de noviembre de 2026

- El usuario mandó foto de «Producto y empaque» en la orden: pidió juntarlo en un plegable y escribir los números con ejemplos. Hecho (`fold('ln-emp')`, `empSum`, `bwHint`, `dNum`; se quitó `kpOpts`).
- Mandó foto de Empaque en pantalla ancha: una hielera por renglón a todo lo ancho. Luego pidió «hieleras should list in columns not rows». Eligió columnas de 10 en todas las pantallas (se quitó la regla de renglones de la v1.52.0) y columnas angostas.
- Preguntó qué hacer cuando el empacador va adelante (piso en la 9, le dictan la 15 y no aparece). Eligió «ver todas en columnas» (vista completa). Se encontró que guardar la 15 antes la habría numerado como 9: ahora se guarda en orden (la adelantada espera escrita y se guarda sola detrás de la 14).
- Pruebas: `v1601_t` (45) TODO BIEN, `v152_t` TODO BIEN, `v160_t` y `categoria_completada_t` OK. Se comparó contra la v1.60.0 original las 36 pruebas que tocan Empaque u órdenes: iguales, salvo `envios_t` (se cae un renglón antes por el mismo borrador de correo). Las demás que tocan la orden fallan igual que la v1.60.0 original en este equipo (borrador de correo que tapa los clics); `ordenes_t` y `envios_t` se caen en otro renglón por el mismo borrador.

---

### Ronda v1.61.0 · 29 de noviembre de 2026 · Correos solo con la versión final, correo con la marca y cabos sueltos

- **Pedido:** «el correo en el empaque se envía sin terminar de llenar todos los datos… debería ser la versión final, sin errores»; luego «en toda la app cualquier correo solo se mande en su etapa final; no quiero recibir correos con su PDF con valores incompletos»; «más branding, gratis»; «ata todos los cabos sueltos». Se le mandó un plan (`claude/PLAN_CORREOS_FINALES_v1.61.0.md`) y una muestra del correo. Respuestas: cerrar el embarque pide la hoja; el Formato 02 espera la hora final; entran pruebas en TODO BIEN, packing list en 1 hoja, Modo piso en columnas y débiles; que el correo se vea mejor en Gmail; firma «Enviado por Admin el 29 de Noviembre, 7:37 p.m. desde PROPESA-APP.».
- **Hallazgo:** el correo de «Empaque terminado» salía en `f6Start` al guardar la última hielera, cuando la hoja (placas, chofer, evaluación…) seguía vacía. La recepción mandaba su correo aunque quedaran tinas en rojo (v1.60.0) o sin hora final, y el embarque se podía cerrar (y mandar) con la hoja incompleta. Los botones no revisaban nada.
- **Hecho:** `mlNR`/`mlNRall` (qué le falta a cada PDF), bloque «Todavía no se puede enviar» con «Completar ›» (`mlFix`, `f6Go`, ruta `f6:<orden>`), «+ Agregar PDF» solo con PDF listos, `mlAfter` con revisión y una vez por paso (`mlHad`, `MLFIRED`), `mlRecChk`/`MLW` para la recepción, `f6Start(o,n)` y la hoja disparan el de empaque, `closeP` pide la hoja, Modo piso paso 3 «Completar hoja». Sin base compartida no se abre el borrador solo (`MLLOC` lo prende en las pruebas de correo). HTML del correo en `api/send-email.js` (`mailHtml`), `email-logo.png`, `mlFecha`, firma nueva (`MLSIG0` cambia las guardadas). Packing list en 1 hoja (`f6Pdf(R,o,1)`, `pdfTin(R,lots,1)`). Modo piso con todas las hieleras en columnas de 10 (`#hlscr`, `.pbx10`).
- **Pruebas:** corrida completa **TODO BIEN: 99 grupos, 4381 verificaciones** (antes fallaban ~38 grupos). Nueva `correo_final_t` (38) y `correo_servidor_t` con el HTML. Se arreglaron las pruebas viejas que fallaban desde la v1.58 (el borrador que tapaba los clics, y pruebas que no se actualizaron con cambios ya pedidos: menú, pestañas de Administración, leyenda de tallas, encabezado de Modo piso, letras del teclado que guardan, traslados y hoja de varias recepciones que ya no existen, etc.). `reenviar_t` usa el puerto 8797 (el 8795 estaba ocupado en este equipo).
- **Pendiente:** débiles en tinas (plan con 4 preguntas: `claude/PLAN_DEBILES_v1.62.0.md`).

---

### Ronda v1.62.0 · 30 de noviembre de 2026 · Débiles en tinas con seguimiento

- **Pedido:** el plan aprobado de la v1.60.0 dejaba los débiles para planearse a detalle. Se mandó `claude/PLAN_DEBILES_v1.62.0.md` con 4 preguntas. Respuestas: la débil sí cuenta en los kilos recibidos; al recuperarse se vuelve a pesar (lo que falte es merma); la muerta del proveedor va a la mortalidad del lote y la de PROPESA aparte; aviso a los 2 días. Luego: «Continue».
- **Hecho:** botón «Débil» (morado) en Recepción con su tina (clave `deb`, fuera del catálogo de tallas y del saldo por talla); Formato 02 con su columna; Lote → Tinas → «Débiles» (`debCard`) con «Revisar» (recuperada pesada otra vez a una tina nueva de su talla, muerta, merma) y «Se debilitó…» (débil de PROPESA, doble morado); `ST.TS` con `k`, `z`, `p`; `calc` con la débil del proveedor; campana a los 2 días; «Planta y tanques» con la débil aparte.
- **Pruebas:** nueva `v162_t` (29); `tinas_t` y `v136_t` al día (casilla vieja de débil, botón Débil). Corrida completa TODO BIEN, 100 grupos.
- **También:** la hoja de existencia trae la débil aparte; el precio de compra cuenta la débil como se pesó en la recepción (mismo precio por kg).

---

### Ronda v1.62.1 · 2 de diciembre de 2026 · Respuestas del pizarrón

- **Pedido:** se hizo un pizarrón con el flujo completo y 8 preguntas. El usuario contestó: 1 rangos bien y editables en Administración; 2 con las tinas basta; 3 logo pendiente; 4 sigue en español; 5 sí, y el % y la temperatura de arribo del papel en digital; 6 sí (débil de PROPESA aparte en Mortalidad final); 7 mismo precio; 8 está bien. Pidió borrar las diapositivas que se habían empezado.
- **Revisado:** 1 y 5 ya estaban hechos (rangos editables desde la v1.47.0 en Administración → Catálogos; % del cliente, vivas al llegar y temperatura de arribo por envío en Mortalidad final y en la hoja de Envíos desde la v1.19.0).
- **Hecho:** Mortalidad final con «Débil de PROPESA (aparte)» en pantalla y PDF (`debPRows`, `debPCard`). Documentos al día (ROADMAP 8, 11, 13 y 17 resueltas).
- **Pendiente:** logo oficial (pregunta 14).

### Ronda v1.62.2 · 2 de diciembre de 2026 · Débil en planta en las otras maquilas

- **Pedido:** el usuario preguntó si lo de la débil de PROPESA también aplica a las otras maquilas. Sí aplica (cada maquila guarda sus datos), pero el nombre no cuadraba. Pregunta 9 del pizarrón: la pérdida de la débil que se debilita en la planta, en las otras maquilas, es «solo del cliente».
- **Hecho:** en Abel, David y Luis Arce se llama «débil en planta» y Mortalidad final (pantalla y PDF) dice «Débil en planta (pérdida del cliente)» (`dbPM`, `dbPL`, `dbPH`). En PROPESA no cambia. Pizarrón del flujo al día (v1.62.1 y pregunta 9).

### Ronda v1.63.0 · 2 de diciembre de 2026 · Diseño iOS

- **Pedido:** «usa la apple-design-skill de mis archivos para que la app de PROPESA se vea como si la hubiera hecho Apple; todo el lenguaje y los patrones de iOS, como si fuera parte del iPhone». A media ronda: «también hazlas más bonitas» (tarjetas de las hieleras) y «also tap into the keypad».
- **Plan:** `claude/PLAN_DISENO_IOS_v1.63.0.md`, con vista previa sobre la app real (antes y después). El usuario aprobó todo con las 4 recomendaciones: barra de pestañas en celular, menú lateral claro de iPadOS, barra azul marino de Modo piso se queda, acceso y pantalla de carga se quedan con la marca.
- **Hecho:** capa iOS al final del `<style>` (entre las marcas «v1.63.0 · capa iOS»): fondo agrupado, secciones blancas sin marco, SF Pro / SF Rounded, cápsulas, campos con relleno gris, control segmentado, tablas finas, plegables con ›, vidrio solo en lo que flota, barra de arriba que toma el vidrio al deslizar (`ios-sc`), menú lateral claro del mismo ancho, barra de pestañas en celular (`tabBar`, `TABNO`), hieleras/tinas en tarjetas de iOS, teclado como el del iPhone, Configuración, campana, perfil, maquila y calendario en paneles de vidrio.
- **Encontrado y arreglado en el camino:** el menú claro más ancho empujaba el teclado de Empaque debajo de las hieleras en iPad (se dejó del mismo ancho); el número del teclado era un color fijo y en oscuro casi no se veía; el nombre de las otras maquilas era blanco y desaparecía en el menú claro; el buscador translúcido no daba 4.5:1 en oscuro (ahora sólido).
- **Pruebas:** suite completa en TODO BIEN; `ipad_viejo_t` igual que en un navegador nuevo (sin `:has` ni `gap` nuevos en el teclado).

### Ronda v1.64.0 · 2 de diciembre de 2026 · Liquid Glass

- **Pedido:** «quiero más liquid glass; se siente muy plano, que todo sea liquid glass» (imagen de WWDC25). Vista previa «Vidrio». A media ronda: «no quiero ese espacio vacío debajo del teclado; que se vean ahí las demás hieleras» (no tiene que ser vidrio). Después, el brief «PROPESA — Liquid Glass Refinement»: materiales más reales en capas, dock flotante, oscuro azul marino y carbón, tokens compartidos, sin sacrificar legibilidad ni rendimiento.
- **Hecho:** tokens `--g-*` y cinco capas; solo lo flotante desenfoca; dock de pestañas y menú lateral con lente; oscuro `#0B1220`; botón principal sólido; hieleras y tinas siguen por debajo del teclado (`scShow` evita taparlas).
- **Pruebas:** suite completa en TODO BIEN.

### Ronda v1.64.2 · 4 de diciembre de 2026 · Acceso al estilo iOS y Enter para entrar

- **Pedido del usuario:** «esta pantalla tiene que verse como el nuevo estilo iOS» (captura de la pantalla de acceso). Lo viejo era la vista previa dibujada del Centro de operaciones, no la app. Con el «aprobado»: «que pueda presionar Enter con el teclado de la computadora al llenar el acceso y entrar, sin usar el mouse». Pidió la vista previa en oscuro, lo canceló y al final: «oscuro solo si el sistema ya está en oscuro; si está en claro, que empiece en claro».
- **Hecho:** bloque CSS `.mk*` nuevo (debajo de las reglas viejas) con los materiales de la v1.63.0–v1.64.0 en colores fijos, sin desenfoque (PR #1); en tema oscuro, sus colores oscuros y `acceso-planta-oscuro.png` (mkMount elige la imagen). Enter en el correo entra (o pasa a la contraseña si está vacía). Prueba `pruebas_versiones/v1642_t.py`.

### Ronda v1.64.1 · 3 de diciembre de 2026 · Modo piso con sus colores

- **Aviso del usuario:** «modo piso is too light» (captura): «Empacar hieleras» y «Registrar recepción» se veían casi en blanco, con la letra blanca ilegible.
- **Causa:** la regla de vidrio de tarjetas (`.pt`) pisaba el fondo de color de `.pt.p1` y `.pt.p2`.
- **Hecho:** vuelven a su azul y azul marino sólidos con un brillo fino; claro y oscuro revisados en iPad y celular. Suite completa en TODO BIEN.

### 4 de diciembre de 2026 · v1.64.3 · Modo piso: franja «Modo piso / Vista 3D» al estilo iOS
- Pedido del usuario con captura del Inicio de Modo piso: «redesign the modo piso 3d tab so it matches the ios theme and use the ios plugin i have too». Plugin de diseño usado: impeccable (pase de pulido).
- La pestaña de fólder se queda (v1.58.0) pero rellena de `--g-base` con línea fina abajo; adentro, grupo `.pgrp` (cápsula de pozo) con el interruptor y «Vista 3D» en letra azul; en Tanques, lente azul llena.
- Pruebas de lo tocado: interruptor_t, piso_t, ipad_viejo_t, cambio_modo_t, atras_t, titulo_t → TODO BIEN; CSP actualizada.

### 4 de diciembre de 2026 · v1.64.4 · Modo piso: sin la pestaña de fólder
- Pedido del usuario: «quita la forma de pestaña de folder». Se quitó el escalón (`.psx`) y la franja queda recta a todo lo ancho (`.phs` con `--g-base` y línea fina).

### 4 de diciembre de 2026 · v1.65.0 · Paleta PROPESA en el Centro de operaciones
- Pedido del usuario con captura del Centro: «se ve muy blanco, plano y estéril», con su paleta (Deep Navy, Industrial Blue, Cool Gray, White, Industrial Yellow, Operational Teal). Refinamiento visual, no rediseño. Plugin de diseño: impeccable.
- Capa `--px-*` al final del `<style>`: fondo gris frío, tarjetas blancas con sombra en capas, títulos azul marino, menú lateral blanco con logo y textos azul marino en claro (el usuario rechazó el panel azul marino en claro) y azul marino en oscuro, con lo elegido en Industrial Blue y pendientes en amarillo; números del Centro con estado (`ctw` amarillo, `cto` verde azulado); 3D con agua teal y barandales amarillos. Oscuro en azul marino.
- Revisado en 390, 820 y 1440 px, claro y oscuro; pruebas de lo tocado.

---

## Ronda v1.67.1 · 11/dic/2026 · El teléfono inclinado también en computadora

- **Pedido:** «aprobado. porfavor tambien incluye el phone mockup en desktoop».
- **Hecho:** el teléfono de la 1.67.0 va delante de la vista previa de computadora (abajo a la izquierda) y de tablet (arriba a la derecha). Sin tapar el título ni el botón. `v167_t` revisa 768–1920 px.
- **Pendiente:** el «aprobado» de Sam en la vista previa del PR.

## Ronda v1.67.0 · 10/dic/2026 · Acceso en celular con el teléfono inclinado

- **Pedido:** «I want my propesa app mobile login screen to look like this one. I like the angled phone mockup showing the app inside with the login buttons under it» (captura de la entrada de la app de un banco: línea pequeña y título arriba, teléfono inclinado con la app adentro, saludo, botón principal con un enlace al lado y una fila de íconos abajo).
- **Hecho:** solo en celular (≤640 px). Mismo acomodo que la referencia con la marca, los colores y los textos de PROPESA: «Procesos y Operaciones» + título; teléfono inclinado con la pantalla de inicio de Modo piso (dibujo fijo, claro u oscuro según el tema); «Hola, buenos días»; «Iniciar sesión» + «Instalar la app» / «¿Olvidaste tu contraseña?»; el flujo con íconos. Tablet y computadora no cambian. Prueba nueva `v167_t`.
- **Pendiente:** el «aprobado» de Sam en la vista previa del PR.

## Ronda v1.66.0 · 5/dic/2026 · Packing list con formato de exportación

- **Pedido:** el usuario compartió el PDF de empaque y la imagen de un «Export Packing List» (barras azul marino, Order#/Date, Shipped To con Notes, renglones de datos, tabla No/Description/Qty/Shipped/Unit weight/Total weight, Comments y Packed by): «make the final pdf look more like this example. and also go over it with the apple design plugin».
- **Hecho:** `pdfEmpaque` → `pkOrd` con el formato del ejemplo, adaptado a los datos reales y en español (ver `CHANGELOG.md` 1.66.0). Bloques nuevos en `PdfRep`: `bar`, `grid`, `ship`, `sign`, `tallasL`, `sec`, `page`; opción `pk` para el encabezado y el marco. `pdfHie(R,it,pk)` y `pdfTin(…,cmp)` con títulos de sección. Las demás hojas no cambian.
- **Revisión Apple (apple-design: `typography.md`, `layout.md`, `color.md`, `branding.md`):** jerarquía de tres niveles, alineación a una sola orilla, un color = un significado, contraste del rango en cursiva a 4.5:1.
- **Muestra:** orden de 28 hieleras (YANTAI, XMN) y 23 tinas: 1 hoja.
- **Aprobado por el usuario**, que pidió el mismo formato en todos los PDF: encabezado, marco, `stats`/`kv` como `grid`, leyenda de tallas de un renglón y consignatario como `ship` en todos. Mismo número de hojas que antes en cada PDF de la muestra. Corrida completa: TODO BIEN (101 grupos).
