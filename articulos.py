"""Segunda tanda de articulos. build.py los intercala tras las piezas principales."""


def _nota(real):
    return (
        f'<p class="nota"><strong>Esto es sátira.</strong> Lo real: {real} Los personajes, sus declaraciones y todo lo demás '
        "son inventados. Ni Gananzia ni sus autores han escrito, dicho o aprobado nada de lo que aparece en Kebabzia.</p>"
    )


def _art(slug, seccion, titulo, entradilla, lugar, texto, real=None):
    return {
        "slug": slug,
        "seccion": seccion,
        "autor": "Iñaki Durumendi",
        "titulo": titulo,
        "entradilla": entradilla,
        "cuerpo": f'\n<p><span class="lugar">{lugar}.</span> {texto}</p>\n' + (_nota(real) if real else ""),
    }


NUEVOS = [
    _art(
        "un-lenguado-gana-a-un-salmon-y-una-revista-pide-el-var",
        "Mostrador",
        "Un lenguado gana a un salmón por 76,01 a 64,82 y una revista económica pide revisar la jugada",
        "El salmón ganó en dos de los tres apartados. El lenguado, plano y sin hacer declaraciones, arrasó en el tercero.",
        "LEMOIZ",
        "Meses después de que un lenguado se impusiera a un salmón por 76,01 puntos a 64,82 en el concurso para ocupar una central nuclear que nunca llegó a funcionar, la revista Gananzia publicó el lunes un análisis en el que se pregunta si ganó el pescado correcto. «En el sector lo vivimos con mucha tensión. Yo estuve despierto hasta las dos», recordó Gorka Lahmacundi, de 47 años, comentarista de licitaciones acuícolas y dueño de un kebab en Mungia, que aún no entiende cómo un pez con los dos ojos en el mismo lado obtuvo más puntos en compatibilidad territorial. «El salmón traía 350 millones, físico y proyección internacional. Pero el lenguado se adaptó mejor al terreno, que es lo que hace un lenguado». Lahmacundi añadió que su establecimiento también se presentó, con un rollo de pollo de 40 kilos, y que fue descartado en primera ronda por no ser pescado. A última hora, el salmón había felicitado al vencedor y estudiaba ofertas de Asturias.",
        "Gananzia publicó el 21 de diciembre de 2026 el artículo «¿Ha acertado Euskadi al elegir el lenguado frente al salmón para Basordas?», del que proceden las puntuaciones y los 350 millones.",
    ),
    _art(
        "asador-calcula-que-su-durum-deberia-costar-18-50",
        "Emprendimiento",
        "Asador divide su jornada entre 277,50 euros la hora y descubre que lleva veinte años regalando los durums",
        "«A precio de asesoría, cada durum sale a 18,50 euros. Y yo pongo la carne», denuncia.",
        "ERANDIO",
        "Tras leer en Gananzia que un asesoramiento público se adjudicó tomando como referencia 277,50 euros por hora, lo que la revista tradujo en 48 horas y 37 minutos de trabajo, el asador Josu Pitagoitia, de 49 años, dividió su propia jornada el jueves y tuvo que sentarse. «Tardo cuatro minutos en hacer un durum. A precio de asesoría son 18,50 euros, y yo encima pongo la carne», explicó Pitagoitia, que ha empezado a entregar cada pedido acompañado de una memoria de tres folios y un cronograma. «Ahora, cuando alguien me pide uno sin cebolla, le digo que eso es un cambio de alcance». Desde entonces, el local ha perdido a todos sus clientes salvo a una administración, que ha pedido seis durums, los ha pagado a noventa días y ha solicitado que en la factura figure como «acompañamiento estratégico». Al cierre de esta edición, Pitagoitia había subcontratado el corte de la lechuga.",
        "Gananzia publicó un artículo que calculaba en 48 horas y 37 minutos un encargo de 13.490 euros, a los 277,50 euros por hora que el expediente fijaba como precio medio máximo de referencia.",
    ),
    _art(
        "nacen-en-bizkaia-dos-decimas-de-startup",
        "Emprendimiento",
        "Nacen en Bizkaia dos décimas de startup y 57 personas acuden a apoyarlas",
        "La criatura, que todavía no tiene producto, ya dispone de tutor, mentor, sala de reuniones y roll-up.",
        "BARAKALDO",
        "Visiblemente emocionados y sin caber en la sala, 57 profesionales del apoyo al emprendimiento dieron la bienvenida el miércoles a las dos décimas de startup que faltaban para que Bizkaia alcanzara su media anual de 45,2. «Es pequeñita, pero está sana. Tiene medio logo y el principio de una idea», declaró la técnica de acompañamiento Nekane Tzatzikiaga, de 39 años, tras explicar que la fracción recién nacida cuenta ya con un tutor, un mentor, un mentor del mentor y una plaza de aparcamiento, y que el jueves empieza un taller de liderazgo. «Aún no sabemos a qué se dedica. Ella tampoco. De momento la hemos presentado a un premio». El fundador, que solo existe de cintura para arriba, agradeció el respaldo recibido y preguntó si alguien de los presentes sabía programar. Se hizo un silencio de 57 personas. Al cierre de esta edición, las dos décimas habían levantado una ronda de cuatro décimas.",
        "un artículo de Gananzia de diciembre de 2024 contaba 57 personas en dos centros de apoyo vizcaínos, según sus memorias de 2022, frente a 45,2 startups tecnológicas creadas al año.",
    ),
    _art(
        "lector-se-hace-socio-para-saber-que-hay-detras",
        "Inquietos",
        "Lector se hace socio de una revista para saber qué hay detrás de un titular y encuentra a otro lector que también había entrado a mirar",
        "Los dos llevan desde el martes detrás de la noticia y han empezado a turnarse para dormir.",
        "SANTURTZI",
        "Decidido a averiguar por fin qué había detrás, el administrativo Koldo Kebabarrena, de 44 años, atravesó el martes el aviso de «solo para socios suscriptores» de una revista económica y encontró, sentado en el suelo, a un señor de Gernika que llevaba allí desde noviembre. «Me dijo que él también había entrado por la pregunta y que más adentro se oía a gente», relató Kebabarrena por teléfono desde detrás del titular, un espacio que describió como amplio, sin ventanas y con una tabla al fondo. «Hemos encontrado una segunda puerta. Pone “Principales claves”. Itxaso, que es la veterana, dice que no la abramos». El grupo, formado ya por nueve personas, ha elegido delegado, ha racionado unas gildas y mantiene la esperanza de llegar al último párrafo antes de Reyes. A última hora, Kebabarrena había dejado de preguntar qué hay detrás y quería saber si alguien le había renovado la suscripción.",
        "algunos artículos de Gananzia, entre ellos uno titulado con la fórmula «¿Qué hay detrás de…?», muestran el aviso «Este contenido es solo para socios suscriptores».",
    ),
    _art(
        "el-8-por-ciento-de-los-titulares-no-sabe-que-ha-pasado",
        "Inquietos",
        "El 8% de los titulares de un periodista no sabe qué ha pasado y se lo pregunta al lector",
        "«Yo abrí la noticia para enterarme y me encontré con que contaban conmigo», lamenta un afectado.",
        "GETXO",
        "Doce de los últimos 150 titulares firmados por José A. del Moral en Gananzia terminan o se detienen en una pregunta, según un recuento realizado por Kebabzia con un dedo, lo que ha llevado a varios lectores a sospechar que se espera algo de ellos. «Vi “¿Quedan minas en Euskadi?” y me quedé blanca. Yo qué sé si quedan. Yo vendo falafel», declaró Begoña Hummusagasti, de 58 años, que pasó dos días llamando a ayuntamientos para poder contestar y entregó el resultado por escrito, en plazo y con índice. «Al día siguiente había otra, de si se iban a atrever a cerrar TikTok. No doy abasto. Tengo un negocio». Un grupo de afectados estudia ahora reclamar las horas trabajadas, mientras que otro, más resignado, se ha repartido los temas por barrios. Al cierre de esta edición, Hummusagasti había respondido «sí» a todas y consideraba el asunto cerrado.",
        "doce de los 150 titulares más recientes del archivo del autor, publicados entre el 27 de octubre y el 22 de diciembre de 2026, incluyen una pregunta. Los dos que se citan son suyos.",
    ),
    _art(
        "sector-del-kebab-exige-explicaciones-por-las-empanadas",
        "Mostrador",
        "El sector del kebab guarda un minuto de silencio tras leer en la prensa económica una noticia sobre empanadas",
        "«Llevamos cuarenta años envolviendo cosas en masa. Llega una con repulgue y le hacen un ranking», protestan.",
        "BILBAO",
        "Con las planchas apagadas y los rollos girando a media asta, unos treinta asadores se concentraron el domingo ante un mostrador de Zabalburu después de que Gananzia dedicara un titular al negocio de las empanadas y a sus más de 200 tiendas. «No tenemos nada contra la empanada. Es un producto cerrado, que no enseña lo que lleva, y eso en economía se valora», reconoció con la voz rota Txomin Salsamendi, de 56 años, portavoz del colectivo, antes de recordar que el durum también es masa con cosas dentro y que nadie le ha preguntado nunca por su expansión internacional. «Nosotros venimos de otro continente. Más internacional que eso no sé qué quieren». Los concentrados leyeron un manifiesto, corearon «con todo, con todo» y se disolvieron pacíficamente al llegar un pedido de ocho menús. A última hora, el sector de la croqueta pedía calma y afirmaba no querer entrar en polémicas.",
        "Gananzia publicó el 13 de diciembre de 2026 una noticia titulada «Malvón, Las Muns y Tío Bigotes lideran el negocio de las empanadas, con más de 200 tiendas y presencia internacional».",
    ),
    _art(
        "vecino-que-usa-firefox-descubre-que-es-el-elegido",
        "Inquietos",
        "Vecino que todavía usa Firefox lee el aviso legal de una revista y descubre que llevaban años esperándole",
        "La página explica que cierta tecnología está «por ahora, sólo disponible en Firefox». Él había mantenido la fe.",
        "BASAURI",
        "Tras haber rechazado durante casi dos décadas las invitaciones de su familia a cambiar de navegador, el jubilado Patxi Rolloetxea, de 71 años, entró el lunes en el aviso legal de Gananzia y leyó que la suscripción por RSS a través del navegador está «por ahora, sólo disponible en Firefox». «Me puse de pie. Dije: Mari Carmen, son ellos», relató Rolloetxea, que desde 2008 guarda en un cajón un cuaderno con contraseñas, un módem y una carta por si este momento llegaba y él ya no estaba. «Mis hijos se reían. Mi yerno usa Chrome. Vamos a ver ahora quién se entera de la actualidad empresarial vasca sin tener que visitar constantemente las webs que le interesan». Según fuentes de la familia, Rolloetxea ha empezado a vestirse para consultar el hilo de noticias. Al cierre de esta edición, había recibido un aviso de actualización y lo estudiaba con desconfianza.",
        "la página de aviso legal de Gananzia, consultada el 22 de diciembre de 2026, explica el RSS con las palabras entrecomilladas.",
    ),
    _art(
        "vecino-lee-29-titulares-con-millones-y-pide-una-ronda",
        "Emprendimiento",
        "Vecino que gana 1.400 euros al mes lee 29 titulares seguidos con la palabra «millones» y pide una ronda",
        "El camarero entendió otra cosa. La operación se cerró en 11,40 euros.",
        "SESTAO",
        "Afectado por la lectura continuada de 29 titulares de Gananzia que contenían la palabra «millones» o «millón», el soldador Iker Zebolaga, de 36 años, entró el viernes en un bar, se apoyó en la barra y pidió una ronda. «Yo buscaba a alguien que aportara capital y también contactos. El camarero me puso cuatro zuritos», explicó Zebolaga, que desde hace una semana habla de su nómina como «ingresos recurrentes» y ha comunicado a su madre que le diluye la participación en el piso. «Al final entraron tres inversores: Joseba, Luisma y uno que estaba en la tragaperras. Valoraron la compañía en otra ronda». La operación, que se cerró en 11,40 euros, contempla una opción de compra sobre unas rabas. Al cierre de esta edición, los socios fundadores no recordaban el pacto de accionistas y uno de ellos se había quedado con el paraguas de todos.",
        "29 de los 150 titulares más recientes de José A. del Moral en Gananzia, consultados el 22 de diciembre de 2026, contienen la palabra «millón» o «millones».",
    ),
    _art(
        "kebabzia-ofrece-a-gananzia-una-fusion-entre-iguales",
        "Rankings",
        "Kebabzia ofrece a Gananzia una fusión entre iguales a cambio de un menú durum con bebida",
        "La oferta valora cada página de archivo en 0,7 céntimos y excluye expresamente las patatas.",
        "BILBAO",
        "En una operación llamada a transformar el sector de las revistas online para emprendedores acabadas en «zia», Kebabzia anunció el martes su intención de fusionarse con Gananzia mediante el pago de un menú durum con bebida, valorado en 8 euros. «Es una fusión entre iguales. Ellos aportan 1.078 páginas de archivo y nosotros la servilleta donde hemos hecho los números», informó el director financiero de Kebabzia, Aratz Baklavarri, de 33 años, que cifra las sinergias en una sola letra de diferencia, dos como mucho. «Mantendremos ambas marcas durante un periodo transitorio y después ya nadie sabrá cuál era cuál, que es donde vemos el valor». El plan industrial prevé conservar las tablas, unificar los signos de interrogación en un único centro logístico de Júndiz y despedir a la persona repetida en caso de encontrarla. A última hora, la oferta no había recibido respuesta, principalmente porque Kebabzia no la ha enviado.",
        "la portada de Gananzia mostraba 1.078 páginas de archivo el 22 de diciembre de 2026. Kebabzia no tiene relación con Gananzia ni le ha hecho oferta alguna.",
    ),
    _art(
        "consultora-recomienda-a-un-kebab-apostar-por-la-verticalidad",
        "Emprendimiento",
        "Consultora cobra 12.000 euros por recomendar a un kebab que apueste por la verticalidad",
        "El informe, de 140 páginas, aconseja también «girar el modelo de negocio sobre su propio eje».",
        "BILBAO",
        "Tras once semanas de entrevistas, dos talleres de cocreación y un paseo por la cocina, una consultora entregó el lunes al dueño de un kebab de Santutxu un plan estratégico de 140 páginas cuya principal recomendación es apostar por la verticalidad. «Les enseñé el asador. Les dije que ya era vertical. Tomaron nota y me lo pusieron como fortaleza», declaró el propietario, Unai Dönerreta, de 45 años, a quien el documento anima también a girar el modelo de negocio sobre su propio eje, a aplicar calor de forma sostenida y a ir sacando valor por capas. «Está todo muy bien traído. Es exactamente lo que hago, pero en inglés». El socio responsable del proyecto defendió la utilidad del trabajo y recordó que el cliente partía de una situación complicada, dado que hasta entonces lo hacía sin saberlo. Al cierre de esta edición, la consultora había propuesto una segunda fase para determinar si la salsa va dentro.",
    ),
    _art(
        "startup-bilbaina-pivota-por-undecima-vez-y-vuelve-a-ser-un-bar",
        "Emprendimiento",
        "Startup bilbaína pivota por undécima vez y vuelve a ser el bar que era",
        "La plataforma de «experiencias líquidas de proximidad» ha comenzado a servir cafés con excelente acogida.",
        "BILBAO",
        "Después de cuatro años, tres rondas y diez cambios de rumbo que la llevaron a ser sucesivamente una aplicación de reservas, un token, un pódcast y una inteligencia artificial que recomendaba pintxos, la startup bilbaína Barrify anunció el miércoles que pivota hacia un modelo consistente en abrir por la mañana y servir café. «Hemos escuchado al usuario. El usuario decía: ponme un cortado», explicó su cofundadora y consejera delegada, Maite Yogurtegi, de 34 años, hija de los anteriores dueños del bar y nieta de los que lo abrieron. «La métrica clave ahora es la caja. Es una pantallita que te dice cuánto dinero ha entrado. En el ecosistema no la conocíamos». La compañía, que ocupa el mismo local, con la misma barra y la misma clientela que en 1974, ha sido seleccionada como caso de éxito de transformación. Al cierre de esta edición, su padre había vuelto a ponerse el delantal y figuraba en la web como «Chief Legacy Officer».",
    ),
    _art(
        "mesa-redonda-reune-a-los-mismos-seis-senores",
        "Inquietos",
        "Mesa redonda sobre la renovación del ecosistema reúne a los mismos seis señores, que se felicitan por la renovación",
        "La novedad de este año es que el tercero se ha sentado en el sitio del quinto.",
        "BILBAO",
        "Bajo el título «Caras nuevas, ideas nuevas», los seis señores que participan en todas las mesas redondas sobre emprendimiento de Bizkaia participaron el jueves en una mesa redonda sobre emprendimiento. «Es importante abrir esto a otra gente», afirmó el primero, según la transcripción, en una intervención muy aplaudida por los otros cinco, que constituían además la mitad del público. La jornada incluyó un turno de preguntas en el que el cuarto preguntó al segundo por algo que ya le había contestado en Donostia, y un café networking durante el cual los seis se intercambiaron unas tarjetas que ya tenían. «Yo solo venía a traer los falafel y me dieron un micrófono», contó Ainhoa Ayranberri, de 29 años, repartidora, que respondió «pues ya veremos» a una cuestión sobre el futuro de la financiación y fue citada como referente el resto de la mañana. A última hora, Ayranberri había sido invitada a la edición del año que viene en calidad de séptimo señor.",
    ),
    _art(
        "jubilado-que-mira-una-obra-reconocido-como-centro-tecnologico",
        "Mostrador",
        "Jubilado que lleva once años mirando una obra es reconocido como centro tecnológico",
        "Cuenta con capacidades avanzadas de observación, una red de cuatro colaboradores y las manos a la espalda.",
        "DURANGO",
        "En reconocimiento a once años de seguimiento ininterrumpido de una zanja, el jubilado Sabin Kebabgorta, de 74 años, recibió el martes la acreditación oficial como centro tecnológico, lo que le permitirá concurrir a proyectos europeos sin moverse de la valla. «Yo ya venía haciendo transferencia de conocimiento. Le decía al de la excavadora que por ahí no», señaló Kebabgorta, cuya memoria de actividades recoge 2.900 jornadas de campo, 41 advertencias y un acierto muy celebrado en 2019 con una tubería. «Ahora me piden indicadores. He puesto que la obra sigue ahí». El nuevo centro dispone de una línea de investigación en hormigón, otra en qué hacían antes en ese solar y un acuerdo de colaboración con un señor de Elorrio especializado en rotondas. Al cierre de esta edición, Kebabgorta había contratado a una consultora para redactar la justificación de una ayuda destinada a pagar a la consultora.",
    ),
    _art(
        "bilbaino-admite-que-algo-de-donostia-no-esta-mal",
        "Salsas",
        "Bilbaíno admite que algo de Donostia no está mal y su cuadrilla activa el protocolo",
        "El afectado, que dijo la frase sin que nadie le preguntara, permanece en observación en un bar de Indautxu.",
        "BILBAO",
        "Aprovechando un silencio entre dos rondas, el bilbaíno Jon Mikel Durumtxaga, de 42 años, comentó el sábado que la Concha «no está mal», lo que obligó a su cuadrilla a activar un protocolo que databa de 1987 y que nunca se había utilizado. «Primero pensamos que hablaba de una mujer. Luego añadió “y se come bien” y ya vimos que era lo otro», relató su amigo Gaizka Shawarmaga, que retiró las llaves del coche al afectado, le puso delante una foto del Guggenheim y le hizo repetir despacio los nombres de las siete calles. «Las dijo todas, pero con una sonrisa que no me gustó». Un especialista consultado por la cuadrilla, que resultó ser el del kebab de abajo, recomienda reposo, ruido y evitar las barandillas blancas durante al menos dos semanas. Al cierre de esta edición, Durumtxaga evolucionaba favorablemente y había asegurado que aquello, comparado con Plentzia, tampoco es para tanto.",
    ),
    _art(
        "cuadrilla-convoca-junta-general-para-decidir-bar",
        "Salsas",
        "Cuadrilla convoca junta general extraordinaria para decidir bar y aplaza la decisión al segundo semestre",
        "La propuesta de «ir al de siempre» no alcanzó la mayoría reforzada que exigen los estatutos.",
        "GALDAKAO",
        "Reunidos en segunda convocatoria a la puerta de un portal, los nueve miembros de una cuadrilla de Galdakao acordaron el viernes, tras una hora y cuarenta minutos de deliberación bajo el sirimiri, aplazar al segundo semestre la decisión sobre a qué bar ir. «Había tres ofertas encima de la mesa y ninguna mesa», resumió el secretario del órgano, Eneko Pitabarri, de 40 años, que levantó acta en el reverso de una quiniela. Según el documento, la propuesta de «ir al de siempre» obtuvo cinco votos a favor, tres en contra y una abstención de Asier, que estaba aparcando. «El problema de fondo es la gobernanza. Desde que Asier se echó novia hay un consejero dominical que no controlamos». La junta aprobó, en cambio, por unanimidad, reprobar la tortilla del Arriaga y encargar una auditoría del bote. A última hora, los nueve se encontraban en el bar de siempre, sin que ningún órgano haya reconocido la autoría de la decisión.",
    ),
    _art(
        "abuelo-deja-consejos-financieros-postumos",
        "Rankings",
        "Abuelo de Portugalete deja unos consejos financieros póstumos que consisten en no prestarle nada a Josetxu",
        "El testamento, de una sola línea, ha batido a todos los fondos de inversión de la familia.",
        "PORTUGALETE",
        "Ante un notario y once familiares, entre ellos Josetxu, se dio lectura el lunes a los consejos financieros póstumos de Anastasio Tahinetxebarria, tornero jubilado, cuya filosofía de inversión, desarrollada a lo largo de 91 años, quedó recogida en la frase «A Josetxu, ni un duro». «Es una estrategia de preservación de capital muy sólida. Defensiva, sencilla de ejecutar y con un único activo a evitar», analizó su nieta Garazi Tahinetxebarria, de 37 años, asesora financiera, que tras contrastar el consejo con la evolución de las cuentas familiares desde 1996 ha comprobado que supera en rentabilidad a todos los productos que ella comercializa. «Yo recomendaba diversificar. Mi abuelo diversificaba: ni a Josetxu, ni al amigo de Josetxu». El interesado, presente en la sala, calificó el documento de «visión cortoplacista» y aprovechó para presentar una oportunidad en un lavadero de coches. Al cierre de esta edición, había captado 3.000 euros de una tía.",
    ),
    _art(
        "nota-de-prensa-atraviesa-tres-periodicos-sin-sufrir-danos",
        "Mostrador",
        "Una nota de prensa atraviesa tres periódicos sin sufrir ningún daño",
        "Fue recogida ilesa al otro lado, con todos los adjetivos en su sitio y la errata original del segundo párrafo.",
        "ZAMUDIO",
        "Los servicios de comunicación de una empresa vizcaína confirmaron con alivio el miércoles que la nota de prensa que habían perdido de vista a las 9:05 apareció publicada en tres medios distintos sin haber sufrido un solo rasguño. «Temíamos que alguien la leyera. A esas horas ya hay gente en las redacciones», reconoció la responsable de prensa, Leire Falafeleta, de 35 años, que siguió la trayectoria del texto minuto a minuto y contuvo la respiración cuando un redactor abrió el archivo, seleccionó todo y lo dejó marchar. «Llegó entera. “Líder”, “pionera”, “apuesta decidida”, hasta el “lorem ipsum” del pie de foto». La nota, que descansa ya en la web corporativa junto a los tres recortes que demuestran su repercusión, será condecorada por la empresa y enviada de nuevo en enero con otra fecha. A última hora, un cuarto medio la había titulado con una pregunta, y los médicos no descartan secuelas.",
    ),
]
