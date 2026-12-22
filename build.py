#!/usr/bin/env python3
"""Genera el sitio estatico de Kebabzia en ./public (sin dependencias)."""
import html
import json
import pathlib
import shutil

ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "public"
FECHA = "22 diciembre 2026"

SECCIONES = ["Salsas", "Inquietos", "Mostrador", "Rankings", "Emprendimiento"]

ARTICULOS = [
    {
        "slug": "esta-el-emprendedor-cambiando-de-salsa",
        "seccion": "Salsas",
        "autor": "Iñaki Durumendi",
        "titulo": "¿Está el emprendedor Baldomero Lasagabaster cambiando de salsa?",
        "entradilla": "Pedía salsa blanca con tanta convicción que aseguraba que su hijo, recién nacido, la pediría en 2050 y 2070. Ahora duda. «Yo soy de salsa blanca hasta hoy. Mañana no sé», afirma.",
        "cuerpo": """
<p><span class="lugar">BILBAO.</span> Antes del cambio de encargado del Döner Abando, el emprendedor Baldomero Lasagabaster se mostraba tan identificado con la salsa blanca que aseguraba que su hijo, recién nacido, la pediría en 2050 y 2070. Tras la llegada del nuevo encargado, partidario de la picante, ha sido visto charlando con él junto al asador y ha puesto en duda su propia continuidad en la blanca. «Yo soy de salsa blanca hasta hoy. Mañana no sé», afirma.</p>
<p>Lasagabaster, de 45 años y vecino del barrio desde hace más de dos décadas, mantiene una importante relación comercial con el establecimiento. Solo nueve kebabs que ha podido documentar Kebabzia en los tiques oficiales suman 54,50 euros, sin IVA, al margen de las patatas, pero el número total de pedidos supera los 45.</p>
<p>Su última conversación con el anterior encargado tenía bastante más de acto de adhesión que de pedido. Lasagabaster hablaba de la salsa blanca en primera persona del plural e incluso se corregía a sí mismo: «No tenéis, tenemos, ¿no?, muchos años de yogur».</p>
<p>Apenas había transcurrido un minuto y medio de su visita del martes cuando el emprendedor miró el bote rojo. Fuentes de la cola confirman que lo miró «bastante».</p>
<p>Los registros de consumo permiten poner algunas cifras a esa relación:</p>
<table>
<caption>Kebabs adjudicados a Baldomero Lasagabaster</caption>
<thead><tr><th>Pedido</th><th>Mostrador</th><th>Importe sin IVA</th></tr></thead>
<tbody>
<tr><td>Durum mixto con todo (2025)</td><td>Döner Abando</td><td>6,50 €</td></tr>
<tr><td>Durum mixto con todo, otra vez (2025)</td><td>Döner Abando</td><td>6,50 €</td></tr>
<tr><td>Kebab de pollo en pan (2026)</td><td>Döner Abando</td><td>5,50 €</td></tr>
<tr><td>Menú durum con bebida (2026)</td><td>Döner Abando</td><td>8,00 €</td></tr>
<tr><td>Falafel (2026)</td><td>Döner Abando</td><td>5,00 €</td></tr>
<tr><td>Plato combinado número 4 (2026)</td><td>Döner Abando</td><td>9,00 €</td></tr>
<tr><td>Durum pequeño (2026)</td><td>Döner Abando</td><td>4,50 €</td></tr>
<tr><td>Kebab de ternera sin cebolla (2026)</td><td>Döner Abando</td><td>5,50 €</td></tr>
<tr><td>Ración de patatas para compartir, no compartida (2026)</td><td>Döner Abando</td><td>4,00 €</td></tr>
</tbody>
<tfoot><tr><td colspan="2">Total</td><td>54,50 €</td></tr></tfoot>
</table>
<p class="fuente">Fuente: tiques hallados en el bolsillo de un abrigo. Selección no exhaustiva. Importes redondeados al céntimo, excluidas las servilletas.</p>
<p>En las dos mayores compras, Lasagabaster fue el único cliente que había en la cola. Ambos kebabs se adquirieron por procedimiento abierto, como impone el mostrador. El pedido más reciente fue adjudicado tres días antes del cambio de encargado.</p>
<p>Nada de lo anterior es irregular. Kebabzia lo publica porque la tabla ya estaba hecha.</p>
<p>Lasagabaster está en su derecho de cambiar de salsa. Lo que sorprende es la velocidad con la que ha pasado de imaginar el pedido de su hijo dentro de medio siglo a no tener claro el suyo de mañana. La pregunta es si estamos ante un ejercicio de autocrítica o ante un cambio de posicionamiento coincidente con el nuevo reparto de botes.</p>
<p>Al cierre de esta edición, Lasagabaster había pedido «mitad y mitad», extremo que Kebabzia ya analiza en una segunda tabla.</p>
""",
    },
    {
        "slug": "signos-de-interrogacion-evitan-afirmar-algo",
        "seccion": "Inquietos",
        "autor": "Iñaki Durumendi",
        "titulo": "Signos de interrogación evitan por decimocuarta vez este mes que un titular tenga que afirmar algo",
        "entradilla": "«Con nosotros delante ya no lo dice el periodista, lo piensa el lector», explica el de apertura.",
        "cuerpo": """
<p><span class="lugar">BILBAO.</span> Colocándose con discreción a ambos lados de una frase que nadie estaba en condiciones de demostrar, dos signos de interrogación evitaron el martes, por decimocuarta vez en lo que va de mes, que un titular tuviera que afirmar algo. «Con nosotros delante ya no lo dice el periodista, lo piensa el lector, que es quien luego carga con ello», explicó el signo de apertura, de 11 puntos, añadiendo que el índice de éxito del procedimiento es del 100% dado que la respuesta nunca llega a publicarse. «Si alguien protesta, solo era una pregunta. Si nadie protesta, se da por contestada. El último párrafo dice que el tiempo lo dirá y nos vamos todos a casa». Al cierre de esta edición, ambos signos habían solicitado un aumento de sueldo, petición que la dirección estudia bajo el titular interno «¿Se merecen un aumento los signos de interrogación?».</p>
""",
    },
    {
        "slug": "periodista-descubre-que-un-hombre-ha-cambiado-de-opinion",
        "seccion": "Mostrador",
        "autor": "Iñaki Durumendi",
        "titulo": "Periodista de investigación descubre, tras ver dos vídeos de YouTube enteros, que un hombre ha cambiado de opinión",
        "entradilla": "Los hechos estaban publicados por el propio interesado, con su nombre, su cara y un botón de suscribirse.",
        "cuerpo": """
<p><span class="lugar">BARAKALDO.</span> Tras varios minutos de trabajo que él mismo calificó de «exhaustivos», el periodista de investigación Íñigo Arteta, de 52 años, reveló el martes que un vecino de la margen izquierda pensaba una cosa en noviembre y otra distinta en diciembre. «Tuve que ver los dos vídeos enteros, a velocidad normal», declaró Arteta, que solicitó protección de fuentes para un enlace público y precisó que la exclusiva se sostiene sobre declaraciones difundidas por el propio vecino con su nombre, su cara y un botón de suscribirse. «Hemos añadido una tabla. No guarda relación con el cambio de opinión, pero suma 54,50 euros y el total va en negrita. El lector ve una cifra en negrita y entiende que ha pasado algo». El vecino, por su parte, reconoció los hechos y admitió que cambia de opinión «a veces, sobre todo después de pensar». Al cierre de esta edición, Arteta trabajaba ya en una segunda entrega tras detectar que el hombre había dado «me gusta» a una foto.</p>
""",
    },
    {
        "slug": "director-revalida-primer-puesto-en-el-ranking-de-su-portal",
        "seccion": "Rankings",
        "autor": "Iñaki Durumendi",
        "titulo": "Director de portal revalida el primer puesto en el ranking de personas más influyentes de su portal",
        "entradilla": "El galardonado, que también ocupa los dieciocho puestos siguientes, se comunicó la noticia a sí mismo.",
        "cuerpo": """
<p><span class="lugar">BILBAO.</span> En lo que el jurado describió como una decisión «muy reñida hasta el último momento», el director de Kebabzia, Iñaki Durumendi, revalidó el lunes el primer puesto en el ranking de las 25 personas más influyentes de Kebabzia, que elabora cada año el director de Kebabzia. «Es un honor que no me esperaba», declaró Durumendi tras comunicarse la noticia a sí mismo, añadiendo que su presencia ininterrumpida en la lista es, a su vez, el principal mérito que se valora para volver a incluirlo.</p>
<table>
<caption>Personas más influyentes de Kebabzia (2026)</caption>
<thead><tr><th>Puesto</th><th>Nombre</th><th>Mérito</th></tr></thead>
<tbody>
<tr><td>1 a 19</td><td>Iñaki Durumendi</td><td>Firma todas las noticias</td></tr>
<tr><td>20</td><td>El repartidor</td><td>Trae la cena a la redacción</td></tr>
<tr><td>21</td><td>El router</td><td>Trayectoria</td></tr>
<tr><td>22</td><td>Señora de Getxo</td><td>Entró buscando una receta</td></tr>
<tr><td>23</td><td>Un bot</td><td>Lector más fiel</td></tr>
<tr><td>24</td><td>El botón de «Leer más»</td><td>Revelación del año</td></tr>
<tr><td>25</td><td>Vacante</td><td>Declarado desierto</td></tr>
</tbody>
</table>
<p class="fuente">Fuente: elaboración propia.</p>
<p>Al cierre de esta edición, la señora de Getxo había impugnado el resultado al considerar que el router «no ha hecho nada en todo el año».</p>
""",
    },
    {
        "slug": "redaccion-de-un-solo-hombre-convoca-huelga-contra-si-misma",
        "seccion": "Emprendimiento",
        "autor": "Iñaki Durumendi",
        "titulo": "Redacción formada por un solo hombre convoca huelga contra sí misma y la revienta",
        "entradilla": "La dirección, compuesta por la misma persona, calificó el paro de «irresponsable».",
        "cuerpo": """
<p><span class="lugar">BILBAO.</span> Denunciando una carga de trabajo de once noticias, un ranking y una rectificación diarias, el comité de empresa de un medio digital vizcaíno, integrado por su único trabajador, convocó el jueves una huelga indefinida que fracasó a los cuarenta minutos cuando el propio convocante acudió a su puesto como esquirol. «No vamos a ceder al chantaje», declaró el director, de 54 años, que es también el redactor, el fotógrafo, el comité y el esquirol, añadiendo que la plantilla está «muy cohesionada» y que las reuniones de primera hora son ágiles porque propone los temas, se los aprueba y se pone plazos que después incumple. «El ambiente es bueno. Lo que pasa es que hay una persona que lo envenena todo». Al cierre de esta edición, la empresa había confirmado que la cena de Navidad se celebrará en una mesa para uno y que habrá amigo invisible.</p>
""",
    },
    {
        "slug": "adjudican-un-kebab-al-unico-vecino-que-tenia-hambre",
        "seccion": "Mostrador",
        "autor": "Iñaki Durumendi",
        "titulo": "Adjudican un kebab por procedimiento abierto al único vecino que tenía hambre",
        "entradilla": "A la licitación solo concurrió una persona. El resto del barrio ya había cenado.",
        "cuerpo": """
<p><span class="lugar">BILBAO.</span> Según se desprende de la documentación a la que ha tenido acceso este medio, consistente en mirar por el escaparate, un kebab valorado en 6,50 euros fue adjudicado el jueves a las 23:40 al único vecino que lo pidió. «El procedimiento fue abierto porque la puerta lo estaba», señaló el encargado del Döner Abando, Mehmet Yilmaz, precisando que el pliego de condiciones llevaba meses a la vista de todos, plastificado y con fotos, y que cualquiera pudo presentarse. «Vino uno. Le di el kebab. No sé qué más quieren que haga». El adjudicatario, Jon Ander Urrutia, de 31 años, alegó en su defensa que «tenía hambre», versión que Kebabzia no ha podido desmentir. Al cierre de esta edición, este medio había identificado también una ayuda pública: Yilmaz le regaló una vez un té.</p>
""",
    },
    {
        "slug": "lector-termina-articulo-sin-averiguar-que-ha-pasado",
        "seccion": "Inquietos",
        "autor": "Iñaki Durumendi",
        "titulo": "Lector termina artículo de 1.400 palabras y dos tablas sin averiguar qué ha pasado",
        "entradilla": "«Hay un señor, hay una salsa y hay 54,50 euros de algo», resume.",
        "cuerpo": """
<p><span class="lugar">PORTUGALETE.</span> Levantando la vista del móvil con la expresión de quien ha bajado a un trastero y no recuerda a qué, el vecino Koldo Aranburu, de 38 años, confirmó el miércoles que había terminado un artículo de 1.400 palabras y dos tablas sin averiguar qué había pasado. «Hay un señor, hay una salsa y hay 54,50 euros de algo. En un momento dado se dice que todo es legal, y luego sigue», explicó Aranburu, añadiendo que leyó dos veces el último párrafo por si la noticia estaba allí y encontró que sus próximos movimientos ayudarán a despejar la incógnita. «Yo creo que el señor ha hecho algo. O está a punto. O lo hizo otro y él pasaba». Al cierre de esta edición, Aranburu había reenviado el artículo a tres grupos de WhatsApp con el comentario «tremendo».</p>
""",
    },
    {
        "slug": "kebabzia-en-cifras",
        "seccion": "Rankings",
        "autor": "Iñaki Durumendi",
        "titulo": "El periodismo económico local, en cifras",
        "entradilla": "Kebabzia desglosa los números que explican un sector que, sobre todo, desglosa números.",
        "cuerpo": """
<table class="cifras">
<tbody>
<tr><td>1.078</td><td>Páginas de archivo</td></tr>
<tr><td>1</td><td>Personas que las han escrito</td></tr>
<tr><td>14</td><td>Titulares con pregunta publicados este mes</td></tr>
<tr><td>0</td><td>Respuestas</td></tr>
<tr><td>84</td><td>Líneas dedicadas a sugerir algo</td></tr>
<tr><td>1</td><td>Líneas aclarando que es perfectamente legal</td></tr>
<tr><td>3</td><td>Días antes de algo en los que siempre ocurrió otra cosa</td></tr>
<tr><td>9</td><td>Filas de una tabla seria</td></tr>
<tr><td>45</td><td>Filas que no cabían pero se mencionan</td></tr>
<tr><td>100%</td><td>Totales en negrita</td></tr>
</tbody>
</table>
<p class="fuente">Fuente: elaboración propia. Selección no exhaustiva.</p>
""",
    },
]

RANKINGS = [
    "Mayores compras de durum de la historia",
    "Principales unicornios de mi calle",
    "Bares más antiguos en los que no hemos entrado",
    "Vecinos con más opiniones de Euskadi",
    "Tablas más largas publicadas por este medio",
]


WORKER = """// Generado por build.py. No editar a mano.
const ARCHIVOS = __ARCHIVOS__;
const TIPOS = { html: "text/html; charset=utf-8", css: "text/css; charset=utf-8", svg: "image/svg+xml" };

function responder(ruta, status) {
  const ext = ruta.split(".").pop();
  return new Response(ARCHIVOS[ruta], {
    status,
    headers: {
      "content-type": TIPOS[ext] || "text/plain; charset=utf-8",
      "cache-control": "public, max-age=300",
      "x-content-type-options": "nosniff",
    },
  });
}

export default {
  async fetch(request) {
    const url = new URL(request.url);
    if (url.hostname.startsWith("www.")) {
      url.hostname = url.hostname.slice(4);
      return Response.redirect(url.toString(), 301);
    }
    let ruta = decodeURIComponent(url.pathname);
    if (ruta.endsWith("/")) ruta += "index.html";
    if (ARCHIVOS[ruta] !== undefined) return responder(ruta, 200);
    if (ARCHIVOS[ruta + ".html"] !== undefined) return responder(ruta + ".html", 200);
    return responder("/404.html", 404);
  },
};
"""


def e(s):
    return html.escape(s, quote=True)


def pagina(titulo, contenido, raiz=""):
    nav = "".join(f'<a href="{raiz}index.html#{e(s.lower())}">{e(s)}</a>' for s in SECCIONES)
    ultimos = "".join(
        f'<li><a href="{raiz}{a["slug"]}.html">{e(a["titulo"])}</a></li>' for a in ARTICULOS[:5]
    )
    leidos = "".join(
        f'<li><a href="{raiz}{a["slug"]}.html">{e(a["titulo"])}</a></li>' for a in reversed(ARTICULOS[-5:])
    )
    rankings = "".join(
        f'<li><a href="{raiz}kebabzia-en-cifras.html">{e(r)}</a></li>' for r in RANKINGS
    )
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)}</title>
<meta name="description" content="Kebabzia, revista online satírica para el emprendedor del kebab. Todo lo publicado es ficción humorística.">
<link rel="icon" href="{raiz}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{raiz}style.css">
</head>
<body>
<div class="aviso">Sátira. Todo lo que se publica aquí es inventado. <a href="{raiz}sobre.html">Más información</a></div>
<header class="cabecera">
<a class="logo" href="{raiz}index.html"><span class="logo-k">K</span>ebabzia</a>
<p class="lema">Revista online para el emprendedor del kebab</p>
<nav>{nav}</nav>
</header>
<div class="marco">
<main>{contenido}</main>
<aside>
<section><h2>Lo último</h2><ul>{ultimos}</ul></section>
<section><h2>Lo más leído (por nosotros)</h2><ol>{leidos}</ol></section>
<section><h2>Rankings</h2><ul>{rankings}</ul></section>
<section class="caja"><h2>Suscríbete</h2><p>Recibe cada mañana una pregunta sin respuesta en tu correo. De momento no tenemos correo.</p></section>
</aside>
</div>
<footer>
<p><strong>Kebabzia es una publicación satírica.</strong> Los personajes, citas, cifras y establecimientos son inventados. Cualquier parecido con la realidad es periodismo de investigación.</p>
<p>© 2026 Kebabzia. <a href="{raiz}sobre.html">Aviso legal y de sátira</a></p>
</footer>
</body>
</html>
"""


def meta(a):
    return f'<p class="meta">{e(a["autor"])} | {FECHA} | <span class="etiqueta">{e(a["seccion"])}</span> | No hay comentarios (los borramos)</p>'


def construir():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    for f in (ROOT / "static").iterdir():
        shutil.copy(f, OUT / f.name)

    principal, resto = ARTICULOS[0], ARTICULOS[1:]
    portada = f"""<article class="principal" id="{e(principal['seccion'].lower())}">
<span class="etiqueta">{e(principal['seccion'])}</span>
<h1><a href="{principal['slug']}.html">{e(principal['titulo'])}</a></h1>
{meta(principal)}
<p class="entradilla">{e(principal['entradilla'])}</p>
<a class="mas" href="{principal['slug']}.html">Leer más</a>
</article>
<h2 class="franja">Último</h2>
"""
    vistos = {principal["seccion"].lower()}
    for a in resto:
        sec = a["seccion"].lower()
        ancla = f' id="{e(sec)}"' if sec not in vistos else ""
        vistos.add(sec)
        portada += f"""<article class="tarjeta"{ancla}>
<span class="etiqueta">{e(a['seccion'])}</span>
<h3><a href="{a['slug']}.html">{e(a['titulo'])}</a></h3>
{meta(a)}
<p>{e(a['entradilla'])}</p>
<a class="mas" href="{a['slug']}.html">Leer más</a>
</article>
"""
    portada += '<p class="paginacion">Página 1 de 1.078 (las otras 1.077 dicen lo mismo)</p>'
    (OUT / "index.html").write_text(
        pagina("Kebabzia. Revista online para el emprendedor del kebab", portada), encoding="utf-8"
    )

    for a in ARTICULOS:
        cuerpo = f"""<article class="entrada">
<span class="etiqueta">{e(a['seccion'])}</span>
<h1>{e(a['titulo'])}</h1>
{meta(a)}
<p class="entradilla">{e(a['entradilla'])}</p>
{a['cuerpo']}
<div class="autor">
<h2>Sobre el autor</h2>
<p><strong>Iñaki Durumendi</strong> es un personaje ficticio. Director, redactor y lector de Kebabzia. Ha coescrito dos servilletas sobre el Durum 2.0. Este portal lo incluye todos los años en la lista de las 25 personas más influyentes de este portal.</p>
</div>
</article>"""
        (OUT / f"{a['slug']}.html").write_text(pagina(a["titulo"] + " | Kebabzia", cuerpo), encoding="utf-8")

    sobre = """<article class="entrada">
<h1>Aviso legal y de sátira</h1>
<p>Kebabzia es una web de humor. Publica ficción satírica en la tradición de las revistas de parodia informativa: titulares solemnes para hechos absurdos.</p>
<p>Todo lo que aparece aquí es inventado: las personas, las citas, las cifras, las tablas, los tiques y el Döner Abando. Ninguna noticia describe hechos reales ni debe leerse como información. Ningún personaje representa a una persona real.</p>
<p>Lo que sí parodiamos son costumbres del periodismo económico local: el titular con pregunta, la tabla con total en negrita y la frase «está en su derecho, pero».</p>
<p>Kebabzia no tiene relación con ningún otro medio de comunicación, se llame como se llame.</p>
</article>"""
    (OUT / "sobre.html").write_text(pagina("Aviso legal y de sátira | Kebabzia", sobre), encoding="utf-8")
    (OUT / "404.html").write_text(
        pagina(
            "No encontrado | Kebabzia",
            '<article class="entrada"><h1>¿Existe esta página?</h1><p>Kebabzia no ha podido documentarla. Sus próximos clics ayudarán a despejar esa incógnita.</p><a class="mas" href="/">Volver a la portada</a></article>',
            raiz="/",
        ),
        encoding="utf-8",
    )
    # Worker con el sitio embebido (se despliega con `npx wrangler deploy`)
    archivos = {"/" + f.name: f.read_text(encoding="utf-8") for f in sorted(OUT.iterdir())}
    (ROOT / "worker.js").write_text(WORKER.replace("__ARCHIVOS__", json.dumps(archivos, ensure_ascii=False)), encoding="utf-8")
    print(f"{len(archivos)} archivos en {OUT} y worker.js")


if __name__ == "__main__":
    construir()
