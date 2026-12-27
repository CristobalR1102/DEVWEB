import json, os, urllib.parse, html

SITE = "https://developweb.cl"
WA = "56920331153"
TODAY = "2026-12-06"
E = html.escape

EXAMPLES = {
    "ladeliveria": ("La Delivería", "https://ladeliveria.cl", "Empanadas, pastas frescas y cóctel · Maipú",
                    "El cliente paga en la web con Mercado Pago, incluido el delivery, y cada pedido avisa al local en una app instalable en el celular.", "ladeliveria.jpg"),
    "cachapas": ("Cachapas Maracay", "https://cachapasmaracay.cl", "Comida venezolana · Santiago y Viña del Mar",
                 "Los pedidos llegan en vivo a un panel de cocina instalable, con varias sucursales y pago online.", "cachapasmaracay.jpg"),
    "bazzi": ("Bazzi Chicken", "https://bazzichicken.cl", "Pollos asados · Maipú",
              "Menú digital, pedidos por WhatsApp, horario en vivo y un panel para que el local cambie su carta.", "bazzichicken.jpg"),
    "jardin": ("Jardín de Rebeca", "https://jardinderebeca.cl", "Bar restaurante · El Monte",
               "Carta online, ubicación en Google Maps y panel de administración propio.", "jardinderebeca.jpg"),
    "vicio": ("Vicio", "https://viciocomidarapida.cl", "Street food · Comida al paso",
              "Menú digital con pedido por WhatsApp y branding a medida.", "viciocomidarapida.jpg"),
}

PLANS = [
    ("Web + Pedidos por WhatsApp", "$30.000", "$5.000", "Landing o menú digital, carrito que envía el pedido a tu WhatsApp y carta QR."),
    ("Web + Panel de administración", "$40.000", "$10.000", "Todo lo anterior, más un panel para editar productos, precios y fotos tú mismo."),
    ("Tienda con pagos online", "$50.000", "$15.000", "Todo lo anterior, más pagos online, seguimiento del pedido, panel de cocina y app instalable."),
]

PAGES = [
    dict(
        slug="pagina-web-para-restaurantes",
        short="Página web para restaurantes",
        title="Página web para restaurantes en Chile | DevWeb",
        desc="Diseño páginas web para restaurantes y locales de comida en Chile: carta digital, pedidos por WhatsApp y pagos online. Desde $30.000, pagas al final.",
        h1="Página web para restaurantes y locales de comida en Chile",
        eyebrow="// Restaurantes y comida",
        lead="Tu local ya vende en el mostrador. Una buena web hace que también te encuentren en Google, vean tu carta desde el celular y te hagan el pedido sin llamar.",
        wa="Hola! Tengo un local de comida y quiero cotizar una página web",
        examples=["cachapas", "ladeliveria", "bazzi", "jardin", "vicio"],
        sections=[
            ("Qué necesita la web de un restaurante", [
                "<p>La gente busca desde el celular, con hambre y con poco tiempo. Si tu web tarda en cargar, no muestra la carta o no dice si estás abierto, se va al siguiente local. Por eso cada web que hago parte de lo básico bien resuelto:</p>",
                "<ul><li><b>Carta con fotos y precios</b>, pensada para leerse en pantalla chica.</li><li><b>Horario, dirección y botón de Google Maps</b> para que lleguen sin preguntar.</li><li><b>Botón de WhatsApp e Instagram</b> siempre a mano.</li><li><b>Pedido directo</b>: el cliente arma su pedido en la web y te llega ya escrito.</li><li><b>Carga rápida y diseño a medida</b>, con tu logo, tus colores y tus fotos, no una plantilla genérica.</li></ul>",
            ]),
            ("Tres niveles según lo que necesite tu local", [
                "<p>No todos los locales necesitan lo mismo, así que trabajo con tres planes. Puedes partir simple y subir de nivel cuando tu negocio lo pida:</p>",
                "{{PLANS}}",
                "<p>La mensualidad incluye hosting y soporte. El dominio .cl va aparte ($10.000 al año) y yo lo compro y lo administro por ti.</p>",
            ]),
            ("Pagas cuando tu web está lista", [
                "<p>Primero conversamos por WhatsApp o Instagram y te envío una cotización sin costo. Después te muestro una propuesta de diseño, la ajustamos hasta que te guste y recién cuando estás conforme haces el pago y activo tu dominio. Sin letra chica.</p>",
            ]),
        ],
        faq=[
            ("¿Cuánto cuesta una página web para un restaurante?", "Desde $30.000 de pago inicial más una mensualidad de $5.000 que incluye hosting y soporte. Si necesitas panel de administración o pagos online, los planes suben a $40.000 y $50.000."),
            ("¿Puedo recibir pedidos por WhatsApp?", "Sí. Tu cliente elige productos en la web y se abre WhatsApp con el pedido ya escrito, con productos, cantidades y total. Tú solo confirmas."),
            ("¿Puedo cambiar los precios y la carta yo mismo?", "Sí, con el plan de panel de administración puedes agregar, editar o pausar productos y cambiar precios y fotos desde el celular o el computador."),
            ("¿Incluye carta QR para las mesas?", "Sí, la carta QR va incluida en los tres planes y te la entrego lista para imprimir."),
            ("¿Cuánto demora tener mi web lista?", "Depende de lo que necesites y de qué tan rápido me envíes tu logo, fotos y carta. Te doy un plazo claro en la cotización."),
        ],
    ),
    dict(
        slug="carta-digital-qr",
        short="Carta digital con código QR",
        title="Carta digital con código QR para tu local | DevWeb",
        desc="Carta digital con código QR para restaurantes, cafés y bares en Chile. Tus clientes la abren con la cámara del celular, sin app. Incluida en todos los planes.",
        h1="Carta digital con código QR para restaurantes, cafés y bares",
        eyebrow="// Carta QR",
        lead="Un código que tu cliente escanea con la cámara del celular y abre tu carta en tu propio dominio .cl. Sin descargar nada, sin PDF borroso y sin reimprimir cada vez que cambias un precio.",
        wa="Hola! Quiero una carta digital con código QR para mi local",
        examples=["bazzi", "jardin", "vicio"],
        sections=[
            ("Cómo funciona la carta QR", [
                "<p>Te entrego un código QR listo para imprimir. Lo pegas en las mesas, en el mostrador o en la vitrina. Tu cliente lo escanea con la cámara del celular y se abre tu carta, con fotos, precios y botones para pedir o escribirte.</p>",
                "<p>El QR siempre es el mismo: <b>aunque cambie tu carta, tu código sigue funcionando</b>. No hay que volver a imprimir nada.</p>",
            ]),
            ("Por qué es mejor que un PDF o una foto de la carta", [
                "<ul><li><b>Se ve bien en el celular</b>: está diseñada para pantalla chica, no es una imagen que hay que ampliar con los dedos.</li><li><b>Está en tu dominio .cl</b>, con tu marca, y Google la puede encontrar.</li><li><b>Se actualiza al tiro</b>: con el plan de panel de administración cambias precios, pausas productos agotados y subes fotos tú mismo.</li><li><b>Se conecta con tus pedidos</b>: el cliente puede armar su pedido y enviártelo por WhatsApp, o pagar online si tienes tienda.</li></ul>",
            ]),
            ("Qué incluye", [
                "<p>La carta QR va incluida en los tres planes, desde $30.000 de pago inicial y $5.000 al mes (hosting y soporte). Te entrego el código QR en alta calidad para imprimir en el tamaño que quieras. El dominio .cl se cobra aparte: $10.000 al año.</p>",
                "{{PLANS}}",
            ]),
        ],
        faq=[
            ("¿Mis clientes necesitan descargar una app?", "No. Escanean el QR con la cámara del celular y la carta se abre en el navegador."),
            ("¿Qué pasa si cambio mis precios o mi carta?", "El código QR sigue siendo el mismo. Con el plan de panel de administración cambias precios, productos y fotos tú mismo, sin reimprimir."),
            ("¿El QR sirve para pedir y pagar?", "Sí. La carta puede enviar el pedido a tu WhatsApp o, con el plan de pagos online, cobrar en la web con Webpay o Mercado Pago."),
            ("¿Cuánto cuesta?", "La carta QR está incluida en los tres planes: desde $30.000 de pago inicial más $5.000 mensuales. Pagas al final, cuando tu carta está lista."),
        ],
    ),
    dict(
        slug="pedidos-por-whatsapp",
        short="Página web con pedidos por WhatsApp",
        title="Página web con pedidos por WhatsApp | DevWeb Chile",
        desc="Página web con carrito que envía el pedido a tu WhatsApp ya escrito: productos, cantidades y total. Para locales de comida y negocios en Chile. Desde $30.000.",
        h1="Página web con pedidos por WhatsApp para tu negocio",
        eyebrow="// Pedidos por WhatsApp",
        lead="Tus clientes ya te escriben por WhatsApp. Con un carrito en tu web, el pedido te llega ordenado y completo, sin tener que preguntar qué quieren ni cuánto es.",
        wa="Hola! Quiero una página web con pedidos por WhatsApp",
        examples=["bazzi", "vicio"],
        sections=[
            ("Cómo funciona", [
                "<ol><li>Tu cliente entra a tu web y elige los productos de tu carta.</li><li>El carrito arma el pedido con productos, cantidades y total.</li><li>Al terminar, se abre WhatsApp con el mensaje <b>ya escrito</b>, listo para enviar.</li><li>Tú solo confirmas el pedido y lo preparas.</li></ol>",
            ]),
            ("Para quién sirve", [
                "<p>Para locales de comida, pastelerías, minimarkets, tiendas de ropa o cualquier negocio que ya atiende por WhatsApp y quiere ordenar los pedidos sin complicarse con pasarelas de pago ni comisiones.</p>",
                "<ul><li>No pagas comisión por cada venta: el pedido llega directo a tu teléfono.</li><li>No necesitas aprender un sistema nuevo: sigues atendiendo por WhatsApp.</li><li>Te llegan menos errores, porque el cliente ve el total antes de enviar.</li></ul>",
            ]),
            ("Y si más adelante quiero cobrar en la web", [
                "<p>Puedes partir con pedidos por WhatsApp y subir al plan de tienda con pagos online cuando lo necesites. Ahí tus clientes pagan en la web con Webpay o Mercado Pago, y tú ves los pedidos en un panel. Puedes ver cómo funciona en <a href=\"/tienda-online-pagos-webpay/\">tienda online con pagos online</a>.</p>",
                "{{PLANS}}",
            ]),
        ],
        faq=[
            ("¿Tiene el mismo precio que una landing?", "Sí. El carrito a WhatsApp está incluido en el plan inicial de $30.000, con una mensualidad de $5.000 que cubre hosting y soporte."),
            ("¿El cliente paga en la web?", "En este plan no: el pedido llega a tu WhatsApp y coordinas el pago como ya lo haces. Si quieres cobrar en la web, existe el plan de tienda con pagos online."),
            ("¿Puedo cambiar productos y precios?", "Sí, con el plan de panel de administración editas productos, precios y fotos tú mismo."),
            ("¿Incluye carta QR?", "Sí, la carta QR viene incluida en los tres planes."),
        ],
    ),
    dict(
        slug="tienda-online-pagos-webpay",
        short="Tienda online con pagos online",
        title="Tienda online con Webpay y Mercado Pago | DevWeb",
        desc="Tienda online para negocios en Chile con pagos Webpay y Mercado Pago, panel de cocina en vivo, seguimiento del pedido y app instalable. Desde $50.000.",
        h1="Tienda online con pagos Webpay y Mercado Pago para negocios en Chile",
        eyebrow="// Pagos online",
        lead="Que tus clientes te compren a cualquier hora, paguen en la web y tú veas cada pedido en vivo. Un sistema completo para vender más sin depender de que alguien conteste el teléfono.",
        wa="Hola! Quiero una tienda online con pagos online para mi negocio",
        examples=["cachapas", "ladeliveria"],
        sections=[
            ("Qué incluye el plan de tienda con pagos online", [
                "<ul><li><b>Pagos online</b> con Webpay, Mercado Pago u otras pasarelas, con débito, crédito o prepago.</li><li><b>Carrito y seguimiento del pedido</b>: tu cliente tiene un link para ver en qué va su pedido.</li><li><b>Panel de cocina en vivo</b>: los pedidos aparecen al instante y tu equipo cambia el estado (nuevo, preparando, listo).</li><li><b>Avisos en el celular</b>: una app instalable (PWA) te notifica cuando entra un pedido nuevo.</li><li><b>Dashboard de ventas</b>: ventas por día, productos más vendidos y lista de pedidos.</li><li><b>Panel de administración</b> para cambiar productos, precios y fotos, y <b>carta QR</b> incluida.</li></ul>",
            ]),
            ("Casos reales funcionando", [
                "<p>Es el mismo tipo de sistema que ya está funcionando en negocios reales. En <b>Cachapas Maracay</b> los pedidos llegan en vivo a un panel de cocina, con varias sucursales. En <b>La Delivería</b> el cliente paga en la web, incluido el delivery, y el local recibe un aviso en su celular por cada pedido.</p>",
            ]),
            ("Vende directo y no pagues la comisión de las apps de delivery", [
                "<p>Las apps de delivery suelen cobrar una comisión de entre 20% y 30% del valor de cada pedido, y muchos locales terminan subiendo sus precios en la app para no perder margen. Cuando tus clientes piden desde tu propia web, esa comisión no existe: el pedido es tuyo, el cliente es tuyo y el dinero llega directo a tu negocio. Solo pagas la comisión de la pasarela de pago (Webpay o Mercado Pago), que es bastante menor.</p>",
                "<p>En <a href=\"/casos/cachapas-maracay/\">Cachapas Maracay</a> las ventas online subieron con este sistema, vendiendo directo desde su web.</p>",
            ]),
            ("Precio", [
                "<p>$50.000 de pago inicial y $15.000 al mes, que incluye hosting y soporte. La pasarela de pago cobra su propia comisión por cada transacción. El dominio .cl va aparte ($10.000 al año). Pagas cuando tu tienda está lista.</p>",
                "{{PLANS}}",
            ]),
        ],
        faq=[
            ("¿Qué medios de pago puedo aceptar?", "Webpay, Mercado Pago u otra pasarela, con débito, crédito o prepago. La pasarela cobra su propia comisión."),
            ("¿Cómo me entero de que entró un pedido?", "El panel de cocina muestra los pedidos en vivo y la app instalable en el celular te envía una notificación."),
            ("¿Qué es una PWA?", "Una web que se instala en el celular como una app, con su propio ícono, sin pasar por Play Store ni App Store."),
            ("¿Mi cliente puede ver en qué va su pedido?", "Sí, recibe un link de seguimiento con el estado de su pedido."),
            ("¿Puedo partir con algo más simple?", "Sí. Puedes partir con pedidos por WhatsApp y subir de plan después, cuando lo necesites."),
        ],
    ),
    dict(
        slug="casos/cachapas-maracay",
        case=True,
        short="Caso: Cachapas Maracay",
        title="Caso Cachapas Maracay: pedidos online sin comisiones | DevWeb",
        desc="Cómo Cachapas Maracay vende directo desde su web con pedidos en vivo, panel de cocina y varias sucursales, sin pagar la comisión de las apps de delivery.",
        h1="Caso Cachapas Maracay: pedidos online en vivo para un restaurante con varias sucursales",
        eyebrow="// Caso de éxito",
        lead="Cachapas Maracay vende comida venezolana en Santiago y Viña del Mar. Con su propia web y un sistema de pedidos en vivo, sus ventas online subieron y vende directo, sin pagar la comisión de las apps de delivery.",
        wa="Hola! Vi el caso de Cachapas Maracay y quiero algo así para mi negocio",
        examples=["ladeliveria", "bazzi"],
        ex_title="Otros proyectos",
        sections=[
            ("Lo que se construyó", [
                "<ul><li><b>Elección de sucursal</b>: el cliente elige desde qué local quiere pedir.</li><li><b>Menú digital y carrito</b> pensados para pedir desde el celular.</li><li><b>Pago online</b> en la misma web.</li><li><b>Panel de cocina en vivo</b>: cada pedido aparece al instante, sin llamadas ni mensajes cruzados.</li><li><b>App instalable (PWA)</b> con notificaciones para que el local se entere apenas entra un pedido.</li></ul>",
            ]),
            ("Resultado", [
                "<p>Las <b>ventas online del local subieron</b> desde que vende con su propia web. Y como el cliente pide directo, <b>el negocio no paga la comisión de entre 20% y 30%</b> que suelen cobrar las apps de delivery como Uber Eats: solo la comisión de la pasarela de pago.</p>",
                "<p>Además, el sistema soportó un día de alta demanda sin caerse, con los pedidos llegando en vivo a la cocina.</p>",
            ]),
            ("Un sistema así para tu negocio", [
                "<p>Este sistema corresponde al plan de tienda con pagos online: $50.000 de pago inicial y $15.000 al mes con hosting y soporte. Pagas al final, cuando tu web está lista. Más detalles en <a href=\"/tienda-online-pagos-webpay/\">tienda online con pagos Webpay y Mercado Pago</a>.</p>",
                "{{PLANS}}",
            ]),
        ],
        faq=[
            ("¿Cuánto cuesta un sistema como el de Cachapas Maracay?", "Corresponde al plan de tienda con pagos online: $50.000 de pago inicial más $15.000 mensuales que incluyen hosting y soporte. La pasarela de pago cobra su propia comisión."),
            ("¿Dejo de pagar comisión a las apps de delivery?", "Los pedidos que llegan por tu propia web no pasan por esas apps, así que no pagas su comisión. Solo pagas la comisión de la pasarela de pago, que es menor."),
            ("¿Funciona con varias sucursales?", "Sí, Cachapas Maracay funciona con varias sucursales. Conversemos cómo armarlo para tu negocio."),
            ("¿Tengo que dejar las apps de delivery?", "No. Muchos negocios las mantienen y además impulsan los pedidos directos por su web, que les dejan más margen."),
        ],
    ),
    dict(
        slug="guias/vender-sin-comision-apps-delivery",
        kind="guide", article=True,
        short="Guía: vender sin comisión a las apps de delivery",
        title="Cómo vender sin pagar comisión a las apps de delivery | DevWeb",
        desc="Las apps de delivery suelen cobrar entre 20% y 30% por pedido. Aprende a vender directo desde tu propia web, cuánto cuesta y cómo lograr que tus clientes pidan ahí.",
        h1="Cómo vender por tu propia web sin pagar comisión a Uber Eats y otras apps de delivery",
        eyebrow="// Guía para locales de comida",
        lead="Las apps de delivery te traen clientes, pero se quedan con una parte grande de cada venta. Esta guía te explica cuánto es, qué necesitas para vender directo y cómo hacer que tus clientes te pidan por tu propia web.",
        wa="Hola! Quiero vender directo por mi web y dejar de pagar tantas comisiones a las apps de delivery",
        examples=["cachapas", "ladeliveria"],
        sections=[
            ("Cuánto te cobran las apps de delivery", [
                '<p>La comisión base de las apps de delivery suele estar <b>entre 20% y 30% del valor del pedido</b>, según el plan, el contrato y si el cliente retira en el local o pide con envío. Además, muchos locales terminan subiendo los precios en la app para no perder margen, lo que deja el producto más caro para el cliente.</p>',
                '<p>Un ejemplo para que lo veas en números (es solo una referencia, tus cifras pueden variar): si vendes $2.000.000 al mes por una app y la comisión es de 25%, se van <b>$500.000</b> en comisiones. Ese dinero podría quedar en tu negocio.</p>',
            ]),
            ("Qué necesitas para vender directo", [
                '<ul><li><b>Una web con tu carta</b>, con fotos y precios, pensada para pedir desde el celular.</li><li><b>Un carrito</b> que arme el pedido: por WhatsApp (<a href="/pedidos-por-whatsapp/">pedidos por WhatsApp</a>) o con pago online en la misma web (<a href="/tienda-online-pagos-webpay/">tienda online con Webpay y Mercado Pago</a>).</li><li><b>Un panel para tu cocina</b> donde los pedidos aparezcan en vivo, para no depender de mirar el teléfono todo el rato.</li><li><b>Avisos en el celular</b> cuando entra un pedido nuevo.</li></ul>',
                '<p>Al pagar online en tu web solo pagas la comisión de la pasarela de pago (Webpay, Mercado Pago u otra), que es menor que la de una app de delivery. Cada pasarela publica sus tarifas.</p>',
            ]),
            ("Cómo lograr que tus clientes pidan directo", [
                '<ul><li><b>Pon el enlace de tu web en todos lados</b>: biografía de Instagram, estado de WhatsApp y tu perfil de Google.</li><li><b>Usa un código QR en tu local</b>: en mesas, mostrador y vitrina, para que tus clientes habituales pidan directo la próxima vez.</li><li><b>Ofrece un incentivo por pedir en tu web</b>, por ejemplo un pequeño descuento o un extra. Un 10% de descuento sigue dejándote más margen que una comisión de 25%.</li><li><b>Atiende bien y rápido</b>: un cliente que recibe un buen pedido vuelve a pedirte sin pasar por una app.</li></ul>',
                '<p>Antes de poner material promocional dentro de los pedidos que salen por una app, revisa las condiciones de esa app.</p>',
            ]),
            ("No necesitas dejar las apps", [
                '<p>Puedes mantener tu presencia en las apps para que te descubran clientes nuevos y, al mismo tiempo, impulsar los pedidos directos por tu propia web. Cada pedido que se mueve a tu canal propio es un pedido en que no pagas comisión.</p>',
            ]),
            ("Un caso real", [
                '<p>En <a href="/casos/cachapas-maracay/">Cachapas Maracay</a> las ventas online subieron vendiendo directo desde su web, con pedidos en vivo en la cocina y varias sucursales. El local no paga la comisión de una app de delivery por esos pedidos; solo la de la pasarela de pago.</p>',
                '{{PLANS}}',
            ]),
        ],
        faq=[
            ("¿Cuánto cobran las apps de delivery?", "La comisión base suele estar entre 20% y 30% del valor del pedido, y varía según el plan, el contrato y si el pedido es con envío o para retirar."),
            ("¿Puedo usar mi web y las apps de delivery a la vez?", "Sí. Puedes seguir en las apps para captar clientes nuevos y dirigir a tus clientes habituales a tu propia web."),
            ("¿Cuánto cuesta una tienda online para vender directo?", "El plan de tienda con pagos online cuesta $50.000 de pago inicial más $15.000 mensuales con hosting y soporte. La pasarela de pago cobra su propia comisión. Pagas al final, cuando tu web está lista."),
            ("¿Puedo cobrar el delivery en mi web?", "Sí, la web puede cobrar el envío junto con el pedido, como en La Delivería. La forma de repartir la defines tú."),
            ("¿Y si no quiero pagos online?", "Puedes partir con pedidos por WhatsApp desde $30.000: el cliente arma su pedido en la web y te llega ya escrito, sin comisión por venta."),
        ],
    ),
    dict(
        slug="guias/como-hacer-carta-qr-restaurante",
        kind="guide", article=True,
        short="Guía: cómo hacer una carta QR",
        title="Cómo hacer una carta QR para tu restaurante: guía | DevWeb",
        desc="Guía paso a paso para hacer una carta QR para tu restaurante o café: qué necesitas, cómo crear el código, cómo imprimirlo y qué errores evitar.",
        h1="Cómo hacer una carta QR para tu restaurante o café, paso a paso",
        eyebrow="// Guía de carta QR",
        lead="Una carta QR le permite a tu cliente ver tu menú en el celular con solo escanear un código. Aquí tienes los pasos para hacerla bien, qué errores evitar y cuándo conviene que te la deje lista un profesional.",
        wa="Hola! Quiero una carta QR para mi local y necesito ayuda",
        examples=["bazzi", "jardin"],
        sections=[
            ("Paso 1: ordena tu carta", [
                '<p>Antes de crear nada, junta todo en un solo lugar: categorías (entradas, platos, bebidas, postres), nombres claros, precios actualizados y, si puedes, una buena foto de tus productos más vendidos. Revisa que no haya productos agotados o precios viejos.</p>',
            ]),
            ("Paso 2: decide dónde va a vivir tu carta", [
                '<p>El código QR solo es una puerta: tiene que llevar a algún lugar. Estas son las opciones más comunes:</p>',
                '<ul><li><b>Un PDF</b>: es lo más rápido, pero suele verse mal en el celular, pesa y hay que reemplazarlo cada vez que cambias algo.</li><li><b>Una plataforma de cartas</b>: funciona, pero la carta queda en una dirección de terceros y suele haber un pago recurrente.</li><li><b>Una página web propia</b>: tu carta queda en tu dominio .cl, se ve bien en cualquier celular, puedes mostrar fotos y botones de pedido, y Google la puede encontrar. Es la opción más completa.</li></ul>',
            ]),
            ("Paso 3: genera el código QR", [
                '<p>El QR se genera a partir de la dirección web de tu carta. Lo importante es que esa dirección <b>no cambie nunca</b>: si hoy imprimes el QR y mañana cambias la dirección, todos los códigos impresos dejan de servir. Por eso conviene que apunte a tu propio dominio.</p>',
            ]),
            ("Paso 4: pruébalo antes de imprimir", [
                '<ul><li>Escanéalo con un iPhone y con un Android.</li><li>Pruébalo con mala señal, como si el cliente estuviera dentro del local con pocos datos.</li><li>Comprueba que la carta cargue rápido y se lea bien sin hacer zoom.</li></ul>',
            ]),
            ("Paso 5: imprímelo y ponlo donde se vea", [
                '<ul><li><b>Tamaño</b>: no lo hagas muy pequeño; al menos unos 3 x 3 cm, con buen contraste (oscuro sobre fondo claro) y un margen en blanco alrededor.</li><li><b>Lugar</b>: en cada mesa, en el mostrador, en la vitrina y en la entrada.</li><li><b>Material</b>: usa un soporte que aguante grasa, líquidos y limpieza.</li><li><b>Invitación clara</b>: agrega una frase como "Escanea y mira nuestra carta".</li></ul>',
            ]),
            ("Errores que conviene evitar", [
                '<ul><li>Un QR que lleva a un PDF pesado o que obliga a descargar una app.</li><li>Cambiar la dirección a la que apunta el código después de imprimir.</li><li>Dejar la carta desactualizada, con precios o productos que ya no existen.</li><li>No probar el código en distintos celulares.</li></ul>',
                '<p>Si prefieres no hacerlo tú, puedo dejarte la carta QR lista: está incluida en todos mis planes, desde $30.000, y te entrego el código en alta calidad para imprimir. Mira cómo funciona en <a href="/carta-digital-qr/">carta digital con código QR</a>.</p>',
                '{{PLANS}}',
            ]),
        ],
        faq=[
            ("¿Cuánto cuesta hacer una carta QR?", "Una carta QR sencilla puede hacerse gratis con un PDF, pero se ve mal en el celular. Con una web propia, la carta QR viene incluida en mis planes, desde $30.000 de pago inicial más $5.000 al mes con hosting y soporte."),
            ("¿Qué pasa si cambio mis precios?", "Si la carta vive en una página web con panel de administración, cambias precios y productos tú mismo y el QR sigue siendo el mismo."),
            ("¿Mis clientes necesitan descargar algo?", "No. Escanean el código con la cámara del celular y la carta se abre en el navegador."),
            ("¿De qué tamaño debo imprimir el QR?", "Procura que no sea muy pequeño: unos 3 x 3 cm como mínimo, con buen contraste y margen en blanco alrededor. Pruébalo siempre antes de imprimir muchas copias."),
        ],
    ),
    dict(
        slug="guias/cuanto-cuesta-una-pagina-web-en-chile",
        kind="guide", article=True,
        short="Guía: cuánto cuesta una página web",
        title="¿Cuánto cuesta una página web en Chile? Guía de precios | DevWeb",
        desc="Cuánto cuesta una página web en Chile: pago inicial, mensualidad, dominio .cl y hosting. Mis precios reales desde $30.000 y qué hace que el costo cambie.",
        h1="¿Cuánto cuesta una página web en Chile? Precios y qué incluye cada uno",
        eyebrow="// Guía de precios",
        lead="El precio de una página web depende de lo que necesites: no es lo mismo una landing simple que una tienda con pagos online. Aquí te explico cómo se arma el costo y cuánto cobro yo por cada tipo de web.",
        wa="Hola! Quiero cotizar una página web y saber cuánto me costaría",
        examples=["vicio", "bazzi", "cachapas"],
        sections=[
            ("Respuesta corta", [
                '<p>Mis webs parten desde <b>$30.000 de pago inicial</b> más una mensualidad de $5.000 que incluye hosting y soporte. El dominio .cl se paga aparte: $10.000 al año. Los precios están en pesos chilenos, sin boleta; con boleta de honorarios se suma el impuesto. Pagas al final, cuando tu web está lista y te gusta.</p>',
                '{{PLANS}}',
            ]),
            ("Qué se paga cuando haces una página web", [
                '<ul><li><b>Diseño y desarrollo</b>: crear la web a medida (el pago inicial).</li><li><b>Dominio</b>: tu dirección, como tunegocio.cl. En un .cl cuesta $10.000 al año.</li><li><b>Hosting</b>: el lugar donde vive tu web para estar siempre online.</li><li><b>Mantención y soporte</b>: que la web siga segura, actualizada y con ayuda si algo falla.</li></ul>',
                '<p>En mis planes, el hosting y el soporte van dentro de la mensualidad, así que no tienes que contratar nada por separado, salvo el dominio.</p>',
            ]),
            ("Qué hace que una web cueste más o menos", [
                '<ul><li><b>Pedidos y pagos</b>: una web informativa es más simple que una con carrito, y una con pagos online incluye más trabajo.</li><li><b>Panel de administración</b>: si quieres cambiar productos y precios tú mismo, hay que construir ese panel.</li><li><b>Diseño a medida o plantilla</b>: una web hecha desde cero según tu negocio toma más trabajo que una plantilla genérica.</li><li><b>Contenido</b>: cuánto material tienes listo (logo, fotos, textos) y cuántos productos hay que cargar.</li></ul>',
            ]),
            ("Preguntas que conviene hacer antes de contratar", [
                '<ul><li>¿Qué incluye exactamente la mensualidad?</li><li>¿Cuándo se paga: todo por adelantado o al final?</li><li>¿El precio incluye dominio y hosting?</li><li>¿Podré cambiar productos y precios yo mismo?</li><li>¿Qué soporte tengo si algo falla?</li></ul>',
                '<p>Si quieres ver cómo se ve el resultado, mira los <a href="/#trabajos">trabajos que ya hice</a> o la web de un <a href="/casos/cachapas-maracay/">negocio que sube sus ventas online</a>.</p>',
            ]),
        ],
        faq=[
            ("¿Cuánto cuesta la web más simple?", "Mi plan más simple, con carta digital, carrito a WhatsApp y carta QR, parte en $30.000 de pago inicial y $5.000 al mes."),
            ("¿Tengo que pagar mensualidad?", "Mis planes incluyen una mensualidad que cubre hosting y soporte para que tu web esté siempre online y segura. Es lo que mantiene tu web funcionando."),
            ("¿Cuánto cuesta el dominio .cl?", "$10.000 al año. Lo compro y lo administro por ti."),
            ("¿Cuándo pago?", "Al final, cuando tu web está lista y estás conforme. Activo tu dominio y queda operativa."),
            ("¿Los precios incluyen boleta?", "Los precios publicados son sin boleta. Puedo emitir boleta de honorarios y en ese caso se suma el impuesto correspondiente."),
        ],
    ),
    dict(
        slug="diseno-web-maipu",
        area=["Maipú", "Santiago", "El Monte", "Viña del Mar"],
        short="Diseño de páginas web en Maipú y Santiago",
        title="Diseño de páginas web en Maipú y Santiago | DevWeb",
        desc="Diseño páginas web a medida para negocios de Maipú, Santiago y regiones: carta digital, pedidos por WhatsApp y pagos online. Desde $30.000, pagas al final.",
        h1="Diseño de páginas web en Maipú y Santiago para negocios locales",
        eyebrow="// Maipú · Santiago · regiones",
        lead="Hago páginas web para negocios de barrio que quieren que los encuentren en Google, mostrar su carta en el celular y recibir pedidos sin complicarse. Trabajo con negocios de Maipú, Santiago, El Monte y Viña del Mar.",
        wa="Hola! Tengo un negocio en Maipú y quiero cotizar una página web",
        examples=["ladeliveria", "bazzi", "jardin", "cachapas"],
        sections=[
            ("Webs para negocios de barrio", [
                '<p>Una web local no necesita ser enorme: necesita que se vea bien en el celular, cargue rápido y deje claro qué vendes, dónde estás y cómo pedirte. Algunos de los negocios con los que he trabajado:</p>',
                '<ul><li><b>La Delivería</b> y <b>Bazzi Chicken</b>, en Maipú.</li><li><b>Jardín de Rebeca</b>, en El Monte.</li><li><b>Cachapas Maracay</b>, en Santiago y Viña del Mar.</li></ul>',
            ]),
            ("Cómo ayuda una web a que te encuentren en tu comuna", [
                '<ul><li><b>Tu perfil de Google conectado a tu web</b>: cuando buscan tu rubro en tu zona, Google muestra negocios con perfil y web completos.</li><li><b>Datos consistentes</b>: mismo nombre, teléfono y horario en tu web, tu perfil de Google y tus redes.</li><li><b>Botón de Google Maps y WhatsApp</b> para que lleguen y te escriban sin vueltas.</li><li><b>Reseñas</b>: pídeles a tus clientes contentos que te dejen una reseña en Google; cuentan mucho al buscar negocios cerca.</li></ul>',
            ]),
            ("Qué incluye y cuánto cuesta", [
                '<p>Trabajo a distancia por WhatsApp e Instagram: conversamos, te muestro una propuesta de diseño, la ajustamos y recién cuando te gusta haces el pago. Desde $30.000 de pago inicial más $5.000 al mes con hosting y soporte.</p>',
                '{{PLANS}}',
                '<p>También puedes ver la guía <a href="/guias/cuanto-cuesta-una-pagina-web-en-chile/">cuánto cuesta una página web en Chile</a>.</p>',
            ]),
        ],
        faq=[
            ("¿Trabajas solo con negocios de Maipú?", "No. Trabajo con negocios de Maipú, Santiago, El Monte, Viña del Mar y de otras partes de Chile, porque todo se coordina por WhatsApp e Instagram."),
            ("¿Cuánto cuesta una página web para mi negocio?", "Desde $30.000 de pago inicial más $5.000 mensuales con hosting y soporte. El dominio .cl va aparte: $10.000 al año."),
            ("¿Cuándo pago?", "Al final, cuando tu web está lista y estás conforme."),
            ("¿Puedo recibir pedidos por WhatsApp?", "Sí. Tu cliente arma el pedido en la web y se abre WhatsApp con el mensaje ya escrito."),
        ],
    ),
    dict(
        slug="pagina-web-para-comida-rapida-y-delivery",
        short="Página web para comida rápida y delivery",
        title="Página web para comida rápida y delivery | DevWeb",
        desc="Página web para locales de comida rápida, street food y delivery en Chile: menú digital, pedidos por WhatsApp o pago online y panel de cocina. Desde $30.000.",
        h1="Página web para locales de comida rápida, street food y delivery",
        eyebrow="// Comida rápida y delivery",
        lead="En un local de comida al paso importan la rapidez y que los pedidos lleguen bien. Una web hecha para eso muestra tu menú, recibe el pedido ordenado y se lo pasa a tu cocina sin errores.",
        wa="Hola! Tengo un local de comida rápida y quiero una página web para recibir pedidos",
        examples=["vicio", "cachapas", "ladeliveria"],
        sections=[
            ("Lo que más necesita un local de comida rápida", [
                '<ul><li><b>Un menú claro y con fotos</b>, fácil de recorrer con el pulgar.</li><li><b>Pedidos sin errores</b>: el cliente elige productos y cantidades, y ves el total antes de confirmar.</li><li><b>Pedidos que llegan a la cocina al tiro</b>, en horas peak, sin depender de que alguien conteste el teléfono.</li><li><b>Un canal propio</b> para que tus clientes habituales te pidan directo, sin pasar por una app que cobra comisión.</li></ul>',
            ]),
            ("Tres formas de recibir pedidos", [
                '<ul><li><b>Por WhatsApp</b>: el carrito arma el pedido y te llega ya escrito. Es lo más simple y sin comisión por venta. Mira <a href="/pedidos-por-whatsapp/">pedidos por WhatsApp</a>.</li><li><b>Con pago online</b>: el cliente paga en la web con Webpay o Mercado Pago, y tú ves el pedido en un panel de cocina en vivo. Mira <a href="/tienda-online-pagos-webpay/">tienda online con pagos</a>.</li><li><b>Con delivery pagado en la web</b>: como en La Delivería, donde el cliente paga el pedido y el envío.</li></ul>',
            ]),
            ("Vende directo y mejora tu margen", [
                '<p>Las apps de delivery suelen cobrar entre 20% y 30% por pedido. Cada pedido que llega por tu propia web te deja más margen. Lee cómo hacerlo en <a href="/guias/vender-sin-comision-apps-delivery/">cómo vender sin pagar comisión a las apps de delivery</a>.</p>',
                '{{PLANS}}',
            ]),
        ],
        faq=[
            ("¿Cuánto cuesta una web para un local de comida rápida?", "Desde $30.000 de pago inicial más $5.000 al mes con hosting y soporte. Si quieres pago online y panel de cocina, el plan es de $50.000 más $15.000 al mes."),
            ("¿Los pedidos llegan a mi cocina en vivo?", "Con el plan de tienda con pagos online, sí: aparecen en un panel de cocina y el celular te avisa cuando entra uno nuevo."),
            ("¿Puedo cambiar el menú y los precios?", "Sí, con el plan de panel de administración cambias productos, precios y fotos tú mismo."),
            ("¿Incluye carta QR?", "Sí, la carta QR viene incluida en los tres planes."),
        ],
    ),
]

def wa_url(msg):
    return f"https://wa.me/{WA}?text=" + urllib.parse.quote(msg)

def plans_html():
    rows = "".join(
        f"<div class=\"plan\"><h3>{E(n)}</h3><p class=\"price\">{E(p)} <small>+ {E(m)}/mes</small></p><p>{E(d)}</p></div>"
        for n, p, m, d in PLANS)
    return f"<div class=\"plans\">{rows}</div>"

def examples_html(keys):
    cards = ""
    for k in keys:
        name, url, sub, desc, img = EXAMPLES[k]
        cards += (f"<a class=\"ex\" href=\"{url}\" target=\"_blank\" rel=\"noopener\">"
                  f"<img src=\"/assets/work/{img}\" alt=\"Sitio web de {E(name)}\" width=\"480\" height=\"300\" loading=\"lazy\">"
                  f"<div><h3>{E(name)}</h3><p class=\"sub\">{E(sub)}</p><p>{E(desc)}</p></div></a>")
    return f"<div class=\"exs\">{cards}</div>"

def page(p):
    url = f"{SITE}/{p['slug']}/"
    kind = lambda q: q.get("kind") or ("case" if q.get("case") else "service")
    services = [q for q in PAGES if q["slug"] != p["slug"] and kind(q) == "service"]
    guides = [q for q in PAGES if q["slug"] != p["slug"] and kind(q) != "service"]
    body = ""
    for h2, blocks in p["sections"]:
        body += f"<section><h2>{E(h2)}</h2>" + "".join(plans_html() if b == "{{PLANS}}" else b for b in blocks) + "</section>"
    faq_html = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in p["faq"])
    link_li = lambda qs: "".join(f"<li><a href=\"/{q['slug']}/\">{E(q['short'])}</a></li>" for q in qs)
    other_links = link_li(services)
    guide_links = link_li(guides)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Inicio", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": p["short"], "item": url}]},
        ({"@type": "Article", "@id": url + "#article", "headline": p["h1"], "description": p["desc"], "url": url,
          "inLanguage": "es-CL", "datePublished": TODAY, "dateModified": TODAY,
          "image": SITE + "/assets/og-image.jpg", "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"},
          "mainEntityOfPage": url}
         if (p.get("case") or p.get("article")) else
         {"@type": "Service", "@id": url + "#service", "name": p["h1"], "serviceType": p["short"], "url": url,
          "description": p["desc"], "inLanguage": "es-CL",
          "areaServed": ([{"@type": "City", "name": c} for c in p["area"]] if p.get("area") else {"@type": "Country", "name": "Chile"}),
          "provider": {"@id": SITE + "/#org"}}),
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]},
    ]}
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(p['title'])}</title>
<meta name="description" content="{E(p['desc'])}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#050505">
<meta property="og:type" content="website">
<meta property="og:site_name" content="DevWeb Cristobal">
<meta property="og:locale" content="es_CL">
<meta property="og:title" content="{E(p['title'])}">
<meta property="og:description" content="{E(p['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/assets/icon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/pages.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<nav class="top"><div class="wrap">
  <a href="/" class="brand" aria-label="DevWeb, inicio"><img src="/assets/logo-wordmark.png" alt="DevWeb" width="116" height="30"></a>
  <div class="links"><a href="/#trabajos">Trabajos</a><a href="/#precios">Precios</a><a class="btn" href="{wa_url(p['wa'])}" target="_blank" rel="noopener">Cotizar por WhatsApp</a></div>
</div></nav>
<main class="wrap">
  <p class="crumbs"><a href="/">Inicio</a> › {E(p['short'])}</p>
  <header class="hero">
    <span class="eyebrow">{E(p['eyebrow'])}</span>
    <h1>{E(p['h1'])}</h1>
    <p class="lead">{E(p['lead'])}</p>
    <div class="cta"><a class="btn" href="{wa_url(p['wa'])}" target="_blank" rel="noopener">Cotizar por WhatsApp</a><a class="btn ghost" href="/#precios">Ver planes y precios</a></div>
  </header>
  {body}
  <section><h2>{E(p.get('ex_title', 'Ejemplos reales'))}</h2><p>Negocios de Chile que ya funcionan con webs hechas a medida. Haz clic para visitarlos en vivo.</p>{examples_html(p['examples'])}</section>
  <section><h2>Preguntas frecuentes</h2><div class="faq">{faq_html}</div></section>
  <section class="final"><h2>¿Hablamos de tu negocio?</h2><p>Cuéntame qué vendes y te respondo en menos de 24 horas con una propuesta y un precio cerrado. Pagas al final, cuando tu web está lista.</p><div class="cta"><a class="btn" href="{wa_url(p['wa'])}" target="_blank" rel="noopener">Escribir por WhatsApp</a><a class="btn ghost" href="https://ig.me/m/developweb.cl" target="_blank" rel="noopener">Instagram</a></div></section>
  <section><h2>Otros servicios</h2><ul class="more">{other_links}<li><a href="/">Todos los servicios y precios de DevWeb</a></li></ul></section>
  <section><h2>Guías y casos</h2><ul class="more">{guide_links}</ul></section>
</main>
<footer><div class="wrap"><span>© 2026 DevWeb Cristobal · Hecho a mano en Chile</span><a href="https://www.instagram.com/developweb.cl/" target="_blank" rel="noopener">Instagram ↗</a></div></footer>
</body>
</html>
"""

root = os.getcwd()
for p in PAGES:
    d = os.path.join(root, p["slug"])
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(page(p))
    print("wrote", p["slug"])

urls = [("/", "1.0")] + [(f"/{p['slug']}/", "0.8") for p in PAGES] + [("/inmobiliarias/", "0.8")]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u, pr in urls:
    sm += f"  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod><changefreq>monthly</changefreq><priority>{pr}</priority></url>\n"
sm += "</urlset>\n"
open(os.path.join(root, "sitemap.xml"), "w", encoding="utf-8", newline="\n").write(sm)
open(os.path.join(root, "robots.txt"), "w", encoding="utf-8", newline="\n").write(
    f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
print("sitemap + robots")
