# Cambios

## 1.67.1 · 11 de diciembre de 2026 · El teléfono inclinado también en computadora y tablet

- Pedido del usuario al aprobar la 1.67.0: «porfavor también incluye el phone mockup en desktop». El mismo teléfono inclinado del celular (pantalla de inicio de Modo piso, claro u oscuro según el tema) va ahora **delante de la vista previa de siempre**.
- **Computadora (≥900 px):** abajo a la izquierda de la vista previa, entre el texto y la planta 3D: tapa parte del menú de la vista previa y deja ver la planta y los números. No toca el título ni «Iniciar sesión».
- **Tablet (641–899 px):** arriba a la derecha, en el espacio libre junto al título.
- Lo demás del acceso no cambia (textos, botón, cajón del correo y la contraseña). Revisado en 768, 820, 1180, 1440 y 1920 px, claro y oscuro, y en el iPad viejo (`ipad_viejo_t`).

## 1.67.0 · 10 de diciembre de 2026 · Acceso en celular con el teléfono inclinado

- Pedido del usuario (con la captura de la pantalla de entrada de la app de un banco, como guía de acomodo): «I want my propesa app mobile login screen to look like this one. I like the angled phone mockup showing the app inside with the login buttons under it». Solo en celular (≤640 px); tablet y computadora siguen igual. Colores, textos y marca de PROPESA (nada del banco).
- **Arriba:** logo, la línea «Procesos y Operaciones» en cian con letras espaciadas, el título de siempre y su línea.
- **En medio:** un teléfono inclinado (marco oscuro con grosor y botones de lado) con la **pantalla de inicio de Modo piso** adentro: barra azul marino con logo, «Inicio · PROPESA ▾», campana, Ajustes y perfil; «Vista 3D»; «¿Qué vas a hacer?» con «Empacar hieleras», «Registrar recepción», «Cerrar embarque», «Conteo final»… Se desvanece abajo, como en la referencia. Es un dibujo fijo (no usa datos de nadie) y sigue el tema claro u oscuro.
- **Abajo:** saludo según la hora del equipo («Hola, buenos días / buenas tardes / buenas noches»), «Iniciar sesión» en cápsula blanca con un enlace al lado («Instalar la app» si no está instalada; si ya lo está, «¿Olvidaste tu contraseña?», que avisa que la pide al Administrador) y el flujo Recepción → Órdenes → Empaque → Embarque con sus íconos (no se tocan).
- El cajón con el correo y la contraseña no cambia. En pantallas bajas (menos de 700 px) se quitan la línea de abajo del título y el flujo para que todo quepa sin desplazarse.
- Un solo elemento inclinado (sin capas 3D) para no repetir el problema de la pantalla gris de la v1.38.3. Al abrir entra con un movimiento corto, que se apaga con «menos movimiento».
- Pruebas: `pruebas_versiones/v167_t.py` (nueva) y las del acceso (`acceso_t`, `vista_previa_t`, `v1642_t`, `hick_t`, `ipad_viejo_t`, `csp_t`).

## 1.66.0 · 5 de diciembre de 2026 · Packing list con formato de exportación

- Pedido del usuario (con la imagen de un «Export Packing List»): «make the final pdf look more like this example. and also go over it with the apple design plugin». Solo cambia el PDF del packing list (`pdfEmpaque`); los datos, los correos y las demás hojas no cambian.
- **Encabezado:** «Packing list» grande a la izquierda con la maquila en una cápsula azul marino, la razón social, dirección, teléfono y correo debajo, y el logo a la derecha con «Formato 06 · Orden de empaque …» y «Generado: …». Marco azul marino alrededor de la hoja, como el ejemplo.
- **Orden y embarque** en un renglón «Etiqueta: valor»; **Consignatario** (nombre, dirección, contacto, ID fiscal, destino) con el recuadro **Notas** a la derecha («Al referirse a este embarque, mencione la orden y la fecha de empaque.»). Con varios consignatarios, un renglón por cada uno.
- **Datos de la hoja de empaque** en dos renglones con encabezado azul marino: fecha de empaque, horas, temperatura del producto, tanque y temperatura; placas, chofer, teléfono, tanques de origen y especie.
- **Tabla de lo que se embarca** (en lugar de los recuadros de colores): No., descripción (talla · color con su rango), hieleras pedidas y empacadas, piezas vivas, kg por hielera y peso bruto; luego tarimas y cartón. El total es el peso bruto de la orden. La leyenda de tallas (color y gramaje) queda en un renglón encima.
- Detalle por hielera (3 columnas hasta 30 hieleras, sin bloques vacíos) y tinas de origen con títulos de sección; al final **Comentarios** (evaluación y observaciones) y **Empacado por** con su línea de firma.
- **Revisión con la guía de diseño de Apple (apple-design):** jerarquía de letra en tres niveles (título 24, secciones 10, datos 8.5–9.5), todas las orillas en la misma línea, el azul marino solo para la estructura y el rojo solo para lo que falta, el rango en cursiva más oscuro (contraste 4.5:1 sobre el rosa de Mediana, antes 2.9:1) y «Notas» al nivel de los demás títulos.
- Sigue cabiendo en una hoja con un consignatario (probado con 28 hieleras y 23 tinas).
- **Todos los PDF con el mismo formato** (usuario, al aprobar: «aprobado. también quiero que el de empaque de hieleras y recepción y todos los demás tengan el mismo estilo o formato»): recepción (Formato 02), registro de recepción, órdenes, informe de embarque, camión, temperatura, mortalidad y las hojas de control llevan el mismo encabezado (título grande, cápsula de maquila, logo a la derecha), el marco azul marino, los números generales y los datos en renglones con encabezado azul marino (`R.stats` y `R.kv` ahora usan `R.grid`), la leyenda de tallas en un renglón (con nombre del color) y el consignatario como en el packing list (`consBlock` = `R.ship`). En Órdenes, la tabla de tallas ya no pinta la celda completa del color: va pálida con «Mediana · Rojo 651-850», como el packing list. Mismos datos y mismas hojas por PDF.
- Sin «Paso N» en los PDF (usuario: «remove Paso 4 from the final pdf»): el subtítulo del encabezado ya no dice «Paso 1/2/3/4 · …» (Registro de recepción: «Recepción de producto (por tinas)»; Órdenes y Plan de embarques: sin subtítulo; Packing list de todas las órdenes: «Formato 06»).
- Pruebas: `sh pruebas/correr_todo.sh` → TODO BIEN (101 grupos). `pdf_tallas_t` y `ordenes_t` se ajustaron al formato nuevo (la maquila va en la cápsula «MAQUILA · ABEL»; la talla se escribe «Mediana» en vez de «MEDIANA»).

## 1.65.0 · 4 de diciembre de 2026 · Paleta PROPESA en el Centro de operaciones

- Pedido del usuario (con captura): «se ve muy blanco, plano y estéril»; refinamiento visual, no rediseño. Mismo layout, textos, navegación y datos. Plugin de diseño usado: impeccable. Capa nueva al final del `<style>` («v1.65.0 · Paleta PROPESA», tokens `--px-*`, `docs/BRAND.md` §0c), encima de la capa iOS / Liquid Glass.
- **Colores del usuario:** Deep Navy `#102C46` (títulos, menú lateral), Industrial Blue `#087FA8` (botones, lo elegido, lo que se toca), Cool Gray `#E9F0F5` (fondo), blanco (tarjetas y paneles), Industrial Yellow `#D6A72C` (pendiente) y Operational Teal `#168875` (completo y agua de los tanques).
- **Menú lateral:** en claro, panel blanco con el logo y los textos en azul marino (el usuario: «no me gustó el side menu navy blue en el tema light»); en oscuro, panel azul marino con logo blanco. La sección elegida en Industrial Blue y los pendientes del menú («⚠ 0/1 cerrados») en amarillo.
- **Los 4 números del Centro:** tarjetas blancas con sombra en capas (más profundidad), número grande en azul marino. «Hieleras empacadas» con faltantes: barra y etiqueta amarillas; completas: verde azulado. «Embarques abiertos» con alguno abierto: etiqueta amarilla.
- **Planta 3D:** agua de los tanques en Operational Teal, barandales en Industrial Yellow, fondo gris frío con profundidad; botones de cámara blancos con sombra.
- **Oscuro:** azul marino de la marca (`#0A1826`), tarjetas azul marino (`#13283D`), mismos acentos en tono claro. Texto amarillo y verde azulado en su tono oscuro sobre blanco (AA).
- Como el fondo, las tarjetas y el menú son compartidos, el resto de las pantallas toma la misma paleta. Revisado en 390, 820 y 1440 px, claro y oscuro.

## 1.64.4 · 4 de diciembre de 2026 · Modo piso: sin la pestaña de fólder

- Pedido del usuario: «quita la forma de pestaña de folder». La franja de «Modo piso» y «Vista 3D» ya es un renglón recto a todo lo ancho, del color de la página, con la cápsula de iOS y una línea fina abajo. Lo demás de la 1.64.3 no cambia.

## 1.64.3 · 4 de diciembre de 2026 · Modo piso: «Modo piso» y «Vista 3D» al estilo iOS

- Pedido del usuario (con captura): «redesign the modo piso 3d tab so it matches the ios theme». Se usó la skill de diseño instalada (impeccable) y las guías de las v1.63.0–v1.64.0.
- **La pestaña** (dibujo del usuario, v1.58.0) se queda con su forma, pero del mismo color que el fondo de la página (antes se veía una franja más oscura) y con una línea fina abajo, como la barra de navegación de iOS.
- **Adentro, un grupo de barra de herramientas de iOS:** una cápsula de vidrio con «Modo piso» y su interruptor verde, una línea fina y «Vista 3D» con letra azul y el ícono del cubo sin el círculo azul (antes era círculo + píldora).
- **En Tanques,** «Vista 3D» se ve elegido como en iOS: cápsula azul llena con letra blanca (antes un anillo alrededor del círculo).
- Se encoge un poco al tocarlo; sin animación con «Reducir movimiento»; con «Más contraste», borde gris. Mismos textos, mismo lugar, 44 px de toque. Revisado en 390, 768, 820 y 1440 px, claro y oscuro.

## 1.64.2 · 4 de diciembre de 2026 · Acceso: vista previa al estilo iOS y Enter para entrar

- **Vista previa del acceso** (pedido del usuario: «esta pantalla tiene que verse como el nuevo estilo iOS»; entró con el PR #1): el dibujo del Centro de operaciones en la pantalla de acceso seguía con el diseño viejo (menú azul marino, línea azul bajo la barra, cuadrito azul marino junto a «Centro»). Ahora usa los materiales de la app: menú lateral de vidrio claro con íconos azules y el renglón elegido como lente; barra sin línea, buscador en cápsula gris, campana y perfil en una cápsula de vidrio; tarjetas de vidrio sin marco y números en letra redondeada. Mismos textos, lugar, tamaño e imagen de la planta. Sin desenfoque. La marca del acceso (fondo azul, logo, «Iniciar sesión») no cambia.
- **La vista previa sigue el tema** (pedido del usuario: «oscuro solo si el sistema ya está en oscuro; si está en claro, que empiece en claro»): con el equipo en oscuro (o «Oscuro» en Ajustes) usa los colores oscuros de la app (azul marino y carbón) y la planta dibujada en oscuro (`acceso-planta-oscuro.png`, `TEMA=oscuro python3 -I pruebas/generar_planta_acceso.py`); en claro, la de siempre. Cambia sola si el sistema cambia de tema con el acceso abierto.
- **Enter para entrar** (pedido del usuario: «quiero presionar Enter y entrar, sin el mouse»): Enter en el correo también entra; si la contraseña está vacía, pasa a la contraseña. Enter en la contraseña sigue entrando.

## 1.64.1 · 3 de diciembre de 2026 · Modo piso: tarjetas principales con su color

- El usuario avisó «modo piso is too light»: con el vidrio de la v1.64.0, «Empacar hieleras» y «Registrar recepción» perdieron su fondo azul y su letra blanca casi no se veía. Vuelven a su azul (`#1E9BE0 → #087DBA`) y azul marino (`#2C4FA8 → #1B3680`), con el brillo fino arriba. En claro y oscuro.

## 1.64.0 · 2 de diciembre de 2026 · Liquid Glass

Pedidos del usuario: «quiero más liquid glass; se siente muy plano» y después «Liquid Glass Refinement» (materiales más reales, dock flotante, oscuro azul marino y carbón, tokens compartidos, sin perder legibilidad ni rendimiento). Plan `claude/PLAN_LIQUID_GLASS_v1.64.0.md`. No cambia la lógica ni el orden de las pantallas.

- **Materiales en capas** (tokens `--g-*`, `docs/BRAND.md` §0b): fondo con luz suave de la marca · tarjetas de información (vidrio claro bastante opaco, brillo arriba, orilla fina y sombra corta) · pozos (hieleras, tinas, campos, botones secundarios) · flotantes (barra de arriba, dock, menú lateral, teclado, menús: el único con desenfoque real) · avisos (tinte rojo con su franja). No todo es igual de transparente.
- **Dock de pestañas** (celular): flotante, separado del borde, con la pestaña elegida como «lente» (ícono y letra azul).
- **Menú lateral:** la sección elegida es una lente con el ícono azul (ya no relleno azul).
- **Oscuro:** azul marino y carbón (`#0B1220`, tarjetas `#1A2334`) en vez de negro; el azul PROPESA solo de acento. Contraste: texto 14.4:1, gris 7.3:1, azul 7.1:1 sobre tarjeta.
- **Botón principal:** azul PROPESA sólido con brillo fino (sin resplandor). Los avisos y estados rojos, verdes y amarillos siguen igual de reconocibles.
- **Hieleras y tinas debajo del teclado** (pedido del usuario: «no quiero ese espacio vacío debajo del teclado»): en iPad y computadora, con el teclado abierto a un lado, las columnas siguen a lo ancho por debajo del teclado; al pasar a la siguiente, el recuadro se desliza para que la activa no quede tapada (`scShow`).
- **Rendimiento:** las tarjetas no desenfocan (detrás solo hay el fondo liso); solo lo que flota. En el iPad viejo (`lite`) nada desenfoca y lo flotante es casi opaco.

## 1.63.0 · 2 de diciembre de 2026 · Diseño iOS

Pedido del usuario: «que se vea como si la hubiera hecho Apple, con el lenguaje y los patrones de iOS». Se usó la skill `apple-design-skill` (guías de Apple). Plan `claude/PLAN_DISENO_IOS_v1.63.0.md`, aprobado con las 4 decisiones recomendadas. No cambia el flujo, los textos ni dónde está cada cosa.

- **Colores y letra:** fondo gris agrupado de iOS (`#F2F2F7`) con secciones blancas sin marco y esquinas de 20 px; en oscuro, fondo negro y secciones `#1C1C1E`. Letra del sistema (SF Pro en iPad/iPhone), títulos grandes en negrita y los números grandes (kg, hieleras, piezas) en SF Rounded. El azul de la marca queda solo para la acción principal, lo elegido y los íconos del menú.
- **Barra de arriba:** sin la línea azul; toma el vidrio y una línea fina solo al deslizar. Campana, Ajustes y perfil juntos en una cápsula de vidrio; buscador gris en cápsula; «‹ Atrás» azul.
- **Menú lateral** como en iPadOS: panel claro de vidrio, íconos azules, renglón elegido relleno azul, logo azul marino. Ocupa lo mismo que antes (248 px; 184 px en iPad) para que el teclado siga a un lado.
- **Celular:** barra de pestañas flotante abajo (Centro · Recepción · Órdenes · Empaque · Embarque). No sale en Empaque de una orden ni en Recepción por tinas (ahí va el teclado). El ☰ sigue para Control, Modo piso y Administración.
- **Botones, campos y controles:** cápsulas (azul = principal, gris con letra azul = secundario, texto rojo = eliminar); campos con relleno gris y anillo azul al escribir; control segmentado de iOS (también Tema en Configuración); «Hoy»/«Ahora» y filtros en cápsula; tablas con separadores finos; plegables con la flechita › azul.
- **Hieleras (Empaque y Modo piso) y tinas (Recepción):** tarjetas sin marco: gris = pendiente, verde suave con ✓ dentro de la esquina = completada, blanca con anillo azul = la que se llena, anillo rojo = incompleta. Encabezados de columna («1–12») en cápsula gris.
- **Teclado de piezas / kg:** como el teclado numérico del iPhone (bandeja de vidrio, teclas blancas con sombrita; grises en oscuro), número redondeado con «piezas vivas» al lado, ✕ dentro del teclado, «‹ Anterior» / «Siguiente ›» como teclas en cápsula, categorías y tallas sin el circulito de arriba. El número ya no es un color fijo (en oscuro casi no se veía).
- **Menús y avisos:** campana, perfil, maquila y calendario en paneles de vidrio; aviso flotante como cápsula oscura arriba; avisos rojos con su franja a la izquierda.
- **Se quedan como estaban (decisión del usuario):** barra azul marino de Modo piso y pantallas de acceso y de carga con la marca.
- Accesibilidad: contraste AA (gris `#6C6C70` 4.7:1, azul `#0472AB` 4.7:1, botón azul con letra blanca 4.5:1); con «Más contraste» los campos llevan borde; con «Menos transparencia» las barras son opacas. iPad viejo: sin `color-mix`, sin `:has` nuevos, `-webkit-backdrop-filter`.

## 1.62.2 · 2 de diciembre de 2026 · Débil en planta en las otras maquilas

Respuesta del usuario a la pregunta 9 del pizarrón: en las otras maquilas la langosta que se debilita o se muere en la planta es «solo del cliente».

- En Abel, David y Luis Arce ya no dice «débil de PROPESA»: dice **«débil en planta»** (tinas del lote, «Se debilitó…», recuperada, leyenda del 3D).
- **Mortalidad final** y su PDF: «Débil en planta (pérdida del cliente)», con la columna «Pérdida del cliente». En PROPESA sigue igual («Débil de PROPESA»).
- Pruebas: `v162_t` (36 verificaciones).

## 1.62.1 · 2 de diciembre de 2026 · Respuestas del pizarrón

Respuestas del usuario a las 8 preguntas del pizarrón «PROPESA · Flujo completo de la app»: 1 rangos de temperatura bien y editables en Administración (ya lo son: Administración → Catálogos → «Rangos de temperatura», y desde Temperatura «Cambiar los rangos ›»); 2 con las tinas basta; 3 logo pendiente; 4 la app sigue en español; 5 la mortalidad es la que usan y el % y la temperatura de arribo por envío ya se capturan en Mortalidad final (y salen en la hoja de Envíos); 6 sí; 7 mismo precio; 8 está bien.

- **Mortalidad final:** la débil de PROPESA va como renglón aparte (se debilitó, recuperada, muerta, merma, sigue débil y su % de pérdida), en pantalla y en el PDF. No cuenta en la mortalidad del proveedor.
- Pruebas: `v162_t` (32 verificaciones).

## 1.62.0 · 30 de noviembre de 2026 · Débiles en tinas con seguimiento

Plan `claude/PLAN_DEBILES_v1.62.0.md`. Respuestas del usuario: la débil sí cuenta en los kilos recibidos; al recuperarse se vuelve a pesar y lo que falte es merma; la muerta del proveedor va a la mortalidad del lote y la de PROPESA aparte; la campana avisa a los 2 días.

- **Recepción:** «Débil» es un botón morado junto a las tallas; la débil se pesa en su tina. La casilla «Langosta débil (kg)» de «Lo que no entra a tinas» ya no sale (sí, en recepciones viejas que la traían).
- **Formato 02:** la débil sale en su columna morada; «Viva» ya no la incluye y los kilos recibidos sí.
- **Lote → Tinas → Débiles:** cada tina de débil con sus kg, si es del proveedor o de PROPESA, y cuántos días lleva. **«Revisar»:** kg que se sacan, recuperada (pesada otra vez, con su talla, a una tina nueva y ya se puede empacar), muerta; lo que falta es merma. **«Sigue débil»** la marca como revisada. **«Se debilitó…»:** pasa kg de una tina a una tina de débil de PROPESA.
- **3D:** la tina de débil lleva listón morado; la de PROPESA, doble morado (y va en la leyenda).
- **Precio de compra:** la débil se paga como se pesó en la recepción (mismo precio por kg); la recuperada no se cuenta dos veces.
- **Mortalidad:** la débil del proveedor cuenta como recibida; la que muere o falta al volver a pesar va a la mortalidad del lote. La de PROPESA va aparte (se ve en el lote).
- **Hoja de existencia:** la débil sale aparte (por lote y tanque, del proveedor o de PROPESA), sin sumarse a lo que se empaca.
- **Campana:** «Lote …: débil sin revisar» a los 2 días o más. «Planta y tanques» dice los kg de débil aparte.
- La débil no se empaca ni sale en la hoja de lo disponible hasta que se recupera.
- Pruebas: nueva `v162_t` (30 verificaciones); corrida completa TODO BIEN (100 grupos).

## 1.61.0 · 29 de noviembre de 2026 · Correos solo con la versión final, correo con la marca, packing list en 1 hoja y Modo piso en columnas

Pedidos del usuario: «el correo en el empaque se envía sin terminar de llenar todos los datos… debería ser la versión final, sin errores» · «en toda la app cualquier correo solo se mande en su etapa final; no quiero recibir correos con su PDF con valores incompletos» · «un poco más de branding, gratis» · «ata todos los cabos sueltos». Respuestas: cerrar el embarque pide la hoja; el Formato 02 espera la hora final; entran pruebas, packing list en 1 hoja, Modo piso en columnas y débiles (débiles: plan aparte); firma «Enviado por Admin el 29 de Noviembre, 7:37 p.m. desde PROPESA-APP.».

- **Correos solo con la versión final, en toda la app:** un PDF solo se manda cuando está terminado. Formato 02: sin tinas en rojo, con hora final, temperaturas y sin avisos «Revisa este dato». Packing list: todas las hieleras, ninguna sin piezas o color, y la hoja de empaque completa. Informe de embarque: embarque cerrado y sus packing list terminados. Temperatura: con lecturas.
- **Empaque terminado:** el correo ya no sale al guardar la última hielera (la hoja seguía vacía). Sale cuando están las hieleras **y** la hoja completa, lo que pase al último, y una sola vez.
- **Recepción terminada:** si se guarda con una tina en rojo o sin hora final, el correo espera; se abre solo cuando la recepción queda terminada.
- **Botón «Enviar por correo», Reintentar y Volver a enviar:** si falta algo, el borrador dice qué («Hoja de empaque del 29/11/2026: falta no. de placas, chofer…») con **«Completar ›»**, y no deja enviar. «+ Agregar PDF» solo ofrece PDF terminados. «Enviar solo» tampoco manda nada a medias.
- **Cerrar el embarque pide la hoja de empaque completa** (antes solo preguntaba). Si falta algo, lleva a la hoja y lo marca. En Modo piso, el paso 3 dice «Falta la hoja de empaque» con «Completar hoja».
- **Correo con la marca de PROPESA** (gratis en Resend): franja azul marino con el logo, el paso y la maquila, título grande, los datos en tabla (hieleras, piezas, peso bruto, consignatario, placas, chofer), los PDF adjuntos, botón «Abrir PROPESA-APP» y pie con la razón social. Va también en texto. Mensajes de inicio con más datos (recepción: lote, kilos, tinas y horario).
- **Firma nueva:** «Enviado por Admin el 29 de Noviembre, 7:37 p.m. desde PROPESA-APP.» (las firmas guardadas en Administración → Correos se cambian solas).
- **Copia local o de prueba:** el borrador ya no se abre solo (ahí el correo no puede salir).
- **Packing list en 1 hoja:** con un consignatario cabe en una hoja hasta con 40 hieleras y 30 tinas (datos de la hoja en 4 columnas, sin tablas repetidas, tinas de origen compactas).
- **Modo piso, todas las hieleras en columnas de 10** (como la vista completa), en el recuadro que se desliza.
- Pruebas: **TODO BIEN, 99 grupos y 4381 verificaciones** (antes fallaban ~38). Nueva `correo_final_t` y `correo_servidor_t` revisa el HTML; se pusieron al día las pruebas viejas que ya no coincidían con cambios pedidos; ajustadas las que cierran embarques sin hoja y las que esperaban el correo al guardar la última hielera o la recepción incompleta.

## 1.60.1 · 29 de noviembre de 2026 · «Producto y empaque» en un plegable y Empaque en columnas, con todas las hieleras

Pedidos del usuario (con fotos): «all this info consolidated into one dropdown tab… type in how much we are working with and leave examples» · «wide screen looks bad, it should use the space to show more panels» · «hieleras should list in columns not rows» · piso iba en la hielera 9 y el empacador ya le dictaba la 15, que no salía (eligió «ver todas en columnas»).

- **Producto y empaque, un solo plegable:** en la línea de la orden, kg de producto, peso por hielera llena, tarimas y cajas de cartón van juntos en un plegable. Cerrado dice el resumen («16 kg por hielera · 18.9 kg llena · sin tarimas · sin cajas») y cambia mientras se escribe. Si algo está mal, se abre solo y lleva a la casilla.
- **Se escribe, sin lista:** «Kg de producto por hielera» ya no es lista: se escribe (acepta 15.5 o 15,5). Las cuatro casillas llevan ejemplo («Ej. 16», «Ej. 19.5», «Ej. 2», «Ej. 28») y abajo qué pasa si se dejan vacías (16 kg · lo calculado · 0 · 0). Lo guardado no cambia.
- **Empaque, todas las hieleras otra vez** (vista completa): salen todas las hieleras pedidas, en **columnas de 10 de arriba abajo** (1–10, 11–20, 21–28) en todas las pantallas, también tablet. Las columnas ya no se estiran a todo lo ancho. Así, si el empacador va adelante, piso toca la 15 y la llena. (Modo piso no cambia.)
- **Se guardan en orden:** si la 15 se llena antes que la 9–14, se queda escrita en su lugar («Hielera 15 lista · se guarda al llenar de la 9 a la 14») y se guarda sola en cuanto se guarda la 14. Antes se habría guardado como «hielera 9». Lo mismo con «Guardar hieleras»: guarda las completas hasta el primer hueco, y el botón solo cuenta esas.
- **Teclado:** «Sin guardar» ya no queda tapado por la ✕.
- Pruebas: nueva `v1601_t` (45 verificaciones); `v152_t` revisa columnas de 10 de 390 a 1920 px; `v160_t`, `estados_caja_t` y `categoria_completada_t` ajustadas a «todas a la vista, en orden»; las pruebas que escriben tarimas, cartón o kg abren el plegable primero (ordenes_t, editar_orden_t, tallas_t, disponible_t, hoja_t, envios_t, piso_pasos_t, pdf_tallas_t, consignatarios_t, e2e, v112_t, v159_t).

## 1.60.0 · 29 de noviembre de 2026 · Tinas sin número, solo lo que usas, listones en el 3D y rangos del letrero

Pedidos del usuario: «límite de 47 tinas por tanque, pero queda el mínimo de 30» · «cuando trato de guardar sin terminar todas las tinas no me deja» · «que solo veas las tinas con las que estás trabajando» · «en el 3D cada tina tenga 2 marcadores: su proveedor y su talla» (letrero de la planta y foto del tanque 4).

- **Tinas sin número:** las tinas de verdad no están numeradas (solo se marcan con peso, proveedor y talla). Ahora una tina se llama por su lugar en el tanque: «T2 · tina 3». Lo guardado no cambia.
- **Hasta 47 tinas por tanque:** cada tanque tiene sus 30 de base. Con las 30 ocupadas sale el aviso «T1 ya tiene sus 30 tinas» con **«+ Agregar tina extra en T1»** (hasta 47) o **«Seguir en T2 ›»**. Ya no brinca sola a otro tanque.
- **Recepción, solo lo que usas:** del tanque elegido salen solo las tinas de esta recepción y una vacía lista para pesar (más «+ Agregar tina»). Las de otros lotes ya no se dibujan: se cuentan arriba («T2 · 12 tinas de otros lotes · 18 libres de 30»).
- **Empaque, solo lo que usas** (vista completa y Modo piso): salen las hieleras guardadas (en Modo piso, en chico), la que estás llenando y la siguiente. Al completar una aparece la que sigue. El avance de arriba no cambia.
- **Guardar con algo a medias:** se guardan las tinas u hieleras completas; la que quedó a medias (kg sin talla, piezas sin categoría) se queda en pantalla en rojo con su aviso para terminarla o borrarla. Antes no se guardaba nada.
- **Planta 3D con listones:** cada tina es la canasta gris y lleva **dos listones: el de su proveedor y el de su talla** (la Chica va sin listón de talla, como en el tanque). Debajo del 3D, una leyenda con los colores. La tarjeta de la tina dice el proveedor con su listón. Un tanque con más de 30 tinas se dibuja en 3 filas.
- **Color del listón del proveedor:** Administración → Catálogos → Proveedores → «Color del listón». Empieza con los del letrero: Leyes naranja, Coop. Ensenada azul, Faro y Lobera verde, Emancipación rosa.
- **Rangos de talla del letrero:** Chica 0-650, Mediana 651-850, Grande 851-1250, Jumbo 1251-UP, en pantallas y PDF. Las maquilas con los rangos de siempre se pasan solas; se pueden cambiar en Catálogos → Tallas.
- **Tablero de tanques** (debajo del 3D): ahora coincide con la planta: T1 abajo, T4 arriba.
- **Pasar a otra tina:** se elige el tanque (una tina nueva o una con la misma talla del lote), no un número.
- **Seguridad (CSP):** las huellas de `vercel.json` están al día. La 1.59.1 las tenía viejas (en Vercel se habría quedado en blanco): no la uses.
- Pruebas: nueva `pruebas_versiones/v160_t.py`; se ajustaron las que esperaban ver las 180 tinas, todas las hieleras, los números fijos de tina, los rangos viejos o el tablero al revés.

## 1.59.1 · 29 de noviembre de 2026 · Números de los tanques en la planta 3D

Pedido del usuario (dibujo con los números en verde): los cuatro tanques largos de la derecha estaban numerados al revés.

- **Planta 3D:** ahora van **T1 al frente** (el más cercano a la orilla de abajo) → T2 → T3 → **T4 al fondo** (junto a la pared). Antes era T4 al frente y T1 al fondo. Cada tanque se lleva sus tinas, su letrero «TANQUE n» y su filtro. T5 y T6 no cambian.
- La imagen de la planta en la pantalla de acceso (`acceso-planta.png`) se volvió a dibujar.

## 1.59.0 · 27 de noviembre de 2026 · Peso por hielera editable y arreglos de la prueba con el packing list del 26/11

Prueba con el Formato 06 del 26/11/26 (Abel, 28 hieleras): las piezas cuadraban (19 / 493 · 6 / 126 · 3 / 50 · 669), pero el peso bruto no (app 529.2 kg, papel 546 kg). El usuario: «we did 19.5 kg on that run… there should be a way to edit that on my platform».

- **Peso por hielera llena (nuevo):** en la orden, junto a «Kg de producto por hielera», la casilla **«Peso por hielera llena (kg)»**. Vacía = se calcula como siempre (hielera + gel + producto, ej. 18.9). Si se escribe (ej. **19.5**), el peso bruto usa ese número por hielera; tarimas y cajas de cartón se suman igual. Los kg netos (producto) no cambian. Con 19.5 × 28 da **546.0 kg**, igual al papel.
  - En la hoja de empaque (Formato 06), junto al peso bruto dice «(19.5 kg por hielera)» y hay **«Cambiar peso ›»**, que abre la orden en esa casilla.
  - Sale en el embarque, el packing list, la orden, los PDF y el correo.
- **Empaque terminado (vista completa):** con todas las hieleras listas, la tarima va **debajo** de la lista. Antes la tarima quedaba arriba a la derecha y las hieleras se iban hasta abajo, con un hueco blanco.
- **PDF:** los encabezados de las tablas ya no se parten a media palabra («Pedida/s», «Blanc/o», «Amaril/lo»); la letra se achica lo necesario. Las etiquetas de los recuadros de arriba («Hieleras empacadas», «Langostas vivas») ya no se cortan ni se enciman.
- **Recepción → Tinas:** al tocar un tanque (ej. T5) antes de pesar, la primera tina ya es de ese tanque. Antes los kg caían en una tina de T1.
- **PDF, colores más suaves** (usuario: «lighten the colors below the main squares… so they don't grab the eye attention from the main data»): debajo de los recuadros de arriba, las columnas de talla de las tablas (Formato 06, Empaque) y la categoría de cada hielera y de cada tina llevan un fondo pálido con letra oscura; el encabezado conserva solo una franja delgada del color. Los recuadros de tallas y de números de arriba no cambian.
- **PDF del packing list, un solo renglón arriba** (usuario: «junta estos datos para no quitar mucho espacio»): hieleras empacadas, langostas vivas y peso bruto, y junto a ellos una ficha por talla con su color, nombre, rango, **piezas** y hieleras (ej. Chica · 491-610 g · 493 · 19 hieleras). Antes eran dos renglones: la leyenda de tallas y los números por color.
- **El rango de peso junto a cada color en las tablas de los PDF** (usuario: «cada vez que en una tabla muestres el color, también debes mostrar el rango de peso»): «Rojo 611-850», «Blanco 491-610» en el detalle por hielera, la tabla de empaque y el informe de embarque; y «Chica 491-610» en los encabezados de color de los reportes (envíos, kg por talla, por tanque, embarque). La despatada no tiene rango: solo «Gris».
  - En el detalle por hielera y en las tinas de origen, el rango va **en cursiva y en gris más claro** («Rojo *611-850*»), para distinguirlo del nombre (usuario: «pon en italics los números… aclarar la letra de los números»). El PDF ya tiene letra cursiva (Helvetica-Oblique, `T(…, 'i')`).
  - Esas dos tablas llevan **línea de borde en cada celda** (`R.table(…, {grid:1})`), para leerlas como cuadrícula (pedido del usuario).
- **Pruebas en dos carpetas** (usuario: la carpeta `pruebas` no se podía subir a GitHub: tenía 110 archivos y GitHub acepta 100 por subida): las 27 pruebas de cada versión (`v112_t` … `v159_t`) pasan a `pruebas_versiones/` (27 archivos); `pruebas/` queda con 82. `correr_todo.sh` corre las dos; si un nombre está en ambas, usa la de `pruebas_versiones/`.
- **README:** la versión se ve arriba, en un distintivo, en la página principal de GitHub.
- Prueba nueva: `pruebas/v159_t.py` (las 28 hieleras del 26/11 con 19.5 kg = 546 kg, el aviso de la hoja, la tarima abajo, la tina en T5 y los encabezados del PDF) y `pruebas/readme_version_t.py`.

## 1.58.3 · 21 de noviembre de 2026 · Volver a enviar un correo

Pedido del usuario: «no hay botón para reenviar ni nada de eso».

- En «Correos enviados» (lote y orden) cada renglón ahora se puede volver a mandar:
  - **✔ Enviado** (o «se mandó desde el correo de quien lo envió») → **«Volver a enviar ›»**. Abre el borrador otra vez con los mismos PDF (hechos de nuevo con los datos de hoy), las mismas personas y el mismo asunto. Deja el renglón de antes como estaba y anota uno nuevo, para que se vea el historial.
  - **No se envió · ya no hacía falta** → **«Mandarlo ahora»**. Antes ese renglón se quedaba sin salida. Reusa su mismo renglón.
  - **⚠ No se envió** sigue igual: «Reintentar» y «Ya no hace falta».
- Solo lo ven el Administrador y el Encargado de piso, como el resto de los correos.
- Prueba nueva: `pruebas/reenviar_t.py`.

## 1.58.2 · 21 de noviembre de 2026 · «Lo que no entra a tinas» más visual

Pedido del usuario: la sección parecía texto suelto, sin flecha para abrirla.
- Encabezado con ícono de báscula, título, subtítulo (muerta, débil, rechazo, despatada), flecha ⌄/⌃ y una pastilla con los kg aparte («Nada aparte» o «21.45 kg aparte», en rojo), que se actualiza al escribir.

## 1.58.1 · 21 de noviembre de 2026 · Teclado físico en Recepción → Tinas con el teclado de pantalla abierto

Pedido del usuario: «no puedo usar el teclado numérico físico con el teclado de pantalla abierto».

- Causa: con el teclado de pantalla abierto en tablet o pantalla táctil, la tina es `readonly` (para que no salga el teclado del iPad) y no aceptaba teclas. Además, con Bloq Num apagado el numérico mandaba flechas.
- Ahora los números, punto, borrar, Enter y la letra de talla (B/R/V/A) del teclado físico o del numérico van a la tina activa, aunque el foco esté en el panel o en ningún lado. El numérico funciona con Bloq Num encendido o apagado.
- Prueba nueva: `pruebas/teclado_fisico_tinas_t.py`.

## 1.58.0 · 19 de noviembre de 2026 · Arreglos de la auditoría UI/UX y nuevo encabezado de Modo piso

Pedido del usuario: «fix everything, approved» (todos los pendientes de `claude/AUDITORIA_UIUX_v1.56.0.md`), y durante la ronda el diseño de Modo piso con imagen.

- **Modo piso, encabezado nuevo** (imagen del usuario): azul marino con logo | título y maquila («PROPESA ▾» la cambia) | campana, Ajustes y perfil. Debajo, una franja clara como **pestaña de fólder** con «Modo piso» y **«Vista 3D»** (abre Tanques). En celular mide un renglón (antes ~150 px). Las tarjetas del inicio llevan **flecha ›**; en celular van en renglón: ícono, texto y flecha.
- **iPad viejo (grave, L8):** una «}» de más en el CSS hacía que el iPad viejo dejara de leer todo el CSS que seguía: tanques, tinas de Recepción y más salían sin estilo. Ya se lee completo (prueba nueva `css_llaves_t.py`).
- **Celular, barra de arriba:** el nombre de la sección ya se lee completo («Órdenes», no «Ór…»). El buscador es una lupa que lo abre.
- **Botones de 44 px** en todas partes: «Ver», «Editar», «Eliminar» y «Ocultar» de las tablas, «PROPESA ▾», los filtros T1–T6 de Temperatura y Ajustes en celular. Los interruptores tienen área de toque de 44 px.
- **El aviso flotante sale siempre arriba**, debajo de la barra (abajo tapaba el botón azul). En tema oscuro ahora se distingue.
- **Tablas anchas en celular:** se desvanecen a la derecha mientras haya más columnas y se pueden recorrer con teclado.
- **Contraste:** la etiqueta «Alerta» (naranja más oscuro) y «‹ Anterior / Siguiente ›» del teclado de tinas en tema oscuro.
- **Teclado de tinas en iPad vertical:** «Mediana» y «Grande» ya no se cortan (el punto va arriba del nombre).
- **Empaque con el teclado abierto:** la barra de abajo deja libre la columna del teclado («Guardar» ya no se esconde).
- **Administración en celular:** las 4 pestañas en 2 × 2.
- **Letra mínima de 12 px** en el menú, la campana, «Vacía» en las tinas, las fichas de tanque y la evaluación de la hoja de empaque.
- **Cámara 3D:** botones con íconos dibujados (antes ⟲ ⟳ + − ⌂ de texto).
- **La flecha «›» ya no se queda sola** en otro renglón.
- **Títulos en orden** (Empaque, Semanas, Catálogos) y encabezados «Acciones» con texto para el lector de pantalla. En celular, el menú cerrado ya no recibe el foco del teclado.
- **Pantalla de acceso:** la vista previa enseña el menú actual (Centro de operaciones · Operación · Control).
- Revisión completa otra vez (21 pantallas × 3 tamaños × 2 temas): axe-core sin errores (antes 136), sin botones menores de 44 px, sin desbordes.

## 1.57.0 · 19 de noviembre de 2026 · Tinas y hieleras en un recuadro que se desliza

Pedido del usuario (con captura del iPad): «si pasa esto, quiero verlo en un recuadro donde pueda deslizar para ver los tanques que faltan» y «también con las hieleras».

- **Recepción → Tinas:** en iPad vertical las 6 columnas de tanques se aplastaban junto al teclado (se leía «Tina», «Sin tal», el campo de kg medía 23 px). Ahora cada columna tiene su ancho normal y, si no caben, van **dentro de un recuadro que se desliza de lado**.
  - Una flechita en la orilla (‹ ›) y un desvanecido dicen que hay más tanques de ese lado.
  - Al tocar un tanque arriba (T1…T6) o al pasar a la siguiente tina con el teclado, el recuadro se mueve solo para enseñarla.
  - Guardar o tocar una talla no lo regresa al inicio: se queda donde estabas.
  - Si todo cabe (computadora), no se ve el recuadro y todo queda como antes.
- **Empaque → Hieleras:** lo mismo. En computadora y celular, con muchas hieleras, las columnas de 10 que no cabían quedaban cortadas o escondidas sin aviso; ahora van en el mismo recuadro, con sus flechitas, y se mueve solo a la hielera activa. En tablet (641–1280 px) siguen como tarjetas de 2 en 2 (v1.52.0), sin recuadro.
- **Empaque: las hieleras llenan la pantalla** (pedido del usuario con dibujo: «quiero que se llene la pantalla»). La columna de la izquierda era solo para «Tarima actual» y debajo quedaba vacía. Ahora **las hieleras van de orilla a orilla hasta el teclado**, y la tarima chica pasó arriba a la derecha, **encima del teclado** y del mismo ancho (otro dibujo del usuario: «acomoda esto bien»). En computadora caben las 60 hieleras (6 columnas de 10) sin deslizar; en iPad horizontal van de 3 en 3; en iPad vertical siguen de 2 en 2; en celular la tarima va arriba como antes.
- **Empaque, zona de arriba menos amontonada** (usuario: «se ve muy amontonada»): los lotes son tarjetitas de 2 líneas (código; tanque y kg; «Más viejo · usar primero» abajo) en una fila; «+ Lote sin recepción» y «Empacar sin lote» pasaron a enlaces discretos a la derecha de «Lote»; sin la raya ni el hueco grande antes de las hieleras.
- **Empaque, barra de abajo** (usuario: «más estética», «abrir teclado: un círculo solo con el ícono», «sin texto aquí»): queda solo el teclado como botón redondo con su ícono (el lector de pantalla dice «Abrir teclado») y «Guardar hieleras» del mismo alto. Se quitó la instrucción «Toca una hielera, escribe las piezas y toca el color: pasa sola a la siguiente».
- Probado en 390, 768, 1024, 1280 y 1440 px, tema claro y oscuro, y texto «Muy grande».

## 1.56.0 · 19 de noviembre de 2026 · «Cerrar sesiones» de una cuenta

Pedido del usuario: «fix next round» (pendiente de la v1.55.2: la función `usuarios` ya lo aceptaba desde la v1.46.0, pero la app no tenía el botón).

- **Administración → Usuarios:** cada cuenta, menos la tuya, trae **«Cerrar sesiones»** entre «Editar» y «Eliminar». Sirve si se pierde una tablet o alguien deja de trabajar ahí.
  - Primero pide confirmar: **«Sí, cerrar sesiones»** (rojo, como «Eliminar»).
  - Después avisa: «✔ Martha tendrá que entrar otra vez en todos sus equipos (a más tardar en una hora)». Lo que ya guardó no se pierde.
  - Solo sale con la base compartida (en la copia de prueba no hay sesiones que cerrar).
- La cuenta no se borra ni cambia: con su contraseña puede volver a entrar. Para que ya no entre, cambia su contraseña (eso también cierra sus sesiones) o elimínala.
- `CRON_SECRET` en Vercel sigue pendiente (el usuario no tiene acceso hoy).
- Prueba nueva: `cerrar_sesiones_t.py` (simula la base, sin internet).

## 1.55.2 · 19 de noviembre de 2026 · Arreglos de la auditoría de seguridad

Pedido del usuario: «fix all of them» (auditoría `claude/AUDITORIA_SEGURIDAD_v1.55.1.md`). En pantalla no cambia nada.

- **Arreglado (grave): una cuenta de piso podía meter código que corría en la pantalla del Administrador e inventar precios de compra.** Lo hacía guardando en la base un registro con dos marcas de maquila (`q1:q1:P/…`, `q1:q1:$/…`): la revisión de lo que llega de la base no lo reconocía y lo dejaba pasar sin limpiar. Ahora:
  - la app ignora cualquier registro cuya clave no tenga la forma correcta (`KEYOK`) o que no tenga su revisión en `WN`;
  - `supabase/migrations/20261120_clave_canonica.sql` hace que la base tampoco los guarde. **Aplicada el 19/nov** (antes había 0 claves mal formadas: nadie lo había intentado); probada como cuenta de piso en la base real.
- **La CSP ya no permite cualquier código en línea.** Solo corren los 4 bloques `<script>` de `index.html`, por su huella (sha256) en `vercel.json`. Si alguien llegara a meter código en una pantalla, el navegador no lo corre. **Al cambiar `index.html` hay que correr `python3 -I pruebas/csp_hashes.py --escribir`**; la prueba `csp_hashes.py` avisa si se olvida.
- **Correo (`api/send-email.js`):** el adjunto siempre termina en `.pdf`; máximo 40 correos en 10 minutos por persona; cada envío queda anotado en Vercel → Logs (quién y a cuántos).
- **`api/despierta.js`:** sin cambios por ahora (pendiente: poner `CRON_SECRET` en Vercel; el usuario no tiene acceso a Vercel hoy). Mientras no esté, la dirección sigue abierta, pero solo responde si ya hay Administrador.
- **Función `usuarios`** (publicada el 19/nov, versión 6 en Supabase): si dos personas hacen la Configuración inicial al mismo tiempo, solo queda la primera; los errores inesperados ya no enseñan el detalle técnico en pantalla.
- Pruebas nuevas: `clave_canonica_t.py`, `csp_hashes.py`; `correo_servidor_t.js` actualizada.
- **El repositorio ya coincide con la base:** faltaban `20261117_reglas_por_registro.sql` (aplicada en la base desde el 17/nov, v1.46.0) y la versión publicada de la función `usuarios` (con «cerrar sesiones» y rol obligatorio). Se copiaron de Supabase.

## 1.55.1 · 19 de noviembre de 2026 · Probar el HTML en tu computadora

Pedido del usuario: «no puedo probar mi HTML en mi computadora».

- **Abrir el `.html` con doble clic ahora funciona como copia de prueba.** Antes, abierto como archivo, la app intentaba conectarse a la base real y se quedaba en la entrada. Ahora:
  - pide crear un Administrador de prueba (nombre, correo y contraseña inventados);
  - guarda todo solo en ese navegador; **nunca toca la base real** ni lo que ven las tablets;
  - arriba de cada pantalla dice «Copia de prueba en esta computadora»;
  - los correos no salen.
- En propesa.vercel.app no cambia nada.
- Prueba nueva: `archivo_t.py`.

## 1.55.0 · 19 de noviembre de 2026 · «Tanques» en Modo piso es como el Centro de operaciones

Pedido del usuario: «Tanques en Modo piso debe ser como el Centro de operaciones».

- El botón **«Tanques»** de Modo piso abre lo mismo que el Centro de operaciones: los 4 números (En tanques, Recibido en 7 días, Hieleras empacadas, Embarques abiertos), «Planta y tanques», «Inventario», «Órdenes de empaque», «Tablero de lotes» y «Actividad reciente», todo plegable igual.
- En Modo piso los números llevan a sus pantallas de piso: En tanques y Recibido → Registrar recepción, Hieleras empacadas → Empacar hieleras, Embarques abiertos → Cerrar embarque. Sin «Todas las maquilas».
- Lo que se pliega o se abre se comparte con el Centro (mismos plegables).
- El inicio de Modo piso sigue solo con los accesos rápidos (v1.53.0).
- `v153_t.py` actualizada.

## 1.54.0 · 19 de noviembre de 2026 · Inventario dentro del Centro de operaciones

Pedido del usuario: «quita Inventario del menú lateral; debe estar en el Centro de operaciones».

- **Menú lateral:** ya no trae «Inventario».
- **Centro de operaciones:** plegable **«Inventario · Disponible en tanques · N kg»**, debajo de «Planta y tanques». Viene cerrado; al abrirlo, la misma tabla de siempre (kg por talla, total y por tanque T1–T6).
- Si una tablet tenía guardada la pantalla vieja de Inventario, abre el Centro con «Inventario» ya abierto.
- Prueba nueva: `v154_t.py` (1280, 768 y 390 px).

## 1.53.0 · 19 de noviembre de 2026 · Modo piso sin planta 3D en el inicio; «Tanques» con su propio panel

Pedido del usuario: «quita la planta 3D del Modo piso; sí quiero que sea accesible pero en su propio botón, debajo de Temperatura y los demás» · «toda la sección de planta plegable» · «en Modo piso solo los accesos rápidos como antes; nada de info de tanques a menos que toquen el botón de Tanques, y ahí su propio panelito».

- **Inicio de Modo piso:** solo los accesos rápidos (Empacar hieleras, Registrar recepción, Cerrar embarque, Conteo final, Temperatura) y, al final, el botón nuevo **«Tanques»** (dice cuántos lotes hay). Ya no sale la planta 3D ni el tablero de tanques arriba.
- **Panel «Tanques»** (Modo piso): la planta 3D y el tablero de tanques, con «‹ Atrás» al inicio. Si se apaga Modo piso desde ahí, va al Centro de operaciones.
- **La planta es plegable** («Planta y tanques · kg en tanques · lotes») en el Centro de operaciones y en el panel «Tanques». Viene abierta; si se pliega, se queda plegada mientras dure la sesión y el 3D no se arma (más ligero en la tablet).
- Prueba nueva: `v153_t.py` (390, 768 y 1024 px).

## 1.52.0 · 19 de noviembre de 2026 · Empaque en tablet: hieleras una junto a otra

Pedido del usuario (con un dibujo sobre la pantalla de Empaque): «en tablet y en pantallas chicas-medianas, que las hieleras se vean así»: tarjetas angostas lado a lado, no una barra a todo lo ancho.

- **Tablet y pantallas medianas (641 a 1280 px de ancho):** cada hielera es una tarjeta angosta y van una junto a otra: 1 2 / 3 4 / … (2 o 3 por renglón según el lugar; con el teclado abierto, 2). Cada grupo de 10 sigue con su encabezado («1–10», «11–20»…) a todo lo ancho. Antes, con pocas hieleras, la columna de 10 ocupaba todo el ancho y cada hielera salía como una barra larga.
- **Celular y computadora grande:** sin cambio (columnas de 10 de arriba abajo, v1.48.0).
- Lo mismo en la vista «solo para ver» (embarque cerrado o sin permiso de empacar).
- Solo cambia el acomodo: el teclado, «Siguiente», guardar y los PDF siguen igual.
- Prueba nueva: `v152_t.py` (768, 820, 1024, 1160, 1280, 390 y 1440 px; teclado abierto con 60 hieleras; el teclado llena la 1 y luego la 2).

## 1.51.0 · 19 de noviembre de 2026 · Semanas: lo de cada semana y sus correos

Pedido del usuario: «¿cómo empiezo una semana nueva y tengo un catálogo para ver lo de antes, o ir al correo que mandamos con los detalles finales?» · «FIX THIS» (hacer la vista por semana).

- **Menú → Control → «Semanas»** (pantalla nueva, solo consulta): una tarjeta plegable por semana, de lunes a domingo, la más nueva arriba. El resumen dice el número de semana, las fechas, cuántas recepciones, órdenes, embarques y correos tuvo, y si quedó algo pendiente.
- **Dentro de cada semana:** sus recepciones (por fecha), órdenes (por ETD), embarques (por la ETD de sus órdenes) y «Otros correos» (temperatura, hojas). Cada fila dice cuántos correos salieron o no salieron, con **«Ver en Gmail ›»** que abre el archivo buscando ese lote, orden o embarque. Tocar la fila abre el lote, la orden o el embarque.
- **«Correos de la semana en Gmail ›»**: abre el archivo buscando todo lo de PROPESA de lunes a domingo. **«Hojas de esta semana ›»**: abre Hojas para imprimir con esas fechas ya puestas.
- **Pendientes de la semana** en rojo, cada uno lleva a donde se resuelve: embarque abierto («Cerrar embarque ›»), orden con hieleras faltantes o sin destino, correo que no salió («Reintentar ›»). Sin pendientes dice «✔ Sin pendientes».
- Esta semana viene abierta; las demás cerradas (salvo si tienen pendientes). Se ven las últimas 6 semanas; las de antes con «Ver historial».
- **No se borra nada al empezar una semana:** lo cerrado sale solo de las listas de trabajo y queda en Semanas. No guarda datos nuevos (se arma con lo que ya hay): sin cambios en la base.
- Prueba nueva: `semanas_t.py`.

## 1.50.0 · 19 de noviembre de 2026 · Un correo por paso con varios PDF, y Gmail como archivo

Pedido del usuario: «planear qué pasa con la información y los PDF de cada lote; que no se amontonen en la base ni en la pantalla; que el archivo sea Gmail, el mismo correo que mandamos con los PDF; ver en la app el grupo de PDF que mandamos en los lotes y las órdenes» · «varios PDF por correo, no queremos llenar de correos a nadie; elegir qué pasos, qué PDF, prenderlos y apagarlos» · «el archivo por ahora conectandoensenada@gmail.com y que se pueda cambiar en la app» · «sí» al rojo con «Reintentar». Plan: `PLAN_CORREOS_PDF_v1.50.0.md` (aprobado).

- **Archivo en Gmail** (Administración → Correos, solo Administrador): correo del archivo (de inicio conectandoensenada@gmail.com) y un interruptor. Todo correo que sale de la app lleva una **copia oculta** a ese correo: ahí queda el correo con sus PDF. El borrador lo dice abajo («Copia oculta al archivo: …» o «⚠ Este correo no quedará en el archivo»).
- **Varios PDF en un correo:** cada paso tiene casillas con los PDF que se adjuntan. De inicio: Recepción terminada → Formato 02; Orden → orden; Empaque terminado → packing list; **Embarque cerrado → informe + packing list**; Temperatura → monitoreo. Se pueden sumar: el monitoreo de temperatura (recepción), la orden y el Formato 02 de los lotes usados (empaque), la orden y el PDF del camión (embarque).
- **Borrador:** los PDF salen como fichas con «Ver» y ✕; «+ Agregar PDF» enseña los demás de ese lote, orden o embarque. Abajo, cuánto pesan. Arriba de 3 MB dice «Muy pesado: quita un PDF» y no deja enviar (Vercel no acepta más de 4.5 MB por envío).
- **«Apagado»** en cada paso: no se abre borrador al terminarlo y su botón «Enviar por correo» no sale (el PDF se sigue descargando).
- **«Correos enviados»** al final del **lote** y de la **orden** (plegable): un renglón por correo con fecha, paso, quién, a cuántas personas y las fichas de todos sus PDF; «Ver en Gmail ›» abre el archivo buscando ese lote u orden. La orden junta los correos de la orden, el empaque y su embarque. Al final de cada correo va «Para buscarlo en Gmail: PROPESA lote …».
- **Si un correo no sale:** queda **en rojo** («⚠ No se envió», con el motivo) y el plegable abre solo; «Reintentar» lo vuelve a abrir con los mismos PDF y personas; «Ya no hace falta» lo quita de los avisos. La **campana** avisa «No se envió el correo · …» hasta resolverlo. Si se manda «desde mi correo», queda anotado sin copia al archivo.
- **Nada se amontona:** los PDF y el texto de los correos no se guardan en la base; solo un renglón chico por correo. Se quitó la lista «Informes de cierre» de Administración (la pestaña ahora es «Historial y respaldo»). «Embarque cerrado · informe listo para mandar» se apaga en la campana cuando su correo ya salió.
- `api/send-email.js`: varios PDF por correo (máximo 10), copia oculta, solo PDF y máximo ~3 MB. Sigue pidiendo sesión de Administrador o Encargado de piso.
- Contactos y grupos sin nombres de ejemplo (pedido del usuario: «quita nombres como el patrón + contaduría»): se quitó «ej. Administración = el patrón + contaduría», «ej. el dueño de la maquila» y los ejemplos «Contaduría» / «Administración» de las casillas.
- Sin cambios en la base (Supabase). Datos: `ST.NE[paso].p`, `ST.NE.arch` y el registro de correos en `ST.O` (ver `docs/DATOS.md`).
- Pruebas nuevas: `correo_t.py` (49 revisiones: borrador con varios PDF, archivo, rojo y reintento, campana, embarque en la orden, muy pesado, Administración, Apagado, enviar solo que falla, respaldo y sincronización, 390 y 768 px) y `correo_servidor_t.js`.

## 1.49.0 · 19 de noviembre de 2026 · Correos: a quién se manda cada PDF, con borrador para revisar

Pedido del usuario: «una ventana dentro de la app donde pueda editar qué y a quién se envía; escribir el correo ahí mismo, o crear perfiles con nombre y correo y al enviar nomás poner el nombre, o ambos en el mismo sistema» · «sí, agrega grupos» · «se manda al encargado de piso, al patrón, a administración, a contaduría y a veces al dueño de una maquila» · «en un punto se mandará solo, pero primero quiero revisarlo, como si mandaras un correo en Gmail» · «temperaturas: solo el botón listo para enviar y elegir a quién» · «solo Administración».

- **Administración → Correos** (pestaña nueva, solo Administrador):
  - **Qué se manda y a quién:** una fila por paso (Recepción terminada, Orden de empaque, Empaque terminado, Embarque cerrado, Temperatura de tanques, Otros PDF) con el PDF que se adjunta, cuándo se manda y a quién. «Editar» abre Para, CC, asunto y mensaje (con datos que se llenan solos: `{lote}`, `{kg}`, `{embarque}`…) y «Regresar al texto de siempre».
  - **Cuándo se manda** (Recepción, Empaque terminado y Embarque cerrado): «Solo con el botón», «Abrir el borrador para revisar» (lo de siempre) o «Enviar solo». La orden (se arma por partes), Temperatura y los demás PDF solo con el botón.
  - **Contactos:** nombre, correo, área y «Recibe lo de» (todas las maquilas o solo una: para el dueño de una maquila). Los usuarios de la app también se pueden elegir.
  - **Grupos:** un nombre para varios correos (ej. Administración = patrón + contaduría). Si alguien entra o sale se cambia en el grupo.
- **Borrador como en Gmail:** «Enviar por correo» (en cualquier pantalla) abre Para, CC, Asunto, Mensaje y el PDF adjunto («Ver PDF»). En Para y CC se escribe un nombre, un grupo o un correo; salen sugerencias y queda como ficha (✕ la quita). Un correo escrito a mano se acepta tal cual, y el Administrador puede tocar «Guardar» en su ficha para volverlo contacto. Abajo dice a cuántos correos se va a mandar. Se puede agregar o quitar a alguien solo para ese correo.
- **Al terminar un paso** se abre el borrador (o se manda solo, según el ajuste): al guardar una recepción nueva, al empacar la última hielera de una orden y al cerrar un embarque. Si mandarlo solo falla, se abre el borrador con el aviso para no perderlo.
- Si no sale (sin internet, sesión vencida, servicio de correo), el borrador dice por qué y ofrece «Descargar el PDF y abrir mi correo».
- **Envío más seguro (`api/send-email.js`):** solo manda correos alguien con sesión en la app (Administrador o Encargado de piso); antes cualquiera que conociera el enlace podía usarlo. Ahora acepta CC, máximo 50 destinatarios, y «Responder» le llega a quien lo envió.
- Datos nuevos (compartidos por todas las maquilas y equipos): `ST.NC` contactos, `ST.NG` grupos, `ST.NE` ajustes por paso (registros `NC/`, `NG/`, `NE/`). Sin cambios en la base.

## 1.48.0 · 18 de noviembre de 2026 · Empaque: la pantalla es para llenar hieleras

Pedido del usuario: «más tablet friendly» · «la captura de hieleras, la vista y el PDF en vertical, igual que la Recepción» → «columnas fijas de 10 hieleras» · su diseño: «la pantalla debe enfocarse en llenar hieleras: una vista previa chica (¼) con la tarima 3D y el resto para todas las hieleras; el teclado es una herramienta que se abre» · «el celular tiene que verse mejor» · y el ajuste de layout con /impeccable layout.

- **Arriba:** «Empacando: cliente», sus datos y «Cambiar consignatario…»; a la derecha, Descargar PDF y Enviar por correo.
- **¼ · Tarima actual:** la tarima 3D chica, una etiqueta (Sin empezar / En proceso / ✔ Completo / ⚠ De más), lo que falta por talla y cuántas hieleras van de cada color con el total.
- **¾ · Hieleras para empacar:** en una fila el título y el avance; abajo el lote en una franja (el elegido en azul marino) con «+ Lote sin recepción» y «Empacar sin lote»; luego **todas las hieleras en columnas fijas de 10**, numeradas de arriba abajo con su encabezado («1–10», «11–20»…), como las tinas de la Recepción. Tarjetas más chicas: en pantalla ancha caben las 60. Sin el teclado, cada tarjeta trae los 4 colores con su letra (R, V, B, A).
- **El teclado es una herramienta que se abre y se cierra:** «Abrir teclado» en la barra de abajo (o tocar una hielera en tablet); se abre a un lado de las hieleras (en celular, abajo) sin tapar nada y se cierra con ✕.
- **Barra de abajo fija:** «Abrir teclado», una ayuda corta (solo si cabe) y «Guardar hieleras».
- **Celular:** encabezado compacto, la tarima chica con el conteo por color al lado, el lote en una franja y «Guardar hieleras» a todo lo ancho.
- Al corregir una hielera, «Actualizar / Cancelar / Quitar» salen arriba de las columnas.
- **Solo para ver** (embarque cerrado o sin permiso de empacar): las hieleras también en columnas de 10, con número, piezas, color y, si hay más de un lote, el lote.
- **PDF finales (packing list e informe de embarque): la lista de cada hielera y de cada tina** (pedido del usuario). «Detalle por hielera» es una tabla vertical como el Formato 02: columnas de 10 hieleras (número, piezas, color), 4 por bloque; arriba qué hieleras van a cada cliente y de qué lote, abajo el total. «Tinas de origen»: por cada lote, cada tina con su tanque, talla y kg recibidos, también en columnas de 10.
- La barra lateral es la misma en todas las pantallas (no cambió).
- Arreglo: en celular con letra «Muy grande», los botones de PDF de Empaque ya no se salen de la pantalla.
- Prueba nueva: `v148_t.py`. Actualizadas: `estados_caja_t.py`, `ordenes_t.py`, `v1271_t.py`, `v147_t.py`, `tinas_t.py`.

## 1.47.0 · 18 de noviembre de 2026 · Avisos que se entienden, tinas más cortas y rangos de temperatura ajustables

Pedido del usuario: «los avisos son como el foco de check engine: errores sin significado» · «la pantalla de tinas es muy larga, solo números; que vaya en su propia caja plegable» · «que los avisos de temperatura sean ajustables en Administración».

- **«Sacar de tinas» ya no se pregunta** (opción A, elegida por el usuario): cuando los kilos salen del tanque (al cerrar el embarque, igual que siempre en la app), salen solos de las tinas sugeridas (primero las que tienen menos, así se vacían y quedan libres). Así las tinas cuadran siempre con «En tanques», el mapa de tanques y lo disponible. En el lote queda una línea: «✔ Lo que ya salió del tanque (30.5 kg) se sacó solo de las tinas 2 y 3 · Corregir». «Corregir» abre «Sacar de tinas» para escribir las tinas de verdad. Se quitaron el aviso de la campana, el aviso rojo del lote y el de Empaque («Di de qué tinas sacaste lo empacado»).
- **Tinas en el lote:** viene cerrado. Al abrirlo, un resumen corto (una fila por tanque y talla: tinas y kg). «Tina por tina» y «Salidas y pases de tina» van cada uno en su propio plegable.
- **Campana:** cada aviso dice qué pasó y qué hacer. El botón dice el verbo en lugar de «Ir»: «Empacar ›», «Completar hoja ›», «Ver tanque ›», «Cerrar lote ›», «Cerrar embarque ›»… y lleva justo a la parte donde se resuelve, ya abierta.
  - Temperatura: solo avisa si la lectura es de hoy o de ayer (una de hace semanas ya no es una alarma) y dice el rango normal: «flotante 63.5 °F (normal hasta 60 °F) · hoy 08:15».
  - Hoja de empaque: dice qué falta («falta no. de placas, nombre del chofer y teléfono del chofer») y abre la hoja. En la pantalla del embarque sigue el renglón corto («faltan 4 datos»), como se decidió en la v1.35.0.
  - Órdenes: «Orden del 16/11 · hace 2 días · Faltan 58 de 60 hieleras por empacar».
  - Arreglo: el aviso de la hoja de empaque dejaba al usuario arriba de la orden en lugar de en la hoja.
- **Rangos de temperatura en Administración → Catálogos** (solo Administrador): el «hasta» de Óptimo, Normal, Advertencia y Alerta, para el agua del tanque y para el producto. Arriba de Alerta es Crítico. Valida que cada uno sea más alto que el anterior. «Regresar a los de siempre». Aplica a todas las maquilas y equipos (va en el registro compartido de pesos). La pantalla de Temperatura tiene «Cambiar los rangos ›».
- Prueba nueva: `v147_t.py`. Actualizadas: `tinas_t.py`, `v134_t.py`, `v1443_t.py`.

## 1.46.7 · 18 de noviembre de 2026 · La tarima 3D reemplaza las tarjetas por talla

Pedido del usuario (captura con las tarjetas Chica/Mediana/Grande/Jumbo marcadas): «reemplaza lo que seleccioné con la tarima 3D».

- **Hieleras por talla (Empaque y Orden):** ya no salen las tarjetas por talla con un cuadrito por hielera. En su lugar queda la tarima 3D, más grande (crece si hay una o dos tarimas), y debajo una línea por talla: «Chica · 1 de 20 · Faltan 19», «✔ Lista» o «⚠ De más». Las tallas que no se piden ni se empacaron (p. ej. «Jumbo 0 de 0») ya no salen.
- **Nombre en la pestaña del navegador:** «PROPESA APP — Procesos y Operaciones» (pedido del usuario). También en el nombre de la app instalada y al compartir el enlace.
- Prueba actualizada: `v1271_t.py`.

## 1.46.6 · 18 de noviembre de 2026 · Guardar ya no se traba, mismo teclado en Recepción y Empaque, tarima 3D

Pedido del usuario: «al terminar una recepción y tocar Guardar no pasa nada, se queda trabada llenando tinas; no quiero que pase en Empaque. Que funcionen igual las entradas y las reglas del teclado» · «en la sección de las hieleras que faltan, un diseño 3D de un pallet».

- **Recepción · Guardar con una tina sin talla:** antes la pantalla brincaba a esa tina y parecía que no pasaba nada (la tina decía «Enter = Mediana», pero Guardar no la tomaba). Ahora no se guarda (respuesta del usuario: «no guardar y avisar claro») y sale un aviso rojo junto al botón Guardar: «No se guardó: la tina 28 tiene 5 kg pero le falta la talla», con las tallas para tocar ahí mismo y «Borrar los 5 kg». Con el teclado de la app, el aviso sale arriba de su Guardar. Si hay más tinas así, dice cuántas y pasa a la siguiente.
- **Empaque · «Guardar hieleras» con una hielera sin categoría:** el mismo aviso, junto al botón. Tocar la categoría en el aviso guarda esa hielera.
- **Mismas reglas de teclado en las dos pantallas** (respuesta del usuario: «la letra guarda y pasa»):
  - número → letra del color (B, R, V, A): **guarda y pasa** a la siguiente. En Empaque ya no hace falta el Enter (si alguien lo aprieta de más, no pasa nada).
  - **Enter** con número y sin talla usa la última talla usada (en Empaque, o la de la última hielera empacada de ese cliente). El teclado lo dice: «Enter o «Siguiente» usa Rojo».
  - **Enter en una vacía no hace nada** (antes en la Recepción brincaba una tina).
  - **«Siguiente ›»** del teclado de la app hace lo mismo que Enter; en una vacía pasa a la siguiente.
  - Las letras salen de los mismos colores en las dos pantallas, y el teclado de la Recepción las enseña en cada talla, como el de Empaque.
  - Empaque sin el teclado de la app (computadora): la letra y Enter también funcionan en la casilla de piezas. Más de 35 piezas con la letra: avisa y se queda en esa hielera.
- **Tarima 3D en «Hieleras por talla»** (Empaque y Orden): debajo del aviso de lo que falta, las tarimas de la línea (las «Tarimas» de la orden; 0 = se apilan en el piso). Las hieleras empacadas van del color de su talla, punteadas las que faltan con el color de la talla que falta. Cada capa se llena de enfrente hacia atrás; la hielera recién empacada cae a su lugar (sin animación con «reducir movimiento»). Abajo de cada tarima: «Tarima 1 · 3 de 15». SVG hecho a mano, sin librerías: funciona en el iPad viejo.
- Prueba nueva: `v1466_t.py`.

## 1.46.5 · 18 de noviembre de 2026 · La ficha del tanque se abre y se cierra con animación

Pedido del usuario: «tocar el tanque 1 y ver sus datos, tocarlo otra vez y que se cierre; que no brinque de golpe, con animaciones bonitas».

- **Tablero de tanques (Centro, Modo piso, Recepción y Panel general):** tocar un tanque abre su ficha y tocarlo otra vez la cierra. La ficha crece desde cero y su contenido entra escalonado (la barra de tallas se llena de izquierda a derecha y los kilos se cuentan hasta el total); al cerrar se encoge. Cambiar de un tanque a otro pasa de una ficha a otra sin cerrar. La tarjeta tocada hace un pequeño «pop» y lleva una flechita que gira (abierta ↑ / cerrada ↓).
- **La ficha se lleva a la vista** mientras crece, sin sacar de la vista la tarjeta que se tocó.
- **Tocar un tanque en el 3D** vuelve a abrir la ficha si estaba cerrada.
- **Arreglo: la pantalla ya no brinca al redibujarse.** El 3D dejaba un hueco sin alto por un instante y la página se recorría (por eso al tocar un tanque la pantalla saltaba).
- Con «reducir movimiento» del equipo, abre y cierra al instante. Solo transiciones de CSS: funciona igual en el iPad viejo.
- Prueba nueva: `v1465_t.py`.

## 1.45.5 · 18 de noviembre de 2026 · Decimales en «En tanques»

- **En tanques (Centro):** muestra un decimal, igual que la hoja (1893.1 kg).

## 1.45.4 · 18 de noviembre de 2026 · «En tanques» cuadra con la hoja

- **En tanques (Centro):** ya no cuenta la langosta despatada. Va aparte, sin tina (regla de «Lo que no entra a tinas»). Antes sumaba la despatada: 1893.1 kg de la hoja salían como 1902 kg en la app.
- Prueba nueva: `v1454_t.py`.

## 1.45.3 · 18 de noviembre de 2026 · Centro con los números arriba

- **Centro de operaciones:** los cuatro números (En tanques, Recibido en 7 días, Hieleras empacadas, Embarques abiertos) vuelven arriba; la planta 3D queda debajo. Modo piso no cambia.
- Pruebas actualizadas: `v1442_t.py` y `hick_t.py` (orden nuevo).

## 1.45.2 · 13 de noviembre de 2026 · Solo inventario con el 3D, avisos completos

- **Solo inventario:** su pantalla abre con el 3D (tanque, talla y kilos; sin lote, maquila, días ni proveedor). Sale de la hoja de disponible, que ahora guarda `D/disp.t` (kg por tanque y talla). Lo pedido se quita del lote más viejo.
- **Lote vencido:** prueba con datos de días máximos (ficha del tanque y campana).
- **Documentación:** `docs/DATOS.md` (`D/disp.t`) e `docs/HISTORIAL.md`.

## 1.45.1 · 13 de noviembre de 2026 · Logo en la vista previa y avisos de lotes

- **Vista previa de los PDF:** dibuja el logo de PROPESA como imagen, igual que el PDF descargado. Antes ponía el texto «PROPESA» en su lugar. Prueba `v1445_t.py`.
- **Campana:** avisa de lotes sin kilos en ningún tanque y todavía sin cerrar («Ciérralo en Mortalidad final»). Prueba en `v1443_t.py`.

Pendiente: lote vencido sin prueba con datos de días máximos; Solo inventario con 3D (requiere guardar el desglose por tanque en la hoja de disponible, cambio de sincronización que hay que aprobar).

## 1.45.0 · 13 de noviembre de 2026 · Centro de operaciones con tanques 3D

Plan aprobado el 13/nov (ver la conversación): los tanques 3D son lo primero al entrar, en todos los roles.

- **Menú en tres grupos:** General (Centro de operaciones) · Operación (Recepción, Órdenes, Empaque, Embarque) · Control (Temperatura, Inventario, Mortalidad final, Hojas para imprimir y, solo para el Administrador, Administración).
- **Centro de operaciones:** la planta 3D va arriba, antes de los cuatro números. En Modo piso también aparece arriba de «¿Qué vas a hacer?», como referencia visual.
- **Ficha del tanque:** bloque «Necesita atención» con lotes que pasaron sus días o están en su último día, y temperaturas (flotante, superficie, producto) fuera de rango. Cada aviso lleva a donde se resuelve.
- **Campana de notificaciones:** avisa de temperatura fuera de rango por tanque, con su última lectura.
- **Inventario (todos los roles):** disponible por talla y por tanque (T1…T6), con los mismos cálculos del 3D.
- Pruebas nuevas: `v1441_t.py` (menú), `v1442_t.py` (3D primero), `v1443_t.py` (avisos y campana), `v1444_t.py` (Inventario). Actualizadas: `v134_t`, `v124_t`, `temperatura_t`.

Pendiente:
- Lote vencido en la ficha del tanque: la lógica existe, pero no hay prueba con datos de días máximos.
- Tanque con lotes sin cerrar: no está implementado; hay que decidir cómo se muestra.
- Solo inventario: su pantalla de inicio no abre con el 3D (decidir si debe).

## 1.44.1 · 13 de noviembre de 2026 · Recepción: borrador, teclado de letras y calendario

Pedidos del usuario (aprobados el 13/nov): el orden de la recepción, el teclado con letras, el bug de los números, el borrador que no se pierde y el calendario que dejaba la página en gris.

- **Lo que no entra a tinas** (muerta, débil, rechazo, despatada): debajo de Temperaturas y en una pestaña plegable. Se abre sola si ya hay kilos.
- **Teclado con letras de color:** escribes los kg y pulsas B (Chica/Blanca), R (Mediana/Roja), V (Grande/Verde) o A (Jumbo/Amarilla). Enter pasa a la siguiente tina. Mismos colores que en Empaque.
- **Números que se cambiaban solos:** cada tecla redibujaba la tina completa, incluido el campo. Ahora solo se actualizan el estado y el resumen; el campo conserva lo escrito y el foco.
- **Borrador de recepción:** «+ Nueva recepción» crea un borrador (`ST.RB`, registro `RB/<id>` en la base). Se guarda solo mientras se escribe. Aparece en Recepción como «Recepciones sin terminar»: Seguir ›, Cancelar (no lo borra) o Descartar (pide confirmación). Guardar la recepción lo quita.
- **Calendario:** si la página se desplaza con el calendario abierto, el calendario se cierra (antes flotaba sobre el contenido). Tocar la fecha lo vuelve a abrir.
- **«Instalar app»** sale del menú lateral; sigue en el menú del usuario.
- Pruebas nuevas: `v1431_t.py` (teclado, pestaña, foco, calendario) y `v1432_t.py` (borrador). Pruebas actualizadas porque la pestaña plegada ocultaba sus campos: `recep.py`, `tinas_t.py`, `tallas_t.py`, `v136_t.py`, `v141_t.py`.

Pendiente: probar en el iPad la sincronización del borrador entre dos equipos; el botón «Registrar recepción» del Centro de operaciones todavía no crea el borrador al tocarlo (se crea al escribir el primer dato).

## 1.44.0 · 9 de noviembre de 2026 · «PROPESA — Procesos y Operaciones»

Pedido del usuario: el nombre oficial del producto es **PROPESA — Procesos y Operaciones**; quitar «Plataforma marítima» (y cualquier descripción de PROPESA como plataforma o sistema marítimo) del título, metadatos, manifiesto, documentos, instrucciones para agentes y nombres de archivo. Se conservan las palabras del negocio (langosta, pesca, recepción, embarque…).

- **Título de la pestaña, descripción, `og:*`, `twitter:*`, `application-name` y manifiesto:** «PROPESA — Procesos y Operaciones». En el iPhone, el ícono instalado se llama «PROPESA».
- **Vista previa al compartir el link:** `og-image.png` nueva con «Procesos y Operaciones» (`?v=2`), generada con `pruebas/generar_og_image.py`.
- **PDF y correo:** el PDF dice «PROPESA - Procesos y Operaciones» como creador y el correo «Generado desde PROPESA — Procesos y Operaciones».
- **Archivos que se entregan:** `propesa-procesos-y-operaciones.zip` y `PROPESA_Procesos_y_Operaciones.html` (antes `propesa-plataforma.zip` y `PROPESA_Plataforma_maritima.html`). README, CLAUDE.md y `docs/` con el nombre nuevo.

## 1.43.0 · 9 de noviembre de 2026 · «Sin lo viejo»

Pedido del usuario: «ya borré los datos viejos, la plataforma está en cero; ya quiero quitar todo lo viejo», crear el `.vercelignore`, ver los PDF de recepción nuevos, y que cada tanque diga solo las tinas que tiene. Antes de quitar nada se revisó la base (solo lectura): 0 lotes, 0 hieleras y 0 movimientos vivos.

- **Se quitó la recepción de antes:** el formulario viejo de Entrada (kg por caja, desperdicio, «otro tanque»), la hoja de varias recepciones de Modo piso (`pent`) y los traslados de kg entre tanques (`ST.TQ`). Recepción es solo **por tinas**, en los dos modos. Editar o «Corregir ›» un lote abre la recepción por tinas; ahí también se corrige el código del lote mientras no tenga hieleras.
- **Datos del lote sin campos viejos:** ya no se guardan `tempT`, `tempP`, `kgbox` ni `desp` (los reemplazan la temperatura de cada tanque, producto mínima/máxima y la despatada aparte). Sin «kg sin tina» en el 3D ni en el tablero.
- **Tanques:** cada letrero dice solo las tinas que tiene («T3 · 13 tinas»), sin «de 30». Lo mismo en la recepción («T1: 4 tinas»).
- **PDF:** el **Formato de recepción** cabe en una hoja: datos y totales, resumen por talla en un renglón y solo las tinas usadas, como tarjetas del color de su talla agrupadas por tanque (tanque sin tinas = una línea). **Registro de recepción** y la hoja **Recepción de langosta** ahora traen tanques, tinas, temperatura de cada tanque, producto mínima a máxima, despatada, muerta, débil y rechazo (sin «kg por caja» ni «desperdicio»).
- **Pantalla de acceso:** la vista previa de la planta 3D ya enseña tinas («76 tinas»), dibujada con el mismo lienzo de la app (`pruebas/generar_planta_acceso.py`).
- **Seguridad de la página:** nuevo `.vercelignore` (lista de permitidos): Vercel publica solo la app (`index.html`, `sw.js`, íconos, imágenes, manifiesto, `api/`). `docs/`, `pruebas/`, `supabase/` y los .md se quedan en GitHub pero ya no se ven en la página.
- **Si una tablet tenía guardada una pantalla que ya no existe**, la app abre el inicio en lugar de trabarse.
- **Archivos quitados:** `SEGUIMIENTO_v1.27.0.md`, `SPEC.md`, `tasks/plan.md`, `docs/PRUEBA_EXCEL_v1.25.0.md` (su contenido sigue en el historial y en el proyecto de Claude), pruebas `entradas_t.py` y `traslados_t.py`.
- **Pruebas:** datos de prueba (`seed.json`) por tinas; `TNA_DEF` en `pruebas/recep.py` para pruebas que arman lotes directo; 25 pruebas ajustadas a la recepción por tinas.

## 1.42.1 · 9 de noviembre de 2026

Pedido del usuario: «Quita las tinas del 3D. Si no están llenas con algo, quiero que no salgan».

- **3D:** solo se dibujan las tinas que tienen langosta (de cualquier maquila; las de otra maquila en gris). Las tinas vacías ya no salen; el letrero del tanque sigue diciendo cuántas de las 30 están ocupadas.

## 1.42.0 · 8 de noviembre de 2026 · «Recepción por tinas»

Pedido del usuario (8/nov, plan aprobado con sus respuestas): «Entrada» se llama **Recepción**; cada tanque tiene **30 tinas numeradas** y en cada tina se escribe su peso exacto y su talla, como las hieleras en Empaque; muerta, débil, rechazo y despatada se pesan aparte; temperaturas con un número cada una; fechas como en Logixx; teclado de números en toda casilla de números; formato de recepción en PDF como el Formato 02 de papel. «La destapada se va a poner aparte. Quítala del keypad».

- **Recepción por tinas** (nueva pantalla, `rtin`): T1 = tinas 1–30, T2 = 31–60 … T6 = 151–180. Se toca una tina, se escribe su peso (kg exactos, por ejemplo 34.95) con el mismo teclado de Empaque y se toca la talla de la maquila: queda ✔ y pasa sola a la siguiente tina libre. **Una tina = un lote y una talla** (no se mezclan). Las tinas ocupadas (de cualquier maquila) salen ocupadas con su lote.
- **Aparte, sin tina:** langosta **muerta** (se descuenta y se regresa al proveedor), **débil**, **rechazo** y **despatada** (despatada ya no está en el teclado de tallas). Hora inicial y final de la recepción.
- **Temperaturas:** una por cada tanque usado (°F del agua) y la del producto con **mínima y máxima en casillas separadas** (ya no «59-62»).
- **Sacar de tinas:** al empacar, la app sugiere de qué tinas salió lo empacado y la persona confirma; una tina que llega a 0 kg queda libre. El lote dice qué tinas tiene y deja **mover una tina** a otra libre.
- **3D por tinas:** cada tina llena se dibuja con el color de su talla (desde la 1.42.1 las vacías no salen). Tocar una tina dice «Tina 140 · T6 · 2 kg · Jumbo · lote · maquila». Letrero por tanque: «T3 · 13 de 30 tinas», kg y días del más viejo. Los lotes de antes salen como «kg sin tina».
- **Formato de recepción (PDF)** como el Formato 02: datos de la recepción, una tabla por tanque usado con sus 30 tinas (kg y talla), resumen por talla y totales (viva, despatada, débil, rechazo, muerta), notas.
- **Fechas como en Logixx:** al tocar una fecha sale un calendario (días y selector del mes); también se escriben los números y las diagonales salen solas. Al escoger el día o terminar de escribir la fecha, el calendario se cierra solo; Esc también lo cierra. Librería **flatpickr 4.6.13** (MIT, incluida en `index.html`, sin CDN; licencia en `docs/terceros/`).
- **Teclado de números** en todas las casillas de números (`inputmode`).
- **Recepción en todas partes:** menú, títulos, avisos, PDF y «Lote sin recepción». Diccionario nuevo: `docs/DICCIONARIO.md`.
- **Inventario desde 0 en tinas:** los lotes de antes no tienen tinas; siguen en su tanque como «kg sin tina» y se editan con el formulario de antes. La hoja de varias recepciones de Modo piso solo queda para terminar las que ya estaban empezadas.
- **Arreglos de esta ronda:** la recepción por tinas a medias sobrevive al recargar; propone el lote (WLR + proveedor + fecha) y lo pasa a mayúsculas; «+ Agregar proveedor…» funciona ahí; «Completar» un lote sin recepción abre la recepción por tinas con el lote fijo y el tanque; un calendario ya no se queda flotando si la pantalla se vuelve a dibujar; en el celular «+ Lote sin recepción» y «Empacar sin lote» caben en una fila.
- **Revisión con las reglas de rendimiento de Rune** (el proyecto que compartió el usuario): las vistas previas de Hojas y las pantallas guardadas para «Atrás» ya tienen tope (antes crecían toda la jornada); nueva `pruebas/auditoria_rapida.py` que busca ciclos de dibujo sin fin, guardados sin tope, `??`/`?.` y rastros que no deben subirse a GitHub.
- **Pruebas:** nueva `tinas_t.py` y ayuda `pruebas/recep.py` (recibe un lote por tinas desde la pantalla). Pasadas a la recepción por tinas: e2e, entradas, ajustes, cambio_modo, menu, recarga, proveedores, especies, tallas, piso, hick, titulo, v112, v133, v134, v136, temperatura, correcciones, tanques3d, v1381, acceso, teclado, traslados, v125 y las demás que usaban el formulario viejo.

## 1.41.0 · 7 de noviembre de 2026 · «3D ligero en celular y app instalable»

Pedido del usuario: «el tanque 3D está roto en escritorio… prueba todo en celular y iPad Safari… quiero poder descargar la app… el tanque 3D es muy grande para dibujarse: cuando está abierto rompe todo lo demás; hazlo más simple, no necesito tanto detalle en cada caja».

- **Planta 3D en un solo lienzo** (antes cientos de capas de CSS 3D que agotaban la memoria gráfica del celular y dejaban la página en blanco o gris, y que salían corridas o gigantes porque la perspectiva del navegador no coincidía con la de los letreros). Ahora es un dibujo plano de una sola capa, del tamaño del recuadro (máx. 2× de densidad), que solo se vuelve a dibujar al mover la cámara.
- **Canastas más simples:** tapa gris lisa con el listón del color de la talla (sin rayas ni sombras). Se siguen viendo los bordes rojo (pasó los días), naranja (último día), punteado (incompleta) y azul (lote elegido).
- **Encuadre exacto:** la planta completa queda centrada en la parte libre de botones, con la perspectiva real. Las placas «TANQUE n» crecen y se achican con la planta (antes en el celular tapaban los tanques).
- **Celular:** los botones de la cámara van en fila abajo (44 px) y la tarjeta del lote sale arriba; etiquetas de kg más chicas.
- **Todo igual en lo demás:** tocar el agua acerca el tanque y elige el mismo del tablero de abajo; tocar una canasta enseña su lote; arrastrar gira, dos dedos mueven y acercan; ⟲ ⟳ + − ⌂; ocultar 3D se recuerda.
- **Instalar la app a la vista:** «Instalar app» en el menú (abajo de Modo piso) y «Instalar la app en este equipo» en la pantalla de acceso; en Android/computadora abre la ventana de instalar del navegador y en iPhone/iPad dice los pasos (Compartir → Agregar a inicio). No sale si ya está instalada. El manifiesto lleva `id`, descripción y categorías (Chrome: sin errores de instalación).
- **Pruebas:** nueva `v141_t.py` (celular 360/390 y iPad 768, claro y oscuro: un solo lienzo, máx. 2×, planta dentro del recuadro, botones en fila, tocar con el dedo, instalar). Actualizadas `tanques3d_t`, `v1381_t` y `rendimiento_t`. Probado además en WebKit (motor de Safari).

## 1.40.0 · 7 de noviembre de 2026 · «Eliminar en Catálogos, sin Maquilas»

Pedido del usuario: «en admin settings debería de poder eliminar proveedores y también… las especies y las demás cosas también se pueden borrar. No vamos a poder agregar maquilas: eso va a estar fuera del programa; no agregar ni quitar maquilas». Plan aprobado: borrar solo lo que nunca se usó (lo demás sigue igual); tallas y consignatarios también, solo si nunca se usaron; quitar toda la pestaña Maquilas.

- **Catálogos → «Eliminar»** en Tallas, Proveedores, Especies, Consignatarios y Destinos (solo el Administrador): texto rojo con bote, al final de la fila, del mismo tamaño que «Editar». La confirmación sale arriba de la tabla (donde se abre «Editar») y dice qué se borra: «¿Eliminar el proveedor NEWPROV? No se puede deshacer.» → «Sí, eliminar proveedor» / «No».
- **Solo se borra lo que nunca se usó, en ninguna maquila.** Si ya se usó, dice en qué («tiene 1 lote», «está en 2 órdenes», «es el único destino de XIAMEN COASTAL»…) y ofrece «Ocultar»; sus lotes y órdenes no cambian. Siempre queda al menos uno visible de cada cosa.
- **Tallas y consignatarios** se guardan por posición: al borrar uno, lo guardado detrás se recorre a su nuevo lugar (hieleras por talla de órdenes y embarques; consignatario, embarque y color de las órdenes de todas las maquilas). Una talla de en medio no se borra si otra maquila tiene hieleras de lotes de esta.
- **Destinos:** al borrar uno se quita también de los consignatarios que lo tenían (si es el único destino de alguno, primero hay que cambiarle el destino).
- **Sin pestaña Maquilas:** Administración queda en Usuarios · Catálogos · Informes y respaldo. Ya no se agregan, ocultan ni renombran maquilas en la app (se hace a mano en la base, ver `docs/SUPABASE.md`). Se sigue cambiando de maquila con «PROPESA ▾» y en Usuarios se siguen eligiendo las maquilas de cada cuenta de solo inventario.
- Lo borrado deja de compartirse (su registro se borra en la base como cualquier otro). Sin cambios en el esquema ni en las reglas de Supabase.
- **Pruebas:** nueva `catalogos_t.py`; actualizadas `maquilas_t`, `v124_t` y `v135_t` (sin pestaña Maquilas).

## 1.39.0 · 7 de noviembre de 2026 · «Actualización Ley de Hick»

Pedido del usuario (lista de 13 puntos, plan aprobado el 7/nov): menos opciones a la vista, poder regresar siempre, no quedar bloqueado, pantallas con fin y el botón importante a la mano. A media ronda agregó: sin avisos en el Centro, menú más angosto en iPad, las 5 reglas de la Ley de Fitts y que el Centro sea «centro de mando, no otro menú» (sin la cuadrícula de formatos).

- **Centro de operaciones** (une Panel y Formatos; centro de mando, no otro menú): 4 números que se tocan → planta 3D con el tablero de tanques → plegados (órdenes, tablero de lotes, actividad). Sin lista de avisos (están en la campana) y sin cuadrícula de accesos a los módulos (están en el menú). `formatos` llega aquí.
- **Logo = Centro de operaciones** (Modo piso: «¿Qué vas a hacer?»); la maquila se cambia con su propio botón «PROPESA ▾». En Modo piso se quitó el botón «Inicio» repetido.
- **«‹ Atrás»** en la barra de arriba (y deslizar desde la orilla en la app instalada en iPhone/iPad): regresa a la pantalla anterior con lo escrito y el mismo lugar; primero cierra lo abierto encima (vista previa grande de Hojas, Ajustes, menús). Se quitaron los «‹ Volver a…» de dentro de las páginas.
- **Ajustes:** 5 tamaños de texto (11, 13, 15, 17 y 20 px); sin «Vista previa». Las casillas no bajan de 16 px y los botones del teclado no bajan de 44 px.
- **Panel general:** primero los 4 totales y abajo el 3D. **3D con su propio ícono (cubo)**, siempre en el mismo lugar.
- **Entrada:** acciones (Ver, Editar o «Arreglar ›», Eliminar) en la primera columna, fijas al deslizar; toda la fila abre el lote. «+ Repartir en otro tanque» plegado (formulario y hoja de Modo piso).
- **Lote sin entrada / sin lote:** ya no se queda bloqueado; arriba sale la tarjeta para arreglarlo: «+ Crear su entrada» (al guardar, sus hieleras pasan solas) o «Conectar» con una entrada que ya existe.
- **Corregir color de varias hieleras** (solo Administrador): pantalla aparte desde la orden, «Las de Rojo», color nuevo, «Ahora → Así queda», confirmar, «Deshacer». Las de un embarque cerrado no se tocan (lleva al embarque).
- **PDF:** todos llevan los datos oficiales (Proveedor del Pescador S.A. de C.V. · RFC PPE130617V37 · Calle Parcela 88 Sin Número, Col. Maneadero, Ensenada, B.C., C.P. 22790 · Tel. 646 596 0833 · propesaseafood@gmail.com) arriba, y nombre, RFC y teléfono en el pie de cada página.
- **Ley de Fitts:** la acción principal de Entrada, Lote, Orden y Embarque baja a donde están los pulgares en tablet y celular (`.btn.thumb`); en las listas toda la fila se toca; «Eliminar» discreto pero a la vista (texto rojo con bote, al final de las acciones) y confirmación que dice qué se borra.
- **Revisión de pantallas:** Orden con «Empacar lo que falta ›» arriba; Embarque con las consignaciones antes del camión; menú con el interruptor de Modo piso al final y más angosto en iPad; barra de Modo piso en un renglón en iPad mini.
- **Pruebas (/ponytail ultra):** `correr_todo.sh` toma la lista sola de los `*_t.py` (antes había que agregarlos a mano), corre en paralelo (una por núcleo) y acepta nombres para correr solo esas; `rendimiento_t` sigue al final y sola. La versión de `inicio_t`/`acceso_t` sale del CHANGELOG (ya no hay que cambiar pruebas en cada versión). Nueva `hick_t.py` (68 verificaciones). Corrida completa: **74 grupos, 4,098 verificaciones, TODO BIEN**. Actualizadas a lo nuevo: ajustes, atras, avisos, cambio_modo, interruptor, maquilas, tanques3d, titulo, traslados, v124, v133, v134, v136, v1381.
- Sin cambios en datos, base ni reglas de Supabase.

## 1.38.3 · 7 de noviembre de 2026

Pedido del usuario: «La app.propesa.org está rota en móvil» (captura: en el celular, la pantalla de acceso se quedaba gris debajo del título y solo se veía la planta, hasta mover la pantalla).

- **Causa:** la planta de la vista previa del acceso se dibujaba en vivo con CSS 3D: ~300 capas para la tarjeta gráfica (cada canasta, pata y barandal), unos 360 MB en un celular de pantalla densa. Cuando el teléfono no tiene tanta memoria libre, Chrome no alcanza a pintar el resto de la pantalla y la deja del color de fondo (gris) hasta que algo se mueve. Repetido en pruebas limitando la memoria de la tarjeta gráfica a 32–64 MB: igual que la captura.
- **Arreglo:** en el acceso la planta es una sola imagen ya dibujada (`acceso-planta.png`, 97 KB, sacada del mismo dibujo con `pruebas/generar_planta_acceso.py`). Se ve igual, en el mismo lugar y tamaño; las etiquetas «T1 · 48 canastas» y las placas «TANQUE n» siguen siendo texto encima. De 316 capas a 17; con 32 MB ya se pinta todo.
- La planta en 3D del Panel no cambia (en el celular no se muestra; en tablet y computadora sigue en vivo).
- Si algún día cambia el dibujo de la planta, hay que volver a correr `pruebas/generar_planta_acceso.py` y copiar la línea `MKI` que imprime en `index.html`.
- Actualizadas: `acceso_t.py` (imagen en lugar de CSS 3D, sin capas 3D, placas encima de la imagen), `inicio_t.py` (versión).

## 1.38.2 · 6 de noviembre de 2026

Pedido del usuario: terminar lo que quedó pendiente de la 1.38.1 y «quita las etiquetas de los tanques vacíos».

- **Planta 3D:** un tanque vacío ya no lleva etiqueta «Tn · Vacío»; lo nombra su letrero «TANQUE n». Ya no se enciman (antes «T5 · Vacío» quedaba debajo de «T6 · Vacío»). También en el dibujo de la pantalla de acceso.
- **Supabase:** el espacio de archivos «reportes» ya no existe (se borró desde el panel; verificado: en Storage solo queda «fotos»). `schema.sql` y la migración `20261106_quitar_reportes.sql` lo anotan.
- **Pruebas que fallaban de vez en cuando en la corrida completa:**
  - `fotos_t.py`: para cortar el internet del equipo B se ponía una ruta y luego se quitaba con `unroute()`. Lo más probable: si en ese momento había una petición esperando, se quedaba colgada, B dejaba de sincronizar y fallaban 4 verificaciones (pasó 2 de 5 veces en la corrida completa, nunca sola; no se pudo repetir a propósito). Ahora la ruta se queda y solo cambia un interruptor. Si vuelve a fallar, imprime el estado de la sincronización.
  - `sincronizacion_t.py`: «la copia vieja pasa a IndexedDB» revisaba el primer lote de la copia, que cambia de orden si ya llegaron los de la base. Ahora busca el lote entre todos y espera a que se guarde.
  - `v138_t.py`: el aviso «No se pudo subir…» se espera hasta 10 s en lugar de mirar una sola vez a los 3 s.
- Actualizadas: `v1381_t.py` (solo los tanques con canastas llevan etiqueta; siguen los 6 letreros), `acceso_t.py`, `inicio_t.py` (versión 1.38.2).

## 1.38.1 · 6 de noviembre de 2026

Arreglos de la auditoría Ponytail del 6/nov/2026 sobre la base real, la función `usuarios` y las pantallas (`claude/AUDITORIA_PONYTAIL_v1.38.0.md`), pedidos por el usuario («arregla 1-8»). Flujo y datos sin cambios.

### #1 Empaque: una hielera que llega de otro equipo ya no borra ni cambia lo que estás capturando
- **Antes (Modo piso):** si otro equipo guardaba una hielera del mismo cliente mientras escribías, podía caer en tu lugar. Al tocar la categoría, la app «corregía» la hielera del otro equipo y la tuya no se guardaba (probado: 22 piezas escritas + 30 Verde de la oficina → quedaba una sola hielera, 30 Rojo). En la computadora, con el foco en el campo, tocar la categoría no hacía nada y no avisaba.
- **Ahora:** lo escrito pasa al primer lugar libre, el teclado lo sigue y sale «Otro equipo guardó la hielera 1: lo que escribiste (22 piezas) pasó a la hielera 2» (`peMove`). Si ya no hay lugar: «No se guardó lo que escribiste (19 piezas): otro equipo ya completó las 3 hieleras». Una hielera guardada solo se corrige si la persona la tocó (`KPT.sv`); si aparece una ajena en el lugar activo, el teclado pasa a la siguiente vacía. En la tablet, lo que llega de otros equipos ya se ve aunque el campo del teclado tenga el foco (es de solo lectura).
- **Vista completa:** las filas escritas que ya no caben se ven en rojo («No se guardó la captura de 22 piezas: otro equipo ya completó…», con «Quitar»); antes se escondían. Si la línea se llena mientras escribes, tocar la categoría avisa.

### #2 a #7
- **#2** El packing list ya no dice «Notas · undefined»: el título usa el consignatario (`lnName`).
- **#3** Alta de una cuenta de solo inventario: si falla el paso de las maquilas, «Guardar» otra vez cambia la cuenta (antes decía «Ese correo ya existe» y la cuenta quedaba sin maquilas).
- **#4** Categorías del teclado en letra de 18.75 px negrita (texto grande: contraste AA con los colores de las tallas; antes 16.5 px con 3.6–3.9 a 1).
- **#5** Planta 3D: el encuadre deja libre la columna de botones de la cámara y las etiquetas a esa altura se recorren a la izquierda (antes los botones tapaban la de T1).
- **#6** Sin «pointer events» (Safari 12 del iPad viejo) el texto dice «Usa los botones ⟲ ⟳ para girar».
- **#7** Modo piso en celular (≤ 430 px): «Inicio» va solo con su ícono y el encabezado cabe en una línea (108 px; antes 162 px en 360–390 px).

### #8 Supabase
- Migración `20261106_quitar_reportes.sql`, **aplicada el 6/nov/2026 con permiso del usuario**: se quitaron las reglas «leer reportes» y «subir reportes». El espacio «reportes» estaba vacío y nada lo usaba. Supabase no deja borrar el espacio con SQL: queda vacío y sin reglas (nadie de la app puede usarlo); se borra a mano en el panel (Storage → reportes → Delete bucket).

### Pruebas
- Nueva `v1381_t.py` (#1 a #7). Actualizadas: `inicio_t.py` y `acceso_t.py` (versión 1.38.1).

## 1.38.0 · 6 de noviembre de 2026

Arreglos de la auditoría Ponytail del 6/nov/2026 (`claude/AUDITORIA_PONYTAIL_v1.37.0.md`), pedidos por el usuario («fix 1 through 7»). Sin cambios en Supabase, en las reglas de seguridad ni en el flujo.

### #1 Una tablet que no se recargó ya no borra datos nuevos
- **Antes:** la app no se actualiza sola. Una tablet abierta desde antes de publicar seguía con el código viejo, que no conoce los campos nuevos: al editar un registro, `flush()` lo volvía a subir sin esos campos y se borraban sin aviso (probado: la observación de un embarque desaparecía al capturar las vivas). Además, dos versiones calculaban distinta la hoja de disponibilidad y se la pisaban (~10 escrituras por minuto).
- **Ahora:** si la base solo trae campos que este equipo no tenía y lo demás está como lo vio, no es un choque: se vuelve a subir conservando esos campos (también cuando otro equipo agregó un campo al mismo tiempo).
- **Versión nueva:** cada 5 minutos la app pregunta por `index.html` (solo la cabecera, `verCheck`). Si cambió: barra roja «Hay una versión nueva de la plataforma» con «Recargar ahora», y el código viejo ya no sube nada (lo pendiente se queda en el equipo y se sube al recargar).

### #2 La misma entrada capturada en dos equipos
- **Antes:** «Ese lote ya existe» solo revisaba lo que tenía el equipo. La misma hoja capturada en la tablet sin internet y en la oficina dejaba **un lote con el doble de kilos**, sin aviso. El id interno del lote era un contador (`R-0121`) y las dos capturas se veían idénticas.
- **Ahora:** el id del lote es único (`R-` + `uidS()`, regla 7). Si un lote tiene entradas de más de una captura, aviso rojo en el lote («Esta entrada se capturó 2 veces… 300.0 kg + 300.0 kg. Revierte en los movimientos del lote las entradas de la captura que sobra») y en Entrada («capturada dos veces · Revisar ›»). Desaparece al revertir la captura que sobra; «Está bien así» lo calla. Los lotes de antes con el mismo contador no se pueden distinguir.

### #3 Cambiar de cuenta en un equipo ya no borra lo pendiente
- **Antes:** si el Administrador dejaba pendiente un precio y entraba Piso en ese equipo, la base rechazaba toda la tanda y la app borraba **todo** lo pendiente (probado: una entrada de 250 kg nunca llegó a la base y solo se veía en esa computadora).
- **Ahora:** con una cuenta que no es Administrador, los precios pendientes no se mandan: esperan a que entre un Administrador. Si la base no da permiso (403), lo pendiente se queda en el equipo y sale el aviso rojo «No se pudo subir…» con «Reintentar ahora» (antes: «No tienes permiso…» y se borraba).

### #5 y #6
- `rendimiento_t.py` abre el tablero de tanques (va plegado desde la v1.34.0 y la prueba ya no encontraba la planta 3D: fallaba sin que nadie lo viera). Ahora está en `correr_todo.sh`, igual que la nueva `v138_t.py`.
- Se borró `stdC` (sin uso).

### Pruebas
- Nueva `v138_t.py` (Supabase de mentira, varios navegadores): tablet con código viejo, versión nueva publicada y recargar, misma hoja en dos equipos, cambio de cuenta con precio pendiente, 403 sin borrar. Actualizadas: `inicio_t.py` y `acceso_t.py` (versión 1.38.0), `rendimiento_t.py`.

## 1.37.0 · 5 de noviembre de 2026

Pedido del usuario (con /impeccable adapt): «se va a usar sobre todo en un iPad mini viejo; optimiza la plataforma para que corra ahí». No sabía el modelo y pidió que funcione desde el más viejo posible: **iPad mini 2 y 3 (iOS 12, Safari 12)**; también cubre el mini 4 (iOS 15) y los iPad viejos de 9.7 pulgadas. En un navegador nuevo la app se ve y funciona igual que antes. Datos, Supabase y reglas sin cambios.

### Lo que fallaba en un iPad viejo
- **La app quedaba en blanco en iOS 12 y 13:** el código usaba `??` (19 veces), que Safari antes de la 13.4 no entiende; por eso no corría nada del programa. Se cambió por la forma larga (`(a!=null?a:b)`).
- **Sin colores de fondo y bordes de resaltado** en iOS 16.1 o anterior: 47 colores usaban `color-mix()` (Safari 16.2+). Ahora cada uno lleva antes un color fijo calculado (variables `--cm-…`, en tema claro y oscuro, también para el Modo piso y la planta 3D).
- **Modo piso desacomodado** (hoja de entradas, tabla de empaque, teclado) en iOS 15 o anterior: esas pantallas dependen de `@container`, que Safari conoce desde la 16.
- **Todo pegado** en iOS 14.0 o anterior: 169 reglas separan con `gap` en flex (Safari 14.1+).
- **Teclado de piso y planta 3D no respondían al dedo** en iOS 12: no hay Pointer Events (Safari 13+).
- **Descargar PDF o respaldo reemplazaba la app** en iOS 12 (no conoce «download»): ahora el archivo se abre en otra pestaña; si Safari la bloquea, sale el botón «Abrir …».
- **Restaurar respaldo** fallaba en iOS 13 o anterior (`Blob.text`); fecha y hora de notas e historial salían en otro formato en iOS 14 o anterior (`dateStyle`).

### Capa de compatibilidad (`CPX`, script justo después del CSS)
- Solo trabaja si el navegador no conoce algo; en uno nuevo mide una vez y se apaga (no toca el HTML ni el CSS).
- Reescribe el CSS al cargar, en el mismo orden (la cascada no cambia): `@container` → reglas con `[data-cq~=cN]`; `:has()` → `[data-h~=hN]`; `:is()` se despliega; `:focus-visible` se quita del grupo; `clamp()` → `max(min())`; `cqw` → `var(--cqw)`. También la hoja de colores de talla (`#szcss`).
- En cada cambio de pantalla (un `MutationObserver`): marca qué contenedores cumplen su `@container`, qué elementos cumplen su `:has()` y, sin `gap` en flex, pone el espacio como margen de cada hijo (sumado al que ya trae; textos sueltos y `::before`/`::after` incluidos; los márgenes `auto` no se tocan; en filas que se parten en renglones el espacio se acomoda para que se partan igual que con `gap`).
- Toques → `pointerdown/move/up` (solo si no hay Pointer Events). `Object.fromEntries`, `Blob.text` y `saveBlob()` (todas las descargas pasan por ahí).
- `inset` → `top/right/bottom/left`; `position:-webkit-sticky`; prefijos de `appearance`, `user-select` y `clip-path`.

### Equipo viejo (`html.lite`, iOS 16.1 o anterior)
- Encabezado de Modo piso y panel de Ajustes sin vidrio esmerilado (fondo sólido): el desenfoque es caro en un procesador viejo.
- La planta 3D empieza apagada (el tablero de tanques sigue igual); «Ver tanques en 3D» la prende y se recuerda.

### Pruebas
- Nueva `ipad_viejo_t.py`: código sin lo que Safari 12 no entiende; cada `color-mix()` con su respaldo; simulación de Safari 12 en Chromium (sin `gap` en flex, sin `color-mix`, sin `@container`/`:has`/`:is`/`:focus-visible`/`clamp`, sin Pointer Events) comparada pixel a pixel con la versión moderna en 768×1024 y 1024×768 (18 pantallas, arriba y abajo, Modo piso y teclado); teclado de piso con toques; PDF en otra pestaña en iOS 12; equipo viejo sin desenfoque y 3D apagada; lo que tarda la capa (CPU 4×).

## 1.36.0 · 5 de noviembre de 2026

Pedido del usuario: «run /impeccable clarify in all the forms on my platform to see what we can improve». Se revisaron todos los formularios (vista completa y Modo piso), se mandó cada uno vacío para ver su aviso y se le presentaron 12 mejoras en 4 grupos (`claude/CLARIFY_FORMULARIOS_v1.35.0.md` en el proyecto). **Aprobó los cuatro.** Datos, Supabase y reglas de negocio sin cambios.

### Avisos de error
- **El error va junto a su campo** (renglón propio debajo, con ícono), se queda hasta que se corrige (escribir en el campo lo quita) y se anuncia con lector de pantalla (`role="alert"`, ligado con `aria-describedby`). Antes: en Entrada salía debajo de «Guardar entrada», fuera de la pantalla del iPad; en la Orden salía en el aviso flotante y se iba a los 4 s.
- **Un error ya no se repite en otros formularios:** en el Lote, el error (o el ✔) de Movimientos salía también debajo de «Guardar precio» y de «Pasar a otro tanque».
- Pasan a junto al campo: línea de la orden (hieleras, consignatario), fecha de la orden nueva y «Cambiar fecha», fechas de Hojas para imprimir, conteo final mayor al esperado (Mortalidad final), nota vacía.
- Al cambiar de pantalla se quita el aviso rojo de la anterior.
- **Errores técnicos en palabras:** «No se pudo crear el PDF. Inténtalo otra vez; si sigue, recarga la página.» (antes con el detalle técnico), igual el paquete de PDF y el historial; «No se pudo entrar. Revisa el internet…» (el detalle va al final entre paréntesis); «No se pudo (error 500).» → «No se pudo guardar en la base compartida. Inténtalo otra vez; si sigue, avísale al Administrador (código 500).».

### Un nombre por talla y por tanque
- La talla se llama **«Chica · 491-610»** (nombre + rango, con su punto de color) en Entrada (formulario, otro tanque y encabezados de la tabla), Modo piso → Registrar entrada, Lote (Movimientos, Cambio de talla, Existencia por talla), Embarque y Hoja de empaque. Antes: «0-650 / 491-610 kg», «491-610», «Kg talla 1221-UP» y, en Embarque, colores («Rojo 54») bajo «Por talla». Los rangos del papel (0-650…) quedan solo en el PDF del formato de recepción. El teclado de Empaque sigue con colores (R, V, B, A).
- El tanque se llama **«T1»** en las pantallas (Modo piso, Temperatura, tabla de Entrada, lote, listas). Los PDF siguen como el papel.

### Opciones que ya no vienen elegidas
- **Movimientos del lote:** el tipo viene en «Elige el tipo» (antes «Salida a embarque», que la app registra sola al cerrar el embarque y a mano contaba doble); esa opción ahora dice «(solo para corregir)». El tipo elegido se queda para registrar varios seguidos en el mismo lote.
- **Usuario nuevo:** el rol viene en «Elige el rol» (antes «Administrador»).
- **Hoja de empaque:** sin hora, a. m./p. m. viene en «—» (antes tomaba el de la hora actual: 6:30 de la mañana capturado en la tarde se guardaba 6:30 p. m.). Con una hora y sin a. m./p. m. no se guarda y lo pide.

### Textos
- Ejemplos con «Ej.» (ya no parecen datos escritos): «Ej. 59-62», «Ej. WLRCO051026A», «Ej. Folio 0344», «Ej. Resorteo», «Ej. 6-8 °C» y los de Catálogos. Los «0» de tallas, tarimas y cajas se quedan: es el valor que se usa si se deja vacío.
- Etiquetas sin abreviar: «Temperatura del tanque (°F)», «Temperatura del producto (°F)», «Temperatura del otro tanque (°F)», «Kg de desperdicio (0 si no hubo)».
- Usuarios: «Contraseña (mínimo 8)» y «Nueva contraseña (opcional)» a la vista; «Recibe el informe de cierre de embarque» (antes «Recibe informes»).
- Confirmaciones que dicen qué se borra: «¿Eliminar a HXH de la orden?» → «Eliminar de la orden» / «Cancelar»; «¿Eliminar esta nota?» → «Eliminar nota» / «Cancelar»; Modo piso: «¿Quitar la hielera?» → «Sí, quitar».
- «Editar consignatario **o** hieleras» (decía «u»).
- Aviso de Entrada: «WLRCO061026B · fecha distinta a la del código» (antes solo «· fecha»).
- Mortalidad final: sin «Las gráficas salen al capturar…».

### Pruebas
- Nueva `v136_t.py` (Entrada en 1180, 820, 390 y 1440; Lote, Orden, tallas, tanques, opciones sin elegir, textos; Modo piso en 390, 820 y 1180).
- Ajustadas a los textos nuevos: `tabla_entrada_t` (encabezados con nombre y rango), `especies_t`, `maquilas_t`, `tallas_t`, `consignatarios_t`, `hojas_t`, `traslados_t`, `v125_t`, `v127_t`, `editar_orden_t`, `temperatura_t` (el error se busca junto al campo), `salidas_t` (lista de tipos), `avisos_entrada_t` (texto del aviso).

## 1.35.0 · 5 de noviembre de 2026

Pedido del usuario (con /impeccable layout): «hay demasiados campos y el usuario no sabe por dónde empezar; que la app sea más intuitiva, está difícil encontrar las cosas». Las listas ya habían quedado limpias en la 1.34.0; lo que seguía saturado eran las pantallas de detalle. Se le preguntó cuáles reorganizar y eligió las cuatro: Orden, Embarque, Administración y Lote. Solo cambia el orden y lo que se pliega: datos, reglas, Supabase y Modo piso sin cambios.

### Cambiado
- **Orden:** PDF, correo y «Eliminar orden» van en el encabezado, una sola vez (antes «Eliminar orden» salía arriba y otra vez en una tarjeta al final, y el PDF quedaba a media pantalla). La confirmación de eliminar sale ahí mismo. Primero los consignatarios y «+ Agregar otro consignatario» después de ellos. La **Hoja de empaque (Formato 06)** va plegada con «⚠ Faltan N datos» en el renglón: se abre sola cuando ya están todas las hieleras (es lo que toca) y está cerrada mientras se empaca. El aviso rojo «Hoja de empaque: faltan N datos · Completar ›» la abre y lleva al dato. Pasó de unas 3 pantallas a 2 en iPad.
- **Embarque:** PDF y correo junto a «Cerrar empaque y enviar informe». Primero lo que se corrige (hieleras de este envío y distribución por talla), luego las órdenes del embarque con sus botones lado a lado. «Peso del embarque» se pliega (el total se ve cerrado; se abre solo si hay pesos distintos a la orden o al editar) e «Indicaciones para la carga» también (dice la indicación o «Ninguna»; si hay, el letrero grande sigue arriba). El aviso de la hoja ya no enlista los 8 datos: «Hoja de empaque del 12/10/2026: faltan 8 datos», y «Resolver ›» abre la orden con la hoja abierta.
- **Administración en pestañas:** Usuarios (y qué puede hacer cada rol) · Maquilas · Catálogos (tallas, proveedores, especies, consignatarios, destinos) · Informes y respaldo (informes de cierre, historial de cambios, respaldo, configuración avanzada). Antes eran 9 secciones seguidas (~4 pantallas). La pestaña se queda al redibujar; con teclado, flechas. En Catálogos los «+ Nuevo…» ya no son azules (una sola acción azul por pantalla). El círculo del perfil abre Usuarios.
- **Lote:** «Cierre del lote y mortalidad» (el conteo final, lo único que se captura ahí) sube justo debajo del encabezado y los avisos. La temperatura del tanque se pliega y dice cuántas lecturas hay y la última.

### Pruebas
- Nueva `v135_t.py` (1440, 1180, 820 y 390 px, y tema oscuro con texto «Muy grande» en 390 y 820).
- Las pruebas que entran a Administración abren la pestaña que usan (`go('admin:cat')`, `admin:dat`, `admin:mq`, `admin:usr`).
- `eliminar_orden_t` y `v112_t`: «Eliminar orden» ya sale una vez. `hoja_t`, `ordenes_t`, `pesos_t`, `temperatura_t` y `v112_t` abren los plegables (`PLEG`).
- Resultado: 68 grupos, 3,807 verificaciones, TODO BIEN.

## 1.34.0 · 5 de noviembre de 2026

Pedido del usuario: «hay demasiados campos y el usuario no sabe por dónde empezar; que la app sea más intuitiva, está difícil encontrar las cosas». Se le preguntó qué quitar y aprobó todo (encabezado corto, formularios plegados, menú más corto, menos tablas repetidas, Entrada con el botón arriba y el 3D plegado, juntar los inicios). Datos y Supabase sin cambios; Modo piso sin cambios.

### Cambiado
- **Encabezado corto en cada sección** (Panel, Entrada, Órdenes, Empaque, Embarque, Mortalidad final, Hojas, Temperatura, Administración): título, una línea y la acción principal a la derecha. Se quitó el recuadro azul con la explicación larga y la etiqueta «Formato/Guía». La pantalla empieza en lo que se va a hacer.
- **PDF y correo:** ya no son una tarjeta «Archivo de este paso» con botón azul; son dos botones discretos en el encabezado (en Hojas para imprimir, también). El azul queda solo para la acción principal.
- **Entrada:** «+ Nueva entrada» arriba (antes estaba casi dos pantallas abajo) y la tabla de entradas enseguida. La planta 3D y el tablero de tanques van en «Tanques y planta 3D» (dice los kg y lotes); se arman solo al abrirlo y se quedan abiertos al volver. En Panel general siguen abiertos.
- **Lo secundario se pliega** y se abre con un toque (se queda abierto mientras se usa; con teclado, Enter): fotos y notas (la cuenta de notas se ve cerrado), y en el lote: tanques de este lote (el tanque y los kg se ven cerrado), precio de compra (el total se ve cerrado) y movimientos de inventario. El conteo final y el cierre del lote siguen a la vista.
- **Menú más corto:** sin Panel general (está en el selector de maquila, «Todas las maquilas») ni Administración (está en el círculo del perfil); sin subtítulos de relleno («Resumen», «Elige qué llenar», «Como el Excel»); los conteos y avisos se quedan. Temperatura pasa a Operación.
- **Orden:** el desglose del peso bruto (por cliente y de toda la orden) se pliega; el total se ve en el renglón.
- **Mortalidad final:** sin las cuatro gráficas vacías ni la tarjeta vacía de salidas; la fórmula va en «¿Cómo se calcula?».
- **Temperatura:** «Nueva lectura» primero; los rangos debajo de la tabla.
- «Ver historial» ya no repite «Se muestran solo los abiertos y recientes».
- Títulos en orden (h1 → h2) en Mortalidad, Temperatura, Administración, Embarque y el lote.

### Pruebas
- Nueva `v134_t.py` (en 1440, 1180, 820 y 390 px: encabezados, botón arriba, plegables cerrados y que se abren con toque y teclado, lo escrito no se pierde, menú, Panel general y Administración siguen a mano).
- Resultado: 67 grupos, 3,666 verificaciones, TODO BIEN.
- Las pruebas que tocan algo dentro de un plegable lo abren primero (`ABRIR`/`PLEG`); `maquilas_t` abre el Panel general desde el selector de maquila.

## 1.33.0 · 5 de noviembre de 2026

Pedidos del usuario (5/nov, con capturas del iPad): quitar el teléfono del sitio; las tallas (851-1220 g) salían como teléfono para marcar; «Instalar app» no hacía nada en iOS; ya no se podía corregir una hielera completada ni con el teclado; el teclado se trababa en iOS; en iPad el teclado tapaba las hieleras; costaba encontrar cómo editar y borrar órdenes y entradas; no dejaba borrar una orden con hieleras; la pantalla no llevaba a donde se tocó; muchos campos sin saber por dónde empezar; faltaba el peso bruto en el packing list. Y el cambio de fondo: **la app es una herramienta para llenar los formatos, no un programa que obliga a empezar por la Entrada** (eligió: inicio con formatos, menú sin números con avisos suaves, formatos por rol, todo en esta versión).

### Cambiado
- **Formatos (nuevo inicio de la vista completa).** «¿Qué formato vas a llenar?»: Recepción de langosta, Orden de empaque, Empaque de hieleras, Embarque y packing list, Temperatura de tanques, Conteo final y mortalidad, Hojas para imprimir y Panel. Cada uno abre directo, sin orden fijo; solo salen los que el rol puede llenar (el Encargado de piso no ve Orden de empaque). El logo y el menú («Formatos», arriba) regresan aquí. Modo piso sigue igual (ya era así).
- **Menú sin números** (antes 1 Entrada · 2 Órdenes · 3 Empaque · 4 Embarque) y Panel dice «Resumen» en lugar de «Siguiente paso». Las guías dicen «Formato» en lugar de «Paso N de 4» y ya no traen «Siguiente: …».
- **Lote sin entrada:** el aviso es un recordatorio gris, no amarillo de alarma (empacar sin entrada es válido).
- **Empaque en iPad:** el teclado va a un lado de las hieleras desde 34rem de ancho (iPad horizontal y vertical), más angosto (44 % del ancho, entre 14 y 26rem); las hieleras en tarjetas de 8rem. Antes, en iPad horizontal con menú, el teclado iba abajo y tapaba casi toda la pantalla.
- En el teclado de Empaque, «‹ Anterior» y «Siguiente ›» (el lector de pantalla sigue diciendo «Hielera anterior/Siguiente hielera»), para que todo quepa en un iPad con texto «Muy grande». El menú lateral se desplaza en vez de encimar renglones con texto grande.
- **Teclado en iOS:** cada tecla cuenta al levantar el dedo (un toque largo con guante ya no se pierde), sin lupa ni menú de copiar, la tecla se ve apretada, y sin zoom por doble toque en toda la app. El «click» de después se ignora para no contar dos veces.
- **Corregir hieleras completadas:** en tablet y celular tocar una hielera completada abre el teclado aunque se haya cerrado con ✕ (el teclado del iPad no salía solo). La hielera tocada queda a la vista, no detrás del teclado; al abrir un cliente también.
- **Embarque cerrado:** en Empaque sale «Reabrir para corregir» (Administrador, con confirmación; reabrir regresa al tanque lo que salió al cerrar). Antes solo decía que ya no se podía.
- **Eliminar orden:** botón arriba junto al título y también **con hieleras empacadas**: la confirmación dice cuántas se borran (también las grises); si su embarque está cerrado, primero pide reabrirlo.
- **Entrada:** cada fila trae **Ver · Editar · Eliminar** (antes solo «Abrir»); Editar abre el lote con su formulario y Eliminar con «Confirmar eliminar» a la vista.
- **Packing list con peso bruto:** en el PDF (resumen y una columna por consignatario, con total si hay varios) y en la tarjeta de la orden.
- **Instalar en iPhone/iPad:** la ventana dice los 3 pasos con el ícono de Compartir y dónde está (iPad arriba a la derecha; iPhone abajo o en «···»). Nuevo «Instalar app» en el menú del perfil para volver a verla (Android: abre la instalación).
- **Tallas que no son teléfono:** `format-detection` apagado en la app y en el sitio.
- Sitio (`propesa-sitio`): sin teléfono; «Escríbanos» (correo) es el botón principal.

### Pruebas
- Nueva `v133_t.py` (formatos por rol en 1440/390/1180, sin números, instalar en iPad, teclado a un lado en 1080×810 y 810×1080, un toque = un número, corregir con el teclado cerrado, reabrir embarque, peso bruto en el PDF, Editar/Eliminar de Entrada). `eliminar_orden_t.py`: la orden con hieleras ya se puede borrar. `menu_t.py`: «Instalar app» en el menú. `inicio_t.py`: versión 1.33.0.

## 1.32.1 · 5 de noviembre de 2026

Pedido del usuario (5/nov): «para entrar tengo que picar 3 veces Iniciar sesión desde propesa.org», «no hay animación cuando el acceso sale de lado» y «demasiado azul marino en el inicio de sesión, me deja empalagado» (eligió la opción A: formulario blanco).

- **Un clic menos desde propesa.org.** El «Iniciar sesión» del sitio abre `app.propesa.org/#entrar` y el cajón con el correo y la contraseña sale solo, deslizándose, listo para escribir. La dirección queda sin `#entrar` (recargar no lo repite). Abrir app.propesa.org directo sigue igual.
- **El cajón se ve deslizarse.** Antes tardaba 0.32 s con una curva que hacía casi todo el recorrido en el primer cuadro (parecía un salto). Ahora 0.55 s con una curva más pareja; la marca se recorre un poco a la izquierda (solo en pantallas anchas) y el formulario entra un instante después. Cerrar es más rápido (0.3 s). Si el equipo pide «reducir movimiento», aparece con un fundido corto en vez de no animarse.
- **Menos azul marino.** El cajón del formulario es blanco (en tema claro y oscuro): título azul marino, «Acceso por rol» y el botón **Entrar** en azul océano `#0472AB` con texto blanco, textos en gris azulado. El fondo oscurecido ya no es azul marino sino un gris oscuro neutro. La marca y la vista previa no cambian.
- Pruebas: `acceso_t.py` (+12: duración del deslizamiento, cajón blanco, Entrar azul océano, `#entrar` en computadora y celular con tema oscuro, entrar con un solo clic en Entrar, reducir movimiento). `inicio_t.py`: versión 1.32.1.
- Sitio (`propesa-sitio`): los dos «Iniciar sesión» (cabecera y pie) apuntan a `https://app.propesa.org/#entrar`.

## 1.32.0 · 3 de noviembre de 2026

Pedido del usuario (3/nov): «que mi pantalla de inicio de sesión se vea como esta» (captura de otra plataforma: marca con una vista previa de la app y el formulario). Después pidió: tanques con canastas pero no tan llenos, las canastas como las de verdad, los filtros y todo como en la plataforma, el lado blanco en azul, quitar «Plataforma marítima» del acceso y un botón para iniciar sesión en vez de desplazarse, con el correo y la contraseña saliendo de lado.

### Cambiado
- **Nuevo acceso.** Toda la pantalla: logo, «Cada lote de langosta, de la entrada al embarque.», el flujo Entrada → Órdenes → Empaque → Embarque, el botón blanco **«Iniciar sesión»** y una vista previa de Panel general que se sale por la orilla. Sin desplazarse en ningún tamaño.
- **El formulario sale de lado** (cajón azul a la derecha; en celular ocupa toda la pantalla): «Iniciar sesión», «Bienvenido de nuevo…», Correo, Contraseña, Entrar (blanco), qué hacer si olvidaste la contraseña y la versión. Se guarda con ✕, Escape o tocando afuera. Llegar a un campo con el teclado o el administrador de contraseñas también lo abre. Si hay un aviso (sesión cerrada) ya sale abierto.
- **La planta de la vista previa es el mismo dibujo de «Planta en 3D»** (`t3Inner`): tanques, filtros con barandal amarillo, paredes, cortinas, letreros y placas TANQUE 1–6, con 142 canastas de muestra fijas (T5 vacío) y la cámara quieta. Es un dibujo: no usa datos, no se puede tocar y el lector de pantalla lo ignora. No cambia el estado de la planta real.
- **Ojo para ver la contraseña** (también en Configuración inicial, uno por campo).
- Configuración inicial usa la misma pantalla, con el formulario ya abierto (botón «Crear Administrador»).
- Sin «Plataforma marítima» en el acceso (ahora «Acceso por rol» / «Primer uso»).

### Pruebas
- Nueva `acceso_t.py` (botón y cajón de lado, sin desplazarse, dibujo real de la planta, canastas, ojo, Enter, tamaños 390/820/1180/1440, texto «Muy grande», tema oscuro, Configuración inicial). `inicio_t.py`: versión 1.32.0.

## 1.31.4 · 3 de noviembre de 2026

Pedido del usuario (3/nov): el sitio público vive en `propesa.org` y su botón «Iniciar sesión» manda a la plataforma en `app.propesa.org`.

### Cambiado
- **Vista previa al compartir el link:** ahora apunta a `https://app.propesa.org/` (antes `https://propesa.org/`, que pasa a ser el sitio público).

### Pruebas
- `vista_previa_t.py`: espera `app.propesa.org`. `inicio_t.py`: versión 1.31.4.

## 1.31.3 · 3 de noviembre de 2026

Pedido del usuario (3/nov): «dentro de los tanques, si selecciono un lote, que se guarden los demás para poder ver qué lote es el que seleccioné; y que toda la caja cambie de color para que resalte».

### Cambiado
- **Tanques en 3D · tocar una canasta:** se guardan (dejan de verse) las canastas de los demás lotes del tanque y las del lote elegido se pintan completas de azul (con su listón de talla encima). Solo quedan los letreros de ese lote y de su maquila.
- La tarjeta de la canasta trae **«Ver todas las canastas»** para volver a ver todo (también ✕, tocar otro tanque o «Ver toda la planta»).
- Si en un lugar hay varias capas de canastas, la caja se queda y se pinta cuando alguna de sus capas es del lote elegido.

### Pruebas
- `tanques3d_t.py`: se guardan los demás lotes (también con dos lotes en el mismo tanque), color de la canasta elegida, letreros, «Ver todas las canastas». `inicio_t.py`: versión 1.31.3.

## 1.31.2 · 3 de noviembre de 2026

Pedido del usuario (3/nov): «lo del andén de recepción y de selección y lavado no me gustó que sean anuncios flotantes; ponlo en la pared y que no se mueva».

### Cambiado
- **Tanques en 3D:** «ANDÉN DE RECEPCIÓN» y «SELECCIÓN Y LAVADO» ahora son letreros pegados a la pared, a la izquierda de su cortina (como en las fotos de la planta). Ya no flotan ni giran con la cámara; se esconden con su pared cuando la pared estorba la vista.

### Pruebas
- `tanques3d_t.py`: los dos letreros van en la pared, no en la capa de letreros. `inicio_t.py`: versión 1.31.2.

## 1.31.1 · 3 de noviembre de 2026

Pedido del usuario (3/nov): «en el panel general el tanque 3D sea lo primero que se muestre».

### Cambiado
- **Panel general:** la planta en 3D va hasta arriba, justo debajo del título, antes de los totales, la tabla por maquila y el tablero de tanques. El tablero plano y su detalle siguen donde estaban.

### Pruebas
- `tanques3d_t.py`: el 3D está arriba de los totales y las tablas del Panel general. `inicio_t.py`: versión 1.31.1.

## 1.31.0 · 2 de noviembre de 2026

Pedido del usuario (2/nov): «un tablero de tanques en 3D como mi piso real, con las cajas adentro, y que al tocar un tanque la cámara se acerque». Plan, fotos y decisiones en el proyecto (`claude/PLAN_TANQUES_3D.md`); prototipo aprobado el 2/nov.

### Agregado
- **Planta en 3D** arriba del tablero de tanques, en **Entrada** (la maquila abierta) y en **Panel general** (todas las maquilas). El tablero plano y su detalle siguen abajo igual.
- La planta como es: T1–T4 en una columna con su filtro elevado (plataforma blanca, barandal amarillo) en el extremo este; T6 y T5 junto a T3 y T4; T5 con filtro al oeste y T6 sin filtro; área de recepción con «Andén de recepción» y «Selección y lavado».
- **Canastas** en cada tanque, calculadas: kg de cada talla de cada lote ÷ «kg por caja en tanque» del lote. Llevan el **listón del color de la talla de su maquila** (si una maquila tiene su talla y color, sale con ese color). Incompleta = borde punteado. Lote que pasó los días de su proveedor = borde rojo; último día = ámbar. Si en un lugar hay más de una capa, se ve una caja más alta.
- Encima de cada tanque: canastas, kg y **días del lote más viejo**.
- **Tocar un tanque:** la cámara se acerca, elige ese tanque en el tablero de abajo (mismo detalle de siempre) y enseña un letrero por maquila y uno por lote con sus días. «‹ Ver toda la planta» (o Esc) regresa.
- **Tocar una canasta:** lote, maquila (en Panel general), talla, kg, proveedor y días en tanque, y «Abrir lote ›». Se marcan las demás canastas de ese lote.
- **Mover la vista:** un dedo gira e inclina; dos dedos mueven y acercan; con mouse, rueda y clic derecho; botones de 48 px ⟲ ⟳ + − ⌂.
- «Ocultar 3D» / «Ver tanques en 3D» (se recuerda en cada equipo).
- Lote sin «kg por caja en tanque»: aviso rojo «… no tiene kg por caja en tanque · Completar ›» que lleva al lote.

### Cómo está hecho
- Sin librerías: transformaciones 3D de CSS (`t3View`, `t3Data`, `t3Inner`). Letreros en una capa plana encima, colocados con la misma cámara (`t3Proj`): no se esconden por errores de orden del navegador y se leen nítidos. La cámara se anima con código (respeta «movimiento reducido»).
- Para Android y iPad: ninguna pieza cruza a otra, cada caja dibuja solo los lados que ve la cámara, la profundidad crece con el acercamiento y la escena no se vuelve a armar si no cambió nada.
- Sin cambios en los datos ni en Supabase.

### Pruebas
- Nueva: `tanques3d_t.py`. `rendimiento_t.py` mide Entrada con y sin 3D (un año de datos, CPU 4×: +28 ms; límite +40 ms). Actualizada: `inicio_t.py` (versión 1.31.0).

## 1.30.1 · 2 de noviembre de 2026

Pedidos del usuario (2/nov).

### Arreglado
- **Corregir una hielera ya guardada con el teclado:** la letra del color + Enter ahora sí guarda el color nuevo (en la vista completa se quedaba como estaba). También con piezas nuevas. Vista completa y Modo piso.

### Agregado
- **Hojas para imprimir con vista previa:** cada hoja enseña su primera página tal como sale en el PDF (la dibuja el mismo código). Tocarla la agranda; tocarla otra vez la achica.
- **Paquete de cada orden** (en Hojas para imprimir): «Descargar paquete» baja un .zip con la orden (con su hoja de empaque), el packing list, el informe de cada embarque y el plan de carga del camión mientras el embarque siga abierto.

### Pruebas
- Nueva: `v1301_t.py`. Actualizada: `inicio_t.py` (versión 1.30.1).

## 1.30.0 · 1 de noviembre de 2026

Pedido del usuario (1/nov): «la cuenta de consulta o cliente no debería de mirar información sensitiva; solo es para que puedan ver qué hay y vender, no mis precios ni mis maquilas». Etapa 1 del plan de construcción.

### Cambiado
- **Consulta y Cliente son una sola cuenta: «Solo inventario».** En Administración → Usuarios se elige el rol y las maquilas que ve (una o varias). Entra a «Disponible», **en español**: kilos y hieleras por talla de esas maquilas, **sumados y sin decir de qué maquila son**, y lo recibido en 7 días. No ve ninguna otra pantalla.
- Una cuenta sin maquilas no ve inventario («Pídele al Administrador que te lo asigne»). Una cuenta de Consulta vieja se trata igual.
- Cada maquila tiene su hoja de disponible (antes solo PROPESA).

### Base compartida (aplicada el 1/nov/2026 con permiso del usuario)
- `supabase/migrations/20261101_solo_inventario.sql`: columna `mq` en perfiles; la cuenta de solo inventario solo lee las hojas de sus maquilas y su propio perfil, sin fotos; las cuentas Consulta pasan a Solo inventario con PROPESA. Ensayada en la base real dentro de una transacción que se deshizo: Consulta pasa de leer 279 registros a 1; piso y Administrador sin cambios.

### Pruebas
- Nueva: `v130_t.py` (pantalla, alta con maquilas, suma de dos maquilas, sin datos sensibles, y con la base de mentira: solo le llega la hoja de su maquila). `supabase_falso.py` imita las reglas nuevas. Actualizadas las pruebas que usaban la Consulta vieja.

## 1.29.0 · 1 de noviembre de 2026

Pedidos del usuario después de probar la plataforma (1/nov).

### Arreglado
- **«Crear orden» se quedaba sin formulario.** Si se tocaba «Editar» en una orden y se salía sin guardar ni cancelar, la siguiente orden nueva no enseñaba «Destino y consignatario» (y «Falta el destino · Agregar» no llevaba a nada). Ahora lo abierto en una orden no pasa a otra.
- **El aviso de arriba se encimaba en la barra de arriba** (Modo piso y celular): ahora sale siempre debajo de la barra y encima de todo lo demás.

### Agregado
- **Llenar hieleras solo con el teclado** (vista completa y Modo piso): tocar la hielera → escribir las piezas → la letra del color (**R** Rojo, **V** Verde, **B** Blanco, **A** Amarillo; la primera letra del nombre del color de la maquila) → **Enter** guarda y pasa a la siguiente. La letra solo elige; Enter guarda. Con mouse, cada botón de color enseña su letra.
- **Piezas empacadas:** «55 piezas empacadas» junto a «completadas · pendientes» (Empaque y Modo piso) y en «Lo que falta por empacar» de la orden.
- **Cambiar el consignatario de una línea aunque ya tenga hieleras empacadas** («Editar consignatario u hieleras» en la orden). Las hieleras se van al embarque del nuevo consignatario; no deja poner uno que ya está en la orden ni pasar a un embarque cerrado.
- **Atajos para editar la orden:** «Cambiar consignatario o editar la orden ›» en Empaque y «Cambiar ›» junto al consignatario en la hoja de empaque. En Órdenes el botón dice «Abrir o editar».

### Cambiado
- **Hoja de empaque:**
  - Hora inicial y final en **12 h con a. m./p. m.** («730» se escribe 7:30). Se sigue guardando en 24 h; la tarjeta, el correo y el PDF la enseñan en 12 h.
  - **Placas** en mayúsculas mientras se escriben.
  - **Tanques de origen** se tocan (T1…T6, se pueden varios) en vez de escribirse. La app sigue proponiendo los de los lotes empacados.
  - **Al completarla se cierra** con una animación corta y queda una tarjeta: horas, quién realizó, evaluación y placas, con «✔ Hoja de empaque completa» y «Ver o corregir hoja».
- **Embarque · «Mover hieleras»:** se hace en el camión mismo: el dibujo se vuelve las 10 celdas para tocar (cola a la izquierda, cabina a la derecha) y lo de la celda elegida sale pegado al camión. Ya no sale otra cuadrícula abajo.

### Pruebas
- Nueva: `v129_t.py`. Actualizadas: `hoja_t.py` (hora en 12 h, hoja que se cierra), `inicio_t.py` (versión 1.29.0).

## 1.28.1 · 29 de octubre de 2026 (incluida el 1/nov en la 1.29.0)

### Arreglado
- **Aviso falso «No se pudo guardar la copia de este equipo · La memoria del navegador está llena».** La memoria no estaba llena: el navegador (sobre todo el iPad al dormir o quedar en segundo plano) cierra su conexión con la memoria del equipo y la app seguía usando la conexión cerrada. Ahora abre una nueva y vuelve a guardar. El aviso solo sale si de verdad no se puede guardar.
- Prueba en `v129_t.py`: con la 1.28.0 falla («The database connection is closing») y ahora pasa.

## 1.28.0 · 29 de octubre de 2026

Pedido del usuario (29/oct): quitar la gris del teclado de Empaque y tener otro lugar para agregar hieleras grises, como extra.

### Cambiado
- **La categoría Gris (despatada) ya no se elige al empacar:** salió del teclado, de los botones de cada hielera y de «Poner a todas las vacías» (vista completa y Modo piso). Sigue existiendo en Entrada, tanques, Mortalidad final y precios.

### Agregado
- **Hieleras grises · extra**, abajo de las hieleras del cliente (vista completa y Modo piso): se escriben las piezas y «+ Agregar hielera gris». Sale del lote elegido arriba. Quitar pide confirmación.
  - **No cuentan para las hieleras pedidas:** la línea sigue «1 de 4» y se completa sin ellas; en Modo piso no ocupan lugar. En «Hieleras por talla» sale «+ 1 hielera gris extra».
  - **Sí van con el cliente:** en el packing list (con su número de hielera), en las hieleras, tallas y peso bruto del embarque (con el mismo peso por hielera de la línea), y sus kilos salen del tanque (despatada) al cerrar el embarque.
- Ojo: una hielera gris empacada antes de esta versión ahora cuenta como extra (si una línea la usaba como pedida, vuelve a decir que falta 1).

### Pruebas
- Nueva: `v128_t.py`. Actualizada: `inicio_t.py` (versión 1.28.0).

## 1.27.1 · 29 de octubre de 2026

Pedido del usuario (29/oct): «Hieleras por talla» más visual y colorido, y que diga qué falta empacar.

### Cambiado
- **Hieleras por talla** (al empacar y en la orden) ya no es una tabla de «Pedidas / Empacadas»:
  - Arriba, un aviso grande: «Faltan 3 hieleras por empacar · Empaca: 1 Chica · 1 Grande · 1 Jumbo», con una ficha del color de cada talla, el conteo «1 de 4 empacadas» y una barra de avance pintada por talla. Azul mientras falta, verde con «✔ Ya están todas las tallas», rojo si hay hieleras de más (y aun así dice lo que falta).
  - Una tarjeta por talla, teñida con su color: nombre, gramaje, «1 de 1» y «Falta N», «✔ Lista» o «⚠ De más +N». Un cuadrito por hielera: lleno con ✓ = empacada, punteado = falta, rojo con + = de más. Con más de 24 hieleras en una talla se ve una barra.
  - Usa los colores de talla de cada maquila (Administración → Tallas). Claro y oscuro; en celular se esconde el gramaje.

### Pruebas
- Nueva: `v1271_t.py`. Actualizada: `inicio_t.py` (versión 1.27.1).

## 1.27.0 · 29 de octubre de 2026

Pedidos de la junta con el usuario (29/oct). «Cooperativa» = maquila: tallas y colores por maquila (Administración → Tallas), Mortalidad final aparte por maquila, el Panel general con todas y «+ Nuevo consignatario» **ya existían**; no se tocaron.

### Agregado
- **Lo más viejo primero en Empaque.** Los lotes salen del más viejo al más nuevo (por fecha de entrada) y el primero con kilos queda elegido, con «Más viejo · usar primero». Se puede cambiar. En Modo piso se sigue preguntando «¿De qué lote sacas las langostas?», con el más viejo primero y marcado «usar primero».
- **Días máximos en tanque por proveedor** (Administración → Proveedores; vacío = sin límite). Si un lote los pasa: aviso rojo en el lote con «Ir a Empaque», notificación, y en Empaque sale antes que los demás con «⚠ 5 días · aguanta 3». En su último día dice «Último día en tanque» y también va primero.
- **Orden variada:** en la línea de la orden, «Repartir tallas: lo más viejo primero» llena las hieleras por talla con lo más viejo de los tanques (descuenta lo que otras órdenes ya pidieron). Se pueden cambiar antes de guardar. Si no alcanza, dice cuántas sí.
- **Máximo 35 langostas por hielera**: no se guarda una hielera con más (vista completa, Modo piso y al corregir; avisa al guardar).

### Pruebas
- Nueva: `v127_t.py`. Actualizadas: `cajas_auto_t.py` (40 y 50 piezas → 34 y 35), `estados_caja_t.py` (corregir a 34 piezas), `teclado_movil_t.py` (55 → 25 piezas), `inicio_t.py` (versión 1.27.0).

## 1.26.0 · 29 de octubre de 2026

Dos pedidos del usuario: los camiones en pestañas con su propio PDF y una campana de notificaciones.

### Agregado
- **Camiones en pestañas.** Con dos camiones o más, arriba del plan de carga sale una pestaña por camión (como las del navegador): se ve un camión a la vez, con sus consignaciones abiertas y **su propio PDF** («PDF del Camión 2», archivo `Plan_de_carga_Camion_2`). «Pasar a → Camión nuevo» abre la pestaña del camión nuevo. Con un solo camión, la pantalla y el PDF quedan como antes. Los embarques cerrados siguen abajo, fuera de las pestañas.
- **Notificaciones (campana con contador)** en el encabezado, en la vista completa y en Modo piso. Trae, de la maquila abierta:
  - **Falta capturar o resolver:** entradas con fecha, hora o código por revisar; existencia negativa (Administrador); órdenes sin líneas o con hieleras por empacar; pendientes de cada embarque (peso, tallas, hoja de empaque, salida incompleta…); embarques ya empacados que falta cerrar. No se descartan: se quitan solos al resolverlos.
  - **Recientes · 7 días:** entradas y órdenes nuevas, y embarques cerrados.
  - Tocar una lleva a donde se resuelve. Lo reciente queda visto al tocarlo o con «Marcar todo como visto» (se guarda en el equipo, por usuario). El contador = pendientes + recientes sin ver.

### Pruebas
- Nueva: `v126_t.py`. Actualizadas: `camiones_t.py` y `v125_t.py` (un camión a la vez, en pestañas), `inicio_t.py` (versión 1.26.0).

## 1.25.0 · 27–28 de octubre de 2026

Prueba de la v1.24.0 con los Excel de Martha **capturados por la pantalla** (77 recepciones, 54 envíos con 3,728 hieleras una por una, 62 salidas) y pedidos del usuario.

### Agregado
- **Una orden con hieleras de varias maquilas.** En Empaque salen aparte los lotes «De otra maquila» (con «MAQUILA DAVID»). Al cerrar el embarque los kg salen del tanque de esa maquila (y reabrir los regresa). El lote de la otra maquila enseña «En órdenes de otra maquila»; tocarlo entra a su maquila.
- **Panel general: tanques de todas las maquilas juntas** (mapa T1–T6; al tocar un tanque, cada maquila con sus tallas y lotes).
- **Otro tanque con kg exactos por talla** en la entrada (vista completa y Modo piso). Ya no se reparte solo.
- **Camión compartido entre maquilas**: el plan de carga junta los embarques abiertos de todas; «Pasar a» funciona entre maquilas.
- **Fecha en las salidas** (congelar, basura, recuperación, débil): el Balance de un periodo pasado ya las cuenta.
- **Cambio de talla** en el lote (resorteo en el tanque) para resolver la «salida incompleta»; luego «Volver a descontar».
- **Aviso de código de lote mal escrito** (p. ej. WLRCOO51026 o sin la clave del proveedor) y se puede corregir el código mientras el lote no tenga hieleras.
- **Rangos de temperatura internos** (28–29/oct), sacados de las temperaturas del Excel. **Agua:** Óptimo hasta 57 · Normal 57.1–60 · Advertencia 60.1–62 · Alerta 62.1–64 · Crítico más de 64 °F. **Producto:** Óptimo hasta 60 · Normal 60.1–63 · Advertencia 63.1–66 · Alerta 66.1–68 · Crítico más de 68 °F. Advertencia en ámbar; Alerta y Crítico en rojo con aviso. En Temperatura (con la tabla, y la de la industria como referencia), tablero de tanques, al guardar entrada o lectura y en el PDF.
- **La orden ya no pide hieleras de Despatada** (29/oct): es merma. En Empaque se sigue pudiendo marcar una hielera Gris; las órdenes viejas que la pedían la siguen enseñando.
- **Despatada = merma** en Mortalidad final (28/oct): esperado para el conteo final sin despatada; merma = mortalidad + despatada recibida, en % de lo recibido (lote, tabla, gráficas, Modo piso y PDF).

### Corregido
- «Camión nuevo» con un solo embarque no hacía nada: ahora sale apagado («va solo»).
- «Langostas vivas al llegar» solo enseñaba los últimos 30 envíos: ahora todos.
- PDF de Envíos de Abel contaba cajas ÷ 16: ahora con el kg de producto (÷ 15).

### Pruebas
- Nueva: `v125_t.py`. Actualizadas: `traslados_t.py` (kg por talla), `avisos_entrada_t.py` (aviso de código), `inicio_t.py` (versión 1.25.0), `ordenes_t.py` y `temperatura_t.py` (rangos), `salidas_t.py` (esperado sin despatada). **56 grupos, ~2,860 verificaciones, TODO BIEN** (`fotos_t` a veces falla en la corrida completa por tiempos de la base de mentira; sola pasa).
- Prueba con los Excel por la pantalla en la v1.25.0: `docs/PRUEBA_EXCEL_v1.25.0.md` (balance 17–27 sep = 88.27 a favor).

## 1.24.0 · 27 de octubre de 2026

Cinco pedidos del usuario: logotipo de cada maquila, vivas al llegar en Revisión, ver qué falta por empacar, juntar/separar embarques claro y los colores de las consignaciones.

### Agregado
- **Logotipo de cada maquila.** Emblema con sus iniciales (Abel: hexágono ámbar «A»; David: círculo turquesa «D»; Luis Arce: escudo lila «LA»; una maquila nueva toma el siguiente) + «MAQUILA» + el nombre. Va en el menú (con una franja de su color arriba), en el encabezado de Modo piso, en el celular (barra de arriba; tocarlo cambia de maquila), en «Cambiar de maquila», en el Panel general y en Administración → Maquilas. PROPESA conserva su logo.
- **Lo que falta por empacar.** La orden tiene arriba «Lo que falta por empacar»: cada consignatario con lo que falta por talla (p. ej. «Falta: 1 Chica · 3 Mediana · 1 Grande · 1 Jumbo») y su botón para empacar; «✔ Todo empacado» cuando ya está. Órdenes y Empaque también dicen lo que falta por talla en cada renglón.

### Cambiado
- **Langostas vivas al llegar al destino** (con el % que reporta el cliente y la temperatura de arribo) se captura en **Revisión → Mortalidad final**, un renglón por envío. El embarque ya no lo captura: avisa y lleva ahí («Ir a Mortalidad final ›»).
- **Juntar y separar embarques en un solo lugar: el embarque.** «Órdenes en este embarque» tiene «Sacar de este embarque» en cada orden y «Puedes juntar aquí» con las órdenes del mismo destino y consignatario. Antes de cambiar nada enseña **Ahora → Así queda** (hieleras y nombre de cada embarque) con «Sí, juntar / Sí, sacarla» o «Cancelar»; después dice qué pasó y deja **Deshacer** (y «Ver el embarque nuevo ›»). La orden ya no tiene selector ni «Unir»: dice en qué embarque va y lleva a él.

### Corregido
- **Los colores de las consignaciones no coincidían con Administración.** Sin color elegido, cada embarque tomaba un color por turno (dos del mismo consignatario podían salir distintos) y Administración enseñaba otro. Ahora el color se toma siempre del consignatario, el mismo que enseña Administración, en Embarque, el plan del camión, Modo piso y Revisión; también en los embarques cerrados y cuando otro equipo cambia el color.
- Tocar el campo «Temperatura de arribo» volvía a dibujar la pantalla y lo cerraba.

### Pruebas
- **55 grupos, 2,793 verificaciones, TODO BIEN.** Nueva: `v124_t.py`. Actualizadas: `e2e.py`, `envios_t.py`, `maquilas_t.py`, `sincronizacion_t.py`, `generar_datos.py`. `inicio_t.py` revisa la versión 1.24.0.

## 1.23.0 · 26 de octubre de 2026

Pedido del usuario: «necesito que el nombre de la maquila esté en grande y que sea claro distinguir».

### Cambiado
- **PDF: la maquila en grande.** Debajo del logo, una banda azul marino con «MAQUILA» y el nombre en letras grandes (PROPESA, ABEL, DAVID, LUIS ARCE) y «Datos solo de esta maquila». En las demás páginas, «MAQUILA ABEL» en una etiqueta azul arriba a la derecha. Ya no va escondido en el subtítulo.
- Formato 06 (hoja de empaque) en el PDF: las columnas de talla también van a color.

### Pruebas
- `pdf_tallas_t.py` revisa la banda; `excel_reales_t.py` busca «MAQUILA ABEL». `inicio_t.py` revisa la versión 1.23.0. **54 grupos, 2,722 verificaciones, TODO BIEN.**

## 1.22.0 · 26 de octubre de 2026

Pedido del usuario: «quiero que en los pdf salga el color respectivo de cada talla y también gramaje… determinado a cada maquila… que toda la tabla sea de cada color respectivo para que sea más visual».

### Agregado
- **Leyenda de tallas en los PDF:** arriba de cada PDF con tallas (Entrada, Órdenes, Packing list, Embarque, Recepción, Envíos, Existencia, Congelación) sale una tarjeta por talla con su color, nombre, gramaje (p. ej. «611-850 g») y nombre del color. Son las tallas de la maquila del PDF: si Abel tiene Chica café de «26-32 piezas», su PDF lo dice así.
- **Tablas a color:** cada columna de talla (y de categoría: Rojo, Verde, Blanco…) lleva el encabezado de su color y toda la columna teñida de ese color; el total, un poco más fuerte. En Órdenes, cada renglón de talla va de su color; en el detalle por hielera y en Congelación, la celda de categoría o talla va de su color.

### Corregido
- El gramaje solo lleva «g» cuando es un rango de números (antes salía «26-32 PIEZAS g»).

### Pruebas
- Nueva: `pdf_tallas_t.py` (PROPESA y Abel con tallas propias). `inicio_t.py` revisa la versión 1.22.0. **54 grupos, 2,720 verificaciones, TODO BIEN.**

## 1.21.0 · 26 de octubre de 2026

Respuestas del usuario a la segunda tanda de preguntas (6, 9, 12 y 15).

### Agregado
- **Lotes por envío.** El embarque tiene la tabla «Por lote»: hieleras, langostas, kg de producto y tallas de cada lote, con total; cada lote lleva a su pantalla. También en el PDF del embarque (sección «Por lote») y en el informe por correo al cerrar.
- **Modo piso · Cerrar embarque paso a paso.** Elegir embarque → revisar hieleras (con lo que va de cada lote) → pendientes (cada uno con su botón) → cerrar. Solo el Administrador cierra; el piso ve «Avísale al Administrador». La hoja de empaque incompleta sigue solo preguntando.
- **Modo piso · Conteo final paso a paso.** Elegir lote (con lo esperado) → kg contados en una casilla grande (Enter avanza; no acepta más de lo esperado) → confirmar con la mortalidad → «✔ Conteo guardado» con «Contar otro lote», «Corregir» y, para el Administrador, «Cerrar lote».
- Cambiar de modo te deja en lo mismo: Embarque ↔ Cerrar embarque, Mortalidad final o un lote ↔ Conteo final.

### Decidido
- Cerrar con la hoja de empaque incompleta **solo pregunta** (pregunta 9). Órdenes de fechas distintas en un embarque: **se permiten sin aviso** (pregunta 12).

### Corregido
- En Modo piso, las tarjetas grandes de cliente y de lote mostraban un recuadro azul detrás del nombre (el estilo de la pantalla de compradores se aplicaba ahí también).

### Pruebas
- Nueva: `piso_pasos_t.py`. `inicio_t.py` revisa la versión 1.21.0.

## 1.20.0 · 26 de octubre de 2026

Respuestas del usuario a las preguntas pendientes («hazme las preguntas para continuar»): balance de Luis Arce igual que el de PROPESA, los tres avisos, sin rango de temperatura por ahora, y especie en cada orden.

### Agregado
- **Aviso: fecha que no cuadra con el código del lote.** Si la fecha de entrada no es la del código (WLR + clave + ddmmyy; p. ej. WLRCO220926 capturado el 22/06), sale en rojo en el lote y en Entrada. El Administrador toca «Corregir ›» (abre la edición) o «Está bien así». También se avisa al guardar (vista completa y hoja de Modo piso); no bloquea.
- **Aviso: hora de madrugada.** Una entrada entre 00:00 y 04:59 pregunta «¿fue a las 13:30?». Mismo lugar y mismos botones. «Está bien así» se recuerda con la fecha u hora aceptada: si se vuelve a cambiar a otra rara, avisa otra vez.
- **Aviso: salida incompleta.** Al cerrar un embarque, lo que no se pudo descontar del tanque (lote sin entrada, lote ya cerrado o sin kilos suficientes) queda anotado y sale como pendiente del embarque, con el lote, la talla, los kg y el motivo; lleva al lote. Después de corregir la entrada, «Volver a descontar del tanque» lo vuelve a intentar sin descontar doble. Reabrir el embarque lo borra. El embarque cerrado con pendiente sigue a la vista en la lista aunque sea viejo.
- **Especie en cada orden.** Con más de una especie, la orden nueva pide la especie (las de antes son Langosta Roja). Al empacar, en la vista completa y en Modo piso, solo salen los lotes abiertos de esa especie; los lotes sin entrada o «sin lote» que se crean al empacar toman la especie de la orden. La especie se cambia en la orden mientras no tenga hieleras. La lista de órdenes, el PDF de órdenes y la hoja de empaque dicen la especie.
- **Hoja de los compradores por especie:** lo pedido (con tallas y sin tallas) ya resta de su especie; antes solo restaba de los totales por talla.

### Decidido
- **Balance de Luis Arce:** se queda la fórmula del balance de PROPESA (cuenta despatada y congelados); la hoja de Luis Arce del Excel tenía el error (pregunta 21).
- **Rango de temperatura:** sigue sin rango por ahora (pregunta 11).

### Datos
- `R.av` (avisos aceptados, `'f:<fecha>'` / `'h:<hora>'`), `P.sf` (lo que faltó descontar: `[lote, talla, gramos, ne|c|b]`, solo en embarques cerrados), `OR.sp` (especie de la orden). Están en `WN`, `cleanST` y `decodeST`. Sin cambios en Supabase.
- `D/disp.s` lleva un tercer dato por especie: lo apartado sin talla.

### Pruebas
- Nuevas: `avisos_entrada_t.py` y `especie_orden_t.py`. `inicio_t.py` revisa la versión 1.20.0. **52 grupos, 2,620 verificaciones, TODO BIEN.**

## 1.19.0 · 26 de octubre de 2026

Pedidos del usuario después de probar la app con los dos Excel que usa Martha (`RECEPCION_Y_ENVIOS_LANGOSTA_2026-27` y `RECEPCIONES_DE_LANGOSTA_2026-2027`).

### Agregado
- **Maquilas separadas.** PROPESA, Abel, David y Luis Arce (lista editable en Administración → Maquilas). Cada maquila tiene sus propios lotes, movimientos, órdenes, hieleras, embarques, informes y notas: **no se mezclan**, y el mismo código de lote puede estar en dos maquilas (16 de los 19 lotes de Abel tienen el código de un lote de PROPESA). Se comparten usuarios, proveedores, especies, consignatarios, destinos, pesos de la hielera y temperatura de los tanques.
- **Cambiar de maquila tocando el logo** (menú y Modo piso). En PROPESA y en el Panel general se ve el logo de PROPESA; **en otra maquila, su nombre va en lugar del logo** (pedido del usuario).
- **Panel general** (solo el Administrador; es a donde entra al iniciar sesión): todas las maquilas juntas (kg en tanques, recibido en 7 días, hieleras empacadas, embarques abiertos, total) y una tabla de tanques con los kg de cada maquila. «Entrar ›» abre cada una.
- **Tallas de cada maquila** (Administración → «Tallas de <maquila>»): nombre, rango (491-610 o «26-32 piezas»), color (el del tape y la categoría de la hielera), nombre del color y nombre en inglés; agregar y ocultar. Entrada, hoja de Modo piso, tablero de tanques, orden, empaque, embarque, PDF y compradores usan las tallas de la maquila abierta.
- **Despatada como talla** (gris): entra al tanque, se pide en la orden, se empaca y sale al cerrar el embarque. «Kg desperdicio» se queda como estaba.
- **Salidas que no son embarque** en cada lote: para congelar, basura (descompuesta), a recuperación y débil, con nota o folio. Restan del tanque y ya no cuentan como mortalidad. Totales y lista en Mortalidad final y en su PDF.
- **Consignatarios y destinos editables** (Administración): nuevo consignatario (clave, razón social, destinos, dirección, contacto, USCI), editar, ocultar; nuevo destino (ej. TPE · Taipéi), editar, ocultar.
- **% de mortalidad que reporta el cliente y temperatura de arribo** en cada embarque (también cerrado). Salen en Mortalidad final y en los PDF.
- **Precio de compra** en cada lote: USD por kg, USD por kg de despatada, facturado o sin factura, nota y total en dólares. **Solo el Administrador, también en la base**: el precio va en su propio registro (`$/<lote>`) y la base no se lo da ni se lo deja escribir a Piso, Consulta ni Cliente (migración `20261026_precios.sql`, **aplicada en `propesa_bc` el 26/oct** con permiso del usuario; comprobado ahí: Piso y Consulta ven los lotes y 0 precios, el Administrador los ve, Piso no puede escribir un precio y sí lo demás).
- **Lotes en varios tanques y traslados**: en la Entrada (vista completa y hoja de Modo piso) «Otro tanque» con sus kg, su temperatura y sus kg por caja (como «1/2», «57.6/60.3», «34/36» del Excel). En el lote, «Pasar a otro tanque» (kg o todo) con lista y «Deshacer». El tablero de tanques, el Panel general y la hoja de existencia reparten los kilos de cada lote por tanque (tallas en proporción); las salidas y los embarques se toman primero del tanque principal.
- **Hojas para imprimir** (menú → Revisión): las hojas del Excel de Martha en PDF, de la maquila abierta y del periodo elegido: Recepción, Envíos, Existencia en tanques por tallas (cajas de 16 y de 15 kg), Congelación y no apta, Precio de compra (solo el Administrador) y Balance (con la existencia física contada).
- Los PDF de otra maquila dicen «Maquila <nombre>» y su archivo lleva el nombre; conservan el logo de PROPESA (decisión del usuario).

### Decidido
- **Sin tape por envío** (se probó y se quitó el mismo día): el color del embarque es el de su consignatario, como en la v1.15.0. Pedido del usuario: «el color ya va con cada consignatario».

### Corregido
- Datos de consignatarios contra la lista en papel: teléfono (+86 13691775559) y código postal (518000) de Yishunhai, USCI de Xinbang (91440101MA9UUJN96Y). Yishunhai también va a XMN (11 envíos del Excel).

### Datos (sin cambios en Supabase)
- Maquilas: `ST` es la maquila abierta (`MQ`); las demás viven en `STX`. Los registros de PROPESA conservan su clave (`R/<lote>`); los de otra maquila llevan prefijo (`q2:R/<lote>`). Nuevos registros compartidos `Q/<id>` (maquilas), `K/<n>` (consignatarios) y `X/<código>` (destinos); por maquila `Z/tallas`. `L.type` acepta `CONGELACION`, `BASURA`, `RECUPERACION`, `DEBIL` y `L.nt`; `P.ta`, `P.mc`; precio en `R.pr` que viaja como `$/<lote>`; traslados `ST.TQ` como `TQ/<id>`. `D/disp` sale solo de PROPESA y trae los nombres de sus tallas (`n`). El respaldo trae todas las maquilas (`_X`, `_MQ`). Detalle en `docs/DATOS.md`.

### Pruebas
- Nuevas: `maquilas_t` (también con dos equipos y el Supabase de mentira), `tallas_t`, `salidas_t`, `consignatarios_t`, `envios_t` (% del cliente y arribo), `hojas_t`, `precios_t` (precios solo para el Administrador, con el Supabase de mentira), `traslados_t` y **`excel_reales_t`**: carga los datos reales del Excel (`pruebas/datos/excel_reales.json`, sin precios) y compara cada número de las hojas con las fórmulas del Excel. **50 grupos, 2,541 verificaciones, TODO BIEN.**
- `ordenes_t` usaba la fecha fija 17/10/2026 (ya fuera de los 7 días): ahora usa ayer. Las pruebas que esperaban 4 tallas ahora esperan 5 (Despatada); las del logo y de atrás siguen el menú de maquilas y el Panel general. `fotos_t` a veces falla dentro de la tanda completa por tiempo (también en la 1.18.0); sola pasa.

## 1.18.0 · 24 de octubre de 2026

### Agregado
- **Especie en cada entrada.** El formulario de Entrada y la hoja de entradas de Modo piso piden la **especie** (Langosta Roja de inicio). En la hoja de Modo piso va debajo del proveedor («Proveedor y especie»). Se ve en la tabla de Entrada, en el lote y en los lotes de cada tanque; se corrige con «Editar». Los lotes de antes son Langosta Roja. Pedido del usuario.
- **Administración → Especies** (solo el Administrador): agregar, editar el nombre y el nombre en inglés (el que ven los compradores) y ocultar. Una especie oculta ya no se ofrece en nuevas entradas; sus lotes la conservan.
- **Kilos por especie.** El tablero de tanques separa los kilos de cada tanque por especie y talla (con sus hieleras de 15 kg) y arriba suma cada especie en todos los tanques. La pantalla de los compradores dice qué especies hay («Live red lobster and blue lobster…») y, con más de una, agrega «In our tanks by species» por talla.
- **PDF:** el Registro de recepción (Entrada) trae la columna «Especie». La Hoja de empaque (Formato 06) toma la especie de los lotes empacados en la orden (antes siempre «Langosta Roja»), en pantalla, PDF y correo.

### Corregido
- La clase de las casillas de temperatura de la v1.17.1 (`tqv`) era la misma que la de «Vacío» en el detalle del tanque y le cambiaba el ancho. Ahora se llama `tqin`.

### Decisiones (ver `docs/DECISIONES.md`)
- Las órdenes **no llevan especie**: lo pedido que no ha salido resta de los totales por talla, no de una especie. Los kilos por especie de los compradores son lo que hay en tanques.

### Datos
- `ST.ES` (opcional) = `[{id, n, en, off}]`; sin ella se usa `ES0` (Langosta Roja). `R[].sp` (opcional) = id de la especie; sin `sp` = especie 1. En `cleanST`, `WN.E`/`WN.R`, `encodeST` y `decodeST`; viajan como registros `E/<id>` y dentro de `R/<lote>`. La hoja `D/disp` agrega `s` = [[nombre en inglés, g por talla]]. **Sin cambios en Supabase.**

### Pruebas
- `especies_t.py` (nueva, 94 verificaciones): Administración (agregar, repetido, editar, ocultar, la última no se oculta, Consulta no cambia), Entrada en vista completa y Modo piso, editar la especie, lotes de antes, tablero de tanques por especie, PDF de Entrada, Formato 06 (pantalla, PDF y correo), hoja de compradores y su pantalla, registros compartidos, respaldo, sin desbordes en 1180 y 390 px y en 820 px oscuro con texto de 20 px. `inicio_t` (versión 1.18.0). 41 grupos.
- `entradas_t.py`: Enter en el proveedor pasa a la especie y de ahí al tanque. `temperatura_t.py`: usa la fecha de ayer en vez del 16/10/2026 fijo (desde el 24/oct quedaba fuera de la lista de 7 días y la prueba fallaba también en la versión anterior).

## 1.17.1 · 23 de octubre de 2026

### Cambiado
- **Temperatura en Modo piso con casillas grandes.** En «Nueva lectura», dentro de Modo piso, el tanque, la fecha, la hora, las tres temperaturas, «Hoy», «Ahora» y «Guardar lectura» miden 60 px de alto, con números más grandes y casillas más anchas, para usarlas con guantes. La vista completa se queda igual. Pedido del usuario.

### Pruebas
- `piso_t.py`: en Modo piso todas las casillas y botones de «Nueva lectura» miden 60 px o más y los números 20 px o más; la vista completa conserva sus casillas de 130 px. Revisado en 390, 820 y 1440 px, con texto «Muy grande» y en tema oscuro, sin desbordes. `inicio_t` (versión 1.17.1).

## 1.17.0 · 23 de octubre de 2026

### Agregado
- **Temperatura en Modo piso.** Un quinto botón en el inicio de Modo piso, «Temperatura», con cuántas lecturas van hoy («2 lecturas hoy» / «Sin lecturas hoy»; cuenta también las temperaturas de las entradas). Abre la misma pantalla de Temperatura de siempre dentro del Modo piso (sin menú, con «Inicio»): «Nueva lectura», la tabla de los últimos 7 días, el PDF y las fotos. Mismos permisos que antes: Administrador y Encargado de piso capturan; Consulta solo ve. En tablet y computadora el botón va a todo lo ancho debajo de «Cerrar embarque» y «Conteo final». Pedido del usuario (con `/ponytail ultra`).

### Pruebas
- `piso_t.py`: el botón sale con el conteo de hoy y a todo lo ancho, abre Temperatura dentro de Modo piso, guarda una lectura, sin desborde, en 1180 y 390 px. `inicio_t` (versión 1.17.0). 40 grupos.

## 1.16.0 · 23 de octubre de 2026

### Agregado
- **Historial de cambios en Administración.** Una tarjeta «Historial de cambios» con el botón «Ver cambios recientes»: lista los últimos 200 cambios de los últimos 30 días, lo más nuevo arriba, con **cuándo**, **quién**, **qué** (Creó / Cambió / Borró y qué registro: lote, hielera, orden, embarque, temperatura…) y **el cambio** campo por campo («Temp. tanque: 58 → 60»). Solo el Administrador; solo con la base compartida. No pide nada a la base hasta tocar el botón. Pedido del usuario: «ver quién, cuándo y qué valor se cambió… que no ocupe espacio en la base, memoria corta, para arreglar errores».

### Base compartida
- **Sin tabla nueva:** usa `app_records_hist` (v1.4.1), que ya guardaba cada versión anterior. Migración `supabase/migrations/20261023_historial_corto.sql`: el historial **se borra solo después de 30 días**, la hoja de disponibilidad `D/disp` (la recalcula la app) ya no entra al historial, y la función `cambios(lim)` arma la lista (solo devuelve filas al Administrador). Antes: 114 versiones, 112 kB de una base de 12 MB. **Aplicada en `propesa_bc` el 23/oct** con permiso del usuario (no borró nada: lo más viejo era del 16/oct); revisado ahí que un Administrador recibe la lista (187 cambios) y una cuenta Consulta, ninguno.

### Pruebas
- `historial_t.py` (nueva): con el Supabase de mentira, Piso crea un lote y el Administrador lo cambia y borra una lectura; la lista muestra quién, qué y «58 → 60», sin `D/disp`; Piso no recibe nada aunque lo pida directo; aviso sin internet; 1440/820/390 px con texto de 20 px, tema oscuro, botón de 44 px; no sale en modo local. `supabase_falso.py` guarda versiones anteriores y responde `rpc/cambios`. `inicio_t` (versión 1.16.0). 40 grupos.

## 1.15.0 · 23 de octubre de 2026

### Agregado
- **Color de cada consignatario.** Administración → «Consignatarios»: un selector de color por consignatario (el color de su tape). Al cambiarlo, sus embarques abiertos se pintan de ese color en Embarque, en el plan del camión y en los PDF; los embarques nuevos de ese consignatario nacen con él. Los cerrados conservan su color. Mientras no se elija, todo se ve como antes. Solo el Administrador. Pedido del usuario; resuelve la pregunta abierta 10.

### Datos
- `ST.CC` (opcional) = {índice del consignatario: '#rrggbb'}, en `cleanST`, `WN.C`, `encodeST` y `decodeST`. Se comparte como el registro `C/colores`: sin cambios en Supabase.

### Pruebas
- `colores_t.py` (nueva): tarjeta, selector de 44 px o más, abierto toma el color y cerrado no, embarque nuevo, Embarque lo pinta, viaja como `C/colores`, valores malos se ignoran, respaldo, otro rol no lo cambia; en 1440/820/390. `inicio_t` (versión 1.15.0). 39 grupos.

## 1.14.0 · 23 de octubre de 2026

### Agregado
- **Varios camiones.** Embarque muestra un plan de carga por camión (Camión 1, Camión 2…). En cada camión, junto a cada consignación, «Pasar a» la cambia de camión o abre un «Camión nuevo» (solo el Administrador). Las consignaciones nuevas llegan al Camión 1. Los datos de antes se ven igual: todo en un solo camión. Pedido del usuario.
- **Mover hieleras dentro del camión.** «Mover hieleras» abre las 10 celdas en botones grandes (cola a la izquierda, cabina a la derecha): tocar una celda y luego otra las intercambia; con una celda elegida se escribe cuántas hieleras de cada consignación lleva, para dividir una tarima. Avisos en rojo si faltan o sobran hieleras de una consignación o si una celda pasa su capacidad, con «Acomodar lo que falta» y «Volver al acomodo automático». Administrador y Encargado de piso. El acomodo automático es el de siempre (desde la cabina).
- **«Embarques cerrados» aparte.** En Embarque, las consignaciones abiertas y las cerradas salen en secciones separadas; las cerradas dejan el camión.
- El PDF del Plan de embarques trae un plan por camión, con sus avisos.

### Datos
- `P[].tk` (camión) y `P[].ly` (hieleras por celda, 10 números), opcionales, en `cleanST`, `WN.P` y `decodeST`. Viajan dentro de `P/<u>`: sin cambios en Supabase.

### Pruebas
- `camiones_t.py` (nueva): el automático da lo mismo que antes (300 combinaciones), camión nuevo y regresar, intercambiar, dividir, avisos, capacidad, celdas de 44 px o más, sin scroll de lado en 1180/820/390, cerrados aparte, Consulta sin controles, datos compartidos y limpios, PDF con dos camiones. `inicio_t` (versión 1.14.0). 38 grupos, TODO BIEN.

## 1.13.3 · 23 de octubre de 2026

### Cambiado
- **Los pesos de la hielera se editan solo en Embarque.** Se quitó la tarjeta «Peso de la hielera» de Administración; ahora se cambian en Embarque → «Peso del embarque» → «Editar pesos» (solo el Administrador), que es donde se usan. El panel ahora muestra el producto por omisión y el total por hielera (se actualiza al escribir) y que aplica a todos los equipos y a los embarques abiertos. Pedido del usuario. Sin cambios en datos ni en cómo se calcula el peso.

### Pruebas
- `pesos_t.py`: Administración ya no tiene la tarjeta; todo se edita desde «Editar pesos» en Embarque. `inicio_t` (versión 1.13.3). 37 grupos, TODO BIEN.

## 1.13.2 · 22 de octubre de 2026

### Corregido
- **Al compartir el link, la vista previa ya apunta a propesa.org.** Las etiquetas `og:url`, `og:image` y `twitter:image` decían `propesa.vercel.app`, así que WhatsApp, Facebook y Slack mandaban a la dirección de Vercel. La imagen (`og-image.png`) es la misma.

### Documentación
- **`docs/ROADMAP.md` puesto al día con el código.** Se había quedado en la v1.4.0 y marcaba como pendientes cosas que ya funcionan: base compartida (Auth, reglas por rol, sincronización), ids estables, historial de cambios en la base, editar y eliminar órdenes, salida de kilos al cerrar el embarque (pregunta 3, resuelta). Quedan como pendientes reales el correo con PDF (pregunta 16), importar datos viejos, la pantalla del historial, las alertas de temperatura (pregunta 11) y la ocupación de tanques (pregunta 17).

### Pruebas
- `vista_previa_t.py`: las etiquetas usan propesa.org y el encabezado ya no menciona `vercel.app`. `inicio_t` (versión 1.13.2).

## 1.13.1 · 22 de octubre de 2026

### Corregido
- **Empaque (vista completa) con el teclado abierto: las hieleras completadas ya muestran su categoría** (● Verde, ● Rojo…) además de «✔ Completada». Antes la categoría se ocultaba en las completadas y solo se veía más abajo. Pedido del usuario.

### Cambiado
- **Empaque (vista completa): el avance «✔ N completadas · N pendientes · N % completado» y su barra van arriba de las hieleras, quietos**, justo debajo de «Hieleras de …». Antes flotaban abajo, debajo del teclado. «Guardar hieleras» se queda abajo. Pedido del usuario.

### Pruebas
- `categoria_completada_t.py` (nueva): con el teclado abierto, dos hieleras completadas muestran Verde y Rojo; el avance está arriba de las hieleras y no se mueve al desplazar; sin desbordes, en 390/820/1440 px. 37 grupos.

## 1.13.0 · 22 de octubre de 2026

Modo para compradores de fuera (China): ven en vivo lo que hay en los tanques para hacer ventas.

### Nuevo
- **Rol «Cliente (comprador)».** El Administrador lo da de alta en Administración como cualquier usuario. Al entrar ve una sola pantalla **en inglés**, sin menú: **Available stock** (kilos por talla Small / Medium / Large / Jumbo, con hieleras de 15 kg aproximadas y el total disponible), **Received in the last 7 days** (kilos recibidos por día y talla) y «Live · last change hace X min». Se actualiza sola cada pocos segundos.
- **Disponible = lo que hay en tanques menos lo pedido que todavía no sale.** Una orden aparta sus hieleras (por talla) hasta que su embarque se cierra. Lo pedido sin tallas sale como «Reserved, size not assigned yet» y solo resta del total.
- **Al cerrar un embarque, sus hieleras salen solas del tanque** (decisión del usuario del 22/oct; antes la salida se registraba a mano). Un movimiento «Salida a embarque» por lote y talla, con los kg de producto de su orden. El aviso dice cuántos kg salieron. **Reabrir** el embarque regresa esos kilos. Nunca deja un lote en negativo; los lotes cerrados o sin entrada no se tocan.

### Seguridad (base compartida)
- **La cuenta Cliente solo puede leer su hoja de disponibilidad.** La base no le entrega proveedores, lotes, tanques, órdenes, consignatarios, notas, fotos ni los datos del personal, aunque los pida directamente. Migración `supabase/migrations/20261022_cliente.sql` y función `usuarios` con el rol nuevo, **aplicadas en `propesa_bc` el 22/oct** con permiso del usuario. Administrador, Piso y Consulta ven lo mismo que antes.
- De paso, el espacio de archivos «reportes» (vacío) ya solo lo ven Administrador, Piso y Consulta; antes lo podía ver cualquier cuenta.

### Pruebas
- `disponible_t.py` (nueva): cálculo de la disponibilidad, salida automática al cerrar y al reabrir, lote que no queda en negativo, línea sin tallas, pantalla en inglés sin datos internos (390/820/1440 px, claro y oscuro, texto de 20 px), y con un Supabase de mentira: el Cliente solo recibe su hoja y su perfil, no puede escribir, ve los cambios en vivo, y dos Administradores a la vez no se pisan la hoja. 36 grupos, 2020 verificaciones, TODO BIEN; rendimiento con un año de datos dentro de los límites.

## 1.12.0 · 18 de octubre de 2026

Pedidos del usuario después de usar la app en su celular.

### Nuevo
- **Ventana para instalar la app.** Al entrar al sitio, en Android y en computadora sale «Instala la app PROPESA» con «Instalar» / «Ahora no»; en iPhone dice cómo agregarla a inicio. No sale si ya está instalada ni durante 7 días después de «Ahora no». Archivo nuevo `sw.js` (solo deja la app instalable; no guarda nada).
- **Empacar sin lote y conectarlo después.** En Empaque (vista completa y Modo piso) hay «Empacar sin lote»: crea un lote provisional de la orden (SIN-LOTE-ddmm) y se empaca normal. Después, en su página, «Conectar con su entrada» pasa sus hieleras al lote correcto y el provisional desaparece.
- **Agregar un proveedor desde la Entrada** («+ Agregar proveedor…» en la lista, solo Administrador), sin perder lo que ya se escribió; queda elegido y propone su lote. También en la hoja de Modo piso.
- **Editar pesos desde Embarque** (Administrador): «Editar pesos» abre ahí mismo hielera, gel, tarima, producto y caja de cartón.

### Cambiado
- **Fechas y horas se escriben** (sin el calendario ni el reloj de Android, que se trababan): dd/mm/aaaa y HH:MM con botón «Hoy» / «Ahora». Las diagonales y los dos puntos se ponen solos. Hora inicial y final del Formato 06 con «Ahora».
- **Empaque (vista completa): cada hielera se completa sola** al tener piezas y categoría (como en Modo piso). Al terminar la última se cierra el teclado y sale «✔ Listo» con animación.
- **Orden:** primero las hieleras por talla y **el total sale solo**; sin tallas se escribe el total (tallas opcionales: el embarque toma las tallas de lo empacado). Kg de producto, tarimas y cajas de cartón van en su propio apartado, «Producto y empaque».
- **Órdenes:** «Nueva orden» va en el encabezado y las órdenes en una tabla (fecha, destino, hieleras, peso bruto, estado, Abrir).
- **Aviso «Sin líneas» → «Falta el destino · Agregar ›».**
- **Entrada (Modo piso):** los datos extra se ven desde el principio («Más datos»). Ya no está «Quitar guardadas de la lista».
- **Mortalidad final** sin «Revisión aparte», «Se calcula sola» ni «No es un paso del flujo».

### Quitado
- «Descargar packing list (CSV)».
- «Eliminar orden» dentro de Modo piso (sigue en la vista completa).

### Pruebas
- `v112_t.py` (109), nueva. Las pruebas de Empaque, Órdenes, fechas, pesos y Mortalidad se pasaron al comportamiento nuevo. 35 grupos, 1961 verificaciones, TODO BIEN.

## 1.11.0 · 17 de octubre de 2026

### Nuevo
- **El proveedor se elige de una lista** (pedido del usuario, después de probar la app con sus documentos reales: el mismo proveedor salía escrito de 3 formas, por ejemplo «SCPP EMANCIPACION SC DE RL» y «SCCP EMANCIPACION»). En la Entrada (vista completa) y en la hoja de entradas de Modo piso.
  - Lista inicial: **SCPP Ensenada SCL (CO)**, **SCPP Emancipación SC de RL (EM)** y **SCPP Leyes de Reforma (LE)**.
  - **La app propone el código del lote** al elegir proveedor y fecha: WLR + clave + día-mes-año (Ensenada + 22/09/26 → **WLRCO220926**). Si ya existe, propone la siguiente letra (WLRCO220926B). Se puede corregir. Si se escribió a mano, ya no se cambia solo. Al tocar el lote propuesto se selecciona completo: lo que se escriba lo reemplaza.
  - **Administración → Proveedores** (solo el Administrador): agregar, editar nombre oficial, clave del lote, **RFC** y **permiso de pesca**, y ocultar (los lotes que ya tiene no cambian; siempre queda al menos uno). Al cambiar el nombre, sus lotes toman el nombre nuevo.
  - Un lote de antes con el nombre exacto de la lista ya cuenta como ese proveedor; a los demás se les pone proveedor al editarlos.
  - El PDF de Entrada trae una tabla de proveedores con su clave, RFC y permiso de pesca.
- **Empacar de un lote sin entrada** (pedido del usuario para dejar el papel: la langosta que ya está en los tanques no tiene entrada en la app).
  - En Empaque (vista completa y Modo piso) hay **«+ Lote sin entrada»**: se escribe el lote y se eligen proveedor y tanque; se empaca normal. Lo pueden hacer el Administrador y el Encargado de piso. Si el lote ya existe, solo se elige.
  - Ese lote sale en amarillo **«Sin entrada»** en Entrada, Empaque y su página, con **«Completar entrada ›»**. Completar abre la Entrada (o la hoja de Modo piso) con lote, proveedor y tanque ya puestos; al guardarla, el lote queda normal y conserva sus hieleras.
  - Mientras no tenga entrada **no cuenta** en el tablero de tanques, en Mortalidad final ni en sus PDF.

### Cambiado
- **Textos más cortos, sin «todavía no» ni versiones viejas** (pedido del usuario): «Todavía no hay lotes. Registra la primera entrada para empezar» → «Registra la primera entrada.»; «Todavía no hay lecturas» → «Sin lecturas»; «Aún no hay informes» → «Sin informes»; «Sin datos todavía» → «Sin datos»; sin «(de una versión anterior)». Los avisos de conexión no cambian.
- Lote sin entrada y proveedores sin explicaciones de más: el aviso dice solo «Lote X · sin entrada» con «Completar entrada ›»; el PDF de Entrada no lo menciona; Administración no habla de lotes escritos a mano.

### Corregido
- «Configuración avanzada» (Administración) a veces se cerraba sola si la pantalla se redibujaba justo después de abrirla.

### Pruebas
- `proveedores_t.py` (128), nueva. Las pruebas que escribían el proveedor ahora lo eligen de la lista. 34 grupos, 1862 verificaciones, TODO BIEN.

## 1.10.1 · 17 de octubre de 2026

### Corregido
- **Con la cuenta de Consulta ya se puede salir de Modo piso.** El interruptor «Modo piso» de arriba solo le salía al Administrador; Consulta entraba desde el menú y se quedaba atorada. Ahora lo ven el Administrador y Consulta. El Encargado de piso sigue entrando directo a Modo piso (decisión del 12/oct).

### Cambiado
- **Temperatura: el rango normal queda pendiente** (pedido del usuario). Ya no se marca nada en rojo, no hay aviso de «fuera de rango» y el PDF no habla de rango. Las columnas (fecha, hora, termómetro flotante, superficie del agua, interna del producto) se quedan.
- **«Borrar todos los datos» regresa, escondido y solo para el Administrador** (pedido del usuario). Está al final de Administración, dentro de «Configuración avanzada» (cerrada). Pide un respaldo descargado en los últimos 15 minutos, escribir BORRAR TODO y la contraseña. Borra lotes, órdenes, embarques, hieleras, notas y fotos, informes y temperaturas en todos los equipos; los usuarios y el peso de la hielera se quedan.

### Pruebas
- `ordenes_t` (salir de Modo piso con Consulta, temperatura sin rango), `sincronizacion_t` (borrar todo: contraseña equivocada no borra; con la correcta llega a todos los equipos), `inicio_t`, `fotos_t`. 33 grupos, 1734 verificaciones, TODO BIEN.

## 1.10.0 · 17 de octubre de 2026

### Nuevo
- **Órdenes por destino y consignatario, como la hoja que usa PROPESA** (pedido del usuario, con su «ORDER LIST» de ejemplo). Por cada consignatario el Administrador captura: **total de hieleras**, **hieleras por talla** (Chica / Mediana / Grande / Jumbo, con sus colores), **kg de producto por hielera (15 o 16)**, **tarimas** y **cajas de cartón**.
  - La app arma la tabla de **peso bruto** (hieleras · gel ice · tarimas · producto · caja de cartón) mientras se escribe, y el total de la orden. Ejemplo de la hoja: 110 hieleras, 6 tarimas, 16 kg, sin cartón = **2138.4 kg**.
  - Las tallas deben sumar el total; si no, no se agrega y se conserva lo escrito.
  - Cada orden lleva un solo destino: después del primer consignatario, la ciudad queda fija. El mismo consignatario no se repite en una orden.
  - **Ya no se capturan clientes finales** (las órdenes de antes conservan los suyos y su peso anterior).
  - El embarque toma las tallas y el peso de la orden (ya no se capturan en Embarque).
  - Al empacar se ve, por talla, cuántas hieleras se pidieron y cuántas van; si no cuadran, aviso rojo en la orden, en Empaque, en Modo piso y en el embarque.
  - El PDF de la orden sale como la hoja: un bloque por consignatario con sus tallas en colores y su tabla de peso bruto, y el peso bruto de toda la orden.
- **Tablero de tanques (Entrada):** por cada talla, cuántas **hieleras de 15 kg** hay en el tanque (y los kg sueltos), y el total.
- **Monitoreo de temperatura de tanques** (control interno): fecha y hora por separado, **termómetro flotante**, **superficie del agua** e **interna del producto**. Rango normal **48.4 a 56.6 °F**: lo que sale se marca en rojo (tabla, tablero de tanques, lote), al guardar avisa, y arriba sale un aviso con «Ver las lecturas en rojo ›». Nuevo **PDF de monitoreo de temperatura** (todas las lecturas, o las del tanque elegido).

### Cambiado
- Peso estándar (Administración): se agrega la **tarima (9.9 kg)**. El producto queda como valor por omisión; en cada orden se elige 15 o 16.

### Pruebas
- `ordenes_t.py` (86), nueva. Las pruebas que agregaban líneas con cliente se pasaron al formulario nuevo. 33 grupos, 1711 verificaciones, TODO BIEN.

## 1.9.0 · 17 de octubre de 2026

### Nuevo
- **Hoja de empaque (Formato 06) en cada orden.** Pedido del usuario: «es requerido por ley para tenerlo en archivo; todo esto debe salir en el correo o PDF». Una hoja por orden (cada orden va a un solo destino; puede llevar varios lotes y varios consignatarios). La ven la orden, Empaque y Modo piso.
  - **La app la llena sola:** fecha, especie (Langosta Roja), destino, consignatario(s), lotes (de las hieleras empacadas), peso bruto (hieleras × peso estándar) y total de hieleras por talla.
  - **La app propone y se puede corregir:** tanques de origen (tanque de cada lote empacado) y tanque y temperatura (última lectura de agua de ese tanque). Al guardar quedan fijos.
  - **Se capturan:** placas (se guardan en mayúsculas), nombre y teléfono del chofer, temperatura del producto, quién realizó y observaciones.
  - **Horas:** la hora inicial se pone sola con la primera hielera; al terminar la última se ponen solas la hora final y quién realizó (se pueden corregir) y aparece «Terminar empaque».
  - **Evaluación del empaque (S / NS / N/D / N/A):** cuatro botones grandes; si todo fue normal, un toque en **S** y queda guardado. Las connotaciones salen al pie de la hoja y del PDF.
  - Lo que falta sale en rojo con «Completar ›» (en la orden y en el embarque). Antes de empacar no se pide nada; con la primera hielera se piden transporte y temperaturas; al terminar, también hora final, quién realizó y evaluación.
  - Cerrar un embarque con la hoja incompleta **pregunta** («¿Cerrar de todos modos?»); si se cierra, el PDF la marca como incompleta. Con el embarque cerrado la hoja ya no se cambia.
  - Sale completa en el PDF de la orden, en el packing list, en el informe del embarque y en el texto del correo de cierre.
- **Indicaciones para la carga en cada embarque** (ej. «ECHAR 2 TARIMAS VACÍAS Y FLEJE»). Pedido del usuario: «que sea algo hard to miss». Recuadro amarillo con letra grande en mayúsculas: arriba del embarque, en el plan del camión y en la tarjeta del embarque, en el inicio de Modo piso y dentro de la hoja de la orden. Sale solo al principio del PDF del embarque, del PDF del camión (plan de embarques) y en el correo de cierre.

### Cambiado
- **«Cajas» → «hieleras» en toda la app y en los PDF** (pedido del usuario: «el término correcto serían hieleras»). Se quedan «Kg por caja en tanque» (dato de Entrada), «caja de cartón» (parte del peso) y la explicación de que en el tanque no se numeran cajas.

### Pruebas
- `hoja_t.py` (110), nueva: hoja completa de punta a punta en tablet y celular, Modo piso, Consulta, PDF, correo, respaldo y base compartida. Las demás pruebas se pasaron a «hieleras». 32 grupos, 1622 verificaciones, TODO BIEN.

## 1.8.9 · 16 de octubre de 2026

### Corregido
- **Empaque en celular: ya no se abre el teclado de Android al completar una caja.** Al tocar la categoría, la app pasa a la siguiente caja y le pone el cursor (para que también funcione un teclado físico); algunos teclados, como el de Samsung, se abrían en ese momento aunque la app pedía que no. Ahora, en celulares y tablets táctiles, las casillas de piezas son de solo lectura para el sistema y se llenan solo con el teclado de la app (vista completa y Modo piso, cajas nuevas y guardadas). En computadora no cambia: el teclado físico sigue escribiendo.

### Pruebas
- `teclado_movil_t.py` (13), nueva: simula un celular Android táctil. 31 grupos, TODO BIEN.

## 1.8.8 · 16 de octubre de 2026

### Nuevo
- **Editar una orden después de crearla** (solo el Administrador, quien crea órdenes):
  - **Fecha del empaque (ETD):** «Cambiar fecha» junto al título de la orden. El nombre del embarque toma la fecha nueva.
  - **Cada línea:** «Editar» para cambiar el cliente final y cuántas cajas. El embarque se actualiza solo (hieleras y peso).
  - No se pueden pedir menos cajas de las que ya están empacadas (lo dice ahí mismo), y no se cambia una línea cuyo embarque ya está cerrado (hay que reabrirlo en Embarque, igual que para agregar líneas).
  - Para cambiar el destino o el consignatario: si la línea no tiene cajas, se elimina y se agrega de nuevo (lo explica al editar).
  - En celular el formulario de edición ocupa todo el ancho, con «Guardar» a la vista.

### Pruebas
- `editar_orden_t.py` (31), nueva. 30 grupos, TODO BIEN.

## 1.8.7 · 16 de octubre de 2026

### Cambiado
- **El peso de la caja se cambia en un solo lugar: Administración → «Peso de la caja».** Antes cada embarque tenía su propia tabla con casillas para editar, hasta abajo y con un título técnico, y no era claro dónde se cambiaba. El usuario confirmó que en el piso no se pesa (se usa el estándar) y que solo el Administrador lo cambia.
  - Peso estándar de cada caja (hielera): hielera vacía 1.4 + gel 1.5 + producto 16 + caja de cartón 0.7 = **19.6 kg brutos, 16 kg netos**. Al escribir se ve el total. Solo el Administrador lo ve y lo cambia; aplica a todos los equipos.
  - **Embarque:** la tarjeta se llama «Peso del embarque», explica que se calcula solo (hieleras × peso estándar) y ya no tiene casillas. El Administrador ve «Cambiar el peso estándar ›», que lleva directo a Administración.
  - **Órdenes y PDF** usan el mismo estándar («16 kg netos y 19.6 kg brutos por caja» ya no está fijo).
  - Al cambiar el estándar se recalculan los embarques abiertos; **los cerrados conservan el peso con el que se cerraron.**
  - Si un embarque abierto trae pesos cambiados a mano de una versión anterior, lo avisa y el Administrador tiene «Usar el peso estándar».
- «Kg por caja en tanque» de Entrada no cambió: es otro dato (cuánto pesa una caja de langosta en el tanque al recibir el lote).

### Pruebas
- `pesos_t.py` (39), nueva; `avisos_t` y `sincronizacion_t` (el peso llega a otro equipo). 29 grupos, TODO BIEN.

## 1.8.6 · 16 de octubre de 2026

### Nuevo
- **Al compartir el link sale el logo de PROPESA.** Imagen `og-image.png` (1200×630, logo en blanco sobre azul marino; desde la v1.44.0 dice «Procesos y Operaciones») y las etiquetas que leen WhatsApp, Facebook, Slack, X, Teams y LinkedIn (`og:*`, `twitter:*`).
- La descripción del link ya no menciona Mortalidad final como paso: «Seguimiento de cada lote de langosta viva: entrada, órdenes, empaque y embarque.»
- **Pantalla de carga con el logo de PROPESA.** Al abrir la app aparece el logo en blanco sobre azul marino, con tres puntitos, mientras se cargan los datos del equipo; se desvanece sola en cuanto la app está lista (en la app instalada se ve al menos medio segundo para que no parpadee).
- **El ícono de la pantalla de inicio de Android ya no se ve pixeleado.** Android dibuja ese ícono más grande que 512 px y estiraba el de 512; ahora hay uno de 1024 px (normal y para íconos redondos). El fondo de esa pantalla es el mismo azul que la pantalla de carga, así que se pasa de una a otra sin cambio de color. Íconos con `?v=4`.

### Pruebas
- `vista_previa_t.py` (28), nueva: vista previa del link, íconos del manifiesto y pantalla de carga. 28 grupos, TODO BIEN.

## 1.8.5 · 16 de octubre de 2026

### Quitado
- **«Borrar todos los datos» ya no existe en la app** (pedido del usuario: «no quiero que alguien lo pueda hacer, solo lo haría yo manualmente»). Se quitó también la sección «Configuración avanzada» que lo contenía (v1.8.4). Descargar y restaurar respaldo siguen igual. Si algún día hace falta borrar todo, se hace a mano desde Supabase: `docs/SUPABASE.md` §9.

### Pruebas
- `inicio_t`, `fotos_t` y `sincronizacion_t` revisan que el botón ya no existe. 27 grupos, TODO BIEN.

## 1.8.4 · 16 de octubre de 2026

### Cambiado
- **Temperatura conectada con Entrada.** Las temperaturas que se capturan al registrar cada entrada (agua del tanque y producto) aparecen solas en Temperatura, marcadas «Entrada · lote» con enlace al lote. No se copian: si editas o eliminas el lote, cambian solas en todos los equipos.
  - El tablero de tanques muestra la temperatura más reciente de cada tanque, sea de una lectura o de una entrada.
  - Cada lote tiene una tarjeta «Temperatura del tanque desde la entrada», con «+ Registrar lectura».
  - Las lecturas manuales siguen igual, para seguimiento. Temperatura tiene filtro por tanque, y «Registrar» desde un tanque o un lote ya trae ese tanque elegido.
- **Mortalidad final ya no es el paso 5.** El flujo queda en 4 pasos (Entrada → Órdenes → Empaque → Embarque). Mortalidad final está aparte, en el menú → «Revisión», y se sigue calculando sola. El Panel ya no te manda ahí, Embarque ya no tiene «Siguiente: mortalidad final» y las guías dicen «Paso N de 4».
- **«Borrar todos los datos» ya no está a la vista.** Vive dentro de Administración → «Configuración avanzada» (cerrada) y pide tres cosas: descargar un respaldo (en los últimos 15 minutos), escribir BORRAR TODO y tu contraseña. Con la contraseña equivocada no borra nada.

### Corregido
- Administración decía «versión 1.5.0» al final; ahora muestra la versión actual (la misma del menú del perfil).

### Pruebas
- `temperatura_t.py` (47), nueva; `inicio_t`, `fotos_t` y `sincronizacion_t` con el nuevo borrado. 27 grupos, TODO BIEN.

## 1.8.3 · 16 de octubre de 2026

### Nuevo
- **Eliminar una orden** creada por error. Hasta ahora no había forma: solo se podían borrar sus líneas. Al final de la orden hay una sección «Eliminar orden» con su botón; pide confirmar («¿Eliminar la orden del 16/10/2026? No se puede deshacer.»).
  - Solo se puede si la orden **no tiene cajas empacadas**. Si tiene, explica por qué y no aparece el botón.
  - Se lleva sus líneas, sus notas de empaque y los embarques abiertos que se quedan vacíos. Las demás órdenes y cajas no se tocan.
  - Solo el Administrador (quien puede crear órdenes) lo ve. Se borra en todos los equipos.

### Pruebas
- `eliminar_orden_t.py` (33), nueva. 26 grupos, TODO BIEN.

## 1.8.2 · 15 de octubre de 2026

### Cambiado
- **Entrada: todos los datos del formato son obligatorios** (pedido del usuario, para que no se olviden). Además de proveedor, tanque, lote, kg por talla y fecha, ahora también: **hora, temperatura del tanque, temperatura del producto, kg por caja en tanque y kg de desperdicio** (0 si no hubo). La temperatura del tanque debe estar entre 20 y 110 °F, igual que en Temperatura. Aplica en la vista completa y en Modo piso, con la misma regla. Solo al crear un lote: editar uno viejo no obliga a llenarlos.
  - En Modo piso, si una fila ya tiene datos y falta alguno de «Más», el botón lo dice en rojo («Más · Faltan 4») y baja mientras los llenas. Al guardar, la fila se abre y marca cada dato que falta.
  - En la vista completa, al guardar te lleva al primer dato que falta, con su mensaje, sin borrar lo escrito.
- **Cambiar de modo ya no te saca de donde estabas.**
  - Si estás en Modo piso → «Registrar entradas» y apagas Modo piso, te quedas en la misma hoja, ahora dentro de la vista completa, con las mismas filas y datos. Desde ahí puedes guardar, o volver a Entrada con «‹ Volver a Entrada».
  - Si sales de la hoja con entradas sin guardar, la pantalla de Entrada lo avisa con «Terminar de capturarlas ›».
  - Si estás en la vista completa con «+ Nueva entrada» a medio llenar y prendes Modo piso, lo escrito pasa como una fila de la hoja.
  - Empacar en un modo → Empacar del mismo cliente en el otro.
  - En celular, el menú ☰ ya no se queda abierto encima después de cambiar de modo.

### Pruebas
- `cambio_modo_t.py` (29), nueva; `entradas_t.py` con los datos obligatorios. 25 grupos, TODO BIEN.

## 1.8.1 · 15 de octubre de 2026

### Nuevo
- **Botón de atrás (Android y navegador):** regresa a la pantalla anterior de la app en vez de sacarte. Si hay algo abierto encima (una foto en grande, el menú lateral del celular, Ajustes o el menú del perfil), primero lo cierra. En Modo piso regresa a la pantalla anterior de piso, y si acabas de cambiar de modo, regresa al modo y la pantalla donde estabas. Desde la primera pantalla después de entrar, atrás sale de la app como siempre.
- **Ícono de la app y favicon: langosta blanca** sobre azul marino, el mismo dibujo del botón Entrada (antes era roja). Cambia en la pestaña del navegador y en el ícono de «Agregar a pantalla de inicio» (Android e iPhone). En Android el ícono ya llena todo el círculo o cuadro. El logo PROPESA de adentro de la app no cambió.

### Pruebas
- `atras_t.py` (41), nueva. 24 grupos, TODO BIEN.

## 1.8.0 · 15 de octubre de 2026

### Nuevo
- **Las fotos ya no viajan dentro de los datos.** Cada foto se guarda en un espacio de archivos privado de Supabase («fotos») y la nota solo lleva su referencia. Antes cada foto pesaba unas 120 mil letras dentro de la nota, se repetía en todos los equipos y llenaba su memoria.
  - Al guardar una nota, la foto se ve al instante. Se sube antes que la nota, así los demás equipos ya la encuentran.
  - Sin internet, la foto espera en el equipo, aunque se recargue la página, y cuenta como «cambio pendiente». Se sube sola al regresar el internet.
  - Los demás equipos bajan cada foto una sola vez y la guardan; después se ve aunque no haya internet. Mientras baja, el cuadro se ve gris; si tocas una foto que todavía no baja, avisa «La foto todavía se está bajando. Espera unos segundos.»
  - Eliminar una nota borra sus fotos; «Borrar todos los datos» también.
  - Una foto que todavía venga dentro de una nota (por ejemplo, de un respaldo) se pasa sola al espacio de archivos.
  - Si la base rechaza una foto, se quita de su nota y avisa «No se pudo subir una foto: se quitó de su nota.»
  - Ver: Administrador y Piso y Consulta; subir y borrar: Administrador y Piso. Máximo 2 MB por foto (la app manda ~90 KB). Plan gratis: 1 GB, unas 10,000 fotos.
- **La base ya no se pausa en la veda.** Vercel llama una vez al día a `api/despierta.js`, que hace una consulta pequeña a la base («¿ya hay Administrador?»). El plan gratis de Supabase solo pausa después de 7 días sin uso, así que ya no hace falta entrar al panel cada mes. Cómo comprobarlo: README → *Fin de temporada*.

### Base de datos
- Espacio de archivos `fotos` y sus reglas aplicados en `propesa_bc` (`supabase/migrations/20261015_fotos.sql`). Probado en la base real dentro de una transacción que se deshizo.

### Pruebas
- `fotos_t.py` (34) y `despierta_t.py` (8), nuevas. El Supabase de mentira imita el espacio de archivos. 23 grupos, TODO BIEN.

## 1.7.1 · 15 de octubre de 2026

### Corregido
- **Modo piso, «¿De qué lote sacas las langostas?»:** el código del lote ya no se corta dentro de su tarjeta. La letra se ajusta al ancho de la tarjeta (hasta el tamaño de antes) y, si el código es muy largo, pasa a otro renglón. El código puede tener cualquier largo, según como se capturó en Entrada.

### Confirmado
- El texto «Escribe el lote.» de la vista completa (cambio de la 1.6.0) se queda así.
- **Publicada en Supabase la función `usuarios` nueva** (versión 3): ya aplica en la base real que la Configuración inicial solo funcione sin cuentas y que las contraseñas tengan mínimo 8 caracteres (auditoría #15 y #20).

### Base de datos (15/oct, tarde)
- **Se borraron las tablas viejas** del primer esquema en `propesa_bc` (`20261014d_quitar_tablas_viejas.sql`): las 9 tablas sin uso, la función `piso_solo_conteo` y el disparador `al_crear_usuario` con su función `nuevo_perfil`. Antes se revisó que estuvieran vacías y que nada dependiera de ellas. Quedan `app_records`, `app_records_hist` y `profiles` (2 Administradores). La app no cambia.
- **La regla «solo el Administrador cambia roles» ya está en el repositorio** (`supabase/migrations/20261012b_solo_admin_cambia_rol.sql`). Existía en la base desde el 12/oct, pero no en ningún archivo: una base reconstruida desde cero no la habría tenido. Se copió tal cual de la base, sin cambiar nada allá, y se probó en una base local: piso no puede cambiar su rol, el Administrador y la función `usuarios` sí.
- Ya no salen los avisos de Supabase sobre esas tablas. Los que quedan (`has_admin`, `my_role`, contraseñas filtradas del plan Pro) son por diseño.

### Pruebas
- `piso_t.py`: los lotes se ven completos en 390, 820, 1180 y 1440 px, con un código de 17 letras. 21 grupos, 1197 verificaciones, TODO BIEN.

## 1.7.0 · 15 de octubre de 2026

### Corregido (auditoría Parte 2, puntos 13 al 20)
- **13. Fin de temporada:** el README trae una lista de 3 pasos para la veda (respaldo y todo arriba antes del 15 de febrero; revisar el panel de Supabase cada mes y darle «Resume project» si se pausó; confirmar en septiembre antes de prender las tablets).
- **14. iPad/Safari:** resuelto con la copia en IndexedDB de la v1.6.0 (ya no hay límite de 5 MB ni se cuenta doble con emojis o comillas “ ”). El riesgo de que Safari borre la tablet tras 7 días sin abrir la app queda en la lista de la veda.
- **15. Configuración inicial:** la función `usuarios` solo crea el primer Administrador si la base no tiene **ninguna** cuenta. Antes, si alguien borraba a los Administradores desde el panel, cualquiera que abriera la página se volvía Administrador. Mensaje nuevo: «Ya hay cuentas en la base. Para dar de alta un Administrador, pide ayuda a quien administra Supabase.»
- **16. Pruebas sueltas en modo local:** todas las pruebas y Lighthouse usan `?modo=local` por omisión; antes, corridas por separado intentaban entrar a la base real y no probaban nada. `vistas_t.py` ahora sí verifica (nada se sale de la pantalla) y está en `correr_todo.sh`.
- **17. Modo piso, cajas guardadas legibles:** la tarjeta ya no es transparente; «Caja 1» y «✔ Completada» pasan de 2.4–2.5:1 a 4.7–5.3:1 en tema claro (5.7–6.3:1 en oscuro). «Cambiar» (lote) en azul marino en tema claro (13.9:1).
- **18. CSS sin uso:** se borraron 68 reglas de 31 clases (~4 KB). Se comprobó con 252 capturas (todas las pantallas, 3 tamaños, claro/oscuro, texto normal y muy grande) que nada cambia.
- **19. Avisos rojos de 44 px** (antes 23 y 34 px) para tocar con guantes.
- **20. Contraseñas de mínimo 8 caracteres** (antes 6), en la función `usuarios`, en Configuración inicial y en Administración.
- Acceso y Configuración inicial marcados como contenido principal para lectores de pantalla: Lighthouse da 100 en las 15 pantallas.

### Importante
- Los puntos 15 y 20 en la base real necesitan publicar `supabase/functions/usuarios/index.ts` en Supabase (Vercel no lo publica). Ver `docs/SUPABASE.md` §5.

### Pruebas
- `sincronizacion_t.py` (sin Administradores pero con cuentas, contraseñas de 7), `inicio_t.py`, `estados_caja_t.py` (caja guardada sin transparencia), `avisos_t.py` (44 px), `vistas_t.py` (nueva en la lista). 21 grupos, 1173 verificaciones, TODO BIEN; todas pasan también corridas por separado sin indicar la dirección; `rendimiento_t.py` TODO BIEN; Lighthouse 100 en 15 pantallas.

## 1.6.0 · 15 de octubre de 2026

### Corregido (auditoría `/ponytail-audit` de la v1.5.0, puntos 3 al 12; el 1 y el 2 se hicieron en la 1.5.1)
- **3. Las vivas al llegar y las tallas se guardan en el embarque correcto.** Si otro equipo quitaba o unía un embarque mientras escribías, lo capturado se iba a otro embarque. Ahora esos campos y la lista «Unir a otro embarque» usan el id fijo del embarque. Si el embarque ya no existe, avisa «Ese embarque ya no existe: otro equipo lo quitó o lo unió.».
- **4. Amarillo en el packing list y en el informe de cierre.** El PDF del packing list (totales y tabla por cliente), el informe de cierre, la pantalla de Embarque y su PDF cuentan Rojo, Verde, Blanco y **Amarillo**, con una sola función (`byCat`), así que las categorías siempre suman las piezas vivas.
- **5. El PDF de un informe de cierre es el del embarque que se cerró**, aunque haya dos embarques con el mismo nombre. El informe guarda el id fijo del embarque; los informes viejos se siguen buscando por nombre.
- **6. Aviso de cajas de más.** Si dos tablets guardan la última caja de un cliente casi al mismo tiempo y queda una de más, el embarque muestra en rojo «HXH tiene 3 cajas y la orden pide 2 · Resolver ›», que lleva a la vista completa de ese cliente para quitarla.
- **7. La copia de cada equipo ya no se borra con muchas fotos.** Vive en IndexedDB en vez de `localStorage` (cientos de MB en vez de 5): con 45 fotos se guarda completa. Las tablets que ya tenían copia la pasan solas al abrir. Si el navegador no deja guardarla, sale «No se pudo guardar la copia de este equipo» y lo capturado se sigue subiendo.
- **8. Se quitó la subida que no revisaba choques.** Si la base no encuentra la función que revisa choques, el cambio queda pendiente con el aviso «No se pudo subir» en vez de pisar lo de otros equipos.
- **9. «Anular reversa» ya no deja la existencia en negativo** («No se puede anular la reversa: dejaría existencia negativa.») y el mensaje usa el número corto del movimiento.
- **10. La Entrada usa una sola regla en las dos pantallas.** La vista completa y Modo piso crean el lote con la misma función (`addLot`) y la misma revisión (`lotErr`). En la vista completa, −50 kg en una talla ahora marca «No puede ser negativo.» en vez de guardar otro total. Cambio de texto: si falta el lote, la vista completa dice «Escribe el lote.» (antes «Escribe el lote de recepción.»).
- **11. Se borró código que ya no se usaba** (pantallas y botones de versiones anteriores, migraciones ya aplicadas y contadores viejos).
- **12. La prueba de rendimiento mide la base compartida** y falla si guardar una caja o recibir un cambio de otro equipo se vuelve lento.

### Pruebas
- Nuevas verificaciones en `sincronizacion_t.py` (embarque que se recorre mientras escribes, copia en IndexedDB con 45 fotos, paso de la copia vieja, memoria llena, base sin `push`), `pdf_t.py` (Amarillo, informes con el mismo nombre), `avisos_t.py` (cajas de más), `correcciones_t.py` (anular reversa), `entradas_t.py` (Entrada única), `e2e.py` («Unir» con id fijo) y `rendimiento_t.py` (límites).
- `inicio_t.py` revisa la versión 1.6.0 (en la 1.5.1 se quedó revisando 1.5.0 y fallaba).
- 20 grupos, 1156 verificaciones, TODO BIEN; `rendimiento_t.py` TODO BIEN.

## 1.5.1 · 15 de octubre de 2026

### Corregido (segunda auditoría `/ponytail-audit`, puntos 1 y 2)
- **Un registro con valores sin sentido ya no descompone pantallas en todas las tablets.** Antes, una orden con un consignatario que no existe (por ejemplo, el 99) hacía fallar Empaque, la orden y «Empacar cajas» de Modo piso, y una orden con la fecha guardada como número tumbaba el Panel, Órdenes y Empaque. Ahora lo que llega de la base compartida se revisa con las mismas reglas que un respaldo: solo ciudades y consignatarios que existen, mínimo 1 caja por línea, fechas que son fechas, cajas con piezas y con categoría Rojo/Verde/Blanco/Amarillo, movimientos de una talla y tipo válidos y lecturas de temperatura con fecha y tanque. Lo que no se puede usar se ignora en ese equipo (no se sube ni se borra). Lo válido llega exactamente igual que antes (se comprobó con un año de datos: 19,394 registros, cero diferencias).
- **Si una pantalla llega a fallar, la tablet sigue sincronizando.** Antes dejaba de bajar y subir cambios hasta recargar, aunque ya se hubiera borrado el registro malo.
- **Al corregir un registro viejo que se arregló al bajarlo, ya no sale «otro equipo lo cambió».** La app se da cuenta de que en la base está lo mismo, solo escrito distinto, vuelve a subirlo y la base queda arreglada.
- **Cambiar lo mismo dos veces seguidas con internet lento ya no pierde el segundo cambio.** Antes, por ejemplo, tallas 1 y luego tallas 2 en el mismo embarque: quedaba la 1 y salía «No se guardó tu cambio: otro equipo lo cambió antes» aunque nadie más lo había tocado. Ahora queda la 2 y no sale aviso. Si de verdad otro equipo lo cambió antes, gana la base como siempre (y el aviso sale una sola vez).

### Pruebas
- `sincronizacion_t.py` +13 verificaciones: registros con valores sin sentido (A y Modo piso recorren sus pantallas sin fallar, la orden se corrige y se sube sin aviso falso) e internet lento (dos cambios seguidos). `supabase_falso.py` tiene un interruptor `/__lento` (cada subida tarda 2 s). Las pruebas nuevas fallan con la v1.5.0 y pasan con la v1.5.1. 20 grupos, 1114 verificaciones, TODO BIEN.

## 1.5.0 · 14 de octubre de 2026

### Corregido (auditoría `/ponytail-audit`)
- **Seguridad:** los números que llegan de la base compartida (temperaturas, kg por caja, desperdicio, conteo final, vivas, peso de componentes) ahora solo aceptan números. Antes aceptaban texto, y una cuenta de piso podía esconder código en una «temperatura» que corría en la pantalla del Administrador (sobre todo en el tablero de tanques, que es lo primero de Entrada). Se revisó con la base de prueba.
- **Panel:** la tarjeta «En tanques» ya no suma los lotes cerrados; cuenta solo lo que sigue en tanque, igual que el tablero de tanques. Antes crecía para siempre.
- **Empaque:** si cambias de pestaña de lote con cajas escritas sin guardar, ya no se van al otro lote: la app avisa «Primero guarda las cajas del lote …, luego cambia de lote».

### Cambiado (decisiones del cliente)
- **Peso bruto 19.6 kg por caja en todos lados** (hielera 1.4 + gel 1.5 + producto 16 + caja de cartón 0.7). La orden usaba 20 kg; ahora dice lo mismo que el embarque. Ejemplo: 3 cajas = 58.8 kg bruto.
- **La categoría de la caja es su talla**, con los colores de talla: Blanco 491-610, Rojo 611-850, Verde 851-1220 y **Amarillo 1221-UP (nuevo)**. Amarillo aparece en el teclado de Empaque, en «Poner a todas las vacías», en el embarque, en el packing list y en el PDF.
- **Empaque: el lote ya no aparece en cada caja.** Se escoge una vez en **pestañas por lote** arriba de las cajas (como las pestañas de Chrome); en tablet y computadora se quedan a la vista al bajar. Para corregir el lote de una caja guardada, se toca la caja y se cambia junto a «Actualizar caja».
- **La barra de arriba dice dónde estás**, también en tablet y computadora (antes solo en celular). En Empaque agrega el cliente y el lote: «Empaque · LHD · Lote WLRCO051026A».
- **Tablero de tanques en Entrada, como el plano del piso.** Arriba de la tabla, un mapa con los tanques donde están en la planta: T1 a T4 a la derecha (de arriba abajo), T6 a la altura de T3 y T5 a la altura de T4 a la izquierda; arriba a la izquierda, el total en tanques y los colores de talla. Cada tanque muestra sus kg, una barra con los colores de talla, cuántos lotes tiene y la temperatura del agua. Al tocar un tanque, abajo sale su detalle: kg de cada talla, sus lotes (proveedor y días en tanque; al tocar uno se abre) y la última temperatura de agua, superficie y producto (al tocarla lleva a Temperatura). Los tanques sin lotes dicen «Vacío». Cuenta los lotes abiertos con existencia; un lote cerrado ya no aparece. Con la base compartida se actualiza solo cuando otro equipo captura algo («● En vivo»). No muestra qué tan lleno está cada tanque porque falta la capacidad.
- **Ícono de Entrada = una langosta** (la misma del ícono de la app, en blanco) en el menú, la barra de arriba y el Modo piso. Embarque se queda con el camión.
- Teclado de Empaque: en tablet horizontal y computadora las 4 categorías van en 2×2, más grandes para tocar con guantes.
- **Empaque (vista completa): las cajas son tarjetas como en Modo piso** (Caja N, número grande, «piezas», categoría y estado; las completadas con ✓ verde).
- **El teclado se abre y se cierra.** Abierto es la herramienta principal: las tarjetas ya no repiten los botones de categoría, solo muestran la que elegiste. La **X** redonda en la esquina del teclado lo cierra: cada tarjeta trae sus 4 botones de talla y se escribe con el teclado de la tablet. Un **botón flotante con el dibujo de un teclado numérico** (encima de «Guardar cajas», a la derecha) lo vuelve a abrir. Cada equipo recuerda cómo lo dejaste.

### Pruebas
- `e2e.py` (peso bruto), `teclado_t.py` (Amarillo, 4 botones a la vista, sin lote en las filas), `titulo_t.py` (título en todos los tamaños, cliente y lote en Empaque), abrir y cerrar el teclado, `tanques_t.py` (nueva: tablero de tanques) y 3 verificaciones «en vivo» en `sincronizacion_t.py`. 20 grupos, 1101 verificaciones, TODO BIEN.

## 1.4.1 · 14 de octubre de 2026

### Corregido (base compartida)
- **Un equipo que estuvo sin internet ya no deshace lo que guardó otro.** Antes, si piso capturaba algo de un embarque o un lote sin internet y mientras tanto el Administrador lo cerraba, al volver la conexión el embarque o el lote se reabría en todos los equipos. Ahora, si otro equipo cambió lo mismo antes, se queda lo de la base y el equipo que llegó tarde ve «No se guardó tu cambio: otro equipo lo cambió antes. Revisa y vuelve a capturarlo si hace falta.»
- **Consulta ya no borra lo pendiente de otro usuario.** Si piso capturaba sin internet, cerraba sesión y luego entraba alguien de Consulta en esa tablet, lo pendiente se perdía. Ahora espera y se sube cuando vuelve a entrar un Administrador o Piso.

- **Si la base rechaza lo que sube un equipo, ese equipo sigue recibiendo lo de los demás.** Antes se quedaba con datos viejos hasta borrar el navegador. Un texto con un carácter invisible «nulo» (por ejemplo, copiado de un PDF) ya no traba la subida: se limpia solo.

### Corregido (auditoría completa con `/ponytail-audit`)
- **Seguridad: una cuenta de piso ya no puede meter código en la pantalla de otro usuario.** Antes, alguien con la contraseña de piso podía guardar directo en la base un nombre de embarque con código escondido; al abrir Embarques, ese código corría en la pantalla del Administrador y se llevaba su sesión. Ahora todo lo que llega de la base se revisa igual que un respaldo.
- **Fotos más ligeras:** se guardan a 800 px (antes 1280), así caben el doble en cada equipo antes de llenar su memoria. Se siguen viendo bien en la tablet.
- **Aviso «Existencia negativa»** (solo Administrador): si dos equipos registran salidas del mismo lote al mismo tiempo y la existencia queda debajo de cero, aparece un aviso rojo con «Ver lote ›» para revertir la que sobra.
- **La app ya no maneja contraseñas.** Las revisa solo Supabase. Se quitó el cálculo de huellas de contraseña, la lista de contraseñas fáciles y el aviso de «contraseña de prueba», que solo servían en el modo de pruebas. Los respaldos ya no llevan contraseñas.

### Base de datos (ya aplicado en `propesa_bc`)
- Función `public.push` (`20261014b_sin_pisar.sql`): guarda un cambio solo si nadie cambió ese registro antes.
- **Historial** `app_records_hist` (`20261014c_historial.sql`): cada cambio o borrado guarda cómo estaba antes, para poder recuperarlo. Solo lo ve el Administrador. Cómo recuperar: `docs/SUPABASE.md` §7.
- Función `usuarios` versión 2: se quitó un paso repetido al eliminar un usuario (la base ya borraba su perfil).
- **Por aplicar:** `20261014d_quitar_tablas_viejas.sql` borra las 9 tablas vacías del primer esquema. Supabase pide confirmar los borrados. *(Aplicada el 15/oct/2026, ver 1.7.1.)*

### Pruebas
- `sincronizacion_t.py`: 27 verificaciones nuevas (76 en total). 19 grupos, 972 verificaciones, TODO BIEN.

## 1.4.0 · 14 de octubre de 2026

### Agregado: base compartida (Supabase)
- **Todos los equipos y todas las cuentas ven la misma información.** Entradas, movimientos, órdenes, cajas, embarques, informes de cierre, temperatura, notas y fotos se guardan en la base compartida del proyecto `propesa_bc` de Supabase. Antes cada tablet tenía sus propios datos.
- **Usuarios reales:** cada persona entra con su correo y contraseña de Supabase. El Administrador da de alta, cambia y elimina usuarios desde Administración, igual que antes (ahora quedan en la base y sirven en cualquier equipo). Si todavía no hay Administrador, la app muestra la Configuración inicial y lo crea en la base.
- **Se actualiza solo:** cada pocos segundos la app trae lo que capturaron los demás. Si estás escribiendo en un campo, espera a que termines para no borrarte nada.
- **Sin internet se sigue trabajando:** lo que captures se guarda en el equipo y se sube solo cuando regresa la conexión. Mientras tanto aparece el aviso rojo «Sin conexión: lo último que capturaste está guardado solo en este equipo» con «Reintentar ahora».
- Al entrar por primera vez en un equipo aparece «Descargando los datos compartidos…» hasta que llega todo.

### Cambiado
- **Administración → Datos y respaldo:** dice cuándo fue la última actualización con la base y si hay cambios pendientes. «Restaurar respaldo» reemplaza los datos de **todos** los equipos (los usuarios no cambian). «Borrar todos los datos» borra en todos los equipos y conserva los usuarios.
- **Datos viejos de cada tablet:** lo que cada equipo tenía antes **no se mezcla** con la base compartida. En Administración aparece «Datos viejos de este equipo» para descargarlos (y subirlos con «Restaurar respaldo» si hacen falta) o borrarlos.
- La Configuración inicial ya no ofrece restaurar un respaldo (eso ahora se hace en Administración, ya con sesión).
- Los números internos de cajas, movimientos, órdenes, notas y lecturas ya no son contadores de cada tablet (chocaban entre equipos). En la tabla de movimientos de un lote, la columna # ahora cuenta 1, 2, 3… dentro de ese lote.

### Seguridad
- Solo ve datos quien tiene perfil en la plataforma; una cuenta creada fuera de la app no ve nada. **Consulta** no puede escribir (lo bloquea la base, no solo la pantalla). Los perfiles solo los cambia el Administrador.
- La CSP de `vercel.json` permite conectarse únicamente a `https://lktqwmfmdhusscudgflo.supabase.co`.

### Pruebas
- `pruebas/sincronizacion_t.py` (nueva, 49 verificaciones) con un Supabase de mentira (`pruebas/supabase_falso.py`) y hasta 6 navegadores a la vez: configuración inicial, acceso, entradas y órdenes simultáneas, empaque en un equipo y embarque en otro, notas, mismo orden de embarques, sin internet y de regreso, borrar, sesión vencida, consulta sin escritura, piso, alta de usuarios, equipo nuevo, borrar todo, restaurar respaldo, cerrar sesión, y que no haya escrituras de ida y vuelta.
- Las pruebas de pantallas corren en modo local (`index.html?modo=local`, solo en `localhost`). 19 grupos, 953 verificaciones, TODO BIEN.
- Con un año de datos y CPU 4× más lenta: guardar una caja ≈ 85 ms más el dibujo; recibir un cambio de otro equipo ≈ 80 ms.

## 1.3.0 · 13 de octubre de 2026

### Agregado
- **Teclado numérico fijo en Empaque**, en la vista completa y en Modo piso, en tablet, computadora y celular. Pedido del cliente: capturar las piezas de cada caja sin que aparezca y desaparezca el teclado de la tablet.
  - Tablet horizontal y computadora: el teclado va a la derecha de las cajas. Tablet vertical y celular: va abajo y se queda fijo mientras bajas por las cajas.
  - Se toca la caja (o empieza sola en la primera vacía), se escriben las piezas y se toca **Rojo / Verde / Blanco**.
  - **Modo piso:** la categoría guarda la caja y el teclado pasa solo a la siguiente vacía. Las tarjetas ahora son compactas (número grande y categoría) para que quepan junto al teclado; los botones de categoría y «Quitar caja» están en el teclado.
  - **Vista completa:** la categoría marca la fila y pasa a la siguiente; al terminar se toca «Guardar cajas», que ahora va pegado al teclado. Al abrir un cliente, la pantalla baja sola para que se vea el teclado completo.
  - **Corregir:** al tocar una caja guardada, el teclado la abre («Corrigiendo»); el primer número reemplaza al anterior y la categoría guarda la corrección.
  - Botones «‹ Caja anterior» y «Siguiente caja ›». «Siguiente caja» también guarda la caja si ya tenía piezas y categoría (por ejemplo, después de «Poner a todas las vacías»).
  - ⌫ borra un número; «Borrar» deja la caja vacía. Máximo 4 cifras por caja, para evitar errores de dedo (no hay un máximo de piezas por caja).
  - El teclado de la tablet ya no aparece en estos campos. Un teclado físico (computadora) sigue escribiendo normal.
- Al recargar, el teclado regresa a la misma caja.

### Sin cambios
- Reglas de guardado, validaciones, numeración, lotes, PDF y datos. Consulta y embarques cerrados no muestran teclado.

### Pruebas
- `pruebas/teclado_t.py` (nueva, 135 verificaciones). `cajas_auto_t.py`, `estados_caja_t.py`, `recarga_t.py` y `rendimiento_t.py` ahora tocan las categorías en el teclado. 18 grupos, 904 verificaciones, TODO BIEN.

## 1.2.5 · 13 de octubre de 2026

### Cambiado
- **Recargar la página ya no cierra la sesión.** Después de un refresh (o si la tablet cierra el navegador), la app vuelve a la misma pantalla en la que estabas, con lo que estabas escribiendo: el formulario de Entrada a medias, la línea de una orden, una nota sin guardar, las piezas y la categoría de las cajas en Empaque (vista completa y Modo piso) y la hoja de entradas de piso.
- La sesión se cierra sola después de **12 horas sin usar la app**, o cuando tocas «Cerrar sesión» (eso también borra lo que estaba a medias).
- Las fotos de una nota que todavía no se guarda no se conservan al recargar (pesan demasiado para la memoria del equipo); el texto de la nota sí.

### Pruebas
- `pruebas/recarga_t.py` (nueva). `estados_caja_t.py` ahora comprueba que, tras recargar, sigues dentro y en la misma pantalla.

## 1.2.4 · 13 de octubre de 2026

### Cambiado
- **Ícono de la app = una langosta.** La pestaña del navegador, el ícono de «Agregar a pantalla de inicio» (tablet y celular) y el de la app instalada ahora son una langosta roja sobre azul marino. El logo de PROPESA dentro de la app no cambia.
- Los enlaces a los íconos llevan `?v=2` para que los equipos tomen el ícono nuevo. En una tablet que ya tenía la app agregada a la pantalla de inicio puede tardar hasta un día; si no cambia, se quita y se vuelve a agregar.

## 1.2.3 · 13 de octubre de 2026

### Agregado
- **En celular, la barra de arriba dice en qué sección estás.** Junto al botón ☰ aparece el ícono y el nombre de la pantalla (Panel, Entrada, Órdenes, Empaque, Embarque, Mortalidad final, Temperatura o Administración), con el mismo ícono del menú. Los nombres largos se recortan con «…» en lugar de partir la barra.
- En tablet y computadora no cambia nada: ahí ya se ve el menú lateral con la sección marcada.

### Pruebas
- `pruebas/titulo_t.py` (145 verificaciones: 12 pantallas, 390 px claro, 360 px oscuro con texto de 20 px, y que no aparezca en 820 y 1440). 16 grupos, 717 verificaciones, TODO BIEN.

## 1.2.2 · 13 de octubre de 2026

### Cambiado (Empaque → «Cajas de …»)
- **Ya no se confunde el número de caja con las langostas.** Cada fila dice «Caja 3» a la izquierda y el conteo con su unidad a la derecha: «12 piezas ›». El campo de captura trae la palabra «piezas» dentro, a la derecha del número. El encabezado de la columna dice «Caja».
- Filas al estilo de una lista de iOS (referencia que compartió el usuario): título a la izquierda, valor a la derecha, separadores finos y, en tablet vertical y celular, la lista dentro de un recuadro con esquinas redondas. Las cajas completadas caben en una línea («Caja 3 · ● Rojo · 12 piezas ›») con el lote abajo en gris.
- En la caja completada, la flecha › indica que se toca para corregir (se quitó la palabra «Editar» pegada al número).
- **Barra de abajo flotante**, como cápsula con esquinas redondas y sombra suave, con el resumen, la barra delgada y «Guardar cajas».
- En esta pantalla los avisos salen arriba, para no tapar la barra ni las cajas de abajo.

### Sin cambios
- Datos, reglas, validaciones, guardado, avance y PDF. Modo piso igual.

### Pruebas
- `estados_caja_t.py` revisa «Caja N» / «N piezas» en cada fila y que el aviso no tape la barra (143). 15 grupos, 572 verificaciones, TODO BIEN.

## 1.2.1 · 13 de octubre de 2026

### Cambiado (solo presentación de Empaque → «Cajas de …», vista completa)
- **Estados más discretos:** Pendiente, En captura, ✔ Completada, Editando y ⚠ Incompleta ya no son pastillas de color; son texto pequeño con un indicador (círculo, medio círculo, palomita, punto). La caja completada se nota por la palomita, el texto verde tenue y un tinte verde suave en la fila.
- **Rojo / Verde / Blanco** ahora es un control segmentado compacto: las tres opciones del mismo tamaño, con punto de color pequeño; la elegida lleva fondo claro y borde de acento (sin el azul lleno). Siguen midiendo 44 px de alto para tocar con guantes.
- **Lotes:** en lugar de pastillas grandes, un selector horizontal con el lote arriba y «Tanque · kg» abajo; el elegido lleva borde y línea de acento. En celular se desliza de lado.
- **Tabla:** separadores finos en lugar de renglones alternados, encabezados en una sola línea, números alineados a la derecha. En las cajas completadas, el número de piezas es un botón discreto «Editar 20» (mismo ancho que el campo); tocar la fila también la abre.
- **Fila en corrección:** marco delgado de acento y botones más compactos (Actualizar caja N, Cancelar con borde, Quitar caja en gris).
- **Barra de abajo:** «✔ N completadas · N pendientes» y «N % completado», una barra delgada que avanza con las cajas guardadas y el botón Guardar a la derecha con **tamaño fijo** (ya no crece). Al 100 % dice «✔ N de N cajas completadas». Los avisos ahora salen arriba de la barra y no la tapan; al saltar a un campo, la barra no lo cubre.
- **Pantallas angostas:** en tablet vertical cada caja ocupa dos renglones (número · piezas · categoría / lote) y en celular una columna, según el ancho real de la tarjeta y el tamaño de letra. Sin desplazamiento lateral en 390, 641, 820, 1024, 1180 y 1440 px, también con letra de 20 px (salvo el selector de lotes, que se desliza a propósito).
- Aviso «✔ Esta línea ya tiene todas sus cajas» como texto verde, sin pastilla.

### Sin cambios
- Mismos datos, reglas, validaciones, cálculo de avance, guardado y PDF. Modo piso igual que en la 1.2.0.

### Pruebas
- `pruebas/estados_caja_t.py` ahora con 137 verificaciones (barra delgada, botón de tamaño fijo, aviso que no tapa la barra, categorías del mismo tamaño). 15 grupos, 566 verificaciones, TODO BIEN.

## 1.2.0 · 13 de octubre de 2026

### Agregado
- **Empaque: cada caja muestra en qué va.** En la tabla de cajas (vista completa) cada fila lleva su estado con ícono y texto: **Pendiente** (gris), **En captura** (cian, ya escribiste algo pero falta guardar), **✔ Completada** (verde) y **Editando** (azul, con marco). Una caja solo queda «Completada» cuando se guardó con piezas, categoría y lote; tocar un color ya no basta.
- **Las cajas guardadas se quedan en la misma tabla**, en verde, arriba de las que faltan. Ya no hay una segunda tabla abajo con las mismas cajas.
- **Corregir una caja completada:** toca la fila o «Editar». Se abre con sus valores (piezas, categoría y, si hay varios lotes, lote) y abajo aparecen «Actualizar caja N», «Cancelar» y «Quitar caja». Enter actualiza y Esc cancela. Se corrige la misma caja (mismo número), nunca se crea otra. Si dejas las piezas vacías, la caja pasa a «⚠ Incompleta» y no se guarda hasta que esté bien; lo guardado no se pierde.
- **Barra de avance abajo:** «✔ N completadas · N pendientes · N % completado» y el botón Guardar crece con el avance real (al 0 % tiene su tamaño mínimo; al 100 % llena el espacio y dice «✔ N de N cajas completadas»). El ancho sale de las cajas guardadas y crece suave desde el valor anterior, sin mover el resto de la pantalla.
- El botón dice cuántas cajas va a guardar («Guardar 3 cajas») en lugar de «Guardar cajas (3)», para no confundirlo con las que faltan. Si hay una caja en corrección, «Guardar» también la guarda.
- **Modo piso:** las cajas guardadas dicen «✔ Completada» con borde verde; al tocar una para corregirla dice «Editando» con borde azul; una caja que empezaste y no se ha guardado se marca en cian. Arriba: «Completadas N de N» y «N pendientes · N % completado».

### Corregido
- En celular con texto «Muy grande», los botones de lote de Empaque ya no se salen de la pantalla.

### Sin cambios
- Datos: no hay campos nuevos en `ST` (completada = caja guardada), así que no hay migración y el estado se conserva al recargar. Mismas reglas, numeración de cajas, PDF y packing list. Quitar sigue pidiendo confirmación.

### Pruebas
- `pruebas/estados_caja_t.py` (119 verificaciones, 390/820/1440 px, tema claro y oscuro, Modo piso y rol consulta). `inicio_t.py` revisa la versión 1.2.0. 15 grupos, 548 verificaciones, TODO BIEN. La tabla de cajas mide lo mismo que antes en 641, 820, 1024 y 1440 px (también con texto de 20 px).

## 1.1.2 · 13 de octubre de 2026

### Cambiado
- **El PDF del Plan de embarques ahora trae el dibujo del camión**, igual al de la pantalla Embarque: cola y cabina, las 10 celdas con las hieleras de cada una y el color de cada embarque. Debajo va la lista de colores con el nombre de cada embarque abierto. Si la carga no cabe, el PDF muestra el aviso rojo con cuántas hieleras sobran; si no hay embarques abiertos, dice que el camión está vacío.
- Es el mismo PDF de «Descargar PDF» y de «Enviar por correo».
- El acomodo de las hieleras se calcula en un solo lugar para la pantalla y el PDF, así que siempre coinciden.

### Pruebas
- `pruebas/pdf_t.py` revisa que el Plan de embarques traiga el camión (11 verificaciones). `inicio_t.py` revisa la versión 1.1.2. 14 grupos, 429 verificaciones, TODO BIEN.

## 1.1.1 · 13 de octubre de 2026

### Corregido
- **Tabla de Entrada más fácil de leer.** Los encabezados de las 4 tallas ya no se parten en pedazos: cada uno muestra el rango principal arriba (0-650, 651-850, 851-1250, 1251-UP) y el secundario abajo (491-610, 611-850, 851-1220, 1221-UP), con el punto de color a un lado. Las columnas de talla y sus kilos van centradas.
- Los demás encabezados ya no se cortan palabra por palabra: «Kg por caja / en tanque», «T°F / tanque», «T°F / producto» y «Kg / desperdicio» van en dos renglones fijos; el resto en uno. Encabezados alineados abajo y números alineados a la derecha.
- Si la tabla no cabe, se desliza de lado dentro de su tarjeta (la página y el menú no se mueven). No se achicó la letra.
- Solo cambió la presentación: textos, datos, cálculos y el PDF son los mismos.

### Pruebas
- `pruebas/tabla_entrada_t.py` (45 verificaciones). 14 grupos, 427 verificaciones, TODO BIEN.

## 1.1.0 · 13 de octubre de 2026

### Cambiado
- **Modo piso → Registrar entrada ahora es una hoja de captura.** Ya no se abre un asistente por cada entrada: todas las entradas se ven y se editan en una sola pantalla, una fila por lote (proveedor, tanque, lote, kg de las 4 tallas y kg total). «+ Agregar entrada» crea una fila nueva al instante y pone el cursor en su primer campo.
- Temperaturas, kg por caja en tanque, desperdicio, fecha y hora quedan en «Más» de cada fila (el botón muestra cuántos datos tiene llenos).
- **Guardar entradas** guarda cada fila por separado: las que tienen errores se quedan en rojo con el mensaje junto al campo y las demás se guardan. Un doble toque no duplica lotes. Cada fila muestra su estado: Vacía, Sin guardar, ⚠ Revisar o ✔ Guardada; las guardadas se quedan en pantalla, bloqueadas.
- Aviso rojo «N entradas tienen datos por corregir · Revisar ›» que lleva al primer campo con error. Tab o Enter pasan al siguiente campo; Enter en el último campo crea otra fila.
- Encabezados de la tabla fijos al bajar; en celular, en tablet vertical y con texto «Muy grande» cada fila se vuelve tarjeta.
- Lo capturado sin guardar se conserva al ir a Inicio o cambiar de modo; el botón «Registrar entrada» del Inicio avisa «N sin guardar».
- Las reglas de guardado son las mismas de la Entrada de la vista completa (proveedor, tanque, lote único, al menos una talla con kg, fecha). Nuevo: una talla con kg negativos se marca en rojo en lugar de ignorarse.

### Pruebas
- `pruebas/entradas_t.py` (58 verificaciones) y `piso_t.py` actualizado. 13 grupos, 382 verificaciones, TODO BIEN. Lighthouse accesibilidad 100 en la nueva pantalla.

## Sin publicar (documentación, 12/oct)

### Documentación
- `CLAUDE.md`, `AGENTS.md` y carpeta `docs/` con todo el contexto del proyecto (producto, UX, marca, arquitectura, datos, decisiones, roadmap, pruebas, seguridad, Supabase, flujo de trabajo, historial) y `docs/referencias/` con los formatos en papel.
- `.claude/settings.json` registra el plugin agent-skills para Claude Code.
- La app (`index.html`) no cambió.

## 1.0.0 · 12 de octubre de 2026

Primera versión para uso diario.

### Nuevo
- **Configuración inicial:** un equipo nuevo pide crear la cuenta del Administrador; ya no vienen usuarios de ejemplo.
- **Temperatura:** bitácora real por tanque (agua, superficie, producto en °F) con fecha, hora y quién capturó.
- **Informes de cierre** en Administración, con PDF para descargar o enviar por correo.
- **Borrar los datos de este equipo** (confirmación escribiendo BORRAR).
- Versión visible en el menú del perfil.
- Encabezados de seguridad en Vercel: CSP, HSTS, Permissions-Policy, COOP; `index.html` sin caché para que las actualizaciones lleguen al recargar.

### Cambiado
- Se quitaron todos los textos, datos y botones de demostración.
- Lista ampliada de contraseñas prohibidas por ser fáciles de adivinar.
- Accesibilidad: Lighthouse 100 en las 14 pantallas (contraste del botón rojo, encabezados de tabla, etiquetas en el conteo final, orden de títulos).

### Incluye lo construido antes
Flujo Entrada → Órdenes → Empaque → Embarque → Mortalidad final; Modo piso con tarjetas que se guardan solas; avisos que llevan al lugar del problema; PDF de cada paso; ajustes de tema y tamaño de texto; menú del perfil; respaldo y restauración con limpieza de datos; rendimiento probado con un año de datos.
