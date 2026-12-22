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
        "entradilla": "Antes del cambio de dueño del Döner Abando pedía salsa blanca con tanta convicción que aseguraba que su hijo, recién nacido, la pediría en 2050 y 2070. Ahora duda. «Yo soy de salsa blanca hasta hoy. Mañana no sé», afirma.",
        "cuerpo": """
<p>Antes del cambio de dueño del Döner Abando, el emprendedor Baldomero Lasagabaster se mostraba tan identificado con la salsa blanca que aseguraba que su hijo, recién nacido, la pediría en 2050 y 2070. Tras la llegada del nuevo encargado, partidario de la picante, ha sido visto charlando con él junto al asador y ha puesto en duda su propia continuidad como cliente de la blanca. «Yo soy de salsa blanca hasta hoy. Mañana no sé», afirma.</p>
<p>Lasagabaster, de 45 años y vecino del barrio desde hace más de dos décadas, mantiene una importante relación comercial con el establecimiento. Solo nueve kebabs que ha podido documentar Kebabzia en los tiques oficiales suman 54,50 euros, sin IVA, al margen de las patatas, pero el número total de pedidos supera los 45.</p>
<p>La conversación que mantuvo en campaña con el anterior encargado tenía bastante más de acto de adhesión que de pedido. Lasagabaster hablaba de la salsa blanca en primera persona del plural. Al referirse a la experiencia del local con el yogur, incluso se corregía a sí mismo: «No tenéis, tenemos, ¿no?, muchos años de salsa».</p>
<p>Apenas había transcurrido un minuto y medio de su visita del martes cuando el emprendedor miró el bote rojo. Fuentes de la cola, que pidieron no ser identificadas porque tenían prisa, confirman que lo miró «bastante».</p>
<p>Los registros de consumo permiten poner algunas cifras a esa relación:</p>
<table>
<caption>Kebabs adjudicados a Baldomero Lasagabaster</caption>
<thead><tr><th>Pedido</th><th>Mostrador</th><th>Importe sin IVA</th></tr></thead>
<tbody>
<tr><td>Durum mixto con todo (2025)</td><td>Döner Abando</td><td>6,50 €</td></tr>
<tr><td>Durum mixto con todo, otra vez (2025)</td><td>Döner Abando</td><td>6,50 €</td></tr>
<tr><td>Kebab de pollo en pan (2026)</td><td>Döner Abando</td><td>5,50 €</td></tr>
<tr><td>Menú durum con bebida (2026)</td><td>Döner Abando</td><td>8,00 €</td></tr>
<tr><td>Falafel «por probar» (2026)</td><td>Döner Abando</td><td>5,00 €</td></tr>
<tr><td>Plato combinado número 4 (2026)</td><td>Döner Abando</td><td>9,00 €</td></tr>
<tr><td>Durum pequeño «que no tengo mucha hambre» (2026)</td><td>Döner Abando</td><td>4,50 €</td></tr>
<tr><td>Kebab de ternera sin cebolla (2026)</td><td>Döner Abando</td><td>5,50 €</td></tr>
<tr><td>Ración de patatas para compartir, no compartida (2026)</td><td>Döner Abando</td><td>4,00 €</td></tr>
</tbody>
<tfoot><tr><td colspan="2">Total</td><td>54,50 €</td></tr></tfoot>
</table>
<p class="fuente">Fuente: tiques encontrados en el bolsillo de un abrigo. Selección no exhaustiva. Importes redondeados al céntimo, excluidas las servilletas.</p>
<p>En las dos mayores compras, Lasagabaster fue el único cliente que había en la cola. Ambos kebabs se adquirieron por procedimiento abierto, como impone el mostrador. El pedido más reciente de los localizados fue adjudicado tres días antes del cambio de encargado. En este caso había cuatro personas esperando.</p>
<p>Conviene precisar que nada de lo anterior es irregular, ilegal ni siquiera raro. Kebabzia lo publica igualmente porque ya había hecho la tabla.</p>
<p>Lasagabaster está en su derecho de cambiar de salsa e incluso de pedir las dos. Lo que sorprende es la velocidad con la que ha pasado de imaginar el pedido de su hijo dentro de medio siglo a no tener claro el suyo de mañana.</p>
<p>La pregunta es si estamos ante un ejercicio de autocrítica que le llevará a reformar la salsa blanca desde dentro o ante un cambio de posicionamiento coincidente con el nuevo reparto de botes. Sus próximos pedidos ayudarán a despejar esa incógnita, y los nuestros también, porque seguiremos allí mirando.</p>
""",
    },
    {
        "slug": "pregunta-en-titular-evita-afirmar-algo",
        "seccion": "Inquietos",
        "autor": "Iñaki Durumendi",
        "titulo": "Una pregunta en un titular evita por decimocuarta vez este mes tener que afirmar algo",
        "entradilla": "«Si lo pones entre interrogaciones ya no lo has dicho tú, lo ha pensado el lector», explica el signo de apertura, que trabaja a jornada completa.",
        "cuerpo": """
<p>Un signo de interrogación de apertura y su compañero de cierre han conseguido este mes, por decimocuarta vez consecutiva, que un titular insinúe algo sin que nadie tenga que sostenerlo después. «Es un trabajo discreto pero muy agradecido», ha declarado el de cierre, visiblemente encorvado.</p>
<p>El procedimiento es sencillo. Se toma una afirmación que no se puede demostrar, se le añaden dos signos y se publica. Si alguien protesta, se le recuerda que solo era una pregunta. Si nadie protesta, se da por contestada.</p>
<p>Expertos en titulares consultados por Kebabzia coinciden en que la técnica tiene un índice de éxito del 100%, dado que la respuesta nunca llega a publicarse. «El último párrafo siempre dice que el tiempo lo dirá. El tiempo, que yo sepa, todavía no ha dicho nada», señala uno de ellos.</p>
<p>Los dos signos han pedido un aumento. La dirección estudia la propuesta bajo el titular interno «¿Se merecen un aumento los signos de interrogación?», lo que en la práctica significa que no.</p>
<p>¿Es este artículo un ejemplo de lo mismo que critica? Sus próximos párrafos ayudarían a despejar esa incógnita, pero no hay más.</p>
""",
    },
    {
        "slug": "investigacion-revela-que-un-vecino-ha-cambiado-de-opinion",
        "seccion": "Mostrador",
        "autor": "Iñaki Durumendi",
        "titulo": "Una exhaustiva investigación de tres pestañas del navegador revela que un vecino ha cambiado de opinión",
        "entradilla": "El hombre opinaba una cosa en noviembre y otra distinta en diciembre. Kebabzia ha podido acceder en exclusiva a ambas, que estaban publicadas.",
        "cuerpo": """
<p>Un equipo de investigación de Kebabzia, formado por una persona y un café, ha destapado tras varios minutos de trabajo que un vecino de la margen izquierda pensaba una cosa hace un mes y ahora piensa otra. Los hechos han sido contrastados con dos vídeos que el propio vecino había subido a internet con su nombre, su cara y un botón de suscribirse.</p>
<p>«Fue muy duro. Tuve que ver los dos enteros», relata el autor de la investigación, que solicitó protección de fuentes para un enlace público.</p>
<p>La pieza incluye una tabla. No se sabe muy bien de qué, pero suma. «Una tabla con un total abajo da mucha seriedad. El lector ve una cifra en negrita y entiende que ha pasado algo», explican desde la redacción, que es también el salón.</p>
<p>El vecino, por su parte, ha reconocido los hechos. «Sí, cambié de opinión. Me pasa a veces, sobre todo después de pensar», ha confesado, sin que hasta el momento se le conozca abogado.</p>
<p>La investigación concluye recordando que cambiar de opinión es perfectamente legítimo, frase que ocupa una línea de las ochenta y cuatro dedicadas a sugerir lo contrario.</p>
<p>Kebabzia seguirá informando en cuanto el vecino vuelva a opinar algo.</p>
""",
    },
    {
        "slug": "las-25-personas-mas-influyentes-de-este-portal",
        "seccion": "Rankings",
        "autor": "Iñaki Durumendi",
        "titulo": "Ranking: las 25 personas más influyentes de este portal, según este portal",
        "entradilla": "El director de Kebabzia ocupa los puestos 1 a 19. El resto del podio se lo reparten el repartidor, el router y una señora que entró por error buscando una receta.",
        "cuerpo": """
<p>Un año más, Kebabzia publica su prestigioso ranking de las personas más influyentes de Kebabzia, elaborado con una metodología rigurosa que consiste en que lo hace el director.</p>
<p>Iñaki Durumendi, director, redactor jefe, redactor raso, fotógrafo, moderador de comentarios y único comentarista, revalida el primer puesto y debuta además en los dieciocho siguientes. «Es un honor que no me esperaba», ha declarado tras comunicarse la noticia a sí mismo.</p>
<table>
<caption>Personas más influyentes de Kebabzia (2026)</caption>
<thead><tr><th>Puesto</th><th>Nombre</th><th>Mérito</th></tr></thead>
<tbody>
<tr><td>1 a 19</td><td>Iñaki Durumendi</td><td>Firma todas las noticias del día</td></tr>
<tr><td>20</td><td>El repartidor</td><td>Trae la cena a la redacción</td></tr>
<tr><td>21</td><td>El router</td><td>Sin él no hay periodismo</td></tr>
<tr><td>22</td><td>Señora de Getxo</td><td>Entró buscando una receta de durum</td></tr>
<tr><td>23</td><td>El botón de «Leer más»</td><td>Trayectoria</td></tr>
<tr><td>24</td><td>Un bot ruso</td><td>Lector más fiel</td></tr>
<tr><td>25</td><td>Vacante</td><td>Se aceptan candidaturas</td></tr>
</tbody>
</table>
<p class="fuente">Fuente: elaboración propia. Muy propia.</p>
<p>La biografía del ganador recuerda que este mismo portal lo incluye todos los años en esta misma lista, dato que a su vez sirve como principal mérito para volver a incluirlo.</p>
""",
    },
    {
        "slug": "once-noticias-el-mismo-dia-firmadas-por-la-misma-persona",
        "seccion": "Emprendimiento",
        "autor": "Iñaki Durumendi",
        "titulo": "Un medio publica once noticias el mismo día firmadas por la misma persona, que niega estar cansada",
        "entradilla": "«Tenemos una redacción muy cohesionada», asegura el redactor, que se ha concedido a sí mismo el premio al empleado del mes por 147ª vez.",
        "cuerpo": """
<p>La redacción de Kebabzia vivió ayer una jornada frenética en la que su plantilla al completo, es decir, él, publicó once noticias, un ranking y una rectificación de la tercera noticia.</p>
<p>«Las reuniones de primera hora son muy ágiles. Propongo los temas, me los apruebo y me pongo plazos que luego incumplo, así que me echo la bronca», detalla el redactor, que mantiene una relación tensa con su jefe.</p>
<p>El conflicto laboral no es nuevo. En octubre, el comité de empresa, compuesto por la misma persona, convocó una huelga que la dirección, compuesta por la misma persona, calificó de «irresponsable». La huelga fracasó porque el esquirol también era él.</p>
<p>Pese a todo, el ambiente es bueno. La cena de Navidad se celebrará en el Döner Abando, mesa para uno, y habrá amigo invisible. «Este año creo que sé quién me ha tocado», adelanta.</p>
<p>Esta noticia, la duodécima del día, también la ha escrito él.</p>
""",
    },
    {
        "slug": "adjudican-un-kebab-al-unico-vecino-que-tenia-hambre",
        "seccion": "Mostrador",
        "autor": "Iñaki Durumendi",
        "titulo": "Escándalo: adjudican un kebab por procedimiento abierto al único vecino que tenía hambre",
        "entradilla": "Kebabzia ha podido saber que a la licitación solo concurrió una persona. El resto del barrio ya había cenado.",
        "cuerpo": """
<p>Un kebab valorado en 6,50 euros fue adjudicado el pasado jueves, a las 23:40, a la única persona que lo pidió. Así se desprende de la documentación a la que ha tenido acceso Kebabzia, consistente en mirar por el escaparate.</p>
<p>El procedimiento fue abierto: la puerta lo estaba. Cualquiera pudo presentarse. Nadie más lo hizo, circunstancia que este medio no considera irregular pero que escribe en una frase aparte, sola, para que parezca que sí.</p>
<p>Solo había un licitador.</p>
<p>Preguntado por este medio, el adjudicatario se limitó a responder «tenía hambre», versión que no hemos podido desmentir. El establecimiento, por su parte, defiende que el pliego de condiciones estaba a la vista de todos, plastificado y con fotos.</p>
<p>No es la única relación del vecino con el local. Kebabzia ha identificado también una ayuda pública: el encargado le regaló una vez un té.</p>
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
        f'<li><a href="{raiz}{a["slug"]}.html">{e(a["titulo"])}</a></li>' for a in reversed(ARTICULOS[-4:])
    )
    rankings = "".join(
        f'<li><a href="{raiz}las-25-personas-mas-influyentes-de-este-portal.html">{e(r)}</a></li>' for r in RANKINGS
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
