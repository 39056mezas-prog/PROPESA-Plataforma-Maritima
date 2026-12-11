# CLAUDE.md · PROPESA — Procesos y Operaciones

Instrucciones para cualquier asistente de IA (Claude Code, Claude, Codex, Cursor…) que trabaje en este repositorio.
Léelo completo antes de tocar código. Versión actual de la app: **1.67.1** (11 de diciembre de 2026). La versión también va en el distintivo de arriba del `README.md` (`pruebas/readme_version_t.py` revisa que coincida con el `CHANGELOG.md`).

**Acceso en celular (v1.67.0, pedido del usuario con la imagen de la app de un banco como guía de acomodo):** en ≤640 px el acceso es: logo, «Procesos y Operaciones» (`.aue2`), título; en medio un teléfono inclinado (`phoneView`, `.aph`) con la pantalla de inicio de Modo piso dibujada (sigue el tema); abajo el saludo según la hora (`auHola`, `.aug`), «Iniciar sesión» con un enlace al lado (`.aus`: «Instalar la app» o «¿Olvidaste tu contraseña?») y el flujo con íconos (`.auq`). `.aut` es `display:contents` en celular y el orden lo pone `order`. Tablet y computadora siguen con la vista previa `.mk` y, **desde la v1.67.1 (usuario: «también incluye el phone mockup en desktop»)**, el mismo teléfono delante: en computadora abajo a la izquierda de la vista previa, en tablet arriba a la derecha junto al título (no debe tapar el título ni «Iniciar sesión»: `v167_t`). El teléfono es **un solo** elemento con `transform` (nada de `preserve-3d`, ver v1.38.3); si cambias los textos de `pisoHome`, cámbialos también en `phoneView`.

**Packing list con formato de exportación (v1.66.0, pedido del usuario con la imagen de un «Export Packing List»):** `pdfEmpaque` usa `PdfRep({pk:1})` (encabezado con título grande, cápsula de maquila y logo a la derecha; marco azul marino) y `pkOrd`: `R.bar` (Orden | Embarque), `R.ship` (consignatario + Notas), dos `R.grid` con los datos de la hoja (Formato 06), `R.tallasL` (leyenda en un renglón) y la tabla de lo que se embarca (talla, pedidas, empacadas, piezas, kg c/u, peso bruto, tarimas y cartón; total = `ordG`), detalle por hielera, tinas de origen y `R.sign` (Comentarios + «Empacado por»). Con un consignatario cabe en 1 hoja: si agregas algo, revisa que siga cabiendo. No vuelvas a poner los recuadros grandes de colores en el packing list. **Todos los PDF usan este formato** (pedido del usuario al aprobarlo): el encabezado y el marco salen de `PdfRep` para todos, `R.stats`/`R.kv` dibujan con `R.grid`, `R.tallas` es la leyenda de un renglón y `consBlock` usa `R.ship`; lo nuevo en un PDF usa estos bloques.

**Paleta PROPESA (v1.65.0, pedido del usuario):** capa «v1.65.0 · Paleta PROPESA» al final del `<style>` (tokens `--px-*`, `docs/BRAND.md` §0c): Deep Navy `#102C46` en títulos y menú lateral, Industrial Blue `#087FA8` en lo que se toca y lo elegido, fondo Cool Gray `#E9F0F5`, tarjetas blancas, amarillo `#D6A72C` = pendiente (texto en `--px-yel-ink`), verde azulado `#168875` = completo y agua del 3D. Menú lateral: en claro, panel blanco con logo y textos azul marino (el usuario rechazó el menú azul marino en claro); en oscuro, panel azul marino. No pongas amarillo puro como texto sobre blanco.

**Liquid Glass (v1.64.0, pedido del usuario; plan `claude/PLAN_LIQUID_GLASS_v1.64.0.md`):** materiales en capas con tokens `--g-*` (fondo, tarjeta, pozo, flotante, aviso; `docs/BRAND.md` §0b), al final de la capa iOS. **Solo lo flotante desenfoca** (barra, dock, menú lateral, teclado, menús); las tarjetas no (detrás solo hay fondo liso y costaría en el iPad). En `lite` nada desenfoca. Oscuro = azul marino/carbón (`#0B1220`), no negro. Con el teclado abierto a un lado, el recuadro de hieleras/tinas sigue por debajo del teclado (`.kpw:not(.kpoff)>.kpmain>.scbox`, margen negativo) y `scShow` evita que la activa quede bajo el teclado: no vuelvas a dejar ese hueco vacío (pedido del usuario).

**Diseño iOS (v1.63.0, pedido del usuario; plan `claude/PLAN_DISENO_IOS_v1.63.0.md`):** la app se ve como una app de Apple. La capa está al final del `<style>`, entre las marcas «v1.63.0 · capa iOS» (tokens `--ios-*` en `docs/BRAND.md` §0). Todo lo nuevo usa esos tokens: secciones blancas sin marco sobre `#F2F2F7`, cápsulas, campos con relleno gris, vidrio **solo** en lo que flota (nunca en el contenido), azul de la marca solo en la acción principal y lo elegido. En celular hay barra de pestañas (`tabBar`; no sale en `TABNO`: `empacar`, `rtin`). El menú lateral mide lo mismo que antes (248/184 px): si lo ensanchas, el teclado de Empaque se va abajo de las hieleras en iPad. En la capa **no uses `:has` ni `gap` en flex del teclado** ni cambies tamaños que ya pone una regla `@container` (en el iPad viejo la capa CPX los vuelve más fuertes y se ve distinto: `ipad_viejo_t`). Se quedan con la marca: barra azul marino de Modo piso, acceso y pantalla de carga.

**Tinas (v1.60.0, pedido del usuario):** las tinas de verdad **no tienen número**; en pantalla se llaman por su lugar en el tanque («T2 · tina 3», `tnNm`). Cada tanque: 30 de base y hasta 47 (`TNT`, `TNX`; las extra usan lugares internos después de 180). En Recepción **solo se ve lo que se está usando** (lo de esta recepción + una vacía). **Empaque (vista completa) enseña otra vez todas las hieleras pedidas desde la v1.60.1** (el empacador a veces va adelante: piso en la 9, le dictan la 15); **desde la v1.61.0 Modo piso también** (columnas de 10 en el recuadro `#hlscr`). **Guardar nunca se detiene por una tina u hielera a medias**: se guardan las completas y la de a medias queda en rojo. En el 3D cada tina lleva **dos listones: proveedor (`pvCol`, color en Catálogos → Proveedores) y talla** (la Chica, blanca, sin listón). No vuelvas a enseñar las 180 tinas. **Las hieleras se guardan en orden** (`pkAuto` solo guarda la fila 0; `addall` guarda hasta el primer hueco): una que se llena adelantada espera escrita en su lugar, porque el número de la hielera es su orden al guardarse.

**Débiles en tinas (v1.62.0, pedido del usuario; plan `claude/PLAN_DEBILES_v1.62.0.md`):** la débil se pesa en su tina con el botón morado «Débil» (`DBI`=99 en `rtZs`, clave `DEB`='deb'; **no es talla del catálogo**: no entra a `S`, ni al saldo por talla, ni se empaca, ni sale en la hoja de compradores). Respuestas del usuario: la débil **sí cuenta en los kilos recibidos**; al recuperarse **se vuelve a pesar** y lo que falte es **merma**; la muerta del proveedor va a la **mortalidad del lote**, la de PROPESA **aparte**; la campana avisa a los **2 días** sin revisar (`DBDAYS`). Movimientos en `ST.TS` con `k`: 'd' se debilitó (débil de PROPESA, `p:1`, doble morado en el 3D), 'r' recuperada (a una tina nueva con su talla `z`), 'm' muerta, 'x' merma, 'v' revisada sin cambios (no mueve kilos). Saldo: la recuperada del proveedor entra como RECEPCION de su talla; «Se debilitó» sale como DEBIL negativo y la recuperada de PROPESA regresa como DEBIL positivo. `calc` suma a lo recibido la débil del proveedor (sin la recuperada), a lo esperado la débil que sigue en tinas, y a la mortalidad la muerta + merma del proveedor. Lote → Tinas → «Débiles» (`debCard`, «Revisar», «Se debilitó…»). La casilla vieja «Langosta débil (kg)» solo sale si la recepción ya la traía. **v1.62.1:** Mortalidad final trae la débil de PROPESA como renglón aparte (`debPRows`, `debPCard`, también en el PDF). **v1.62.2 (usuario: «solo del cliente»):** en las otras maquilas (`MQ`≠1: Abel, David, Luis Arce) la débil que se debilitó en la planta es **pérdida del cliente** de esa maquila: se llama «débil en planta» y Mortalidad final/PDF dicen «Débil en planta (pérdida del cliente)». Los textos salen de `dbPM`/`dbPL`/`dbPH`; no vuelvas a escribir «de PROPESA» fijo en lo de débiles.

**Correos solo en su etapa final (v1.61.0, pedido del usuario):** «el correo debería ser la versión final del empaque, sin errores» · «en toda la app cualquier correo solo se mande en su etapa final; no quiero recibir correos con su PDF con valores incompletos». `mlNR(k,arg)` dice qué le falta a cada PDF (Formato 02: sin tinas en rojo, con hora final, temperaturas y sin avisos «Revisa este dato»; packing list: todas las hieleras, ninguna sin piezas/color y la hoja de empaque completa; informe de embarque: embarque cerrado y sus packing list listos; temperatura: con lecturas). El borrador no deja enviar si falta algo (aviso con «Completar ›», `mlFix`), «+ Agregar PDF» solo ofrece los listos y «Enviar solo» no manda. El correo de «Empaque terminado» se abre cuando hieleras **y** hoja quedan completas (lo último que pase); el de «Recepción terminada» cuando la recepción queda lista (`mlRecChk`, `MLW`); una vez por paso (`mlHad`, `MLFIRED`); el de embarque al cerrar. **Cerrar el embarque pide la hoja de empaque completa** (cambia la decisión del 26/oct «solo pregunta»; `f6Go` lleva a la hoja). No vuelvas a abrir un correo con datos a medias.

**Correo con la marca (v1.61.0, pedido del usuario, gratis en Resend):** `api/send-email.js` arma el HTML (`mailHtml`: franja azul marino con `email-logo.png` de app.propesa.org, línea cian, paso y maquila, título, «Dato: valor» en tabla, adjuntos, botón «Abrir PROPESA-APP», pie con la razón social) y manda también el texto. La app manda `html:{paso,maquila,msg,pdfs,buscar}`. Firma: «Enviado por Admin el 29 de Noviembre, 7:37 p.m. desde PROPESA-APP.» (`mlFecha`; las firmas viejas guardadas se cambian solas, `MLSIG0`). Plan gratis de Resend: 100 correos al día, y cada destinatario (Para, CC, la copia al archivo) cuenta. Remitente `PROPESA <informes@propesa.org>` (dominio verificado). Si cambias el logo, vuelve a sacar `email-logo.png` (260×120, blanco sin fondo).

**Packing list en 1 hoja (v1.61.0, pedido del usuario):** con un consignatario, el PDF de una orden cabe en una hoja hasta 40 hieleras y 30 tinas: datos de la hoja en 4 columnas, sin la tabla de hieleras por talla (ya van en los recuadros de arriba) ni la tabla del empaque, y «Tinas de origen» compacta (`pdfTin(R,lots,1)`). El informe de embarque no cambia.

**Producto y empaque (v1.60.1, pedido del usuario):** en la línea de la orden, kg de producto, peso por hielera llena, tarimas y cajas van en un solo plegable (`fold('ln-emp')`) con su resumen (`empSum`); son casillas para escribir con «Ej.» (los kg ya no son lista; vacío = `pesoStd().p`). Empaque: **columnas de 10 de arriba abajo en todas las pantallas** (el usuario: «hieleras should list in columns not rows»; ya no hay renglones 1 2 / 3 4 en tablet), angostas (`minmax(10rem,14rem)`), sin estirarse. No vuelvas a poner los kg como lista ni las cuatro casillas sueltas.

**Peso por hielera llena (v1.59.0, pedido del usuario):** la línea de la orden puede llevar `bw` (kg de la hielera ya llena: hielera + gel + producto, ej. 19.5 si se pesaron). Si está, reemplaza esos tres renglones del peso bruto (`lnC`); tarimas y cartón se suman igual y los kg netos no cambian. Vacío = la fórmula de siempre. Se edita en la orden y desde «Cambiar peso ›» de la hoja de empaque.

**PDF y colores (v1.59.0, pedido del usuario):** en una tabla, **siempre que salga un color sale también su rango de peso** (`rcNR(k)` = «Rojo 651-850», `zhN(i)` = «Mediana 651-850»). Las columnas de talla van pálidas (fondo `pdfTint`, letra oscura, franja del color abajo) para no robar la atención a los recuadros de arriba. En el packing list, números generales y tallas van en un solo renglón (`R.tallasN`).

## Qué es

**PROPESA — Procesos y Operaciones** es la aplicación web de PROPESA (Proveedor del Pescador S.A. de C.V., Ensenada, B.C.), que exporta langosta roja viva a China por avión. Ese es el nombre oficial del producto: no la llames «plataforma marítima» ni nada parecido en pantallas, metadatos ni documentos.
Sigue cada lote por este flujo, que **no se cambia sin permiso del usuario**:

**Recepción → Órdenes → Empaque → Embarque**

(«Entrada» se llama **Recepción** desde la v1.42.0, y se registra **por tinas**: ver `docs/DICCIONARIO.md`.)

## Regla principal de trabajo: plan → aprobación → pruebas (v1.39.0, pedido del usuario)

1. **Primero el plan:** antes de cambiar algo mediano o grande, di qué vas a cambiar, pantalla por pantalla, y **espera su «aprobado»**.
2. **Las pruebas cuestan tiempo:** no corras pruebas antes de que apruebe. Mientras construyes, corre **solo las de lo que tocaste**: `sh pruebas/correr_todo.sh ajustes_t menu_t …`. La corrida completa va **una vez al final**.
3. Si el usuario pide algo a media ronda, se suma al plan sin volver a empezar.

## Ley de Hick y Ley de Fitts (v1.39.0, «actualización Ley de Hick», pedida por el usuario) · aplica a TODA pantalla nueva o cambiada

Lo que el usuario quiere evitar: pantallas llenas, no poder regresar, quedar bloqueado sin poder editar, pantallas sin fin, menús dentro de menús, el botón importante escondido.

**Hick (menos opciones a la vista = decide más rápido):**
- **Una acción principal por pantalla** (azul, `.btn`), arriba en el encabezado (`guide()`); lo demás discreto (`.btn.q`) o plegado (`fold()`).
- **Agrupa y acorta:** máximo ~7 opciones juntas; si hay más, en grupos o pestañas. Nada de menús anidados: todo a un toque desde su pantalla.
- **Siempre se puede regresar:** «‹ Atrás» en la barra (`bkBtn()`/`goBack()`); regresa con lo escrito y el lugar de la pantalla (`SNAP`). No pongas «‹ Volver a…» dentro de la página.
- **Nunca bloquear:** si algo no se puede editar, la pantalla dice por qué y lleva al paso que lo arregla (ej. lote sin entrada → tarjeta `#nejoin` con «Crear su entrada» / «Conectar»).
- **Sin avisos de más:** los pendientes van en la campana; el Centro de operaciones no los repite (el usuario lo pidió).
- **Pantallas con fin:** lo de consulta va plegado al final; listas cortas con «Ver historial».

**Fitts (botones grandes y a la mano; video que compartió el usuario):**
1. La acción principal es grande (≥ 48 px; en Modo piso ~60) para tocarla sin mirar.
2. En tablet y celular la acción principal de la pantalla va abajo, donde están los pulgares: clase `.btn.thumb` (fija abajo; en celular a todo lo ancho).
3. En una lista **toda la fila se toca** (`<tr data-row="pantalla:id">`); los botones de la fila siguen funcionando.
4. **Eliminar lejos de guardar:** `.btn.dq` (texto rojo con bote de basura, sin fondo, al final de la fila de acciones); confirmar dice qué se borra («¿Eliminar el lote X?» → «Sí, eliminar lote» / «No»).
5. Lo que más se toca es lo más grande y lo más cerca.

**Herramienta, no asistente (v1.33.0, decidido por el usuario):** el flujo dice cómo se conectan los datos, no en qué orden se captura. **Desde la v1.39.0 la vista completa abre en el «Centro de operaciones»** (Panel + Formatos juntos, **centro de mando, no otro menú**: 4 números que se tocan → planta 3D → plegados; **sin cuadrícula de accesos a los módulos** (para eso está el menú) **ni lista de avisos** (para eso está la campana); el logo siempre lleva ahí; la maquila se cambia con su propio botón «PROPESA ▾»); el menú no lleva números ni «Siguiente paso». No vuelvas a forzar empezar por la Entrada.

**Pantallas limpias (v1.34.0, decidido por el usuario):** cada sección abre con `guide()` = título, una línea y la acción principal arriba; PDF y correo son botones discretos (`.btn.q`). Lo secundario va en `fold()` (plegable que recuerda si quedó abierto). No vuelvas a poner recuadros azules de explicación ni tarjetas «Archivo de este paso».

**Detalles ordenados (v1.35.0, decidido por el usuario):** en Orden, Embarque y Lote primero va lo que se hace o se corrige; PDF/correo/eliminar en el encabezado; formularios largos que no siempre tocan (Hoja de empaque, indicaciones, pesos, temperatura del lote) plegados con su estado en el renglón, y los avisos rojos abren el plegable. Administración va en pestañas (`ADT`, `go('admin:cat')`).

**Textos de formularios (v1.36.0, aprobado por el usuario):** el error de un campo va **junto al campo** con `fail(texto, idDelCampo)` (o `ferShow(id, texto)` sin redibujar); nunca en un aviso flotante que se va ni repetido en otro formulario. Una talla se llama «Chica · 0-650» en pantalla (`szNR(i)`, `szLb(i)`); los rangos del papel solo en el PDF. El tanque se llama «T1». Nada peligroso viene elegido (tipo de movimiento, rol, a. m./p. m.). Ejemplos con «Ej.».

**iPad viejo (v1.37.0, pedido del usuario):** se usa sobre todo en un iPad mini viejo; tiene que correr desde **iOS 12 (Safari 12)**. En el JavaScript **no uses `??` ni `?.`** (deja la app en blanco en iOS 12–13; usa `(a!=null?a:b)`) ni `.at()`, `replaceAll`, `structuredClone`, `dateStyle`; las descargas van con `saveBlob()`. En el CSS, **cada `color-mix()` lleva antes un color fijo `var(--cm-…)`**, nada de `inset:` y `position:sticky` con `-webkit-sticky`. `@container`, `:has`, `:is`, `:focus-visible`, `clamp()` y `gap` sí se pueden usar: la capa `CPX` los resuelve en el iPad viejo (ver `docs/ARQUITECTURA.md` → «iPad viejo»). `pruebas/ipad_viejo_t.py` lo revisa.

**Empaque = llenar hieleras (v1.48.0, diseño del usuario; v1.57.0: las hieleras llenan la pantalla):** arriba, avance y lotes | tarima actual chica **encima del teclado y de su ancho**, en la misma tarjeta; debajo, todas las hieleras **a todo lo ancho hasta el teclado** (el usuario dibujó el recuadro; antes la columna de la tarima quedaba vacía a la izquierda) en columnas fijas de 10 numeradas de arriba abajo (pantalla y PDF, como las tinas); el teclado se abre a un lado de las hieleras (en celular, abajo) sin taparlas y se cierra con ✕; «Guardar hieleras» en la barra fija de abajo. No vuelvas a poner la tarima grande arriba de las hieleras. **Recuadro que se desliza (v1.57.0, pedido del usuario):** si las columnas de tinas (Recepción) o de hieleras no caben junto al teclado, van en un recuadro (`.scbox` > `.hsc`, `scShow`) que se desliza de lado, con flechitas en la orilla y que se mueve solo a la tina u hielera activa; nunca se aplastan (tinas mínimo 7.5rem por columna). **Desde la v1.60.1 (pedido del usuario) van en columnas de 10 de arriba abajo en todas las pantallas** (se quitaron los renglones 1 2 / 3 4 de la v1.52.0 para tablet); las columnas son angostas y no se estiran: no vuelvas a dejar que una hielera ocupe todo el ancho.

**Correos (v1.49.0, pedido del usuario):** Administración → Correos (solo Administrador) decide qué PDF se manda en cada paso, a quién (contactos, grupos, usuarios o correos escritos a mano), con qué asunto y mensaje, y cuándo (solo con el botón / abrir el borrador para revisar / enviar solo). «Enviar por correo» siempre abre el borrador (`mlCompose`) para revisarlo como en Gmail. Temperatura no se manda sola (el usuario lo pidió). Un contacto con maquila solo recibe lo de esa maquila. `api/send-email.js` solo manda con sesión de Administrador o piso.

**Un correo por paso con varios PDF, y Gmail como archivo (v1.50.0, pedido del usuario):** cada paso tiene sus PDF marcados (`MLPK`/`MLPD`, casillas en Administración → Correos) y el modo «Apagado» (sin borrador ni botón de correo). Todo correo lleva copia oculta al archivo (`mlArch`, por ahora conectandoensenada@gmail.com, editable). Los PDF no se guardan en la base: viven en Gmail. La app solo anota un renglón por correo en `ST.O` y lo enseña en el plegable «Correos enviados» del lote y de la orden, con «Ver en Gmail ›»; si no salió, queda en rojo con «Reintentar» y avisa la campana. No vuelvas a guardar PDF ni el texto de los correos en la base.

**Planta 3D (v1.53.0, pedido del usuario):** el inicio de Modo piso lleva **solo los accesos rápidos**; la planta 3D y la info de tanques van en el botón «Tanques» (ruta `ptq`, `pisoTq` = `inicio(1)`: el mismo Centro de operaciones, con los números llevando a las pantallas de piso; v1.55.0), después de Temperatura. La planta siempre va en su plegable (`tqFold`), en el Centro y en ese panel. No vuelvas a poner la planta ni info de tanques en el inicio de Modo piso.

**Modo piso, encabezado (v1.58.0, diseño del usuario con imagen):** barra azul marino: logo | título de la pantalla y debajo la maquila («PROPESA ▾», la cambia) | campana, Ajustes, perfil. Debajo, una franja clara con «Modo piso» y «Vista 3D» (lleva a `ptq`); **desde la v1.64.4 sin la forma de pestaña de fólder** (el usuario: «quita la forma de pestaña de folder»): renglón recto a todo lo ancho, no la vuelvas a poner. En celular, en las subpantallas va «‹» en lugar del logo. Las tarjetas del inicio (`ptile`, clase `ptl`) llevan flecha › a la derecha; en celular van en renglón (ícono | texto | flecha). **Desde la v1.64.3 (pedido del usuario: «que combine con el tema iOS»)** la franja va rellena de `--g-base` con línea fina abajo, y adentro un grupo de barra de iOS (`.pgrp`): cápsula de pozo con «Modo piso» + interruptor, línea fina y «Vista 3D» con letra azul y su ícono sin círculo; en Tanques, «Vista 3D» es la lente azul llena. Mismos textos y lugar. No toques las tarjetas de clientes de Empacar (`.pt.pk2`) con reglas de `.pt` sueltas.

**Auditoría UI/UX (v1.58.0):** el CSS tiene que tener las llaves cuadradas: una «}» de más hacía que la capa CPX del iPad viejo dejara de leer el resto de la hoja (`pruebas/css_llaves_t.py`). En celular la barra de arriba lleva lupa (`.sqb`, `SQO`) y el nombre de la sección en su propio renglón. Las tablas que no caben se pueden enfocar y se desvanecen a la derecha (`tbAll`). Botones de 44 px también en computadora. El aviso flotante sale siempre arriba.

**Inventario (v1.54.0, pedido del usuario):** no va en el menú lateral; es el plegable `ct-inv` del Centro de operaciones (`invPage(true)` da la tabla). La ruta `inventario` solo queda para equipos viejos y abre el Centro con ese plegable abierto.

**Semanas (v1.51.0, pedido del usuario):** menú → Control → «Semanas» (`semanas()`, `wkAll`): una tarjeta plegable por semana (lunes a domingo) con recepciones, órdenes, embarques, correos y «Ver en Gmail ›», y los pendientes que llevan a donde se resuelven. Empezar una semana **no borra nada**: no agregues un botón de «reiniciar» ni borres datos por semana. No guarda datos propios.

**Maquilas (v1.19.0):** cada maquila (PROPESA, Abel, David, Luis Arce) guarda aparte sus datos; `ST` es la maquila abierta y `STX` las demás (ver `docs/DATOS.md`). Todo lo nuevo que sea de la operación va dentro de la maquila; lo de la empresa o lo físico (usuarios, proveedores, consignatarios, tanques) se comparte en `SHF`. **Desde la v1.40.0 las maquilas están fuera del programa** (usuario: «no agregar ni quitar maquilas»): no hay pestaña Maquilas ni botones para agregarlas, ocultarlas o renombrarlas; se dan de alta a mano en la base (`docs/SUPABASE.md` §10). No los vuelvas a poner.

**Eliminar en Catálogos (v1.40.0, aprobado por el usuario):** tallas, proveedores, especies, consignatarios y destinos se pueden eliminar **solo si nunca se usaron en ninguna maquila** (`cdUse`); si ya se usaron, la confirmación dice en qué y ofrece «Ocultar». Tallas y consignatarios van por posición: al borrar uno, `cdDel` recorre lo guardado detrás (z de líneas y embarques; `cons`, `sh`, `_sh` y `ST.CC` en todas las maquilas). Si agregas otro dato guardado por posición de talla o consignatario, agrégalo también a `cdUse` y `cdDel`.

**Mortalidad final va aparte** (decidido por el usuario el 16/oct/2026): no es un paso del flujo; se calcula sola con el conteo final de cada lote y las vivas al llegar de cada envío, y se revisa cuando se necesite (menú → «Revisión»).

La usan en tablet personas de piso con poca experiencia técnica (manos mojadas, guantes, poca luz), y también se consulta en computadora y celular.

## Cómo hablar con el usuario

- **Siempre en español**, tuteando, con palabras sencillas. El usuario escribe en español con algo de inglés; contesta en español.
- No es programador: explica resultados, no código. Nada de jerga (`localStorage`, `render`) en lo que le dices, salvo que él la use.
- Mensajes cortos: qué cambió y qué sigue.

## Lee esto en este orden

| Archivo | Para qué |
|---|---|
| `docs/PRODUCTO.md` | El negocio: flujo, glosario, reglas, roles. **Empieza aquí.** |
| `docs/DICCIONARIO.md` | Las palabras de la app (Recepción, tanque, tina, talla, muerta, despatada…): úsalas igual en pantallas, PDF y documentos |
| `docs/UX.md` | Cómo debe sentirse la app: principios, Modo piso, avisos, lo que el usuario pidió y lo que rechazó |
| `docs/BRAND.md` | Colores, logo, tipografía, íconos, colores de talla y categoría |
| `docs/ARQUITECTURA.md` | Cómo está hecho el código: rutas, eventos, funciones, rendimiento, PDF |
| `docs/DATOS.md` | Modelo de datos `ST`, migraciones, respaldo |
| `docs/DECISIONES.md` | Decisiones tomadas y por qué (no las deshagas sin preguntar) |
| `docs/ROADMAP.md` | Preguntas abiertas y lo que sigue |
| `docs/PRUEBAS.md` · `docs/SEGURIDAD.md` · `docs/SUPABASE.md` | Calidad, seguridad y la base compartida (Supabase, conectada desde la v1.4.0) |
| `docs/FLUJO_DE_TRABAJO.md` | Cómo trabajar: un cambio a la vez, comandos del plugin agent-skills, publicar |
| `docs/HISTORIAL.md` | Bitácora completa, ronda por ronda |
| `docs/referencias/` | Formatos en papel (PDF) y documentos que el usuario compartió |

`index.html` es **la fuente de verdad**. Si un documento contradice el código, gana el código: corrige el documento.

## Reglas que no se rompen

1. **No cambies el flujo, los textos de pantalla, ni el layout** sin confirmarlo con el usuario. Mejora; no rediseñes.
2. **Un cambio a la vez**, con su prueba, y avisa qué cambió.
3. **No inventes reglas de negocio.** Si falta un dato, pregunta (ver `docs/ROADMAP.md` → Preguntas abiertas).
4. **La app ya usa Supabase** (proyecto `propesa_bc`, ver `docs/SUPABASE.md`): todos los equipos comparten los datos. **No cambies el esquema, las reglas de seguridad ni la función `usuarios` sin preguntar**, y no conectes otras cuentas del usuario (correo, Drive…) sin que lo pida. Las pruebas nunca tocan la base real: usan `pruebas/supabase_falso.py` o el modo local.
5. **Sin dependencias ni paso de compilación.** Todo vive en `index.html` (HTML + CSS + JS vanilla, la conexión con Supabase está hecha a mano con `fetch`). Las únicas excepciones son `api/despierta.js`, la tarea diaria de Vercel que mantiene despierta la base, y `sw.js`, el service worker mínimo que deja instalar la app (v1.12.0); ninguno usa librerías. **Única librería: flatpickr 4.6.13 (MIT), pegada dentro de `index.html`** para el calendario de las fechas (v1.42.0, el usuario pidió usar una que ya existiera); su licencia está en `docs/terceros/flatpickr-LICENSE.md`. No agregues otra sin preguntar. Nada de CDN ni fuentes externas; el único dominio externo permitido en la CSP es el de Supabase.
6. **Escapa todo texto del usuario con `E()`** antes de meterlo en HTML. **Después de cambiar `index.html`, corre `python3 -I pruebas/csp_hashes.py --escribir`** (v1.55.2: la CSP solo deja correr los `<script>` cuya huella está en `vercel.json`; si no, en Vercel la app queda en blanco). Nada de `onclick=`/`onload=` en etiquetas. Toda columna nueva de la base lleva su revisión en `WN` (si no, la app la ignora: `KEYOK`/`wnorm`).
7. **Cualquier cambio a la estructura de `ST` lleva migración**, su limpieza en `cleanST()` **y su lugar en `WN` / `encodeST` / `decodeST`** (lo que no esté ahí no se comparte entre equipos). Los ids nuevos se hacen con `uidN()` / `uidS()`, nunca con contadores ni `max+1`.
8. **No borres lo que el usuario escribió** cuando hay un error (`renderKeep` / `fail`).
9. **Los avisos rojos siempre llevan a donde se resuelven** (botón o chip con destino).
10. **Accesibilidad:** objetivos táctiles de 44 px o más (48 px en botones, ~60 px en Modo piso), contraste AA, foco visible, campos de captura de 16 px o más.
11. Nada de rastros de demo: no metas usuarios, contraseñas o datos de ejemplo en la app. Los datos de prueba viven solo en `pruebas/`.
12. Después de cada sesión, actualiza `CHANGELOG.md`, `docs/HISTORIAL.md` y el documento de `docs/` que corresponda.

## Comandos

```bash
python3 -m http.server 8765                 # servir en http://localhost:8765
# (o doble clic al .html: desde la v1.55.1, abierto como archivo es una copia de prueba en modo local, FILEMODE)
sh pruebas/correr_todo.sh                   # TODAS las pruebas (*_t.py + e2e), en paralelo; debe terminar en «TODO BIEN». Solo al final de la ronda
sh pruebas/correr_todo.sh hick_t menu_t     # solo las de lo que tocaste (lo normal mientras construyes)
J=1 sh pruebas/correr_todo.sh               # una por una (si el equipo es lento)
python3 -I pruebas/rendimiento_t.py         # rendimiento con un año de datos
node pruebas/accesibilidad.mjs pruebas/datos/backup.json   # Lighthouse (npm i lighthouse puppeteer-core)
```

Revisar la sintaxis del JavaScript sin navegador:

```bash
node -e "const s=require('fs').readFileSync('index.html','utf8');const re=/<script>([\s\S]*?)<\/script>/g;let m;while(m=re.exec(s))new Function(m[1]);console.log('ok')"
```

**Carpetas de pruebas (v1.59.0, pedido del usuario):** la página de GitHub no deja subir más de 100 archivos a la vez, así que ninguna carpeta debe pasar de ~90. Las pruebas generales y las herramientas van en `pruebas/`; las de cada versión (`vNNN_t.py`) en `pruebas_versiones/` (para llegar a `pruebas/datos` y `recep.py` usan `os.path.join(raíz, 'pruebas')`). `correr_todo.sh` corre las dos carpetas. **Entrega siempre el zip completo** (el usuario no quiere zips por partes).

Las pruebas usan Python 3 + Playwright con Chromium. Si `correr_todo.sh` ya levantó un servidor en el 8765, no lo mates con `pkill -f "http.server 8765"` desde la misma línea de comando: el patrón coincide con tu propia shell.

## Antes de dar algo por terminado

- [ ] Plan aprobado por el usuario antes de probar; pruebas de lo tocado durante la ronda y `sh pruebas/correr_todo.sh` → TODO BIEN una vez al final (agrega pruebas para lo nuevo; un archivo `*_t.py` nuevo entra solo a la corrida).
- [ ] Revisado en 390, 768 (iPad mini), 820 y 1440 px, y con texto «Muy grande» (20 px): sin desbordes.
- [ ] `ipad_viejo_t.py` en TODO BIEN (se ve y funciona igual en el iPad viejo).
- [ ] Tema claro y oscuro.
- [ ] Sin errores en consola; sin violaciones de la CSP; `python3 -I pruebas/csp_hashes.py --escribir` corrido y `csp_hashes.py` en TODO BIEN.
- [ ] Documentación y `CHANGELOG.md` al día; versión subida si aplica (constante `APPV` en `index.html`: la usan el menú del perfil y Administración).

## Entregables de cada ronda

El usuario descarga un zip y lo sube él mismo a GitHub; Vercel publica desde `main`. Entrega siempre:
`propesa-procesos-y-operaciones.zip` (esta carpeta completa, sin `__pycache__`), `PROPESA_Procesos_y_Operaciones.html` (copia de `index.html`) y, si cambió, el manual de usuario.
