# -*- coding: utf-8 -*-
"""Datos del apartado «Explica» (cesarrevilla.com/explica).

Regla editorial: una explicación solo se publica si cada afirmación sale de una fuente de EXP_SRC.
Para agregar una explicación: (1) sumar la fuente en EXP_SRC, (2) agregar un dict en EXPLICA,
(3) asignarla a un tema en EXP_TEMAS, (4) correr  python3 build.py && python3 audit.py.
Las explicaciones de coyuntura (hechos del día) van en COYUNTURA con la misma estructura.
"""

EXP_SRC = {
    "dip1203correo": ("Diario Correo (3 de diciembre de 2026): En vivo, el Pleno de la Cámara de Diputados sesiona este jueves",
                    "https://diariocorreo.pe/politica/en-vivo-congreso-pleno-de-la-camara-de-diputados-sesiona-este-jueves-reinfo-ley-mape-mineria-ilegal-noticia/"),
    "dip1203agenda": ("Congreso de la República (agenda): Sesión del Pleno de la Cámara de Diputados, jueves 3 de diciembre de 2026",
                    "https://comunicaciones.congreso.gob.pe/agenda/sesion-del-pleno-331/"),
    "dip1203andini": ("Andina (3 de diciembre de 2026): Congreso: Cámara de Diputados inicia nuevo pleno para ver amplia agenda de temas",
                    "https://andina.pe/agencia/noticia-congreso-camara-diputados-inicia-nuevo-pleno-para-ver-amplia-agenda-temas-1102430.aspx"),
    "dip1203incen": ("Congreso de la República (3 de diciembre de 2026): Aprueban dictamen para fortalecer la prevención y gestión integral de los incendios forestales",
                    "https://comunicaciones.congreso.gob.pe/noticias/aprueban-dictamen-para-fortalecer-la-prevencion-y-gestion-integral-de-los-incendios-forestales/"),
    "dip1203andinc": ("Andina (3 de diciembre de 2026): Pleno de Diputados aprueba propuesta para fortalecer prevención de incendios forestales",
                    "https://andina.pe/agencia/noticia-pleno-diputados-aprueba-propuesta-para-fortalecer-prevencion-incendios-forestales-1102450.aspx"),
    "dip1203transp": ("Congreso de la República (3 de diciembre de 2026): Aprueban dictamen que castiga hasta con cadena perpetua las extorsiones al transporte público",
                    "https://comunicaciones.congreso.gob.pe/noticias/aprueban-dictamen-que-castiga-hasta-con-cadena-perpetua-las-extorsiones-al-transporte-publico/"),
    "dip1203pnp": ("Congreso de la República (3 de diciembre de 2026): Aprueban dictamen que agiliza colaboración de gobiernos regionales y locales con la PNP",
                    "https://comunicaciones.congreso.gob.pe/noticias/aprueban-dictamen-que-agiliza-colaboracion-de-gobiernos-regionales-y-locales-con-la-pnp/"),
    "dip1203desas": ("Congreso de la República (3 de diciembre de 2026): Aprueban por unanimidad medidas para fortalecer la prevención de desastres en los gobiernos regionales y locales",
                    "https://comunicaciones.congreso.gob.pe/noticias/aprueban-por-unanimidad-medidas-para-fortalecer-la-prevencion-de-desastres-en-los-gobiernos-regionales-y-locales/"),
    "dip1203chuqui": ("Congreso de la República (3 de diciembre de 2026): Reconocen el 26 de julio de 1560 como fecha de fundación histórica de Santa Ana de Chuquibamba",
                    "https://comunicaciones.congreso.gob.pe/noticias/reconocen-el-26-de-julio-de-1560-como-fecha-de-fundacion-historica-de-santa-ana-de-chuquibamba/"),
    "dip1203ficha": ("Congreso de la República (3 de diciembre de 2026): Crean ficha pública acumulativa para cada contrato del Estado a fin de fortalecer la transparencia",
                    "https://comunicaciones.congreso.gob.pe/noticias/crean-ficha-publica-acumulativa-para-cada-contrato-del-estado-a-fin-de-fortalecer-la-transparencia/"),
    "dip1203alim": ("Congreso de la República (3 de diciembre de 2026): Aprueban dictamen para agilizar el cobro de pensiones de alimentos acordadas en conciliación",
                    "https://comunicaciones.congreso.gob.pe/noticias/aprueban-dictamen-para-agilizar-el-cobro-de-pensiones-de-alimentos-acordadas-en-conciliacion/"),
    "dip1203m1246": ("Congreso de la República (3 de diciembre de 2026): Pleno de Diputados dio cuenta de la moción 1246 que propone interpelar al ministro Guillermo Shinno",
                    "https://comunicaciones.congreso.gob.pe/noticias/pleno-de-diputados-dio-cuenta-de-la-mocion-1246-que-propone-interpelar-al-ministro-guillermo-shinno/"),
    "dip1203m1070": ("Congreso de la República (3 de diciembre de 2026): Pleno aprueba admisión de la moción que propone interpelar a ministro de Energía y Minas",
                    "https://comunicaciones.congreso.gob.pe/noticias/pleno-aprueba-admision-de-la-mocion-que-propone-interpelar-a-ministro-de-energia-y-minas/"),
    "dip1203mater": ("Congreso de la República (3 de diciembre de 2026): Aprueban sancionar con penas de cárcel la producción o posesión de material destinado a la extorsión",
                    "https://comunicaciones.congreso.gob.pe/noticias/aprueban-sancionar-con-penas-de-carcel-la-produccion-o-posesion-de-material-destinado-a-la-extorsion/"),
    "dip1203centros": ("Congreso de la República (3 de diciembre de 2026): Dictamen que fortalece desarrollo de las municipalidades de centros poblados queda en cuarto intermedio",
                    "https://comunicaciones.congreso.gob.pe/noticias/dictamen-que-fortalece-desarrollo-de-las-municipalidades-de-centros-poblados-queda-en-cuarto-intermedio/"),
    "dip1203fmi": ("Congreso de la República (3 de diciembre de 2026): Autorizan aumento de la cuota del Perú en el Fondo Monetario Internacional",
                    "https://comunicaciones.congreso.gob.pe/noticias/autorizan-aumento-de-la-cuota-del-peru-en-el-fondo-monetario-internacional/"),
    "dip1203sobor": ("Congreso de la República (3 de diciembre de 2026): Aprueban dictamen que exige sistemas antisoborno e integridad en empresas de agua y saneamiento",
                    "https://comunicaciones.congreso.gob.pe/noticias/aprueban-dictamen-que-exige-sistemas-antisoborno-e-integridad-en-empresas-de-agua-y-saneamiento/"),
    "dip1203placa": ("Congreso de la República (3 de diciembre de 2026): Aprueban dictamen que sanciona falsificación de la placa única nacional de rodaje",
                    "https://comunicaciones.congreso.gob.pe/noticias/aprueban-dictamen-que-sanciona-falsificacion-de-la-placa-unica-nacional-de-rodaje/"),
    "dip1203censura": ("Congreso de la República (3 de diciembre de 2026): Debate de moción de censura contra canciller Espá será el miércoles 9",
                    "https://comunicaciones.congreso.gob.pe/noticias/debate-de-mocion-de-censura-contra-canciller-espa-sera-el-miercoles-9/"),
    "dip1201agenda": ("Congreso de la República (agenda): Sesión del Pleno de la Cámara de Diputados, martes 1 de diciembre de 2026",
                    "https://comunicaciones.congreso.gob.pe/agenda/sesion-del-pleno-329/"),
    "dip1201canc": ("Congreso de la República (1 de diciembre de 2026): Canciller informa sobre el Escudo de las Américas y las contrataciones para la visita del papa León XIV",
                    "https://comunicaciones.congreso.gob.pe/noticias/canciller-informa-sobre-el-escudo-de-las-americas-y-las-contrataciones-para-la-visita-del-papa-leon-xiv/"),
    "dip1201ctrl": ("Congreso de la República (1 de diciembre de 2026): Diputados de diversas bancadas expusieron posturas sobre política exterior y organización de visita del papa León XIV",
                    "https://comunicaciones.congreso.gob.pe/noticias/diputados-de-diversas-bancadas-expusieron-posturas-sobre-politica-exterior-y-organizacion-de-visita-del-papa-leon-xiv/"),
    "dip1201ley": ("Congreso de la República (1 de diciembre de 2026): Pleno debatió dictamen que deroga Ley 32130 y aprobó su retorno a comisión para mayor estudio",
                    "https://comunicaciones.congreso.gob.pe/noticias/pleno-debatio-dictamen-que-deroga-ley-32130-y-aprobo-su-retorno-a-comision-para-mayor-estudio/"),
    "dip1201shinno": ("Congreso de la República (1 de diciembre de 2026): Pleno de Diputados dio cuenta de moción de interpelación contra ministro Guillermo Shinno",
                    "https://comunicaciones.congreso.gob.pe/noticias/pleno-de-diputados-dio-cuenta-de-mocion-de-interpelacion-contra-ministro-guillermo-shinno/"),
    "dip1201agd": ("Congreso de la República (1 de diciembre de 2026): Diversos dictámenes ingresan a la agenda del Pleno de la Cámara de Diputados",
                    "https://comunicaciones.congreso.gob.pe/noticias/diversos-dictamenes-ingresan-a-la-agenda-del-pleno-de-la-camara-de-diputados/"),
    "dip1201salud": ("Congreso de la República (1 de diciembre de 2026): Aprueban dictamen que impide condicionar la atención de emergencia a pagos o documentos (Comisión de Salud de Diputados)",
                    "https://comunicaciones.congreso.gob.pe/noticias/aprueban-dictamen-que-impide-condicionar-la-atencion-de-emergencia-a-pagos-o-documentos"),
    "elcom1201": ("El Comercio (1 de diciembre de 2026): Presidente de la Cámara de Diputados anuncia sesiones plenarias para el 4, 9, 10 y 11 de diciembre",
                    "https://elcomercio.pe/politica/congreso/presidente-de-la-camara-de-diputados-anuncia-sesiones-plenarias-para-el-4-9-10-y-11-de-diciembre-oscar-reto-ultimas-noticia/"),
    "sen1202igv": ("Congreso de la República (2 de diciembre de 2026): Editoriales de libros accederán al reintegro del IGV por tres años",
                    "https://comunicaciones.congreso.gob.pe/noticias/editoriales-de-libros-accederan-al-reintegro-del-igv-por-tres-anos/"),
    "sen1202andina": ("Andina (2 de diciembre de 2026): Senado: Editoriales de libros accederán al reintegro del IGV por tres años",
                    "https://andina.pe/agencia/noticia-senado-editoriales-libros-accederan-al-reintegro-del-igv-tres-anos-1102289.aspx"),
    "sen1201prev": ("Congreso de la República (1 de diciembre de 2026): Pleno del Senado verá este miércoles el dictamen sobre reintegro de IGV a editoriales de libros",
                    "https://comunicaciones.congreso.gob.pe/noticias/pleno-del-senado-vera-este-miercoles-el-dictamen-sobre-reintegro-de-igv-a-editoriales-de-libros/"),
    "sen1126igvcom": ("Congreso de la República (26 de noviembre de 2026): Aprueban restituir por tres años el reintegro del IGV a las editoriales de libros (Comisión de Economía del Senado)",
                    "https://comunicaciones.congreso.gob.pe/noticias/aprueban-restituir-por-tres-anos-el-reintegro-del-igv-a-las-editoriales-de-libros/"),
    "agsen1202": ("Congreso de la República (agenda): Sesión del Pleno del Senado, miércoles 2 de diciembre de 2026",
                    "https://comunicaciones.congreso.gob.pe/agenda/sesion-del-pleno-330/"),
    "dip1126dengue": ("Congreso de la República (26 de noviembre de 2026): Pleno de Diputados guardó un minuto de silencio por víctimas del dengue en el país",
                    "https://comunicaciones.congreso.gob.pe/noticias/pleno-de-diputados-guardo-un-minuto-de-silencio-por-victimas-del-dengue-en-el-pais/"),
    "dip1126canc": ("Congreso de la República (26 de noviembre de 2026): Pleno de la Cámara de Diputados acordó invitar al canciller Carlos Espá",
                    "https://comunicaciones.congreso.gob.pe/noticias/pleno-de-la-camara-de-diputados-acordo-invitar-al-canciller-carlos-espa/"),
    "dip1126metal": ("Congreso de la República (26 de noviembre de 2026): Aprueban articular vigilancia en salud por contaminación con metales pesados",
                    "https://comunicaciones.congreso.gob.pe/noticias/aprueban-articular-vigilancia-en-salud-por-contaminacion-con-metales-pesados/"),
    "dip1126talento": ("Congreso de la República (26 de noviembre de 2026): Aprueban dictamen para evitar la fuga de talento joven formado en programas especializados del Estado",
                    "https://comunicaciones.congreso.gob.pe/noticias/aprueban-dictamen-para-evitar-la-fuga-de-talento-joven-formado-en-programas-especializados-del-estado/"),
    "dip1126distrito": ("Congreso de la República (26 de noviembre de 2026): Aprueban crear el distrito de Tuyankuwas, en la frontera de Amazonas con Ecuador",
                    "https://comunicaciones.congreso.gob.pe/noticias/aprueban-crear-el-distrito-de-tuyankuwas-en-la-frontera-de-amazonas-con-ecuador/"),
    "dip1126armas": ("Congreso de la República (26 de noviembre de 2026): Aprueban dictamen que promueve la entrega voluntaria de armas de fuego ilegales o irregulares",
                    "https://comunicaciones.congreso.gob.pe/noticias/aprueban-dictamen-que-promueve-la-entrega-voluntaria-de-armas-de-fuego-ilegales-o-irregulares/"),
    "congagenda1126": ("Congreso de la República: agenda del 26 de noviembre de 2026 (sesión del Pleno de la Cámara de Diputados, 11:00 a. m.)",
                    "https://comunicaciones.congreso.gob.pe/agenda/"),
    "agsen1127": ("Congreso de la República: agenda «Sesión del Pleno» del Senado, viernes 27 de noviembre de 2026, 10:00 h", "https://comunicaciones.congreso.gob.pe/agenda/sesion-del-pleno-328/"),
    "sen1127pataz": ("Congreso de la República (27 de noviembre de 2026): Senado autoriza al Ejecutivo prórroga del estado de emergencia en Pataz y en provincias fronterizas de Loreto", "https://comunicaciones.congreso.gob.pe/noticias/senado-autoriza-al-ejecutivo-prorroga-del-estado-de-emergencia-en-pataz-y-en-provincias-fronterizas-de-loreto/"),
    "sen1125viaje": ("Congreso de la República (25 de noviembre de 2026): Pleno del Senado verá este viernes 27 solicitud de viaje presidencial a Barranquilla, Colombia", "https://comunicaciones.congreso.gob.pe/noticias/pleno-del-senado-vera-este-viernes-27-solicitud-de-viaje-presidencial-a-barranquilla-colombia/"),
    "sen1127artistas": ("Congreso de la República (27 de noviembre de 2026): Pleno del Senado deroga ley de creación del Colegio Profesional de Artistas del Perú", "https://comunicaciones.congreso.gob.pe/noticias/pleno-del-senado-deroga-ley-de-creacion-del-colegio-profesional-de-artistas-del-peru/"),
    "sen1127renta": ("Congreso de la República (27 de noviembre de 2026): Pleno del Senado prorroga vigencia de exoneraciones contenidas en artículo 19 de Ley del Impuesto a la Renta", "https://comunicaciones.congreso.gob.pe/noticias/pleno-del-senado-prorroga-vigencia-de-exoneraciones-contenidas-en-articulo-19-de-ley-del-impuesto-a-la-renta/"),
    "sen1127donac": ("Congreso de la República (27 de noviembre de 2026): Senado aprueba dictamen para que donaciones ante emergencias se apliquen también por peligro inminente", "https://comunicaciones.congreso.gob.pe/noticias/senado-aprueba-dictamen-para-que-donaciones-ante-emergencias-se-apliquen-tambien-por-peligro-inminente/"),
    "infobae1119": ("Infobae (19 de noviembre de 2026): Senamhi advierte nuevas lluvias y posible crecida del río Piura; aviso rojo del COEN (boletín 322-2026)", "https://www.infobae.com/peru/2026/11/19/lluvias-persisten-en-piura-y-tumbes-senamhi-advierte-nuevas-precipitaciones-y-posible-crecida-del-rio-piura-durante-los-proximos-dias/"),
    "norte1103": ("Norte Sostenible (3 de noviembre de 2026): 65 distritos de Piura declarados en emergencia por lluvias (DS 149-2026-PCM)", "https://nortesostenible.com/65-distritos-piura-declarados-emergencia-lluvias-fenomeno-nino/"),
    "andina0312": ("Andina (12 de marzo de 2026): peligros de las lluvias intensas y precauciones recomendadas por Indeci", "https://andina.pe/agencia/noticia-que-peligros-ocasionan-las-lluvias-intensas-y-precauciones-debe-tomar-poblacion-1064613.aspx"),
    "infobae0626": ("Infobae (26 de junio de 2026): números de emergencia en Perú (105, 116, 106, 100, 911)", "https://www.infobae.com/peru/2026/06/26/numeros-de-emergencia-en-peru-cuando-llamar-a-la-policia-bomberos-samu-linea-100-y-911/"),
    "senamhi": ("Senamhi: pronósticos y avisos meteorológicos (sitio oficial)", "https://www.senamhi.gob.pe/"),
    "indeci": ("Indeci: portal oficial (alertas, boletines y recomendaciones)", "https://portal.indeci.gob.pe/"),
    "andina1120": ("Andina (20 de noviembre de 2026): Congreso aprueba la Ley de Presupuesto Público para el Año Fiscal 2027", "https://andina.pe/agencia/noticia-congreso-aprueba-ley-presupuesto-publico-para-ano-fiscal-2027-1100905.aspx"),
    "congre1120": ("Congreso de la República (20 de noviembre de 2026): el Pleno aprueba la Ley de Presupuesto del Sector Público para el Año Fiscal 2027", "https://comunicaciones.congreso.gob.pe/noticias/pleno-del-congreso-aprueba-la-ley-de-presupuesto-del-sector-publico-para-el-ano-fiscal-2027/"),
    "rpp1117": ("RPP (17 de noviembre de 2026): las 12 medidas añadidas frente al proyecto del Ejecutivo", "https://rpp.pe/economia/economia/pleno-del-congreso-inicia-debate-del-presupuesto-publico-2027-estos-son-los-12-nuevos-cambios-frente-al-proyecto-del-ejecutivo-noticia-1718239"),
    "mefproy": ("MEF: Proyecto de Presupuesto Año 2027 (página oficial, con anexos del proyecto)", "https://www.mef.gob.pe/es/presupuesto-del-sector-publico/proyecto-de-presupuesto"),
    "fbreel1124": ("Facebook de César Revilla: video del 24/11/2026 (4:50 a. m.)", "https://www.facebook.com/reel/28557465393932507"),
    "infobae1103": ("Infobae (3 de noviembre de 2026): declaran emergencia por 60 días ante el riesgo de lluvias intensas por El Niño (DS 149-2026-PCM)", "https://www.infobae.com/peru/2026/11/03/peru-en-alerta-por-el-nino-declaran-emergencia-por-60-dias-ante-el-riesgo-de-lluvias-intensas-en-25-regiones/"),
    "andinabicam": ("Agencia Andina: «Vuelve el Congreso Bicameral» (2026)",
                    "https://portal.andina.pe/edpespeciales/2026/vuelve_el_congreso_bicameral/index.html"),
    "larep1117": ("La República (17 de noviembre de 2025)",
                  "https://larepublica.pe/politica/2025/11/17/con-el-nuevo-congreso-bicameral-no-sera-facil-la-vacancia-presidencialhnews-1592208"),
    "folletoproy": ("Congreso de la República: folleto «Proyecto de ley»",
                    "https://www.congreso.gob.pe/Docs/sites/eventos/proyecto_ley/Folleto_proyecto_Ley.pdf"),
    "andinaemerg": ("Agencia Andina (19 de septiembre de 2023)",
                    "https://andina.pe/agencia/noticia-conoce-es-estado-emergencia-y-que-situaciones-rige-955859.aspx"),
    "andinaemerg2": ("Agencia Andina (24 de septiembre de 2023)",
                     "https://andina.pe/agencia/noticia-conoce-cuales-son-las-restricciones-un-estado-emergencia-956472.aspx"),
    "ytpleno1119": ("Congreso de la República, Sesión del Pleno del 19/11/2026 (video oficial; intervención de César Revilla desde 6:48:57)", "https://www.youtube.com/watch?v=ehMRuO8zzls&t=24537s"),
    "larep0803": ("La República (3 de agosto de 2026): Piura en alerta: obras de drenaje pluvial siguen inconclusas y un posible Niño fuerte amenaza a cientos de familias", "https://larepublica.pe/sociedad/2026/08/03/piura-en-alerta-obras-de-drenaje-pluvial-siguen-inconclusas-y-un-posible-nino-fuerte-amenaza-a-cientos-de-familias-164157"),
    "andina0326": ("Andina (26 de marzo de 2026): Nombramiento en EsSalud y Minsa: publican ley para pase a régimen 728 y CAS", "https://andina.pe/agencia/noticia-nombramiento-essalud-y-minsa-publican-ley-para-pase-a-regimen-728-y-cas-1068518.aspx"),
    "mef32515": ("MEF: Ley N.° 32515, Ley de Endeudamiento del Sector Público para el Año Fiscal 2026", "https://www.mef.gob.pe/contenidos/presu_publ/anexos/ppto2026/Ley_N_32515-LeydeEndeudamiento2026.pdf"),
    "conglc1119": ("Congreso de la República (19 de noviembre de 2026): Liga Parlamentaria de Amistad Perú-Corea del Sur cuenta con nuevo Comité Ejecutivo",
                   "https://comunicaciones.congreso.gob.pe/noticias/liga-parlamentaria-de-amistad-peru-corea-del-sur-cuenta-con-nuevo-comite-ejecutivo/"),
    "congre1119": ("Congreso de la República (19 de noviembre de 2026): Reinició debate parlamentario sobre dictamen de presupuesto del sector público 2027",
                   "https://comunicaciones.congreso.gob.pe/noticias/reinicio-debate-parlamentario-sobre-dictamen-de-presupuesto-del-sector-publico-2027/"),
    "congdip1119": ("Congreso de la República (19 de noviembre de 2026): Diputados fijan posición y transmiten necesidades de pobladores en debate de presupuesto público",
                    "https://comunicaciones.congreso.gob.pe/noticias/diputados-fijan-posicion-y-transmiten-necesidades-de-pobladores-en-debate-de-presupuesto-publico"),
    "congsen1119": ("Congreso de la República (19 de noviembre de 2026): Senadores piden reactivar obras y cerrar brechas de agua y saneamiento",
                    "https://comunicaciones.congreso.gob.pe/noticias/senadores-piden-reactivar-obras-y-cerrar-brechas-de-agua-y-saneamiento/"),
    "andina1119": ("Agencia Andina (19 de noviembre de 2026): Congreso continúa debate del presupuesto público para el Año Fiscal 2027",
                   "https://andina.pe/agencia/noticia-congreso-continua-debate-del-presupuesto-publico-para-ano-fiscal-2027-1100637.aspx"),
    "infobae1028": ("Infobae (28 de octubre de 2026): Retiro de AFP 2026, los siguientes pasos de las 4 UIT en la Comisión de Economía del Congreso",
                    "https://www.infobae.com/peru/2026/10/28/retiro-de-afp-2026-los-siguientes-pasos-de-las-4-uit-en-la-comision-de-economia-del-congreso/"),
    "larep1110": ("La República (10 de noviembre de 2026): Noveno retiro de AFP sigue en comisión, proyecto de hasta S/22.000 espera evaluación en el Congreso",
                  "https://larepublica.pe/economia/2026/11/10/noveno-retiro-de-afp-sigue-en-comision-proyecto-de-hasta-s22000-espera-evaluacion-en-el-congreso-hnews-669950"),
    "gestioncron": ("Gestión: «Congreso debatirá y votará el Presupuesto 2027 del 17 al 20 de noviembre: ¿cuál es el cronograma?» (2026)",
                    "https://gestion.pe/peru/politica/congreso-debatira-y-votara-el-presupuesto-2027-del-17-al-20-de-noviembre-cual-es-el-cronograma-noticia/"),
    "larep1105": ("La República (5 de noviembre de 2026): dictamen del Presupuesto 2027",
                  "https://larepublica.pe/economia/2026/11/05/presupuesto-publico-2027-congreso-aprueba-dictamen-por-mas-de-s266500-millones-hnews-371465"),
    "andinapres": ("Agencia Andina (5 de noviembre de 2026): dictamen del Presupuesto 2027",
                   "https://andina.pe/agencia/noticia-comision-bicameral-aprueba-dictamen-presupuesto-2027-mas-s-266500-millones-1098746.aspx"),
}

# Temas del apartado. Una página de tema agrupa explicaciones, guías y fichas de gestión ya publicadas.
# `gestion` enlaza al hub de gestión equivalente (clave de TEMAS en build.py).
EXP_TEMAS = {
    "congreso-y-politica": dict(
        h1="Congreso y política", seo="Congreso y política del Perú, explicado",
        desc="Cómo funciona el Congreso bicameral del Perú: leyes, control político, participación ciudadana y el trabajo de César Revilla.",
        intro="Cómo se hacen las leyes, qué controla cada cámara y cómo puede participar la ciudadanía en el Congreso bicameral que inició el 27 de julio de 2026.",
        guias=["como-se-crea-una-ley-en-el-peru", "que-hace-un-diputado-del-peru", "que-hace-un-senador-del-peru",
               "congreso-bicameral-peru-2026-2031", "facultades-legislativas-2026-cesar-revilla", "fuerza-popular-congreso-2026-2031"],
        fichas=[], gestion=None),
    "seguridad-ciudadana": dict(
        h1="Seguridad ciudadana", seo="Seguridad ciudadana en el Perú, explicada",
        desc="Qué es un estado de emergencia, qué derechos toca y qué ha hecho César Revilla contra el crimen organizado.",
        intro="Los conceptos que aparecen en las noticias sobre inseguridad, explicados con fuentes, y el trabajo de César Revilla en la comisión contra el crimen organizado.",
        guias=[], fichas=["comision-crimen-organizado-presidencia-2025", "crimen-organizado-sesion-descentralizada-piura-2025"],
        gestion="temas/seguridad-ciudadana.html"),
    "clima-y-desastres": dict(
        h1="Clima y desastres", seo="Fenómeno El Niño y lluvias en Piura",
        desc="Fenómeno El Niño, lluvias y reconstrucción en Piura: gestiones documentadas de César Revilla y guía para entender el tema.",
        intro="El Fenómeno El Niño y las lluvias son el tema que más afecta a Piura. Aquí están las gestiones documentadas de César Revilla y la guía para entenderlo.",
        guias=["cesar-revilla-fenomeno-el-nino"],
        fichas=["el-nino-2026-preparacion-piura", "el-nino-2026-credito-suplementario-piura", "drenaje-pluvial-piura-fenomeno-el-nino",
                "comision-reconstruccion-nino-costero"],
        gestion="temas/lluvias-y-drenaje.html"),
    "economia-y-empleo": dict(
        h1="Economía y empleo", seo="Economía, AFP y CTS: leyes aprobadas",
        desc="Retiro de AFP, CTS y otras leyes económicas aprobadas por la Comisión de Economía que presidió César Revilla, con número de ley.",
        intro="Las leyes económicas de la Comisión de Economía que presidió César Revilla entre 2023 y 2024, con su número de ley y fuente.",
        guias=[], fichas=["retiro-afp-2024-ley-32002", "retiro-cts-2024-comision-economia", "balance-comision-economia-2023-2024"],
        gestion="temas/economia-y-empleo.html"),
    "ciudadania": dict(
        h1="Ciudadanía y participación", seo="Participación ciudadana en el Perú",
        desc="Cómo pedir información pública, presentar un proyecto de ley como ciudadano y plantear un caso al despacho de César Revilla.",
        intro="Las herramientas que tiene una persona para participar: pedir información, proponer una ley y hacer llegar un problema a su representante.",
        guias=["como-pedir-informacion-publica-peru", "semana-de-representacion-que-es"], fichas=[], gestion=None),
}

EXPLICA = [
    dict(slug="interpelacion-censura-vacancia-que-hace-cada-camara", tema="congreso-y-politica", iso="2026-11-14",
         h1="Interpelación, censura y vacancia: qué decide cada cámara del Congreso",
         seo="Censura, interpelación y vacancia en el Perú",
         desc="Qué cámara interpela y censura ministros, quién decide la vacancia presidencial y quién resuelve las acusaciones constitucionales.",
         resumen="Con el Congreso bicameral, solo la Cámara de Diputados puede interpelar y censurar ministros. El Senado resuelve las acusaciones constitucionales y participa en la vacancia presidencial.",
         card="Qué controla la Cámara de Diputados y qué el Senado.",
         html="""<h2>Dos cámaras, funciones distintas</h2>
<p>Desde el 27 de julio de 2026 el Congreso tiene dos cámaras: la Cámara de Diputados y el Senado. Cada una tiene poderes de control propios. Esta es la distribución, según la Agencia Andina.</p>
<div class="tablewrap"><table>
<thead><tr><th>Mecanismo</th><th>Qué es</th><th>Dónde se decide</th></tr></thead>
<tbody>
<tr><td>Interpelación</td><td>El Congreso cita a un ministro para que explique su gestión.</td><td>Cámara de Diputados, la única que puede hacerlo</td></tr>
<tr><td>Censura</td><td>Retiro de la confianza a un ministro.</td><td>Cámara de Diputados, la única que puede hacerlo</td></tr>
<tr><td>Cuestión de confianza</td><td>El Consejo de Ministros pide el respaldo del Congreso a una política.</td><td>Cámara de Diputados</td></tr>
<tr><td>Acusación constitucional</td><td>Denuncia contra un alto funcionario por infracciones a la Constitución o delitos en el cargo.</td><td>La formula la Cámara de Diputados y la resuelve el Senado</td></tr>
<tr><td>Vacancia presidencial</td><td>Terminar el mandato del presidente en los casos que fija la Constitución.</td><td>Senado, según Andina. Ver abajo</td></tr>
</tbody></table></div>
<p class="upd">La columna «Dónde se decide» sale de la Agencia Andina. Las definiciones son explicaciones generales.</p>
<h2>Qué puede decidir el Senado</h2>
<p>Cuando la Cámara de Diputados presenta una acusación constitucional, el Senado la resuelve. Puede suspender, destituir o inhabilitar al funcionario hasta por diez años, según Andina.</p>
<h2>La vacancia por incapacidad moral</h2>
<p>La República explicó en noviembre de 2025 que la vacancia presidencial por incapacidad moral permanente requerirá la aprobación de ambas cámaras. Según esa nota, en cada una hace falta el voto de al menos dos tercios del número legal de miembros, según los artículos 193 del reglamento de la Cámara de Diputados y 194 del reglamento del Senado. La nota calcula que en el Senado equivalen a 40 senadores.</p>
<p class="upd">Las reglas del Congreso pueden cambiar. Antes de citar estas cifras, confirma el texto vigente en el <a href="https://www.congreso.gob.pe/" rel="noopener" target="_blank">portal del Congreso</a>.</p>
<h2>Y César Revilla</h2>
<p>César Revilla es diputado por Piura. Por eso trabaja en la cámara que interpela, censura y formula las acusaciones constitucionales. Conoce <a href="~/guias/que-hace-un-diputado-del-peru.html">qué hace un diputado</a> y <a href="~/guias/que-hace-un-senador-del-peru.html">qué hace un senador</a>.</p>""",
         faq=[("¿Qué cámara puede interpelar y censurar ministros?",
               "Solo la Cámara de Diputados, según la Agencia Andina."),
              ("¿Quién resuelve una acusación constitucional?",
               "La formula la Cámara de Diputados y la resuelve el Senado, que puede suspender, destituir o inhabilitar al funcionario hasta por diez años."),
              ("¿Cuántos votos hacen falta para la vacancia por incapacidad moral?",
               "Según La República (noviembre de 2025), al menos dos tercios del número legal de miembros en cada cámara. En el Senado serían 40 votos."),
              ("¿Qué es la cuestión de confianza?",
               "Es el pedido del Consejo de Ministros para que el Congreso respalde una política. En el Congreso bicameral la debate la Cámara de Diputados.")],
         keys=["andinabicam", "larep1117"]),
    dict(slug="iniciativa-legislativa-ciudadana-como-presentar-un-proyecto-de-ley", tema="ciudadania", iso="2026-11-14",
         h1="Cómo presentar un proyecto de ley como ciudadano en el Perú",
         seo="Cómo presentar un proyecto de ley ciudadano",
         desc="Qué es la iniciativa legislativa ciudadana: cuántas firmas se necesitan, qué verifica la ONPE y cómo avanza un proyecto de ley en el Congreso.",
         resumen="Una persona puede proponer una ley al Congreso reuniendo firmas de al menos el 0.3% de la población electoral. La ONPE verifica las firmas antes de que el proyecto llegue al Congreso.",
         card="Firmas necesarias y pasos del trámite.",
         html="""<h2>Quiénes pueden proponer una ley</h2>
<p>Según el folleto del Congreso, pueden presentar proyectos de ley el Presidente de la República y los congresistas. También los otros poderes del Estado, las instituciones públicas autónomas, los gobiernos regionales y locales y los colegios profesionales, en las materias que les corresponden. Los ciudadanos pueden hacerlo si ejercen el derecho de iniciativa conforme a ley.</p>
<h2>Qué necesita una iniciativa ciudadana</h2>
<ul class="clean">
<li>Firmas de al menos el 0.3% de la población electoral, según el artículo 11 de la Ley 26300.</li>
<li>Una resolución de la ONPE que declare expedito el procedimiento, después de comprobar las firmas.</li>
<li>Un oficio de envío firmado por uno o por los diez primeros ciudadanos que suscriben la iniciativa.</li>
</ul>
<h2>Cómo avanza un proyecto</h2>
<ol class="clean">
<li><strong>Presentación.</strong> Se registra en la Oficialía Mayor y se publica en el portal del Congreso.</li>
<li><strong>Comisiones.</strong> Lo estudian una o dos comisiones, que tienen hasta 30 días útiles para emitir un dictamen.</li>
<li><strong>Publicación del dictamen.</strong> Se difunde en el portal, en la Gaceta del Congreso o en El Peruano.</li>
<li><strong>Debate en el Pleno</strong> y aprobación con doble votación. La segunda se realiza al menos siete días calendario después de la primera.</li>
<li><strong>Promulgación.</strong> El Presidente tiene 15 días útiles para promulgar u observar la ley.</li>
<li><strong>Publicación en El Peruano.</strong> La ley rige desde el día siguiente, salvo que diga otra cosa.</li>
</ol>
<p class="upd">El folleto es anterior al Congreso bicameral. Hoy los proyectos ingresan por la Cámara de Diputados; mira la <a href="~/guias/como-se-crea-una-ley-en-el-peru.html">guía de cómo se crea una ley</a>.</p>
<h2>Otra vía: plantear tu idea a un parlamentario</h2>
<p>Reunir las firmas requiere organización. Otra forma de hacer llegar una propuesta es plantearla a un congresista, que puede presentarla con el respaldo de su grupo parlamentario. Si quieres que el despacho de César Revilla conozca tu caso, escríbele desde la página de <a href="~/contacto.html">contacto</a>. No es garantía de que se convierta en proyecto, pero queda registrado.</p>""",
         faq=[("¿Cuántas firmas se necesitan para presentar un proyecto de ley ciudadano?",
               "Al menos el 0.3% de la población electoral, según la Ley 26300 y el folleto del Congreso."),
              ("¿Quién revisa las firmas?",
               "La ONPE comprueba las firmas y emite una resolución que declara expedito el procedimiento."),
              ("¿Cuánto demora una comisión en dictaminar?",
               "Tiene un máximo de 30 días útiles para emitir dictamen, según el folleto del Congreso."),
              ("¿Puedo pedirle a un congresista que presente mi idea?",
               "Sí. Los congresistas tienen iniciativa legislativa y presentan proyectos a través de su grupo parlamentario.")],
         keys=["folletoproy"]),
    dict(slug="estado-de-emergencia-peru-que-es-y-que-derechos-restringe", tema="seguridad-ciudadana", iso="2026-11-14",
         h1="Estado de emergencia en el Perú: qué es y qué derechos restringe",
         seo="Estado de emergencia: qué es y qué restringe",
         desc="Qué es un estado de emergencia, quién lo decreta, cuánto dura y qué derechos pueden restringirse, con fuentes oficiales y de prensa.",
         resumen="Es un régimen de excepción que el Presidente decreta por un plazo máximo de 60 días ante alteraciones del orden interno o catástrofes. Permite restringir algunos derechos, pero nunca desterrar a nadie.",
         card="Quién lo decreta, plazos y derechos restringidos.",
         html="""<h2>Qué es</h2>
<p>El estado de emergencia es un régimen de excepción. Puede aplicarse en todo el territorio nacional o en parte de él, por un plazo determinado, según la Agencia Andina.</p>
<h2>Cuándo se declara</h2>
<p>Se declara ante la perturbación de la paz o del orden interno, una catástrofe o graves circunstancias que afecten la vida de la Nación.</p>
<h2>Quién lo decreta y por cuánto tiempo</h2>
<ul class="clean">
<li>Lo decreta el Presidente de la República, con acuerdo del Consejo de Ministros, y da cuenta al Congreso o a la Comisión Permanente.</li>
<li>Dura como máximo 60 días. Para prorrogarlo hace falta un nuevo decreto.</li>
<li>Si el Presidente lo dispone, las Fuerzas Armadas pueden asumir el control del orden interno.</li>
</ul>
<h2>Qué derechos pueden restringirse</h2>
<p>Durante un estado de emergencia pueden restringirse o suspenderse:</p>
<ul class="clean">
<li>la libertad y la seguridad personales,</li>
<li>la inviolabilidad del domicilio,</li>
<li>la libertad de reunión,</li>
<li>la libertad de tránsito en el territorio.</li>
</ul>
<p>Bajo ninguna circunstancia se puede desterrar a nadie.</p>
<p class="upd">Las notas de Andina son de septiembre de 2023. Para saber qué zonas están hoy en emergencia y con qué reglas, revisa el decreto vigente en <a href="https://www.elperuano.pe/" rel="noopener" target="_blank">El Peruano</a>.</p>
<h2>El trabajo de César Revilla contra el crimen organizado</h2>
<p>En 2025 César Revilla presidió la comisión del Congreso contra el terrorismo y el crimen organizado transnacional. Mira la <a href="~/gestion/comision-crimen-organizado-presidencia-2025.html">ficha de su presidencia</a> y la <a href="~/gestion/crimen-organizado-sesion-descentralizada-piura-2025.html">sesión descentralizada en Piura</a>.</p>""",
         faq=[("¿Quién declara el estado de emergencia?",
               "El Presidente de la República, con acuerdo del Consejo de Ministros, y da cuenta al Congreso o a la Comisión Permanente."),
              ("¿Cuánto dura un estado de emergencia?",
               "Hasta 60 días. Para prorrogarlo se necesita un nuevo decreto."),
              ("¿Qué derechos se pueden restringir?",
               "La libertad y seguridad personales, la inviolabilidad del domicilio, la libertad de reunión y la libertad de tránsito. Nunca se puede desterrar a una persona."),
              ("¿Las Fuerzas Armadas pueden controlar el orden interno?",
               "Sí, cuando el Presidente lo dispone en el decreto.")],
         keys=["andinaemerg", "andinaemerg2"]),
    dict(slug="presupuesto-publico-2027-que-es-como-se-aprueba-y-que-incluye", tema="economia-y-empleo", iso="2026-11-17",
         h1="Presupuesto público 2027: qué incluye y cómo se vota esta semana en el Congreso",
         seo="Presupuesto 2027: qué incluye y cómo se vota",
         desc="El Presupuesto 2027 suma S/ 266,506 millones. Qué incluye, cuánto va a educación y salud, y el cronograma del debate en el Pleno del 17 al 20 de noviembre.",
         resumen="El dictamen del Presupuesto 2027 suma S/ 266,506 millones. El Pleno lo debate del 17 al 20 de noviembre y lo vota el viernes 20.",
         card="Cuánto es, qué incluye y qué día se vota.",
         html="""<h2>Qué es el presupuesto público</h2>
<p>La Ley de Presupuesto fija cuánto dinero podrá gastar el Estado en el año y en qué: salarios, hospitales, colegios, carreteras y programas sociales. Esta semana el Pleno del Congreso debate la del año fiscal 2027.</p>
<h2>Cuánto es y cómo se reparte</h2>
<p>El 5 de noviembre de 2026 la Comisión Bicameral de Presupuesto aprobó el dictamen con 29 votos a favor, 1 en contra y 4 abstenciones. Según La República, el monto es de S/ 266,506 millones, 3.5% más que el presupuesto inicial de 2026 (unos S/ 8,945 millones adicionales).</p>
<div class="tablewrap"><table>
<thead><tr><th>Nivel de gobierno</th><th>Monto (millones de soles)</th></tr></thead>
<tbody>
<tr><td>Gobierno nacional</td><td>166,613</td></tr>
<tr><td>Gobiernos regionales</td><td>58,672</td></tr>
<tr><td>Gobiernos locales</td><td>41,222</td></tr>
</tbody></table></div>
<p>Entre los sectores, La República reporta S/ 52,198 millones para educación, S/ 32,208 millones para salud y S/ 26,014 millones para transporte. La nota menciona también recursos para seguridad ciudadana, programas sociales y prevención frente al Fenómeno El Niño, sin montos.</p>
<p class="upd">Los totales por nivel suman S/ 1 millón más que el total, probablemente por redondeo, según la propia nota.</p>
<h2>Qué medidas incluye el dictamen</h2>
<ul class="clean">
<li><strong>Trabajadores CAS:</strong> las entidades podrán modificar su presupuesto hasta el 31 de marzo de 2027 para pagar gratificaciones, CTS y aportes a EsSalud de 226,401 trabajadores CAS.</li>
<li><strong>Personal de salud:</strong> prevé incorporar unos 5,010 profesionales, técnicos y auxiliares asistenciales por concurso público de méritos, en plazas vacantes. Prohíbe nuevos contratos CAS y por locación de servicios para labores asistenciales permanentes, sin afectar la renovación de los CAS vigentes.</li>
<li><strong>Programa Contigo:</strong> el Midis podrá transferir recursos a la ONP para pensiones y gastos operativos de más de 142,000 personas con discapacidad severa en situación de pobreza.</li>
<li><strong>Control del gasto:</strong> prohíbe usar presupuesto en celebraciones y agasajos en 2027, salvo los vinculados a las funciones de cada entidad, y refuerza los controles sobre compromisos que pasan a años siguientes.</li>
<li><strong>Compras a mypes:</strong> facilidades para financiar los núcleos ejecutores de compras del Ministerio de la Producción, según Andina.</li>
</ul>
<h2>Cuándo se debate y se vota</h2>
<p>Según el cronograma que publicó Gestión, el Pleno trabaja así:</p>
<div class="tablewrap"><table>
<thead><tr><th>Día</th><th>Qué ocurre</th></tr></thead>
<tbody>
<tr><td>Martes 17</td><td>Se sustentan los dictámenes de presupuesto, endeudamiento y equilibrio financiero. Intervienen el presidente del Consejo de Ministros y el ministro de Economía.</td></tr>
<tr><td>Miércoles 18</td><td>Se sustentan los pliegos de los sectores y de organismos autónomos, como la Corte Suprema, la Fiscalía, el Tribunal Constitucional, el JNE y la Defensoría.</td></tr>
<tr><td>Jueves 19</td><td>Debate en el Senado y en la Cámara de Diputados: tres horas por cámara, repartidas entre los seis grupos parlamentarios.</td></tr>
<tr><td>Viernes 20</td><td>Se presenta el texto final y se vota el Presupuesto, el Endeudamiento y el Equilibrio Financiero para 2027.</td></tr>
</tbody></table></div>
<p class="upd">Este cronograma puede cambiar. Confirma las sesiones en el <a href="https://www.congreso.gob.pe/" rel="noopener" target="_blank">portal del Congreso</a>.</p>
<h2>Y César Revilla</h2>
<p>César Revilla es diputado por Piura y presidió la Comisión de Economía entre 2023 y 2024. Revisa las <a href="~/explica/economia-y-empleo.html">leyes económicas</a> de esa comisión y cómo <a href="~/guias/como-se-crea-una-ley-en-el-peru.html">se crea una ley</a>.</p>""",
         faq=[("¿De cuánto es el Presupuesto 2027?",
               "El dictamen suma S/ 266,506 millones, 3.5% más que el presupuesto inicial de 2026, según La República."),
              ("¿Cuándo se vota el Presupuesto 2027 en el Pleno?",
               "El debate va del 17 al 20 de noviembre de 2026 y la votación está prevista el viernes 20, según Gestión."),
              ("¿Cuánto se destina a educación y salud en 2027?",
               "S/ 52,198 millones a educación y S/ 32,208 millones a salud, según La República."),
              ("¿Cuánto recibirán los gobiernos regionales y locales?",
               "Los gobiernos regionales S/ 58,672 millones y los gobiernos locales S/ 41,222 millones, según La República.")],
         keys=["larep1105", "andinapres", "gestioncron"]),
    dict(slug="agenda-19-noviembre-2026-canal-n-liga-corea-pleno-presupuesto", tema="economia-y-empleo", iso="2026-11-19",
         h1="Agenda del 19 de noviembre de 2026: Canal N, Liga Perú–Corea del Sur y debate del Presupuesto 2027",
         seo="Agenda de Revilla: 19 de noviembre de 2026",
         desc="Qué tenía programado el diputado César Revilla el 19 de noviembre de 2026 y qué ocurrió ese día en el Pleno y en la Liga Perú–Corea del Sur.",
         resumen="El 19 de noviembre de 2026, César Revilla tenía tres actividades: entrevista en Canal N, instalación de la Liga Perú–Corea del Sur y el Pleno Bicameral sobre el Presupuesto 2027.",
         card="Su agenda del jueves 19 y lo que pasó en el Congreso ese día.",
         html="""<figure class="agenda"><img src="~/img/agenda-2026-11-19.jpg" alt="Agenda de actividades del diputado César Revilla del jueves 19 de noviembre de 2026: entrevista en Canal N, Liga Parlamentaria de Amistad Perú–Corea del Sur y Pleno Bicameral" width="800" loading="lazy" style="max-width:100%;height:auto;border-radius:12px"><figcaption>Agenda difundida por el despacho del diputado César Revilla.</figcaption></figure>
<h2>Su agenda del jueves 19 de noviembre de 2026</h2>
<p>Según la agenda difundida por su despacho, el diputado por Piura César Revilla (Fuerza Popular) tenía tres actividades:</p>
<div class="tablewrap"><table>
<thead><tr><th>Hora</th><th>Actividad</th><th>Lugar</th></tr></thead>
<tbody>
<tr><td>8:00 a. m.</td><td>Entrevista en Canal N con la periodista Melissa Peschiera</td><td>Montero Rosas 1050, Santa Beatriz, Lima</td></tr>
<tr><td>9:00 a. m.</td><td>Elección e instalación del Comité Ejecutivo de la Liga Parlamentaria de Amistad Perú–Corea del Sur</td><td>Sala 5 «Gustavo Mohme Llona», Edificio Víctor Raúl Haya de la Torre</td></tr>
<tr><td>10:00 a. m.</td><td>Pleno Bicameral: debate del Presupuesto del Estado para 2027</td><td>Hemiciclo del Congreso</td></tr>
</tbody></table></div>
<h2>Liga Parlamentaria de Amistad Perú–Corea del Sur</h2>
<p>El Congreso informó el 19 de noviembre que la Liga quedó instalada y que eligió por unanimidad a María Candelaria Ramos Rosales (Fuerza Popular) como presidenta. La vicepresidenta es Milagros Takayama Jiménez (Fuerza Popular) y el secretario, Leo Miguel De Paz Lancho (Renovación Popular). Sus integrantes acordaron elaborar un plan de trabajo para presentarlo a la Asamblea General. La Liga busca estrechar los vínculos de amistad y cooperación entre ambos países.</p>
<h2>El debate del Presupuesto 2027 en el Pleno</h2>
<p>Según el Congreso, el Pleno retomó el 19 de noviembre, a las 10:12 h, el debate de los dictámenes de la Ley de Presupuesto 2027, la Ley de Equilibrio Financiero y la Ley de Endeudamiento del Sector Público. Por acuerdo de la Junta de Portavoces Conjunta, senadores y diputados tienen tres horas cada grupo de cámara para intervenir, repartidas entre los grupos parlamentarios.</p>
<p>Durante el debate, diputados de Piura plantearon pedidos para la región, entre ellos fondos para reactivar obras paralizadas en la sierra, la culminación de establecimientos de salud en Ayabaca, Huancabamba, Huarmaca y Los Algarrobos, y el nombramiento de docentes de la Universidad Nacional de Piura. Después, la sesión pasó a cuarto intermedio y continuará el viernes 20 de noviembre a las 4:00 p. m., para elaborar un texto sustitutorio de los dictámenes.</p>
<p class="upd">César Revilla intervino en este debate: <a href="~/explica/cesar-revilla-pleno-19-noviembre-2026-propuestas-presupuesto-2027.html">lee lo que propuso para el Presupuesto 2027</a> (video desde 6:48:57).</p>
<h2>Para entender el tema</h2>
<p>Lee <a href="~/explica/presupuesto-publico-2027-que-es-como-se-aprueba-y-que-incluye.html">qué incluye el Presupuesto 2027 y cómo se vota</a> y <a href="~/guias/como-se-crea-una-ley-en-el-peru.html">cómo se crea una ley en el Perú</a>.</p>""",
         faq=[("¿Qué actividades tuvo César Revilla el 19 de noviembre de 2026?",
               "Según la agenda de su despacho, una entrevista en Canal N a las 8:00 a. m., la elección e instalación del Comité Ejecutivo de la Liga Parlamentaria de Amistad Perú–Corea del Sur a las 9:00 a. m. y el Pleno Bicameral sobre el Presupuesto 2027 a las 10:00 a. m."),
              ("¿Quién preside la Liga Parlamentaria de Amistad Perú–Corea del Sur?",
               "María Candelaria Ramos Rosales (Fuerza Popular), elegida por unanimidad el 19 de noviembre de 2026, según el Congreso."),
              ("¿Se votó el Presupuesto 2027 el 19 de noviembre?",
               "No. El Pleno debatió los dictámenes y pasó a cuarto intermedio. Según el Congreso, la sesión continúa el viernes 20 de noviembre a las 4:00 p. m.")],
         keys=["conglc1119", "congre1119", "congdip1119"]),
    dict(slug="cesar-revilla-pleno-19-noviembre-2026-propuestas-presupuesto-2027", tema="economia-y-empleo", iso="2026-11-20",
         h1="César Revilla en el Pleno del 19 de noviembre de 2026: lo que propuso para el Presupuesto 2027",
         seo="César Revilla en el Pleno: Presupuesto 2027",
         desc="Qué dijo César Revilla en el Pleno del 19-nov-2026: propuestas de articulado para el Presupuesto 2027, con transcripción del video oficial.",
         resumen="En dos minutos, el diputado César Revilla planteó al Pleno propuestas de articulado para el Presupuesto 2027: drenaje pluvial, obras por impuestos, personal de salud, Fuerzas Armadas y empleo temporal.",
         card="Sus propuestas para el Presupuesto 2027, con transcripción.",
         html="""<h2>En pocas palabras</h2>
<p>El 19 de noviembre de 2026, durante el debate del Presupuesto 2027, el presidente de la sesión le dio la palabra al diputado César Revilla por dos minutos (desde 6:48:57 del video). Leyó una serie de propuestas de articulado para incorporar en las leyes en debate. Habló hasta las 6:51:26.</p>
<h2>Qué propuso César Revilla para el Presupuesto 2027</h2>
<h3>Obras e inversión: drenaje pluvial, obras paralizadas y transmisión eléctrica</h3>
<ul class="clean">
<li><strong>Drenaje pluvial:</strong> financiamiento de proyectos en las ciudades de Sullana, Talara y Chiclayo.</li>
<li><strong>Obras paralizadas:</strong> reactivar inversiones detenidas y acelerar intervenciones estratégicas con el mecanismo de obras por impuestos.</li>
<li><strong>Recuperación económica:</strong> transferencias financieras para el plan de inversiones en transmisión de recuperación post COVID.</li>
</ul>
<h3>Salud: carrera y nombramiento del personal contratado por emergencia COVID</h3>
<ul class="clean">
<li>Cambio de grupo ocupacional y de línea de carrera, y nombramiento progresivo del personal CAS COVID.</li>
</ul>
<h3>Defensa y endeudamiento: operatividad de las Fuerzas Armadas</h3>
<ul class="clean">
<li>Que las operaciones de endeudamiento en trámite al 31 de diciembre de 2026 puedan aprobarse en el primer trimestre de 2027.</li>
</ul>
<h3>Instituciones: Tribunal Constitucional y Junta Nacional de Justicia</h3>
<ul class="clean">
<li><strong>Tribunal Constitucional:</strong> financiamiento para su transformación digital y renovación tecnológica.</li>
<li><strong>Junta Nacional de Justicia:</strong> autorización para financiar el fortalecimiento de sus funciones constitucionales.</li>
</ul>
<h3>Empleo y regiones: Trabaja Perú y la provincia de Sechura</h3>
<ul class="clean">
<li><strong>Trabaja Perú:</strong> que el Ministerio de Economía asigne S/ 261 millones adicionales al programa (unidad ejecutora 005, pliego 012 del Ministerio de Trabajo).</li>
<li><strong>Sechura:</strong> una disposición complementaria al Decreto Legislativo 996 (recursos de la promoción de la inversión privada en programas sociales) para ayudar a la provincia.</li>
</ul>
<h2>Transcripción de la intervención de César Revilla (6:48:57 a 6:51:26)</h2>
<blockquote>
<p>«Presidente, la propuesta de articulado para el financiamiento de los proyectos de drenajes pluviales en la ciudad de [Sullana], Talara y Chiclayo. Presidente, la propuesta de articulado para la reactivación de obras de inversiones paralizadas y ejecución acelerada de intervenciones estratégicas mediante el mecanismo de obras por impuestos. La propuesta de la disposición complementaria final del cambio de grupo ocupacional, cambio de línea de carrera del personal de salud y el nombramiento progresivo de los [CAS] COVID. La incorporación en la ley de endeudamiento 2027 [para] disponer que las operaciones de endeudamiento comprendidas en los alcances del numeral 4 del 3.2 del artículo [de la] ley 32515, ley de endeudamiento del sector público para el año fiscal 2026, que al 31 de diciembre del 2026 se encuentren en trámite puedan ser aprobadas durante el primer trimestre del año fiscal 2027 para la operatividad de las Fuerzas Armadas. Presidente, propuesta de artículo para el financiamiento para la transformación digital y la renovación de tecnología en el Tribunal Constitucional; propuesta de artículo para transferencias financieras para el plan de inversiones en transmisión de recuperación económica post COVID en Perú; la modificación del decreto legislativo 996 […] incorporándose una disposición complementaria final […] para ayudar a la provincia de [Sechura]. Presidente, la autorización para el financiamiento del fortalecimiento de las funciones constitucionales de la Junta Nacional de Justicia. […] Autorizar al Ministerio de Economía y Finanzas a asignar en el presupuesto del sector público para el año 2027 recursos adicionales a la unidad ejecutora 005, programa para la generación de empleo social inclusivo Trabaja Perú, en el pliego 012 del Ministerio de Trabajo y Promoción del Empleo, por la suma de 261 millones de soles. Eso es todo, presidente. Muchas gracias.»</p>
</blockquote>
<p class="upd">Cómo leer esta transcripción: se obtuvo de los subtítulos generados automáticamente del video oficial del Congreso y puede tener errores. Los corchetes marcan palabras corregidas por contexto y los puntos suspensivos, tramos omitidos por ser ininteligibles; los nombres de lugares ([Sullana], [Sechura]) los transcribió mal el sistema automático. Para el texto exacto, escucha el video desde <a href="https://www.youtube.com/watch?v=ehMRuO8zzls&t=24537s" rel="noopener" target="_blank">6:48:57</a>.</p>
<h2>Por qué importan los pedidos de César Revilla</h2>
<p class="upd">César Revilla no explicó sus motivos en esta intervención de dos minutos: solo leyó las propuestas. Lo que sigue es el contexto que dicen las fuentes sobre cada tema, no sus declaraciones.</p>
<h3>Drenaje pluvial en Sullana, Talara y Chiclayo: prevención ante el Niño</h3>
<p>Se esperaba un posible Niño fuerte hacia el último trimestre de 2026. En agosto, dirigentes de asentamientos de Sullana y Veintiséis de Octubre denunciaron que los sistemas de evacuación de aguas de lluvia tenían deficiencias, y la nota no incluye a Talara. Por eso el financiamiento de estas obras es un tema de prevención para esas ciudades.</p>
<h3>Nombramiento del personal de salud CAS COVID</h3>
<p>La Ley 32568 (marzo de 2026) ya autoriza el nombramiento progresivo de personal CAS y CAS COVID de salud en cinco años, y dice que se financia con los presupuestos de cada entidad, sin recursos adicionales del Tesoro. Lo que diga el Presupuesto 2027 influye en cuánto se puede avanzar.</p>
<h3>Endeudamiento y presupuesto de Defensa Nacional</h3>
<p>La Ley de Endeudamiento 2026 (32515) fija en su artículo 3, numeral 3.2, punto 4, un tope de S/ 7,923 millones para Defensa Nacional. La propuesta pide que las operaciones en trámite a fin de 2026 puedan aprobarse en el primer trimestre de 2027.</p>
<p>Para las demás propuestas (obras por impuestos, Tribunal Constitucional, Junta Nacional de Justicia, Sechura y Trabaja Perú) no hay aún una fuente que explique su motivo. Cuando el despacho de César Revilla comparta sus razones, las publicaremos aquí con su nombre.</p>
<h2>¿Qué pasó después? (actualizado el 25 de noviembre de 2026)</h2>
<p>El 20 de noviembre de 2026, el Pleno aprobó la Ley de Presupuesto del Sector Público 2027, por S/ 266 506 316 735. Según el Congreso, votaron 71 diputados a favor, 32 en contra y 12 se abstuvieron; en el Senado fueron 36 a favor, 14 en contra y 3 abstenciones. También se aprobaron las leyes de Equilibrio Financiero y de Endeudamiento.</p>
<p>Las fuentes consultadas no detallan si cada una de las propuestas de César Revilla se incorporó al texto final. Las 12 medidas añadidas al dictamen que RPP listó el 17 de noviembre, antes de este debate, no mencionan sus temas. Además, el MEF todavía muestra en su página solo el proyecto del Ejecutivo y sus anexos, no los anexos finales. Cuando se publique la ley en El Peruano con sus anexos, se verificará propuesta por propuesta y se actualizará esta página.</p>
<h2>Contexto</h2>
<p>Estas propuestas se presentaron en el debate de la Ley de Presupuesto 2027, la Ley de Equilibrio Financiero y la Ley de Endeudamiento del Sector Público. Lee <a href="~/explica/pleno-19-noviembre-2026-que-se-dijo-presupuesto-2027.html">de qué se habló en el Pleno y qué dijo cada bancada</a> y <a href="~/en-vivo.html">sigue las sesiones en vivo</a>.</p>""",
         faq=[("¿Qué dijo César Revilla en el Pleno del 19 de noviembre de 2026?",
               "Planteó propuestas de articulado para el Presupuesto 2027: drenaje pluvial en Sullana, Talara y Chiclayo, obras por impuestos, carrera del personal de salud, operatividad de las Fuerzas Armadas, fondos para el Tribunal Constitucional y la Junta Nacional de Justicia, ayuda a Sechura y S/ 261 millones para Trabaja Perú."),
              ("¿Cuánto tiempo habló César Revilla en el Pleno?",
               "Tuvo dos minutos y su intervención va de 6:48:57 a 6:51:26 del video oficial de la sesión."),
              ("¿Dónde puedo ver la intervención de César Revilla?",
               "En el video oficial de la sesión del Pleno del 19 de noviembre de 2026 en el canal de YouTube del Congreso, desde la hora 6:48:57."),
              ("¿Por qué César Revilla pidió drenaje pluvial y el nombramiento del personal de salud?",
               "En la sesión no explicó sus motivos. Las fuentes indican que Piura enfrentaba el riesgo de un Niño fuerte con obras de drenaje cuestionadas, y que la Ley 32568 ya autoriza el nombramiento progresivo del personal CAS COVID, que depende de los presupuestos de cada entidad.")],
         keys=["ytpleno1119", "larep0803", "andina0326", "mef32515", "congre1119", "congdip1119", "andina1120", "congre1120", "rpp1117", "mefproy"]),
    dict(slug="pleno-19-noviembre-2026-que-se-dijo-presupuesto-2027", tema="economia-y-empleo", iso="2026-11-20",
         h1="Pleno del 19 de noviembre de 2026: de qué se habló y qué dijo cada bancada sobre el Presupuesto 2027",
         seo="Pleno del 19-nov: qué dijo cada bancada",
         desc="Resumen con fuentes de la sesión del Pleno del 19 de noviembre de 2026: temas, pedidos por bancada, pedidos para Piura y cómo terminó el debate.",
         resumen="El 19 de noviembre de 2026, senadores y diputados de seis bancadas pidieron obras, más salud y educación y derechos laborales al debatir el Presupuesto 2027. La sesión pasó a cuarto intermedio.",
         card="De qué se habló, qué pidió cada bancada y cómo terminó.",
         html="""<h2>En pocas palabras</h2>
<p>El jueves 19 de noviembre de 2026 el Pleno Bicameral debatió los dictámenes de la Ley de Presupuesto 2027 (S/ 266,506 millones), la Ley de Equilibrio Financiero y la Ley de Endeudamiento del Sector Público. Según el Congreso, intervinieron 28 diputados de seis bancadas y numerosos senadores. Casi todos pidieron lo mismo: dinero para obras concretas en sus regiones. Las bancadas Juntos por el Perú, Partido del Buen Gobierno y Renovación Popular además criticaron recortes en salud, vivienda y educación. La sesión pasó a cuarto intermedio y continúa el viernes 20 de noviembre a las 4:00 p. m.</p>
<h2>Los temas que más se repitieron</h2>
<ul class="clean">
<li><strong>Obras paralizadas, agua y saneamiento:</strong> pedidos de fondos para terminar obras en Cusco, Piura, Huancavelica, Loreto, Puno, Tumbes y otras regiones.</li>
<li><strong>Salud:</strong> hospitales y centros de salud sin terminar, y nombramiento del personal que trabajó durante la pandemia (ex CAS COVID).</li>
<li><strong>Trabajadores del Estado:</strong> pase de CAS al régimen 728, negociación colectiva, escalas salariales y CTS pendiente.</li>
<li><strong>Educación y universidades:</strong> nombramiento de docentes, pago de sentencias judiciales y fondos para universidades públicas.</li>
<li><strong>Control del gasto:</strong> críticas a obras sin uso o sin terminar y pedidos de más supervisión de la Contraloría.</li>
<li><strong>Distribución regional:</strong> reclamos por cómo se reparte el dinero entre regiones.</li>
</ul>
<h2>Qué dijo cada bancada: diputados</h2>
<div class="tablewrap"><table>
<thead><tr><th>Bancada</th><th>Qué plantearon (según el Congreso)</th></tr></thead>
<tbody>
<tr><td>Fuerza Popular</td><td>Diethell Columbus pidió al MEF evaluar siete inversiones de agua y desagüe en la macrorregión sur. Javier Castro dijo que el nuevo Congreso ahorró S/ 700 millones para obras (300 millones iniciales y 400 millones más esta semana). Auristela Obando pidió obras de movilidad en el Callao. Carmela Paucará pidió reactivar obras paralizadas en la sierra de Piura. Pier Figari cuestionó obras que llamó «elefantes blancos», entre ellas el Museo de Pachacamac.</td></tr>
<tr><td>Juntos por el Perú</td><td>Oswar Cahuasa cuestionó que salud reciba S/ 32,208 millones y pidió restituir S/ 608 millones y concluir el Hospital de Pucallpa. Amalia Palomino pidió financiar pensiones dignas y pagar la CTS 2025, y reclamó por el reparto de obras entre regiones. Luis Jibaja insistió en rehabilitar la pista del aeropuerto de Jaén. Analí Márquez priorizó Cusco, el aeropuerto de Chinchero y el Gasoducto Sur Peruano. Jacqueline Tapullima pidió inversiones preventivas ante El Niño en San Martín. Ernesto Zunini cuestionó que no se renueve la autorización para financiar servicios en centros poblados.</td></tr>
<tr><td>Partido del Buen Gobierno</td><td>Neri Fernández pidió no recortar inversión en colegios, carreteras y agua para pagar gasto corriente. Romina Uribe pidió fondos para la búsqueda de personas desaparecidas. Fernando Huby rechazó artículos que, según él, flexibilizan el régimen laboral. Luis Quispe pidió destrabar vías en la selva central y cuestionó el gasto en el Viaducto Santa Rosa. Miguel Huamán recordó cuatro puestos de salud de Piura sin terminar. Rossana Alayza cuestionó el recorte en infraestructura educativa en riesgo.</td></tr>
<tr><td>Renovación Popular</td><td>Diego Bazán pidió mejoras para trabajadores de la Sunat y transferencias a universidades públicas. José Baella pidió actualizar el incentivo CAFAE de los trabajadores del INPE.</td></tr>
<tr><td>Partido Cívico Obras</td><td>Arturo Eusebio propuso destinar al menos 50% de ciertos saldos al pago de sentencias a docentes. Heber López pidió ejecutar la Ley 32390 sobre plazas docentes. Henry Albañil pidió titular a 27 docentes de la Universidad Nacional de Piura. Dina Hancco pidió inversiones en la sierra sur. Juan Cabrera pidió financiar el canal de Tacalaya (Tacna).</td></tr>
<tr><td>Ahora Nación</td><td>Marleny Arminta pidió agua y camino vecinal en Arequipa. Ángel Meneses pidió incorporar a trabajadores de Sunarp al régimen 728. Helard Sonco pidió vías y saneamiento en Puno. José Marcelo Salazar propuso mecanismos ágiles para financiar proyectos locales en ejecución.</td></tr>
</tbody></table></div>
<h2>Qué dijo cada bancada: senadores</h2>
<div class="tablewrap"><table>
<thead><tr><th>Bancada</th><th>Qué plantearon (según el Congreso)</th></tr></thead>
<tbody>
<tr><td>Fuerza Popular</td><td>Martha Moyano pidió acelerar obras paralizadas y priorizar proyectos de gran escala. Rafael Yamashiro pidió mantener las compras centralizadas de equipos médicos y reforzar la lucha contra el cáncer. Víctor Flores pidió agua y alcantarillado en Utcubamba (Amazonas). Héctor Ventura pidió reconstruir el hospital de Zarumilla (Tumbes) y mejorar el agua en La Palma.</td></tr>
<tr><td>Partido del Buen Gobierno</td><td>Flavio Figallo calificó la propuesta de «inercial» y planteó que municipios creen sus propias empresas de agua. Susana Matute pidió mejorar las pensiones de docentes jubilados con cáncer. Patricia Iturregui advirtió que el presupuesto no financia la Ley de Acceso Universal al Agua.</td></tr>
<tr><td>Ahora Nación</td><td>Mirtha Vásquez pidió terminar obras de agua en Loreto y Cusco y fondos para personas afectadas por metales pesados y ollas comunes. Jaime Delgado pidió S/ 4.6 millones para la Universidad Nacional de Música.</td></tr>
<tr><td>Juntos por el Perú</td><td>Silvana Robles pidió continuar inversiones rurales de agua y nombrar progresivamente al personal ex CAS de salud. Jaime Quito advirtió recortes en seguridad ciudadana, TBC y VIH. Wilfredo Verano, Serafín Luján, Hugo Ccahuana y Víctor Cutipa pidieron obras en Cusco, Huánuco y Madre de Dios. Percy Osorio criticó el aumento de Defensa (28.5%) frente a recortes en vivienda, saneamiento y salud.</td></tr>
<tr><td>Renovación Popular</td><td>Lourdes Alcorta cuestionó un gasto de S/ 11 millones en equipos para la misa del papa y pidió más control de la Contraloría. Absalón Vásquez pidió revertir un recorte de S/ 22 millones a la Universidad Agraria. Katherine Ampuero criticó recortes frente a El Niño. Francisco Calisto pidió autorizar S/ 482 millones de deuda para un submarino peruano.</td></tr>
<tr><td>Partido Cívico Obras</td><td>Daniel Barragán pidió atender demandas laborales de Reniec y Sunat y seguir el pase de CAS a 728 en el Ministerio Público. Francisco Gagó pidió agua y alcantarillado en Pedregal, Pueblo Nuevo y Chihuahua (Buenos Aires, Morropón, Piura).</td></tr>
</tbody></table></div>
<h2>Qué se pidió para Piura</h2>
<ul class="clean">
<li><strong>Carmela Paucará</strong> (diputada, Fuerza Popular): partidas para reactivar obras paralizadas en la sierra de Piura.</li>
<li><strong>Miguel Huamán</strong> (diputado, Partido del Buen Gobierno): terminar los puestos de salud de Ayabaca, Huancabamba, Huarmaca y Los Algarrobos, previstos tras el Niño Costero de 2017.</li>
<li><strong>Henry Albañil</strong> (diputado, Partido Cívico Obras): recursos para titular a 27 docentes de la Universidad Nacional de Piura (Ley 32618).</li>
<li><strong>Ernesto Zunini</strong> (diputado, Juntos por el Perú): nombramiento de docentes de la Universidad de Piura y renovar la autorización para financiar servicios en centros poblados.</li>
<li><strong>Francisco Gagó</strong> (Partido Cívico Obras): agua y alcantarillado en Pedregal, Pueblo Nuevo y Chihuahua, distrito de Buenos Aires (Morropón).</li>
</ul>
<h2>Cifras que se citaron y no coinciden</h2>
<p>Los legisladores citaron cifras distintas sobre los mismos sectores. Por ejemplo, para salud se mencionaron una reducción de S/ 608 millones, de 10%, de 3% y de 2% (S/ 679 millones), y para Defensa, aumentos de 21% y de 28.5%. Son afirmaciones de cada parlamentario y no se han verificado contra el texto del dictamen. Para comparar, usa el <a href="~/explica/presupuesto-publico-2027-que-es-como-se-aprueba-y-que-incluye.html">resumen del dictamen</a>.</p>
<h2>Cómo terminó la sesión</h2>
<p>Según el Congreso, el Pleno pasó a cuarto intermedio a pedido de la presidencia de la Comisión Bicameral de Presupuesto, para evaluar los pedidos de senadores y diputados. Se reanuda el viernes 20 de noviembre a las 4:00 p. m. para avanzar en un texto sustitutorio de los dictámenes. Según Andina, ese día habrá una intervención final de la Presidencia del Consejo de Ministros y la votación; la nota no precisa la hora. No hubo votación el 19 de noviembre.</p>
<h2>Y César Revilla</h2>
<p>César Revilla intervino por dos minutos: <a href="~/explica/cesar-revilla-pleno-19-noviembre-2026-propuestas-presupuesto-2027.html">estas fueron sus propuestas para el Presupuesto 2027</a>. La nota del Congreso sobre los diputados no lo menciona, pero el video oficial de la sesión sí lo registra. Su agenda del día está en <a href="~/explica/agenda-19-noviembre-2026-canal-n-liga-corea-pleno-presupuesto.html">Agenda del 19 de noviembre</a>. Puedes ver la sesión completa en <a href="~/en-vivo.html">En vivo</a>.</p>
<p class="upd">Resumen elaborado a partir de dos notas oficiales del Congreso y de Andina. Los nombres y pedidos son los que esas notas recogen; no es una transcripción. Para la sesión completa, usa el video del canal oficial del Congreso.</p>""",
         faq=[("¿De qué se habló en el Pleno del 19 de noviembre de 2026?",
               "Del Presupuesto 2027, la Ley de Equilibrio Financiero y la Ley de Endeudamiento. Senadores y diputados pidieron obras de agua, salud y educación, derechos laborales y más control del gasto."),
              ("¿Qué dijo Fuerza Popular en el debate del Presupuesto 2027?",
               "Según el Congreso, sus parlamentarios pidieron obras en sus regiones, como agua y desagüe en el sur, movilidad en el Callao y obras paralizadas en la sierra de Piura. Javier Castro habló de un ahorro de S/ 700 millones para obras."),
              ("¿Qué criticaron Juntos por el Perú, el Partido del Buen Gobierno y Renovación Popular?",
               "Cuestionaron recortes en salud, vivienda, saneamiento y educación, la distribución regional del gasto y algunos gastos puntuales. Cada parlamentario citó sus propias cifras."),
              ("¿Qué se pidió para Piura?",
               "Reactivar obras en la sierra, terminar puestos de salud en Ayabaca, Huancabamba, Huarmaca y Los Algarrobos, titular docentes de la Universidad Nacional de Piura y financiar agua y alcantarillado en Buenos Aires (Morropón)."),
              ("¿Se votó el Presupuesto 2027 el 19 de noviembre?",
               "No. La sesión pasó a cuarto intermedio y continúa el 20 de noviembre a las 4:00 p. m., según el Congreso."),
              ("¿Dónde puedo ver la sesión completa?",
               "En la página En vivo de este sitio, que incrusta la transmisión oficial del canal de YouTube del Congreso.")],
         keys=["congdip1119", "congsen1119", "congre1119", "andina1119"]),
    dict(slug="pleno-26-noviembre-2026-que-se-dijo-camara-de-diputados", tema="congreso-y-politica", iso="2026-11-26",
         h1="Pleno de Diputados del 26 de noviembre de 2026: de qué se habló y qué dijo cada bancada",
         seo="Pleno del 26-nov: qué dijo cada bancada",
         desc="Resumen con fuentes del Pleno de Diputados del 26 de noviembre de 2026: canciller Espá, dictámenes aprobados, votos y qué dijo cada bancada.",
         resumen="El 26 de noviembre de 2026 el Pleno de Diputados acordó invitar al canciller Espá y aprobó dictámenes sobre metales pesados, talento joven, un distrito en Amazonas y armas.",
         card="De qué se habló, votos y qué dijo cada bancada.",
         html='<h2>En pocas palabras</h2>\n<p>El jueves 26 de noviembre de 2026 sesionó el Pleno de la Cámara de Diputados, conducido por su presidente, Óscar Reto Otero. Según la agenda del Congreso, la sesión empezó a las 11:00 a. m. Las notas oficiales recogen un minuto de silencio por las víctimas del dengue, la decisión de invitar al canciller Carlos Espá y la aprobación de cuatro dictámenes: metales pesados, talento joven, el distrito de Tuyankuwas y la entrega voluntaria de armas. En la agenda del Congreso de ese día no figura una sesión del Pleno del Senado.</p>\n<h2>Los temas de la sesión</h2>\n<ul class="clean">\n<li><strong>Dengue:</strong> se guardó un minuto de silencio por las víctimas. Según la nota, los casos aumentan por el fenómeno El Niño, sobre todo en el norte.</li>\n<li><strong>Canciller Carlos Espá:</strong> el Pleno acordó invitarlo para que informe sobre los compromisos de Perú en el «Escudo de las Américas» y sobre la organización de la visita del papa León XIV. Votaron 70 a favor, 40 en contra y 1 abstención. Antes, la moción 1105-2026-2031-CD se admitió a debate con 71 votos a favor, 39 en contra y 2 abstenciones.</li>\n<li><strong>Metales pesados:</strong> aprobado por unanimidad, con 107 votos, el dictamen que modifica la Ley 31189 para articular la vigilancia en salud. Pasa al Senado.</li>\n<li><strong>Talento joven:</strong> aprobado por unanimidad, con 104 votos, el dictamen que da una bonificación de 10 % en concursos públicos a egresados de cursos y programas del Estado, con vigencia temporal de tres años.</li>\n<li><strong>Distrito de Tuyankuwas:</strong> aprobada por unanimidad, con 107 votos, la creación del distrito en la provincia de Bagua (Amazonas).</li>\n<li><strong>Armas de fuego:</strong> aprobado con 101 votos a favor, 0 en contra y 1 abstención el dictamen que promueve la entrega voluntaria de armas ilegales o irregulares. Pasa al Senado.</li>\n</ul>\n<h2>Qué dijo cada bancada: diputados</h2>\n<p>Solo se incluyen las intervenciones que las notas del Congreso recogen. Varias notas no indican la bancada de quien habla; en esos casos se dice así y no se infiere.</p>\n<div class="tablewrap"><table>\n<thead><tr><th>Bancada</th><th>Qué plantearon (según el Congreso)</th></tr></thead>\n<tbody>\n<tr><td>Fuerza Popular</td><td>César Revilla defendió el «Escudo de las Américas» como cooperación contra el narcoterrorismo, el lavado de activos y el crimen organizado. Dijo que la Cancillería aún no ha pagado por la misa de la visita papal y pidió centrar la fiscalización en hechos y responsabilidades. Mery Infantes intervino en el debate del distrito de Tuyankuwas; la nota no resume lo que dijo.</td></tr>\n<tr><td>Juntos por el Perú</td><td>Daniel Varas lamentó 9 fallecidos por dengue en Áncash y pidió que el minuto de silencio sirva también para exigir acción a las autoridades. César Tito pidió rendición de cuentas por la misa en Las Palmas, que según él superó S/ 11 millones, y cuestionó la coordinación con Estados Unidos. Haydee Poma es autora de la iniciativa sobre metales pesados. Jacqueline Tapullima, autora del dictamen de talento joven, dijo que el Estado forma jóvenes y luego los deja ir y que la medida no genera gasto público. Aydé Poma intervino sobre Tuyankuwas.</td></tr>\n<tr><td>Partido del Buen Gobierno</td><td>Nery Fernández pidió documentos del «Escudo de las Américas», si alcanza al puerto de Chancay o a recursos pesqueros, y el costo y las contrataciones de la visita del papa. Miguel Huamán, presidente de la Comisión de Salud, dijo que, identificada una población expuesta a metales pesados, las entidades deben actuar de inmediato sobre la fuente. Romina Uribe intervino sobre Tuyankuwas.</td></tr>\n<tr><td>Renovación Popular</td><td>Frank Krklec pidió un informe sobre empresas contratadas, pagos y responsabilidades por la visita papal. Gustavo Segura, presidente de la Comisión de Defensa Nacional y Orden Interno, dijo que la entrega de armas se haría con incentivos y procedimientos seguros, y que el Estado debe prevenir el delito. José Baella, autor de una de las dos iniciativas, dijo que retirar armas antes de que se usen es prevenir delitos. Carlos Yalta propuso una ficha territorial de exposición y riesgos en el dictamen de metales pesados. Paola Martínez sustentó el dictamen de Tuyankuwas.</td></tr>\n<tr><td>Partido Cívico Obras</td><td>Andrea Medina destacó la visita papal y pidió evaluar las fallas de la ceremonia. Juan Cabrera anunció su respaldo a la creación del distrito de Tuyankuwas.</td></tr>\n<tr><td>Ahora Nación</td><td>Jair Manrique pidió precisar los plazos para la invitación al canciller y para una eventual interpelación o censura. José Marcelo Salazar anunció su voto a favor de Tuyankuwas.</td></tr>\n<tr><td>Bancada que la nota no indica</td><td>Rossana Alayza dijo que la invitación es fiscalización y pidió explicar contrataciones y el despliegue policial en la base Las Palmas. Cecilia Chacón respaldó la facultad del Pleno y dijo que la visita papal generó un impacto económico de S/ 680 millones. Indira Huilca pidió información sobre los mecanismos de revisión de inversiones y cómo se atendieron advertencias de la Contraloría. Ernesto Zunini respaldó la moción, consideró que correspondía interpelación y pidió aclarar si el «Escudo» es un tratado. Christian Aranda destacó actividades papales en Lambayeque, Cusco y Ucayali y pidió explicar fallas de pantallas, sonido y cableado en Lima.</td></tr>\n</tbody></table></div>\n<h2>Senadores</h2>\n<p>Las fuentes consultadas no recogen ninguna sesión del Pleno del Senado el 26 de noviembre, por eso no hay tabla de senadores.</p>\n<h2>Qué se pidió para Piura</h2>\n<p>Las notas no recogen pedidos específicos para Piura en esta sesión. Piura aparece solo en una cifra del Centro Nacional de Epidemiología (CDC), citada en la nota sobre metales pesados: Piura, Tacna e Ica reúnen 42 % de las notificaciones, de un total de 20 441 personas expuestas en 221 distritos hasta la semana epidemiológica 38 de 2026.</p>\n<h2>Cifras citadas que no coinciden</h2>\n<p>Sobre la visita del papa se dijeron cosas distintas: César Tito habló de una misa que, según él, superó S/ 11 millones; César Revilla dijo que la Cancillería aún no ha pagado por la misa; y Cecilia Chacón citó un impacto económico de S/ 680 millones. Son afirmaciones de cada diputado y no se han verificado por separado.</p>\n<h2>Cómo terminó la sesión</h2>\n<p>Las notas recogen las votaciones de arriba. No indican si hubo cuarto intermedio ni cuándo es la próxima sesión del Pleno. La última nota del Pleno publicada ese día es la de armas de fuego, de las 6:47 p. m.</p>\n<h2>Y César Revilla</h2>\n<p>Según la nota del Congreso sobre el canciller, César Revilla (Fuerza Popular) intervino en ese debate, con el contenido resumido arriba. Las demás notas del Pleno de ese día no lo mencionan. Su agenda y sus propuestas anteriores están en <a href="~/explica/cesar-revilla-pleno-19-noviembre-2026-propuestas-presupuesto-2027.html">sus propuestas para el Presupuesto 2027</a>. Puedes ver el Pleno en <a href="~/en-vivo.html">En vivo</a>.</p>\n<p class="upd">Resumen elaborado a partir de seis notas oficiales del Congreso y de su agenda. Los nombres y pedidos son los que esas notas recogen; no es una transcripción. Para la sesión completa, usa el video del canal oficial del Congreso.</p>',
         faq=[('¿De qué se habló en el Pleno del 26 de noviembre de 2026?', 'Según el Congreso, hubo un minuto de silencio por las víctimas del dengue, se acordó invitar al canciller Carlos Espá por el «Escudo de las Américas» y la visita del papa, y se aprobaron dictámenes sobre metales pesados, talento joven, el distrito de Tuyankuwas y la entrega voluntaria de armas.'), ('¿Qué dijo César Revilla en el Pleno del 26 de noviembre?', 'Según la nota del Congreso, defendió el «Escudo de las Américas» como cooperación contra el narcoterrorismo, el lavado de activos y el crimen organizado, dijo que la Cancillería aún no ha pagado por la misa y pidió centrar la fiscalización en hechos y responsabilidades.'), ('¿Cómo votó el Pleno la invitación al canciller?', '70 votos a favor, 40 en contra y 1 abstención, según el Congreso.'), ('¿Hubo sesión del Senado el 26 de noviembre de 2026?', 'Las fuentes consultadas no recogen una sesión del Pleno del Senado ese día; sí hubo comisiones del Senado.'), ('¿Se pidió algo para Piura?', 'Las notas no recogen pedidos específicos para Piura. Piura solo aparece en una cifra del CDC sobre exposición a metales pesados.')],
         keys=['dip1126dengue', 'dip1126canc', 'dip1126metal', 'dip1126talento', 'dip1126distrito', 'dip1126armas', 'congagenda1126']),
    dict(slug="pleno-27-noviembre-2026-que-se-dijo-senado-emergencias-y-exoneraciones", tema="congreso-y-politica", iso="2026-11-27",
         h1="Pleno del Senado del 27 de noviembre de 2026: de qué se habló y qué dijo cada bancada",
         seo="Senado 27-nov: qué dijo cada bancada",
         desc="Resumen con fuentes de la sesión del Pleno del Senado del 27 de noviembre de 2026: emergencias, exoneraciones, donaciones, artistas y qué dijo cada bancada.",
         resumen="El 27 de noviembre de 2026 el Pleno del Senado autorizó prorrogar las emergencias en Pataz y Loreto, prorrogó exoneraciones del Impuesto a la Renta y derogó la ley del colegio de artistas, según el Congreso.",
         card="Emergencias, exoneraciones y qué dijo cada bancada.",
         html="""<h2>En pocas palabras</h2>
<p>El viernes 27 de noviembre de 2026 sesionó el Pleno del Senado, convocado a las 10:00 h. Según las notas del Congreso, los senadores autorizaron prorrogar por 60 días los estados de emergencia en Pataz y en cinco distritos fronterizos de Loreto, prorrogaron hasta 2029 las exoneraciones del artículo 19 de la Ley del Impuesto a la Renta, aprobaron por unanimidad ampliar las donaciones ante emergencias a los casos de peligro inminente y derogaron por unanimidad la ley que creó el Colegio Profesional de Artistas del Perú. Las notas consultadas no informan el resultado de la solicitud de viaje de la presidenta a Colombia, que figuraba en la agenda, ni si hubo cuarto intermedio.</p>
<p>Hoy no encontramos notas oficiales de una sesión del Pleno de la Cámara de Diputados. Las de diputados publicadas el 27 de noviembre no indican la fecha de su sesión; el Pleno de Diputados sesionó el jueves 26 y su resumen está en <a href="~/explica/pleno-26-noviembre-2026-que-se-dijo-camara-de-diputados.html">Pleno de Diputados del 26 de noviembre</a>.</p>
<h2>Los temas que más se repitieron</h2>
<ul class="clean">
<li><strong>Estados de emergencia:</strong> varios senadores criticaron las prórrogas sucesivas y pidieron informes y la presencia de ministros; otros las defendieron para no dejar sin protección a las zonas.</li>
<li><strong>Libertad de creación artística:</strong> casi todas las bancadas que hablaron respaldaron derogar la ley del colegio de artistas y pidieron mejores condiciones laborales y seguridad social para el sector.</li>
<li><strong>Beneficios tributarios y emergencias:</strong> el debate sobre exoneraciones y donaciones giró en torno a condiciones de cumplimiento, transparencia y apoyo ante El Niño.</li>
</ul>
<h2>Qué dijo cada bancada: senadores</h2>
<p>Las notas del Congreso solo recogen las intervenciones que se resumen abajo; no son una lista completa de quienes hablaron. La nota sobre las exoneraciones solo atribuye la intervención de quien sustentó el dictamen.</p>
<div class="tablewrap"><table>
<thead><tr><th>Bancada</th><th>Qué plantearon (según el Congreso)</th></tr></thead>
<tbody>
<tr><td>Fuerza Popular</td><td>Martha Moyano respondió, sobre las emergencias, que las solicitudes del Ejecutivo llegan con informes que pueden leerse y cuestionarse; sobre los artistas, dijo que la derogación corrige una decisión que ignoró las formas de aprendizaje artístico. Carlos Mesía defendió la libertad de creación. Rafael Yamashiro dijo que la colegiación se justifica en profesiones vinculadas a la seguridad, pero que condicionar el arte al título afectaría la libertad de expresión. Jacques Rodrich anunció su apoyo al dictamen de donaciones.</td></tr>
<tr><td>Ahora Nación</td><td>Ruth Luque pidió que la Junta de Portavoces acuerde citar al premier y criticó las prórrogas sucesivas como única respuesta. Mirtha Vásquez dijo que la estrategia en Pataz no funciona, citó cifras de homicidios (32 en 2024, 35 en 2025 y 315, según el IPE, según su intervención) y cuestionó que Lima y Callao sigan en emergencia; sobre los artistas, advirtió riesgo de censura y pidió seguridad social y remuneraciones dignas. Alfonso López Chau sustentó los dictámenes de exoneraciones y de donaciones.</td></tr>
<tr><td>Juntos por el Perú</td><td>Hugo Ccahuana reclamó información para evaluar las emergencias y anunció que su bancada votaría a favor de estas dos prórrogas «por última vez»; sobre las donaciones, cuestionó los beneficios tributarios para los donantes y luego anunció su apoyo; sobre los artistas, pidió mecanismos de seguro y jubilación. La nota de los artistas menciona a Andrés Ramos como «colega de bancada» de Ccahuana y recoge su pedido de más presupuesto para cultura y formación artística.</td></tr>
<tr><td>Partido del Buen Gobierno</td><td>Norma Bonifaz dijo que no hay informes de avances en Pataz y pidió convocar a los ministros del Interior y de Defensa. Susana Matute, presidenta de la comisión que vio el tema, sustentó la derogación de la ley del colegio de artistas: dijo que exigir título deja fuera a artistas populares y autodidactas y que la comisión organizadora nunca se instaló. La nota menciona a Jorge Gavidia como «colega de bancada» de Matute, con su respaldo y una propuesta de marco legal para industrias creativas.</td></tr>
<tr><td>Renovación Popular</td><td>Lourdes Alcorta respaldó derogar la ley de artistas y pidió preservar el nombre histórico del Conservatorio Nacional de Música; en el debate de donaciones dijo que, por la emergencia en Piura y Tumbes, debía pasarse a votación.</td></tr>
<tr><td>Partido Cívico Obras</td><td>Walter Gago defendió las prórrogas para no dejar desamparadas esas zonas y dijo que la emergencia debe ser la excepción; sobre los artistas, dijo que exigir títulos pondría barreras. Roger Astucuri anunció apoyo al dictamen de donaciones.</td></tr>
</tbody></table></div>
<h2>Votaciones que informan las notas</h2>
<ul class="clean">
<li><strong>Emergencia en Pataz (La Libertad):</strong> 46 votos a favor, 1 en contra y ninguna abstención.</li>
<li><strong>Emergencia en Putumayo, Mariscal Ramón Castilla, Torres Causana y Napo (Loreto):</strong> 45 a favor, ninguno en contra y 1 abstención.</li>
<li><strong>Exoneraciones del artículo 19 (Ley del Impuesto a la Renta):</strong> 38 a favor, 10 en contra y 2 abstenciones. Prorroga las exoneraciones por tres años, hasta 2029, y crea una declaración jurada informativa anual.</li>
<li><strong>Donaciones ante emergencias (Ley 30498):</strong> unanimidad; la nota no da cifras.</li>
<li><strong>Derogar la Ley 32645 del Colegio Profesional de Artistas:</strong> unanimidad; la nota no da cifras.</li>
</ul>
<h2>Qué se pidió para Piura</h2>
<p>Según las notas, la única mención a Piura fue la de la senadora Lourdes Alcorta (Renovación Popular), que citó la emergencia en Piura y Tumbes al pedir votar el dictamen de donaciones ante emergencias. Las notas no registran otros pedidos para Piura.</p>
<h2>Cifras que se citaron</h2>
<p>En el debate de Pataz, la senadora Mirtha Vásquez citó cifras de homicidios (32 en 2024, 35 en 2025 y 315 según el IPE) y, sobre los artistas, se citaron porcentajes de formación de los trabajadores de la cultura (43,4 % por tradición familiar o comunal y 42 % autodidactas). Son afirmaciones de quienes las dijeron y no las hemos verificado. Para exoneraciones, el sustentante citó datos de la Sunat (más de 16 700 entidades sin declarar), que también son suyos y no se contrastaron.</p>
<h2>Cómo terminó la sesión</h2>
<p>Las notas consultadas informan los resultados de los cinco temas de arriba. No indican si hubo cuarto intermedio, cuándo es la próxima sesión del Pleno del Senado ni el resultado de la solicitud de autorización de viaje de la presidenta a Barranquilla (Colombia) el 3 de diciembre, que la agenda anunciaba para esta sesión. Tampoco indican el número de la sesión.</p>
<h2>Y César Revilla</h2>
<p>César Revilla es diputado por Piura (Fuerza Popular), por lo que no integra el Senado. Las notas del Pleno del Senado del 27 de noviembre no lo mencionan. Si quieres seguir sus intervenciones en el Pleno de la Cámara de Diputados, mira <a href="~/en-vivo.html">En vivo</a>.</p>
<p class="upd">Resumen elaborado solo a partir de notas oficiales del Congreso; no es una transcripción. Algunos apellidos aparecen escritos de forma distinta entre notas (Gago/Gafo, Yamashiro/Yasmashiro); aquí se usa una sola grafía. Cuando una nota no indica la bancada, se dice así.</p>""",
         faq=[("¿De qué se habló en el Pleno del Senado del 27 de noviembre de 2026?",
               "De las prórrogas de estados de emergencia en Pataz y Loreto, las exoneraciones del artículo 19 del Impuesto a la Renta, las donaciones ante emergencias y la derogación de la ley del Colegio Profesional de Artistas, según el Congreso."),
              ("¿Cómo votó el Senado la emergencia en Pataz?",
               "Según el Congreso, 46 votos a favor, 1 en contra y ninguna abstención. Para las provincias de Loreto fueron 45 a favor, ninguno en contra y 1 abstención."),
              ("¿Se aprobó el viaje de la presidenta a Colombia?",
               "Las notas consultadas no informan el resultado. La agenda anunciaba que el Pleno vería la solicitud el 27 de noviembre."),
              ("¿Intervino César Revilla?",
               "Las notas del Pleno del Senado no lo mencionan. Él es diputado, no senador."),
              ("¿Dónde puedo ver las sesiones?",
               "En la página En vivo de este sitio, que incrusta transmisiones del canal oficial de YouTube del Congreso.")],
         keys=["agsen1127", "sen1127pataz", "sen1125viaje", "sen1127artistas", "sen1127renta", "sen1127donac"]),
    dict(slug="noveno-retiro-afp-2026-en-que-va-el-proyecto-de-4-uit", tema="economia-y-empleo", iso="2026-11-20",
         h1="Noveno retiro de AFP 2026: en qué va el proyecto de hasta 4 UIT (S/ 22,000)",
         seo="Noveno retiro AFP 2026: en qué va",
         desc="Estado del proyecto de nuevo retiro de AFP de hasta 4 UIT (S/ 22,000): quién lo presentó, en qué comisión está, qué falta y cuándo podría debatirse.",
         resumen="El proyecto de un noveno retiro de AFP de hasta S/ 22,000 está en la Comisión de Economía, sin dictamen y sin fecha de debate, según La República (10 de noviembre de 2026).",
         card="En qué comisión está, qué falta y quién lo propone.",
         html="""<h2>En qué va</h2>
<p>Según La República (10 de noviembre de 2026), el proyecto de ley 00469-2026-2031-CD, de la diputada Catherin Palomino (Juntos por el Perú), ingresó el 1 de octubre y pasó al día siguiente a la Comisión de Economía. Al 10 de noviembre no tenía dictamen ni fecha de debate.</p>
<h2>Qué propone</h2>
<ul class="clean">
<li><strong>Monto:</strong> hasta 4 UIT, equivalentes a S/ 22,000.</li>
<li><strong>Cuotas:</strong> cuatro desembolsos de hasta S/ 5,500, con 30 días calendario entre cada uno.</li>
<li><strong>Plazo para pedirlo:</strong> 90 días para presentar la solicitud.</li>
<li><strong>Desistimiento:</strong> se podría desistir una sola vez, avisando a la AFP con al menos 10 días de anticipación.</li>
</ul>
<h2>Qué falta para que se apruebe</h2>
<ol class="clean">
<li><strong>Opiniones de las entidades.</strong> El 13 de octubre la comisión pidió su opinión al MEF, la SBS, el BCRP, la SMV, el Ministerio de Justicia y Cenepred. El plazo inicial de 15 días venció el 9 de noviembre y la nota no informa que alguna entidad haya enviado su opinión.</li>
<li><strong>Sustentación y dictamen.</strong> La autora sustenta el proyecto en la comisión y esta vota un dictamen, que puede recomendar aprobar o archivar.</li>
<li><strong>Cámara de Diputados y Senado.</strong> Si lo aprueba Diputados, pasa a la Comisión de Economía del Senado y luego al Pleno del Senado.</li>
<li><strong>Poder Ejecutivo.</strong> El Gobierno puede promulgarlo u observarlo. Si lo observa, el Congreso puede aprobarlo por insistencia.</li>
</ol>
<h2>Qué han dicho el Gobierno y el BCRP</h2>
<p>Según La República, el ministro de Economía, Elmer Cuba, rechazó la propuesta en una entrevista. Según Infobae (28 de octubre), el BCRP ha dicho que no ve sentido en la medida.</p>
<h2>Cuidado con las noticias falsas</h2>
<p>Hasta la fecha de las fuentes citadas, ningún retiro nuevo está aprobado. Si ves anuncios con fechas para cobrar, verifica en el portal del Congreso y en la página de tu AFP antes de dar datos personales o pagar a terceros.</p>
<h2>Y César Revilla</h2>
<p>Las notas consultadas no mencionan a César Revilla en este trámite. En 2024, la Comisión de Economía que presidía aprobó el retiro de hasta 4 UIT que hoy es la Ley 32002: <a href="~/gestion/retiro-afp-2024-ley-32002.html">lee cómo fue</a>.</p>
<p class="upd">Estado según las fuentes del 28 de octubre y del 10 de noviembre de 2026. Puede haber cambiado; confirma en el <a href="https://www.congreso.gob.pe/" rel="noopener" target="_blank">portal del Congreso</a>.</p>""",
         faq=[("¿Hay un nuevo retiro de AFP aprobado en 2026?",
               "No. Según La República (10 de noviembre de 2026), el proyecto de hasta 4 UIT sigue en la Comisión de Economía, sin dictamen ni fecha de debate."),
              ("¿De cuánto sería el noveno retiro de AFP?",
               "Hasta 4 UIT (S/ 22,000), en cuatro desembolsos de hasta S/ 5,500 cada 30 días, según el proyecto."),
              ("¿Quién presentó el proyecto de nuevo retiro de AFP?",
               "La diputada Catherin Palomino, de Juntos por el Perú, el 1 de octubre de 2026 (proyecto 00469-2026-2031-CD)."),
              ("¿Qué falta para que se apruebe un nuevo retiro de AFP?",
               "Las opiniones de las entidades consultadas, un dictamen favorable de la Comisión de Economía, la aprobación de Diputados y del Senado y la promulgación del Ejecutivo.")],
         keys=["larep1110", "infobae1028"]),
    dict(slug="cesar-revilla-viaja-a-piura-por-las-lluvias-24-noviembre-2026", tema="clima-y-desastres", iso="2026-11-24",
         h1="César Revilla viaja a Piura con el presidente del Consejo de Ministros por las lluvias (24 de noviembre de 2026)",
         seo="César Revilla viaja a Piura por las lluvias",
         desc="César Revilla anunció el 24 de noviembre de 2026 que viaja a Piura con el presidente del Consejo de Ministros para gestionar ayuda por las lluvias.",
         resumen="El 24 de noviembre de 2026 a las 4:50 a. m., César Revilla anunció en un video que viaja a Piura junto al presidente del Consejo de Ministros y el diputado Albañil para gestionar ayuda en las zonas más afectadas por las lluvias.",
         card="Qué anunció, el contexto de emergencia y qué falta confirmar.",
         html="""<h2>En pocas palabras</h2>
<p>El 24 de noviembre de 2026, a las 4:50 a. m., César Revilla publicó un video en su Facebook. En él dice que viaja a Piura para gestionar toda la ayuda posible en las zonas más afectadas por las lluvias, junto al presidente del Consejo de Ministros y el diputado Albañil.</p>
<h2>Qué dijo César Revilla</h2>
<p>El texto que acompaña el video dice: «Vamos a Piura para gestionar toda la ayuda posible en las zonas más afectadas por las lluvias. Lo hacemos junto al Presidente del Consejo de Ministros y el diputado Albañil. Tenemos que estar siempre en la cancha». Usa las etiquetas #Lluvias, #Piura, #PeruResponde y #fen.</p>
<h2>Contexto: emergencia por El Niño</h2>
<p>Según Infobae (3 de noviembre de 2026), el Gobierno declaró por 60 días el estado de emergencia, mediante el Decreto Supremo 149-2026-PCM, en distritos de varias regiones, entre ellas Piura, por peligro inminente ante lluvias intensas asociadas al Fenómeno El Niño 2026-2027.</p>
<h2>Qué falta confirmar</h2>
<p>Esta página se basa en lo que César Revilla publicó en su propio Facebook. Todavía no incluye notas de prensa ni comunicados de la PCM sobre la visita: cuando se publiquen, se sumarán aquí con su fuente, junto con las acciones que se anuncien. Esta página no afirma resultados de la visita.</p>
<h2>Más sobre este tema</h2>
<p>Mira la galería <a href="~/revilla-en-el-fen.html">Revilla en el FEN</a>. Lee también <a href="~/guias/cesar-revilla-fenomeno-el-nino.html">César Revilla y el Fenómeno El Niño</a> y el <a href="~/temas/lluvias-y-drenaje.html">tema de lluvias y drenaje en Piura</a>.</p>
<p class="upd">Información del 24 de noviembre de 2026, según las fuentes citadas. Puede haber cambiado.</p>""",
         faq=[("¿Adónde viaja César Revilla el 24 de noviembre de 2026?",
               "A Piura, para gestionar ayuda en las zonas más afectadas por las lluvias, según el video que publicó en su Facebook ese día."),
              ("¿Con quién viaja César Revilla a Piura?",
               "Con el presidente del Consejo de Ministros y el diputado Albañil, según el mismo video."),
              ("¿Piura está en emergencia por lluvias?",
               "Sí: según Infobae (3 de noviembre de 2026), el Decreto Supremo 149-2026-PCM declaró por 60 días el estado de emergencia en distritos de varias regiones, entre ellas Piura, por peligro ante lluvias asociadas a El Niño.")],
         keys=["fbreel1124", "infobae1103"]),
    dict(slug="lluvias-en-piura-que-hacer-y-telefonos-de-emergencia", tema="clima-y-desastres", iso="2026-11-24",
         h1="Lluvias en Piura: qué hacer, a quién llamar y dónde informarse (24 de noviembre de 2026)",
         seo="Lluvias en Piura: qué hacer y a quién llamar",
         desc="Guía con fuentes oficiales para las lluvias en Piura: qué hacer antes y durante, teléfonos de emergencia y dónde ver los avisos de Senamhi e Indeci.",
         resumen="Piura está en estado de emergencia por peligro de lluvias (DS 149-2026-PCM, 65 distritos) y se esperan lluvias fuertes. Esta guía reúne las precauciones de Indeci, los teléfonos de emergencia y los canales oficiales donde ver los avisos.",
         card="Precauciones, teléfonos de emergencia y avisos oficiales.",
         html="""<h2>En pocas palabras</h2>
<p>Piura está en estado de emergencia por peligro ante lluvias asociadas al Fenómeno El Niño. Según Norte Sostenible (3 de noviembre de 2026), el Decreto Supremo 149-2026-PCM cubre 65 distritos de las ocho provincias de la región por 60 días. Esta página junta información de fuentes oficiales para que la tengas a mano. No reemplaza las indicaciones de Defensa Civil ni de las autoridades de tu distrito.</p>
<h2>Qué avisó el Estado en los últimos días</h2>
<p>Según Infobae (19 de noviembre de 2026), el boletín 322-2026 del Indeci/COEN puso nivel rojo de peligro por lluvias de intensidad extrema en las provincias piuranas de Ayabaca, Huancabamba, Morropón, Piura, Sullana y Talara, entre las 13:00 del 19 y las 13:00 del 20 de noviembre. El jefe zonal de Senamhi en Piura y Tumbes, Héctor Yauri, advirtió que las lluvias podían repetirse en varios episodios, con mayor presencia en las zonas altas de la cuenca del río Piura, y que el caudal del río podía subir de forma progresiva.</p>
<p>Los avisos cambian cada día. Consulta siempre el más reciente en los canales oficiales de abajo.</p>
<h2>Qué hacer antes</h2>
<p>Estas recomendaciones son del Indeci, según Andina (12 de marzo de 2026):</p>
<ul>
<li>Verifica que tu vivienda esté lejos de zonas con antecedentes de aluviones, huaicos o desbordes.</li>
<li>Ten a mano los números de bomberos, Policía, tu municipalidad, el centro de salud y tus familiares.</li>
<li>Conoce las zonas de seguridad y las rutas de evacuación de tu barrio.</li>
<li>Prepara una mochila de emergencia con agua, alimentos no perecibles, linterna, baterías, radio a pilas y botiquín.</li>
</ul>
<h2>Qué hacer durante</h2>
<ul>
<li>Mantén la calma, atiende las alarmas y sigue las indicaciones de los Comités de Defensa Civil.</li>
<li>Evacúa rápido con tu familia hacia las zonas de seguridad y lleva tu mochila de emergencia.</li>
</ul>
<h2>Qué hacer después</h2>
<ul>
<li>Evita pasar por las zonas por donde discurrió el huaico o la inundación.</li>
<li>Apoya las labores de rescate, limpieza y rehabilitación solo cuando Defensa Civil lo indique.</li>
</ul>
<h2>Teléfonos de emergencia</h2>
<p>Según Infobae (26 de junio de 2026):</p>
<ul>
<li><strong>105</strong>: Policía Nacional.</li>
<li><strong>116</strong>: Bomberos Voluntarios (incendios, accidentes, rescates).</li>
<li><strong>106</strong>: SAMU del Ministerio de Salud (atención médica urgente).</li>
</ul>
<p>Para reportar daños o pedir ayuda por la lluvia, acude también a la oficina de Defensa Civil de tu municipalidad.</p>
<h2>Dónde ver los avisos oficiales</h2>
<ul>
<li><a href="https://www.senamhi.gob.pe/" rel="noopener" target="_blank">Senamhi</a>: pronósticos y avisos meteorológicos.</li>
<li><a href="https://portal.indeci.gob.pe/" rel="noopener" target="_blank">Indeci</a>: alertas, boletines del COEN y recomendaciones.</li>
</ul>
<h2>Lo que hace César Revilla</h2>
<p>El 24 de noviembre de 2026, César Revilla publicó que sobrevoló el río Piura y Chulucanas junto al Premier, ministros y otros diputados para verificar los trabajos de descolmatación, y que coordina la entrega de ayuda a familias afectadas. Es lo que él publicó; esta página no afirma resultados. Mira la galería <a href="~/revilla-en-el-fen.html">Revilla en el FEN</a> y la nota <a href="~/explica/cesar-revilla-viaja-a-piura-por-las-lluvias-24-noviembre-2026.html">César Revilla viaja a Piura por las lluvias</a>.</p>
<p>Más sobre el tema: <a href="~/guias/cesar-revilla-fenomeno-el-nino.html">César Revilla y el Fenómeno El Niño</a> y <a href="~/temas/lluvias-y-drenaje.html">lluvias y drenaje en Piura</a>.</p>
<p class="upd">Información al 24 de noviembre de 2026, según las fuentes citadas. Los avisos y pronósticos cambian: confirma siempre en Senamhi e Indeci.</p>""",
         faq=[("¿Piura está en emergencia por lluvias?",
               "Sí: según Norte Sostenible (3 de noviembre de 2026), el Decreto Supremo 149-2026-PCM declaró por 60 días el estado de emergencia en 65 distritos de Piura por peligro ante lluvias asociadas a El Niño."),
              ("¿Qué debo hacer si hay lluvias fuertes en Piura?",
               "Según el Indeci: mantén la calma, sigue las indicaciones de Defensa Civil, evacúa hacia las zonas de seguridad con tu mochila de emergencia y evita las zonas por donde pasó el huaico o la inundación."),
              ("¿A qué número llamo en una emergencia en Perú?",
               "Según Infobae (26 de junio de 2026): 105 para la Policía, 116 para Bomberos y 106 para el SAMU del Ministerio de Salud."),
              ("¿Dónde veo los avisos de lluvia oficiales?",
               "En los sitios oficiales de Senamhi (senamhi.gob.pe) para pronósticos y de Indeci (portal.indeci.gob.pe) para alertas y boletines.")],
         keys=["infobae1119", "norte1103", "andina0312", "infobae0626", "senamhi", "indeci", "fbreel1124"]),
    dict(slug="pleno-1-diciembre-2026-que-se-dijo-camara-de-diputados", tema="congreso-y-politica", iso="2026-12-01",
         h1="Pleno de Diputados del 1 de diciembre de 2026: de qué se habló y qué dijo cada bancada",
         seo="Pleno del 1-dic: qué dijo cada bancada",
         desc="Resumen con fuentes del Pleno de Diputados del 1 de diciembre de 2026: canciller Espá, Ley 32130, interpelación a Shinno y qué dijo cada bancada.",
         resumen="El 1 de diciembre de 2026 el Pleno de Diputados escuchó al canciller Espá, devolvió a comisión la derogación de la Ley 32130 (60-44-1) y recibió una moción para interpelar a Shinno.",
         card="De qué se habló, votos y qué dijo cada bancada.",
         html='<h2>En pocas palabras</h2>\n<p>El martes 1 de diciembre de 2026 sesionó el Pleno de la Cámara de Diputados. Según la agenda del Congreso, fue la continuación de la sesión del jueves 26 de noviembre y empezó a las 3:00 p. m. Las notas oficiales recogen la exposición del canciller Carlos Espá sobre el «Escudo de las Américas» y la misa de despedida del papa León XIV, el debate posterior de diputados de seis bancadas, el retorno a comisión del dictamen que deroga la Ley 32130 (con 60 votos a favor, 44 en contra y 1 abstención) y la presentación de una moción para interpelar al ministro de Energía y Minas, Guillermo Shinno.</p>\n<h2>Los temas de la sesión</h2>\n<ul class="clean">\n<li><strong>Canciller Espá:</strong> informó, a pedido del Pleno, sobre el «Escudo de las Américas» (que dijo que no es vinculante) y sobre las fallas técnicas y contrataciones de la misa del 16 de noviembre en la Base Aérea Las Palmas.</li>\n<li><strong>Ley 32130:</strong> el Pleno aprobó una cuestión previa para devolver a la Comisión de Justicia el dictamen que propone derogar esa ley, que modifica el Código Procesal Penal sobre la investigación del delito.</li>\n<li><strong>Interpelación a Shinno:</strong> se dio cuenta de la moción 1070, con un pliego de 54 preguntas sobre una transferencia financiera a la ANIN y el cierre de minas de la unidad Florencia-Tucari. No se votó: según la nota, la votación es en la sesión siguiente.</li>\n<li><strong>Agenda:</strong> el Congreso informó que ingresaron nuevos dictámenes a la agenda del Pleno, que los verá desde el jueves 3 de diciembre.</li>\n</ul>\n<h2>El canciller informó: lo que dijo</h2>\n<p>Según la nota del Congreso, Carlos Espá dijo que el «Escudo de las Américas» es un mecanismo de 15 países con tres ejes (seguridad, cooperación económica y coordinación multisectorial), que no es vinculante y que no autoriza operaciones militares ni el ingreso de tropas extranjeras. Sobre la misa, se disculpó con los fieles; dijo que se resolvieron los contratos con Pow Song (audio y video) y Facogem (grupos electrógenos) y que no se otorgó conformidad ni se pagó por esos servicios. Recurrió a la contratación directa porque el Gobierno tuvo 51 días para organizar la visita. Son afirmaciones del canciller; no las hemos verificado por separado.</p>\n<h2>Qué dijo cada bancada: diputados</h2>\n<p>Solo se incluyen las intervenciones que las notas del Congreso recogen, parafraseadas. No hay sesión de senadores en este resumen (ver más abajo).</p>\n<div class="tablewrap"><table>\n<thead><tr><th>Bancada</th><th>Qué plantearon (según el Congreso)</th></tr></thead>\n<tbody>\n<tr><td>Fuerza Popular</td><td>Cecilia Chacón dijo que la citación al canciller es ideológica y defendió el Escudo como herramienta contra el crimen. Karina Beteta dijo que la sesión distrae al ministro de las emergencias por lluvias y dengue en Piura y Huánuco. Javier Castro, sobre la Ley 32130, dijo que derogarla sin precisar artículos sería un error, pues según él solo 13 de sus 33 artículos se refieren a la investigación policial.</td></tr>\n<tr><td>Renovación Popular</td><td>Javier Cipriani respaldó la explicación del canciller y dijo que el tema de la visita debe cerrarse. Frank Krklec calificó las fallas de graves y defendió la citación como fiscalización. Roxana Rocha dijo que el dictamen sobre la Ley 32130 tenía serias deficiencias.</td></tr>\n<tr><td>Ahora Nación</td><td>Indira Huilca dijo que la Cancillería no defiende intereses soberanos y pidió revisar a fondo el presupuesto del sector. José Miguel Marcelo apoyó debatir el Escudo a nivel nacional y dijo que habría sido bueno consultar al Congreso antes de firmarlo. Harvey Colchado dijo que el dictamen sobre la Ley 32130 debía analizarse artículo por artículo.</td></tr>\n<tr><td>Juntos por el Perú</td><td>Ernesto Zunini pidió respetar la fiscalización y cuestionó el enfoque comunicacional del ministerio; sobre la Ley 32130 criticó la norma como autor de la proposición. Analí Márquez apoyó la cooperación contra el narcotráfico, pero rechazó subordinar seguridad, defensa y recursos naturales a intereses de Washington. Catherine Palomino, presidenta de la Comisión de Justicia, sustentó el dictamen y advirtió duplicidad de actuaciones entre fiscales y policías.</td></tr>\n<tr><td>Partido del Buen Gobierno</td><td>Rossana Alayza dijo que las explicaciones del canciller carecen de precisión. Edwin Espinoza rechazó minimizar las fallas de Las Palmas por no haberse pagado y pidió responsabilidad política y administrativa; presentó la cuestión previa sobre la Ley 32130. Nery Fernández dijo que la derogación no resolvería los problemas institucionales de la Policía.</td></tr>\n<tr><td>Partido Cívico Obras</td><td>Raúl Camargo preguntó quién supervisó los preparativos de la visita durante la ausencia del canciller a inicios de noviembre y pidió precisar su fecha de salida a Asia. Juan Cabrera dijo que ningún parlamentario ha visto el texto del Escudo y que, si es vinculante, debe aprobarlo el Congreso. Dina Hancco dijo que modificar la Ley 32130 contribuye a combatir la delincuencia.</td></tr>\n</tbody></table></div>\n<h2>Senadores</h2>\n<p>Las fuentes consultadas no recogen una sesión del Pleno del Senado el 1 de diciembre. La agenda del Congreso muestra una sesión del Pleno del Senado el miércoles 2 de diciembre a las 10:00 a. m. Por eso no hay tabla de senadores.</p>\n<h2>Qué se pidió para Piura</h2>\n<p>Las notas del Pleno no recogen pedidos específicos para Piura. Piura aparece solo cuando Karina Beteta (Fuerza Popular) habló de emergencias por lluvias y dengue en Piura y Huánuco.</p>\n<h2>Cifras citadas</h2>\n<p>Las cifras son de quien las dijo y no se han verificado por separado. El canciller citó unas 1,2 millones de asistentes a la misa, un contrato de audio y video de S/ 8,4 millones, otro de S/ 2,65 millones para grupos electrógenos, S/ 124,6 millones asignados por cinco decretos supremos y un presupuesto de la Cancillería de S/ 82,8 millones, con S/ 4,2 millones devengados (5,13 %) al 30 de noviembre. Raúl Camargo (Partido Cívico Obras) citó gastos de viaje por US$ 54 880,88, sin contar un viaje a Miami. Ernesto Zunini (Juntos por el Perú) dijo que el ministro aparece en 53 de 59 videos de TikTok del sector. Javier Castro (Fuerza Popular) dijo que solo 13 de 33 artículos de la Ley 32130 tratan la investigación policial. Las notas no recogen cifras contrapuestas sobre un mismo dato.</p>\n<h2>Cómo terminó la sesión</h2>\n<p>Votación registrada: la cuestión previa para devolver a comisión la proposición 22/2026-2031-CD fue aprobada con 60 votos a favor, 44 en contra y 1 abstención. La moción de interpelación a Shinno no se votó. Las notas no mencionan un cuarto intermedio. Según El Comercio, el presidente de la Cámara, Óscar Reto, anunció poco antes de levantar la sesión nuevos plenos para el jueves, el viernes 4, el miércoles 9 (el 8 es feriado), el jueves 10 y el viernes 11 de diciembre.</p>\n<h2>Y César Revilla</h2>\n<p>Las notas del Congreso sobre el Pleno de este martes no mencionan una intervención de César Revilla (Fuerza Popular). Sí figura como autor de la proposición 00150-2026-2031-CD, sobre atención de emergencia sin pagos ni documentos previos, que la Comisión de Salud de Diputados aprobó ese mismo día, según otra nota del Congreso (no fue en el Pleno). Su participación del 26 de noviembre está en <a href="~/explica/pleno-26-noviembre-2026-que-se-dijo-camara-de-diputados.html">el resumen de ese Pleno</a>. Puedes ver el Pleno en <a href="~/en-vivo.html">En vivo</a>.</p>\n<p class="upd">Resumen elaborado a partir de notas oficiales del Congreso, de su agenda y de El Comercio. Los nombres y pedidos son los que esas notas recogen; no es una transcripción. Para la sesión completa, usa el video del canal oficial del Congreso.</p>',
         faq=[('¿De qué se habló en el Pleno de Diputados del 1 de diciembre de 2026?', 'Del informe del canciller Carlos Espá sobre el «Escudo de las Américas» y la misa del papa, de la derogación de la Ley 32130 y de una moción para interpelar al ministro Guillermo Shinno, según el Congreso.'), ('¿Qué se votó el 1 de diciembre en el Pleno de Diputados?', 'Una cuestión previa para devolver a comisión el dictamen que deroga la Ley 32130: 60 votos a favor, 44 en contra y 1 abstención. La moción de interpelación a Shinno se dio cuenta, pero no se votó.'), ('¿Qué dijo Fuerza Popular en el Pleno del 1 de diciembre?', 'Según el Congreso, Cecilia Chacón defendió el Escudo de las Américas, Karina Beteta habló de emergencias en Piura y Huánuco y Javier Castro dijo que derogar la Ley 32130 sin precisar artículos sería un error.'), ('¿Se pidió algo para Piura?', 'Las notas no recogen pedidos específicos para Piura. Solo Karina Beteta mencionó emergencias por lluvias y dengue en Piura y Huánuco.'), ('¿Cuándo es la próxima sesión del Pleno de Diputados?', 'Según El Comercio, Óscar Reto anunció plenos para el jueves, el viernes 4, el miércoles 9, el jueves 10 y el viernes 11 de diciembre. El Congreso informó que los nuevos dictámenes se verán desde el jueves 3.')],
         keys=['dip1201agenda', 'dip1201canc', 'dip1201ctrl', 'dip1201ley', 'dip1201shinno', 'dip1201agd', 'dip1201salud', 'elcom1201', 'agsen1202']),
    dict(slug="pleno-2-diciembre-2026-que-se-dijo-senado-reintegro-igv-editoriales", tema="congreso-y-politica", iso="2026-12-02",
         h1="Pleno del Senado del 2 de diciembre de 2026: de qué se habló y qué dijo cada bancada",
         seo="Senado 2-dic: qué dijo cada bancada",
         desc="Resumen con fuentes de la sesión del Pleno del Senado del 2 de diciembre de 2026: reintegro del IGV a editoriales de libros y qué dijo cada bancada.",
         resumen="El 2 de diciembre de 2026 el Pleno del Senado aprobó por unanimidad, con 55 votos, el reintegro del IGV a las editoriales de libros por tres años, según el Congreso.",
         card="Reintegro del IGV a editoriales y qué dijo cada bancada.",
         html='<h2>En pocas palabras</h2>\n<p>El miércoles 2 de diciembre de 2026 sesionó el Pleno del Senado. La agenda del Congreso lo convocó a las 10:00 a. m. y la nota previa del Congreso habla de las 11:00 h; las fuentes no indican a qué hora empezó. Según el Congreso y Andina, los senadores aprobaron por unanimidad, con 55 votos, el dictamen del Proyecto de Ley 26-2026-2031-S, que da por tres años el reintegro del IGV a las editoriales de libros. Las notas consultadas solo informan este tema; la agenda del Congreso no detalla otros puntos en su página y no pudimos leer su PDF.</p>\n<p>Las notas del Congreso que encontramos no recogen una sesión del Pleno de la Cámara de Diputados hoy. El último resumen de diputados está en <a href="~/explica/pleno-1-diciembre-2026-que-se-dijo-camara-de-diputados.html">Pleno de Diputados del 1 de diciembre</a>.</p>\n<h2>Los temas que más se repitieron</h2>\n<ul class="clean">\n<li><strong>Lectura y precio de los libros:</strong> se habló de la lectura como derecho cultural, de la comprensión lectora, de los resultados de la prueba PISA y del precio de los libros, incluidos los escolares.</li>\n<li><strong>Editoriales pequeñas y regionales:</strong> varios senadores pidieron que el beneficio llegue a editoriales independientes y regionales y que se evalúe su efecto en la oferta y los precios.</li>\n<li><strong>Evaluación del beneficio:</strong> se mencionó el informe del Ministerio de Economía y Finanzas, el plazo limitado y la evaluación que prevé el dictamen.</li>\n<li><strong>Lenguas y escritores:</strong> hubo pedidos de promover publicaciones en lenguas indígenas, textos infantiles en distintas lenguas y que los beneficios alcancen también a los escritores.</li>\n</ul>\n<h2>Qué dijo cada bancada: senadores</h2>\n<p>Solo se incluyen las intervenciones que las notas recogen; no es una lista completa de quienes hablaron. Cuando la nota no indica la bancada de quien habla, se dice así y no se infiere.</p>\n<div class="tablewrap"><table>\n<thead><tr><th>Bancada</th><th>Qué plantearon (según el Congreso)</th></tr></thead>\n<tbody>\n<tr><td>Fuerza Popular</td><td>Karla Schaefer saludó la iniciativa y expresó preocupación por los resultados de la prueba PISA. Jacques Rodrich puso énfasis en la comprensión lectora y planteó reducir el beneficio a un año para evaluar su alcance.</td></tr>\n<tr><td>Ahora Nación</td><td>Alfonso López Chau, presidente de la Comisión de Economía, sustentó el dictamen: explicó que las editoriales pagan IGV por sus insumos y no pueden recuperarlo como crédito fiscal porque la venta de libros está exonerada. Mirtha Vásquez pidió más oportunidades para editoriales independientes y regionales y vigilar el efecto del reintegro en el acceso a los libros.</td></tr>\n<tr><td>Juntos por el Perú</td><td>Saul Armacanqui respaldó la propuesta ante el avance de la piratería.</td></tr>\n<tr><td>Partido del Buen Gobierno</td><td>Susana Matute presentó la lectura como derecho cultural y pidió impulsar publicaciones en lenguas indígenas y originarias y fortalecer las bibliotecas públicas.</td></tr>\n<tr><td>Renovación Popular</td><td>Lourdes Alcorta cuestionó el alto precio de los libros, incluidos los escolares, y anunció su voto a favor.</td></tr>\n<tr><td>Partido Cívico Obras</td><td>Juana Ticona pidió identificar las dificultades de las editoriales pequeñas y regionales para acceder al reintegro y evaluar su efecto en la oferta y los precios; también propuso impulsar textos infantiles en distintas lenguas.</td></tr>\n<tr><td>Bancada que la nota no indica</td><td>Ruth Luque recordó la opinión del Ministerio de Economía y Finanzas y que el dictamen fija un plazo y una evaluación. Andrés Ramos pidió que los efectos alcancen también a los escritores y que se promueva la lectura en el hogar, la escuela y la universidad. Hugo Ccahuana anunció su respaldo, pero advirtió que el reintegro por sí solo no garantiza más oferta ni precios más bajos. Daniel Barragán respaldó la medida y propuso que el Estado compre publicaciones recientes para la Biblioteca Nacional del Perú.</td></tr>\n</tbody></table></div>\n<h2>Diputados</h2>\n<p>Las fuentes consultadas no recogen una sesión del Pleno de la Cámara de Diputados el 2 de diciembre, por eso no hay tabla de diputados. El Congreso informó el 1 de diciembre que varios dictámenes ingresaron a la agenda del Pleno de Diputados y El Comercio tituló que su presidente anunció sesiones plenarias para el 4, 9, 10 y 11 de diciembre.</p>\n<h2>Qué se pidió para Piura</h2>\n<p>Las notas no recogen pedidos específicos para Piura en esta sesión; la nota del Congreso dice expresamente que no menciona a Piura.</p>\n<h2>Cifras citadas</h2>\n<p>Las notas del Pleno no recogen cifras citadas por los senadores en el debate. Las cifras del contexto salen de la nota del Congreso sobre el dictamen de la comisión (26 de noviembre): 37 de 495 editoriales que produjeron libros en 2025 usaron el beneficio anterior; los reintegros pasaron de S/ 6,62 millones a S/ 14,20 millones entre 2024 y 2025; y el Ministerio de Economía proyecta un costo fiscal de unos S/ 10,9 millones para 2027. Son datos de esa nota y no los hemos verificado por separado.</p>\n<h2>Cómo terminó la sesión</h2>\n<p>El dictamen se aprobó por unanimidad con 55 votos, según el Congreso; Andina también informa que fue por unanimidad. El dictamen reúne dos iniciativas de la Cámara de Diputados: una del diputado Segundo Castrejón (Partido del Buen Gobierno) y otra del Poder Ejecutivo. El beneficio dura tres años para las editoriales que cumplan los requisitos de la Ley 31893; el anterior venció el 17 de octubre de 2026 y, según Andina, las operaciones entre esa fecha y la entrada en vigor de la nueva ley quedan excluidas. El Ministerio de Cultura, con la Sunat y la Biblioteca Nacional, informará cada 180 días y hará una evaluación integral un año antes del vencimiento. Según la nota previa del Congreso, la Junta de Portavoces fijó 30 minutos de debate y dio por retirada la solicitud de viaje de la presidenta Keiko Fujimori a Barranquilla (Colombia). Las notas consultadas no indican si hubo cuarto intermedio ni cuándo es la próxima sesión del Pleno del Senado.</p>\n<h2>Y César Revilla</h2>\n<p>César Revilla es diputado por Piura (Fuerza Popular), por lo que no integra el Senado. Las notas del Pleno del Senado del 2 de diciembre no lo mencionan. Para seguir sus intervenciones en el Pleno de la Cámara de Diputados, mira <a href="~/en-vivo.html">En vivo</a>.</p>\n<p class="upd">Resumen elaborado a partir de notas oficiales del Congreso y de Andina; no es una transcripción. Para la sesión completa, usa el video del canal oficial del Congreso. Cuando una nota no indica la bancada, se dice así.</p>',
         faq=[('¿De qué se habló en el Pleno del Senado del 2 de diciembre de 2026?', 'Según el Congreso y Andina, del dictamen que da por tres años el reintegro del IGV a las editoriales de libros, que se aprobó por unanimidad con 55 votos.'), ('¿Qué dijo cada bancada?', 'Fuerza Popular, Ahora Nación, Juntos por el Perú, Partido del Buen Gobierno, Renovación Popular y Partido Cívico Obras respaldaron la medida y plantearon temas como PISA, el precio de los libros, las editoriales regionales y la evaluación del beneficio; el detalle está en la tabla de esta página.'), ('¿Intervino César Revilla?', 'Las notas del Pleno del Senado no lo mencionan. Él es diputado, no senador.'), ('¿Se pidió algo para Piura?', 'Las notas no recogen pedidos específicos para Piura.'), ('¿Dónde puedo ver las sesiones?', 'En la página En vivo de este sitio, que incrusta transmisiones del canal oficial de YouTube del Congreso.')],
         keys=['agsen1202', 'sen1201prev', 'sen1202igv', 'sen1202andina', 'sen1126igvcom']),
    dict(slug="pleno-3-diciembre-2026-que-se-dijo-extorsion-incendios", tema="congreso-y-politica", iso="2026-12-03",
         h1="Pleno de Diputados del 3 de diciembre de 2026: de qué se habló y qué dijo cada bancada",
         seo="Pleno del 3-dic: qué dijo cada bancada",
         desc="Resumen con fuentes del Pleno de Diputados del 3 de diciembre de 2026: extorsión, incendios, interpelación a Shinno y qué dijo cada bancada.",
         resumen="El 3 de diciembre de 2026 el Pleno de Diputados aprobó la ley de incendios forestales y nuevas penas contra la extorsión, y admitió la interpelación al ministro Shinno, según el Congreso.",
         card="Extorsión, incendios, votos y qué dijo cada bancada.",
         html='<h2>En pocas palabras</h2>\n<p>El jueves 3 de diciembre de 2026 sesionó el Pleno de la Cámara de Diputados. La agenda del Congreso lo convocó a las 10:00 a. m. Según las notas oficiales, aprobó la ley sobre incendios forestales, nuevas penas contra la extorsión y otros dictámenes, y admitió una moción para interpelar al ministro de Energía y Minas, Guillermo Shinno. Los textos aprobados que tienen trámite en la otra cámara pasan al Senado, según indican varias de esas notas.</p>\n<h2>Los temas que más se repitieron</h2>\n<ul class="clean">\n<li><strong>Extorsión:</strong> penas agravadas cuando afecta al transporte público y un nuevo delito sobre el material usado para extorsionar. Varios diputados pidieron además inteligencia, reforma policial y protección a denunciantes.</li>\n<li><strong>Emergencias y desastres:</strong> incendios forestales, capacidades de gobiernos regionales y locales y el Fenómeno El Niño.</li>\n<li><strong>Gestión y control del Estado:</strong> cooperación con la Policía, ficha pública de contratos y antisoborno en agua y saneamiento.</li>\n<li><strong>Control político:</strong> interpelación a Shinno. El Pleno también dio cuenta de una segunda moción (1246), de diputados de Juntos por el Perú y Ahora Nación, sobre la novena adenda de la concesión de gas natural en Lima y el Callao; según el Congreso, su admisión se vota en la sesión siguiente.</li>\n</ul>\n<h2>Qué dijo cada bancada: diputados</h2>\n<p>Solo se incluyen las intervenciones que las notas del Congreso recogen, parafraseadas; no es una lista completa de quienes hablaron. La nota sobre el FMI no identifica intervenciones.</p>\n<div class="tablewrap"><table>\n<thead><tr><th>Bancada</th><th>Qué plantearon (según el Congreso)</th></tr></thead>\n<tbody>\n<tr><td>Fuerza Popular</td><td>Arturo Alegría sustentó la ley de incendios forestales, de la que es autor; en el debate de gestión del riesgo destacó las reglas para transferir información en los cambios de gestión. María Silupú, autora de una de las propuestas de gestión del riesgo, planteó proteger recursos para alerta temprana, preparación y ayuda humanitaria. Ana Patiño respaldó la especialización de funcionarios y citó el reciente sismo y los incendios en Junín. Karina Beteta ratificó el apoyo de su bancada a las agravantes por extorsión al transporte. Mery Infantes expresó preocupación por los asesinatos de transportistas y por la violencia y contaminación ligadas a la minería ilegal en Amazonas. Javier Castro anunció el apoyo de su bancada a sancionar el material para extorsionar. Pierangeli Dodero resaltó el carácter cultural y conmemorativo de la fecha de Chuquibamba.</td></tr>\n<tr><td>Renovación Popular</td><td>Paola Martínez, presidenta de la Comisión de Modernización, sustentó dictámenes sobre gestión del riesgo, cooperación con la Policía, contratos públicos y antisoborno en saneamiento, y pidió el cuarto intermedio en el de centros poblados. Gustavo Segura planteó exigir especialización previa a funcionarios de gestión del riesgo y advirtió que la extorsión al transporte afecta el empleo y la movilidad. Verónica Yonz defendió la especialización y la formación continua. Aldo Bravo cuestionó fondos de prevención sin ejecutar. Roxana Rocha respaldó la ley de incendios y, como autora, defendió agilizar el cobro de pensiones de alimentos. José Baella, autor de una propuesta, pidió acompañar las penas por extorsión con prevención e inteligencia. Leo De Paz destacó la protección a cobradores y pasajeros. Frank Krklec defendió sanciones más duras y más facultades de investigación policial.</td></tr>\n<tr><td>Juntos por el Perú</td><td>Catherine Palomino, presidenta de la Comisión de Justicia, sustentó las agravantes por extorsión al transporte y el dictamen sobre falsificación de placas. Jesús Pérez pidió que la ley de incendios volviera a comisión, cuestionó su financiamiento y la falta de una opinión clara de MINAM, SERFOR y MIDAGRI, y aclaró que no estaban en contra. Analí Márquez pidió eliminar un numeral sobre protección de tierras afectadas porque, dijo, podría favorecer el cambio de uso de tierras incendiadas. James Holguín relató cobros diarios de cupos en rutas del norte de Lima. César Tito alertó sobre la expansión de los ataques hacia el sur. Svieta Fernández reclamó una reforma policial y protección diaria a los transportistas.</td></tr>\n<tr><td>Partido del Buen Gobierno</td><td>Edgar Gonzales sustentó los dictámenes sobre material para extorsionar y cobro de pensiones de alimentos y, como autor, dijo que un ataque a un chofer también expone a pasajeros y transeúntes. Fernando García propuso la misma pena para los cómplices. Nery Fernández pidió reforzar inteligencia policial, fiscalías especializadas y protección a denunciantes, y defendió como autor la fecha de Chuquibamba. Edwin Espinoza consideró correcto que la propuesta de incendios, aunque urgente, pasara por comisión. Segundo Castrejón sustentó el dictamen de Chuquibamba y Juver Flores agradeció su aprobación (la nota lo identifica como senador). Romina Uribe y Jessica Benítez respaldaron la reforma de alimentos: Uribe recordó la Convención sobre los Derechos del Niño y Benítez pidió vías claras para exigir lo conciliado.</td></tr>\n<tr><td>Ahora Nación</td><td>Harvey Colchado, autor de la propuesta sobre material para extorsionar, dijo que no castiga a víctimas ni a quien solo recibe un mensaje. Ángel Meneses la respaldó como herramienta frente a las amenazas por medios digitales y apoyó reforzar las capacidades regionales y municipales ante El Niño. Freshman Buitrón advirtió que la extorsión obliga a pequeños negocios a reducir horarios y pidió reformas en la Policía. Marleny Arminta respaldó la fecha de Chuquibamba y la reforma de alimentos, y advirtió que algunos procesos duran hasta que los hijos son mayores de edad.</td></tr>\n<tr><td>Partido Cívico Obras</td><td>Juan Cabrera dijo que la ley de incendios ordena al Estado sin crear más burocracia y «cierra la puerta al tráfico de tierras»; sobre extorsión al transporte pidió precisar el alcance para rutas urbanas e interprovinciales y proteger a denunciantes. Raúl Camargo pidió al Ministerio del Interior informar cuántas denuncias son del transporte público y qué rutas son las más afectadas. Luis Masco sustentó la moción para interpelar al ministro Shinno: cuestionó una transferencia a la ANIN y planteó dudas por la vinculación profesional previa del ministro con la empresa Aruntani.</td></tr>\n</tbody></table></div>\n<h2>Senadores</h2>\n<p>Las fuentes consultadas no recogen una sesión del Pleno del Senado el 3 de diciembre, por eso no hay tabla de senadores. La del día anterior está en <a href="~/explica/pleno-2-diciembre-2026-que-se-dijo-senado-reintegro-igv-editoriales.html">Pleno del Senado del 2 de diciembre</a>.</p>\n<h2>Qué se pidió para Piura</h2>\n<p>Las notas consultadas no recogen un pedido específico para Piura. En el debate sobre gestión del riesgo, María Silupú (Fuerza Popular) se refirió a las lluvias del 26 y 27 de noviembre, que según la nota inundaron zonas de Sullana y Piura.</p>\n<h2>Cifras citadas</h2>\n<p>Son afirmaciones de quien las dijo, recogidas por las notas; no las hemos verificado por separado.</p>\n<ul class="clean">\n<li>Incendios: Arturo Alegría citó, según el COEN, 401 emergencias y unas 8600 hectáreas de cobertura natural perdidas hasta el 13 de octubre; según Indeci, 12 fallecidos y 832 personas con quemaduras al 19 de octubre; y para 2024, 1754 incendios, 35 fallecidos y 285 heridos.</li>\n<li>Desastres: Paola Martínez habló de 909 distritos (48,3 %) con riesgo alto o muy alto y de un impacto de El Niño 2026-2027 cercano a S/ 16 000 millones; María Silupú, de que entre 2021 y 2025 se destinaron entre uno y dos soles de cada cien a prevención y atención; Aldo Bravo, de S/ 302 millones sin ejecutar en 2025 en el Programa 0068.</li>\n<li>Extorsión: Harvey Colchado citó 23 000 denuncias, 255 ataques a transportistas y pérdidas anuales de S/ 6000 millones para las microempresas. Catherine Palomino citó 131 microbuses de El Cortijo que dejaron de operar en Trujillo en julio de 2025.</li>\n<li>Policía: Paola Martínez citó, según el Ministerio del Interior, 241 instrumentos de cooperación paralizados.</li>\n<li>Alimentos: Edgar Gonzales citó una revisión de la Defensoría del Pueblo (solo 761 de 1964 sentencias favorables ejecutadas, 38,9 %); Roxana Rocha, según el Poder Judicial, unos 630 000 procesos en ejecución y cerca de 122 000 deudores morosos en 2025.</li>\n<li>Saneamiento: Paola Martínez citó, según la Sunass, una brecha de inversión de unos S/ 138 000 millones en 30 años.</li>\n<li>Interpelación: Luis Masco cuestionó una transferencia de S/ 6 624 555 a la ANIN.</li>\n</ul>\n<p><strong>Cifras que no coinciden:</strong> sobre la votación de la ley de incendios, la nota del Congreso informa 77 votos a favor, 25 en contra y 8 abstenciones; Andina informa 74, 25 y 7. Las fuentes consultadas no explican la diferencia.</p>\n<h2>Cómo terminó la sesión</h2>\n<div class="tablewrap"><table>\n<thead><tr><th>Asunto</th><th>Resultado (según las fuentes)</th></tr></thead>\n<tbody>\n<tr><td>Prevención y gestión de incendios forestales (PL 683)</td><td>Aprobado: 77 a favor, 25 en contra, 8 abstenciones, según el Congreso (Andina informa 74, 25 y 7).</td></tr>\n<tr><td>Agravantes por extorsión al transporte público (PL 46 y 679)</td><td>Aprobado por unanimidad; la nota no da el número. Prevé de 15 a 25 años de prisión, de 25 a 35 con armas o explosivos o si se paraliza el servicio, y cadena perpetua si con esos medios causa muerte o lesiones graves.</td></tr>\n<tr><td>Cooperación de gobiernos regionales y locales con la Policía</td><td>Aprobado por unanimidad, con 110 votos.</td></tr>\n<tr><td>Prevención de desastres en gobiernos regionales y locales (PL 103, 169 y 208)</td><td>Aprobado por unanimidad; la nota no da el número.</td></tr>\n<tr><td>Fecha de fundación histórica de Santa Ana de Chuquibamba (PL 544)</td><td>Aprobado por unanimidad, con 111 votos.</td></tr>\n<tr><td>Ficha pública acumulativa por contrato del Estado (PL 127)</td><td>Aprobado por unanimidad, con 107 votos.</td></tr>\n<tr><td>Cobro de pensiones de alimentos acordadas en conciliación (PL 188)</td><td>Aprobado por unanimidad, con 104 votos.</td></tr>\n<tr><td>Admisión de la interpelación al ministro Shinno (moción 1070)</td><td>Admitida: 50 a favor, 52 en contra, 4 abstenciones. La admisión no requiere mayoría: según el Congreso, se alcanzó el tercio de diputados hábiles que exige el artículo 131 de la Constitución.</td></tr>\n<tr><td>Material destinado a la extorsión (nuevo artículo 200-B del Código Penal)</td><td>Aprobado por unanimidad, con 107 votos. Prevé de 5 a 8 años de prisión.</td></tr>\n<tr><td>Aumento de la cuota del Perú en el FMI (PL 547)</td><td>Aprobado: 82 a favor, 13 en contra, 9 abstenciones.</td></tr>\n<tr><td>Sistemas antisoborno en empresas de agua y saneamiento (PL 76)</td><td>Aprobado: 105 a favor, 0 en contra, 2 abstenciones.</td></tr>\n<tr><td>Falsificación de la placa única nacional de rodaje</td><td>Aprobado por unanimidad, con 104 votos.</td></tr>\n<tr><td>Municipalidades de centros poblados (PL 19)</td><td>En cuarto intermedio, a pedido de Paola Martínez. La nota no dice expresamente que fue en el Pleno.</td></tr>\n</tbody></table></div>\n<p>Diario Correo informó que la sesión se suspendió hasta las 3:00 p. m. Las notas consultadas no indican a qué hora ni cómo se cerró la jornada. Andina informó antes de la sesión que la Junta de Portavoces evaluaba agregar el dictamen que amplía el Reinfo; las notas consultadas no informan que el Pleno lo haya debatido.</p>\n<p><strong>Próximas sesiones:</strong> según Andina, se convocó el Pleno para el viernes 4 de diciembre a las 10:00 a. m. La Junta de Portavoces acordó debatir el miércoles 9 la moción para censurar al canciller Carlos Espá, según el Congreso.</p>\n<h2>Y César Revilla</h2>\n<p>Las notas consultadas sobre el Pleno de este jueves no mencionan una intervención de César Revilla (Fuerza Popular, Piura). Puedes ver la transmisión en <a href="~/en-vivo.html">En vivo</a>.</p>\n<p class="upd">Resumen elaborado a partir de notas oficiales del Congreso, de su agenda, de Andina y de Diario Correo. No es una transcripción ni el acta de la sesión.</p>',
         faq=[('¿De qué se habló en el Pleno de Diputados del 3 de diciembre de 2026?', 'Según el Congreso, de incendios forestales, extorsión, gestión del riesgo de desastres, cooperación con la Policía, contratos públicos, pensiones de alimentos, la cuota en el FMI, saneamiento y la interpelación al ministro Shinno, entre otros temas.'), ('¿Se admitió la interpelación al ministro Guillermo Shinno?', 'Sí. La moción 1070 se admitió con 50 votos a favor, 52 en contra y 4 abstenciones, porque basta un tercio de los diputados hábiles, según el Congreso.'), ('¿Qué se aprobó contra la extorsión?', 'Penas agravadas, hasta cadena perpetua en ciertos casos, para la extorsión al transporte público, y de 5 a 8 años de prisión para quien produzca, posea o adapte material destinado a extorsionar, según el Congreso. Los textos siguen su trámite en el Senado.'), ('¿Intervino César Revilla?', 'Las notas consultadas sobre esta sesión no mencionan una intervención suya.'), ('¿Se pidió algo para Piura?', 'Las notas consultadas no recogen un pedido específico para Piura. María Silupú (Fuerza Popular) mencionó las lluvias que inundaron zonas de Sullana y Piura.')],
         keys=['dip1203agenda', 'dip1203andini', 'dip1203incen', 'dip1203andinc', 'dip1203transp', 'dip1203pnp', 'dip1203desas', 'dip1203chuqui', 'dip1203ficha', 'dip1203alim', 'dip1203m1246', 'dip1203m1070', 'dip1203mater', 'dip1203centros', 'dip1203fmi', 'dip1203sobor', 'dip1203placa', 'dip1203censura', 'dip1203correo']),
]

# Explicaciones de hechos del día (nivel 1 y 2 del protocolo): se agregan a EXPLICA con su `iso` real.
# COYUNTURA queda reservada para un futuro índice cronológico (no se genera mientras esté vacía).
COYUNTURA = []
