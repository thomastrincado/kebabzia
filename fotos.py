"""Fotos generadas de los artículos: slug -> (pie, escena, sale_gente).

build.py usa los pies. `python3 fotos.py [slug...]` genera con fal.run las que falten en static/
(o rehace las indicadas). La foto de la pieza principal no se genera aquí: es hero-asador-doner.jpg.
"""
import concurrent.futures
import io
import json
import os
import pathlib
import sys
import urllib.request

STATIC = pathlib.Path(__file__).parent / "static"
ESTILO = (
    " Deadpan editorial news photograph for a satirical newspaper, played completely straight, realistic, natural light, "
    "35mm documentary look, main subject centred with some headroom. Invented, anonymous people who resemble no real or famous person. "
    "No logos, no brand names, no captions, no watermark, no legible text."
)

FOTOS = {
    "diccionario-gananzia-castellano": ("Ejemplar de consulta de la Real Academia de Kebabzia, con marcapáginas de lechuga.", "A very thick old leather-bound dictionary lying open on the stainless steel counter of a kebab shop, a lettuce leaf used as a bookmark, a magnifying glass and a sauce bottle beside it, a doner spit glowing out of focus behind.", False),
    "un-lenguado-gana-a-un-salmon-y-una-revista-pide-el-var": ("El lenguado, en lo más alto del podio, declinó hacer declaraciones.", "A small three-step winners podium on a wet fish market counter: a flat brown sole fish lies on the highest first-place step with a gold medal ribbon, a shiny whole salmon lies on the lower second-place step with a silver medal. Crushed ice, empty Basque fishing harbour behind.", False),
    "asador-calcula-que-su-durum-deberia-costar-18-50": ("Josu Pitagoitia, personaje ficticio, en el momento de tener que sentarse.", "A stocky 49 year old Basque kebab cook with grey beard and black apron, sitting stunned on an upturned crate behind his kebab shop counter, holding a pocket calculator in one hand and a wrapped durum in the other, staring at the calculator.", True),
    "nacen-en-bizkaia-dos-decimas-de-startup": ("Las dos décimas de startup descansan rodeadas de profesionales del apoyo. Personajes ficticios.", "A hospital maternity room: inside a transparent newborn cot lies a tiny half-built laptop wrapped in a white baby blanket. Around it a tightly packed crowd of a dozen business professionals in blazers with blank lanyards lean in smiling tenderly, some wiping tears.", True),
    "lector-se-hace-socio-para-saber-que-hay-detras": ("Koldo Kebabarrena, personaje ficticio, y el señor de Gernika hacen turnos detrás de la noticia.", "Two ordinary men in their forties and sixties camping on the floor of a dark empty windowless corridor behind a heavy red velvet curtain, one asleep under a coat, the other awake with a flashlight, a thermos and a half-eaten sandwich, looking patiently into the darkness.", True),
    "el-8-por-ciento-de-los-titulares-no-sabe-que-ha-pasado": ("Begoña Hummusagasti, personaje ficticio, vende falafel y no sabe si quedan minas.", "A 58 year old woman falafel vendor with short hair and an apron behind her small food stall, bewildered, holding an old telephone receiver to her ear with one hand and a smartphone in the other, a tray of falafel in front of her, notes scattered around.", True),
    "sector-del-kebab-exige-explicaciones-por-las-empanadas": ("Asadores ficticios guardan un minuto de silencio ante el escaparate.", "A solemn group of about ten kebab shop cooks in black aprons standing in a row with heads bowed and hands clasped in silent mourning on a grey rainy Bilbao street, in front of a bakery window; on a small velvet cushion before them sits a single golden baked empanada.", True),
    "vecino-que-usa-firefox-descubre-que-es-el-elegido": ("Patxi Rolloetxea, personaje ficticio, se pone de pie ante el aviso legal.", "A 71 year old Basque retiree in a cardigan standing up in awe in his modest living room, bathed in a heavenly beam of golden light coming from an old beige desktop computer, one hand on his chest, an old notebook clutched in the other; his wife knitting on the sofa, unimpressed.", True),
    "vecino-lee-29-titulares-con-millones-y-pide-una-ronda": ("Iker Zebolaga, personaje ficticio, cierra la operación. Cuatro zuritos.", "A 36 year old welder in dusty blue work overalls leaning on the bar of a traditional Basque bar with the serious pose of an investor closing a deal, extending his hand for a handshake; the deadpan barman has just placed four small glasses of beer in front of him.", True),
    "kebabzia-ofrece-a-gananzia-una-fusion-entre-iguales": ("La oferta, sobre la mesa. Las patatas quedan excluidas. Imagen de archivo inventada.", "A long polished corporate boardroom table set for a merger signing: leather folders and two fountain pens, and in the exact centre on a silver tray a foil-wrapped durum kebab and a plain can of soda, with a paper napkin covered in handwritten sums. Empty executive chairs, skyline window.", False),
    "consultora-recomienda-a-un-kebab-apostar-por-la-verticalidad": ("Consultores ficticios constatan la verticalidad del asador.", "Three young management consultants in navy suits standing very seriously inside a small kebab shop, one measuring a vertical doner spit with a spirit level, another writing on a clipboard, a third pointing upward; the 45 year old owner in an apron watches with folded arms.", True),
    "startup-bilbaina-pivota-por-undecima-vez-y-vuelve-a-ser-un-bar": ("Maite Yogurtegi, personaje ficticio y cofundadora de Barrify, presenta el cortado a los inversores.", "A 34 year old woman startup founder with a headset microphone, black turtleneck and white sneakers presenting a small cup of coffee held aloft like a revolutionary product launch, behind the counter of a humble old-fashioned Spanish neighbourhood bar; two elderly regulars on stools ignore him and read the paper.", True),
    "mesa-redonda-reune-a-los-mismos-seis-senores": ("Los seis señores ficticios de siempre, durante la renovación.", "Conference panel stage: exactly six nearly identical grey-haired men in their sixties in navy blazers and glasses seated in a row at a long table with microphones, all turned to applaud each other, blank screen behind; almost empty auditorium seats in the foreground.", True),
    "jubilado-que-mira-una-obra-reconocido-como-centro-tecnologico": ("Sabin Kebabgorta, personaje ficticio, en sus instalaciones.", "A 74 year old Basque retiree with a beret and hands clasped behind his back watching a street construction trench over a metal fence, a white lab coat over his cardigan and a ceremonial rosette pinned to it; three other retirees in lab coats stand beside him observing an excavator.", True),
    "bilbaino-admite-que-algo-de-donostia-no-esta-mal": ("Jon Mikel Durumtxaga, personaje ficticio, en observación en un bar de Indautxu.", "A 42 year old man sitting at a table of a Bilbao bar wrapped in a silver emergency thermal blanket, looking lost and ashamed, while his worried friends of the same age stand around him, one taking his pulse, another holding a small glass of red wine to his lips.", True),
    "cuadrilla-convoca-junta-general-para-decidir-bar": ("Los nueve miembros de la cuadrilla, todos ficticios, reunidos en segunda convocatoria.", "Nine friends around forty in raincoats huddled under a doorway in light drizzle on a Basque town street at night, most raising their hands to vote with great formality, one taking minutes on a scrap of paper; several lit bars are visible right behind them across the street.", True),
    "abuelo-deja-consejos-financieros-postumos": ("Lectura de la estrategia de inversión. Josetxu, al fondo a la derecha. Personajes ficticios.", "A notary's office with dark wood: an elderly notary reads a single small sheet of paper aloud, and a dozen seated family members in mourning clothes have all turned their heads to stare at one embarrassed man in his forties with a loud shirt sitting alone at the right.", True),
    "nota-de-prensa-atraviesa-tres-periodicos-sin-sufrir-danos": ("La nota, a su llegada, sana y salva. Personajes ficticios.", "A single sheet of white paper wrapped in a foil emergency blanket lying on an ambulance stretcher in a Spanish newspaper office with bare walls and no signs, two paramedics in plain unmarked yellow and navy uniforms checking it carefully and giving a thumbs up, a relieved 35 year old press officer woman in a blazer with her hand on her heart.", True),
    "esta-el-emprendedor-cambiando-de-salsa": ("Baldomero Lasagabaster, personaje ficticio, visto junto a la picante.", "Paparazzi style photo through a kebab shop window: a well-dressed 50 year old businessman frozen in guilty hesitation, his hand hovering between a plain white squeeze bottle of white sauce and a plain red squeeze bottle of hot sauce, glancing sideways nervously; cook at the spit behind.", True),
    "sumando-cosas-legales-sale-una-cifra-que-suena-ilegal": ("Momento del hallazgo del TOTAL. Personaje ficticio.", "A dishevelled middle-aged newspaper editor with loosened tie, seen from behind and to the side, at a desk at night buried under metres of curling adding machine paper tape and small receipts, raising both arms in triumph before an old printing calculator; a half-eaten kebab next to it.", True),
    "el-futuro-cunado-del-primo-de-un-concejal-tiene-trabajo": ("Unai Zabala, personaje ficticio, sorprendido trabajando.", "Long-lens surveillance style photo through office blinds and plant leaves: a perfectly ordinary 34 year old office clerk in a jumper typing at his desk with a mug, doing completely normal work, grainy, slightly voyeuristic framing.", True),
    "signos-de-interrogacion-evitan-afirmar-algo": ("Los dos signos, al término de su jornada.", "Two large human-sized black question mark sculptures, one upside down Spanish opening question mark and one normal closing question mark, sitting side by side on stools at a Spanish bar counter, each with a small glass of beer in front, seen from behind, tired after-work mood.", False),
    "periodista-descubre-que-un-hombre-ha-cambiado-de-opinion": ("El periodista ficticio Íñigo Arteta, a velocidad normal.", "Investigative journalist in a trench coat and fedora seen from behind at night in a dark room, staring at a laptop showing a blurry talking man video, wall covered with a cork board where a lot of red string connects just two identical photos of the same blurry anonymous man.", True),
    "director-revalida-primer-puesto-en-el-ranking-de-su-portal": ("Iñaki Durumendi, personaje ficticio, recibe el premio de manos de Iñaki Durumendi.", "Award ceremony on a small modest stage: a man in a dark suit and Basque beret, whose face is completely covered by a dangling strip of calculator paper tape, hands a gold trophy to an identical twin of himself with the same suit, beret and paper tape covering the face, shaking hands.", True),
    "redaccion-de-un-solo-hombre-convoca-huelga-contra-si-misma": ("El comité de empresa, personaje ficticio, minutos antes de reventar el paro.", "A lone 54 year old man in shirt sleeves picketing in front of the door of a tiny office, holding a blank protest placard and a megaphone, angrily shouting at his own reflection in the glass door; a burning oil drum on the pavement, empty street.", True),
    "adjudican-un-kebab-al-unico-vecino-que-tenia-hambre": ("Acto de adjudicación, a las 23:40. Personajes ficticios.", "Late night kebab shop: the cook in an apron solemnly hands a wrapped kebab across the counter to the only customer, a sleepy man in a dressing gown and slippers, both shaking hands and posing toward the camera as in an official contract signing ceremony, a tiny ribbon on the kebab.", True),
    "lector-termina-articulo-sin-averiguar-que-ha-pasado": ("Koldo Aranburu, personaje ficticio, tras las dos tablas.", "A 38 year old man sitting on a bench by the Portugalete riverside with the hanging transporter bridge in the misty background, looking up from his phone with a completely blank lost expression, as if he forgot why he came, a cold coffee beside him, pigeons around.", True),
    "kebabzia-en-cifras": ("Sede del departamento de estadística de Kebabzia.", "A vertical doner kebab spit in a kebab shop that instead of meat is entirely wrapped in thick layers of white adding machine paper tape, slices of paper being curled onto the metal tray beneath, an old printing calculator and an abacus on the counter, orange heater glow.", False),
}


def archivo(slug):
    return f"foto-{slug}.jpg"


def generar(slug):
    from PIL import Image

    datos = json.dumps({"prompt": FOTOS[slug][1] + ESTILO, "aspect_ratio": "5:4", "resolution": "1K", "num_images": 1, "output_format": "png"}).encode()
    pet = urllib.request.Request(
        "https://fal.run/fal-ai/nano-banana-2",
        data=datos,
        headers={"content-type": "application/json", "authorization": "Key " + os.environ.get("FAL_KEY", "proxy")},
    )
    url = json.load(urllib.request.urlopen(pet, timeout=240))["images"][0]["url"]
    crudo = url.split(",", 1)[1] if url.startswith("data:") else None
    if crudo:
        import base64
        bruto = base64.b64decode(crudo)
    else:
        bruto = urllib.request.urlopen(url, timeout=120).read()
    im = Image.open(io.BytesIO(bruto)).convert("RGB")
    an, al = im.size
    if an * 4 > al * 5:
        x = (an - al * 5 // 4) // 2
        im = im.crop((x, 0, x + al * 5 // 4, al))
    else:
        y = (al - an * 4 // 5) // 2
        im = im.crop((0, y, an, y + an * 4 // 5))
    an, al = im.size
    m = an // 60  # quita el filo oscuro que a veces deja el modelo
    im = im.crop((m, m * 4 // 5, an - m, al - m * 4 // 5))
    im.resize((1200, 960), Image.LANCZOS).save(STATIC / archivo(slug), quality=76, optimize=True, progressive=True)


if __name__ == "__main__":
    pedidos = sys.argv[1:] or [s for s in FOTOS if not (STATIC / archivo(s)).exists()]
    with concurrent.futures.ThreadPoolExecutor(4) as ex:
        tareas = {ex.submit(generar, s): s for s in pedidos}
        for t in concurrent.futures.as_completed(tareas):
            err = t.exception()
            cuerpo = err.read()[:300] if hasattr(err, "read") else ""
            print("ERROR" if err else "ok", tareas[t], err or "", cuerpo)
