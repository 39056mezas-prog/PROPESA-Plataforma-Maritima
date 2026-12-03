# ROADMAP.md · Lo que sigue

Estado: **v1.62.0** (30/nov/2026), con base compartida en Supabase desde la v1.4.0 (todos los equipos ven lo mismo) y rol Cliente desde la v1.13.0. Pregunta antes de implementar cualquier punto que dependa de una **pregunta abierta**.

> **Revisado el 29/nov/2026 (v1.61.0):** correo real con PDF funcionando (Resend, `informes@propesa.org`, dominio verificado), un correo por paso y solo con la versión final; lo que sigue está en «Pendiente» al final.
>
> **Revisado el 22/oct/2026 contra el código.** Este archivo se había quedado en la v1.4.0 y todavía marcaba como pendientes cosas que ya funcionan (base compartida, ids estables, historial de cambios, editar/eliminar órdenes, salida de kilos al cerrar el embarque). Si algo de aquí contradice `index.html` o `SUPABASE.md`, gana el código.

## 1. Preguntas abiertas (contestarlas con el usuario)

| # | Pregunta | Afecta |
|---|---|---|
| 1 | ~~Peso bruto~~ **Resuelto 14/oct:** 19.6 kg en todos lados | Órdenes, Embarque |
| 2 | **Resuelto 14/oct: la categoría es la talla** (Blanco/Rojo/Verde/Amarillo). | Empaque, modelo de datos |
| 3 | **Resuelto.** 14/oct: empacar una hielera **no** descuenta. 22/oct (v1.13.0): **al cerrar el embarque** sale sola una «Salida a embarque» por lote y talla; reabrir la regresa. Ya no hay que registrar la salida a mano | Existencias, Mortalidad |
| 4 | **Resuelto 14/oct: resta del total del lote.** | Existencias |
| 5 | ~~Varios tanques por lote~~ **Resuelto 26/oct (v1.19.0)** | Entrada |
| 6 | ~~Lotes mezclados en un envío~~ **Resuelto 26/oct (v1.21.0):** cada envío dice cuánto lleva de cada lote, en pantalla, PDF y correo | Embarque |
| 7 | **Resuelto 17/oct: se dicen «hieleras»** en toda la app. | Embarque |
| 8 | ~~Mortalidad~~ **Resuelto 2/dic:** la definición es la que usan; el % y la temperatura de arribo por envío ya van digitales (Mortalidad final y hoja de Envíos) | Mortalidad |
| 9 | **Resuelto 17/oct (v1.9.0): hoja de empaque (Formato 06) en cada orden.** 26/oct: cerrar con la hoja incompleta solo preguntaba; **29/nov (v1.61.0): cerrar pide la hoja completa** (decisión del usuario) | Órdenes/Embarque, PDF |
| 10 | ~~Color de tape~~ **Resuelto 23/oct (v1.15.0):** color por consignatario (26/oct: sin tape por envío, decisión del usuario) | Embarque |
| 11 | ~~Rango de temperatura~~ **Resuelto 2/dic:** el usuario confirma las zonas de v1.47.0 (agua 57/60/62/64 °F, producto 60/63/66/68 °F), editables en Administración → Catálogos. Antes: **Abierta (17/oct, v1.10.1; 26/oct: sigue sin rango por decisión del usuario).** Falta el rango normal en °F y si es el mismo para flotante, superficie y producto, para volver a marcar en rojo (`TRNG`). Referencia del papel: almacenaje 57.7–62.2 °F; transporte 48–49 °F | Temperatura |
| 12 | ~~Órdenes de fechas distintas en un embarque~~ **Resuelto 26/oct:** se permiten, sin aviso. Falta solo cómo se factura, si llega a importar | Embarque |
| 13 | ~~Idiomas~~ **Resuelto 2/dic: la app sigue en español** (la pantalla del comprador ya estaba en inglés y se queda). Antes: ¿Versión en inglés o chino para los socios? **22/oct: la pantalla del comprador (rol Cliente) va en inglés.** Falta: acceso y ventana de instalar en inglés, y si se quiere chino | Todo |
| 14 | **Logo oficial:** subir el archivo para reemplazar la recreación | Marca |
| 15 | ~~Paso a paso en Modo piso~~ **Resuelto 26/oct (v1.21.0):** «Cerrar embarque» y «Conteo final» van paso a paso | Modo piso |
| 16 | ~~Correo con PDF~~ **Resuelto (v1.49.0–v1.61.0):** Resend gratis (100 correos al día; cada destinatario cuenta), remitente `PROPESA <informes@propesa.org>`, dominio verificado, copia al archivo de Gmail | Base compartida |
| 17 | ~~Capacidad de cada tanque~~ **Resuelto 2/dic: con las tinas basta** (30 base, hasta 47 por tanque). Antes: **Capacidad de cada tanque** (kg o hieleras, T1–T6): para mostrar en el tablero de Entrada qué tan lleno está cada uno | Entrada |
| 19 | ~~Precios en la base~~ **Resuelto 26/oct:** solo el Administrador, también en la base (`20261026_precios.sql`) | Seguridad |
| 20 | ~~PDF de otras maquilas~~ **Resuelto 26/oct:** conservan el logo de PROPESA | PDF |
| 21 | ~~Balance de Luis Arce~~ **Resuelto 26/oct:** la fórmula del balance de PROPESA (cuenta despatada y congelados); el Excel de Luis Arce tenía el error | Hojas |
| 22 | ~~Lote en varios tanques~~ **Resuelto 26/oct (v1.19.0):** otro tanque en la entrada y traslados en el lote | Entrada |
| 18 | ~~Especie en las órdenes~~ **Resuelto 26/oct (v1.20.0):** cada orden lleva su especie; empaque y compradores la usan | Órdenes, compradores |

## 2. Prioridades

### P0 · Validar con el piso
- [ ] Probar el flujo completo con el compañero de piso usando el manual de usuario.
- [x] Contestar las preguntas 1–4 (resueltas 14/oct; la 3 se completó el 22/oct).
- [ ] Subir el logo original y fotos reales de pantallas/papel.
- [ ] Actualizar la hoja de una página del proceso (aún describe el flujo viejo).

### P1 · Datos compartidos
- [x] IDs estables (`uidN` / `uidS`) con migración (v1.4.0).
- [x] Supabase conectado: Auth (correo y contraseña), registros `app_records`, RLS por rol, sincronización cada 4 s con `pull`/`push` sin pisar cambios (v1.4.0–v1.4.1). Lecturas de temperatura incluidas (`T/<id>`). Se usa consulta cada 4 s en vez de Realtime; cambiar a Realtime no es necesario mientras esto funcione.
- [x] Fotos a Supabase Storage (v1.8.0).
- [x] Rol Cliente con RLS propia (v1.13.0).
- [x] **Historial de cambios en la base** (`app_records_hist`, v1.4.1): guarda quién cambió o borró cada registro y cómo estaba. Hoy se consulta con SQL (`SUPABASE.md` §7).
- [x] **Pantalla del historial** (v1.16.0): Administración → «Historial de cambios», últimos 30 días (se borra solo).
- [ ] Botón para regresar un registro a su versión anterior desde la pantalla (hoy: se ve el valor viejo y se vuelve a capturar, o SQL, `SUPABASE.md` §7).
- [x] Correo real con el PDF (Resend desde `api/send-email.js`, v1.49.0; varios PDF y archivo en Gmail, v1.50.0; solo versión final y con la marca, v1.61.0).
- [ ] Importar datos históricos (PDF/Excel y respaldos de las tablets) → **falta que el usuario comparta los archivos**. Los respaldos `.json` de una tablet ya se pueden restaurar desde la app.

### P2 · Procesos que siguen en papel
- [ ] Formato 02 · Control de pesos y tallas (pesos por tina 1–180, totales, cajas completas/incompletas).
- [x] Encabezado del packing list (hoja de empaque, v1.9.0).
- [ ] Alertas de temperatura fuera de rango (la captura ya existe) → **bloqueado por la pregunta 11**.
- [x] Control de envío: % mortalidad del cliente y temperatura de arribo (v1.19.0).
- [x] Hojas del Excel de Martha en PDF (v1.19.0).
- [x] Editar y eliminar órdenes completas (`editar_orden_t`, `eliminar_orden_t`).
- [ ] Reordenar el packing list.
- [x] Salida de kilos al cerrar el embarque (v1.13.0, pregunta 3).
- [ ] Reportes: mortalidad por proveedor/mes, productividad de empaque, existencias por tanque.
- [ ] Ocupación de cada tanque en el tablero → **bloqueado por la pregunta 17**.

### P3 · Calidad
- [ ] PWA sin conexión. `sw.js` (v1.12.0) solo deja instalar la app; no guarda nada para usar sin internet. La captura sin internet sí funciona una vez abierta la app (se sube al volver).
- [ ] Código de barras/QR para lote y cajas; impresión de etiquetas.
- [ ] CI en GitHub que corra `pruebas/correr_todo.sh`.
- [ ] Guardado más ligero (`save()` reescribe todo): archivar cerrados / IndexedDB.
- [ ] Prueba de usabilidad con guantes y poca luz.
- [ ] Otros idiomas (ver pregunta 13).

## 3. Hecho (ya no pendiente)
- Pruebas automáticas en el repositorio (`pruebas/`, 38 grupos; `correr_todo.sh` termina en «TODO BIEN»).
- Base compartida en Supabase con reglas por rol, historial de cambios y fotos.
- Dominio propio **propesa.org** (v1.13.2). Desde la v1.31.4 la plataforma vive en **app.propesa.org** y `propesa.org` es el sitio público.
- Captura de temperatura por tanque.
- Contraseñas en Supabase Auth; sin usuarios en el código.
- PDF de cada paso; respaldo y restauración validada.
- Rendimiento con un año de datos; accesibilidad Lighthouse 100.

## 4. Pendiente al 30/nov/2026 (v1.62.0)
- ~~Débiles en tinas con seguimiento~~ **Hecho en la v1.62.0.**
- Preguntas que dependen del usuario: rango normal de temperatura (11), capacidad de los tanques (17), logo oficial (14), otros idiomas (13), mortalidad del papel (8).
- Packing list con más de 40 hieleras o varios consignatarios sigue en 2 hojas.
