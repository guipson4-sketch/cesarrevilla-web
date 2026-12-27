#!/usr/bin/env python3
"""Genera el sitio estático de César Revilla (v2: motor de contenido SEO).

Uso:  python3 build.py && python3 audit.py

Para lanzar:
  1. BASE = dominio definitivo.
  2. Foto oficial en img/cesar-revilla.jpg (y una imagen social 1200x630 en img/og.jpg).
  3. Completar los bloques "Pendiente" con material del despacho.
  4. DRAFT = False  -> quita noindex y oculta avisos.

Cómo crecer (lo que hace "real SEO"):
  - Cada gestión nueva = una ficha en FICHAS (una URL propia, con fuente y fecha).
  - Cada duda ciudadana frecuente = una guía en GUIAS.
  - Una provincia sale de noindex sola cuando tiene fichas en PROV_FICHAS.
"""
import html
import json
import os
import re

BASE = "https://cesarrevilla.com"   # dominio comprado en Porkbun
DRAFT = False                       # True = noindex + avisos visibles
PUB = "2026-10-30"                  # fecha de publicación de las fichas y guías creadas hoy
OUT = os.path.dirname(os.path.abspath(__file__))
SITE = "César Revilla"
TAG = "Diputado del Perú por Piura"
BRAND_SUFFIX = " | César Revilla"

MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
         "septiembre", "octubre", "noviembre", "diciembre"]


def esc(s):
    return html.escape(s, quote=True)


def fdate(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} de {MESES[int(m) - 1]} de {y}"


def pend(t):
    if not DRAFT:
        return ""
    return f'<aside class="pendiente"><strong>Pendiente · solo borrador</strong>{t}</aside>'


# ---------- Fuentes verificadas ----------
SRC = {
    "recons": ("Congreso de la República", "https://comunicaciones.congreso.gob.pe/?p=135974"),
    "acta": ("Acta de la comisión (congreso.gob.pe)",
             "https://www.congreso.gob.pe/Docs/comisiones2021/cems-reconstruccion-fenomeno-nino-c/files/9na_desc_acta.pdf"),
    "radio": ("Radio Congreso",
              "https://comunicaciones.congreso.gob.pe/radio-congreso/entrevista-al-congresista-cesar-revilla-presidente-de-la-comision-de-seguimiento-al-proceso-de-la-reconstruccion-con-cambios"),
    "econ": ("Congreso de la República",
             "https://comunicaciones.congreso.gob.pe/noticias/comision-de-economia-realizo-sesion-extraordinaria-descentralizada-en-piura"),
    "ppto": ("El Tiempo", "https://eltiempo.pe/local/ejecutivo-intento-recortar-el-presupuesto-para-la-region-piura/"),
    "hosp1": ("El Tiempo",
              "https://eltiempo.pe/local/autoridades-no-vamos-a-permitir-que-le-quiten-a-la-region-piura-el-hospital-de-alta-complejidad/"),
    "hosp2": ("El Tiempo",
              "https://eltiempo.pe/nacional/retiro-de-inversion-de-hospital-de-alta-complejidad-es-una-represalia-a-piura/"),
    "dren": ("Panamericana (22/10/2026)",
             "https://panamericana.pe/EstaNoche/politica/476193-cesar-revilla-piura-necesita-sistema-integral-drenaje-pluvial"),
    "pl2902": ("LP Derecho", "https://lpderecho.pe/proponen-eliminar-trabajo-investigacion-obtener-grado-bachiller/"),
    "acred": ("El Tiempo (27/06/2026)", "https://eltiempo.pe/local/acreditan-a-representantes-por-piura-para-el-nuevo-congreso/"),
    "perfil": ("El Búho", "https://elbuho.pe/?p=193433"),
    "bio": ("Infomercado",
            "https://infomercado.pe/cesar-revilla-villanueva-hoja-de-vida-biografia-perfil-y-quien-es-el-congresista/"),
    "canaln": ("Canal N",
               "https://canaln.pe/actualidad/cesar-revilla-fuerza-popular-aun-no-define-si-buscara-presidir-mesa-directiva-camara-diputados-n493563"),
    "bicam": ("Diario Correo",
              "https://diariocorreo.pe/politica/adios-al-congreso-unicameral-asi-funcionara-el-nuevo-parlamento-bicameral-desde-el-proximo-27-de-julio-noticia/"),
    "semana": ("Congreso de la República · ABC Parlamentario",
               "https://comunicaciones.congreso.gob.pe/tv-congreso/abc-parlamentario-que-es-la-semana-de-representacion/"),
    "bn": ("Biblioteca Nacional del Perú (procedimiento de acceso a la información)",
           "https://www.bn.com.pe/transparenciabn/acceso-informacion.asp"),
    "cas": ("Piura Empresarial (2 de julio de 2022)", "https://piuraempresarial.com/2022/07/02/congresista-cesar-revilla-la-estabilidad-para-los-cas-covid-es-una-realidad/"),
    "rpp23": ("RPP (17 de agosto de 2023)", "https://rpp.pe/economia/negocios/quien-es-cesar-revilla-el-nuevo-presidente-de-la-comision-de-economia-noticia-1500820"),
    "econ23": ("Congreso de la República (16 de agosto de 2023)", "https://comunicaciones.congreso.gob.pe/noticias/comision-de-economia-trabajara-por-leyes-populares-y-no-populistas/"),
    "comercio23": ("El Comercio (14 de agosto de 2023)", "https://elcomercio.pe/economia/peru/cesar-revilla-elegido-por-fuerza-popular-para-presidir-la-comision-de-economia-que-proyectos-economicos-ha-presentado-congreso-cajas-municipales-presidente-noticia/"),
    "candados": ("Congreso de la República (4 de noviembre de 2023)", "https://comunicaciones.congreso.gob.pe/noticias/comision-de-economia-rompera-todos-los-candados-para-que-el-ejecutivo-pueda-auxiliar-a-poblacion-vulnerable-ante-el-nino/"),
    "ani": ("Caretas (23 de octubre de 2024)", "https://caretas.pe/?p=725381"),
    "cts": ("América TV (16 de abril de 2024)", "https://www.americatv.com.pe/noticias/amp/actualidad/congresista-cesar-revilla-buscamos-aprobar-retiro-cts-manana-n490673"),
    "km980a": ("Cutivalú (3 de septiembre de 2021)", "https://www.cutivalu.pe/congresista-cesar-revilla-propondra-sesion-descentralizada-de-comision-de-la-reconstruccion-en-el-bajo-piura/"),
    "km980b": ("Cutivalú (3 de septiembre de 2021)", "https://www.cutivalu.pe/congresistas-se-comprometen-a-gestionar-proyectos-a-favor-de-damnificados-del-km-980/"),
    "huanca1": ("Congreso de la República (17 de octubre de 2024)", "https://comunicaciones.congreso.gob.pe/noticias/aprueban-dictamen-para-la-creacion-de-la-universidad-nacional-de-huancabamba/"),
    "huanca2": ("La Hora (noviembre de 2024)", "https://lahora.pe/local/piura-publican-ley-para-la-creacion-de-la-universidad-nacional-de-huancabamba/"),
    "crimen1": ("Congreso de la República (27 de marzo de 2025)", "https://comunicaciones.congreso.gob.pe/?p=388948"),
    "crimen2": ("Congreso de la República (7 de julio de 2025)", "https://comunicaciones.congreso.gob.pe/?p=410087"),
    "vocero1": ("El Comercio (9 de agosto de 2024)", "https://elcomercio.pe/politica/congreso/keiko-fujimori-informa-que-bancada-fuerza-popular-eligio-a-arturo-alegria-como-vocero-para-el-periodo-2024-2025-congreso-cesar-revilla-jeny-lopez-ultimas-noticia/"),
    "vocero2": ("Infobae (7 de agosto de 2025)", "https://www.infobae.com/peru/2025/08/07/keiko-fujimori-anuncia-a-fuerza-popular-al-mando-de-comisiones-clave-del-congreso-2025-2026-constitucion-economia-agraria-y-produccion/"),
    "rpp26": ("RPP (22 de agosto de 2026)", "https://rpp.pe/politica/congreso/cesar-revilla-respalda-gestion-del-ejecutivo-frente-a-el-nino-y-dice-que-el-gobierno-anterior-no-tomo-las-medidas-adecuadas-noticia-1703120"),
    "diputados": ("Cámara de Diputados · ficha oficial", "https://diputados.congreso.gob.pe/diputado/revilla-villanueva-cesar-manuel/"),
    "planhid": ("Congreso de la República (24 de julio de 2025)", "https://comunicaciones.congreso.gob.pe/noticias/comision-permanente-aprueba-iniciativa-que-impulsa-el-plan-hidraulico-del-departamento-de-piura/"),
    "tapacuy": ("Congreso de la República (17 de noviembre de 2021)", "https://comunicaciones.congreso.gob.pe/noticias/comision-agraria-aprobo-recomendar-que-ejecutivo-construya-proyecto-de-riego-en-bajo-piura/"),
    "tapacuy2": ("Congreso de la República · Radio Congreso (16 de febrero de 2026)", "https://comunicaciones.congreso.gob.pe/radio-congreso/congreso-en-regiones-16-de-febrero-2026-i-represa-en-tapa-de-cuy-avanza-con-respaldo-legal/"),
    "alcaldes22": ("Congreso de la República (21 de abril de 2022)", "https://comunicaciones.congreso.gob.pe/noticias/alcaldes-de-piura-piden-presupuesto-para-proyectos-que-requiere-la-poblacion/"),
    "nino26": ("El Tiempo (30 de julio de 2026)", "https://eltiempo.pe/local/piura-con-recursos-insuficientes-para-el-nino/"),
    "razon26": ("La Razón (15 de agosto de 2026)", "https://larazon.pe/cesar-revilla-queremos-reducir-la-pobreza-de-26-a-menos-de-15-en-estos-cinco-anos-de-gobierno/"),
    "econbal": ("Congreso de la República (9 de julio de 2024)", "https://comunicaciones.congreso.gob.pe/noticias/comision-de-economia-del-congreso-aprobo-58-dictamenes-y-logro-20-leyes-a-favor-de-millones-de-peruanos/"),
    "mypes23": ("Congreso de la República (12 de octubre de 2023)", "https://comunicaciones.congreso.gob.pe/noticias/congreso-insiste-en-propuesta-que-busca-fortalecer-la-capacidad-financiera-de-las-mypes/"),
    "textil23": ("Congreso de la República (16 de octubre de 2023)", "https://comunicaciones.congreso.gob.pe/noticias/aprueban-dictamen-que-define-medidas-para-impulsar-competitividad-del-sector-textil/"),
    "afp24": ("Infobae (25 de marzo de 2024)", "https://www.infobae.com/peru/2024/03/25/retiro-afp-comision-de-economia-del-congreso-aprueba-dictamen-para-septima-liberacion-de-fondos-de-hasta-4-uit/"),
    "cts24": ("Infobae (2 de mayo de 2024)", "https://www.infobae.com/peru/2024/05/02/retiro-cts-2024-pleno-del-congreso-debate-hoy-dictamen-que-autoriza-liberar-el-100-del-dinero-de-los-trabajadores/"),
    "ir24": ("Congreso de la República (12 de junio de 2024)", "https://comunicaciones.congreso.gob.pe/noticias/pleno-aprueba-dictamen-que-propone-un-regimen-excepcional-del-impuesto-a-la-renta/"),
    "vbp": ("Vota Bien Perú (datos del Congreso y de la declaración al JNE)", "https://votabienperu.com/legisladores/h0w8xr6ateux0umk5u0q78i5"),
    "canaln26": ("Canal N (21 de julio de 2026)", "https://canaln.pe/actualidad/cesar-revilla-fuerza-popular-aun-no-define-si-buscara-presidir-mesa-directiva-camara-diputados-n493563"),
    "eclara": ("Elección Clara (hoja de vida declarada al JNE)", "https://www.eleccionclara.pe/candidatos/4492"),
    "gobpe": ("gob.pe · Solicitar acceso a la información pública",
              "https://www.gob.pe/20399-solicitar-acceso-a-la-informacion-publica"),
    "proceso": ("Congreso de la República · Proceso legislativo", "https://www.congreso.gob.pe/eng/legislative-process/"),
    "infomercado26": ("Infomercado (17 de junio de 2026)", "https://infomercado.pe/asi-quedo-el-nuevo-congreso-tras-el-conteo-final-de-la-onpe/"),
    "gestionvoc": ("Gestión (11 de julio de 2026)", "https://gestion.pe/peru/politica/fuerza-popular-designa-a-cecilia-chacon-y-patricia-juarez-como-voceras-en-el-congreso-bicameral-noticia/"),
    "reto": ("Canal N (26 de julio de 2026)", "https://canaln.pe/actualidad/oscar-reto-otero-elegido-presidente-camara-diputados-n493694"),
    "infobae1001": ("Infobae (1 de octubre de 2026)", "https://www.infobae.com/peru/2026/10/01/fuerza-popular-no-insistira-con-los-66-puntos-del-pedido-de-facultades-entendemos-que-ese-es-el-consenso/"),
    "canaln1001": ("Canal N (1 de octubre de 2026)", "https://canaln.pe/actualidad/cesar-revilla-hay-parte-juntos-peru-que-busca-generar-caos-y-enfrentamiento-n495386"),
    "fbpagina": ("Página oficial de César Revilla en Facebook", "https://www.facebook.com/profile.php?id=100063771796817"),
    "rpp-dengue1202": ("RPP (2 de diciembre de 2026): Ministro de Salud anuncia vacunación contra el dengue desde los 6 años", "https://rpp.pe/politica/gobierno/minsa-anuncia-vacunacion-contra-el-dengue-desde-los-6-anos-desde-la-proxima-semana-noticia-1720999"),
    "rpp-dengue1202b": ("RPP: Minsa prepara ampliación de la vacunación contra el dengue a la población de 6 a 20 años", "https://rpp.pe/peru/actualidad/minsa-prepara-ampliacion-de-la-vacunacion-contra-el-dengue-a-la-poblacion-de-6-a-20-anos-anuncia-ministro-noticia-1720970"),
    "peru21-dengue": ("Perú21: Minsa ampliará vacunación contra el dengue a personas de entre 6 y 20 años", "https://peru21.pe/peru/minsa-ampliara-vacunacion-contra-el-dengue-personas-de-entre-6-y-20-anos/"),
    "walac-dengue1002": ("Walac (2 de octubre de 2026): Dengue en Piura, plantean evaluar vacunación desde los 6 años", "https://walac.pe/dengue-en-piura-plantean-evaluar-vacunacion-desde-los-6-anos-ante-alta-incidencia-en-ninos/"),
    "infobae-ds021": ("Infobae (13 de diciembre de 2026): Perú declara emergencia sanitaria nacional por 90 días ante aumento del dengue, leptospirosis y sarampión", "https://www.infobae.com/peru/2026/12/13/peru-declara-emergencia-sanitaria-nacional-por-90-dias-ante-aumento-del-dengue-leptospirosis-y-sarampion-en-medio-del-fenomeno-el-nino/"),
    "correo-ds021": ("Diario Correo: Declaran en emergencia sanitaria nacional por riesgo de dengue y otras epidemias ante fenómeno El Niño", "https://diariocorreo.pe/peru/declaran-en-emergencia-sanitaria-nacional-por-riesgo-de-dengue-y-otras-epidemias-ante-fenomeno-el-nino-noticia/"),
    "oficio124": ("Oficio N.° 124-2026-2027/CMRV-CD del diputado César Revilla al ministro de Salud (3 de diciembre de 2026), en PDF", "https://cesarrevilla.com/documentos/oficio-124-2026-2027-cmrv-cd-emergencia-sanitaria-dengue-piura.pdf"),
    "ec-chutuque1210": ("El Comercio (10 de diciembre de 2026): El canal que busca salvar al Bajo Piura, ¿cómo funcionará la obra para reducir el riesgo de inundaciones?", "https://elcomercio.pe/peru/piura/el-canal-que-busca-salvar-al-bajo-piura-como-funcionara-la-obra-para-reducir-el-riesgo-de-inundaciones-noticia/"),
    "ec-chutuque1213": ("El Comercio (13 de diciembre de 2026): ANA refuerza canal Chutuque para trasladar más agua del río Piura", "https://elcomercio.pe/peru/piura/ana-refuerza-canal-chutuque-para-trasladar-mas-agua-del-rio-piura-para-reducir-riesgo-de-desbordes-por-el-fenomeno-el-nino-ultimas-noticia/"),
    "correo-chutuque1107": ("Diario Correo (7 de noviembre de 2026): Salida del río Piura será por Chutuque, anuncia Keiko Fujimori", "https://diariocorreo.pe/edicion/piura/salida-del-rio-piura-sera-por-chutuque-anuncia-keiko-fujimori-noticia/"),
    "fb1202": ("Publicación oficial de César Revilla en Facebook (2 de diciembre de 2026)", "https://www.facebook.com/story.php?story_fbid=1774165391385837&id=100063771796817"),
    "fb1118": ("Publicación oficial de César Revilla en Facebook (18 de noviembre de 2026)", "https://www.facebook.com/story.php?story_fbid=1755730106562699&id=100063771796817"),
    "congreso1014": ("Congreso de la República (14 de octubre de 2026)", "https://comunicaciones.congreso.gob.pe/noticias/diputados-de-fuerza-popular-atienden-demandas-de-infraestructura-prevencion-de-riesgos-y-presupuesto-para-hospitales/"),
    "bonofen-oficial": ("MIDIS · Pensión 65: plataforma oficial del Bono Extraordinario FEN", "https://bonoextraordinariofen.gob.pe/"),
    "bonofen-du021": ("LP Derecho (7 de diciembre de 2026): Decreto de Urgencia 021-2026, Bono Extraordinario FEN de S/ 200", "https://lpderecho.pe/aprueban-bono-extraordinario-de-s-200-a-personas-en-situacion-de-pobreza-ante-el-fenomeno-el-nino-decreto-de-urgencia-21-2026/"),
    "bonofen-peruano": ("El Peruano (25 de diciembre de 2026): Midis habilita plataforma digital del Bono Extraordinario FEN", "https://elperuano.pe/noticia/311864-midis-habilita-plataforma-digital"),
    "bonofen-gestion": ("Gestión (24 de diciembre de 2026): consulta con DNI del Bono FEN de S/ 200", "https://gestion.pe/mix/respuestas/link-oficial-del-bono-fen-de-s200-consulta-con-dni-si-eres-beneficiario-cuando-pagan-y-donde-cobrar-el-subsidio-del-midis-nnda-nnrt-noticia/"),
    "bonofen-america": ("América TV: Bono de S/ 200, consulta con tu DNI si eres beneficiario", "https://www.americatv.com.pe/noticias/actualidad/bono-s200-consulta-tu-dni-si-eres-beneficiario-n525678"),
    "bonofen-du025": ("LP Derecho: Decreto de Urgencia 025-2026, bono de S/ 500 a familias damnificadas por El Niño", "https://lpderecho.pe/aprueban-bono-de-s-500-a-familias-damnificadas-por-lluvias-e-inundaciones-asociadas-a-el-nino-du-025-2026/"),
}


from explica_data import EXP_SRC, EXP_TEMAS, EXPLICA, COYUNTURA  # noqa: E402
SRC.update(EXP_SRC)


def a_src(key):
    label, url = SRC[key]
    return f'<a class="fuente" href="{url}" rel="noopener" target="_blank">Fuente: {esc(label)}</a>'


def li_src(key):
    label, url = SRC[key]
    return f'<li><a href="{url}" rel="noopener" target="_blank">{esc(label)}</a></li>'


# ---------- Temas (hubs) ----------
TEMAS = {
    "reconstruccion": dict(
        h1="Reconstrucción tras el Niño Costero", seo="Reconstrucción del Niño Costero en Piura",
        desc="Seguimiento del Congreso a la reconstrucción en las zonas afectadas por el Niño Costero, con las gestiones de César Revilla.",
        intro="La reconstrucción tras el Fenómeno del Niño Costero ha sido uno de los ejes de su trabajo en el Congreso.",
        card="Presidió la comisión que da seguimiento a la reconstrucción.",
        pend="Agregar obras concretas (nombre, distrito, monto, avance), oficios enviados a la ARCC/ANIN y fotos de visitas. Cada obra = una ficha nueva."),
    "salud": dict(
        h1="Salud y Hospital de Alta Complejidad", seo="Salud en Piura: Hospital de Alta Complejidad",
        desc="Las gestiones de César Revilla en salud para Piura, con eje en el Hospital de Alta Complejidad.",
        intro="César Revilla es cirujano dentista y tiene una maestría en Gestión de los Servicios de la Salud.",
        card="Su postura frente a la exclusión del hospital para Piura.",
        pend="Agregar cronología con fechas, oficios al Minsa, intervenciones en comisión y estado actual del proyecto con fuente oficial."),
    "presupuesto-regional": dict(
        h1="Presupuesto regional para Piura", seo="Presupuesto regional para Piura",
        desc="Defensa del presupuesto de Piura y sesiones descentralizadas de la Comisión de Economía en la región.",
        intro="El presupuesto para Piura y las sesiones descentralizadas del Congreso en la región son parte de su agenda.",
        card="Defensa del presupuesto y sesiones descentralizadas en Piura.",
        pend="Agregar montos (presupuesto 2026 y 2027 para Piura) con enlace al MEF."),
    "lluvias-y-drenaje": dict(
        h1="Lluvias y drenaje pluvial en Piura", seo="Lluvias y drenaje pluvial en Piura",
        desc="Propuestas de César Revilla para prevenir inundaciones en Piura frente al anunciado Fenómeno El Niño.",
        intro="Las lluvias recientes volvieron a poner la prevención en la agenda regional.",
        card="Plan integral de drenaje frente al anunciado Fenómeno El Niño.",
        pend="Agregar estado del proyecto (CUI, monto, plazos) con fuente de ANIN o MEF y las gestiones nuevas."),
    "economia-y-empleo": dict(
        h1="Economía, pensiones y empleo", seo="Economía, AFP, CTS y mypes: César Revilla",
        desc="Las leyes económicas que impulsó César Revilla como presidente de la Comisión de Economía del Congreso: AFP, CTS, mypes, Fonavi y contrataciones.",
        intro="Como presidente de la Comisión de Economía del Congreso (2023-2024), César Revilla condujo leyes que alcanzan a trabajadores y empresas de todo el Perú.",
        card="20 leyes desde la Comisión de Economía: AFP, CTS, mypes y Fonavi.",
        pend=""),
    "seguridad-ciudadana": dict(
        h1="Seguridad ciudadana y crimen organizado", seo="Seguridad y crimen organizado: César Revilla",
        desc="El trabajo de César Revilla en el Congreso frente al terrorismo y el crimen organizado transnacional.",
        intro="La seguridad ciudadana es uno de los temas que César Revilla ha trabajado a nivel nacional desde el Congreso.",
        card="Presidió la comisión contra el terrorismo y el crimen organizado.",
        pend="Agregar proyectos de ley de seguridad que presente como diputado, con número y estado."),
    "agua-y-agro": dict(
        h1="Agua, riego y agro en Piura", seo="Agua y riego en Piura: César Revilla",
        desc="Las iniciativas de César Revilla sobre agua, riego y agricultura en Piura: Plan Hidráulico y represa Tapa de Cuy.",
        intro="El agua para el agro y la gestión de los ríos de Piura están ligados a la prevención frente a El Niño.",
        card="Autor de la ley que impulsa el Plan Hidráulico de Piura.",
        pend="Agregar el número de ley publicada del Plan Hidráulico y su avance en el Ejecutivo."),
    "educacion": dict(
        h1="Educación y universidades", seo="Educación y universidades: César Revilla",
        desc="Las iniciativas de César Revilla en educación superior, como la ley que crea la Universidad Nacional de Huancabamba.",
        intro="La educación superior en las provincias de Piura es parte de su trabajo legislativo.",
        card="Autor del proyecto que creó la Universidad Nacional de Huancabamba.",
        pend="Agregar el avance de la implementación de la Universidad Nacional de Huancabamba (comisión organizadora, sede, presupuesto)."),
}

# ---------- Fichas de gestión (una URL por hecho) ----------
FICHAS = [
    dict(slug="drenaje-pluvial-piura-fenomeno-el-nino", tema="lluvias-y-drenaje", hecho="22 de octubre de 2026", iso="2026-10-22",
         h1="Drenaje pluvial en Piura: Revilla pide un sistema integral ante El Niño",
         seo="Drenaje pluvial en Piura y El Niño",
         desc="César Revilla advirtió el 22 de octubre de 2026 que las lluvias evidenciaron la vulnerabilidad de Piura y pidió un sistema integral de drenaje pluvial.",
         resumen="Revilla pidió un sistema integral de drenaje pluvial para Piura tras las lluvias recientes y ante el anunciado Fenómeno El Niño.",
         paras=["El 22 de octubre de 2026, el diputado César Revilla advirtió que las lluvias recientes en Piura volvieron a evidenciar la vulnerabilidad de la región ante el anunciado Fenómeno El Niño, y planteó que Piura necesita un sistema integral de drenaje pluvial.",
                "Según explicó, la Autoridad Nacional de Infraestructura (ANIN) culminó el perfil del proyecto, luego de que el plan maestro elaborado por Reconstrucción con Cambios no cumpliera con los requisitos técnicos necesarios."],
         keys=["dren"], pend="Agregar el estado actual del proyecto (código CUI, monto, plazos) y los oficios que Revilla envíe a la ANIN y al MEF."),
    dict(slug="hospital-alta-complejidad-piura", tema="salud", hecho="Fecha por confirmar", iso=None,
         h1="Hospital de Alta Complejidad de Piura: la postura de César Revilla",
         seo="Hospital de Alta Complejidad de Piura",
         desc="La postura de César Revilla frente a la propuesta de dejar de lado el Hospital de Alta Complejidad de Piura y su exclusión del programa de inversiones.",
         resumen="Revilla rechazó que se postergue otra vez el Hospital de Alta Complejidad de Piura y calificó de represalia su exclusión del programa de inversiones.",
         paras=["César Revilla rechazó la propuesta del entonces ministro de Salud de dejar de lado el Hospital de Alta Complejidad para Piura y, en su lugar, fortalecer el primer nivel de atención. Sostuvo que no se puede permitir que otra vez se postergue a Piura con el hospital para la población de menores recursos.",
                "Después, cuando el Ministerio de Salud excluyó el hospital del programa de inversiones, Revilla afirmó que la decisión sería una represalia hacia la región.",
                "Revilla es cirujano dentista y tiene una maestría en Gestión de los Servicios de la Salud."],
         keys=["hosp1", "hosp2", "perfil"], pend="Confirmar las fechas de ambas declaraciones y agregar los oficios y pedidos al Minsa."),
    dict(slug="presupuesto-piura-recorte-mef", tema="presupuesto-regional", hecho="Fecha por confirmar", iso=None,
         h1="Presupuesto de Piura: Revilla informó un intento de recorte del MEF",
         seo="Presupuesto de Piura y el MEF",
         desc="César Revilla informó que el Ejecutivo, a través del MEF, intentó recortar el presupuesto asignado a Piura y planteó un frente de bancadas aliadas.",
         resumen="Revilla informó que el MEF intentó recortar el presupuesto de Piura y propuso un frente político de bancadas aliadas.",
         paras=["El congresista César Revilla informó a la población de Piura que el Ejecutivo, a través del Ministerio de Economía y Finanzas (MEF), intentó recortar el presupuesto asignado a la región.",
                "Ante ello, planteó conformar un frente político de bancadas aliadas para evitar lo que consideró injusto para Piura."],
         keys=["ppto"], pend="Confirmar fecha y agregar las cifras del presupuesto (antes y después) con enlace al MEF."),
    dict(slug="comision-economia-sesion-descentralizada-piura", tema="presupuesto-regional", hecho="Fecha por confirmar", iso=None,
         h1="La Comisión de Economía sesionó en Piura bajo la presidencia de Revilla",
         seo="Comisión de Economía sesiona en Piura",
         desc="La Comisión de Economía del Congreso, que presidía César Revilla, realizó en Piura su III Sesión Extraordinaria Descentralizada.",
         resumen="La Comisión de Economía que presidía Revilla sesionó en Piura y analizó, entre otros, el proyecto de nueva Ley de Contrataciones del Estado.",
         paras=["La Comisión de Economía, Banca, Finanzas e Inteligencia Financiera, que presidía el congresista César Revilla, realizó en Piura su III Sesión Extraordinaria Descentralizada.",
                "En la sesión se analizó el Proyecto de Ley 5472/2022-PE, que plantea una nueva Ley de Contrataciones del Estado. También sustentaron proyectos la congresista Rossangella Barbarán (PL 6331/2023-CR, sobre gastos deducibles de las rentas de cuarta y quinta categoría) y la congresista Cruz María Zeta Chunga (PL 5101/2022-CR, que propone autorizar al Fondo AgroPerú la compra de deuda de agricultores afectados por el fenómeno climatológico).",
                "Revilla destacó la importancia de las sesiones y audiencias descentralizadas, sobre todo cuando hay demandas urgentes que atender."],
         keys=["econ"], pend="Confirmar la fecha de la sesión y agregar fotos, asistentes y acuerdos."),
    dict(slug="comision-reconstruccion-nino-costero", tema="reconstruccion", hecho="Periodo 2021–2026", iso=None,
         h1="Revilla presidió la Comisión de Seguimiento a la Reconstrucción del Niño Costero",
         seo="Comisión de Reconstrucción del Niño Costero",
         desc="César Revilla fue elegido presidente de la comisión del Congreso que da seguimiento a la reconstrucción en las zonas afectadas por el Niño Costero.",
         resumen="Revilla fue elegido presidente de la comisión multipartidaria que da seguimiento a la reconstrucción tras el Niño Costero.",
         paras=["El congresista por Piura César Revilla fue elegido presidente de la Comisión Especial Multipartidaria de Seguimiento al proceso de Reconstrucción en las zonas afectadas por el Fenómeno del Niño Costero.",
                "Como presidente, dirigió sesiones en las que la comisión acordó pedir a la Comisión de Economía que priorice el dictamen del Proyecto de Ley 3236-2022-PE, sobre medidas para implementar el Plan Integral para la Reconstrucción con Cambios. El pedido se aprobó por unanimidad de los presentes.",
                "También se reunió en Piura con autoridades locales y evaluó los sistemas de salud durante su Semana de Representación."],
         keys=["recons", "acta", "radio"], pend="Agregar obras concretas supervisadas por la comisión, con distrito, monto y avance."),
    dict(slug="cas-covid-pl-2204-personal-de-salud", tema="salud", hecho="Julio de 2022", iso="2022-07-02",
         h1="CAS COVID: el Pleno aprobó el PL 2204, de autoría de Revilla, para el personal de salud",
         seo="CAS COVID: Pleno aprueba el PL 2204",
         desc="El Pleno aprobó con 112 votos el PL 2204, de César Revilla, que pasa al personal de salud CAS COVID a contrato CAS regular de forma excepcional.",
         resumen="El Pleno aprobó con 112 votos el Proyecto de Ley 2204, que pasa al personal CAS COVID a contrato CAS regular por una sola vez.",
         paras=["En julio de 2022, el Pleno del Congreso aprobó con 112 votos a favor el Proyecto de Ley 2204, presentado por Fuerza Popular y de autoría del congresista piurano César Revilla Villanueva.",
                "La iniciativa busca que el personal de salud contratado bajo la modalidad CAS COVID pase a un contrato CAS regular, de forma excepcional y por una sola vez, en el marco de la emergencia sanitaria. Según la nota, alcanzaría a unos 60 mil trabajadores asistenciales contratados durante la pandemia, y quienes fueron despedidos y cumplen ciertos requisitos podrían volver a la plaza donde trabajaban.",
                "Revilla expresó su satisfacción por el respaldo de las distintas bancadas. La fuente no confirma si la autógrafa fue luego promulgada por el Ejecutivo."],
         keys=["cas"], pend=""),
    dict(slug="comision-economia-presidencia-2023", tema="economia-y-empleo", hecho="16 de agosto de 2023", iso="2023-08-16",
         h1="Revilla asumió la presidencia de la Comisión de Economía en agosto de 2023",
         seo="Revilla presidió la Comisión de Economía",
         desc="El 16 de agosto de 2023 se instaló la Comisión de Economía del Congreso con César Revilla como presidente; estas fueron sus prioridades.",
         resumen="La Comisión de Economía se instaló el 16 de agosto de 2023 con Revilla como presidente y una agenda de mypes, inversión y responsabilidad fiscal.",
         paras=["La Comisión de Economía, Banca, Finanzas e Inteligencia Financiera se instaló el 16 de agosto de 2023, para el año de sesiones 2023-2024, con César Revilla Villanueva (Fuerza Popular) como presidente. Segundo Montalvo (Perú Libre) fue vicepresidente y Alejandro Cavero (Avanza País), secretario. La lista fue aprobada por unanimidad y Revilla reemplazó en el cargo a Rosangella Barbarán.",
                "Entre las prioridades que se anunciaron figuran impulsar leyes que beneficien a la mayoría y evitar propuestas populistas con poca responsabilidad fiscal, reducir la informalidad, promover la inversión privada, fortalecer a las mypes, mejorar el empleo y atender el impacto del Fenómeno El Niño. También se propuso pedir al Ministerio de Economía y Finanzas proyecciones realistas de crecimiento e inflación.",
                "Según RPP, la comisión tenía 32 dictámenes listos para el Pleno, y Revilla había presentado 21 proyectos de ley hasta ese momento."],
         keys=["econ23", "rpp23"], pend=""),
    dict(slug="proyectos-economicos-2023", folder="proyectos-de-ley", tema="economia-y-empleo", hecho="Agosto de 2023", iso="2023-08-14",
         h1="Cuatro proyectos económicos de Revilla: maquinaria, El Niño, pasivos mineros y cajas municipales",
         seo="Proyectos económicos de César Revilla (2023)",
         desc="Los cuatro proyectos económicos de César Revilla en 2023: maquinaria ante desastres, El Niño, pasivos ambientales mineros y cajas municipales.",
         resumen="De sus 21 proyectos de ley hasta agosto de 2023, cuatro eran de materia económica, según El Comercio.",
         paras=["El Comercio informó el 14 de agosto de 2023 que, de los 21 proyectos de ley presentados por César Revilla, cuatro eran de materia económica.",
                "PL 4769: permitiría a gobiernos regionales y locales adquirir maquinaria para prevenir desastres; el MEF y el MTC definirían el tipo de maquinaria y los mecanismos de compra, financiados con el Foncomún y el Foncor.",
                "PL 4661: autorizaría a la Autoridad para la Reconstrucción con Cambios a realizar acciones de construcción en zonas de emergencia, como medida de mitigación ante El Niño.",
                "Ley 31616: establece medidas especiales para empresas en reestructuración patrimonial y fortalece la gestión ambiental en áreas con pasivos ambientales mineros. El Ejecutivo la observó por falta de análisis costo-beneficio y el Congreso la aprobó por insistencia.",
                "Expediente 2021/5514: busca reforzar la elección de los directorios de las cajas municipales de ahorro y crédito y limitar la permanencia prolongada de sus miembros."],
         keys=["comercio23"], pend=""),
    dict(slug="el-nino-2023-comision-economia-facilidades", tema="lluvias-y-drenaje", hecho="4 de noviembre de 2023", iso="2023-11-04",
         h1="El Niño 2023: la Comisión de Economía ofreció quitar obstáculos al Ejecutivo",
         seo="El Niño 2023 y la Comisión de Economía",
         desc="El 4 de noviembre de 2023, César Revilla ofreció quitar obstáculos para que el Ejecutivo atendiera a la población vulnerable ante El Niño.",
         resumen="Como presidente de la Comisión de Economía, Revilla ofreció eliminar trabas para que el Ejecutivo atendiera a la población vulnerable ante El Niño.",
         paras=["El 4 de noviembre de 2023, el presidente de la Comisión de Economía, César Revilla, dijo en Congreso TV que su comisión daría todo el apoyo posible y eliminaría los obstáculos para que el Gobierno pudiera atender a la población más vulnerable durante El Niño, previsto para el verano siguiente.",
                "Señaló que el Congreso había aprobado un crédito suplementario para que el Gobierno Nacional ejecutara el presupuesto destinado a la emergencia climática, y que la respuesta requería coordinación con gobernadores regionales, autoridades locales y el Ejecutivo.",
                "También expresó preocupación por las temperaturas altas en Piura, inusuales para la época, que podían anticipar lluvias intensas."],
         keys=["candados"], pend=""),
    dict(slug="ani-comision-seguimiento-2024", tema=None, hecho="23 de octubre de 2024", iso="2024-10-23",
         h1="Revilla presidió la comisión de seguimiento a la Autoridad Nacional de Infraestructura",
         seo="Revilla preside comisión de la ANI",
         desc="En octubre de 2024, César Revilla fue elegido presidente de la comisión que hace seguimiento a la Autoridad Nacional de Infraestructura.",
         resumen="Revilla fue elegido presidente de la comisión que da seguimiento a la creación e implementación de la Autoridad Nacional de Infraestructura.",
         paras=["César Revilla Villanueva fue elegido presidente de la Comisión Especial de Seguimiento e Implementación de la Autoridad Nacional de Infraestructura (ANI), según informó Caretas el 23 de octubre de 2024.",
                "La comisión fue creada por la Moción de Orden del Día 7515, presentada por Fuerza Popular y aprobada por el Pleno el 31 de agosto de 2023, y funciona hasta el fin del periodo parlamentario. Su función es hacer seguimiento al proceso de creación, implementación y funcionamiento de la ANI.",
                "Revilla indicó que el grupo priorizaría el trabajo conjunto para impulsar megaproyectos en las regiones. La mesa directiva la completaron Darwin Espinoza (vicepresidente) y Gustavo Cordero Jon Tay (secretario)."],
         keys=["ani"], pend=""),
    dict(slug="retiro-cts-2024-comision-economia", tema="economia-y-empleo", hecho="Abril y mayo de 2024", iso="2024-05-02",
         h1="Retiro del 100% de la CTS en 2024: el dictamen salió de la comisión que presidía Revilla",
         seo="Retiro del 100% de la CTS 2024 (Ley 32027)",
         desc="La liberación del 100% de la CTS en 2024 (Ley 32027) salió de la Comisión de Economía que presidía César Revilla. Alcanzó a unos 4 millones de trabajadores.",
         resumen="El Pleno aprobó con 98 votos liberar el 100% de la CTS hasta fines de 2024. La norma se publicó como Ley 32027.",
         paras=["El 16 de abril de 2024, César Revilla, presidente de la Comisión de Economía, anunció en Canal N que el Congreso buscaba aprobar la liberación de la CTS y advirtió que el sistema de pensiones necesitaba una reforma integral.",
                "El 2 de mayo de 2024, el Pleno aprobó con 98 votos a favor el texto que permite a los trabajadores disponer del 100% de su Compensación por Tiempo de Servicios hasta el 31 de diciembre de 2024. El dictamen agrupó 11 proyectos de las comisiones de Economía y de Trabajo, y según Infobae alcanzaría a unos 4 millones de trabajadores.",
                "Revilla sostuvo que la medida debía ser temporal, hasta fines de 2024, porque la economía podía reactivarse al año siguiente. La norma se publicó como Ley 32027, una de las 20 leyes que la Comisión de Economía logró en el periodo 2023-2024."],
         keys=["cts", "cts24", "econbal"], pend=""),
    dict(slug="km-980-sesion-descentralizada-reconstruccion", tema="reconstruccion", hecho="3 de septiembre de 2021", iso="2021-09-03",
         h1="Km 980: Revilla propuso una sesión descentralizada de la comisión de Reconstrucción",
         seo="Km 980 y la comisión de Reconstrucción",
         desc="El 3 de septiembre de 2021, César Revilla propuso llevar al km 980 de la vía Piura-Chiclayo una sesión de la comisión de Reconstrucción.",
         resumen="En el asentamiento Nuevo Santa Rosa, Revilla propuso que la comisión de Reconstrucción sesione en el km 980, donde viven damnificados del Niño Costero.",
         paras=["El 3 de septiembre de 2021, en el asentamiento Nuevo Santa Rosa, km 980 de la carretera Piura-Chiclayo, se reunieron damnificados del Niño Costero de 2017, congresistas y autoridades locales, convocados por la Municipalidad Provincial de Piura. Los pobladores llevaban cuatro años viviendo allí sin servicios básicos.",
                "César Revilla, integrante de la Comisión Especial Multipartidaria que monitorea la reconstrucción, propuso que una sesión descentralizada de esa comisión se realice en el km 980. Dijo que la comisión debía instalarse la semana siguiente y que esa sería su primera solicitud.",
                "En la misma reunión, el congresista Eduardo Castillo anunció que pediría que un congresista de Piura presidiera esa comisión, y el alcalde de Piura señaló que era el primer paso para urbanizar los asentamientos reubicados."],
         keys=["km980a", "km980b"], pend=""),
    dict(slug="revilla-lidera-votacion-piura-2026", tema=None, hecho="26 de junio de 2026", iso="2026-06-26",
         h1="Elecciones 2026: César Revilla encabezó la votación de Piura con 23,816 votos",
         seo="Revilla encabezó la votación de Piura 2026",
         desc="César Revilla encabezó la votación regional de Piura en 2026 con 23,816 votos preferenciales y recibió su credencial del JNE el 26 de junio.",
         resumen="Revilla obtuvo 23,816 votos preferenciales, la primera votación de Piura, y recibió su credencial del JNE el 26 de junio de 2026.",
         paras=["César Revilla encabezó la votación regional de Piura en las elecciones de 2026 con 23,816 votos preferenciales, por encima de Eduardo Castillo, quien fue reelecto con 21,130.",
                "El Jurado Nacional de Elecciones entregó las credenciales a los representantes de Piura el viernes 26 de junio de 2026, para el periodo 2026–2031. La región tiene siete escaños en la Cámara de Diputados."],
         keys=["acred"], pend=""),
    dict(slug="universidad-nacional-de-huancabamba-ley-32162", tema="educacion", hecho="Noviembre de 2024", iso="2024-11-12",
         h1="Universidad Nacional de Huancabamba: la ley nació de un proyecto de Revilla",
         seo="Universidad de Huancabamba: Ley 32162",
         desc="La Ley 32162 crea la Universidad Nacional de Huancabamba. El dictamen se basó en el Proyecto de Ley 8018/2023-CR, de César Revilla.",
         resumen="El Congreso creó la Universidad Nacional de Huancabamba con la Ley 32162, sobre la base del PL 8018/2023-CR de Revilla.",
         paras=["El 17 de octubre de 2024, el Pleno del Congreso aprobó el dictamen que crea la Universidad Nacional de Huancabamba. Según la nota oficial del Congreso, el dictamen se sustentó en el Proyecto de Ley 8018/2023-CR, cuyo autor es el congresista César Revilla Villanueva (Fuerza Popular).",
                "Durante el debate, Revilla propuso incorporar una disposición complementaria final para que la universidad sea un pliego presupuestal, propuesta que fue aceptada. La votación fue de 75 votos a favor, ninguno en contra y 4 abstenciones, y el Pleno la exoneró de segunda votación.",
                "La Ley 32162 se publicó en el diario oficial El Peruano en noviembre de 2024. Según La Hora, la universidad funcionará en la provincia de Huancabamba, contempla carreras como Ingeniería Civil, Agronomía, Medicina Humana, Enfermería y Educación, y el Gobierno Regional de Piura se encargará de construir la sede central."],
         keys=["huanca1", "huanca2"], pend="Enlazar el texto oficial de la Ley 32162 en El Peruano y el avance de su implementación."),
    dict(slug="comision-crimen-organizado-presidencia-2025", tema="seguridad-ciudadana", hecho="27 de marzo de 2025", iso="2025-03-27",
         h1="Revilla presidió la comisión contra el terrorismo y el crimen organizado",
         seo="Revilla preside comisión contra el crimen",
         desc="El 27 de marzo de 2025, César Revilla fue elegido por unanimidad presidente de la comisión del Congreso contra el terrorismo y el crimen organizado.",
         resumen="Revilla fue elegido por unanimidad para presidir la comisión multipartidaria contra el terrorismo y el crimen organizado transnacional.",
         paras=["El 27 de marzo de 2025, César Revilla Villanueva (Fuerza Popular) fue elegido por unanimidad presidente de la Comisión Especial Multipartidaria encargada de realizar trabajo conjunto con el Ministerio del Interior y las entidades responsables de la lucha frontal contra el terrorismo y el crimen organizado transnacional.",
                "La mesa directiva la completaron Patricia Chirinos (Renovación Popular) como vicepresidenta y Jorge Flores Ancachi (Podemos Perú) como secretario.",
                "Al asumir, Revilla dijo que la comisión buscaría hacer frente a la creciente amenaza de la delincuencia organizada y el terrorismo, que afectan la seguridad y el bienestar de la ciudadanía."],
         keys=["crimen1"], pend=""),
    dict(slug="crimen-organizado-sesion-descentralizada-piura-2025", tema="seguridad-ciudadana", hecho="7 de julio de 2025", iso="2025-07-07",
         h1="Crimen organizado: la comisión de Revilla sesionó en Piura",
         seo="Comisión contra el crimen sesiona en Piura",
         desc="El 7 de julio de 2025, la comisión contra el crimen organizado que presidía César Revilla sesionó en Piura con autoridades regionales.",
         resumen="La comisión sesionó en el Gobierno Regional de Piura para evaluar si declarar organizaciones terroristas a bandas como el Tren de Aragua.",
         paras=["El 7 de julio de 2025, la comisión especial contra el terrorismo y el crimen organizado transnacional, presidida por César Revilla, realizó su segunda sesión extraordinaria descentralizada en la sede del Gobierno Regional de Piura.",
                "La sesión analizó si bandas como el Tren de Aragua deben ser declaradas organizaciones terroristas internacionales. Las autoridades regionales plantearon, entre otras medidas, juzgados especializados, cárceles seguras, bloqueadores de señal en penales y un marco legal para el apoyo militar a la Policía.",
                "Revilla explicó que la comisión quería recoger información de las autoridades locales para evaluar la utilidad de esa declaratoria en la legislación y conocer cómo responden las entidades al aumento de la criminalidad."],
         keys=["crimen2"], pend=""),
    dict(slug="vocero-fuerza-popular-2024-2025", tema=None, hecho="Agosto de 2024 y agosto de 2025", iso="2025-08-07",
         h1="Revilla fue vocero de la bancada de Fuerza Popular",
         seo="Revilla, vocero de Fuerza Popular",
         desc="César Revilla fue primer vocero alterno de Fuerza Popular en 2024-2025 y, según Infobae, su portavoz principal para 2025-2026.",
         resumen="La bancada lo eligió primer vocero alterno en 2024 y, según Infobae, portavoz principal para el periodo 2025-2026.",
         paras=["El 9 de agosto de 2024, Keiko Fujimori informó que la bancada de Fuerza Popular eligió a César Revilla como primer vocero alterno para el periodo 2024-2025, con Arturo Alegría como vocero titular.",
                "El 7 de agosto de 2025, Infobae informó que César Revilla sería el nuevo portavoz principal de la bancada para el periodo 2025-2026.",
                "La vocería es la representación de la bancada ante la Junta de Portavoces, donde se coordina la agenda del Pleno."],
         keys=["vocero1", "vocero2"], pend=""),
    dict(slug="el-nino-2026-preparacion-piura", tema="lluvias-y-drenaje", hecho="22 de agosto de 2026", iso="2026-08-22",
         h1="El Niño 2026: Revilla pidió priorizar la preparación en Piura",
         seo="El Niño 2026: la postura de Revilla",
         desc="El 22 de agosto de 2026, el diputado César Revilla habló en RPP sobre la preparación frente a El Niño Costero y las acciones en Piura.",
         resumen="En RPP, Revilla sostuvo que faltó prevención y destacó acciones de preparación en Piura, como la descolmatación de un río.",
         paras=["El 22 de agosto de 2026, el diputado por Piura César Revilla habló en el programa Enfoque de los Sábados de RPP sobre El Niño Costero. Respaldó las acciones del Ejecutivo para mitigar sus efectos y sostuvo que el gobierno anterior no tomó medidas de prevención ni asignó presupuesto.",
                "Afirmó que el país está en una fase de preparación y anticipó un impacto fuerte. Sobre Piura, destacó un convenio entre el Ministerio de Desarrollo Agrario y Riego y una empresa privada para descolmatar un río, las campañas de vacunación del Ministerio de Salud y la maquinaria que pondría el gobierno regional."],
         keys=["rpp26"], pend=""),
    dict(slug="el-nino-2026-credito-suplementario-piura", tema="lluvias-y-drenaje", hecho="30 de julio de 2026", iso="2026-07-30",
         h1="El Niño 2026: Revilla informó S/ 300 millones para mitigación, con 60 a 70 para Piura",
         seo="El Niño 2026: recursos para Piura",
         desc="César Revilla informó en julio de 2026 que el crédito suplementario asignó S/ 300 millones para El Niño, de los cuales 60 a 70 millones irían a Piura.",
         resumen="Revilla explicó que el crédito suplementario destinó S/ 300 millones a mitigar El Niño, entre 60 y 70 millones de ellos para Piura.",
         paras=["El 30 de julio de 2026, César Revilla, entonces congresista y diputado electo por Piura, informó que el crédito suplementario aprobado por más de S/ 9 mil millones incluyó unos S/ 300 millones directos para enfrentar el Fenómeno El Niño. Según dijo, entre 60 y 70 millones de esa cifra irían a Piura.",
                "Explicó que la misma norma permite al Gobierno Regional y a los gobiernos locales reorientar hacia la emergencia los recursos ordinarios no comprometidos hasta el 31 de julio.",
                "Advirtió que el fenómeno podría ser de magnitud fuerte a extraordinaria y señaló que ya existían recursos para prepararse."],
         keys=["nino26"], pend="Enlazar el decreto o la ley del crédito suplementario y el monto final transferido a Piura (MEF)."),
    dict(slug="plan-hidraulico-piura-pl-7131", tema="agua-y-agro", hecho="24 de julio de 2025", iso="2025-07-24",
         h1="Plan Hidráulico de Piura: se aprobó el proyecto de Revilla que lo declara de interés nacional",
         seo="Plan Hidráulico de Piura (PL 7131)",
         desc="La Comisión Permanente aprobó por unanimidad el PL 7131 de César Revilla, que declara de interés nacional el Plan Hidráulico de Piura.",
         resumen="El PL 7131 de Revilla, que declara de interés nacional el Plan Hidráulico de Piura, se aprobó por unanimidad en segunda votación.",
         paras=["El 24 de julio de 2025, la Comisión Permanente del Congreso aprobó en segunda votación, por unanimidad (28 votos a favor), el texto sustitutorio del Proyecto de Ley 7131, de autoría del congresista César Revilla Villanueva (Fuerza Popular). La primera votación se realizó el 9 de junio.",
                "La iniciativa declara de interés nacional la formulación y aprobación del Plan Hidráulico de Piura, un instrumento de gestión multisectorial para el uso sostenible y eficiente del agua en la región.",
                "Un plan de este tipo ordena las inversiones en ríos, drenaje y riego, temas clave para Piura frente a El Niño y para su agricultura."],
         keys=["planhid"], pend="Agregar el número de ley con el que se publicó en El Peruano."),
    dict(slug="represa-tapa-de-cuy-sechura", tema="agua-y-agro", hecho="17 de noviembre de 2021", iso="2021-11-17",
         h1="Represa Tapa de Cuy en Sechura: Revilla respaldó el proyecto en la Comisión Agraria",
         seo="Represa Tapa de Cuy (Sechura)",
         desc="César Revilla respaldó en la Comisión Agraria la represa Tapa de Cuy, en Sechura, declarada luego de necesidad pública por la Ley 31413.",
         resumen="Revilla respaldó la represa Tapa de Cuy, que ampliaría la frontera agrícola en Sechura. La Ley 31413 la declaró de necesidad pública.",
         paras=["El 17 de noviembre de 2021, la Comisión Agraria aprobó por unanimidad el dictamen que declara de necesidad pública y preferente interés nacional el expediente técnico y la construcción del sistema de riego Tapa de Cuy, en el distrito de Cristo Nos Valga, provincia de Sechura. La autora de la iniciativa fue la congresista Cruz María Zeta (Fuerza Popular).",
                "En la sesión, César Revilla afirmó que la represa dinamizaría la economía de la zona, permitiría aprovechar mejor el agua en épocas de lluvia y aumentaría la actividad agrícola. Según la autora, el proyecto ampliaría la frontera agrícola en 3500 hectáreas.",
                "La norma se publicó como Ley 31413. En febrero de 2026, el programa Congreso en Regiones informó que el proyecto avanza con ese respaldo legal y que el MEF y el Ministerio de Desarrollo Agrario deben coordinar su ejecución con el gobierno regional."],
         keys=["tapacuy", "tapacuy2"], pend=""),
    dict(slug="reconstruccion-audiencia-alcaldes-piura-2022", tema="reconstruccion", hecho="21 de abril de 2022", iso="2022-04-21",
         h1="Reconstrucción: Revilla escuchó en Piura a los alcaldes que pedían presupuesto",
         seo="Audiencia de Reconstrucción con alcaldes",
         desc="El 21 de abril de 2022, la comisión de Reconstrucción presidida por César Revilla hizo en Piura su primera audiencia descentralizada con alcaldes.",
         resumen="En la primera audiencia descentralizada, los alcaldes pidieron al MEF recursos para obras de la Reconstrucción y Revilla se comprometió a impulsarlas.",
         paras=["El 21 de abril de 2022, la Comisión Especial Multipartidaria de Seguimiento al proceso de reconstrucción tras el Niño Costero, presidida por César Revilla, realizó en Piura su primera audiencia descentralizada.",
                "Alcaldes y funcionarios locales pidieron al Ministerio de Economía y Finanzas desembolsar recursos para proyectos ya aprobados por la Reconstrucción con Cambios. Revilla explicó que había obras en ejecución que necesitaban recursos para avanzar su valorización y otras sin observaciones, listas para recibir presupuesto.",
                "Se comprometió a seguir trabajando con las autoridades para sacar adelante los proyectos que necesita la población. Participaron también los congresistas Miguel Ciccia, Idelso García y Heidy Juárez."],
         keys=["alcaldes22"], pend=""),
    dict(slug="agenda-2026-2031-pobreza-seguridad", tema="seguridad-ciudadana", hecho="15 de agosto de 2026", iso="2026-08-15",
         h1="Su agenda 2026-2031: reducir la pobreza, seguridad y formalizar a las mypes",
         seo="Agenda de Revilla 2026-2031",
         desc="En agosto de 2026, el diputado César Revilla planteó reducir la pobreza a menos de 15%, endurecer la seguridad y apoyar a las mypes.",
         resumen="Revilla planteó bajar la pobreza de 26% a menos de 15% en cinco años, con más seguridad, compras rápidas para El Niño y apoyo a mypes.",
         paras=["En una entrevista con La Razón publicada el 15 de agosto de 2026, el diputado César Revilla planteó como meta reducir la pobreza de 26% a menos de 15% en el periodo 2026-2031, mejorando y ampliando los programas sociales que funcionan.",
                "En seguridad ciudadana propuso reformas para endurecer el régimen penitenciario y patrullajes conjuntos de la Policía y las Fuerzas Armadas en zonas identificadas por inteligencia, dentro de los estados de emergencia.",
                "Frente a El Niño, propuso marcos especiales de compra para adquirir con rapidez coberturas térmicas y alimento para el ganado, con un control propositivo de la Contraloría. También planteó una Sunat que acompañe la formalización de micro y pequeñas empresas, y abrir mercados para los agroexportadores."],
         keys=["razon26"], pend=""),
    dict(slug="balance-comision-economia-2023-2024", tema="economia-y-empleo", hecho="9 de julio de 2024", iso="2024-07-09",
         h1="Comisión de Economía 2023-2024: 58 dictámenes y 20 leyes bajo la presidencia de Revilla",
         seo="Comisión de Economía: 20 leyes en 2023-2024",
         desc="Con César Revilla como presidente, la Comisión de Economía del Congreso aprobó 58 dictámenes y logró 20 leyes: AFP, CTS, Fonavi, mypes y contrataciones.",
         resumen="Bajo su presidencia, la comisión evaluó 268 proyectos, aprobó 58 dictámenes y logró 20 leyes para trabajadores, pensionistas y mypes.",
         paras=["El 9 de julio de 2024, la Comisión de Economía, Banca, Finanzas e Inteligencia Financiera, presidida por César Revilla, presentó el balance del periodo 2023-2024: 58 dictámenes aprobados tras evaluar 268 proyectos de ley, y 20 leyes oficializadas.",
                "Entre las leyes destacadas figuran la Ley 32002, que permitió retirar hasta 4 UIT de las AFP; la Ley 32027, que liberó el 100% de la CTS; la Ley 31888, que creó el régimen de reprogramación de aportes previsionales (REPRO AFP III), y la Ley 31886, que promueve la competencia en el transporte terrestre.",
                "La comisión también aprobó el marco para reiniciar la devolución de aportes a los fonavistas, una nueva Ley de Contrataciones del Estado, que no se modificaba en más de 20 años, y facilidades para que las mypes cobren a tiempo.",
                "La comisión realizó 15 sesiones ordinarias, 19 extraordinarias, 9 descentralizadas y 4 audiencias públicas, entre ellas una en Puinahua, Loreto, sobre la distribución del canon petrolero."],
         keys=["econbal"], pend=""),
    dict(slug="retiro-afp-2024-ley-32002", tema="economia-y-empleo", hecho="25 de marzo de 2024", iso="2024-03-25",
         h1="Retiro de AFP 2024: la comisión de Revilla aprobó hasta 4 UIT para todos los afiliados",
         seo="Retiro AFP 2024 hasta 4 UIT (Ley 32002)",
         desc="La Comisión de Economía que presidía César Revilla aprobó en 2024 el retiro de hasta 4 UIT de las AFP para todos los afiliados. Hoy es la Ley 32002.",
         resumen="El dictamen del séptimo retiro de AFP, de hasta 4 UIT y para todos los afiliados, se aprobó en la comisión de Revilla con 17 votos.",
         paras=["El 25 de marzo de 2024, la Comisión de Economía, presidida por César Revilla, aprobó con 17 votos a favor el dictamen que permitió un nuevo retiro de fondos de las AFP de hasta 4 UIT (S/ 20 600), en cuatro cuotas.",
                "El texto amplió el alcance de la propuesta inicial, que solo cubría a afiliados desempleados, para que el retiro alcance a todos los afiliados. Revilla anticipó que el dictamen llegaría al Pleno entre fines de abril e inicios de mayo.",
                "La medida se publicó como Ley 32002, que autorizó el retiro extraordinario y facultativo de hasta cuatro UIT del Sistema Privado de Pensiones."],
         keys=["afp24", "econbal"], pend=""),
    dict(slug="mypes-detracciones-ley-por-insistencia-2023", tema="economia-y-empleo", hecho="12 de octubre de 2023", iso="2023-10-12",
         h1="Mypes: el Congreso aprobó por insistencia el uso libre de sus fondos de detracciones",
         seo="Mypes y detracciones: ley por insistencia",
         desc="En octubre de 2023, con César Revilla al frente de la Comisión de Economía, el Congreso aprobó por insistencia que las mypes usen sus fondos de detracciones.",
         resumen="El Pleno aprobó por insistencia, con 89 votos, que las mypes dispongan temporalmente de sus fondos de detracciones.",
         paras=["El 12 de octubre de 2023, el Pleno del Congreso aprobó por insistencia, con 89 votos a favor, la propuesta que permite a las micro y pequeñas empresas disponer libremente, de manera temporal, de los fondos de sus cuentas de detracciones, y actualiza el Sistema de Pago de Obligaciones Tributarias (SPOT).",
                "La Comisión de Economía, presidida por César Revilla, respaldó la insistencia tras evaluar las observaciones del Ejecutivo. El objetivo es fortalecer la capacidad financiera de las mypes y apoyar la reactivación económica.",
                "La iniciativa se basó en los proyectos de ley 2035/2021-CR y 4117/2022-CR."],
         keys=["mypes23"], pend=""),
    dict(slug="sector-textil-competitividad-2023", tema="economia-y-empleo", hecho="16 de octubre de 2023", iso="2023-10-16",
         h1="Sector textil: la Comisión de Economía aprobó incentivos para reactivar el empleo",
         seo="Sector textil: incentivos aprobados en 2023",
         desc="En octubre de 2023, la Comisión de Economía presidida por César Revilla aprobó un dictamen para impulsar la competitividad y el empleo del sector textil.",
         resumen="El dictamen propone un crédito tributario por reinversión de utilidades para la industria textil y de confecciones.",
         paras=["El 16 de octubre de 2023, la Comisión de Economía, presidida por César Revilla, aprobó un dictamen para impulsar la competitividad y el empleo en los sectores textil y de confecciones, y fomentar su reactivación económica.",
                "La propuesta plantea un programa excepcional y temporal de crédito tributario por reinversión de utilidades, equivalente al 50% de lo reinvertido en infraestructura, maquinaria y equipos.",
                "El dictamen reunió los proyectos 1567/2021, 3821/2022-PE, 4355/2022, 5118/2022 y 5380/2022-PE."],
         keys=["textil23"], pend=""),
    dict(slug="regimen-excepcional-impuesto-renta-2024", tema="economia-y-empleo", hecho="12 de junio de 2024", iso="2024-06-12",
         h1="Formalización: Revilla sustentó el régimen excepcional del Impuesto a la Renta",
         seo="Régimen excepcional del Impuesto a la Renta",
         desc="En junio de 2024, César Revilla sustentó en el Pleno el régimen excepcional del Impuesto a la Renta, aprobado con 104 votos para ampliar la base tributaria.",
         resumen="El Pleno aprobó con 104 votos el régimen que busca formalizar rentas no declaradas y ampliar la base tributaria.",
         paras=["El 12 de junio de 2024, César Revilla sustentó en nombre de la Comisión de Economía el dictamen del Proyecto de Ley 7536/2023-CR, que propone un régimen excepcional del Impuesto a la Renta.",
                "La propuesta busca formalizar la economía y ampliar la base tributaria respecto de rentas no declaradas al 31 de diciembre de 2022, con una tasa preferencial que también incentive la repatriación de capitales.",
                "El Pleno la aprobó con 104 votos a favor, 6 en contra y 7 abstenciones."],
         keys=["ir24"], pend=""),
    dict(slug="proyectos-2025-2026-salud-emergencias-titulos-rurales", folder="proyectos-de-ley", tema="salud", hecho="Octubre de 2025 a septiembre de 2026", iso="2026-09-06",
         h1="Sus proyectos recientes: salud en emergencias, títulos rurales y trabajo social",
         seo="Proyectos de César Revilla 2025-2026",
         desc="Los proyectos de ley recientes de César Revilla: acceso inmediato a salud en emergencias, formalización de títulos rurales, trabajadores sociales y personeros.",
         resumen="Su primer proyecto como diputado garantiza la atención inmediata en emergencias de salud. Antes impulsó la titulación rural y el trabajo social en empresas.",
         paras=["Como diputado del periodo 2026-2031, César Revilla presentó el 6 de septiembre de 2026 el Proyecto de Ley 00150/2026-2031-CD, que garantiza el acceso inmediato a los servicios de salud en emergencias para toda persona. Se encuentra en comisión.",
                "En la etapa final de su periodo como congresista presentó otras tres iniciativas: el PL 13397/2025-CR (27 de noviembre de 2025), que promueve la formalización de la propiedad agraria para que los gobiernos regionales financien mejor la inscripción de títulos de propiedad rural; el PL 12718/2025-CR (8 de octubre de 2025), que fomenta que las empresas públicas y privadas con más de 100 trabajadores contraten trabajadores sociales; y el PL 14091/2025-CR (26 de febrero de 2026), que otorga un día no laborable compensable a los personeros de mesa de las Elecciones Generales 2026 y que cuenta con dictamen.",
                "Según el mismo registro, a lo largo de su labor parlamentaria presentó 46 proyectos de ley, de los cuales 21 se convirtieron en ley."],
         keys=["vbp"], pend="Enlazar el expediente de cada proyecto en el portal del Congreso."),
    dict(slug="pl-2902-2022-cr", folder="proyectos-de-ley", tema="educacion", hecho="Presentado en 2022", iso=None,
         h1="Proyecto de Ley 2902/2022-CR: bachiller sin trabajo de investigación obligatorio",
         seo="Proyecto de Ley 2902/2022-CR (bachiller)",
         desc="El PL 2902/2022-CR, presentado por César Revilla, propone modificar la Ley Universitaria para que el grado de bachiller no exija un trabajo de investigación.",
         resumen="Propone que la aprobación de un trabajo de investigación deje de ser requisito obligatorio para obtener el grado de bachiller.",
         paras=["El congresista César Revilla Villanueva, del grupo parlamentario Fuerza Popular, presentó el Proyecto de Ley 2902/2022-CR.",
                "La iniciativa propone modificar el artículo 45.1 de la Ley 30220, Ley Universitaria, para excluir como requisito obligatorio, para obtener el grado de bachiller, la aprobación de un trabajo de investigación.",
                "Estado del proyecto: por confirmar en el sistema de seguimiento del Congreso."],
         keys=["pl2902"], pend="Consultar el expediente en el Congreso y agregar estado, comisión, dictamen y fecha de presentación."),
    dict(slug="puente-carnero-descolmatacion-tambogrande-las-lomas", tema="lluvias-y-drenaje", hecho="14 de octubre de 2026", iso="2026-10-14",
         h1="Puente Carnero: Revilla gestiona la descolmatación entre Las Lomas y Tambogrande",
         seo="Puente Carnero: descolmatación en Piura",
         desc="César Revilla recorrió el puente Carnero y gestionó ante el Midagri y la ANA la descolmatación de siete kilómetros para proteger parcelas y la carretera.",
         resumen="Revilla recorrió el puente Carnero y gestionó ante el Midagri y la ANA la intervención de unos siete kilómetros pendientes de descolmatación.",
         paras=["El 14 de octubre de 2026, el Congreso informó que el diputado César Revilla recorrió el puente Carnero, ubicado entre los distritos de Las Lomas y Tambogrande, en Piura.",
                "Durante la visita constató que aún quedan tramos pendientes de descolmatación. Gestionó ante el Ministerio de Desarrollo Agrario y Riego (Midagri) y la Autoridad Nacional del Agua (ANA) la intervención de unos siete kilómetros.",
                "El objetivo es proteger las parcelas agrícolas y prevenir afectaciones en la carretera Tambogrande-Las Lomas."],
         keys=["congreso1014"], pend="Agregar el oficio enviado al Midagri y a la ANA, y el avance de la intervención con fecha."),
    dict(slug="sullana-evacuacion-aerea-nina-insn-san-borja", tema="salud", hecho="18 de noviembre de 2026", iso="2026-11-18", pub="2026-11-18",
         h1="Sullana: Revilla coordinó la evacuación aérea de una niña a Lima",
         seo="Evacuación aérea de niña de Sullana a Lima",
         desc="César Revilla informó que su despacho coordinó con el SAMU y el Ministerio de Defensa la evacuación aérea de una niña de Sullana al INSN San Borja.",
         resumen="El despacho de Revilla coordinó con el SAMU y el Ministerio de Defensa el traslado aéreo urgente de una niña desde Sullana al INSN San Borja, en Lima.",
         paras=["El 18 de noviembre de 2026, el diputado César Revilla informó en su página oficial de Facebook que su despacho coordinó con el Servicio de Atención Móvil de Urgencias (SAMU) y el Ministerio de Defensa la evacuación aérea de una niña que necesitaba ser trasladada con urgencia desde Sullana a Lima.",
                "Según la publicación, el despacho se sumó al trabajo que venía realizando el Hospital de Especialidades Sullana para conseguir el traslado. La menor fue llevada al Instituto Nacional de Salud del Niño San Borja (INSN San Borja), en Lima, donde continúa recibiendo atención.",
                "Revilla se encontraba en el Congreso mientras se gestionaba la evacuación. «Cuando se trata de salvar una vida, no existen horarios, distancias ni trámites que puedan esperar», escribió.",
                "Revilla conoce de cerca el hospital: según su hoja de vida declarada al JNE, fue director del Hospital de Sullana entre 2015 y 2016. Por respeto a la menor y a su familia, esta ficha no publica sus datos personales."],
         keys=["fb1118", "eclara"], pend="Agregar la nota oficial del SAMU, el Minsa o el Hospital de Sullana cuando se publique, y una foto autorizada."),
    dict(slug="las-lomas-de-piura-luz-provisional-enosa", tema=None, hecho="2 de diciembre de 2026", iso="2026-12-02", pub="2026-12-02",
         h1="Las Lomas de Piura: visita de campo con ENOSA para llevar luz provisional",
         seo="Luz provisional en Las Lomas de Piura",
         desc="El 2 de diciembre de 2026, el equipo de César Revilla visitó el A.H. Las Lomas de Piura con vecinos y ENOSA: es factible acercar la factibilidad eléctrica.",
         resumen="En una visita de campo con vecinos y ENOSA se concluyó que es factible acercar el punto de factibilidad eléctrica del A.H. Las Lomas de Piura; siguen las gestiones técnicas y administrativas.",
         paras=["El 2 de diciembre de 2026, el equipo del diputado César Revilla participó en una visita de campo en el asentamiento humano (A.H.) Las Lomas de Piura, junto con la presidenta del A.H., María Milagros Peña Jiménez, vecinos y representantes de ENOSA.",
                "Se evaluó el pedido de los vecinos de reubicar el punto de factibilidad eléctrica, hoy en San Pablo, a un punto más cercano: Las Colinas de San Fernando. Según el reporte del equipo, se concluyó que sí es factible.",
                "Durante la verificación se comprobó que en la zona hay tendido eléctrico y muretes de luz. Corresponde ahora avanzar con las gestiones técnicas y administrativas; el afiche difundido por el equipo anuncia que pronto habrá luz provisional para el A.H.",
                "La información proviene del reporte de campo del equipo de César Revilla y de su publicación del 2 de diciembre en Facebook. Esta página no indica fecha de instalación, porque aún no se ha comunicado."],
         extra='<figure class="im-afiche"><img src="~/img/lomas-2dic/afiche-luz-provisional-las-lomas.jpg" width="879" height="1095" loading="lazy" alt="Afiche del equipo de César Revilla: Pronto luz provisional para el A.H. Las Lomas de Piura, con fotos de la visita de campo junto a vecinos"><figcaption>Afiche del equipo «Desde la Cancha» sobre la visita al A.H. Las Lomas de Piura.</figcaption></figure>',
         keys=["fb1202"], pend="Agregar la comunicación oficial de ENOSA o del Gobierno Regional, el código del expediente y la fecha prevista de instalación cuando existan."),
    dict(slug="vacuna-dengue-6-a-20-anos-piura", tema="salud", hecho="2 de diciembre de 2026", iso="2026-12-02", pub="2026-12-04",
         h1="Vacuna contra el dengue desde los 6 años: el MINSA amplía el rango de 6 a 20 años",
         seo="Vacuna contra el dengue desde los 6 años",
         desc="Tras la intervención del despacho de César Revilla, el MINSA anunció la vacuna contra el dengue de 6 a 20 años. Datos de Piura y qué hacer.",
         resumen="El MINSA anunció que la vacuna contra el dengue se amplía de 6 a 20 años en los distritos priorizados, tras la intervención del despacho del diputado César Revilla, que pidió incluir a los niños desde los 6 años.",
         paras=["El 2 de diciembre de 2026, el ministro de Salud, Luis Dyer, anunció al salir de la Comisión de Salud de la Cámara de Diputados que la vacunación contra el dengue se amplía al grupo de 6 a 20 años. Hasta entonces, la vacuna se aplicaba gratis a personas de 10 a 20 años en los distritos priorizados. Según el ministro, la ampliación se oficializa la semana siguiente.",
                "El despacho del diputado César Revilla intervino ante el Ministerio de Salud, mediante un oficio, para pedir que la vacuna contra el dengue llegue también a los niños desde los 6 años en Piura.",
                "El pedido responde a la situación de la región. Piura registró 11 233 casos de dengue hasta la semana epidemiológica 37 de 2026, la cifra más alta del país. Más del 25 % de los casos se dio en niños de 0 a 11 años, y de los 7 fallecidos, 4 eran niños de ese grupo de edad. En octubre, especialistas en salud pública ya planteaban evaluar la vacunación desde los 6 años por la alta incidencia en niños.",
                "Qué pueden hacer las familias: preguntar en su establecimiento de salud si su distrito está priorizado y cuándo le toca la vacuna a su hijo. Mientras tanto, lo más eficaz es evitar que el zancudo se reproduzca: lavar, escobillar y tapar los depósitos de agua; usar repelente, ropa clara de manga larga y mosquiteros. Ante síntomas, acudir al establecimiento de salud y no automedicarse.",
                "Los datos de casos y fallecidos corresponden a la Dirección Regional de Salud (Diresa) Piura, publicados en octubre de 2026."],
         extra='<h2 id="datos">Datos clave</h2><div class="table-wrap"><table><tbody><tr><th scope="row">Anuncio</th><td>2 de diciembre de 2026, ministro de Salud Luis Dyer, al salir de la Comisión de Salud de la Cámara de Diputados</td></tr><tr><th scope="row">Rango de edad</th><td>De 6 a 20 años (antes, de 10 a 20 años)</td></tr><tr><th scope="row">Dónde</th><td>Distritos priorizados por el MINSA</td></tr><tr><th scope="row">Oficialización</th><td>Anunciada para la semana siguiente al 2 de diciembre</td></tr><tr><th scope="row">Casos en Piura (2026)</th><td>11 233 hasta la semana epidemiológica 37 (cerrada el 23 de setiembre); la región con más casos del país</td></tr><tr><th scope="row">Niños afectados</th><td>Más del 25 % de los casos, en niños de 0 a 11 años</td></tr><tr><th scope="row">Fallecidos</th><td>7, de los cuales 4 eran niños de 0 a 11 años</td></tr><tr><th scope="row">Costo para las familias</th><td>Gratuita</td></tr></tbody></table></div><h2 id="flyers">Flyers de la campaña</h2><div class="gallery flyers"><figure><a href="~/img/dengue-vacuna/01-mas-ninos-de-piura-vacuna-dengue-6-a-20-anos.jpg" target="_blank" rel="noopener"><img src="~/img/dengue-vacuna/01-mas-ninos-de-piura-vacuna-dengue-6-a-20-anos.jpg" alt="Flyer: Más niños de Piura podrán vacunarse contra el dengue, desde los 6 hasta los 20 años; la gestión del despacho de César Revilla y el anuncio del MINSA" loading="lazy" width="1080" height="1350"></a><figcaption>Más niños de Piura podrán vacunarse contra el dengue, desde los 6 hasta los 20 años</figcaption></figure><figure><a href="~/img/dengue-vacuna/02-tu-hijo-tiene-entre-6-y-20-anos-vacuna-dengue.jpg" target="_blank" rel="noopener"><img src="~/img/dengue-vacuna/02-tu-hijo-tiene-entre-6-y-20-anos-vacuna-dengue.jpg" alt="Flyer: ¿Tu hijo tiene entre 6 y 20 años? Pronto podrá recibir gratis la vacuna contra el dengue, con foto de César Revilla con vecinas de Piura" loading="lazy" width="1080" height="1350"></a><figcaption>¿Tu hijo tiene entre 6 y 20 años? Pronto podrá recibir la vacuna contra el dengue</figcaption></figure><figure><a href="~/img/dengue-vacuna/03-dengue-piura-4-de-cada-7-fallecidos-ninos.jpg" target="_blank" rel="noopener"><img src="~/img/dengue-vacuna/03-dengue-piura-4-de-cada-7-fallecidos-ninos.jpg" alt="Flyer: 4 de cada 7 muertes por dengue en Piura fueron niños; por eso se intervino ante el MINSA para vacunar desde los 6 años" loading="lazy" width="1080" height="1350"></a><figcaption>4 de cada 7 fallecidos por dengue en Piura fueron niños</figcaption></figure><figure><a href="~/img/dengue-vacuna/04-cumplir-6-en-piura-vacuna-dengue.jpg" target="_blank" rel="noopener"><img src="~/img/dengue-vacuna/04-cumplir-6-en-piura-vacuna-dengue.jpg" alt="Flyer: torta con seis velas; cumplir 6 en Piura ahora trae un regalo que puede salvarle la vida: la vacuna contra el dengue" loading="lazy" width="1080" height="1350"></a><figcaption>Cumplir 6 en Piura ahora trae un regalo que puede salvarle la vida</figcaption></figure><figure><a href="~/img/dengue-vacuna/05-comunicado-del-zancudo-vacuna-desde-6-anos.jpg" target="_blank" rel="noopener"><img src="~/img/dengue-vacuna/05-comunicado-del-zancudo-vacuna-desde-6-anos.jpg" alt="Flyer: un zancudo enojado dice: mala noticia para mí, ahora vacunan desde los 6 años; déjalo sin casa: lava, escobilla y tapa tus depósitos de agua" loading="lazy" width="1080" height="1350"></a><figcaption>Comunicado del zancudo: mala noticia, ahora vacunan desde los 6 años</figcaption></figure></div>',
         keys=["rpp-dengue1202", "rpp-dengue1202b", "peru21-dengue", "walac-dengue1002"], pend="Agregar el número de la resolución ministerial que oficializa la ampliación, la lista de distritos priorizados de Piura y las cifras actualizadas de la Diresa cuando se publiquen."),
    dict(**{'slug': 'emergencia-sanitaria-dengue-oficio-revilla-minsa', 'tema': 'salud', 'hecho': '13 de diciembre de 2026', 'iso': '2026-12-13', 'pub': '2026-12-14', 'h1': 'Emergencia sanitaria por dengue: el oficio de César Revilla al Minsa y el decreto por 90 días', 'seo': 'Emergencia por dengue: pedido de Revilla', 'desc': 'El Gobierno declaró emergencia sanitaria nacional por 90 días por el dengue. Días antes, César Revilla pidió al Minsa evaluarla para Piura. Oficio y datos.', 'resumen': 'El Ejecutivo declaró la emergencia sanitaria nacional por 90 días (DS 021-2026-SA). Días antes, el despacho de César Revilla había pedido al Minsa evaluar la emergencia por dengue en Piura, con 22 538 casos al 1 de diciembre.', 'paras': ['El 13 de diciembre de 2026, el Poder Ejecutivo publicó el Decreto Supremo N.° 021-2026-SA, que declara la emergencia sanitaria a nivel nacional por 90 días calendario ante el riesgo de brotes y epidemias de enfermedades transmisibles asociadas al Fenómeno El Niño 2026-2027. La norma registra 125 811 casos de dengue en el país, un 250,9 % más que en 2025, y advierte que, sin intervenciones extraordinarias, el incremento proyectado podría superar la capacidad ordinaria de los servicios de salud.', 'Días antes, el 3 de diciembre, el despacho del diputado por Piura César Revilla envió el Oficio N.° 124-2026-2027/CMRV-CD al ministro de Salud, Luis Williams Dyer Fernández, para solicitar la evaluación urgente de una emergencia sanitaria por dengue en la región Piura. El oficio citó información del Centro Nacional de Epidemiología del Minsa: al 1 de diciembre, Piura acumulaba 22 538 casos de dengue, 91 casos graves y 23 fallecidos, en un contexto de lluvias que favorecen la reproducción del zancudo Aedes aegypti.', 'El documento pidió que, si la evaluación técnica lo determinaba, el plan de acción reforzara la capacidad hospitalaria de la región: camas de hospitalización y de cuidados intensivos (UCI), equipamiento, medicamentos e insumos, personal asistencial, vigilancia epidemiológica, diagnóstico oportuno y control vectorial. También pidió fortalecer las Unidades de Vigilancia Clínica (UVICLIN) para detectar a tiempo los casos con signos de alarma, y recordó el avance de la vacunación en Piura: 27 982 primeras dosis y 5 303 segundas dosis.', 'Tras la publicación del decreto, el diputado Revilla destacó la decisión del Ejecutivo y señaló que la declaratoria debe traducirse ahora en acciones inmediatas y recursos efectivos para Piura, una de las regiones más expuestas al dengue y a los efectos del Fenómeno El Niño, según la nota de prensa de su despacho.', 'El decreto dispone que el Ministerio de Salud, los gobiernos regionales, EsSalud, el Instituto Nacional de Salud, el SIS y otras entidades ejecuten el plan de acción y las contrataciones necesarias durante el periodo de emergencia sanitaria. La norma es de alcance nacional; el oficio de Revilla se refería a la región Piura.', 'Qué pueden hacer las familias: lavar, escobillar y tapar los depósitos de agua para que el zancudo no se reproduzca; usar repelente y ropa clara de manga larga; y, ante fiebre, dolor de cuerpo o signos de alarma, acudir de inmediato al establecimiento de salud y no automedicarse. Consulta también la <a href="~/gestion/vacuna-dengue-6-a-20-anos-piura.html">ficha sobre la vacuna contra el dengue de 6 a 20 años</a>.'], 'extra': '<h2 id="datos">Datos clave</h2><div class="table-wrap"><table><tbody><tr><th scope="row">Norma</th><td>Decreto Supremo N.° 021-2026-SA, publicado el 13 de diciembre de 2026</td></tr><tr><th scope="row">Alcance y plazo</th><td>Emergencia sanitaria a nivel nacional por 90 días calendario</td></tr><tr><th scope="row">Motivo</th><td>Riesgo de brotes y epidemias de enfermedades transmisibles por el Fenómeno El Niño 2026-2027 (dengue, leptospirosis, enfermedades diarreicas y sarampión)</td></tr><tr><th scope="row">Dengue en el país</th><td>125 811 casos, 250,9 % más que en 2025, según la norma</td></tr><tr><th scope="row">Pedido de Revilla</th><td>Oficio N.° 124-2026-2027/CMRV-CD al ministro de Salud, Luis Dyer, del 3 de diciembre de 2026</td></tr><tr><th scope="row">Piura al 1 de diciembre</th><td>22 538 casos de dengue (confirmados y probables), 91 casos graves y 23 fallecidos, según el oficio</td></tr><tr><th scope="row">Vacunación en Piura</th><td>27 982 primeras dosis y 5 303 segundas dosis contra el dengue, según el último reporte remitido al despacho</td></tr><tr><th scope="row">Quiénes ejecutan el plan</th><td>Minsa, gobiernos regionales, EsSalud, Instituto Nacional de Salud y SIS, entre otras entidades</td></tr></tbody></table></div><h2 id="oficio">El oficio, en PDF</h2><p><a href="~/documentos/oficio-124-2026-2027-cmrv-cd-emergencia-sanitaria-dengue-piura.pdf" target="_blank" rel="noopener">Descargar el Oficio N.° 124-2026-2027/CMRV-CD (PDF)</a>: solicitud de evaluación urgente de la emergencia sanitaria por dengue en la región Piura.</p><h2 id="fotos">Declaraciones a la prensa</h2><div class="gallery"><figure><a href="~/img/emergencia-dengue/cesar-revilla-declara-a-la-prensa-emergencia-dengue-piura.jpg" target="_blank" rel="noopener"><img src="~/img/emergencia-dengue/cesar-revilla-declara-a-la-prensa-emergencia-dengue-piura.jpg" alt="César Revilla habla ante micrófonos de ANP, RPP, Canal N y Latina Noticias en el Congreso sobre la emergencia por dengue en Piura" loading="lazy" width="1000" height="1333"></a><figcaption>El diputado César Revilla atiende a la prensa en el Congreso.</figcaption></figure><figure><a href="~/img/emergencia-dengue/cesar-revilla-pide-emergencia-sanitaria-dengue-piura-camaras.jpg" target="_blank" rel="noopener"><img src="~/img/emergencia-dengue/cesar-revilla-pide-emergencia-sanitaria-dengue-piura-camaras.jpg" alt="Primer plano de César Revilla declarando sobre la emergencia sanitaria por dengue en Piura, con una cámara de televisión al frente" loading="lazy" width="1000" height="1333"></a><figcaption>César Revilla sobre el pedido de emergencia sanitaria por dengue para Piura.</figcaption></figure><figure><a href="~/img/emergencia-dengue/cesar-revilla-dengue-piura-declaraciones-congreso.jpg" target="_blank" rel="noopener"><img src="~/img/emergencia-dengue/cesar-revilla-dengue-piura-declaraciones-congreso.jpg" alt="César Revilla en declaraciones sobre dengue, camas UCI y vigilancia clínica en Piura" loading="lazy" width="1000" height="1333"></a><figcaption>Declaraciones del diputado por Piura sobre la respuesta al dengue.</figcaption></figure></div>', 'keys': ['infobae-ds021', 'correo-ds021', 'oficio124'], 'pend': 'Agregar el enlace al decreto en El Peruano, el plan de acción (Anexo I), el presupuesto asignado a Piura y la respuesta del Minsa al oficio cuando se publiquen.'}),
    dict(**dict({'slug': 'que-es-chutuque-aliviadero-rio-piura-video-psi-ana-anin', 'tema': 'lluvias-y-drenaje', 'hecho': '15 de diciembre de 2026', 'iso': '2026-12-15', 'pub': '2026-12-15', 'h1': '¿Qué es Chutuque? El aliviadero que busca bajar el caudal del río Piura', 'seo': '¿Qué es Chutuque? Aliviadero del río Piura', 'desc': 'Qué es el canal Chutuque, dónde queda, para qué sirve y quién lo trabaja. Video de la primera reunión técnica entre PSI, ANA y ANIN para proteger al Bajo Piura.', 'resumen': 'Chutuque es el canal aliviadero que lleva agua del río Piura a la laguna La Niña, en Sechura, para reducir el riesgo de inundación en el Bajo Piura. Aquí, qué es, cómo avanza y el video de la reunión técnica PSI, ANA y ANIN.', 'paras': ['Chutuque es el nombre del canal aliviadero con el que el Estado busca que el río Piura tenga una salida más segura hacia la laguna La Niña, en la provincia de Sechura, y que el Bajo Piura tenga menos riesgo de inundación cuando lleguen las lluvias del Fenómeno El Niño.', 'El 6 de noviembre de 2026, la presidenta Keiko Fujimori anunció que la salida del río Piura sería por Chutuque y no por el «Río Loco», en Cristo Nos Valga, según Diario Correo. El Comercio explicó el 10 de diciembre que el canal tiene una pendiente irregular que limitaba su capacidad, y que la obra mejora una estructura ya existente con una pendiente uniforme, bordos de 4 a 6 metros y una sección más ancha.', 'El 13 de diciembre, la ANA informó que dirige técnicamente el reforzamiento junto con la Fundación Romero y Buenaventura: elevación de diques, conformación de bordos y reforzamiento de taludes en el primer tramo, con 20 máquinas. Como el agua de lluvia impide que la maquinaria entre al cauce, los trabajos se hacen desde los laterales.', 'El 15 de diciembre se difundió un video de la primera reunión técnica entre el PSI, la ANA y la ANIN en el canal: es el trabajo que busca que el río Piura tenga menos caudal en el Bajo Piura.'], 'extra': '<h2 id="video">Video: la primera reunión técnica en el canal</h2><figure class="im-video"><video controls preload="none" playsinline poster="~/img/chutuque/poster-chutuque.jpg" title="Reunión técnica entre PSI, ANA y ANIN en el canal Chutuque, Piura" aria-label="Reunión técnica entre PSI, ANA y ANIN en el canal Chutuque, Piura"><source src="~/img/chutuque/video-chutuque-reunion-psi-ana-anin.mp4" type="video/mp4"></video><figcaption>Primera reunión técnica entre el PSI, la ANA y la ANIN en el canal Chutuque · 1 min 10 s · 15 de diciembre de 2026</figcaption></figure><p>El video muestra el trabajo en campo: el PSI avanza con el levantamiento topográfico, la ANIN con el modelamiento hidráulico y se revisa el primer tramo con la salida hacia Salinas. La meta que se repite en el video es dar tranquilidad al Bajo Piura para que no se inunde.</p><h2 id="datos">Datos clave del canal</h2><div class="table-wrap"><table><tbody><tr><th scope="row">Qué es</th><td>Canal aliviadero del río Piura</td></tr><tr><th scope="row">Dónde</th><td>Provincia de Sechura, Bajo Piura</td></tr><tr><th scope="row">Hacia dónde lleva el agua</th><td>Laguna La Niña, pasando por Las Salinas</td></tr><tr><th scope="row">Pendiente y sección</th><td>1 m por km; base de 35 m y parte superior de 45 m, según El Comercio</td></tr><tr><th scope="row">Bordos (diques laterales)</th><td>De 4 a 6 metros de altura</td></tr><tr><th scope="row">Capacidad estimada</th><td>600 a 800 m³/s, sujeta al modelamiento hidráulico (ingeniero de la ANA)</td></tr><tr><th scope="row">Quién ejecuta</th><td>ANA, con la Fundación Romero y Buenaventura; PSI en el tramo hacia La Niña; ANIN en el modelamiento</td></tr><tr><th scope="row">Anuncio de la presidenta</th><td>El 6 de noviembre de 2026, Keiko Fujimori dijo que la salida del río Piura sería por Chutuque y no por el «Río Loco» (Cristo Nos Valga)</td></tr><tr><th scope="row">Avance reciente</th><td>Primer tramo de más de 3 km, con 20 máquinas, según El Comercio (13 de diciembre)</td></tr></tbody></table></div><p>Las cifras de longitud y tramos cambian según la fuente: el ministro de Desarrollo Agrario habló en noviembre de unos 18 km en tres tramos, y El Comercio detalla el primer tramo de más de 3 km. Esta ficha se actualizará cuando haya cifras oficiales.</p><h2 id="faq">Preguntas frecuentes sobre Chutuque</h2><details class="faq"><summary>¿Qué es Chutuque?</summary><p>Chutuque es un canal aliviadero en la provincia de Sechura, en el Bajo Piura. Sirve para que parte del agua del río Piura salga hacia la laguna La Niña y no desborde aguas abajo cuando llegan las lluvias del Fenómeno El Niño.</p></details><details class="faq"><summary>¿Dónde queda el canal de Chutuque?</summary><p>En la provincia de Sechura, región Piura, en la zona del Bajo Piura. Según El Comercio, el agua llega hasta la laguna La Niña pasando por Las Salinas.</p></details><details class="faq"><summary>¿Para qué sirve el aliviadero de Chutuque?</summary><p>Para reducir el riesgo de inundaciones en el Bajo Piura: al aumentar la capacidad del canal, una parte mayor del caudal del río Piura se desvía hacia la laguna La Niña.</p></details><details class="faq"><summary>¿Quiénes trabajan en Chutuque?</summary><p>Según la prensa, la Autoridad Nacional del Agua (ANA) dirige técnicamente el reforzamiento junto con la Fundación Romero y la minera Buenaventura. El Programa Subsectorial de Irrigaciones (PSI) y la Autoridad Nacional de Infraestructura (ANIN) también participan en los estudios y tramos del canal.</p></details><details class="faq"><summary>¿Cuándo terminan los trabajos en Chutuque?</summary><p>El Comercio recogió el 10 de diciembre que un ingeniero de la ANA estimaba terminar a fines de diciembre, según el clima. El 13 de diciembre informó de un plazo de 15 días para el primer tramo. Son plazos de la prensa y pueden cambiar.</p></details><details class="faq"><summary>¿Qué capacidad tendrá el canal?</summary><p>Un ingeniero de la ANA estimó entre 600 y 800 metros cúbicos por segundo, según El Comercio, pero esa cifra depende todavía del modelamiento hidráulico.</p></details>', 'keys': ['ec-chutuque1210', 'ec-chutuque1213', 'correo-chutuque1107'], 'pend': 'Agregar la longitud oficial del canal, el caudal final tras el modelamiento hidráulico y la fecha de culminación cuando las entidades los publiquen.'}, faq=[('¿Qué es Chutuque?', 'Chutuque es un canal aliviadero en la provincia de Sechura, en el Bajo Piura. Sirve para que parte del agua del río Piura salga hacia la laguna La Niña y no desborde aguas abajo cuando llegan las lluvias del Fenómeno El Niño.'), ('¿Dónde queda el canal de Chutuque?', 'En la provincia de Sechura, región Piura, en la zona del Bajo Piura. Según El Comercio, el agua llega hasta la laguna La Niña pasando por Las Salinas.'), ('¿Para qué sirve el aliviadero de Chutuque?', 'Para reducir el riesgo de inundaciones en el Bajo Piura: al aumentar la capacidad del canal, una parte mayor del caudal del río Piura se desvía hacia la laguna La Niña.'), ('¿Quiénes trabajan en Chutuque?', 'Según la prensa, la Autoridad Nacional del Agua (ANA) dirige técnicamente el reforzamiento junto con la Fundación Romero y la minera Buenaventura. El Programa Subsectorial de Irrigaciones (PSI) y la Autoridad Nacional de Infraestructura (ANIN) también participan en los estudios y tramos del canal.'), ('¿Cuándo terminan los trabajos en Chutuque?', 'El Comercio recogió el 10 de diciembre que un ingeniero de la ANA estimaba terminar a fines de diciembre, según el clima. El 13 de diciembre informó de un plazo de 15 días para el primer tramo. Son plazos de la prensa y pueden cambiar.'), ('¿Qué capacidad tendrá el canal?', 'Un ingeniero de la ANA estimó entre 600 y 800 metros cúbicos por segundo, según El Comercio, pero esa cifra depende todavía del modelamiento hidráulico.')], ld=[{'@context': 'https://schema.org', '@type': 'VideoObject', 'name': 'Reunión técnica entre PSI, ANA y ANIN en el canal Chutuque, Piura', 'description': 'Primera reunión técnica entre el PSI, la ANA y la ANIN en el canal aliviadero Chutuque, en Sechura, para reducir el caudal del río Piura en el Bajo Piura.', 'thumbnailUrl': [BASE + '/img/chutuque/poster-chutuque.jpg'], 'uploadDate': '2026-12-15', 'duration': 'PT1M10S', 'contentUrl': BASE + '/img/chutuque/video-chutuque-reunion-psi-ana-anin.mp4', 'inLanguage': 'es-PE'}])),
]
for f in FICHAS:
    f.setdefault("folder", "gestion")
    f["path"] = f"{f['folder']}/{f['slug']}.html"

# ---------- Guías ciudadanas ----------
DIP_ROWS = [
    ("César Revilla", "Fuerza Popular", "23,816"),
    ("Eduardo Castillo", "No indicado en la fuente (reelecto)", "21,130"),
    ("Félix Chang", "Renovación Popular", "13,945"),
    ("Carmela Paucará", "Fuerza Popular", "7,896"),
    ("María Silupú", "Fuerza Popular", "5,298"),
    ("Miguel Huamán", "Partido del Buen Gobierno", "5,191"),
    ("Henry Albañil", "Partido Cívico OBRAS", "5,049"),
]
dip_table = ("<table><thead><tr><th>#</th><th>Diputado</th><th>Partido</th><th>Votos preferenciales</th></tr></thead><tbody>"
             + "".join(f"<tr><td>{i}</td><td>{n}</td><td>{p}</td><td>{v}</td></tr>" for i, (n, p, v) in enumerate(DIP_ROWS, 1))
             + "</tbody></table>")

GUIAS = [
    dict(slug="diputados-de-piura-2026-2031", iso=PUB,
         h1="Diputados de Piura 2026–2031: quiénes son y cuántos votos obtuvieron",
         seo="Diputados de Piura 2026–2031: quiénes son",
         desc="Los siete diputados de Piura para 2026–2031, con partido y votos preferenciales, y la senadora regional. Datos del JNE y de la prensa.",
         resumen="Piura eligió siete diputados para 2026–2031. César Revilla encabezó la votación con 23,816 votos preferenciales.",
         card="Lista completa, partidos y votos.",
         html=f"""<h2>Lista de diputados por Piura</h2>
{dip_table}
<p class="upd">Votos y partidos según la nota de El Tiempo del 27 de junio de 2026; el partido de César Revilla, según Canal N.</p>
<h2>Cómo se entregaron las credenciales</h2>
<p>El Jurado Nacional de Elecciones entregó las credenciales a los representantes de Piura el viernes 26 de junio de 2026, para el periodo 2026–2031. Según la nota, Fuerza Popular obtuvo cuatro de las siete curules.</p>
<h2>Senadora por Piura</h2>
<p>Piura tiene una representante en el Senado: Karla Schaefer, de Fuerza Popular, acreditada previamente por el JNE.</p>
<h2>Más información</h2>
<p>Conoce <a href="~/guias/que-hace-un-diputado-del-peru.html">qué hace un diputado</a> y <a href="~/gestion/revilla-lidera-votacion-piura-2026.html">cómo fue la votación de César Revilla</a>.</p>""",
         keys=["acred", "canaln"]),
    dict(slug="que-hace-un-diputado-del-peru", iso=PUB,
         h1="Qué hace un diputado en el Perú: funciones de la Cámara de Diputados",
         seo="Qué hace un diputado del Perú: funciones",
         desc="Funciones de la Cámara de Diputados del Perú y diferencias con el Senado, en el Congreso bicameral que inició funciones el 27 de julio de 2026.",
         resumen="Desde el 27 de julio de 2026 el Congreso es bicameral: los diputados presentan y aprueban leyes y ejercen control político.",
         card="Funciones de la Cámara de Diputados y del Senado.",
         html="""<h2>Un Congreso con dos cámaras</h2>
<p>Las nuevas autoridades asumieron funciones el 27 de julio de 2026. El Senado tiene como mínimo 60 senadores y la Cámara de Diputados, al menos 130 diputados. Ambas cámaras fueron elegidas por voto popular para ejercer funciones durante cinco años.</p>
<h2>Funciones de la Cámara de Diputados</h2>
<ul class="clean">
<li>Presentar, debatir, aprobar, modificar y derogar proyectos de ley. Todo proyecto ingresa primero a esta cámara.</li>
<li>Ejercer control político mediante pedidos de información, citaciones, interpelaciones, estaciones de preguntas y censuras a ministros.</li>
<li>Admitir e investigar denuncias constitucionales y poder iniciar acusaciones constitucionales.</li>
<li>Citar y exigir información a gobernadores regionales, según el artículo 145 de su reglamento.</li>
</ul>
<h2>Funciones del Senado</h2>
<ul class="clean">
<li>Revisar, aprobar, modificar o rechazar los proyectos enviados por la Cámara de Diputados.</li>
<li>Ejercer control político sobre determinados actos normativos del Poder Ejecutivo.</li>
<li>Resolver las acusaciones constitucionales presentadas por la Cámara de Diputados.</li>
<li>Elegir, ratificar, designar o remover altas autoridades, como magistrados del Tribunal Constitucional, el Defensor del Pueblo, el Contralor General y directores del Banco Central de Reserva.</li>
</ul>
<h2>Y en Piura</h2>
<p>Piura tiene siete diputados y una senadora. Mira la <a href="~/guias/diputados-de-piura-2026-2031.html">lista completa con sus votos</a>.</p>""",
         keys=["bicam"]),
    dict(slug="semana-de-representacion-que-es", iso=PUB,
         h1="Semana de Representación: qué es y cómo se vive en Piura",
         seo="Semana de Representación: qué es",
         desc="Qué es la Semana de Representación del Congreso, qué hacen los parlamentarios en sus regiones y cómo plantear tu caso al despacho de César Revilla.",
         resumen="Es el periodo en que los parlamentarios regresan a sus regiones para escuchar a la ciudadanía, recibir denuncias y fiscalizar.",
         card="Qué hacen los parlamentarios cuando vuelven a la región.",
         html="""<h2>Qué es</h2>
<p>La Semana de Representación es el periodo en que los parlamentarios regresan a sus regiones. Durante esa semana escuchan a la ciudadanía, reciben denuncias, fiscalizan a las autoridades y rinden cuentas sobre su labor. El Congreso la presenta como un momento para fortalecer el vínculo con la población.</p>
<h2>Un ejemplo en Piura</h2>
<p>Siendo presidente de la Comisión de Seguimiento a la Reconstrucción con Cambios, César Revilla se reunió en Piura con autoridades locales y evaluó los sistemas de salud como parte de su Semana de Representación. Más en la <a href="~/gestion/comision-reconstruccion-nino-costero.html">ficha de la comisión</a>.</p>
<h2>Cómo plantear tu caso</h2>
<p>Si quieres que el despacho de César Revilla conozca un problema de tu distrito, escríbenos desde la página de <a href="~/contacto.html">contacto</a> indicando la provincia y el tema.</p>
<p class="upd">Para ver otras guías sobre el Congreso, revisa <a href="~/guias/que-hace-un-diputado-del-peru.html">qué hace un diputado</a>.</p>
PEND_SEMANA""",
         keys=["semana", "radio"], pend="Publicar el calendario de las próximas semanas de representación (fecha, provincia y actividades) y confirmar el canal oficial para recibir casos."),
    dict(slug="que-ha-hecho-cesar-revilla-por-piura", iso=PUB,
         h1="¿Qué ha hecho César Revilla por Piura? Sus principales gestiones",
         seo="¿Qué ha hecho César Revilla por Piura?",
         desc="Resumen con fuentes de lo que ha hecho César Revilla por Piura: Universidad de Huancabamba, Plan Hidráulico, El Niño, reconstrucción, salud y seguridad.",
         resumen="Universidad de Huancabamba, Plan Hidráulico de Piura, recursos ante El Niño, reconstrucción y sesiones del Congreso en la región.",
         card="Sus gestiones por Piura, en un solo lugar.",
         html="""<h2>Educación</h2>
<p>Es autor del proyecto que dio origen a la <a href="~/gestion/universidad-nacional-de-huancabamba-ley-32162.html">Ley 32162, que crea la Universidad Nacional de Huancabamba</a>, aprobada por el Pleno con 75 votos en 2024.</p>
<h2>Agua y agricultura</h2>
<p>Su proyecto que declara de interés nacional el <a href="~/gestion/plan-hidraulico-piura-pl-7131.html">Plan Hidráulico de Piura</a> se aprobó por unanimidad en 2025. También respaldó la <a href="~/gestion/represa-tapa-de-cuy-sechura.html">represa Tapa de Cuy en Sechura</a>, que ampliaría la frontera agrícola en 3500 hectáreas.</p>
<h2>Fenómeno El Niño y lluvias</h2>
<p>En 2026 informó que el crédito suplementario destinó <a href="~/gestion/el-nino-2026-credito-suplementario-piura.html">S/ 300 millones para mitigar El Niño, de los cuales entre 60 y 70 irían a Piura</a>, y pidió un <a href="~/gestion/drenaje-pluvial-piura-fenomeno-el-nino.html">sistema integral de drenaje pluvial</a> para la región. Lee la guía <a href="~/guias/cesar-revilla-fenomeno-el-nino.html">César Revilla y el Fenómeno El Niño</a>.</p>
<h2>Reconstrucción</h2>
<p>Presidió la <a href="~/gestion/comision-reconstruccion-nino-costero.html">comisión de seguimiento a la Reconstrucción</a>, llevó una <a href="~/gestion/reconstruccion-audiencia-alcaldes-piura-2022.html">audiencia con los alcaldes de Piura</a> para destrabar recursos y propuso sesionar en el <a href="~/gestion/km-980-sesion-descentralizada-reconstruccion.html">km 980</a>, con los damnificados del Niño Costero.</p>
<h2>Salud</h2>
<p>Defendió el <a href="~/gestion/hospital-alta-complejidad-piura.html">Hospital de Alta Complejidad de Piura</a> y es autor del <a href="~/gestion/cas-covid-pl-2204-personal-de-salud.html">proyecto CAS COVID</a> para el personal de salud, aprobado con 112 votos.</p>
<h2>Seguridad y presupuesto</h2>
<p>Llevó a Piura la <a href="~/gestion/crimen-organizado-sesion-descentralizada-piura-2025.html">comisión contra el crimen organizado</a> que presidía y la <a href="~/gestion/comision-economia-sesion-descentralizada-piura.html">Comisión de Economía</a>. También alertó sobre un <a href="~/gestion/presupuesto-piura-recorte-mef.html">intento de recorte del presupuesto regional</a>.</p>
<h2>Por provincia</h2>
<p>Revisa las gestiones en <a href="~/piura/provincia-de-piura.html">Piura</a>, <a href="~/piura/huancabamba.html">Huancabamba</a> y <a href="~/piura/sechura.html">Sechura</a>, o mira <a href="~/cifras.html">todo en cifras</a>.</p>""",
         keys=["huanca1", "planhid", "nino26", "alcaldes22", "cas", "crimen2"]),
    dict(slug="cesar-revilla-fenomeno-el-nino", iso=PUB,
         h1="César Revilla y el Fenómeno El Niño: lo que ha planteado y logrado",
         seo="César Revilla y el Fenómeno El Niño",
         desc="Lo que ha hecho César Revilla frente al Fenómeno El Niño en Piura: recursos en 2026, drenaje pluvial, apoyo al Ejecutivo en 2023 y la reconstrucción.",
         resumen="Desde 2021 sigue la reconstrucción del Niño Costero y en 2023 y 2026 impulsó recursos y medidas para enfrentar El Niño en Piura.",
         card="Recursos, drenaje y reconstrucción frente a El Niño.",
         html="""<h2>2026: recursos y preparación</h2>
<p>En julio de 2026 informó que el crédito suplementario aprobado incluyó <a href="~/gestion/el-nino-2026-credito-suplementario-piura.html">unos S/ 300 millones directos para mitigar El Niño, de los cuales entre 60 y 70 millones irían a Piura</a>, y que los gobiernos regionales y locales podían reorientar recursos ordinarios no comprometidos hacia la emergencia. En agosto, en RPP, insistió en <a href="~/gestion/el-nino-2026-preparacion-piura.html">priorizar la preparación</a>. En agosto también propuso <a href="~/gestion/agenda-2026-2031-pobreza-seguridad.html">compras rápidas de coberturas térmicas y alimento para ganado</a> en zonas afectadas.</p>
<h2>Drenaje pluvial para Piura</h2>
<p>En octubre de 2026 advirtió que las lluvias evidenciaron la vulnerabilidad de la región y pidió un <a href="~/gestion/drenaje-pluvial-piura-fenomeno-el-nino.html">sistema integral de drenaje pluvial</a>, con el perfil ya culminado por la Autoridad Nacional de Infraestructura.</p>
<h2>Agua y ríos</h2>
<p>Su proyecto del <a href="~/gestion/plan-hidraulico-piura-pl-7131.html">Plan Hidráulico de Piura</a>, aprobado por unanimidad, ordena las inversiones en ríos, drenaje y riego.</p>
<h2>2023: la Comisión de Economía frente a El Niño</h2>
<p>Como presidente de la Comisión de Economía, ofreció <a href="~/gestion/el-nino-2023-comision-economia-facilidades.html">eliminar las trabas para que el Ejecutivo atendiera a la población vulnerable</a> y respaldó el crédito suplementario para la emergencia.</p>
<h2>Reconstrucción tras el Niño Costero</h2>
<p>Presidió la <a href="~/gestion/comision-reconstruccion-nino-costero.html">comisión de seguimiento a la Reconstrucción con Cambios</a> y escuchó en Piura a los <a href="~/gestion/reconstruccion-audiencia-alcaldes-piura-2022.html">alcaldes que pedían presupuesto</a> para obras pendientes.</p>
<p class="upd">Más en el tema <a href="~/temas/lluvias-y-drenaje.html">Lluvias y drenaje pluvial en Piura</a>.</p>""",
         keys=["nino26", "rpp26", "dren", "planhid", "candados", "alcaldes22"]),
    dict(slug="como-pedir-informacion-publica-peru", iso=PUB,
         h1="Cómo pedir información pública a una entidad del Estado en el Perú",
         seo="Cómo pedir información pública en el Perú",
         desc="Guía práctica para solicitar información pública a una entidad: dónde presentar el pedido, plazo de respuesta de 10 días hábiles y costos de reproducción.",
         resumen="Cualquier persona puede pedir información pública a una entidad. La respuesta debe darse en 10 días hábiles, según el DL 1353.",
         card="Pasos, plazos y costos para pedir información a una entidad.",
         html="""<h2>Paso a paso</h2>
<ol class="clean">
<li><strong>Identifica la entidad</strong> que tiene la información (municipalidad, gobierno regional, ministerio, hospital).</li>
<li><strong>Presenta la solicitud</strong> por el formulario virtual de la entidad, por correo electrónico (si lo habilita) o en su mesa de partes. Describe con precisión qué documento o dato necesitas.</li>
<li><strong>Espera la respuesta:</strong> la solicitud debe atenderse en un plazo de diez (10) días hábiles desde su presentación, según el Decreto Legislativo 1353 y su reglamento.</li>
</ol>
<h2>Si piden más tiempo</h2>
<p>La prórroga es excepcional. Solo procede si cumplir el plazo es materialmente imposible por falta comprobada de capacidad logística, operativa o de recursos humanos, o por un volumen significativo de información. La entidad debe comunicarlo, por única vez y de forma fundamentada, dentro de los dos (2) días hábiles de recibida la solicitud.</p>
<h2>Cuánto cuesta</h2>
<p>Solo se cobra el costo de reproducción, según el TUPA de cada entidad. Como ejemplo, la Biblioteca Nacional cobra S/ 0.10 por folio de copia simple y S/ 1.00 por CD, y el envío por correo es gratuito. Confirma el costo en la entidad a la que pidas la información.</p>
<h2>Si no te responden</h2>
<p>Consulta en gob.pe los recursos disponibles ante la autoridad de transparencia y acceso a la información pública.</p>
<h2>Relacionado</h2>
<p>La sección de <a href="~/transparencia.html">transparencia</a> reúne las fuentes oficiales sobre la labor de César Revilla.</p>""",
         keys=["bn", "gobpe"], pend="Confirmar si el despacho ofrecerá orientación a vecinos para estos pedidos; de ser así, agregar el canal."),
    dict(slug="fuerza-popular-congreso-2026-2031", iso=PUB,
         h1="Fuerza Popular en el Congreso 2026–2031: cuántos diputados y senadores tiene",
         seo="Fuerza Popular en el Congreso 2026–2031",
         desc="Fuerza Popular tiene 41 de 130 diputados y 22 de 60 senadores. Voceros, bancada y los diputados de Piura, entre ellos César Revilla.",
         resumen="Según el conteo final de la ONPE, Fuerza Popular obtuvo 41 de los 130 diputados y 22 de los 60 senadores, la mayor bancada de ambas cámaras.",
         card="Bancada, voceros y representantes de Piura.",
         faq=[("¿Cuántos diputados tiene Fuerza Popular?", "41 de los 130 diputados, según el conteo al 100% de la ONPE publicado por Infomercado el 17 de junio de 2026."),
              ("¿Cuántos senadores tiene Fuerza Popular?", "22 de los 60 senadores, según la misma fuente."),
              ("¿Quiénes son los voceros de Fuerza Popular en el Congreso?", "En la Cámara de Diputados, Cecilia Chacón es la vocera titular y Arturo Alegría el alterno. En el Senado, Patricia Juárez es la vocera principal y Víctor Flores el alterno, según Gestión (11 de julio de 2026)."),
              ("¿Qué diputados de Fuerza Popular hay por Piura?", "Fuerza Popular obtuvo cuatro de las siete curules de Piura. César Revilla encabezó la votación regional con 23,816 votos preferenciales, y la senadora Karla Schaefer también es de Fuerza Popular.")],
         html=f"""<h2>Así quedó el reparto de curules</h2>
<table><thead><tr><th>Partido</th><th>Diputados (de 130)</th><th>Senadores (de 60)</th><th>Total</th></tr></thead><tbody>
<tr><td>Fuerza Popular</td><td>41</td><td>22</td><td>63</td></tr>
<tr><td>Juntos por el Perú</td><td>32</td><td>14</td><td>46</td></tr>
<tr><td>Partido del Buen Gobierno</td><td>18</td><td>7</td><td>25</td></tr>
<tr><td>Renovación Popular</td><td>15</td><td>8</td><td>23</td></tr>
<tr><td>Partido Cívico Obras</td><td>14</td><td>5</td><td>19</td></tr>
<tr><td>Ahora Nación</td><td>10</td><td>4</td><td>14</td></tr>
</tbody></table>
<p class="upd">Cifras del conteo al 100% de la ONPE (13 de junio de 2026), según Infomercado.</p>
<h2>Voceros de la bancada</h2>
<p>El 11 de julio de 2026 Fuerza Popular designó a Cecilia Chacón como vocera en la Cámara de Diputados, con Arturo Alegría como alterno, y a Patricia Juárez como vocera en el Senado, con Víctor Flores como alterno.</p>
<h2>César Revilla en la bancada</h2>
<p>César Revilla es diputado por Piura de Fuerza Popular para 2026–2031. El 1 de octubre de 2026, Infobae lo presentó como vocero de la bancada de diputados al informar su posición sobre el <a href="~/guias/facultades-legislativas-2026-cesar-revilla.html">pedido de facultades legislativas</a>. El 14 de octubre, el Congreso informó que <a href="~/gestion/puente-carnero-descolmatacion-tambogrande-las-lomas.html">recorrió el puente Carnero y gestionó la descolmatación pendiente</a> ante el Midagri y la ANA.</p>
<h2>La Mesa Directiva</h2>
<p>La Cámara de Diputados eligió presidente a Oscar Reto Otero, del Partido del Buen Gobierno, con 74 votos para la lista 1. Antes de la elección, César Revilla dijo que su bancada aún no definía si buscaría presidir la Mesa.</p>
<h2>Más información</h2>
<p>Revisa cómo está conformado el <a href="~/guias/congreso-bicameral-peru-2026-2031.html">Congreso bicameral</a> y quiénes son los <a href="~/guias/diputados-de-piura-2026-2031.html">diputados de Piura</a>.</p>""",
         keys=["infomercado26", "gestionvoc", "reto", "canaln26", "infobae1001", "congreso1014", "acred"]),
    dict(slug="congreso-bicameral-peru-2026-2031", iso=PUB,
         h1="Congreso bicameral del Perú 2026–2031: cómo está conformado",
         seo="Congreso bicameral del Perú 2026–2031",
         desc="El Congreso del Perú 2026–2031 tiene 60 senadores y 130 diputados. Reparto por partido, Mesa Directiva y qué cambia con la bicameralidad.",
         resumen="Desde el 27 de julio de 2026 el Congreso peruano tiene dos cámaras: 60 senadores y 130 diputados, elegidos por cinco años.",
         card="Senadores, diputados y reparto por partido.",
         faq=[("¿Cuántos congresistas tiene el Perú desde 2026?", "190 parlamentarios: 60 senadores y 130 diputados."),
              ("¿Desde cuándo es bicameral el Congreso del Perú?", "Desde el 27 de julio de 2026, cuando asumieron las nuevas autoridades, según Diario Correo."),
              ("¿Quién preside la Cámara de Diputados?", "Oscar Reto Otero, del Partido del Buen Gobierno, elegido con 74 votos para el periodo 2026–2027."),
              ("¿Cuánto dura el mandato de un diputado o senador?", "Cinco años: 2026–2031.")],
         html="""<h2>Dos cámaras, 190 parlamentarios</h2>
<p>El Congreso de la República dejó de ser unicameral el 27 de julio de 2026. La Cámara de Diputados tiene 130 miembros y el Senado, 60. Ambas cámaras fueron elegidas por voto popular para el periodo 2026–2031.</p>
<h2>Reparto por partido</h2>
<table><thead><tr><th>Partido</th><th>Diputados</th><th>Senadores</th></tr></thead><tbody>
<tr><td>Fuerza Popular</td><td>41</td><td>22</td></tr>
<tr><td>Juntos por el Perú</td><td>32</td><td>14</td></tr>
<tr><td>Partido del Buen Gobierno</td><td>18</td><td>7</td></tr>
<tr><td>Renovación Popular</td><td>15</td><td>8</td></tr>
<tr><td>Partido Cívico Obras</td><td>14</td><td>5</td></tr>
<tr><td>Ahora Nación</td><td>10</td><td>4</td></tr>
</tbody></table>
<p class="upd">Conteo al 100% de la ONPE, según Infomercado (17 de junio de 2026). Se listan los seis partidos con mayor representación.</p>
<h2>Mesa Directiva de Diputados</h2>
<p>Oscar Reto Otero, del Partido del Buen Gobierno, fue elegido presidente de la Cámara de Diputados para 2026–2027 con 74 votos.</p>
<h2>Qué hace cada cámara</h2>
<p>Lee <a href="~/guias/que-hace-un-diputado-del-peru.html">qué hace un diputado</a> y <a href="~/guias/que-hace-un-senador-del-peru.html">qué hace un senador</a>. Para ver la bancada más numerosa, consulta <a href="~/guias/fuerza-popular-congreso-2026-2031.html">Fuerza Popular en el Congreso</a>.</p>""",
         keys=["infomercado26", "bicam", "reto"]),
    dict(slug="que-hace-un-senador-del-peru", iso=PUB,
         h1="Qué hace un senador en el Perú y en qué se diferencia de un diputado",
         seo="Qué hace un senador del Perú: funciones",
         desc="Funciones del Senado del Perú: revisa leyes, resuelve acusaciones constitucionales y elige altas autoridades. Diferencias con la Cámara de Diputados.",
         resumen="El Senado revisa las leyes que aprueba Diputados, resuelve las acusaciones constitucionales y elige o ratifica a altas autoridades del Estado.",
         card="Funciones del Senado y diferencias con Diputados.",
         faq=[("¿Qué hace un senador en el Perú?", "Revisa, aprueba, modifica o rechaza los proyectos de la Cámara de Diputados, resuelve acusaciones constitucionales y participa en la elección de altas autoridades."),
              ("¿Cuál es la diferencia entre senador y diputado?", "Los proyectos de ley ingresan primero a Diputados, que además investiga y acusa. El Senado revisa lo aprobado y resuelve las acusaciones."),
              ("¿Cuántos senadores hay en el Perú?", "60 senadores para el periodo 2026–2031.")],
         html="""<h2>Funciones del Senado</h2>
<ul class="clean">
<li>Revisar, aprobar, modificar o rechazar los proyectos enviados por la Cámara de Diputados.</li>
<li>Ejercer control político sobre determinados actos normativos del Poder Ejecutivo.</li>
<li>Resolver las acusaciones constitucionales presentadas por la Cámara de Diputados.</li>
<li>Elegir, ratificar, designar o remover altas autoridades, como magistrados del Tribunal Constitucional, el Defensor del Pueblo, el Contralor General y directores del Banco Central de Reserva.</li>
</ul>
<h2>Senador y diputado: la diferencia</h2>
<table><thead><tr><th></th><th>Cámara de Diputados</th><th>Senado</th></tr></thead><tbody>
<tr><td>Miembros</td><td>130</td><td>60</td></tr>
<tr><td>Proyectos de ley</td><td>Los recibe primero y los aprueba</td><td>Los revisa, modifica o rechaza</td></tr>
<tr><td>Acusaciones constitucionales</td><td>Las admite, investiga y puede iniciar</td><td>Las resuelve</td></tr>
<tr><td>Altas autoridades</td><td>—</td><td>Elige, ratifica, designa o remueve</td></tr>
</tbody></table>
<h2>Piura en el Senado</h2>
<p>Piura tiene una senadora, Karla Schaefer, de Fuerza Popular. Los <a href="~/guias/diputados-de-piura-2026-2031.html">siete diputados de Piura</a> incluyen a César Revilla.</p>""",
         keys=["bicam", "acred"]),
    dict(slug="facultades-legislativas-2026-cesar-revilla", iso=PUB,
         h1="Pedido de facultades legislativas 2026: qué dijo César Revilla",
         seo="Facultades legislativas 2026: César Revilla",
         desc="Qué planteó César Revilla sobre el pedido de facultades legislativas del Ejecutivo en octubre de 2026: consenso, seguridad ciudadana y El Niño.",
         resumen="El 1 de octubre de 2026 César Revilla dijo que Fuerza Popular no insistiría con los 66 puntos del pedido y propuso un texto de consenso.",
         card="Su posición sobre el pedido de facultades.",
         faq=[("¿Qué dijo César Revilla sobre las facultades legislativas?", "Dijo que Fuerza Popular no insistiría con los 66 puntos del pedido y que aceptaría reducir las materias si así se define en la negociación."),
              ("¿Qué materias priorizó?", "Propuso un texto sustitutorio con consensos, sobre todo en seguridad ciudadana y emergencias por El Niño, según Canal N.")],
         html="""<h2>Qué dijo</h2>
<p>El 1 de octubre de 2026, en una entrevista con Canal N, César Revilla afirmó que Fuerza Popular no insistiría con los 66 puntos del pedido de facultades del Ejecutivo: «Entendemos que ese es el consenso». Según Infobae, explicó que la bancada mantiene como base el texto original, pero que cualquier recorte dependerá del debate parlamentario.</p>
<h2>Un texto de consenso</h2>
<p>Canal N informó que propuso un texto sustitutorio para lograr acuerdos, con énfasis en seguridad ciudadana y en las emergencias por El Niño.</p>
<h2>Materias ambientales y derechos laborales</h2>
<p>Reconoció que todas las bancadas coinciden en excluir las materias ambientales, aunque su sector preferiría incluirlas, y rechazó que la propuesta recorte derechos laborales.</p>
<h2>Contexto</h2>
<p>Revilla habló como vocero de la bancada de diputados de Fuerza Popular, según Infobae. Mira <a href="~/guias/fuerza-popular-congreso-2026-2031.html">la composición de la bancada</a> y su trabajo frente a <a href="~/guias/cesar-revilla-fenomeno-el-nino.html">El Niño</a>.</p>""",
         keys=["infobae1001", "canaln1001"]),
    dict(slug="como-se-crea-una-ley-en-el-peru", iso=PUB,
         h1="Cómo se crea una ley en el Perú: del proyecto a la publicación",
         seo="Cómo se crea una ley en el Perú: pasos",
         desc="Pasos para que un proyecto de ley llegue a ser ley en el Perú: presentación, comisión, Pleno, Ejecutivo y publicación en El Peruano. Con fuente oficial.",
         resumen="Un proyecto se presenta, pasa por comisión, se vota en el Pleno y el Ejecutivo lo promulga o lo observa. Se publica en El Peruano.",
         card="Los pasos, desde el proyecto hasta El Peruano.",
         faq=[("¿Quién puede presentar un proyecto de ley en el Perú?", "El Presidente de la República, los congresistas, otras entidades del Gobierno, organismos autónomos, municipalidades y colegios profesionales. La Constitución también reconoce el derecho a los ciudadanos."),
              ("¿Cuánto tiempo tiene una comisión para dictaminar?", "Según el Congreso, 30 días desde el ingreso del proyecto."),
              ("¿Dónde se publica una ley?", "En el diario oficial El Peruano, en la sección de normas legales. Entra en vigencia al día siguiente, salvo que la ley diga otra fecha.")],
         html="""<h2>Paso a paso</h2>
<ol class="clean">
<li><strong>Presentación.</strong> Puede presentarlo el Presidente de la República, los congresistas, otras entidades del Gobierno, organismos autónomos, municipalidades y colegios profesionales.</li>
<li><strong>Registro.</strong> La Oficina de Trámite Documentario lo recibe, registra y numera. La Secretaría General decide a qué comisión o comisiones va.</li>
<li><strong>Comisión.</strong> Revisa el proyecto con representación de todos los grupos parlamentarios y tiene 30 días para emitir un dictamen, favorable o desfavorable.</li>
<li><strong>Agenda del Pleno.</strong> El Consejo Directivo programa los proyectos dictaminados y reparte los dictámenes a los congresistas al menos 24 horas antes de la sesión.</li>
<li><strong>Votación en el Pleno.</strong> Tras el debate, aprueba o rechaza el proyecto.</li>
<li><strong>Autógrafa.</strong> Se prepara el texto final y se envía al Presidente de la República.</li>
<li><strong>Ejecutivo.</strong> Tiene 15 días para promulgar la ley o devolverla con observaciones. Si vence el plazo sin que actúe, puede promulgarla el Presidente del Congreso o de la Comisión Permanente.</li>
<li><strong>Publicación.</strong> Se publica en El Peruano y entra en vigencia al día siguiente, salvo que la ley indique otra fecha.</li>
</ol>
<p class="upd">El Congreso describe estos pasos para el proceso legislativo. Con el Congreso bicameral desde el 27 de julio de 2026, todo proyecto ingresa primero a la Cámara de Diputados y el Senado lo revisa después.</p>
<h2>Ejemplos con nombre y número</h2>
<p>Mira cómo siguió este camino la <a href="~/gestion/universidad-nacional-de-huancabamba-ley-32162.html">Ley 32162 de la Universidad Nacional de Huancabamba</a>, del proyecto de César Revilla, y el <a href="~/gestion/plan-hidraulico-piura-pl-7131.html">Plan Hidráulico de Piura</a>.</p>
<p>Lee también <a href="~/guias/que-hace-un-diputado-del-peru.html">qué hace un diputado</a> y <a href="~/guias/que-hace-un-senador-del-peru.html">qué hace un senador</a>.</p>""",
         keys=["proceso", "bicam"]),
    dict(slug="bono-fen-200-soles-consulta-dni", iso="2026-12-27",
         h1="Bono FEN de S/ 200: cómo consultar con tu DNI si eres beneficiario",
         seo="Bono FEN de S/ 200: consulta con tu DNI",
         desc="Consulta con tu DNI si recibes el Bono Extraordinario FEN de S/ 200: enlace oficial, requisitos, quiénes no lo reciben, cómo se cobra y el caso de Piura.",
         resumen="El MIDIS, a través de Pensión 65, habilitó el 24 de diciembre de 2026 la consulta oficial del Bono Extraordinario FEN de S/ 200 en bonoextraordinariofen.gob.pe.",
         card="Enlace oficial, requisitos y cómo cobrar.",
         html="""<p class="rep-cta"><a class="btn" href="https://bonoextraordinariofen.gob.pe/" rel="noopener" target="_blank">Consultar en la plataforma oficial</a></p>
<h2>Cómo consultar si recibes el bono</h2>
<ol class="clean">
<li><strong>Entra a la plataforma oficial.</strong> Ingresa a bonoextraordinariofen.gob.pe y elige la opción «Conoce si recibirás el bono».</li>
<li><strong>Escribe tu DNI.</strong> El sistema te pide el número de DNI y un dato adicional elegido al azar: fecha de nacimiento, fecha de emisión o fecha de caducidad del DNI.</li>
<li><strong>Haz clic en Consultar.</strong> La plataforma te indica en el momento si tienes asignado el Bono Extraordinario FEN.</li>
</ol>
<p class="upd">La consulta es gratuita y no requiere trámites. Desconfía de páginas o mensajes que pidan pagos o claves: la única dirección oficial termina en gob.pe.</p>
<h2>Qué es el Bono Extraordinario FEN</h2>
<p>Es un pago único de S/ 200 por persona, creado por el Decreto de Urgencia 021-2026 ante el Fenómeno El Niño 2026–2027. Lo entrega el programa Pensión 65 del Ministerio de Desarrollo e Inclusión Social (MIDIS) a personas mayores de edad en situación de pobreza o pobreza extrema, según el Registro de Información Social, que viven en los 344 distritos priorizados. El Peruano informó que alcanzará a 2,561,585 personas.</p>
<h2>El caso de Piura y Tumbes</h2>
<p>Además de los distritos priorizados por riesgo de inundación y movimientos en masa, el decreto incluye a residentes de distritos de Piura y Tumbes donde se registraron emergencias por inundación de nivel 4 en el SINPAD entre el 1 y el 27 de noviembre de 2026.</p>
<h2>Quiénes no reciben el bono</h2>
<ul>
<li>Hogares con integrantes o apoderados del programa Juntos.</li>
<li>Usuarios de Pensión 65 o Contigo.</li>
<li>Quienes reciben el bono del pescador artesanal 2026–2027 o la bonificación extraordinaria para pensionistas de la ONP.</li>
<li>Hogares con autoridades electas, prefectos o subprefectos y otros funcionarios que señala el decreto.</li>
<li>Personas con domicilio en el extranjero según Reniec.</li>
</ul>
<h2>Cómo y dónde se cobra</h2>
<p>Según El Peruano, el pago se hace en cuentas del Banco de la Nación, Interbank y Yape, o en efectivo en ventanillas del Banco de la Nación, sin comisiones. El decreto da 90 días calendario para cobrar, contados desde la publicación de la resolución que aprueba la planilla de pago. Revisa las fechas en la plataforma oficial.</p>
<h2>¿Y el bono de S/ 500 para damnificados?</h2>
<p>Es otro beneficio: el Bono Extraordinario de Atención a las Familias Damnificadas, de S/ 500 por hogar, creado por el Decreto de Urgencia 025-2026 para familias afectadas por lluvias e inundaciones. Según el MIDIS, un hogar puede recibir los dos, porque atienden momentos distintos.</p>
<h2>Ayuda y orientación</h2>
<p>Puedes llamar a la línea 1813 de Pensión 65 o escribir a bono200@bonoextraordinariofen.gob.pe.</p>
<p>Conoce el trabajo de César Revilla frente a las lluvias en <a href="~/revilla-en-el-fen.html">Revilla en el FEN</a>, revisa la <a href="~/explica/lluvias-en-piura-que-hacer-y-telefonos-de-emergencia.html">guía de lluvias en Piura</a> y los <a href="~/fenomeno-el-nino-2026-2027.html">avisos del Senamhi</a>.</p>""",
         faq=[("¿Cuál es el enlace oficial del Bono FEN de S/ 200?", "La consulta oficial está en bonoextraordinariofen.gob.pe, plataforma del MIDIS y Pensión 65. Desde el 24 de diciembre de 2026 permite consultar con el DNI."),
              ("¿Qué datos piden para consultar?", "El número de DNI y un dato adicional elegido al azar: fecha de nacimiento, fecha de emisión o fecha de caducidad del DNI."),
              ("¿Cuánto es el Bono Extraordinario FEN?", "S/ 200 por persona, en un solo pago, según el Decreto de Urgencia 021-2026."),
              ("¿Los piuranos afectados por las lluvias de noviembre pueden recibirlo?", "Sí, el decreto incluye a residentes de distritos de Piura y Tumbes registrados en el SINPAD por inundaciones de nivel 4 entre el 1 y el 27 de noviembre de 2026, salvo las exclusiones que fija la norma."),
              ("¿Dónde se cobra?", "En cuentas del Banco de la Nación, Interbank y Yape, o en efectivo en ventanillas del Banco de la Nación, sin comisiones."),
              ("¿Puedo recibir el bono de S/ 200 y el de S/ 500?", "Según el MIDIS, sí: el bono de S/ 500 es para familias damnificadas y el de S/ 200 es preventivo para personas en pobreza de distritos priorizados.")],
         keys=["bonofen-oficial", "bonofen-du021", "bonofen-peruano", "bonofen-gestion", "bonofen-america", "bonofen-du025"]),
]
POLITICA_SLUGS = ["como-se-crea-una-ley-en-el-peru","fuerza-popular-congreso-2026-2031", "congreso-bicameral-peru-2026-2031", "que-hace-un-diputado-del-peru",
                  "que-hace-un-senador-del-peru", "diputados-de-piura-2026-2031", "facultades-legislativas-2026-cesar-revilla"]
for g in GUIAS:
    g["path"] = f"guias/{g['slug']}.html"
    g["html"] = g["html"].replace("PEND_SEMANA", pend(g["pend"]) if g["slug"].startswith("semana") else "")

# ---------- Provincias ----------
PROVS = {
    "provincia-de-piura": ("Piura", ["Piura", "Castilla", "Catacaos", "Cura Mori", "El Tallán", "La Arena", "La Unión", "Las Lomas", "Tambo Grande", "Veintiséis de Octubre"]),
    "ayabaca": ("Ayabaca", ["Ayabaca", "Frías", "Jililí", "Lagunas", "Montero", "Pacaipampa", "Paimas", "Sapillica", "Sícchez", "Suyo"]),
    "huancabamba": ("Huancabamba", ["Huancabamba", "Canchaque", "El Carmen de la Frontera", "Huarmaca", "Lalaquiz", "San Miguel de El Faique", "Sóndor", "Sondorillo"]),
    "morropon": ("Morropón", ["Chulucanas", "Buenos Aires", "Chalaco", "La Matanza", "Morropón", "Salitral", "San Juan de Bigote", "Santa Catalina de Mossa", "Santo Domingo", "Yamango"]),
    "paita": ("Paita", ["Paita", "Amotape", "Arenal", "Colán", "La Huaca", "Tamarindo", "Vichayal"]),
    "sullana": ("Sullana", ["Sullana", "Bellavista", "Ignacio Escudero", "Lancones", "Marcavelica", "Miguel Checa", "Querecotillo", "Salitral"]),
    "talara": ("Talara", ["Pariñas", "El Alto", "La Brea", "Lobitos", "Los Órganos", "Máncora"]),
    "sechura": ("Sechura", ["Sechura", "Bellavista de la Unión", "Bernal", "Cristo Nos Valga", "Vice", "Rinconada Llicuar"]),
}
# Una provincia pasa a indexable cuando tiene fichas. Ej.: PROV_FICHAS["sullana"] = ["slug-ficha", ...]
PROV_FICHAS = {"provincia-de-piura": ["drenaje-pluvial-piura-fenomeno-el-nino", "km-980-sesion-descentralizada-reconstruccion", "comision-economia-sesion-descentralizada-piura", "crimen-organizado-sesion-descentralizada-piura-2025",
                                     "reconstruccion-audiencia-alcaldes-piura-2022", "el-nino-2026-credito-suplementario-piura", "puente-carnero-descolmatacion-tambogrande-las-lomas", "las-lomas-de-piura-luz-provisional-enosa", "vacuna-dengue-6-a-20-anos-piura", "emergencia-sanitaria-dengue-oficio-revilla-minsa"],
               "huancabamba": ["universidad-nacional-de-huancabamba-ley-32162"],
               "sechura": ["represa-tapa-de-cuy-sechura", "que-es-chutuque-aliviadero-rio-piura-video-psi-ana-anin"],
               "sullana": ["sullana-evacuacion-aerea-nina-insn-san-borja"]}

FAQ = [
    ("¿Quién es César Revilla?",
     "César Revilla es un cirujano dentista y político peruano, diputado por Piura para el periodo 2026–2031 por Fuerza Popular. "
     "Antes fue congresista por Piura en el periodo 2021–2026."),
    ("¿Qué comisiones ha presidido?",
     "Presidió la Comisión Especial Multipartidaria de Seguimiento al proceso de Reconstrucción en las zonas afectadas por el "
     "Fenómeno del Niño Costero, la Comisión de Economía, Banca, Finanzas e Inteligencia Financiera (2023-2024), la comisión de "
     "seguimiento a la Autoridad Nacional de Infraestructura y, en 2025, la comisión contra el terrorismo y el crimen organizado transnacional."),
    ("¿Qué logró como presidente de la Comisión de Economía?",
     "Entre 2023 y 2024 la comisión que presidió aprobó 58 dictámenes y logró 20 leyes, entre ellas el retiro de AFP de hasta 4 UIT "
     "(Ley 32002), la libre disposición del 100% de la CTS (Ley 32027), el REPRO AFP III (Ley 31888), el marco para devolver el Fonavi "
     "y una nueva Ley de Contrataciones del Estado."),
    ("¿Qué leyes ha impulsado?",
     "Es autor del Proyecto de Ley 8018/2023-CR, base de la Ley 32162 que crea la Universidad Nacional de Huancabamba, "
     "y del PL 2204 sobre el personal de salud CAS COVID, aprobado por el Pleno con 112 votos en 2022."),
    ("¿Cuántos votos obtuvo en 2026?",
     "Encabezó la votación regional de Piura con 23,816 votos preferenciales, según El Tiempo."),
    ("¿Quiénes son los diputados de Piura 2026–2031?",
     "Piura eligió siete diputados: César Revilla, Eduardo Castillo, Félix Chang, Carmela Paucará, María Silupú, Miguel Huamán y Henry Albañil, "
     "más la senadora Karla Schaefer."),
    ("¿César Revilla es de Fuerza Popular?",
     "Sí. César Revilla es diputado por Piura de Fuerza Popular para 2026–2031. La bancada tiene 41 de los 130 diputados, según el conteo de la ONPE."),
    ("¿Cuántos diputados y senadores tiene Fuerza Popular?",
     "Fuerza Popular tiene 41 diputados y 22 senadores en el Congreso bicameral 2026–2031, la mayor bancada de ambas cámaras, según Infomercado."),
    ("¿Qué hace un diputado en el Perú?",
     "Presenta, debate y aprueba leyes, ejerce control político sobre el Ejecutivo y puede admitir e iniciar acusaciones constitucionales. La Cámara tiene 130 diputados."),
    ("¿Dónde puedo ver su asistencia y sus votaciones?",
     "En la sección de transparencia de este sitio se enlazan las fuentes oficiales del Congreso donde se publican asistencia, "
     "votaciones y proyectos de ley."),
]

NAV = [
    ("index.html", "Inicio"),
    ("biografia.html", "Biografía"),
    ("gestion.html", "Gestión"),
    ("proyectos-de-ley.html", "Leyes"),
    ("cifras.html", "En cifras"),
    ("congreso-2026-2031.html", "Congreso"),
    ("presupuesto-2027.html", "Presupuesto 2027"),
    ("fenomeno-el-nino-2026-2027.html", "El Niño 2026–27"),
    ("en-vivo.html", "En vivo"),
    ("explica.html", "Explica"),
    ("guias.html", "Guías"),
    ("piura.html", "Piura"),
    ("transparencia.html", "Transparencia"),
    ("contacto.html", "Contacto"),
]

PERSON = {
    "@context": "https://schema.org", "@type": "Person", "@id": BASE + "/#persona",
    "name": "César Manuel Revilla Villanueva", "alternateName": ["César Revilla", "César Revilla Villanueva"],
    "givenName": "César Manuel", "familyName": "Revilla Villanueva",
    "jobTitle": "Diputado de la República del Perú", "url": BASE + "/", "image": BASE + "/img/og.jpg",
    "description": "Cirujano dentista y político peruano. Diputado por Piura (2026-2031) y congresista (2021-2026); presidió la Comisión de Economía del Congreso.",
    "birthDate": "1987-03-19",
    "birthPlace": {"@type": "Place", "name": "Chiclayo, Lambayeque, Perú"},
    "nationality": {"@type": "Country", "name": "Perú"},
    "hasOccupation": [{"@type": "Occupation", "name": "Diputado de la República del Perú"}, {"@type": "Occupation", "name": "Cirujano dentista"}],
    "memberOf": [
        {"@type": "OrganizationRole", "roleName": "Diputado por Piura", "startDate": "2026-07-26",
         "memberOf": {"@type": "GovernmentOrganization", "name": "Cámara de Diputados del Perú", "url": "https://diputados.congreso.gob.pe/"}},
        {"@type": "OrganizationRole", "roleName": "Congresista por Piura", "startDate": "2021-07-26", "endDate": "2026-07-26",
         "memberOf": {"@type": "GovernmentOrganization", "name": "Congreso de la República del Perú", "url": "https://www.congreso.gob.pe/"}},
        {"@type": "OrganizationRole", "roleName": "Presidente de la Comisión de Economía, Banca, Finanzas e Inteligencia Financiera", "startDate": "2023-08-16", "endDate": "2024-07-26",
         "memberOf": {"@type": "GovernmentOrganization", "name": "Congreso de la República del Perú"}},
    ],
    "affiliation": {"@type": "PoliticalParty", "name": "Fuerza Popular"},
    "worksFor": {"@type": "GovernmentOrganization", "name": "Cámara de Diputados del Perú", "url": "https://diputados.congreso.gob.pe/"},
    "workLocation": {"@type": "Place", "name": "Congreso de la República, Lima, Perú"},
    "homeLocation": {"@type": "Place", "name": "Piura, Perú"},
    "areaServed": {"@type": "AdministrativeArea", "name": "Región Piura, Perú"},
    "mainEntityOfPage": BASE + "/",
    "alumniOf": [{"@type": "CollegeOrUniversity", "name": "Universidad César Vallejo"}, {"@type": "CollegeOrUniversity", "name": "Universidad Inca Garcilaso de la Vega"}],
    "email": "crevilla@congreso.gob.pe",
    "knowsAbout": ["Economía", "Pensiones (AFP)", "CTS", "Mypes", "Contrataciones del Estado", "Seguridad ciudadana", "Crimen organizado",
                   "Fenómeno El Niño", "Reconstrucción", "Salud pública", "Educación universitaria", "Recursos hídricos", "Piura"],
    "sameAs": ["https://www.facebook.com/cesarrevillav", "https://www.tiktok.com/@cesarrevillav", "https://www.instagram.com/cesarrevillav/", "https://www.wikidata.org/wiki/Q108414723", "https://es.wikipedia.org/wiki/C%C3%A9sar_Revilla",
               "https://diputados.congreso.gob.pe/diputado/revilla-villanueva-cesar-manuel/"],
}

GA_ID = "G-Z73V8KFPQT"
GTAG = (f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>'
        f"<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());"
        f"gtag('config','{GA_ID}',{{allow_google_signals:false,allow_ad_personalization_signals:false}});</script>")
PERSON_REF = {"@type": "Person", "@id": BASE + "/#persona", "name": "César Manuel Revilla Villanueva", "url": BASE + "/"}
PAGES = []


def add(path, title, desc, body, h1=None, lead=None, crumbs=None, kind="page", index=True, date=None,
        keys=(), home=False, ld_extra=None, in_feed=False, brand=True):
    PAGES.append(dict(path=path, title=title, desc=desc, body=body, h1=h1, lead=lead, crumbs=crumbs or [], kind=kind,
                      index=index, date=date, keys=list(keys), home=home, ld_extra=ld_extra, in_feed=in_feed, brand=brand))


def retrato():
    if os.path.exists(os.path.join(OUT, "img", "cesar-revilla.jpg")):
        inner = ('<img class="retrato" src="~/img/cesar-revilla.jpg" width="640" height="800" fetchpriority="high" '
                 'alt="César Revilla, diputado por Piura">')
    else:
        inner = ('<div class="retrato ph" role="img" aria-label="César Revilla, diputado por Piura">'
                 '<div>CR<span>Diputado por Piura<br>2026–2031</span></div></div>')
    return f'<div class="retrato-wrap">{inner}</div>'


GALERIA = [
    ("01-pleno-congreso.jpg", "En el Pleno del Congreso de la República"),
    ("02-juramentacion-2026.jpg", "Juramentación como diputado, 2026"),
    ("03-parada-militar-2026.jpg", "Parada militar 2026"),
    ("04-fenomeno-el-nino-piura.jpg", "Fenómeno de El Niño en Piura: revisión de obras en campo"),
    ("05-anin-semana-representacion.jpg", "Semana de Representación con la ANIN"),
    ("06-anin-piura-proyectos.jpg", "Proyectos de la ANIN para Piura"),
    ("07-cas-covid.jpg", "Intervención sobre el personal CAS COVID"),
]


def galeria():
    """Fotos del despacho (img/galeria/), cada una con su descripción."""
    folder = os.path.join(OUT, "img", "galeria")
    figs = "".join(f'<figure><img src="~/img/galeria/{f}" loading="lazy" width="600" height="450" '
                   f'alt="César Revilla: {esc(c)}"><figcaption>{esc(c)}</figcaption></figure>'
                   for f, c in GALERIA if os.path.exists(os.path.join(folder, f)))
    if not figs:
        return ""
    return (f'<section class="block"><div class="wrap"><h2 class="kicker" data-k="Galería">En el territorio y el Congreso</h2>'
            f'<div class="gallery">{figs}</div></div></section>')


LEY_PUB = {"universidad-nacional-de-huancabamba-ley-32162": "Ley 32162", "retiro-afp-2024-ley-32002": "Ley 32002",
           "retiro-cts-2024-comision-economia": "Ley 32027", "mypes-detracciones-ley-por-insistencia-2023": "Ley publicada",
           "represa-tapa-de-cuy-sechura": "Ley 31413"}


def stamp_for(path):
    slug = path.rsplit("/", 1)[-1].replace(".html", "")
    return f'<span class="stamp">✓ {LEY_PUB[slug]}</span>' if slug in LEY_PUB else ""


def _asset_v(name):
    import hashlib
    try:
        with open(os.path.join(OUT, name), "rb") as fh:
            return hashlib.md5(fh.read()).hexdigest()[:8]
    except OSError:
        return "0"


TEMA_IMG = {  # imagen referencial por tema (foto ya publicada en el sitio)
    "reconstruccion": "Equipo de la ANIN en Piura con proyectos de reconstrucción",
    "salud": "César Revilla en el Congreso durante el proyecto de ley del personal de salud",
    "presupuesto-regional": "Sala del Pleno del Congreso de la República",
    "lluvias-y-drenaje": "Instalación de una motobomba para drenar el agua acumulada en Piura",
    "economia-y-empleo": "César Revilla interviniendo en el Congreso",
    "seguridad-ciudadana": "César Revilla en una mesa de trabajo con funcionarios durante una semana de representación",
    "agua-y-agro": "Revisión de un plano de obras hidráulicas en Piura",
    "educacion": "César Revilla en la juramentación de diputados 2026",
}


def card(tag, title, desc, path, img=None, alt=""):
    pic = (f'<img class="card-img" src="~/{img}" width="800" height="450" loading="lazy" alt="{esc(alt)}">' if img else "")
    return (f'<div class="card{" has-img" if img else ""}">{pic}{stamp_for(path)}<span class="tag">{esc(tag)}</span><h3><a href="~/{path}">{esc(title)}</a></h3>'
            f'<p>{esc(desc)}</p><a class="more" href="~/{path}">Leer →</a></div>')


def ficha_by_slug(s):
    return next(f for f in FICHAS if f["slug"] == s)


def related_for(f):
    items = []
    if f.get("tema"):
        items += [x for x in FICHAS if x["tema"] == f["tema"] and x is not f]
    items += [x for x in FICHAS if x is not f and x not in items]
    return items[:3]


# ============ LAYOUT ============
def layout(p):
    path = p["path"]
    depth = path.count("/")
    pre = "../" * depth
    clean = "" if path == "index.html" else path[:-5]
    url = BASE + "/" + clean
    _slug = os.path.basename(path)[:-5]
    og_rel = f"img/og/{_slug}.jpg" if os.path.exists(os.path.join(OUT, "img", "og", _slug + ".jpg")) else "img/og.jpg"
    og_url = BASE + "/" + og_rel
    title = p["title"] + (BRAND_SUFFIX if p["brand"] else "")
    if DRAFT:
        robots = "noindex, nofollow"
    elif not p["index"]:
        robots = "noindex, follow"
    else:
        robots = "index, follow, max-image-preview:large"

    nav = "".join(f'<a href="{pre}{pp}"' + (' aria-current="page"' if pp == path else "") + f">{t}</a>" for pp, t in NAV)

    ld = [PERSON] if p["home"] else []
    ld.append({"@context": "https://schema.org", "@type": "WebSite", "@id": BASE + "/#sitio", "name": SITE + " · " + TAG, "url": BASE + "/",
               "inLanguage": "es-PE", "publisher": PERSON_REF, "about": PERSON_REF})
    page_type = "ProfilePage" if p["home"] else ("CollectionPage" if p["path"] in ("medios.html", "guias.html", "gestion.html", "congreso-2026-2031.html", "proyectos-de-ley.html", "explica.html") else "WebPage")
    wp = {"@context": "https://schema.org", "@type": page_type, "@id": url + "#pagina", "url": url, "name": title, "description": p["desc"],
          "inLanguage": "es-PE", "isPartOf": {"@type": "WebSite", "@id": BASE + "/#sitio", "url": BASE + "/"}, "about": PERSON_REF,
          "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["h1", ".resumen", ".lead"]}}
    if p["date"]:
        wp["datePublished"] = p["date"] + "T08:00:00-05:00"; wp["dateModified"] = p["date"] + "T08:00:00-05:00"
    if p["home"]:
        wp["mainEntity"] = PERSON_REF; wp["dateModified"] = PUB + "T08:00:00-05:00"
    ld.append(wp)
    if p["crumbs"]:
        items = [{"@type": "ListItem", "position": 1, "name": "Inicio", "item": BASE + "/"}]
        for i, (n, cp) in enumerate(p["crumbs"], start=2):
            items.append({"@type": "ListItem", "position": i, "name": n, "item": BASE + "/" + cp[:-5]})
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items})
    if p["kind"] == "article":
        ld.append({"@context": "https://schema.org", "@type": "Article", "headline": p["h1"][:110], "description": p["desc"],
                   "datePublished": p["date"] + "T08:00:00-05:00", "dateModified": p["date"] + "T08:00:00-05:00", "inLanguage": "es-PE", "mainEntityOfPage": url,
                   "author": PERSON_REF, "publisher": PERSON_REF,
                   "about": PERSON_REF, "image": og_url, "isAccessibleForFree": True,
                   "isPartOf": {"@type": "WebPage", "@id": url + "#pagina", "url": url}, "mentions": [{"@type": "PoliticalParty", "name": "Fuerza Popular"}, {"@type": "Place", "name": "Piura, Perú"}],
                   "citation": [{"@type": "CreativeWork", "name": SRC[k][0], "url": SRC[k][1]} for k in p["keys"]]})
    if p["ld_extra"]:
        ld.extend(p["ld_extra"] if isinstance(p["ld_extra"], list) else [p["ld_extra"]])
    ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)

    head_block = ""
    if p["h1"]:
        trail = f'<li><a href="{pre}index.html">Inicio</a></li>'
        for n, cp in p["crumbs"]:
            trail += (f'<li aria-current="page">{esc(n)}</li>' if cp == path else f'<li><a href="{pre}{cp}">{esc(n)}</a></li>')
        head_block = (f'<header class="page-head"><div class="wrap"><nav class="crumbs" aria-label="Ruta"><ol>{trail}</ol></nav>'
                      f'<h1>{esc(p["h1"])}</h1>' + (f'<p class="lead">{p["lead"]}</p>' if p["lead"] else "") + "</div></header>")

    draftbar = ('<div class="draftbar">BORRADOR · no indexable · completar bloques “Pendiente” antes de publicar</div>' if DRAFT else "")
    _fa = [("biografia.html", "Biografía"), ("gestion.html", "Gestión"), ("proyectos-de-ley.html", "Leyes"), ("cifras.html", "En cifras"), ("congreso-2026-2031.html", "Congreso 2026–2031"), ("fenomeno-el-nino-2026-2027.html", "El Niño 2026–27"), ("galeria-fenomeno-el-nino.html", "Galería El Niño"), ("en-vivo.html", "En vivo"), ("preguntas.html", "Preguntas"), ("explica.html", "Explica"), ("guias.html", "Guías"), ("piura.html", "Piura")]
    _fb = [("transparencia.html", "Transparencia"), ("prensa.html", "Sala de prensa"), ("medios.html", "En los medios"), ("canales-oficiales.html", "Canales oficiales"), ("contacto.html", "Contacto")]
    foot_a = "".join(f'<li><a href="{pre}{pp}">{t}</a></li>' for pp, t in _fa)
    foot_b = "".join(f'<li><a href="{pre}{pp}">{t}</a></li>' for pp, t in _fb)
    og_img = (f'<meta property="og:image" content="{og_url}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
              f'<meta property="og:image:alt" content="{esc(p["h1"] or "César Revilla, diputado de la República del Perú por Piura")}"><meta name="twitter:image" content="{og_url}">'
              if os.path.exists(os.path.join(OUT, "img", "og.jpg")) else "")
    page = f"""<!doctype html>
<html lang="es-PE">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(p['desc'])}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="es-PE" href="{url}"><link rel="alternate" hreflang="x-default" href="{url}">
<meta name="robots" content="{robots}">
<meta name="author" content="César Revilla"><meta name="geo.region" content="PE-PIU"><meta name="geo.placename" content="Piura, Perú">
<meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(p['desc'])}">
<meta name="theme-color" content="#0F2A44">
<link rel="alternate" type="application/rss+xml" title="Gestiones y guías de César Revilla" href="{pre}feed.xml">
<meta property="og:type" content="{'article' if p['kind'] == 'article' else ('profile' if p['home'] else 'website')}">
<meta property="og:locale" content="es_PE">
<meta property="og:site_name" content="{esc(SITE)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(p['desc'])}">
<meta property="og:url" content="{url}">
{og_img}
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{pre}favicon.ico" sizes="any">
<link rel="icon" href="{pre}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{pre}apple-touch-icon.png">
<link rel="manifest" href="{pre}site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&family=JetBrains+Mono:wght@400&display=swap">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&family=JetBrains+Mono:wght@400&display=swap" media="print" onload="this.media='all'">
<noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&family=JetBrains+Mono:wght@400&display=swap"></noscript>
<link rel="stylesheet" href="{pre}styles.css?v={_asset_v("styles.css")}"><link rel="stylesheet" href="{pre}fotos.css?v={_asset_v("fotos.css")}">
<script src="{pre}main.js" defer></script>
{GTAG}
{ld_html}
</head>
<body>
<a class="skip" href="#contenido">Saltar al contenido</a>
{'<div class="progress" aria-hidden="true"></div>' if p['kind'] == 'article' else ''}
{draftbar}
<header class="site-head"><div class="wrap">
<a class="brand" href="{pre}index.html">{SITE}<small>{TAG} · 2026–2031</small></a>
<nav class="nav" aria-label="Principal">{nav}</nav>
</div></header>
<main id="contenido">
{head_block}
{p['body']}
</main>
<footer class="site-foot"><div class="wrap">
<div class="cols">
<div class="foot-brand"><strong>{SITE}</strong>
<p>{TAG}<br>Fuerza Popular · Periodo 2026–2031</p>
<ul class="foot-social">
<li><a href="https://www.facebook.com/cesarrevillav" rel="me noopener" target="_blank">Facebook</a></li>
<li><a href="https://www.tiktok.com/@cesarrevillav" rel="me noopener" target="_blank">TikTok</a></li>
<li><a href="https://www.instagram.com/cesarrevillav/" rel="me noopener" target="_blank">Instagram</a></li>
<li><a href="mailto:crevilla@congreso.gob.pe">Correo</a></li>
</ul></div>
<div><strong>Explora</strong><ul>{foot_a}</ul></div>
<div><strong>Institucional</strong><ul>{foot_b}</ul></div>
<div><strong>Fuentes oficiales</strong><ul>
<li><a href="https://diputados.congreso.gob.pe/diputado/revilla-villanueva-cesar-manuel/" rel="noopener" target="_blank">Ficha en la Cámara de Diputados</a></li>
<li><a href="https://www.congreso.gob.pe" rel="noopener" target="_blank">Congreso de la República</a></li>
<li><a href="https://www.gob.pe/jne" rel="noopener" target="_blank">Jurado Nacional de Elecciones</a></li>
</ul></div>
</div>
<div class="foot-bottom">
<p class="aviso">Sitio personal de César Revilla. No es un portal oficial del Congreso de la República. Los datos citados enlazan a su fuente; si encuentras un error, escríbenos desde la sección de contacto.</p>
<p class="foot-legal">© 2026 César Revilla · <a href="{pre}politica-de-privacidad.html">Privacidad</a> · <a href="{pre}canales-oficiales.html">Canales oficiales</a> · <a href="{pre}feed.xml">RSS</a> · <a href="{pre}mapa-del-sitio.html">Mapa del sitio</a></p>
</div>
</div></footer>
<script>(function(){{if(typeof gtag!=="function")return;var h=location.hostname;
document.addEventListener("click",function(e){{var a=e.target.closest&&e.target.closest("a[href]");if(!a)return;var u=a.getAttribute("href")||"";
if(u.indexOf("mailto:")===0){{gtag("event","contacto_correo",{{link_url:u}});return}}
if(/wa[.]me|whatsapp[.]com/.test(u)){{gtag("event","contacto_whatsapp",{{link_url:u}});return}}
if(/^https?:/.test(u)&&a.hostname!==h){{gtag("event",a.closest(".fuentes,.src,.facts,article")?"clic_fuente":"clic_salida",{{link_url:u,link_domain:a.hostname,page_path:location.pathname}})}}}},true);
var f=0;window.addEventListener("scroll",function(){{if(f)return;var d=document.documentElement;if((window.scrollY+window.innerHeight)/d.scrollHeight>.9){{f=1;gtag("event","lectura_completa",{{page_path:location.pathname}})}}}},{{passive:true}})}})();</script>
</body>
</html>
"""
    page = page.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    return page.replace('"~/', '"' + pre)


# ============ ARTÍCULOS (fichas y guías) ============
def article_body(meta_line, resumen, content_html, keys, related_html, pend_html):
    fuentes = "".join(li_src(k) for k in keys)
    return f"""<section class="block"><div class="wrap narrow"><article>
<p class="meta">{meta_line}</p>
<p class="resumen"><strong>En breve:</strong> {esc(resumen)}</p>
{content_html}
<h2>Fuentes</h2>
<ul class="fuentes">{fuentes}</ul>
{pend_html}
<h2>Sigue leyendo</h2>
<div class="grid">{related_html}</div>
</article></div></section>"""


# ============ GRÁFICOS (HTML/CSS, sin librerías; Google lee los números) ============
def _fmt(n):
    return f"{n:,}"


def bars(title, rows, total, note, keys, unit_note=""):
    """rows: (etiqueta, valor, texto_valor, href|None, destacado:bool)"""
    out = []
    for lab, val, txt, href, hi in rows:
        w = max(1.5, round(100 * val / total, 1))
        lab_html = f'<a href="~/{href}">{esc(lab)}</a>' if href else esc(lab)
        out.append(f'<div class="bar-row{" hi" if hi else ""}"><span class="bar-label">{lab_html}</span>'
                   f'<span class="bar-track"><span class="bar-fill" style="--w:{w}%"></span></span>'
                   f'<span class="bar-val">{esc(txt)}</span></div>')
    src = " · ".join(f'<a href="{SRC[k][1]}" rel="noopener" target="_blank">{esc(SRC[k][0])}</a>' for k in keys)
    return (f'<figure class="chart-fig"><figcaption><h3>{esc(title)}</h3>{f"<span>{esc(unit_note)}</span>" if unit_note else ""}</figcaption>'
            f'<div class="bars">{"".join(out)}</div><p class="chart-note">{note} <span class="chart-src">Fuente: {src}</span></p></figure>')


def stacked(title, segs, note, keys):
    """segs: (etiqueta, valor, clase)"""
    tot = sum(v for _, v, _ in segs)
    bar = "".join(f'<span class="seg {c}" style="--w:{round(100 * v / tot, 1)}%" title="{esc(l)}: {v}"><b>{v}</b></span>' for l, v, c in segs)
    leg = "".join(f'<li><i class="dot {c}"></i>{esc(l)} <b>{v}</b></li>' for l, v, c in segs)
    src = " · ".join(f'<a href="{SRC[k][1]}" rel="noopener" target="_blank">{esc(SRC[k][0])}</a>' for k in keys)
    return (f'<figure class="chart-fig"><figcaption><h3>{esc(title)}</h3><span>Total: {tot}</span></figcaption>'
            f'<div class="stack">{bar}</div><ul class="legend">{leg}</ul>'
            f'<p class="chart-note">{note} <span class="chart-src">Fuente: {src}</span></p></figure>')


IMPACTO = [  # (número para contar, sufijo, texto, ficha, clave de fuente)
    ("4", " millones", "de trabajadores, según estimaciones, podían disponer del 100% de su CTS en 2024 (Ley 32027).", "gestion/retiro-cts-2024-comision-economia.html", "cts24"),
    ("2", " millones", "de fonavistas, con el marco para reiniciar la devolución de sus aportes.", "gestion/balance-comision-economia-2023-2024.html", "econbal"),
    ("60", " mil", "trabajadores de salud CAS COVID a los que podía alcanzar el PL 2204, aprobado con 112 votos.", "gestion/cas-covid-pl-2204-personal-de-salud.html", "cas"),
    ("3500", " ha", "de nueva frontera agrícola en Sechura con la represa Tapa de Cuy.", "gestion/represa-tapa-de-cuy-sechura.html", "tapacuy"),
    ("20", " leyes", "logradas por la Comisión de Economía que presidió (2023-2024).", "gestion/balance-comision-economia-2023-2024.html", "econbal"),
    ("300", " millones", "de soles para mitigar El Niño en 2026, de los cuales entre 60 y 70 millones irían a Piura.", "gestion/el-nino-2026-credito-suplementario-piura.html", "nino26"),
]


def impacto_html(n=6):
    items = []
    for num, suf, txt, href, k in IMPACTO[:n]:
        pre = "S/ " if "soles" in txt else ""
        items.append(f'<a class="imp" href="~/{href}"><strong>{pre}<span data-count="{num}">{_fmt(int(num))}</span>{esc(suf)}</strong>'
                     f'<span>{esc(txt)}</span></a>')
    return f'<div class="impact">{"".join(items)}</div>'


VOTOS_PLENO = [
    ("CAS COVID para el personal de salud (PL 2204)", 112, "gestion/cas-covid-pl-2204-personal-de-salud.html", "cas"),
    ("Régimen excepcional del Impuesto a la Renta", 104, "gestion/regimen-excepcional-impuesto-renta-2024.html", "ir24"),
    ("Liberación del 100% de la CTS", 98, "gestion/retiro-cts-2024-comision-economia.html", "cts24"),
    ("Fondos de detracciones para mypes (insistencia)", 89, "gestion/mypes-detracciones-ley-por-insistencia-2023.html", "mypes23"),
    ("Universidad Nacional de Huancabamba", 75, "gestion/universidad-nacional-de-huancabamba-ley-32162.html", "huanca1"),
]
chart_votos = bars("Respaldo en el Pleno del Congreso", [(l, v, f"{v} votos", h, False) for l, v, h, _ in VOTOS_PLENO], 130,
                   "Votos a favor obtenidos por iniciativas de su autoría o que sustentó como presidente de la Comisión de Economía. El Congreso unicameral tenía 130 miembros.",
                   sorted({k for *_, k in VOTOS_PLENO}), "Votos a favor, sobre 130 congresistas")
chart_embudo = bars("De 268 proyectos a 20 leyes", [("Proyectos de ley evaluados", 268, "268", None, False),
                                                    ("Dictámenes aprobados", 58, "58", None, False),
                                                    ("Leyes publicadas", 20, "20", None, True)], 268,
                    "Resultado de la Comisión de Economía, Banca, Finanzas e Inteligencia Financiera bajo su presidencia (periodo 2023-2024).", ["econbal"])
chart_dict = stacked("Los 58 dictámenes, por tipo", [("Favorables", 37, "s1"), ("Por insistencia frente al Ejecutivo", 13, "s2"), ("De inhibición", 8, "s3")],
                     "Los dictámenes por insistencia defendieron leyes que el Poder Ejecutivo había observado.", ["econbal"])
chart_sesiones = bars("Sesiones de trabajo de la comisión", [("Extraordinarias", 19, "19", None, False), ("Ordinarias", 15, "15", None, False),
                                                             ("Descentralizadas, en regiones", 9, "9", None, True), ("Audiencias públicas", 4, "4", None, False)], 19,
                      "Las sesiones descentralizadas llevaron la comisión a regiones, entre ellas Piura y Loreto.", ["econbal"])
_dv = [(n, int(v.replace(",", "")), v, None, i == 0) for i, (n, _, v) in enumerate(DIP_ROWS)]
chart_eleccion = bars("Elecciones 2026: votación preferencial en Piura", _dv, _dv[0][1],
                      "Diputados electos por Piura para el periodo 2026-2031. César Revilla obtuvo la votación más alta de la región.", ["acred", "diputados"])

ficha_by_slug("balance-comision-economia-2023-2024")["extra"] = chart_embudo + chart_dict + chart_sesiones
ficha_by_slug("revilla-lidera-votacion-piura-2026")["extra"] = chart_eleccion

for f in FICHAS:
    tema = TEMAS.get(f["tema"]) if f["tema"] else None
    tema_link = (f'Tema: <a href="~/temas/{f["tema"]}.html">{esc(tema["h1"])}</a> · ' if tema else "")
    meta = stamp_for(f["path"]) + f'Ficha de gestión · {tema_link}Hecho: {esc(f["hecho"])} · Publicado el {fdate(f.get("pub", PUB))}'
    content = "".join(f"<p>{t}</p>" for t in f["paras"]) + f.get("extra", "")
    rel = "".join(card("Gestión", r["h1"], r["resumen"], r["path"]) for r in related_for(f))
    crumbs = [("Gestión", "gestion.html")]
    if f["folder"] == "proyectos-de-ley":
        crumbs = [("Leyes", "proyectos-de-ley.html")]
    crumbs.append((f["h1"], f["path"]))
    add(f["path"], f["seo"], f["desc"], article_body(meta, f["resumen"], content, f["keys"], rel, pend(f["pend"]) if f["pend"] else ""),
        h1=f["h1"], crumbs=crumbs, kind="article", date=f.get("pub", PUB), keys=f["keys"], in_feed=True,
        ld_extra=([{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in f["faq"]]}] if f.get("faq") else []) + f.get("ld", []) or None)

HOWTO_SLUGS = ["bono-fen-200-soles-consulta-dni", "como-pedir-informacion-publica-peru", "como-se-crea-una-ley-en-el-peru"]
for g in GUIAS:
    meta = f'Guía ciudadana · Publicada el {fdate(g["iso"])}'
    others = [x for x in GUIAS if x is not g and x["slug"] in POLITICA_SLUGS][:3] or [x for x in GUIAS if x is not g][:3]
    rel = "".join(card("Guía", o["h1"], o["card"], o["path"]) for o in others)
    body_html = g["html"]
    faq_ld_g = None
    if g.get("faq"):
        body_html += "<h2>Preguntas frecuentes</h2>" + "".join(
            f'<details class="faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in g["faq"])
        faq_ld_g = {"@context": "https://schema.org", "@type": "FAQPage",
                    "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g["faq"]]}
    if g["slug"] in HOWTO_SLUGS:
        _ol = re.search(r'<ol class="clean">(.*?)</ol>', g["html"], re.S)
        _steps = []
        for _li in re.findall(r"<li>(.*?)</li>", _ol.group(1), re.S):
            _t = re.sub(r"<[^>]+>", "", _li).strip()
            _n = re.match(r"([^.:]{3,60})[.:]\s", _t)
            _steps.append({"@type": "HowToStep", "name": (_n.group(1) if _n else _t[:60]), "text": _t})
        _howto = {"@context": "https://schema.org", "@type": "HowTo", "name": g["h1"], "description": g["desc"], "inLanguage": "es-PE",
                  "step": [dict(st, position=i) for i, st in enumerate(_steps, 1)]}
        faq_ld_g = [faq_ld_g, _howto] if faq_ld_g else _howto
    add(g["path"], g["seo"], g["desc"],
        article_body(meta, g["resumen"], body_html, g["keys"], rel, pend(g["pend"]) if (g.get("pend") and not g["slug"].startswith("semana")) else ""),
        h1=g["h1"], crumbs=[("Guías", "guias.html"), (g["h1"], g["path"])], kind="article", date=g["iso"], keys=g["keys"], in_feed=True,
        ld_extra=faq_ld_g)

# ============ EXPLICA (explicaciones con fuentes) ============
for e in EXPLICA:
    e["path"] = f"explica/{e['slug']}.html"
_exp_by_tema = {}
for e in EXPLICA:
    _exp_by_tema.setdefault(e["tema"], []).append(e)
_guia_by_slug = {g["slug"]: g for g in GUIAS}

for e in EXPLICA:
    t = EXP_TEMAS[e["tema"]]
    meta = f'Explicación · {esc(t["h1"])} · Publicada el {fdate(e["iso"])}'
    others = [x for x in _exp_by_tema[e["tema"]] if x is not e] + [_guia_by_slug[s] for s in t["guias"]]
    others = others[:3] or [x for x in EXPLICA if x is not e][:3]
    rel = "".join(card("Explica", o["h1"], o["card"], o["path"]) for o in others)
    body_html = e["html"] + "<h2>Preguntas frecuentes</h2>" + "".join(
        f'<details class="faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in e["faq"])
    faq_ld_e = {"@context": "https://schema.org", "@type": "FAQPage",
                "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in e["faq"]]}
    add(e["path"], e["seo"], e["desc"], article_body(meta, e["resumen"], body_html, e["keys"], rel, ""),
        h1=e["h1"], crumbs=[("Explica", "explica.html"), (t["h1"], f"explica/{e['tema']}.html"), (e["h1"], e["path"])],
        kind="article", date=e["iso"], keys=e["keys"], in_feed=True, ld_extra=faq_ld_e)

for slug, t in EXP_TEMAS.items():
    exps = _exp_by_tema.get(slug, [])
    gs = [_guia_by_slug[s] for s in t["guias"]]
    fs = [ficha_by_slug(s) for s in t["fichas"]]
    blocks = ""
    if exps:
        blocks += "<h2>Explicaciones</h2><div class=\"grid\">" + "".join(card("Explica", x["h1"], x["card"], x["path"]) for x in exps) + "</div>"
    if gs:
        blocks += "<h2>Guías</h2><div class=\"grid\">" + "".join(card("Guía", g["h1"], g["card"], g["path"]) for g in gs) + "</div>"
    if fs:
        blocks += "<h2>Gestiones documentadas de César Revilla</h2><div class=\"grid\">" + "".join(
            card("Ficha", f["h1"], f["resumen"], f["path"]) for f in fs) + "</div>"
    extra = f'<p><a href="~/{t["gestion"]}">Ver toda su gestión sobre este tema →</a></p>' if t["gestion"] else ""
    body = f"""<section class="block"><div class="wrap">
<p class="lead" style="color:var(--ink)">{t['intro']}</p>
{blocks}
{extra}
<p><a href="~/explica.html">← Volver a Explica</a></p>
</div></section>"""
    add(f"explica/{slug}.html", t["seo"], t["desc"], body, h1=t["h1"], lead=t["desc"],
        crumbs=[("Explica", "explica.html"), (t["h1"], f"explica/{slug}.html")], date="2026-11-14")

EXP_HUB_FAQ = [
    ("¿Qué es Explica?", "Es el apartado de este sitio donde se explican con fuentes los temas políticos y sociales del Perú: cómo funciona el Congreso, qué significa una norma o por qué ocurre algo."),
    ("¿Todo lo que se publica tiene fuente?", "Sí. Cada explicación enlaza a sus fuentes y lleva su fecha de publicación. Si hay un error, se corrige en la misma página."),
    ("¿Este sitio es del Congreso?", "No. Es el sitio personal del diputado César Revilla. Para documentos oficiales, cada página enlaza al portal del Congreso u otra fuente."),
]
add("explica.html", "Explica: política del Perú explicada con fuentes",
    "Explicaciones claras y con fuentes sobre el Congreso, la seguridad, la economía y la participación ciudadana en el Perú. Por César Revilla.",
    f"""<section class="block"><div class="wrap">
<p class="resumen"><strong>En breve:</strong> aquí encuentras explicaciones con fuente sobre cómo funciona el Congreso, qué significan las noticias políticas y cómo participar. Cada página lleva su fecha y sus enlaces.</p>
<h2>Por tema</h2>
<div class="grid">{''.join(card('Tema', t['h1'], t['desc'], f'explica/{s}.html') for s, t in EXP_TEMAS.items())}</div>
<h2>Explicaciones recientes</h2>
<div class="grid">{''.join(card('Explica', x['h1'], x['card'], x['path']) for x in sorted(EXPLICA, key=lambda z: z['iso'], reverse=True))}</div>
<h2>Cómo trabajamos</h2>
<ul class="clean">
<li>Cada afirmación sale de una fuente oficial o de un medio reconocido, y la fuente está enlazada.</li>
<li>Se separan los hechos de la opinión. Si una página recoge una postura de César Revilla, lo dice.</li>
<li>Cada página lleva su fecha. Si algo cambia, se actualiza y se corrige a la vista.</li>
</ul>
<h2>Preguntas frecuentes</h2>
{''.join(f'<details class="faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in EXP_HUB_FAQ)}
<p>¿Hay un tema que quieres que se explique? Escríbenos desde <a href="~/contacto.html">Contacto</a>.</p>
</div></section>""",
    h1="Explica: lo que pasa en el Perú, con fuentes", lead="Cómo funciona el Congreso y qué significan los temas políticos y sociales, en palabras simples.",
    crumbs=[("Explica", "explica.html")], brand=False, date="2026-11-14",
    ld_extra={"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in EXP_HUB_FAQ]})


# ============ PRESUPUESTO 2027 POR REGIÓN (buscador + páginas por provincia) ============
import json as _json, re as _re, unicodedata as _ud
from urllib.parse import quote as _q

PRES_REGIONES = [("piura", "Piura"), ("puno", "Puno")]          # regiones con datos cargados (data/presupuesto-2027-<slug>.json)
PRES_PENDIENTES = []                 # regiones anunciadas, aún sin datos
PRES_NOTAS = {
    "puno": "<li><strong>Estado de los anexos (25 de noviembre de 2026):</strong> el Pleno aprobó la ley el 20 de noviembre, pero el MEF aún muestra en su página solo el proyecto del Ejecutivo y sus anexos. Los anexos finales con la ley promulgada no estaban publicados; cuando salgan, se volverá a cruzar cada obra y se actualizará esta página.</li><li><strong>Verificación con el MEF:</strong> las inversiones de los gobiernos nacional y regional se cruzaron por CUI con los anexos 5, 6 y 8 del Proyecto de Presupuesto 2027 del MEF; casi todas coinciden en monto. Las asignaciones de gobiernos locales no figuran por CUI en esos anexos (son del texto sustitutorio aprobado), así que se confirman en el Banco de Inversiones o en el PIA por pliego.</li><li><strong>Diferencia a confirmar:</strong> CUI 2648223 (agua para riego) figura aquí con S/ 368,695, pero el anexo del MEF registra S/ 7,368,695; puede deberse a un ajuste del texto sustitutorio.</li><li><strong>Agua con camiones cisterna:</strong> el texto sustitutorio asigna S/ 4,607,896 para distritos de Puno, pero no es una inversión con CUI y no se suma.</li>",
    "piura": "<li><strong>Estado de los anexos (25 de noviembre de 2026):</strong> el Pleno aprobó la ley el 20 de noviembre, pero el MEF aún muestra en su página solo el proyecto del Ejecutivo y sus anexos. Los anexos finales con la ley promulgada no estaban publicados; cuando salgan, se volverá a cruzar cada obra y se actualizará esta página.</li><li><strong>Verificación con el MEF:</strong> las inversiones de los gobiernos nacional y regional se cruzaron por CUI con los anexos 5, 6 y 8 del Proyecto de Presupuesto 2027 del MEF; casi todas coinciden en monto. Las asignaciones de gobiernos locales no figuran por CUI en esos anexos (son del texto sustitutorio aprobado), así que se confirman en el Banco de Inversiones o en el PIA por pliego.</li><li><strong>Diferencia a confirmar:</strong> CUI 2545508 (rehabilitación Canchaque–Palambla) figura aquí con S/ 985,030, pero el anexo del MEF registra S/ 965,030.</li><li><strong>Texto sustitutorio:</strong> se incorporó la inversión con CUI 2521136 (ampliación del servicio de energía eléctrica en caseríos del distrito de Cura Mori) por S/ 12,565,607, financiada por el Ministerio de Energía y Minas y transferible a la Municipalidad Distrital de Cura Mori.</li><li><strong>Pedidos no aprobados:</strong> las propuestas que no figuran en los anexos ni en el texto sustitutorio final no se suman como asignación aprobada.</li><li><strong>Tres registros locales</strong> tienen asignación territorial «media» y conviene confirmarlos en el Banco de Inversiones o en el PIA 2027 por pliego.</li>",
}
PRES_LEY_URL = "https://comunicaciones.congreso.gob.pe/noticias/pleno-del-congreso-aprueba-la-ley-de-presupuesto-del-sector-publico-para-el-ano-fiscal-2027/"
PRES_MEF_URL = "https://www.mef.gob.pe/es/presupuesto-del-sector-publico/proyecto-de-presupuesto"


def _slug(t):
    t = _ud.normalize("NFD", t.lower())
    t = "".join(c for c in t if not _ud.combining(c))
    return _re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def _soles(n):
    return "S/ {:,}".format(int(n))


def _millones(n):
    return "S/ {:,.1f} millones".format(n / 1e6)


PRES = {}
for _rs, _rn in PRES_REGIONES:
    _fp = os.path.join(OUT, "data", f"presupuesto-2027-{_rs}.json")
    if os.path.exists(_fp):
        with open(_fp, encoding="utf-8") as _fh:
            PRES[_rs] = (_rn, _json.load(_fh))


def _pbars(title, items, total, unit_note=""):
    """items: (etiqueta, valor, texto, href|None, destacado)"""
    out = []
    for lab, val, txt, href, hi in items:
        w = max(1.5, round(100 * val / total, 1))
        lab_html = f'<a href="~/{href}">{esc(lab)}</a>' if href else esc(lab)
        out.append(f'<div class="bar-row{" hi" if hi else ""}"><span class="bar-label">{lab_html}</span>'
                   f'<span class="bar-track"><span class="bar-fill" style="--w:{w}%"></span></span><span class="bar-val">{esc(txt)}</span></div>')
    return (f'<figure class="chart-fig"><figcaption><h3>{esc(title)}</h3>{f"<span>{esc(unit_note)}</span>" if unit_note else ""}</figcaption>'
            f'<div class="bars">{"".join(out)}</div></figure>')


def _pres_region_pages(rs, rn, D):
    rows = D["rows"]
    tot = sum(r["m"] for r in rows)
    res = D["resumen"]
    provs = {}
    for r in rows:
        provs.setdefault(r["pr"], []).append(r)
    order = sorted(provs, key=lambda k: (k.startswith("Ámbito"), -sum(x["m"] for x in provs[k])))
    nprov = len([k for k in provs if not k.startswith("Ámbito")])
    base = f"presupuesto-2027/{rs}"
    top = max((k for k in provs if not k.startswith("Ámbito")), key=lambda k: sum(x["m"] for x in provs[k]))
    faq = [
        (f"¿Cuánto dinero tiene {rn} en el Presupuesto 2027?",
         f"Según los anexos de la Ley de Presupuesto 2027, hay {len(rows)} inversiones de ámbito exclusivo de {rn} por {_soles(tot)}: "
         f"{_soles(res['Gobierno Nacional']['m'])} del Gobierno Nacional, {_soles(res['Gobierno Regional']['m'])} del Gobierno Regional y "
         f"{_soles(res['Gobierno Local']['m'])} de gobiernos locales."),
        ("¿Cómo sé si la obra de mi distrito está en el Presupuesto 2027?",
         f"Escribe el nombre de tu distrito, de la obra o el número CUI en el buscador de esta página. También puedes entrar a la página de tu provincia y ver la lista completa."),
        ("¿Qué es el CUI de una inversión?",
         "Es el Código Único de Inversiones: el número con el que el Estado identifica cada proyecto. Con ese número puedes seguir la obra en el Invierte.pe del MEF."),
        ("¿Qué significa que una obra esté presupuestada?",
         "Que figura en los anexos de la ley con un monto para 2027. No garantiza que se ejecute en ese año: depende del avance del proyecto y de la entidad que lo ejecuta."),
    ]
    prov_rows = "".join(
        f'<tr><td><a href="~/{base}/{_slug(k)}.html">{esc(k)}</a></td><td>{len(provs[k])}</td><td>{_soles(sum(x["m"] for x in provs[k]))}</td></tr>'
        for k in order)
    multi_rows = "".join(
        f'<tr><td>{esc(m["i"])}</td><td>{esc(m["p"])}</td><td>{_soles(m["m"])}</td><td>CUI {esc(m["c"])}</td></tr>' for m in D["multi"])
    opts = "".join(f'<option value="{esc(k)}">{esc(k)}</option>' for k in order)
    body = f"""<section class="block"><div class="wrap">
<p class="resumen"><strong>En breve:</strong> el Presupuesto 2027, aprobado por el Pleno del Congreso el 20 de noviembre de 2026, incluye {len(rows)} inversiones de ámbito exclusivo de {rn} por {_soles(tot)}. Busca tu distrito, tu obra o su número CUI y mira si está presupuestada.</p>
<div class="pr-by"><p><strong>Una herramienta ciudadana de César Revilla</strong>, diputado por Piura (Fuerza Popular). El Congreso aprobó el Presupuesto 2027 para todo el país; aquí puedes revisar cada región. Mira <a href="~/explica/cesar-revilla-pleno-19-noviembre-2026-propuestas-presupuesto-2027.html">lo que propuso César Revilla en el debate del Pleno</a>.</p>
<p><a class="btn" href="https://wa.me/?text={_q("¿Está presupuestada la obra de tu distrito? Revisa el Presupuesto 2027 en " + rn + ": " + BASE + "/presupuesto-2027/" + rs)}" rel="noopener" target="_blank">Compartir por WhatsApp</a></p></div>
<div class="pr-tiles">
<div class="pr-tile"><b data-count="{len(rows)}">{len(rows)}</b><span>obras e inversiones de {rn} en el Presupuesto 2027</span></div>
<div class="pr-tile"><b data-count="{round(tot / 1e6)}">{round(tot / 1e6):,}</b><span>millones de soles asignados</span></div>
<div class="pr-tile"><b data-count="{nprov}">{nprov}</b><span>provincias con obras identificadas</span></div>
</div>
<h2>Busca la obra de tu distrito, provincia o región en {rn}</h2>
<form id="pr-form" class="pr-form" role="search" onsubmit="return false">
<label for="pr-q"><strong>Distrito, obra o CUI</strong></label>
<input id="pr-q" type="search" placeholder="Ejemplo: Juliaca, colegio, agua potable, 2496607" autocomplete="off">
<div class="pr-row">
<div><label for="pr-prov">Provincia</label><select id="pr-prov"><option value="">Todas</option>{opts}</select></div>
<div><label for="pr-niv">Nivel de gobierno</label><select id="pr-niv"><option value="">Todos</option><option>Gobierno Nacional</option><option>Gobierno Regional</option><option>Gobierno Local</option></select></div>
</div></form>
<p id="pr-estado" class="upd" aria-live="polite">Cargando inversiones…</p>
<div id="pr-lista" class="pr-lista"></div>
<p><button id="pr-mas" class="btn" type="button" hidden>Ver más resultados</button></p>
<noscript><p>El buscador necesita JavaScript. Sin él, entra a la página de tu provincia en la lista de abajo.</p></noscript>
<h2>El presupuesto de {rn} en cuadros</h2>
<div class="pr-charts">
{_pbars("¿Quién va a ejecutar el dinero?", [(n_, res[n_]["m"], _millones(res[n_]["m"]), None, False) for n_ in ("Gobierno Nacional", "Gobierno Regional", "Gobierno Local")], tot, "Monto 2027 por nivel de gobierno")}
{_pbars("¿A qué provincias llega más dinero?", [(k, sum(x["m"] for x in provs[k]), _millones(sum(x["m"] for x in provs[k])), f"{base}/{_slug(k)}.html", i == 0) for i, k in enumerate(order[:8])], max(sum(x["m"] for x in provs[order[0]]), 1), "Las 8 provincias con mayor monto · toca una para ver sus obras")}
</div>
<h2>Las 10 obras con más dinero para {rn}</h2>
<div class="pr-lista">{''.join(f'<article class="pr-card"><h3>{esc(r["i"])}</h3><p class="pr-monto">{_soles(r["m"])}</p><p class="pr-meta">{esc(r["n"])} · {esc(r["p"])} · {esc(r["pr"])} · CUI {esc(r["c"])}</p></article>' for r in sorted(rows, key=lambda r: -r["m"])[:10])}</div>
<h2>Explicado fácil: ¿qué significa que una obra esté en el Presupuesto 2027?</h2>
<div class="pr-pasos">
<div><b>1</b><h3>El Congreso aprobó el dinero</h3><p>El Pleno aprobó la ley el 20 de noviembre de 2026. Sus anexos listan las obras con un monto para 2027.</p></div>
<div><b>2</b><h3>La obra tiene un código</h3><p>Cada proyecto tiene un CUI. Con ese número puedes seguirlo en Invierte.pe, el sistema del MEF.</p></div>
<div><b>3</b><h3>La entidad la ejecuta</h3><p>El ministerio, el gobierno regional o la municipalidad es quien contrata y construye. Estar en la lista no asegura que termine en 2027.</p></div>
</div>
<h2>Cuánto va a cada nivel de gobierno</h2>
<div class="table-wrap"><table><thead><tr><th>Nivel de gobierno</th><th>Inversiones</th><th>Monto 2027</th></tr></thead><tbody>
<tr><td>Gobierno Nacional (ministerios, universidades y otras entidades)</td><td>{res['Gobierno Nacional']['n']}</td><td>{_soles(res['Gobierno Nacional']['m'])}</td></tr>
<tr><td>Gobierno Regional</td><td>{res['Gobierno Regional']['n']}</td><td>{_soles(res['Gobierno Regional']['m'])}</td></tr>
<tr><td>Gobiernos locales (municipalidades)</td><td>{res['Gobierno Local']['n']}</td><td>{_soles(res['Gobierno Local']['m'])}</td></tr>
<tr><td><strong>Total exclusivo de {rn}</strong></td><td><strong>{len(rows)}</strong></td><td><strong>{_soles(tot)}</strong></td></tr>
</tbody></table></div>
<h2>Presupuesto 2027 en {rn}: provincia por provincia</h2>
<p>La provincia con más inversiones identificadas por monto es {esc(top)} ({_millones(sum(x['m'] for x in provs[top]))}). Entra a tu provincia para ver todas sus obras con monto y CUI.</p>
<div class="table-wrap"><table><thead><tr><th>Provincia</th><th>Inversiones</th><th>Monto 2027</th></tr></thead><tbody>{prov_rows}</tbody></table></div>
<h2>Proyectos que incluyen a {rn} y otros departamentos</h2>
<p>Estos {len(D['multi'])} proyectos abarcan varias regiones. El monto es el del proyecto completo y no se puede atribuir solo a {rn}, por eso no se suma al total.</p>
<div class="table-wrap"><table><thead><tr><th>Proyecto</th><th>Entidad</th><th>Monto total</th><th>CUI</th></tr></thead><tbody>{multi_rows}</tbody></table></div>
<h2>De dónde salen estos datos y cómo leerlos</h2>
<ul class="clean">
<li><strong>Fuente:</strong> anexos de la Ley de Presupuesto del Sector Público 2027, aprobada por el Pleno el 20 de noviembre de 2026 (<a href="{PRES_LEY_URL}" rel="noopener" target="_blank">nota del Congreso</a>) y datos del <a href="{PRES_MEF_URL}" rel="noopener" target="_blank">MEF</a>. La consolidación por nivel y pliego es un trabajo propio de este sitio.</li>
<li><strong>Municipalidades:</strong> el anexo no indica la municipalidad en cada fila. La entidad se asignó según el distrito o la provincia que menciona el nombre del proyecto; {sum(1 for r in rows if r['inf'])} registros locales se marcan «asignación inferida».</li>
{PRES_NOTAS.get(rs, "")}
<li><strong>Importante:</strong> este no es un portal oficial. Para confirmar un proyecto, busca su CUI en <a href="https://ofi5.mef.gob.pe/invierte/consultaPublica/consultaInversiones" rel="noopener" target="_blank">Invierte.pe</a>. Un proyecto presupuestado no implica que se ejecute en 2027.</li>
</ul>
<h2>Preguntas frecuentes</h2>
{''.join(f'<details class="faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faq)}
<p><a href="~/presupuesto-2027.html">← Presupuesto 2027 en todas las regiones</a> · <a href="~/explica/presupuesto-publico-2027-que-es-como-se-aprueba-y-que-incluye.html">Qué incluye el Presupuesto 2027</a></p>
</div></section>
<script>
(function(){{
var q=document.getElementById('pr-q'),pv=document.getElementById('pr-prov'),nv=document.getElementById('pr-niv'),est=document.getElementById('pr-estado'),lst=document.getElementById('pr-lista'),mas=document.getElementById('pr-mas');
if(!q) return;
var D=[],res=[],shown=0,FIRST=6,PAGE=20;
function norm(t){{return String(t).toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'');}}
function fmt(n){{return 'S/ '+n.toString().replace(/\\B(?=(\\d{{3}})+(?!\\d))/g,',');}}
function card(r){{var d=document.createElement('article');d.className='pr-card';
 var h=document.createElement('h3');h.textContent=r.i;d.appendChild(h);
 var m=document.createElement('p');m.className='pr-monto';m.textContent=fmt(r.m);d.appendChild(m);
 var p=document.createElement('p');p.className='pr-meta';
 p.textContent=r.n+' · '+r.p+(r.inf?' (asignación inferida)':'')+' · '+(r.d&&r.d.indexOf('Ámbito')!==0?r.d+', ':'')+r.pr+' · CUI '+r.c+' · '+r.a;
 d.appendChild(p);return d;}}
function more(){{var end=Math.min(shown+(shown?PAGE:FIRST),res.length);for(var i=shown;i<end;i++)lst.appendChild(card(res[i]));shown=end;mas.hidden=shown>=res.length;}}
function run(){{var w=norm(q.value.trim()).split(/\\s+/).filter(Boolean);
 res=D.filter(function(r){{if(pv.value&&r.pr!==pv.value)return false;if(nv.value&&r.n!==nv.value)return false;return w.every(function(x){{return r._s.indexOf(x)>-1;}});}});
 res.sort(function(a,b){{return b.m-a.m;}});lst.innerHTML='';shown=0;more();
 var tot=res.reduce(function(s,r){{return s+r.m;}},0);
 est.textContent=res.length? res.length+(res.length===1?' inversión':' inversiones')+' por '+fmt(tot)+'.' : 'No encontramos esa obra. Prueba con el distrito, una palabra del proyecto o el CUI.';
 if(typeof gtag==='function'&&q.value.trim().length>2){{clearTimeout(window.__prt);window.__prt=setTimeout(function(){{gtag('event','busqueda_presupuesto',{{region:'{rs}',termino:q.value.trim().slice(0,60),resultados:res.length}});}},900);}}}}
fetch("~/data/presupuesto-2027-{rs}.json").then(function(r){{return r.json();}}).then(function(j){{
 D=j.rows.map(function(r){{r._s=norm([r.i,r.p,r.pr,r.d,r.c,r.n].join(' '));return r;}});run();
}}).catch(function(){{est.textContent='No pudimos cargar el buscador. Usa la lista por provincia de abajo.';}});
q.addEventListener('input',run);pv.addEventListener('change',run);nv.addEventListener('change',run);mas.addEventListener('click',more);
}})();
</script>"""
    add(f"{base}.html", f"Presupuesto 2027 en {rn}: obras y montos",
        f"Busca si la obra de tu distrito en {rn} está en el Presupuesto 2027: {len(rows)} inversiones por {_millones(tot)}, por provincia, con monto y CUI.",
        body, h1=f"Presupuesto 2027 en {rn}: ¿está presupuestada la obra de tu distrito?",
        crumbs=[("Presupuesto 2027", "presupuesto-2027.html"), (rn, f"{base}.html")], date="2026-11-23",
        ld_extra={"@context": "https://schema.org", "@type": "FAQPage",
                  "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    # una página por provincia
    for k in order:
        L = sorted(provs[k], key=lambda r: -r["m"])
        t = sum(r["m"] for r in L)
        by = {}
        for r in L:
            by.setdefault(r["n"], []).append(r)
        kn = "Ámbito regional o no precisado" if k.startswith("Ámbito") else f"Provincia de {k}"
        secs = ""
        for niv in ("Gobierno Nacional", "Gobierno Regional", "Gobierno Local"):
            if niv not in by:
                continue
            tr = "".join(
                f'<tr><td>{esc(r["i"])}</td><td>{esc(r["p"])}' + (" <small>(asignación inferida)</small>" if r["inf"] else "") +
                f'</td><td>{esc(r["d"]) if r["d"] and not r["d"].startswith("Ámbito") else "—"}</td><td>{_soles(r["m"])}</td><td>CUI {esc(r["c"])}</td></tr>'
                for r in by[niv])
            secs += (f'<h2>{niv}: {len(by[niv])} inversiones por {_soles(sum(r["m"] for r in by[niv]))}</h2>'
                     f'<div class="table-wrap"><table><thead><tr><th>Inversión</th><th>Entidad</th><th>Distrito</th><th>Monto 2027</th><th>CUI</th></tr></thead><tbody>{tr}</tbody></table></div>')
        dists = sorted({r["d"] for r in L if r["d"] and not r["d"].startswith("Ámbito")})
        pb = (f'<section class="block"><div class="wrap"><p class="resumen"><strong>En breve:</strong> el Presupuesto 2027 incluye {len(L)} inversiones de '
              f'{"ámbito regional o sin provincia precisada" if k.startswith("Ámbito") else "la provincia de " + esc(k)} ({rn}) por {_soles(t)}.'
              + (f' Distritos con obras: {esc(", ".join(dists))}.' if dists else "") +
              f'</p>{secs}<p class="upd">Datos de los anexos de la Ley de Presupuesto 2027 consolidados por este sitio; no es un portal oficial. Confirma cada proyecto por su CUI en '
              f'<a href="https://ofi5.mef.gob.pe/invierte/consultaPublica/consultaInversiones" rel="noopener" target="_blank">Invierte.pe</a>. '
              f'Más sobre el método en <a href="~/{base}.html">Presupuesto 2027 en {rn}</a>.</p></div></section>')
        add(f"{base}/{_slug(k)}.html", (("Presupuesto 2027: provincia de " + k if k == rn else f"Presupuesto 2027 en {k}") if not k.startswith("Ámbito") else f"Presupuesto 2027: ámbito regional de {rn}"),
            f"Obras e inversiones de {'ámbito regional' if k.startswith('Ámbito') else 'la provincia de ' + k} ({rn}) en el Presupuesto 2027: {len(L)} proyectos por {_millones(t)}, con CUI.",
            pb, h1=f"Presupuesto 2027 en {k if k.startswith('Ámbito') else 'la provincia de ' + k} ({rn}): obras y montos",
            crumbs=[("Presupuesto 2027", "presupuesto-2027.html"), (rn, f"{base}.html"), (kn, f"{base}/{_slug(k)}.html")], date="2026-11-23")
    return len(rows), tot


_pres_cards = ""
_pres_n = 0
for _rs, (_rn, _D) in PRES.items():
    _n, _t = _pres_region_pages(_rs, _rn, _D)
    _pres_n += _n
    _pres_cards += (f'<div class="card"><span class="tag">Región</span><h3><a href="~/presupuesto-2027/{_rs}.html">{_rn}</a></h3>'
                    f'<p>{_n} inversiones por {_millones(_t)}. Busca por distrito, obra o CUI.</p><a class="more" href="~/presupuesto-2027/{_rs}.html">Buscar en {_rn} →</a></div>')
for _pn in PRES_PENDIENTES:
    _pres_cards += (f'<div class="card"><span class="tag">En preparación</span><h3>{_pn}</h3>'
                    f'<p>Estamos preparando el detalle del Presupuesto 2027 para {_pn}. Escríbenos desde <a href="~/contacto.html">Contacto</a> si quieres que avisemos cuando esté.</p></div>')
PRES_HUB_FAQ = [
    ("¿Cómo sé si la obra de mi distrito está en el Presupuesto 2027?",
     "Entra a la página de tu región, escribe el nombre de tu distrito, de la obra o su número CUI y revisa si aparece con un monto para 2027."),
    ("¿Cuándo se aprobó el Presupuesto 2027?",
     "El Pleno del Congreso aprobó la Ley de Presupuesto del Sector Público para el Año Fiscal 2027 el 20 de noviembre de 2026, por S/ 266,506 millones, según el Congreso."),
    ("¿Es información oficial?",
     "Los montos salen de los anexos de la ley, pero la consolidación por región es de este sitio y no reemplaza al MEF. Para confirmar un proyecto, busca su CUI en Invierte.pe."),
]
add("presupuesto-2027.html", "Presupuesto 2027: ¿está tu obra incluida?",
    "Averigua si la obra de tu distrito, provincia o región está presupuestada para 2027. Buscador con monto y CUI por región, con datos de los anexos de la ley.",
    f"""<section class="block"><div class="wrap">
<p class="resumen"><strong>En breve:</strong> el Pleno del Congreso aprobó el Presupuesto 2027 el 20 de noviembre de 2026 (S/ 266,506 millones). Elige tu región y revisa si la obra de tu distrito o provincia tiene dinero asignado.</p>
<div class="pr-by"><p><strong>Una herramienta ciudadana de César Revilla</strong>, diputado por Piura (Fuerza Popular): para que cualquier peruano revise si el Estado asignó dinero a la obra de su zona. Mira <a href="~/explica/cesar-revilla-pleno-19-noviembre-2026-propuestas-presupuesto-2027.html">lo que propuso César Revilla en el debate del Pleno</a>.</p></div>
<h2>Elige tu región</h2>
<div class="grid">{_pres_cards}</div>
<h2>¿Cómo funciona el buscador de obras del Presupuesto 2027?</h2>
<ol class="clean"><li>Entra a tu región.</li><li>Escribe el distrito, una palabra de la obra (colegio, agua, pista, puesto de salud) o el número CUI.</li><li>Mira el monto, la entidad que ejecuta la obra y la página del anexo de la ley donde aparece.</li></ol>
<p>También puedes recorrer cada provincia. Si quieres entender qué incluye el presupuesto y cómo se vota, lee <a href="~/explica/presupuesto-publico-2027-que-es-como-se-aprueba-y-que-incluye.html">qué incluye el Presupuesto 2027</a> y <a href="~/explica/pleno-19-noviembre-2026-que-se-dijo-presupuesto-2027.html">lo que se dijo en el debate del Pleno</a>.</p>
<h2>Preguntas frecuentes</h2>
{''.join(f'<details class="faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in PRES_HUB_FAQ)}
<p class="upd">Fuente: <a href="{PRES_LEY_URL}" rel="noopener" target="_blank">Congreso de la República</a> y anexos de la ley. Este sitio no es un portal oficial del Congreso ni del MEF.</p>
</div></section>""",
    h1="Presupuesto 2027: ¿está presupuestada la obra de tu distrito, provincia o región?",
    crumbs=[("Presupuesto 2027", "presupuesto-2027.html")], date="2026-11-23",
    ld_extra={"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in PRES_HUB_FAQ]})


# ============ EN VIVO (transmisiones oficiales del Congreso, incrustadas) ============
YT_CH = "UC9HLcODpEZuBRLSKXZx5igw"   # canal oficial «Congreso de la República del Perú»
EV_VID = "ehMRuO8zzls"               # última sesión del Pleno incrustada (actualizar cada sesión)
EV_FECHA, EV_ISO = "19 de noviembre de 2026", "2026-11-19"
EV_LIVE = "F-ZXA9OS9V0"              # transmisión del Congreso en curso (actualizar)
EV_LIVE_T = "Sesión del Pleno del Congreso de la República, 3 de diciembre de 2026"
EV_FAQ = [
    ("¿Dónde puedo ver en vivo el Pleno del Congreso?", "Aquí mismo, en esta página: se incrusta una transmisión del canal oficial de YouTube del Congreso de la República, en vivo cuando la hay. Este sitio solo la incrusta."),
    ("¿Este sitio es el canal oficial del Congreso?", "No. Es el sitio personal del diputado César Revilla. Las transmisiones pertenecen al Congreso y se ven desde su canal de YouTube."),
    ("¿Qué pasa si no hay una sesión en vivo?", "El primer reproductor muestra la última transmisión del Congreso que incrustamos, ya como grabación. Más abajo está la última sesión del Pleno y el resumen de lo debatido."),
]
add("en-vivo.html", "En vivo: sesiones del Pleno del Congreso",
    "Mira en vivo las sesiones del Pleno del Congreso de la República, con resumen de lo que se debate y enlaces para entender cada tema.",
    f"""<section class="block"><div class="wrap">
<p class="resumen"><strong>En breve:</strong> aquí puedes ver la transmisión oficial del Congreso de la República cuando hay sesión, y debajo, la última sesión del Pleno con un resumen de lo que se debatió. La señal es del canal oficial del Congreso en YouTube.</p>
<h2>Transmisión del Congreso</h2>
<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{EV_LIVE}" title="Transmisión del Congreso de la República: {EV_LIVE_T}" width="800" height="450" loading="lazy" allow="encrypted-media; picture-in-picture" allowfullscreen referrerpolicy="strict-origin-when-cross-origin" style="width:100%;aspect-ratio:16/9;border:0;border-radius:12px"></iframe></div>
<p class="upd">Transmisión del canal oficial del Congreso: {EV_LIVE_T}. Si ya terminó, se ve la grabación. Cuando el Pleno sesiona, esta transmisión se cambia automáticamente a la sesión del Pleno. Más transmisiones en el <a href="https://www.youtube.com/user/congresoperu/streams" rel="noopener" target="_blank">canal oficial del Congreso en YouTube</a>.</p>
<h2>Última sesión del Pleno: {EV_FECHA}</h2>
<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{EV_VID}" title="Sesión del Pleno del Congreso de la República, {EV_FECHA}" width="800" height="450" loading="lazy" allow="encrypted-media; picture-in-picture" allowfullscreen referrerpolicy="strict-origin-when-cross-origin" style="width:100%;aspect-ratio:16/9;border:0;border-radius:12px"></iframe></div>
<h3>Qué se debatió</h3>
<p>Según el Congreso, el Pleno retomó el 19 de noviembre de 2026 el debate de los dictámenes de la Ley de Presupuesto 2027, la Ley de Equilibrio Financiero y la Ley de Endeudamiento del Sector Público. Diputados de varias bancadas presentaron pedidos regionales y la sesión pasó a cuarto intermedio hasta el viernes 20 de noviembre a las 4:00 p. m.</p>
<p><a href="~/explica/pleno-19-noviembre-2026-que-se-dijo-presupuesto-2027.html">Lee qué dijo cada bancada en esta sesión</a>.</p>
<p>El jueves 26 de noviembre de 2026 también sesionó el Pleno de la Cámara de Diputados: <a href="~/explica/pleno-26-noviembre-2026-que-se-dijo-camara-de-diputados.html">lee de qué se habló y qué dijo cada bancada</a>. El video de esa sesión aún no está incrustado aquí.</p>
<p>El martes 1 de diciembre de 2026 sesionó de nuevo el Pleno de la Cámara de Diputados: el canciller Carlos Espá informó sobre el «Escudo de las Américas» y la misa del papa, se devolvió a comisión la derogación de la Ley 32130 y se dio cuenta de una moción para interpelar al ministro Guillermo Shinno. <a href="~/explica/pleno-1-diciembre-2026-que-se-dijo-camara-de-diputados.html">Lee de qué se habló y qué dijo cada bancada</a>. El video de esa sesión aún no está incrustado aquí; puedes verlo en el <a href="https://www.youtube.com/user/congresoperu/streams" rel="noopener" target="_blank">canal oficial del Congreso</a>.</p>
<p>El miércoles 2 de diciembre de 2026 sesionó el Pleno del Senado: aprobó por unanimidad, con 55 votos, el reintegro del IGV a las editoriales de libros por tres años. <a href="~/explica/pleno-2-diciembre-2026-que-se-dijo-senado-reintegro-igv-editoriales.html">Lee de qué se habló y qué dijo cada bancada</a>. El video de esa sesión aún no está incrustado aquí; puedes verlo en el <a href="https://www.youtube.com/user/congresoperu/streams" rel="noopener" target="_blank">canal oficial del Congreso</a>.</p>
<p>El jueves 3 de diciembre de 2026 sesionó el Pleno de la Cámara de Diputados: según el Congreso, aprobó la ley sobre incendios forestales y nuevas penas contra la extorsión, entre otros dictámenes, y admitió la moción para interpelar al ministro Guillermo Shinno. <a href="~/explica/pleno-3-diciembre-2026-que-se-dijo-extorsion-incendios.html">Lee de qué se habló y qué dijo cada bancada</a>. Puedes buscar la grabación en el <a href="https://www.youtube.com/user/congresoperu/streams" rel="noopener" target="_blank">canal oficial del Congreso</a>.</p>
<p>El viernes 4 de diciembre de 2026 sesionó el Pleno de la Cámara de Diputados: según el Congreso, aprobó un texto que cierra el Reinfo el 31 de diciembre, archivó la moción para invitar al ministro de Vivienda por las lluvias en Piura y admitió interpelar al ministro Guillermo Shinno. <a href="~/explica/pleno-4-diciembre-2026-que-se-dijo-reinfo-lluvias-piura.html">Lee de qué se habló y qué dijo cada bancada</a>. El video de esa sesión aún no está incrustado aquí; puedes buscarlo en el <a href="https://www.youtube.com/user/congresoperu/streams" rel="noopener" target="_blank">canal oficial del Congreso</a>.</p>
<p>El miércoles 9 de diciembre de 2026 sesionó el Pleno de la Cámara de Diputados: según el Congreso, aprobó flexibilizar las reglas fiscales para atender El Niño, citó al gobernador regional de Piura a informar el jueves 10 sobre el uso de los fondos de prevención y aprobó por unanimidad dictámenes sobre compras estatales de pescado, bienes retenidos por municipios e ingreso a las escuelas de la Policía. <a href="~/explica/pleno-9-diciembre-2026-que-se-dijo-reglas-fiscales-gobernador-piura.html">Lee de qué se habló y qué dijo cada bancada</a>. El video de esa sesión aún no está incrustado aquí; puedes buscarlo en el <a href="https://www.youtube.com/user/congresoperu/streams" rel="noopener" target="_blank">canal oficial del Congreso</a>.</p>
<p>El jueves 10 de diciembre de 2026 sesionó el Pleno de la Cámara de Diputados: según el Congreso, el gobernador regional de Piura informó sobre los fondos contra El Niño y diputados de seis bancadas cuestionaron la baja ejecución y las obras paralizadas; se aprobó suspender 120 días al diputado Julián Pérez Mallqui y un dictamen contra la captación de menores para delinquir. La censura al canciller Carlos Espá pasó al viernes 11. <a href="~/explica/pleno-10-diciembre-2026-que-se-dijo-gobernador-piura-censura.html">Lee de qué se habló y qué dijo cada bancada</a>. El video de esa sesión aún no está incrustado aquí; puedes buscarlo en el <a href="https://www.youtube.com/user/congresoperu/streams" rel="noopener" target="_blank">canal oficial del Congreso</a>.</p>
<p>El viernes 11 de diciembre de 2026 sesionaron el Pleno de la Cámara de Diputados y el Pleno del Congreso: según el Congreso, se rechazó la censura al canciller Carlos Espá (50 a favor, 55 en contra), se aprobaron dictámenes sobre atraso escolar, cabotaje en emergencias y respuesta ante El Niño, y se delegó en la Comisión Permanente la facultad de legislar durante el receso. El ministro de Energía y Minas respondió además dos interpelaciones. <a href="~/explica/pleno-11-diciembre-2026-que-se-dijo-censura-canciller-facultades.html">Lee de qué se habló y qué dijo cada bancada</a>. El video de esa sesión aún no está incrustado aquí; puedes buscarlo en el <a href="https://www.youtube.com/user/congresoperu/streams" rel="noopener" target="_blank">canal oficial del Congreso</a>.</p>
<p>El lunes 21 de diciembre de 2026 sesionó el Pleno de la Cámara de Diputados: según el Congreso, aprobó suspender 120 días al diputado Heber López Letona por el informe de la Comisión de Ética, con 93 votos a favor, 2 en contra y 13 abstenciones. <a href="~/explica/pleno-21-diciembre-2026-que-se-dijo-heber-lopez-suspension.html">Lee de qué se habló y qué dijo cada bancada</a>. El video de esa sesión aún no está incrustado aquí; puedes buscarlo en el <a href="https://www.youtube.com/user/congresoperu/streams" rel="noopener" target="_blank">canal oficial del Congreso</a>.</p>
<p class="upd">Pleno del Senado del 27 de noviembre de 2026: <a href="~/explica/pleno-27-noviembre-2026-que-se-dijo-senado-emergencias-y-exoneraciones.html">lee de qué se habló y qué dijo cada bancada</a>. El video de esa sesión aún no está incrustado aquí; puedes verlo en el <a href="https://www.youtube.com/user/congresoperu/streams" rel="noopener" target="_blank">canal oficial del Congreso</a>.</p>
<p>Fuentes: <a href="{SRC['congre1119'][1]}" rel="noopener" target="_blank">Congreso: reinició el debate</a> · <a href="{SRC['congdip1119'][1]}" rel="noopener" target="_blank">Congreso: diputados fijan posición</a>.</p>
<h2>Para entender lo que se debate</h2>
<div class="grid">{''.join(card('Explica', x['h1'], x['card'], x['path']) for x in sorted(EXPLICA, key=lambda z: z['iso'], reverse=True)[:3])}</div>
<h2>Preguntas frecuentes</h2>
{''.join(f'<details class="faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in EV_FAQ)}
</div></section>""",
    h1="En vivo: sesiones del Congreso", lead="La transmisión oficial del Pleno y un resumen de lo que se debate, con fuentes.",
    crumbs=[("En vivo", "en-vivo.html")], brand=False, date=EV_ISO,
    ld_extra=[{"@context": "https://schema.org", "@type": "FAQPage",
               "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in EV_FAQ]},
              {"@context": "https://schema.org", "@type": "VideoObject",
               "name": f"Sesión del Pleno del Congreso de la República, {EV_FECHA}",
               "description": "Transmisión oficial del Pleno del Congreso: debate de los dictámenes del Presupuesto 2027, Equilibrio Financiero y Endeudamiento.",
               "thumbnailUrl": [f"https://i.ytimg.com/vi/{EV_VID}/hqdefault.jpg"], "uploadDate": EV_ISO,
               "embedUrl": f"https://www.youtube.com/embed/{EV_VID}",
               "publisher": {"@type": "Organization", "name": "Congreso de la República del Perú"}}])

# ============ VISITA A IGNACIO MERINO, 27 DE NOVIEMBRE (fotos y videos) ============
IM_DIR = "img/lluvias-27nov/"
IM_FOTOS = [  # (archivo, pie de foto, alt)
    ("09-calle-anegada-de-noche.jpg", "Calle anegada de noche durante la lluvia del 27 de noviembre", "Calle con agua acumulada de noche, con personas y funcionarios con camisas de Perú Responde"),
    ("01-personas-zona-inundada.jpg", "Personas y equipos de respuesta en una zona inundada, de noche", "Grupo de personas con impermeables y equipos de respuesta en una calle inundada, de noche"),
    ("02-recorrido-bajo-la-lluvia.jpg", "Recorrido bajo la lluvia con prensa presente, noche del 27 de noviembre", "Funcionarios con impermeables conversan bajo la lluvia mientras la prensa les acerca micrófonos de RPP y TVPerú"),
    ("04-carpa-bidones-agua.jpg", "Carpa con bidones de agua en una zona afectada", "Carpa blanca con bidones de agua y personas debajo, en una calle con restos de la inundación"),
    ("05-prensa-durante-el-recorrido.jpg", "Micrófonos de TVPerú y RPP durante el recorrido", "Micrófonos de TVPerú y RPP frente a funcionarios, de noche, durante el recorrido"),
    ("07-recorrido-calle-inundada.jpg", "Recorrido por una calle inundada, noche del 27 de noviembre", "Funcionarios caminan por una calle con agua, de noche, rodeados de personas"),
    ("10-equipos-de-respuesta.jpg", "Funcionarios con camisas de «Perú Responde» en una calle inundada", "Funcionarios con camisas de Perú Responde y botas de jebe sobre una calle con agua"),
    ("11-conversacion-bajo-la-lluvia.jpg", "Conversación con la prensa bajo la lluvia", "Funcionarios con impermeables conversan frente a un micrófono de TVPerú"),
    ("13-calle-inundada-y-equipos.jpg", "Calle inundada con funcionarios y equipos, urbanización Ignacio Merino", "Funcionarios y personas con botas en una calle inundada, de noche"),
    ("14-avance-por-calle-inundada.jpg", "Avance por una calle inundada durante el recorrido", "Funcionarios avanzan por una calle con agua rodeados de personas, de noche"),
    ("15-recorrido-nocturno.jpg", "Recorrido nocturno con personal de apoyo", "Funcionarios y personal de apoyo en una calle de noche, con casas al fondo"),
    ("17-supervision-en-calle-inundada.jpg", "Supervisión en una calle inundada, noche del 27 de noviembre", "Funcionarios supervisan una calle con agua, de noche"),
]
IM_FOTOS_EXTRA = [
    ("03-microfonos-rpp-tvperu.jpg", "Micrófonos de RPP y TVPerú frente a funcionarios, noche del 27 de noviembre", "Micrófonos de RPP y TVPerú frente a funcionarios con impermeables, de noche"),
    ("06-prensa-y-funcionarios-en-calle.jpg", "Funcionarios y prensa en una calle inundada, noche del 27 de noviembre", "Funcionarios y periodistas en una calle con agua, de noche, junto a un edificio"),
    ("08-prensa-bajo-la-lluvia.jpg", "Funcionarios atienden a la prensa bajo la lluvia", "Funcionarios con impermeables atienden a periodistas con micrófonos bajo la lluvia"),
    ("12-entrevista-bajo-la-lluvia.jpg", "Entrevista con micrófonos de RPP y TVPerú bajo la lluvia", "Funcionarios y micrófonos de RPP y TVPerú en primer plano, de noche"),
    ("16-funcionarios-durante-el-recorrido.jpg", "Funcionarios durante el recorrido, noche del 27 de noviembre", "Funcionarios con camisas de Perú Responde durante un recorrido, de noche"),
]
IM_FOTOS_TODAS = IM_FOTOS + IM_FOTOS_EXTRA
IM28_DIR = "img/lluvias-28nov/"
IM28_VIDEOS = [(1, "Testimonio de una vecina de la zona afectada", "37 s"), (2, "Motobomba drenando el agua acumulada", "24 s"),
               (3, "Recorrido con vecinas junto al agua acumulada", "25 s"), (4, "Diálogo con vecinos entre las viviendas", "23 s"),
               (5, "Motobomba drenando una calle inundada", "13 s"), (6, "Recorrido por una calle inundada", "25 s"), (7, "Calle inundada y vecinos", "18 s")]
IM28_VID_DUR = {1: 37, 2: 24, 3: 25, 4: 23, 5: 13, 6: 25, 7: 18}
_z28 = "zonas afectadas por las lluvias en Veintiséis de Octubre y Castilla, Piura, 28 de noviembre de 2026"
IM28_FOTOS = [
    ("01-madrugada-recorrido-con-la-presidenta.jpg", "Recorrido de madrugada con la presidenta", "Recorrido de madrugada por una calle inundada de Piura junto a la presidenta Keiko Fujimori, 28 de noviembre de 2026"),
    ("02-madrugada-presidenta-y-autoridades.jpg", "La presidenta y autoridades en la calle", "César Revilla junto a la presidenta Keiko Fujimori y autoridades durante el recorrido de madrugada en Piura, 28 de noviembre de 2026"),
    ("03-madrugada-supervision-calle-inundada.jpg", "Supervisión en una calle inundada", "Supervisión de madrugada en una calle inundada de Piura, 28 de noviembre de 2026"),
    ("04-dialogo-con-vecinos-zona-inundada.jpg", "Diálogo con vecinos", f"César Revilla conversa con vecinos en {_z28}"),
    ("05-motobomba-drenando-asentamiento.jpg", "Motobomba drenando el agua", f"Motobomba drenando el agua acumulada en {_z28}"),
    ("06-motobomba-y-vecinos.jpg", "Motobomba y vecinos", f"Vecinos junto a una motobomba instalada en {_z28}"),
    ("07-motobomba-de-cerca.jpg", "Motobomba de cerca", f"Motobomba con mangueras de succión y descarga en {_z28}"),
    ("08-motobomba-en-funcionamiento.jpg", "Motobomba en funcionamiento", f"Motobomba en funcionamiento en {_z28}"),
    ("09-recorrido-junto-al-agua-acumulada.jpg", "Recorrido junto al agua acumulada", f"Recorrido junto al agua de lluvia acumulada en {_z28}"),
    ("10-vecinos-junto-al-agua-acumulada.jpg", "Vecinos junto al agua acumulada", f"Vecinos y equipo junto al agua de lluvia acumulada en {_z28}"),
    ("11-conversacion-con-familias.jpg", "Conversación con familias", f"César Revilla conversa con familias en {_z28}"),
    ("12-reunion-con-vecinas.jpg", "Reunión con vecinas", f"César Revilla se reúne con vecinas en {_z28}"),
    ("13-motobomba-entre-viviendas.jpg", "Motobomba entre viviendas", f"Motobomba drenando agua entre viviendas en {_z28}"),
    ("14-dialogo-con-vecinas-en-la-calle.jpg", "Diálogo con vecinas en la calle", f"César Revilla dialoga con vecinas en la calle en {_z28}"),
    ("15-instalacion-de-mangueras.jpg", "Instalación de mangueras", f"Instalación de mangueras para el drenaje en {_z28}"),
    ("16-instalacion-de-motobomba.jpg", "Instalación de una motobomba", f"César Revilla en la instalación de una motobomba en {_z28}"),
]
IM_VIDEOS = [  # (n, título, duración legible)
    (1, "Lluvia de noche sobre la avenida", "21 s"),
    (2, "Personas en la calle durante la lluvia", "16 s"),
    (3, "Lluvia y cableado en la calle, de noche", "10 s"),
    (4, "Recorrido entre personas en la zona afectada", "50 s"),
]

def _dur(sec): return f"PT{sec}S"
IM_VID_DUR = {1: 21, 2: 16, 3: 10, 4: 50}
def im_ld(include_videos=True, lista=None):
    lista = lista or IM_FOTOS
    imgs = [{"@type": "ImageObject", "contentUrl": f"{BASE}/{IM_DIR}{f}", "url": f"{BASE}/{IM_DIR}{f}", "name": cap, "description": alt,
             "uploadDate": "2026-11-27", "representativeOfPage": False, "encodingFormat": "image/jpeg"} for f, cap, alt in lista]
    out = [{"@context": "https://schema.org", "@type": "ImageGallery", "name": "Fotos de la respuesta a las lluvias en Ignacio Merino, Piura (27 de noviembre de 2026)",
            "dateCreated": "2026-11-27", "inLanguage": "es-PE", "image": imgs, "about": {"@type": "Thing", "name": "Fenómeno El Niño en Piura"}}]
    if include_videos:
        for n, t, d in IM_VIDEOS:
            out.append({"@context": "https://schema.org", "@type": "VideoObject", "name": t,
                        "description": f"{t}. Video grabado la noche del 27 de noviembre de 2026 durante las lluvias en Piura.",
                        "thumbnailUrl": f"{BASE}/{IM_DIR}poster-{n}.jpg", "uploadDate": "2026-11-27", "duration": _dur(IM_VID_DUR[n]),
                        "contentUrl": f"{BASE}/{IM_DIR}video-{n}.mp4", "inLanguage": "es-PE"})
    return out
DENGUE_EMER_IMGS = [('cesar-revilla-declara-a-la-prensa-emergencia-dengue-piura.jpg', 'César Revilla habla ante micrófonos de ANP, RPP, Canal N y Latina Noticias en el Congreso sobre la emergencia por dengue en Piura', 'El diputado César Revilla atiende a la prensa en el Congreso.'), ('cesar-revilla-pide-emergencia-sanitaria-dengue-piura-camaras.jpg', 'Primer plano de César Revilla declarando sobre la emergencia sanitaria por dengue en Piura, con una cámara de televisión al frente', 'César Revilla sobre el pedido de emergencia sanitaria por dengue para Piura.'), ('cesar-revilla-dengue-piura-declaraciones-congreso.jpg', 'César Revilla en declaraciones sobre dengue, camas UCI y vigilancia clínica en Piura', 'Declaraciones del diputado por Piura sobre la respuesta al dengue.')]
SM_EXTRA = {}  # path -> xml de imágenes/videos para el sitemap
DENGUE_FLYERS = [('01-mas-ninos-de-piura-vacuna-dengue-6-a-20-anos.jpg', 'Más niños de Piura podrán vacunarse contra el dengue, desde los 6 hasta los 20 años', 'Flyer: Más niños de Piura podrán vacunarse contra el dengue, desde los 6 hasta los 20 años; la gestión del despacho de César Revilla y el anuncio del MINSA'), ('02-tu-hijo-tiene-entre-6-y-20-anos-vacuna-dengue.jpg', '¿Tu hijo tiene entre 6 y 20 años? Pronto podrá recibir la vacuna contra el dengue', 'Flyer: ¿Tu hijo tiene entre 6 y 20 años? Pronto podrá recibir gratis la vacuna contra el dengue, con foto de César Revilla con vecinas de Piura'), ('03-dengue-piura-4-de-cada-7-fallecidos-ninos.jpg', '4 de cada 7 fallecidos por dengue en Piura fueron niños', 'Flyer: 4 de cada 7 muertes por dengue en Piura fueron niños; por eso se intervino ante el MINSA para vacunar desde los 6 años'), ('04-cumplir-6-en-piura-vacuna-dengue.jpg', 'Cumplir 6 en Piura ahora trae un regalo que puede salvarle la vida', 'Flyer: torta con seis velas; cumplir 6 en Piura ahora trae un regalo que puede salvarle la vida: la vacuna contra el dengue'), ('05-comunicado-del-zancudo-vacuna-desde-6-anos.jpg', 'Comunicado del zancudo: mala noticia, ahora vacunan desde los 6 años', 'Flyer: un zancudo enojado dice: mala noticia para mí, ahora vacunan desde los 6 años; déjalo sin casa: lava, escobilla y tapa tus depósitos de agua')]
def _sm_img(lista, d=None):
    d = d or IM_DIR
    return "".join(f"<image:image><image:loc>{BASE}/{d}{f}</image:loc><image:caption>{esc(cap)}</image:caption></image:image>" for f, cap, alt in lista)
def _sm_vid(videos=None, d=None, durs=None, cuando="la noche del 27 de noviembre de 2026", fecha="2026-11-27"):
    videos = videos or IM_VIDEOS; d = d or IM_DIR; durs = durs or IM_VID_DUR
    return "".join(f"<video:video><video:thumbnail_loc>{BASE}/{d}poster-{n}.jpg</video:thumbnail_loc><video:title>{esc(t)}</video:title>"
                   f"<video:description>{esc(t)}. Video de {cuando} durante las lluvias en Piura.</video:description>"
                   f"<video:content_loc>{BASE}/{d}video-{n}.mp4</video:content_loc><video:duration>{durs[n]}</video:duration>"
                   f"<video:publication_date>{fecha}</video:publication_date></video:video>" for n, t, dd in videos)
IM_TITULO = "La presidenta Keiko Fujimori llega a Piura y encabeza la respuesta a la emergencia por lluvias"
IM_BAJADA = "El diputado César Revilla coordina con los ministros Marco Antonio Vinelli y Rafael Belaunde la distribución de ayuda y la supervisión de los equipos de respuesta en las zonas más afectadas."
IM_NOTA = [
    "La presidenta de la República, Keiko Fujimori, llegó a Piura en la noche del 27 de noviembre de 2026 para dirigir las acciones de respuesta ante las intensas lluvias que afectaron distintos sectores de la ciudad.",
    "Una de las zonas más críticas es la urbanización Ignacio Merino, donde el agua superó el metro de altura. Allí se realizan labores de evacuación, drenaje y asistencia a las familias afectadas. La mandataria recorrió la zona en un bote inflable para verificar directamente la situación de los vecinos.",
    "El diputado César Revilla acompaña y coordina las acciones junto al ministro de Desarrollo Agrario y Riego, Marco Antonio Vinelli Ruiz, y al ministro de Defensa, Rafael Belaunde Llosa. Entre ellas figuran la distribución de ayuda humanitaria, la organización de equipos de apoyo y la verificación del funcionamiento de los Sistemas Alternativos de Recolección y Evacuación de Agua de Lluvia (SARE), de las motobombas y de los equipos de trasvase desplegados en los puntos críticos de Piura.",
    "En Ignacio Merino, el Ejecutivo dispuso reforzar la capacidad de drenaje con equipos adicionales, mientras efectivos de las Fuerzas Armadas y de la Policía participan en el rescate y la evacuación. Revilla acompañó a los ministros en la supervisión de estos trabajos y en las coordinaciones para que las motobombas drenen con rapidez las zonas que siguen inundadas.",
]
def im_galeria(lista=None, d=None):
    d = d or IM_DIR
    figs = "".join(
        f'<figure><a href="~/{d}{f}" target="_blank" rel="noopener"><img src="~/{d}{f}" alt="{esc(alt)}" loading="lazy" width="800" height="600"></a>'
        f'</figure>' for f, cap, alt in (lista or IM_FOTOS))
    return f'<div class="gallery im-gallery">{figs}</div>'
def im_videos(videos=None, d=None, cuando="noche del 27 de noviembre"):
    videos = videos or IM_VIDEOS; dd = d or IM_DIR
    vs = "".join(
        f'<figure class="im-video"><video controls preload="none" playsinline poster="~/{dd}poster-{n}.jpg" title="{esc(t)}" aria-label="{esc(t)}">'
        f'<source src="~/{dd}video-{n}.mp4" type="video/mp4"></video>'
        f'<figcaption>{esc(t)} · {dur} · {cuando}</figcaption></figure>' for n, t, dur in videos)
    return f'<div class="im-videos">{vs}</div>'
IM_SEC = f"""<h2 id="ignacio-merino">27 de noviembre: respuesta a las lluvias en Ignacio Merino</h2>
<article class="im-nota">
<h3>{esc(IM_TITULO)}</h3>
<p class="im-bajada"><strong>{esc(IM_BAJADA)}</strong></p>
{''.join(f'<p>{esc(p)}</p>' for p in IM_NOTA)}
<p class="fen-fecha">Nota informativa del 27 de noviembre de 2026, difundida en las cuentas de César Revilla y replicada por medios locales; texto editado para esta página. Fuentes: <a href="https://www.facebook.com/story.php?story_fbid=1768234545312255&amp;id=100063771796817" rel="noopener" target="_blank">publicación en Facebook</a> y <a href="https://www.instagram.com/p/DgRLeSHjis1/" rel="noopener" target="_blank">publicación en Instagram</a>.</p>
</article>
<h3>Fotos</h3>
{im_galeria()}
<h3>Videos</h3>
{im_videos()}
<p class="upd">Fotos y videos de la noche del 27 de noviembre de 2026.</p>
"""

# ============ REVILLA EN EL FEN (galería de videos y fotos) ============
FEN_ITEMS = [  # más nuevo primero; cada ítem: fecha ISO, fecha legible, título, texto de César, fuente (fb = Facebook, tt = id de TikTok), nota Explica
    dict(iso="2026-12-26", fecha="26 de diciembre de 2026, 8:33 p. m.",
         lugar="Castilla, Piura", titulo="Antes y después: la calle inundada el 24 amaneció seca el 25 de diciembre",
         cita="24 de diciembre, inundada. 25 de diciembre, seca. Mientras muchas familias se preparaban para la Nochebuena, nosotros estábamos en Villa Chulucanas instalando motobombas. El agua había entrado a las casas y a las calles, y no podíamos esperar. Al día siguiente, el 25 de diciembre, la calle amaneció completamente seca. Lo que antes era agua hoy es tierra firme. Queda barro y queda trabajo por hacer, pero también queda la esperanza de volver a casa.",
         tt="7723790894817611026",
         resumen="César Revilla publicó un video del antes y después de una calle de Castilla: inundada el 24 de diciembre, cuando se instalaron motobombas, y seca el 25 de diciembre.",
         explica=None),
    dict(iso="2026-12-24", fecha="24 de diciembre de 2026, 5:22 p. m.",
         lugar="Castilla, vía a Chulucanas", titulo="Motobombas en Castilla y llamado a los dueños de predios para llegar a los drenes",
         cita="Este 24 de diciembre no hay descanso: seguimos en la cancha. Hoy estuvimos en Castilla, en la zona de la vía a Chulucanas, coordinando con el Ejecutivo para que siga llegando la ayuda para drenar el agua de las lluvias. Las motobombas ya están trabajando y el agua empieza a bajar. Hago un llamado a los dueños de predios privados deshabitados de esta zona: permitan el paso para llegar a los drenes y desfogar el agua.",
         tt="7722999564592041217",
         resumen="César Revilla publicó que el 24 de diciembre estuvo en Castilla, en la vía a Chulucanas, coordinando con el Ejecutivo la ayuda para drenar el agua, y pidió a los dueños de predios deshabitados permitir el paso hacia los drenes.",
         explica=None),
    dict(iso="2026-12-24", fecha="24 de diciembre de 2026, 11:45 a. m.",
         lugar="Piura", titulo="Vecinos agradecen la ayuda recibida durante las lluvias y las fiestas",
         cita="Ustedes son la razón por la que seguimos en la cancha. Cada «gracias» de este video tiene detrás una historia: una motobomba que llegó a tiempo para sacar el agua de una casa, una chocolatada que llenó de sonrisas a los niños, un vaso de leche que no se detuvo, una familia que pasó estas fiestas con un poco más de alivio.",
         tt="7722912565122485525",
         resumen="César Revilla publicó un video con mensajes de vecinos de distintos sectores de Piura que agradecen motobombas para drenar el agua, maquinaria, donaciones y chocolatadas.",
         explica=None),
    dict(iso="2026-12-23", fecha="23 de diciembre de 2026, 7:47 p. m.",
         lugar="Salitral, Los Pinos de San Juan y Polvorines", titulo="Combustible para evacuar el agua estancada tras la lluvia",
         cita="Cuando el agua no da tregua, la ayuda tiene que llegar rápido. Entregamos 5 galones de combustible para que los vecinos puedan evacuar el agua estancada entre Salitral, Los Pinos de San Juan y Polvorines, después de la lluvia de anoche.",
         tt="7722665827748646196",
         resumen="César Revilla publicó que entregó 5 galones de combustible para que los vecinos evacuen el agua estancada entre Salitral, Los Pinos de San Juan y Polvorines tras la lluvia.",
         explica=None),
    dict(iso="2026-12-22", fecha="22 de diciembre de 2026, 9:45 a. m.",
         lugar="Noroeste de Piura y Curumuy", titulo="Dos motobombas reparadas y combustible para la maquinaria en Curumuy",
         cita="Desde la cancha se solucionan los problemas. Reparamos 2 motobombas para drenar el noroeste de Piura. Gestionamos combustible para que la maquinaria siga en Curumuy y no colapse la tubería que lleva agua a Piura. Junto a la Municipalidad Provincial de Piura, el MTC y el Gobierno Nacional.",
         tt="7722139558053203221",
         resumen="César Revilla publicó que se repararon dos motobombas para drenar el sector noroeste de Piura y que gestionó combustible para la maquinaria que trabaja en Curumuy, para evitar el colapso de la tubería que abastece de agua a la ciudad.",
         explica=None),
    dict(iso="2026-12-18", fecha="18 de diciembre de 2026, 4:39 p. m.",
         lugar="Vendavales, Piura", titulo="Maquinaria para reabrir la vía de los aguateros en Vendavales",
         cita="En Vendavales las lluvias dejaron las calles intransitables y los aguateros ya no podían entrar. Muchas familias se quedaron sin agua. Los dirigentes nos avisaron y coordinamos la maquinaria pesada para aplanar y acomodar la vía. Hoy el paso está accesible otra vez y el agua vuelve a llegar a las casas.",
         tt="7720761856117329172",
         resumen="César Revilla publicó que coordinó maquinaria pesada para reacondicionar las calles de Vendavales, que las lluvias dejaron intransitables para los camiones aguateros.",
         explica=None),
    dict(iso="2026-12-18", fecha="18 de diciembre de 2026, 7:17 a. m.",
         lugar="Los Pinos del Norte y Villa La Luna", titulo="Comedores populares tras la inundación, junto al MIDIS",
         cita="Junto al MIDIS en Los Pinos del Norte y Villa La Luna. Verificamos los comedores populares tras la inundación y coordinamos con la municipalidad el drenaje y el abastecimiento continuo para las familias afectadas.",
         tt="7720617174733393172",
         resumen="César Revilla publicó que, junto al MIDIS, verificó los comedores populares de Los Pinos del Norte y Villa La Luna tras la inundación y coordinó con la municipalidad el drenaje y el abastecimiento.",
         explica=None),
    dict(iso="2026-12-17", fecha="17 de diciembre de 2026, 6:06 p. m.",
         lugar="Catacaos, Piura", titulo="Navidad con los niños de Catacaos en temporada de lluvias",
         cita="Una mañana de sonrisas, juegos y alegría con los niños y sus familias, junto a nuestro amigo Víctor. Se vienen meses duros por las lluvias, pero Catacaos no está solo.",
         tt="7720413329843309825",
         resumen="César Revilla publicó un video de una actividad navideña con niños y familias de Catacaos, y señaló que se vienen meses difíciles por las lluvias.",
         explica=None),
    dict(iso="2026-12-16", fecha="16 de diciembre de 2026",
         lugar="Los Pinos del Norte, Veintiséis de Octubre", titulo="Alimentos para familias inundadas de Los Pinos del Norte, junto al MIDIS",
         cita="Hay familias en Piura que no pueden cocinar ni alimentarse porque el agua se llevó todo. Por eso llevamos alimentos a las zonas inundadas de Los Pinos del Norte, junto al MIDIS y en coordinación con la municipalidad. Con el diputado César Revilla recorrimos las viviendas para ver de cerca lo que necesitan.",
         tt="7720017446886722868",
         resumen="César Revilla publicó que llevaron alimentos a las familias de las zonas inundadas de Los Pinos del Norte, que no podían cocinar ni alimentarse tras la inundación, junto al MIDIS y en coordinación con la municipalidad, y que recorrieron las viviendas para conocer lo que necesitan.",
         explica=None),
    dict(iso="2026-12-15", fecha="15 de diciembre de 2026, 9:08 p. m.",
         lugar="Cielo Azul del Norte, Piura", titulo="Motobomba instalada en Cielo Azul del Norte para drenar el agua acumulada",
         cita="Motobomba instalada en Cielo Azul del Norte, Piura, para drenar el agua acumulada tras las lluvias. Vecinas del sector cuentan cómo estaba la zona: agua hasta las rodillas y familias afectadas.",
         tt="7719717803850222869",
         resumen="César Revilla publicó un video de la motobomba instalada en Cielo Azul del Norte, Piura, para drenar el agua acumulada tras las lluvias, con el testimonio de vecinas del sector sobre el agua hasta las rodillas y las familias afectadas.",
         explica=None),
    dict(iso="2026-12-15", fecha="15 de diciembre de 2026, 8:38 a. m.",
         lugar="Chutuque, Bajo Piura", titulo="Chutuque: primera reunión técnica en campo de PSI, ANA y ANIN por un aliviadero al río Piura",
         cita="Por primera vez, PSI, ANA y ANIN se sentaron a trabajar juntos en un aliviadero para el río Piura. Esto es Chutuque: la primera reunión técnica en campo, con maquinaria trabajando, para que el Bajo Piura tenga menos caudal cuando llegue El Niño.",
         tt="7719524722983243028",
         resumen="César Revilla publicó el video de la primera reunión técnica en campo de PSI, ANA y ANIN en Chutuque, con maquinaria trabajando, para un aliviadero que busca reducir el caudal del río Piura en el Bajo Piura ante El Niño. La página explicativa reúne datos de prensa y preguntas frecuentes.",
         explica="gestion/que-es-chutuque-aliviadero-rio-piura-video-psi-ana-anin.html"),
    dict(iso="2026-12-10", fecha="10 de diciembre de 2026",
         lugar="Prevención y fiscalización", titulo="Pedido de investigar a las tres últimas gestiones regionales por la falta de prevención ante las inundaciones",
         cita="Caiga quien caiga. He pedido que se investigue a las tres últimas gestiones regionales y a todos los responsables por la falta de prevención frente a las inundaciones en Piura. También deben revisarse contratos, empresas y recursos utilizados durante estos años.",
         tt="7717846160852995329",
         resumen="César Revilla publicó que pidió investigar a las tres últimas gestiones regionales y a todos los responsables por la falta de prevención frente a las inundaciones en Piura, y que se revisen contratos, empresas y recursos usados durante esos años.",
         explica=None),
    dict(iso="2026-12-09", fecha="9 de diciembre de 2026",
         lugar="Pleno de Diputados", titulo="Voto a favor de la cláusula de excepción a las reglas macrofiscales por la emergencia",
         cita="Voté a favor de la cláusula de excepción a las reglas macrofiscales porque, frente a una emergencia, el Estado necesita tener capacidad para reaccionar. Piura necesita recursos para enfrentar las lluvias, inundaciones y los efectos del Fenómeno El Niño.",
         tt="7717400954592611636",
         resumen="César Revilla publicó que votó a favor de la cláusula de excepción a las reglas macrofiscales para que el Estado pueda reaccionar en una emergencia, y que Piura necesita recursos para enfrentar las lluvias, las inundaciones y los efectos del Fenómeno El Niño.",
         explica="explica/pleno-9-diciembre-2026-que-se-dijo-reglas-fiscales-gobernador-piura.html"),
    dict(iso="2026-12-08", fecha="8 de diciembre de 2026",
         lugar="Los Pinos del Norte, Veintiséis de Octubre", titulo="Motobomba, zanja al dren y bomba de Vivienda funcionando de nuevo en Los Pinos del Norte",
         cita="Los vecinos de Los Pinos del Norte lo dicen claro. Motobomba trabajando, maquinaria abriendo la zanja al dren y una bomba de Vivienda que llevaba 8 días parada, otra vez funcionando. No nos vamos mientras haya agua en sus casas.",
         tt="7717079902922673428",
         resumen="César Revilla publicó un video con vecinos de Los Pinos del Norte, con una motobomba trabajando, maquinaria abriendo la zanja al dren y una bomba de Vivienda que, según indicó, llevaba 8 días parada y volvió a funcionar.",
         explica=None),
    dict(iso="2026-12-06", fecha="6 de diciembre de 2026",
         lugar="Los Pinos del Norte, Veintiséis de Octubre", titulo="Motobombas en Los Pinos del Norte y llamado a voluntarios",
         cita="Aún la emergencia no acaba y seguimos apoyando. Por eso hoy volvimos a Los Pinos del Norte, en Veintiséis de Octubre, para ayudar con motobombas y seguir sacando el agua de las zonas afectadas. Pero solos no alcanza. Necesitamos que además del Ministerio de Defensa, Vivienda y la empresa privada, se sumen voluntarios. Cada apoyo cuenta y cada minuto también.",
         tt="7716277358835043590",
         resumen="César Revilla publicó que volvió a Los Pinos del Norte, en Veintiséis de Octubre, para apoyar con motobombas en la evacuación del agua, y pidió que se sumen voluntarios al trabajo del Ministerio de Defensa, Vivienda y la empresa privada.",
         explica=None),
    dict(iso="2026-12-05", fecha="5 de diciembre de 2026, madrugada",
         lugar="Zonas críticas de Piura", titulo="Madrugada del 5 de diciembre: recorrido con el ministro de Defensa",
         cita="Desde ayer y durante toda la madrugada, hasta el amanecer, hemos estado en las zonas más afectadas por las lluvias en Piura, gestionando ayuda y acompañando a las familias que más lo necesitan. Junto al ministro de Defensa, recorrimos los puntos críticos y coordinamos acciones para responder rápido, porque en una emergencia cada minuto cuenta.",
         tt="7715908370066115846",
         resumen="César Revilla publicó que pasó la madrugada del 5 de diciembre, hasta el amanecer, en las zonas más afectadas por las lluvias, junto al ministro de Defensa, recorriendo puntos críticos con Fuerzas Armadas, motobombas y un vehículo anfibio de la Marina.",
         explica=None),
    dict(iso="2026-12-02", fecha="2 de diciembre de 2026, 6:30 p. m.",
         lugar="A.H. Las Lomas de Piura", titulo="Visita de campo con ENOSA: pronto luz provisional para el A.H. Las Lomas de Piura",
         cita="¡Pronto luz provisional para el A.H. Las Lomas de Piura! Junto a vecinos y ENOSA verificamos en campo que sí es factible acercar el punto de conexión eléctrica. Ya hay tendido y muretes de luz; vamos con las gestiones técnicas y administrativas. Seguimos desde la cancha.",
         fb="https://www.facebook.com/story.php?story_fbid=1774165391385837&id=100063771796817",
         resumen="César Revilla publicó que, junto a vecinos y ENOSA, verificó en campo que es factible acercar el punto de conexión eléctrica al A.H. Las Lomas de Piura, donde ya hay tendido y muretes de luz; siguen las gestiones técnicas y administrativas.",
         explica="gestion/las-lomas-de-piura-luz-provisional-enosa.html"),
    dict(iso="2026-12-01", fecha="1 de diciembre de 2026",
         lugar="Piura", titulo="Drenaje de zonas inundadas y apoyo a familias damnificadas: la emergencia no termina",
         cita="Pasaron algunos días desde las fuertes lluvias, pero seguimos ahí, donde más nos necesitan. Continuamos coordinando el drenaje de las zonas inundadas, apoyando con entrega de alimentos y acompañando a las familias afectadas y damnificadas. La emergencia no termina cuando deja de llover. Seguimos desde la cancha.",
         fb="https://www.facebook.com/reel/1642530437891289",
         resumen="César Revilla publicó que, pasados unos días de las fuertes lluvias, continúa coordinando el drenaje de las zonas inundadas, apoyando con entrega de alimentos y acompañando a las familias afectadas y damnificadas.",
         explica=None),
    dict(iso="2026-11-29", fecha="29 de noviembre de 2026",
         lugar="Piura", titulo="Entrega de alimentos a familias damnificadas junto a la empresa privada",
         cita="Acompañamos a la empresa privada que donó alimentos para las familias damnificadas y, junto a nuestro equipo, también pusimos manos a la obra en la preparación y entrega de la comida. Y no nos olvidamos de nadie: ayudamos a alimentar a personas y también a nuestros animalitos afectados por las lluvias. Ese es el verdadero trabajo: estar donde más nos necesitan, ayudando de verdad y siempre desde la cancha.",
         fb="https://www.facebook.com/reel/1462082519452707",
         resumen="César Revilla publicó que acompañó a una empresa privada que donó alimentos para las familias damnificadas por las lluvias y que su equipo participó en la preparación y entrega de la comida, incluida la alimentación de animales afectados.",
         explica=None),
    dict(iso="2026-11-28", fecha="28 de noviembre de 2026",
         lugar="Veintiséis de Octubre y Castilla, Piura", titulo="Motobombas para Armando Villanueva del Campo, Villa la Luna y El Indio",
         cita="¡Piura, no estás sola! Desde la madrugada recibimos y acompañamos a nuestra presidenta Keiko Fujimori, quien llegó a Piura para atender personalmente esta emergencia. Asimismo, hemos logrado gestionar y trasladar motobombas al asentamiento humano Armando Villanueva del Campo, Villa la Luna en Veintiséis de Octubre, y a otras zonas afectadas, como el Indio, del distrito de Castilla. En estos momentos difíciles, la solidaridad debe convertirse en acción. Seguiremos trabajando y recorriendo las zonas afectadas para llevar ayuda a quienes más lo necesitan. Estamos para servir, estamos para ayudar y estamos con nuestra gente. ¡Fuerza, Piura!",
         fb="https://www.facebook.com/reel/1841439950389211",
         resumen="César Revilla publicó que acompañó desde la madrugada a la presidenta Keiko Fujimori en su llegada a Piura y que gestionó el traslado de motobombas al asentamiento humano Armando Villanueva del Campo y a Villa la Luna, en Veintiséis de Octubre, y a El Indio, en Castilla.",
         explica=None),
    dict(iso="2026-11-27", fecha="27 de noviembre de 2026",
         lugar="Ignacio Merino, Piura", titulo="Supervisión del SARE de Ignacio Merino junto a la presidenta Keiko Fujimori",
         cita="Junto a nuestra presidenta Keiko Sofia Fujimori Higuchi, supervisamos en campo la respuesta del SARE de Ignacio Merino ante las lluvias. Seguimos en la cancha, trabajando por la seguridad y bienestar de las familias piuranas.",
         fb="https://www.facebook.com/reel/1462092135369165",
         resumen="César Revilla publicó que, junto a la presidenta Keiko Fujimori, supervisó en campo la respuesta del SARE (sistema de recolección y evacuación de agua de lluvia) de Ignacio Merino ante las lluvias.",
         explica=None),
    dict(iso="2026-11-24", fecha="24 de noviembre de 2026",
         lugar="Sobrevuelo del río Piura y Chulucanas", titulo="Respuesta inmediata: descolmatación y ayuda para familias afectadas",
         cita="Hoy, junto con el Premier, ministros y colegas diputados, sobrevolamos el río Piura para verificar los trabajos de descolmatación y evaluar la situación ante las intensas lluvias. Sobrevolamos Chulucanas y venimos coordinando la entrega de ayuda para las familias afectadas. Sabemos lo que significa para nuestros hermanos piuranos vivir con la incertidumbre de las lluvias. Por eso, no hay tiempo que perder. La ayuda debe llegar cuanto antes a quienes más la necesitan. Seguimos trabajando desde la cancha, porque ¡Perú responde!",
         fb="https://www.facebook.com/reel/1176281168677659",
         resumen="Sobrevuelo junto al Premier, ministros y diputados para verificar los trabajos de descolmatación y coordinar la ayuda a familias afectadas, según lo que publicó César Revilla."),
    dict(iso="2026-11-24", fecha="24 de noviembre de 2026, 4:50 a. m.",
         lugar="Rumbo a Piura", titulo="Viaje con el presidente del Consejo de Ministros y el diputado Albañil",
         cita="Vamos a Piura para gestionar toda la ayuda posible en las zonas más afectadas por las lluvias. Lo hacemos junto al Presidente del Consejo de Ministros y el diputado Albañil. Tenemos que estar siempre en la cancha.",
         fb="https://www.facebook.com/reel/28557465393932507",
         resumen="César Revilla anunció que viaja a Piura con el Presidente del Consejo de Ministros y el diputado Albañil para gestionar ayuda en las zonas más afectadas.",
         explica="explica/cesar-revilla-viaja-a-piura-por-las-lluvias-24-noviembre-2026.html"),
]
FEN_FAQ = [
    ("¿Qué es el FEN?", "Es el Fenómeno El Niño: calentamiento del mar que en el norte del Perú puede traer lluvias intensas e inundaciones. Para 2026-2027 el Gobierno declaró estado de emergencia por peligro ante lluvias asociadas a El Niño, según Infobae (3 de noviembre de 2026)."),
    ("¿De dónde salen los videos y fotos de esta página?", "De las cuentas oficiales de César Revilla y, en el caso de la noche del 27 de noviembre, de las fotos y videos que acompañan la nota informativa. Cada uno indica su fecha y, cuando existe, enlaza a la publicación original. Cuando hay notas de prensa o comunicados oficiales sobre la actividad, se enlazan aparte."),
    ("¿Esta página afirma que César Revilla logró obras o ayuda?", "No. Solo muestra lo que él publicó y lo que dicen las fuentes citadas. Los resultados se agregan únicamente cuando hay un documento o una nota que los respalde."),
]
def _tt_url(it): return f"https://www.tiktok.com/@cesarrevillav/video/{it['tt']}"
def _fen_item(it, n, total):
    if it.get("tt"):
        href, red = _tt_url(it), "TikTok"
        media = f'''<div class="fen-video"><iframe src="https://www.tiktok.com/player/v1/{it['tt']}?description=0&amp;music_info=0&amp;rel=0" title="Video de César Revilla en TikTok: {it['titulo']}" width="360" height="640" loading="lazy" style="border:none;overflow:hidden" allowfullscreen="true" allow="encrypted-media; fullscreen; picture-in-picture; web-share"></iframe></div>'''
    else:
        red = "Facebook"
        href = it["fb"]
        q = href.replace(":", "%3A").replace("/", "%2F")
        if "story.php" in href:
            from urllib.parse import quote as _quote
            src_fb = "https://www.facebook.com/plugins/post.php?href=" + _quote(href, safe="") + "&amp;show_text=true&amp;width=340"
            tit_fb = "Publicación de César Revilla"
        else:
            src_fb = f"https://www.facebook.com/plugins/video.php?height=640&amp;href={q}%2F&amp;show_text=false&amp;width=360&amp;t=0"
            tit_fb = "Video de César Revilla"
        media = f'''<div class="fen-video"><iframe src="{src_fb}" title="{tit_fb}: {it['titulo']}" width="360" height="640" loading="lazy" style="border:none;overflow:hidden" scrolling="no" frameborder="0" allowfullscreen="true" allow="autoplay; clipboard-write; encrypted-media; picture-in-picture; web-share"></iframe></div>'''
    badge = '<span class="fen-badge">Última parada</span>' if n == 0 else ''
    if it.get("explica"):
        mas = f'<a class="more" href="~/{it["explica"]}">Ver contexto y fuentes →</a>'
    else:
        mas = f'<a class="more" href="{href}" rel="noopener" target="_blank">Ver en {red} →</a>'
    return f"""<article class="card fen-card">
{media}
<span class="tag">{it['lugar']}</span> {badge}
<h3>{it['titulo']}</h3>
<p class="fen-fecha"><time datetime="{it['iso']}">{it['fecha']}</time></p>
<p>{it['resumen']}</p>
{mas}
</article>"""
def _fen_ruta():
    pts = list(reversed(FEN_ITEMS))
    chips = ''.join(f'<li{" class=\"fen-ahora\"" if i == len(pts)-1 else ""}>{x["lugar"]}</li>' for i, x in enumerate(pts))
    return f'<ol class="fen-chips" aria-label="Recorrido en orden cronológico">{chips}</ol>'
add("revilla-en-el-fen.html", "Revilla en el FEN: fotos y videos de las lluvias en Piura",
    "Fotos, videos y la nota del 27 de noviembre de 2026 sobre la respuesta a las lluvias en Ignacio Merino, Piura, y el recorrido de César Revilla en el FEN.",
    f"""<section class="block"><div class="wrap">
<p class="resumen"><strong>En breve:</strong> aquí se reúnen, con fecha y fuente, los videos y fotos de César Revilla, diputado por Piura, en las zonas afectadas por las lluvias del Fenómeno El Niño (FEN). Se actualiza a medida que se publican nuevas actividades.</p>
<p class="rep-cta"><a class="btn" href="~/reporta-lluvias.html">¿Lluvias en tu zona? Reporta tu problema</a> <a class="btn ghost" href="~/fenomeno-el-nino-2026-2027.html">Datos del Senamhi en vivo</a></p>
{IM_SEC}
<h2>El recorrido de César Revilla en el FEN</h2>
<p>Cada parada es una actividad que César Revilla publicó. La más reciente va primero. La ruta de abajo muestra el recorrido en orden, de la primera a la última parada. Toca un video para verlo y usa «Compartir» para enviarlo.</p>
{_fen_ruta()}
<div class="grid fen-grid">
{''.join(_fen_item(i, n, len(FEN_ITEMS)) for n, i in enumerate(FEN_ITEMS))}
</div>
<h2>Sigue las nuevas paradas en sus cuentas oficiales</h2>
<p>Cada actividad se publica primero en las redes de César Revilla. Estas son sus cuentas oficiales:</p>
<ul class="canales-sociales">
<li><a href="https://www.facebook.com/cesarrevillav" rel="me noopener" target="_blank">Facebook: facebook.com/cesarrevillav</a></li>
<li><a href="https://www.instagram.com/cesarrevillav/" rel="me noopener" target="_blank">Instagram: @cesarrevillav</a></li>
<li><a href="https://www.tiktok.com/@cesarrevillav" rel="me noopener" target="_blank">TikTok: @cesarrevillav</a></li>
</ul>
<h2>Para entender el Fenómeno El Niño en Piura</h2>
<div class="grid">
{card("Guía", "Bono FEN de S/ 200: consulta con tu DNI", "Enlace oficial, requisitos y cómo cobrar.", "guias/bono-fen-200-soles-consulta-dni.html")}
{card("Guía", "César Revilla y el Fenómeno El Niño", "Lo que ha planteado y logrado desde 2021.", "guias/cesar-revilla-fenomeno-el-nino.html")}
{card("Tema", "Lluvias y drenaje en Piura", "Gestiones documentadas sobre drenaje pluvial.", "temas/lluvias-y-drenaje.html")}
{card("Presupuesto", "¿Tu obra está en el Presupuesto 2027?", "Busca por distrito, obra o CUI.", "presupuesto-2027.html")}
</div>
<p><a class="btn" href="~/galeria-fenomeno-el-nino.html">Ver la galería completa del Fenómeno El Niño</a></p>
<h2>Preguntas frecuentes</h2>
{''.join(f'<details class="faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in FEN_FAQ)}
<p class="upd">Los videos pertenecen a las cuentas de César Revilla y se muestran incrustados desde Facebook y TikTok. Actualizado el 6 de diciembre de 2026.</p>
</div></section>""",
    h1="Revilla en el FEN: videos y fotos desde las zonas afectadas por las lluvias",
    lead="Sus visitas y gestiones ante el Fenómeno El Niño en Piura, con fecha y fuente.",
    crumbs=[("Revilla en el FEN", "revilla-en-el-fen.html")], brand=False, date="2026-12-27",
    ld_extra=im_ld(False) + [{"@context": "https://schema.org", "@type": "NewsArticle", "headline": IM_TITULO, "description": IM_BAJADA,
               "datePublished": "2026-11-27", "dateModified": "2026-11-27", "inLanguage": "es-PE",
               "image": [f"{BASE}/{IM_DIR}{IM_FOTOS[0][0]}"], "mainEntityOfPage": f"{BASE}/revilla-en-el-fen",
               "about": {"@type": "Thing", "name": "Lluvias y Fenómeno El Niño en Piura"}, "publisher": PERSON_REF},
              {"@context": "https://schema.org", "@type": "FAQPage",
               "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FEN_FAQ]}])
SM_EXTRA["revilla-en-el-fen.html"] = _sm_img(IM_FOTOS)

# ============ GALERÍA DEL FENÓMENO EL NIÑO ============
GAL_FAQ = [
    ("¿Qué incluye esta galería?", "Las fotos y videos de la noche del 27 de noviembre de 2026 en la urbanización Ignacio Merino (Piura), junto con los videos que César Revilla publicó durante la emergencia por las lluvias del Fenómeno El Niño. Cada pieza indica su fecha."),
    ("¿Quién tomó las fotos y videos?", "Provienen del material recibido por el equipo digital del diputado César Revilla. No se identifica a las personas por su rostro; los pies solo describen lo que se ve."),
    ("¿Se actualiza?", "Sí. Se agregan nuevas fotos y videos a medida que haya actividades. Para datos oficiales usa la página de El Niño con datos del Senamhi."),
]
add("galeria-fenomeno-el-nino.html", "Galería del Fenómeno El Niño en Piura: fotos y videos",
    "Fotos y videos de las lluvias del Fenómeno El Niño en Piura: Ignacio Merino (27 de noviembre de 2026), motobombas en Veintiséis de Octubre y Castilla (28 de noviembre) y los videos de César Revilla.",
    f"""<section class="block"><div class="wrap">
<p class="resumen"><strong>En breve:</strong> fotos y videos de la emergencia por las lluvias del Fenómeno El Niño en Piura, con fecha y descripción. Incluye la noche del 27 de noviembre de 2026 en la urbanización Ignacio Merino, la jornada del 28 de noviembre con motobombas en Veintiséis de Octubre y Castilla, y los videos que César Revilla publicó en la emergencia.</p>
<p class="rep-cta"><a class="btn" href="~/fenomeno-el-nino-2026-2027.html">Datos del Senamhi en vivo</a> <a class="btn ghost" href="~/reporta-lluvias.html">Reporta tu problema</a> <a class="btn ghost" href="~/revilla-en-el-fen.html#ignacio-merino">Leer la nota del 27 de noviembre</a></p>
<h2 id="fotos-28-noviembre">Fotos: 28 de noviembre, motobombas en Veintiséis de Octubre y Castilla</h2>
<p>Desde la madrugada, César Revilla acompañó a la presidenta Keiko Fujimori en su llegada a Piura. Durante el día, según publicó, se gestionó y trasladó motobombas al asentamiento humano Armando Villanueva del Campo y a Villa la Luna, en Veintiséis de Octubre, y a El Indio, en Castilla. <a href="https://www.facebook.com/reel/1841439950389211" target="_blank" rel="noopener">Ver el video en Facebook</a>.</p>
{im_galeria(IM28_FOTOS, IM28_DIR)}
<h2>Videos: 28 de noviembre</h2>
{im_videos(IM28_VIDEOS, IM28_DIR, "28 de noviembre")}
<h2>Fotos: noche del 27 de noviembre, Ignacio Merino</h2>
{im_galeria(IM_FOTOS_TODAS)}
<h2>Videos: noche del 27 de noviembre</h2>
{im_videos()}
<h2>Videos de César Revilla durante la emergencia</h2>
<div class="grid fen-grid">
{''.join(_fen_item(i, n, len(FEN_ITEMS)) for n, i in enumerate(FEN_ITEMS))}
</div>
<h2>Preguntas frecuentes</h2>
{''.join(f'<details class="faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in GAL_FAQ)}
<p class="upd">Fotos y videos del 27 y 28 de noviembre de 2026. Los videos de Facebook y TikTok se muestran incrustados desde las cuentas de César Revilla. Actualizado el 6 de diciembre de 2026.</p>
</div></section>""",
    h1="Galería del Fenómeno El Niño en Piura: fotos y videos",
    lead="Las lluvias y la respuesta a la emergencia, en imágenes y con fecha.",
    crumbs=[("Galería El Niño", "galeria-fenomeno-el-nino.html")], brand=False, date="2026-12-16",
    ld_extra=im_ld(True, IM_FOTOS_TODAS) + [{"@context": "https://schema.org", "@type": "ImageGallery",
               "name": "Fotos del 28 de noviembre de 2026: motobombas en Veintiséis de Octubre y Castilla, Piura", "dateCreated": "2026-11-28", "inLanguage": "es-PE",
               "image": [{"@type": "ImageObject", "contentUrl": f"{BASE}/{IM28_DIR}{f}", "url": f"{BASE}/{IM28_DIR}{f}", "name": cap, "description": alt,
                          "uploadDate": "2026-11-28", "encodingFormat": "image/jpeg"} for f, cap, alt in IM28_FOTOS]}] + [
               {"@context": "https://schema.org", "@type": "VideoObject", "name": t, "description": f"{t}. Video del 28 de noviembre de 2026 en zonas afectadas por las lluvias en Veintiséis de Octubre y Castilla, Piura.",
                "thumbnailUrl": f"{BASE}/{IM28_DIR}poster-{n}.jpg", "uploadDate": "2026-11-28", "duration": _dur(IM28_VID_DUR[n]),
                "contentUrl": f"{BASE}/{IM28_DIR}video-{n}.mp4", "inLanguage": "es-PE"} for n, t, d in IM28_VIDEOS] + [{"@context": "https://schema.org", "@type": "FAQPage",
               "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in GAL_FAQ]}])
SM_EXTRA["galeria-fenomeno-el-nino.html"] = _sm_img(IM28_FOTOS, IM28_DIR) + _sm_img(IM_FOTOS_TODAS) + _sm_vid(IM28_VIDEOS, IM28_DIR, IM28_VID_DUR, "el 28 de noviembre de 2026", "2026-11-28") + _sm_vid()
SM_EXTRA["gestion/emergencia-sanitaria-dengue-oficio-revilla-minsa.html"] = _sm_img([(f, c, a) for f, a, c in DENGUE_EMER_IMGS], "img/emergencia-dengue/")
SM_EXTRA["gestion/que-es-chutuque-aliviadero-rio-piura-video-psi-ana-anin.html"] = ("<video:video><video:thumbnail_loc>" + BASE + "/img/chutuque/poster-chutuque.jpg</video:thumbnail_loc><video:title>Reunión técnica entre PSI, ANA y ANIN en el canal Chutuque, Piura</video:title><video:description>Primera reunión técnica entre el PSI, la ANA y la ANIN en el canal aliviadero Chutuque, en Sechura, Piura.</video:description><video:content_loc>" + BASE + "/img/chutuque/video-chutuque-reunion-psi-ana-anin.mp4</video:content_loc><video:duration>70</video:duration><video:publication_date>2026-12-15</video:publication_date></video:video>")
SM_EXTRA["gestion/vacuna-dengue-6-a-20-anos-piura.html"] = _sm_img(DENGUE_FLYERS, "img/dengue-vacuna/")

# ============ REPORTA TU PROBLEMA POR LAS LLUVIAS ============
REPORTE_WA_B64 = "NTE5NDE2MDg3MzE="   # número que recibe los reportes, en base64 (no va en texto plano en la página)
REP_TIPOS = ["Calle o avenida inundada", "Vivienda afectada o sin acceso", "Sin luz, agua o desagüe",
             "Vía, puente o camino bloqueado o dañado", "Dren, canal o quebrada desbordada u obstruida",
             "Colegio o centro de salud afectado", "Familia que necesita ayuda", "Otro problema"]
REP_ZONAS = ["Piura", "Castilla", "Veintiséis de Octubre", "Catacaos", "Sullana", "Bellavista", "Tambogrande",
             "Chulucanas", "Morropón", "Talara", "Paita", "Sechura", "Ayabaca", "Huancabamba", "Otra zona de Piura"]
REP_FAQ = [
    ("¿Esto reemplaza a Defensa Civil o a los números de emergencia?",
     "No. Si hay peligro para la vida, llama primero al 105 (Policía), 116 (Bomberos) o 106 (SAMU). Este formulario es un canal ciudadano para ordenar reportes; no es una línea de emergencia ni garantiza una respuesta inmediata."),
    ("¿Qué pasa con mi reporte?",
     "Al enviarlo se abre WhatsApp con tu mensaje ya escrito y llega al equipo digital que lo recibe. Tú decides si lo envías. Con los reportes se puede ordenar qué zonas piden ayuda y canalizarlos a las autoridades que corresponda."),
    ("¿Puedo mandar fotos?",
     "Sí. Después de enviar el mensaje, adjunta las fotos o videos en el mismo chat de WhatsApp. Indica la dirección o una referencia clara para ubicar el lugar."),
    ("¿Qué datos piden?",
     "Solo lo que escribes en el formulario: tipo de problema, zona, referencia y, si quieres, tu nombre y teléfono. No pedimos DNI ni datos bancarios."),
]
_rep_opts = lambda xs: "".join(f'<option value="{esc(x)}">{esc(x)}</option>' for x in xs)
REP_BODY = """<section class="block"><div class="wrap">
<div class="rep-alert" role="note"><strong>Si hay peligro para la vida, llama primero:</strong> 105 Policía Nacional · 116 Bomberos · 106 SAMU. Esta página no es una línea de emergencia.</div>
<p class="resumen"><strong>En breve:</strong> cuéntanos qué pasa en tu calle o distrito por las lluvias. Al enviar, se abre WhatsApp con tu reporte listo y llega al equipo digital de César Revilla, diputado por Piura. Sirve para ordenar qué zonas piden ayuda; no garantiza una respuesta inmediata.</p>
<h2>Reporta tu problema</h2>
<form id="rep-form" class="rep-form">
<label>¿Qué está pasando?<select name="tipo" required><option value="">Elige una opción</option>__TIPOS__</select></label>
<label>Zona o distrito<select name="zona" required><option value="">Elige una opción</option>__ZONAS__</select></label>
<label>Dirección o referencia (calle, cuadra, colegio, mercado cercano)<input name="ref" type="text" maxlength="160" required autocomplete="street-address"></label>
<label>Cuéntanos qué ocurre (opcional)<textarea name="detalle" rows="4" maxlength="500"></textarea></label>
<div class="rep-two"><label>Tu nombre (opcional)<input name="nombre" type="text" maxlength="80" autocomplete="name"></label>
<label>Tu teléfono (opcional)<input name="tel" type="tel" maxlength="20" autocomplete="tel"></label></div>
<label class="rep-ok"><input type="checkbox" name="ok" required> Acepto que mi reporte se envíe por WhatsApp al equipo digital y se use para ordenar y canalizar reportes. <a href="~/politica-de-privacidad.html">Política de privacidad</a>.</label>
<button class="btn" type="submit">Enviar reporte por WhatsApp</button>
<p class="rep-note">Se abrirá WhatsApp con el mensaje listo; tú decides si lo envías. Puedes adjuntar fotos en el chat.</p>
</form>
<h2>Situación actual en Piura (27 de noviembre de 2026)</h2>
<p>Resumen con las fuentes de hoy. Las cifras cambian durante el día: confirma siempre en <a href="https://www.senamhi.gob.pe/" rel="noopener" target="_blank">Senamhi</a> e <a href="https://portal.indeci.gob.pe/" rel="noopener" target="_blank">Indeci</a>.</p>
<ul>
<li><strong>Alerta roja del Senamhi:</strong> lluvias de moderada a extrema intensidad en la costa y sierra norte, con aviso meteorológico N.° 486 hasta el domingo 29 de noviembre, según <a href="https://forbes.pe/actualidad/2026-11-27/lluvias-e-inundaciones-golpean-piura-y-tumbes-crece-la-emergencia-por-el-nino" rel="noopener" target="_blank">Forbes Perú</a> y <a href="https://elcomercio.pe/peru/piura/luvias-en-piura-exhortan-a-implementar-clases-virtuales-y-teletrabajo-este-viernes-27-de-noviembre-ante-emergencia-fenomeno-el-nino-apuesplan-ultimas-noticia/" rel="noopener" target="_blank">El Comercio</a>.</li>
<li><strong>Lo que cayó el 26 de noviembre:</strong> <a href="https://infobae.com/peru/2026/11/27/lluvias-extremas-en-piura-en-una-noche-cayo-lo-que-llueve-en-un-ano-y-fue-la-mayor-tormenta-desde-2017" rel="noopener" target="_blank">Infobae</a> reporta 73,2 mm en Piura y 75,3 mm en El Chira. Algunas cifras son estimaciones de un meteorólogo, no datos oficiales.</li>
<li><strong>Afectación:</strong> Forbes Perú cita al Indeci con unas 2.000 familias afectadas en Piura, y un reporte preliminar del COEN sin daños a personas. Hay calles inundadas y tránsito interrumpido en varias avenidas de la ciudad, y ambientes inundados en el Hospital Regional Cayetano Heredia. La altura del agua varía mucho por zona.</li>
<li><strong>Medidas:</strong> la Defensoría del Pueblo pidió clases virtuales y evaluar el teletrabajo este viernes 27; el Ejército y el Ministerio de Vivienda hacen labores de drenaje.</li>
</ul>
<p><strong>Datos en vivo:</strong> mira los <a href="~/fenomeno-el-nino-2026-2027.html">avisos del Senamhi y el estado de El Niño 2026–2027</a>.</p>
<h2>Qué hacer mientras tanto</h2>
<p>Sigue las precauciones de Indeci, evita cruzar zonas inundadas y mantén a la mano los teléfonos de emergencia. Lo tienes en la <a href="~/explica/lluvias-en-piura-que-hacer-y-telefonos-de-emergencia.html">guía de lluvias en Piura</a>. Para ver cómo ha trabajado César Revilla frente al Fenómeno El Niño, entra a <a href="~/revilla-en-el-fen.html">Revilla en el FEN</a> o a la <a href="~/galeria-fenomeno-el-nino.html">galería con fotos y videos</a>.</p>
<h2>Preguntas frecuentes</h2>
__FAQ__
<p class="upd">Información revisada el 27 de noviembre de 2026 en medios y avisos públicos. Los reportes ciudadanos no son datos oficiales.</p>
</div></section>
<script>
(function(){var f=document.getElementById("rep-form");if(!f)return;
f.addEventListener("submit",function(e){e.preventDefault();
var v=function(n){return(f.elements[n].value||"").trim()};
var m="Reporte de lluvias (cesarrevilla.com)\\n";
m+="Problema: "+v("tipo")+"\\nZona: "+v("zona")+"\\nReferencia: "+v("ref")+"\\n";
if(v("detalle"))m+="Detalle: "+v("detalle")+"\\n";
if(v("nombre"))m+="Nombre: "+v("nombre")+"\\n";
if(v("tel"))m+="Teléfono: "+v("tel")+"\\n";
m+="Enviado: "+new Date().toLocaleString("es-PE");
try{if(window.gtag)gtag("event","reporte_lluvias",{tipo:v("tipo"),zona:v("zona")})}catch(x){}
window.open("https://wa.me/"+atob("__WA__")+"?text="+encodeURIComponent(m),"_blank","noopener");});})();
</script>"""
REP_BODY = (REP_BODY.replace("__WA__", REPORTE_WA_B64).replace("__TIPOS__", _rep_opts(REP_TIPOS))
            .replace("__ZONAS__", _rep_opts(REP_ZONAS))
            .replace("__FAQ__", "".join(f'<details class="faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in REP_FAQ)))
add("reporta-lluvias.html", "Reporta tu problema por las lluvias en Piura",
    "Reporta calles inundadas, viviendas afectadas o servicios caídos por las lluvias en Piura, con el estado de la emergencia al 27 de noviembre de 2026.",
    REP_BODY, h1="Reporta tu problema por las lluvias en Piura",
    lead="Cuéntanos qué pasa en tu calle o distrito. Tu reporte llega por WhatsApp al equipo digital de César Revilla.",
    crumbs=[("Reporta lluvias", "reporta-lluvias.html")], brand=False, date="2026-11-27",
    ld_extra=[{"@context": "https://schema.org", "@type": "FAQPage",
               "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in REP_FAQ]}])

NI_FAQ = [
    ("¿De dónde salen los datos de esta página?",
     "Los avisos y el estado de El Niño costero se leen en vivo desde la web oficial del Senamhi cada vez que abres la página (con una copia de 10 minutos en tu navegador). La tabla de lluvia estimada viene de un modelo meteorológico (Open-Meteo) y no es un dato oficial."),
    ("¿Qué es El Niño costero?",
     "Es un calentamiento anormal del mar frente a la costa norte del Perú que el ENFEN (comisión multisectorial) monitorea. Puede traer lluvias intensas en la costa norte, como Tumbes y Piura. La alerta y su duración las define el ENFEN en sus comunicados oficiales."),
    ("¿Por qué dice 2026–2027?",
     "Porque el ENFEN informó que El Niño costero continuaría hasta inicios del invierno de 2027, según el comunicado oficial vigente en Senamhi. Si el ENFEN lo cambia, esta página lo mostrará al leer la fuente."),
    ("¿Esta página reemplaza los avisos oficiales?",
     "No. Es un resumen que facilita encontrarlos. Ante una alerta, confirma siempre en senamhi.gob.pe e indeci.gob.pe y sigue las indicaciones de Defensa Civil."),
]
NI_BODY = """<section class="block"><div class="wrap">
<div class="rep-alert" role="note"><strong>Si hay peligro para la vida, llama primero:</strong> 105 Policía Nacional · 116 Bomberos · 106 SAMU. Esta página no es una línea de emergencia.</div>
<p class="resumen"><strong>En breve:</strong> aquí se reúnen, en un solo lugar, los avisos meteorológicos vigentes del Senamhi y el estado de El Niño costero 2026–2027. Los avisos se leen en vivo desde el Senamhi cada vez que abres la página; el estado de El Niño es una captura con enlace a la fuente. ¿Tienes un problema en tu zona? <a href="~/reporta-lluvias.html">Repórtalo aquí</a>.</p>
<h2>Estado de El Niño costero</h2>
<div id="ni-estado" class="ni-box" aria-live="polite">
<p class="ni-big"><strong>Alerta de El Niño Costero</strong></p>
<p>El Niño costero continuaría hasta inicios del invierno de 2027, según el Comunicado Oficial ENFEN N.° 20-2026 (13 de noviembre de 2026).</p>
<p class="ni-hora">Captura del 27 de noviembre de 2026 del Senamhi. Confirma la última versión en la <a href=\"https://www.senamhi.gob.pe/?p=fenomeno-el-nino\" rel=\"noopener\" target=\"_blank\">página oficial</a>.</p>
</div>
<h2>Avisos meteorológicos del Senamhi</h2>
<div id="ni-avisos" class="ni-box" aria-live="polite">
<ul class="ni-lista"><li class="ni-av ni-rojo ni-main"><span class="ni-pill">ROJO</span><div><strong>Aviso de precipitaciones en la costa norte y sierra</strong><br><span class="ni-meta">Aviso N.° 486 · vigente hasta el 29 de noviembre de 2026 · <a href="https://www.senamhi.gob.pe/?p=aviso-meteorologico" rel="noopener" target="_blank">Ver avisos en Senamhi</a></span></div></li></ul>
<p class="ni-hora">Captura del 27 de noviembre de 2026. Con JavaScript se actualiza en vivo desde Senamhi.</p>
</div>
<p><button type="button" id="ni-refresh" class="btn ghost">Actualizar datos</button></p>
<h2>Lluvia estimada en el norte (modelo, no oficial)</h2>
<div id="ni-modelo" class="ni-box" aria-live="polite"><p class="ni-hora">Cargando estimación…</p></div>
<h2>Fuentes oficiales</h2>
<ul>
<li><a href="https://www.senamhi.gob.pe/?p=aviso-meteorologico" rel="noopener" target="_blank">Senamhi: avisos meteorológicos</a></li>
<li><a href="https://www.senamhi.gob.pe/?p=fenomeno-el-nino" rel="noopener" target="_blank">Senamhi: Fenómeno El Niño y comunicados ENFEN</a></li>
<li><a href="https://www.gob.pe/institucion/senamhi/tema/reportes-hidrologicos" rel="noopener" target="_blank">Senamhi: reportes hidrológicos (ríos)</a></li>
<li><a href="https://portal.indeci.gob.pe/" rel="noopener" target="_blank">Indeci: emergencias y recomendaciones</a></li>
</ul>
<h2>Bono FEN de S/ 200</h2>
<p>Consulta con tu DNI si recibes el bono en la <a href="~/guias/bono-fen-200-soles-consulta-dni.html">guía del Bono Extraordinario FEN</a>, con el enlace oficial del MIDIS.</p>
<h2>Qué hacer</h2>
<p>Revisa la <a href="~/explica/lluvias-en-piura-que-hacer-y-telefonos-de-emergencia.html">guía de lluvias en Piura</a>, mira la <a href="~/galeria-fenomeno-el-nino.html">galería del Fenómeno El Niño</a>, <a href="~/reporta-lluvias.html">reporta tu problema</a> y conoce el trabajo de César Revilla en <a href="~/revilla-en-el-fen.html">Revilla en el FEN</a>.</p>
<h2>Preguntas frecuentes</h2>
__FAQ__
<p class="upd">Datos de Senamhi y ENFEN leídos en vivo; modelo Open-Meteo referencial. Captura estática del 27 de noviembre de 2026.</p>
</div></section>
<script src="~/elnino.js?v=__V__" defer></script>"""
NI_BODY = NI_BODY.replace("__V__", _asset_v("elnino.js")).replace("__FAQ__", "".join(f'<details class="faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in NI_FAQ))
add("fenomeno-el-nino-2026-2027.html", "El Niño 2026–2027: datos del Senamhi en vivo",
    "Reporte del Fenómeno El Niño 2026–2027 en Piura: avisos del Senamhi y estado del ENFEN en vivo, lluvia estimada y fuentes oficiales.",
    NI_BODY, h1="Reporte del Fenómeno El Niño 2026–2027: datos del Senamhi",
    lead="Avisos meteorológicos y estado de El Niño costero, leídos en vivo desde Senamhi, con enlaces a las fuentes oficiales.",
    crumbs=[("El Niño 2026–2027", "fenomeno-el-nino-2026-2027.html")], brand=False, date="2026-11-27",
    ld_extra=[{"@context": "https://schema.org", "@type": "FAQPage",
               "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in NI_FAQ]}])

# ============ HUBS DE TEMA ============
for slug, t in TEMAS.items():
    items = [f for f in FICHAS if f["tema"] == slug]
    cards = "".join(card("Ficha", f["h1"], f["resumen"], f["path"]) for f in items)
    body = f"""<section class="block"><div class="wrap">
<p class="lead" style="color:var(--ink)">{t['intro']}</p>
<h2>Fichas de este tema</h2>
<div class="grid">{cards}</div>
{pend(t['pend'])}
<p><a href="~/gestion.html">← Volver a Gestión</a></p>
</div></section>"""
    add(f"temas/{slug}.html", t["seo"], t["desc"], body, h1=t["h1"], lead=t["desc"],
        crumbs=[("Gestión", "gestion.html"), (t["h1"], f"temas/{slug}.html")])

# ============ GESTIÓN (hub) ============
tema_cards = "".join(card("Tema", t["h1"], t["card"], f"temas/{s}.html", img=f"img/temas/{s}.jpg", alt=TEMA_IMG[s]) for s, t in TEMAS.items())
all_cards = "".join(card("Ficha", f["h1"], f["resumen"], f["path"]) for f in FICHAS if f["folder"] == "gestion")
gestion_body = f"""<section class="block"><div class="wrap">
<h2>Por tema</h2>
<div class="grid">{tema_cards}</div>
</div></section>
<section class="block alt"><div class="wrap">
<h2>Todas las fichas de gestión</h2>
<div class="grid">{all_cards}</div>
<p><a class="btn" href="~/proyectos-de-ley.html">Ver sus leyes</a></p>
{pend("Cada obra, reunión, oficio o pedido de información nuevo debe entrar como una ficha propia (con fecha, lugar, monto y documento). Meta sugerida: 2 fichas por semana.")}
</div></section>"""
add("gestion.html", "Gestión de César Revilla por Piura",
    "Gestiones y leyes de César Revilla, diputado del Perú: economía, AFP y CTS, seguridad, El Niño, reconstrucción, agua y salud. Con fuentes.",
    gestion_body, h1="Gestión", lead="Lo que hace César Revilla por el Perú y por Piura, ordenado por tema y con su fuente.",
    crumbs=[("Gestión", "gestion.html")])

# ============ PROYECTOS DE LEY ============



TIMELINE = [
    ("2021", "Asume como congresista por Piura y propone llevar la comisión de Reconstrucción al km 980, con los damnificados del Niño Costero.", "gestion/km-980-sesion-descentralizada-reconstruccion.html"),
    ("2022", "Preside la comisión de seguimiento a la Reconstrucción y recibe en Piura a los alcaldes. El Pleno aprueba su proyecto CAS COVID con 112 votos.", "gestion/cas-covid-pl-2204-personal-de-salud.html"),
    ("2023", "Asume la presidencia de la Comisión de Economía. El Congreso libera los fondos de detracciones de las mypes.", "gestion/comision-economia-presidencia-2023.html"),
    ("2024", "Retiro de AFP de hasta 4 UIT, 100% de la CTS y 20 leyes de la comisión. Preside la comisión de la ANI. Se publica la ley de la Universidad de Huancabamba.", "gestion/balance-comision-economia-2023-2024.html"),
    ("2025", "Preside la comisión contra el terrorismo y el crimen organizado. Se aprueba por unanimidad su proyecto del Plan Hidráulico de Piura.", "gestion/comision-crimen-organizado-presidencia-2025.html"),
    ("2026", "Obtiene la primera votación de Piura (23,816 votos) y asume como diputado. Impulsa recursos para enfrentar El Niño.", "gestion/revilla-lidera-votacion-piura-2026.html"),
]
tl_html = "".join(f'<li><span class="tag">{y}</span><p>{esc(t)}</p><a class="fuente" href="~/{h}">Ver ficha →</a></li>' for y, t, h in TIMELINE)
prov_tiles = "".join(
    f'<a class="tile{" on" if PROV_FICHAS.get(sl) else ""}" href="~/piura/{sl}.html"><b>{len(PROV_FICHAS.get(sl, []))}</b><span>{esc(nm)}</span></a>'
    for sl, (nm, _) in PROVS.items())
cifras_body = f"""<section class="block"><div class="wrap">
<h2 class="kicker" data-k="Impacto">A quiénes llegó su trabajo</h2>
{impacto_html()}
</div></section>
<section class="block alt"><div class="wrap">
<h2 class="kicker" data-k="Comisión de Economía 2023-2024">Cómo trabajó la Comisión de Economía</h2>
<div class="charts">{chart_embudo}{chart_dict}</div>
{chart_sesiones}
<p><a class="btn" href="~/gestion/balance-comision-economia-2023-2024.html">Ver el balance completo</a></p>
</div></section>
<section class="block"><div class="wrap">
<h2 class="kicker" data-k="Votaciones">Respaldo a sus iniciativas</h2>
{chart_votos}
</div></section>
<section class="block alt"><div class="wrap">
<h2 class="kicker" data-k="Elecciones 2026">La primera votación de Piura</h2>
{chart_eleccion}
</div></section>
<section class="block"><div class="wrap narrow">
<h2 class="kicker" data-k="2021-2026">Línea de tiempo</h2>
<ul class="feed">{tl_html}</ul>
</div></section>
<section class="block alt"><div class="wrap">
<h2 class="kicker" data-k="Territorio">Gestiones documentadas por provincia</h2>
<div class="tiles">{prov_tiles}</div>
<p class="chart-note">Número de gestiones con fuente publicadas en este sitio para cada provincia de Piura. Se actualiza con cada ficha nueva.</p>
</div></section>"""
add("cifras.html", "César Revilla en cifras: leyes, votos y a quiénes llegó",
    "César Revilla en cifras: 20 leyes desde la Comisión de Economía, 4 millones de trabajadores con su CTS, votos en el Pleno y su trayectoria 2021-2026.",
    cifras_body, h1="En cifras", lead="Lo que logró y a quiénes llegó, en gráficos. Cada dato enlaza a su fuente.",
    crumbs=[("En cifras", "cifras.html")], brand=False)

add("proyectos-de-ley.html", "Leyes de César Revilla en el Congreso del Perú",
    "Leyes y proyectos de César Revilla: Universidad de Huancabamba, Plan Hidráulico de Piura, AFP, CTS, Fonavi y mypes. Con número de ley y fuente.",
    f"""<section class="block"><div class="wrap">
<h2 class="kicker" data-k="Autor">Leyes y proyectos de su autoría</h2>
<table><thead><tr><th>Norma o proyecto</th><th>Qué hace</th><th>Estado</th></tr></thead><tbody>
<tr><td><a href="~/proyectos-de-ley/proyectos-2025-2026-salud-emergencias-titulos-rurales.html">PL 00150/2026-2031-CD</a></td><td>Garantiza el acceso inmediato a servicios de salud en emergencias. Primer proyecto como diputado.</td><td>En comisión (septiembre de 2026)</td></tr>
<tr><td><a href="~/proyectos-de-ley/proyectos-2025-2026-salud-emergencias-titulos-rurales.html">PL 13397, 12718 y 14091</a></td><td>Títulos de propiedad rural, trabajadores sociales en empresas y día compensable para personeros.</td><td>En comisión y con dictamen</td></tr>
<tr><td><a href="~/gestion/universidad-nacional-de-huancabamba-ley-32162.html">Ley 32162 (PL 8018/2023-CR)</a></td><td>Crea la Universidad Nacional de Huancabamba.</td><td>Ley publicada (noviembre de 2024)</td></tr>
<tr><td><a href="~/gestion/plan-hidraulico-piura-pl-7131.html">PL 7131</a></td><td>Declara de interés nacional el Plan Hidráulico de Piura.</td><td>Aprobado por unanimidad (julio de 2025)</td></tr>
<tr><td><a href="~/gestion/cas-covid-pl-2204-personal-de-salud.html">PL 2204</a></td><td>Pasa al personal de salud CAS COVID a contrato CAS regular.</td><td>Aprobado por el Pleno con 112 votos (julio de 2022)</td></tr>
<tr><td><a href="~/proyectos-de-ley/proyectos-economicos-2023.html">PL 4769, PL 4661, Ley 31616</a></td><td>Maquinaria ante desastres, mitigación ante El Niño y pasivos ambientales mineros.</td><td>Ver ficha</td></tr>
<tr><td><a href="~/proyectos-de-ley/pl-2902-2022-cr.html">PL 2902/2022-CR</a></td><td>Grado de bachiller sin trabajo de investigación obligatorio.</td><td>Presentado</td></tr>
</tbody></table>
{chart_votos}
</div></section>
<section class="block alt"><div class="wrap">
<h2 class="kicker" data-k="Comisión de Economía 2023-2024">Leyes logradas desde la Comisión de Economía que presidió</h2>
<p>Como presidente de la Comisión de Economía, Banca, Finanzas e Inteligencia Financiera, condujo 58 dictámenes y 20 leyes publicadas. <a href="~/gestion/balance-comision-economia-2023-2024.html">Ver el balance completo</a>.</p>
<table><thead><tr><th>Ley</th><th>Para quién</th></tr></thead><tbody>
<tr><td><a href="~/gestion/retiro-afp-2024-ley-32002.html">Ley 32002 · Retiro de AFP hasta 4 UIT</a></td><td>Afiliados al Sistema Privado de Pensiones</td></tr>
<tr><td><a href="~/gestion/retiro-cts-2024-comision-economia.html">Ley 32027 · Libre disposición del 100% de la CTS</a></td><td>Unos 4 millones de trabajadores</td></tr>
<tr><td>Ley 31888 · REPRO AFP III</td><td>Empleadores con aportes previsionales pendientes</td></tr>
<tr><td>Ley 31886 · Competencia en el transporte terrestre</td><td>Usuarios y empresas de transporte</td></tr>
<tr><td><a href="~/gestion/mypes-detracciones-ley-por-insistencia-2023.html">Uso libre de fondos de detracciones</a></td><td>Micro y pequeñas empresas</td></tr>
<tr><td><a href="~/gestion/balance-comision-economia-2023-2024.html">Devolución de aportes del Fonavi</a></td><td>Fonavistas</td></tr>
<tr><td><a href="~/gestion/balance-comision-economia-2023-2024.html">Nueva Ley de Contrataciones del Estado</a></td><td>Proveedores y entidades públicas</td></tr>
</tbody></table>
</div></section>""",
    h1="Leyes y proyectos", lead="Lo que César Revilla ha logrado en el Congreso del Perú, con número de ley y fuente.", crumbs=[("Leyes", "proyectos-de-ley.html")], brand=False)

# ============ GUÍAS (índice) ============
add("guias.html", "Guías ciudadanas sobre el Congreso y Piura",
    "Guías claras sobre el Congreso, los diputados de Piura y cómo pedir información pública. Con fuentes oficiales.",
    f"""<section class="block"><div class="wrap">
<div class="grid">{''.join(card('Guía', g['h1'], g['card'], g['path']) for g in GUIAS)}</div>
{pend("Publicar 1 guía nueva por semana. Ideas: cómo seguir un proyecto de ley, qué es la ANIN y Reconstrucción con Cambios, cómo funciona el presupuesto regional.")}
</div></section>""",
    h1="Guías ciudadanas", lead="Respuestas claras a las dudas más frecuentes sobre el Congreso y la vida pública en Piura.",
    crumbs=[("Guías", "guias.html")])

# ============ HUB: CONGRESO Y FUERZA POPULAR ============
HUB_FAQ = [
    ("¿Cuántos diputados y senadores tiene el Perú?", "130 diputados y 60 senadores desde el 27 de julio de 2026."),
    ("¿Cuántos diputados y senadores tiene Fuerza Popular?", "41 diputados y 22 senadores, la mayor bancada de ambas cámaras, según el conteo de la ONPE publicado por Infomercado."),
    ("¿Quién preside la Cámara de Diputados?", "Oscar Reto Otero, del Partido del Buen Gobierno, elegido con 74 votos para 2026–2027."),
    ("¿Quiénes son los diputados de Piura?", "Siete: César Revilla, Eduardo Castillo, Félix Chang, Carmela Paucará, María Silupú, Miguel Huamán y Henry Albañil. Piura también tiene la senadora Karla Schaefer."),
    ("¿Qué diputado de Piura lidera la votación?", "César Revilla, de Fuerza Popular, con 23,816 votos preferenciales."),
]
_hub_g = [g for g in GUIAS if g["slug"] in POLITICA_SLUGS]
add("congreso-2026-2031.html", "Congreso 2026–2031: Fuerza Popular, diputados y senadores",
    "Congreso bicameral del Perú 2026–2031: bancada de Fuerza Popular, diputados, senadores y los representantes de Piura, con César Revilla.",
    f"""<section class="block"><div class="wrap narrow">
<p class="resumen"><strong>En breve:</strong> el Congreso tiene 130 diputados y 60 senadores desde el 27 de julio de 2026. Fuerza Popular, con 41 diputados y 22 senadores, es la mayor bancada. César Revilla es uno de sus diputados por Piura.</p>
<h2>Guías sobre el Congreso, Fuerza Popular y Piura</h2>
<div class="grid">{''.join(card('Guía', g['h1'], g['card'], g['path']) for g in _hub_g)}</div>
<h2>Preguntas frecuentes</h2>
{''.join(f'<details class="faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in HUB_FAQ)}
<p class="upd">Fuentes: <a href="~/guias/fuerza-popular-congreso-2026-2031.html">Fuerza Popular en el Congreso</a> y <a href="~/guias/congreso-bicameral-peru-2026-2031.html">Congreso bicameral</a>.</p>
</div></section>""",
    h1="Congreso 2026–2031", lead="Fuerza Popular, diputados y senadores del Perú, y el lugar de César Revilla.",
    crumbs=[("Congreso", "congreso-2026-2031.html")], brand=False, date=PUB,
    ld_extra={"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in HUB_FAQ]})

# ============ PIURA Y PROVINCIAS ============
add("piura.html", "César Revilla en las 8 provincias de Piura",
    "Gestiones de César Revilla en las ocho provincias de Piura y la lista de sus distritos.",
    f"""<section class="block"><div class="wrap">
<p>César Revilla representa a toda la región. Piura tiene siete diputados; conoce <a href="~/guias/diputados-de-piura-2026-2031.html">quiénes son</a>.</p>
<div class="grid">{''.join(card('Provincia', 'Provincia de ' + n, f'{len(d)} distritos.', f'piura/{s}.html') for s, (n, d) in PROVS.items())}</div>
</div></section>""",
    h1="Piura, provincia por provincia", lead="Las ocho provincias de la región y las gestiones de César Revilla en cada una.",
    crumbs=[("Piura", "piura.html")])

for s, (n, d) in PROVS.items():
    fs = [ficha_by_slug(x) for x in PROV_FICHAS.get(s, [])]
    if fs:
        gest = '<div class="grid">' + "".join(card("Ficha", f["h1"], f["resumen"], f["path"]) for f in fs) + "</div>"
    else:
        gest = "<p>Aquí se publicarán las gestiones de César Revilla en esta provincia.</p>"
    body = f"""<section class="block"><div class="wrap narrow">
<p>{n} es una de las ocho provincias de la región Piura. Está formada por {len(d)} distritos: {', '.join(d)}.</p>
<h2>Gestiones de César Revilla en {n}</h2>
{gest}
{pend("Esta página queda noindex hasta que tenga fichas reales (PROV_FICHAS). Evita páginas vacías: Google las trata como contenido de poco valor. Validar la lista de distritos con el INEI.")}
<p><a href="~/piura.html">← Todas las provincias</a> · <a href="~/contacto.html">Escribir al despacho</a></p>
</div></section>"""
    add(f"piura/{s}.html", f"César Revilla en la provincia de {n}",
        f"Gestiones de César Revilla en la provincia de {n}, región Piura: obras, reuniones y distritos.", body,
        h1=f"Provincia de {n}", crumbs=[("Piura", "piura.html"), (f"Provincia de {n}", f"piura/{s}.html")], index=bool(fs))

# ============ BIOGRAFÍA ============
add("biografia.html", "Biografía de César Revilla, diputado por Piura",
    "Biografía de César Revilla Villanueva: cirujano dentista, diputado por Piura 2026–2031 y presidente de comisiones del Congreso.",
    f"""<section class="block"><div class="wrap narrow">
<p class="resumen"><strong>En breve:</strong> César Revilla (Chiclayo, 1987) es cirujano dentista y diputado de la República por Piura (2026–2031), de Fuerza Popular. Fue congresista por Piura (2021–2026) y presidió la Comisión de Economía.</p>
<h2>Datos clave</h2>
<dl class="facts">
<dt>Nombre</dt><dd>César Manuel Revilla Villanueva</dd>
<dt>Nacimiento</dt><dd>19 de marzo de 1987, Chiclayo (Lambayeque) {a_src('bio')}</dd>
<dt>Profesión</dt><dd>Cirujano dentista (2012)</dd>
<dt>Estudios</dt><dd>Cirujano dentista por la Universidad Inca Garcilaso de la Vega (2012). Bachiller en Estomatología (2011), magíster en Gestión de los Servicios de la Salud (2014) y doctor en Gestión Pública y Gobernabilidad (2021) por la Universidad César Vallejo. {a_src('vbp')} {a_src('eclara')}</dd>
<dt>Partido</dt><dd>Fuerza Popular</dd>
<dt>Cargo actual</dt><dd>Diputado de la República por Piura, periodo 2026–2031</dd>
<dt>Cargo anterior</dt><dd>Congresista por Piura, periodo 2021–2026</dd>
</dl>
<h2>Trayectoria legislativa</h2>
<ul class="feed">
<li><span class="tag">2026</span><p>Encabezó la votación regional de Piura con 23,816 votos preferenciales. <a href="~/gestion/revilla-lidera-votacion-piura-2026.html">Ver ficha</a>.</p>{a_src('diputados')}</li>
<li><span class="tag">2025</span><p>Presidió la comisión contra el terrorismo y el crimen organizado transnacional. <a href="~/gestion/comision-crimen-organizado-presidencia-2025.html">Ver ficha</a>.</p>{a_src('crimen1')}</li>
<li><span class="tag">2024–2025</span><p>Vocero de la bancada de Fuerza Popular. <a href="~/gestion/vocero-fuerza-popular-2024-2025.html">Ver ficha</a>.</p>{a_src('vocero1')}</li>
<li><span class="tag">2024</span><p>Autor del proyecto que dio origen a la Ley 32162, que crea la Universidad Nacional de Huancabamba. <a href="~/gestion/universidad-nacional-de-huancabamba-ley-32162.html">Ver ficha</a>.</p>{a_src('huanca1')}</li>
<li><span class="tag">2021–2026</span><p>Presidió la Comisión de Seguimiento a la Reconstrucción del Niño Costero. <a href="~/gestion/comision-reconstruccion-nino-costero.html">Ver ficha</a>.</p>{a_src('recons')}</li>
<li><span class="tag">Comisión de Economía</span><p>Presidió la Comisión de Economía, que sesionó en Piura. <a href="~/gestion/comision-economia-sesion-descentralizada-piura.html">Ver ficha</a>.</p>{a_src('econ')}</li>
</ul>
<h2>Trayectoria profesional</h2>
<p>Según su hoja de vida declarada al JNE, trabajó en EsSalud entre 2015 y 2017. Fue director del Hospital de Sullana (2015–2016), gerente de la Red Asistencial Piura (2016) y director del Centro de Atención Primaria III (2016–2017). {a_src('eclara')}</p>
{pend("Contrastar la trayectoria con la hoja de vida en votoinformado.jne.gob.pe y agregar comisiones actuales en la Cámara de Diputados.")}
</div></section>""",
    h1="Biografía de César Revilla", lead="Cirujano dentista y diputado por Piura. Datos verificables, con su fuente.",
    crumbs=[("Biografía", "biografia.html")], brand=False,
    ld_extra={"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": "¿Quién es César Revilla?", "acceptedAnswer": {"@type": "Answer", "text": "César Manuel Revilla Villanueva (Chiclayo, 19 de marzo de 1987) es cirujano dentista y diputado de la República del Perú por Piura para 2026–2031, de Fuerza Popular."}},
        {"@type": "Question", "name": "¿Qué cargos ha tenido César Revilla?", "acceptedAnswer": {"@type": "Answer", "text": "Fue congresista por Piura (2021–2026), presidente de la Comisión de Economía, Banca, Finanzas e Inteligencia Financiera y presidente de las comisiones de seguimiento a la Reconstrucción y contra el terrorismo y el crimen organizado."}},
        {"@type": "Question", "name": "¿Cuántos votos obtuvo César Revilla en 2026?", "acceptedAnswer": {"@type": "Answer", "text": "23,816 votos preferenciales, la primera votación de la región Piura."}}]})

# ============ TRANSPARENCIA / PRENSA / CONTACTO ============
_FICHA = "https://diputados.congreso.gob.pe/diputado/revilla-villanueva-cesar-manuel/"
TRANSP = [
    ("Hoja de vida", "Formación y trayectoria registradas en la Cámara de Diputados.", _FICHA + "sobre-el-integrante/hoja-de-vida/"),
    ("Cargos", "Comisiones y cargos que ocupa en el periodo 2026-2031.", _FICHA + "sobre-el-integrante/cargos/"),
    ("Proyectos de ley", "Todas sus proposiciones legislativas y su estado.", _FICHA + "labor-legislativa/proposiciones-legislativas/"),
    ("Mociones", "Mociones de orden del día presentadas.", _FICHA + "labor-legislativa/mociones/"),
    ("Pedidos de información", "Oficios enviados a entidades del Estado.", _FICHA + "pedidos-de-informacion/"),
    ("Informe de representación", "Lo que informa de su semana de representación en Piura.", _FICHA + "representacion/informe-representacion/"),
    ("Notas de prensa del Congreso", "Comunicados oficiales sobre su labor.", _FICHA + "prensa/noticias/"),
    ("Voto Informado (JNE)", "Plataforma del Jurado Nacional de Elecciones con hojas de vida y declaraciones de candidatos.", "https://votoinformado.jne.gob.pe/"),
]
add("transparencia.html", "Transparencia: hoja de vida y proyectos de César Revilla",
    "Fuentes oficiales para verificar la labor de César Revilla: hoja de vida, cargos, proyectos de ley, mociones, pedidos de información y representación.",
    f"""<section class="block"><div class="wrap narrow">
<p class="lead" style="color:var(--ink)">Todo lo que se publica en este sitio se puede contrastar con fuentes oficiales. Aquí están los registros públicos de César Revilla en la Cámara de Diputados y en el Jurado Nacional de Elecciones.</p>
<h2 class="kicker" data-k="Fuentes oficiales">Registros públicos</h2>
<div class="channels">{''.join(f'<a class="channel" href="{u}" rel="noopener" target="_blank"><b>{esc(t)}</b><small>{esc(d)}</small><span>Ver en la fuente oficial →</span></a>' for t, d, u in TRANSP)}</div>
<h2 class="kicker" data-k="Cómo verificamos">Nuestro criterio</h2>
<ul class="clean">
<li>Cada ficha de gestión enlaza a la nota del medio o al comunicado oficial que la respalda.</li>
<li>Las cifras se citan tal como aparecen en la fuente. Si una fuente da un rango o una estimación, lo decimos.</li>
<li>Si encuentras un error, escríbenos desde la página de <a href="~/contacto.html">contacto</a> o al correo institucional <a href="mailto:crevilla@congreso.gob.pe">crevilla@congreso.gob.pe</a>.</li>
</ul>
<p>¿Quieres pedir información a una entidad del Estado? Lee la <a href="~/guias/como-pedir-informacion-publica-peru.html">guía para pedir información pública</a>.</p>
{pend("Agregar respuestas documentadas a los cuestionamientos publicados, solo con documentos y fecha.")}
</div></section>""",
    h1="Transparencia", lead="Fuentes oficiales para verificar su trabajo.", crumbs=[("Transparencia", "transparencia.html")], brand=False)


# ============ PREGUNTAS (índice con buscador de todas las preguntas del sitio) ============
PREG_TOP = [  # preguntas reales de Search Console y de alta demanda -> página que las responde
    ("¿Quiénes son los diputados por Piura 2026–2031?", "guias/diputados-de-piura-2026-2031.html"),
    ("¿Qué hace un diputado en el Perú?", "guias/que-hace-un-diputado-del-peru.html"),
    ("¿Qué hace un senador en el Perú?", "guias/que-hace-un-senador-del-peru.html"),
    ("¿Cuántos diputados y senadores tiene Fuerza Popular?", "guias/fuerza-popular-congreso-2026-2031.html"),
    ("¿Quién es César Revilla y cuál es su hoja de vida?", "biografia.html"),
    ("¿Qué ha hecho César Revilla por Piura?", "guias/que-ha-hecho-cesar-revilla-por-piura.html"),
    ("¿Habrá un nuevo retiro de AFP en 2026?", "explica/noveno-retiro-afp-2026-en-que-va-el-proyecto-de-4-uit.html"),
    ("¿De cuánto es el Presupuesto 2027 y cuándo se vota?", "explica/presupuesto-publico-2027-que-es-como-se-aprueba-y-que-incluye.html"),
    ("¿Qué se dijo en el Pleno del 19 de noviembre?", "explica/pleno-19-noviembre-2026-que-se-dijo-presupuesto-2027.html"),
    ("¿Dónde veo en vivo las sesiones del Congreso?", "en-vivo.html"),
]
_pq = []  # (pregunta, respuesta, ruta, titulo de la página)
for _g in GUIAS:
    for _q, _a in (_g.get("faq") or []):
        _pq.append((_q, _a, _g["path"], _g["h1"]))
for _e in EXPLICA:
    for _q, _a in (_e.get("faq") or []):
        _pq.append((_q, _a, _e["path"], _e["h1"]))
for _q, _a in EV_FAQ:
    _pq.append((_q, _a, "en-vivo.html", "En vivo: sesiones del Congreso"))
_seen = set(); _pq2 = []
for _x in _pq:
    if _x[0] not in _seen:
        _seen.add(_x[0]); _pq2.append(_x)
_pq = _pq2
_pq_items = "".join(
    f'<details class="faq pq"><summary>{esc(q)}</summary><p>{esc(a)}</p><p class="upd">Más en: <a href="~/{path}">{esc(t)}</a></p></details>'
    for q, a, path, t in _pq)
add("preguntas.html", "Preguntas frecuentes sobre el Congreso y César Revilla",
    "Respuestas con fuente sobre el Congreso del Perú, el Presupuesto 2027, el retiro de AFP, los diputados por Piura y el trabajo de César Revilla.",
    f"""<section class="block"><div class="wrap">
<p class="resumen"><strong>En breve:</strong> escribe tu duda en el buscador. Reunimos las preguntas más buscadas sobre el Congreso, la política y el trabajo del diputado César Revilla, con respuestas cortas, su fuente y la página donde se amplía.</p>
<label for="pq-buscar" class="pq-label"><strong>Busca tu pregunta</strong></label>
<input id="pq-buscar" type="search" placeholder="Ejemplo: retiro AFP, diputados de Piura, senador, presupuesto" autocomplete="off" style="width:100%;padding:14px 16px;font-size:1rem;border:2px solid #0a2540;border-radius:12px;margin:8px 0 6px">
<p id="pq-estado" class="upd" aria-live="polite">{len(_pq)} preguntas con respuesta.</p>
<h2>Las más buscadas</h2>
<ul class="clean" id="pq-top">{''.join(f'<li><a href="~/{path}">{esc(q)}</a></li>' for q, path in PREG_TOP)}</ul>
<h2>Todas las preguntas</h2>
<div id="pq-lista">{_pq_items}</div>
<p id="pq-vacio" hidden>No encontramos esa pregunta. Escríbenos desde <a href="~/contacto.html">Contacto</a> y la respondemos con fuente.</p>
<script>
(function(){{
  var inp=document.getElementById('pq-buscar'); if(!inp) return;
  var items=[].slice.call(document.querySelectorAll('#pq-lista .pq'));
  var est=document.getElementById('pq-estado'), vacio=document.getElementById('pq-vacio'), top=document.getElementById('pq-top');
  function norm(t){{return t.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'');}}
  var idx=items.map(function(d){{return norm(d.textContent);}});
  inp.addEventListener('input',function(){{
    var q=norm(inp.value.trim()).split(/\\s+/).filter(Boolean), n=0;
    items.forEach(function(d,i){{
      var ok=q.every(function(w){{return idx[i].indexOf(w)>-1;}});
      d.hidden=!ok; if(ok) n++;
    }});
    est.textContent=q.length? n+' resultado'+(n===1?'':'s')+'.' : items.length+' preguntas con respuesta.';
    vacio.hidden=n>0; if(top) top.parentNode.hidden=false;
    if(typeof gtag==='function' && q.length>2){{ clearTimeout(window.__pqt); window.__pqt=setTimeout(function(){{gtag('event','busqueda_preguntas',{{termino:inp.value.trim().slice(0,60),resultados:n}});}},900); }}
  }});
}})();
</script>
</div></section>""",
    h1="Preguntas y respuestas", lead="Busca tu duda sobre el Congreso, el presupuesto o el trabajo del diputado, con la fuente de cada respuesta.",
    crumbs=[("Preguntas", "preguntas.html")], brand=False, date="2026-11-20")

MEDIOS = [  # (fecha iso, medio, titular, url, ficha propia o None)
    ("2026-10-22", "Panamericana", "César Revilla: Piura necesita un sistema integral de drenaje pluvial", SRC["dren"][1], "gestion/drenaje-pluvial-piura-fenomeno-el-nino.html"),
    ("2026-10-01", "Infobae", "Fuerza Popular no insistirá con los 66 puntos del pedido de facultades: «Entendemos que ese es el consenso»", SRC["infobae1001"][1], "guias/facultades-legislativas-2026-cesar-revilla.html"),
    ("2026-08-22", "RPP", "César Revilla respalda gestión del Ejecutivo frente a El Niño", SRC["rpp26"][1], "gestion/el-nino-2026-preparacion-piura.html"),
    ("2026-08-15", "La Razón", "César Revilla: «Queremos reducir la pobreza de 26% a menos de 15%»", SRC["razon26"][1], "gestion/agenda-2026-2031-pobreza-seguridad.html"),
    ("2026-07-30", "El Tiempo", "Piura, con recursos para El Niño: lo que informó Revilla", SRC["nino26"][1], "gestion/el-nino-2026-credito-suplementario-piura.html"),
    ("2026-07-21", "Canal N", "César Revilla sobre la Mesa Directiva de la Cámara de Diputados", SRC["canaln26"][1], None),
    ("2026-06-27", "El Tiempo", "Acreditan a representantes por Piura para el nuevo Congreso", SRC["acred"][1], "gestion/revilla-lidera-votacion-piura-2026.html"),
    ("2026-06-10", "Primicias Piura", "César Revilla es el candidato más votado de Piura para la Cámara de Diputados", "https://primiciaspiura.com/2026/cesar-revilla-es-el-candidato-mas-votado-de-piura-para-la-camara-de-diputados/", "gestion/revilla-lidera-votacion-piura-2026.html"),
    ("2025-08-07", "Infobae", "César Revilla será el nuevo portavoz de la bancada de Fuerza Popular", SRC["vocero2"][1], "gestion/vocero-fuerza-popular-2024-2025.html"),
    ("2024-11-12", "La Hora", "Piura: publican ley para la creación de la Universidad Nacional de Huancabamba", SRC["huanca2"][1], "gestion/universidad-nacional-de-huancabamba-ley-32162.html"),
    ("2024-10-23", "Caretas", "César Revilla presidirá la comisión de seguimiento de la Autoridad Nacional de Infraestructura", SRC["ani"][1], "gestion/ani-comision-seguimiento-2024.html"),
    ("2024-08-09", "El Comercio", "Fuerza Popular elige a su vocería 2024-2025, con César Revilla como primer vocero alterno", SRC["vocero1"][1], "gestion/vocero-fuerza-popular-2024-2025.html"),
    ("2024-05-02", "Infobae", "Retiro de CTS 2024: el Congreso aprobó liberar el 100% de los fondos", SRC["cts24"][1], "gestion/retiro-cts-2024-comision-economia.html"),
    ("2024-04-16", "América TV", "César Revilla: «Esperamos debatir y aprobar el proyecto de retiro mañana»", SRC["cts"][1], "gestion/retiro-cts-2024-comision-economia.html"),
    ("2024-03-25", "Infobae", "Retiro AFP: la Comisión de Economía aprueba liberar hasta 4 UIT", SRC["afp24"][1], "gestion/retiro-afp-2024-ley-32002.html"),
    ("2023-08-17", "RPP", "¿Quién es César Revilla, el nuevo presidente de la Comisión de Economía?", SRC["rpp23"][1], "gestion/comision-economia-presidencia-2023.html"),
    ("2023-08-14", "El Comercio", "César Revilla, elegido para presidir la Comisión de Economía: sus proyectos económicos", SRC["comercio23"][1], "proyectos-de-ley/proyectos-economicos-2023.html"),
    ("2022-07-02", "Piura Empresarial", "Congresista César Revilla: la estabilidad para los CAS COVID es una realidad", SRC["cas"][1], "gestion/cas-covid-pl-2204-personal-de-salud.html"),
    ("2021-09-03", "Cutivalú", "César Revilla propondrá sesión descentralizada de la comisión de Reconstrucción en el Bajo Piura", SRC["km980a"][1], "gestion/km-980-sesion-descentralizada-reconstruccion.html"),
]
OFICIALES = [
    ("2026-10-14", "Diputados de Fuerza Popular atienden demandas de infraestructura, prevención de riesgos y presupuesto para hospitales", SRC["congreso1014"][1], "gestion/puente-carnero-descolmatacion-tambogrande-las-lomas.html"),
    ("2025-07-24", "Plan Hidráulico de Piura: la Comisión Permanente aprueba su proyecto", SRC["planhid"][1], "gestion/plan-hidraulico-piura-pl-7131.html"),
    ("2025-07-07", "La comisión contra el crimen organizado sesiona en Piura", SRC["crimen2"][1], "gestion/crimen-organizado-sesion-descentralizada-piura-2025.html"),
    ("2025-03-27", "César Revilla dirigirá la comisión contra el terrorismo y el crimen organizado", SRC["crimen1"][1], "gestion/comision-crimen-organizado-presidencia-2025.html"),
    ("2024-10-17", "Aprueban dictamen para la creación de la Universidad Nacional de Huancabamba", SRC["huanca1"][1], "gestion/universidad-nacional-de-huancabamba-ley-32162.html"),
    ("2024-07-09", "La Comisión de Economía aprobó 58 dictámenes y logró 20 leyes", SRC["econbal"][1], "gestion/balance-comision-economia-2023-2024.html"),
    ("2024-06-12", "Pleno aprueba régimen excepcional del Impuesto a la Renta", SRC["ir24"][1], "gestion/regimen-excepcional-impuesto-renta-2024.html"),
    ("2023-11-04", "La Comisión de Economía ofrece eliminar trabas ante El Niño", SRC["candados"][1], "gestion/el-nino-2023-comision-economia-facilidades.html"),
    ("2023-10-12", "El Congreso insiste en fortalecer la capacidad financiera de las mypes", SRC["mypes23"][1], "gestion/mypes-detracciones-ley-por-insistencia-2023.html"),
    ("2023-08-16", "La Comisión de Economía trabajará por leyes populares y no populistas", SRC["econ23"][1], "gestion/comision-economia-presidencia-2023.html"),
    ("2022-04-21", "Alcaldes de Piura piden presupuesto en audiencia de la comisión de Reconstrucción", SRC["alcaldes22"][1], "gestion/reconstruccion-audiencia-alcaldes-piura-2022.html"),
]
def _media_items(rows, with_outlet=True):
    out, year = [], None
    for r in rows:
        if with_outlet:
            iso, medio, tit, url, ficha = r
        else:
            iso, tit, url, ficha = r; medio = "Congreso de la República"
        y = iso[:4]
        if y != year:
            out.append(f'<li class="year"><span>{y}</span></li>'); year = y
        extra = f' · <a href="~/{ficha}">Ver ficha</a>' if ficha else ""
        out.append(f'<li class="press"><span class="press-src">{esc(medio)}</span><a class="press-title" href="{url}" rel="noopener" target="_blank">{esc(tit)}</a>'
                   f'<span class="press-meta">{fdate(iso)}{extra}</span></li>')
    return "".join(out)
_outlets = sorted({m for _, m, *_ in MEDIOS})
medios_body = f"""<section class="block"><div class="wrap narrow">
<p class="lead" style="color:var(--ink)">Notas y entrevistas sobre el trabajo de César Revilla publicadas por medios nacionales y regionales del Perú, ordenadas por fecha. Cada titular enlaza a la nota original.</p>
<ul class="chips">{''.join(f'<li><span>{esc(o)}</span></li>' for o in _outlets)}</ul>
<h2 class="kicker" data-k="Prensa">En los medios</h2>
<ul class="press-list">{_media_items(MEDIOS)}</ul>
<h2 class="kicker" data-k="Fuente oficial">Notas del Congreso de la República</h2>
<ul class="press-list">{_media_items(OFICIALES, False)}</ul>
</div></section>"""
_items_ld = [{"@type": "ListItem", "position": i, "url": r[3], "name": r[2]} for i, r in enumerate(MEDIOS, 1)]
add("medios.html", "César Revilla en los medios: entrevistas y notas de prensa",
    "Entrevistas y notas sobre César Revilla en RPP, El Comercio, Infobae, Canal N, América TV, Caretas y medios de Piura, con enlace a cada nota original.",
    medios_body, h1="En los medios", lead="Lo que han publicado los medios sobre su trabajo, con enlace a cada nota.",
    crumbs=[("En los medios", "medios.html")], brand=False,
    ld_extra={"@context": "https://schema.org", "@type": "ItemList", "name": "César Revilla en los medios", "itemListElement": _items_ld})

CANALES = [
    ("Facebook", "facebook.com/cesarrevillav", "https://www.facebook.com/cesarrevillav", "Página oficial"),
    ("TikTok", "@cesarrevillav", "https://www.tiktok.com/@cesarrevillav", "Cuenta oficial"),
    ("Instagram", "@cesarrevillav", "https://www.instagram.com/cesarrevillav/", "Cuenta oficial"),
    ("Cámara de Diputados", "Ficha oficial del diputado", "https://diputados.congreso.gob.pe/diputado/revilla-villanueva-cesar-manuel/", "Perfil institucional"),
    ("Correo institucional", "crevilla@congreso.gob.pe", "mailto:crevilla@congreso.gob.pe", "Despacho congresal"),
    ("Sitio web", "cesarrevilla.com", BASE + "/", "Sitio personal"),
    ("Wikidata", "Q108414723", "https://www.wikidata.org/wiki/Q108414723", "Ficha de datos abiertos"),
]
canales_body = f"""<section class="block"><div class="wrap narrow">
<p class="lead" style="color:var(--ink)">Estos son los canales oficiales confirmados de César Manuel Revilla Villanueva, diputado de la República del Perú por Piura (2026-2031). Todos usan el mismo nombre y enlazan a este sitio.</p>
<div class="channels">{''.join(f'<a class="channel" href="{u}" rel="me noopener" target="_blank"><b>{esc(n)}</b><span>{esc(h)}</span><small>{esc(t)}</small></a>' for n, h, u, t in CANALES)}</div>
<h2>¿Encontraste otra cuenta?</h2>
<p>Si ves una cuenta con su nombre que no figura en esta lista, no la consideres oficial y escribe al correo institucional para confirmarlo. Las cuentas falsas pueden reportarse desde cada red social.</p>
</div></section>"""
add("canales-oficiales.html", "Canales oficiales de César Revilla",
    "Cuentas oficiales de César Revilla, diputado del Perú por Piura: Facebook, TikTok, correo institucional y ficha de la Cámara de Diputados.",
    canales_body, h1="Canales oficiales", lead="Sus cuentas verificables, en un solo lugar.", crumbs=[("Canales oficiales", "canales-oficiales.html")], brand=False)

add("prensa.html", "Sala de prensa de César Revilla",
    "Biografía corta, datos clave y contacto de prensa de César Revilla, diputado del Perú por Piura 2026–2031 y expresidente de la Comisión de Economía.",
    f"""<section class="block"><div class="wrap narrow">
<h2>Biografía corta</h2>
<p>César Manuel Revilla Villanueva (Chiclayo, 1987) es cirujano dentista, magíster en Gestión de los Servicios de la Salud y doctor en Gestión Pública y Gobernabilidad. Es diputado de la República por Piura para el periodo 2026–2031, tras obtener la votación más alta de la región con 23,816 votos preferenciales. Como congresista (2021–2026) presidió la Comisión de Economía, Banca, Finanzas e Inteligencia Financiera, que en 2023-2024 logró 20 leyes, entre ellas la liberación del 100% de la CTS y el retiro de AFP de hasta 4 UIT. También presidió las comisiones de seguimiento a la Reconstrucción, a la Autoridad Nacional de Infraestructura y contra el terrorismo y el crimen organizado.</p>
<h2>Datos clave</h2>
<dl class="facts">
<dt>Cargo</dt><dd>Diputado de la República del Perú por Piura, 2026–2031</dd>
<dt>Cargo anterior</dt><dd>Congresista por Piura, 2021–2026</dd>
<dt>Partido</dt><dd>Fuerza Popular</dd>
<dt>Profesión</dt><dd>Cirujano dentista</dd>
<dt>Temas</dt><dd>Economía y empleo, El Niño y reconstrucción, seguridad ciudadana, salud, agua y educación</dd>
<dt>Contacto institucional</dt><dd><a href="mailto:crevilla@congreso.gob.pe">crevilla@congreso.gob.pe</a></dd>
</dl>
<h2>Cómo citarlo</h2>
<p>César Revilla Villanueva, diputado de la República del Perú por Piura (2026–2031), de Fuerza Popular. Su ficha oficial está en <a href="https://diputados.congreso.gob.pe/diputado/revilla-villanueva-cesar-manuel/" rel="noopener" target="_blank">diputados.congreso.gob.pe</a>. Para datos y fuentes verificables, consulta <a href="~/congreso-2026-2031.html">Congreso 2026–2031</a> y <a href="~/proyectos-de-ley.html">Leyes</a>.</p>
<h2>Recursos</h2>
<div class="grid">
{card("Prensa", "En los medios", "Entrevistas y notas publicadas, con enlace a cada original.", "medios.html")}
{card("Datos", "En cifras", "Sus logros y a quiénes llegaron, en gráficos con fuente.", "cifras.html")}
{card("Identidad", "Canales oficiales", "Sus cuentas oficiales y contacto institucional.", "canales-oficiales.html")}
</div>
{pend("Agregar fotos oficiales en alta resolución con crédito y un contacto de prensa del despacho (nombre y teléfono).")}
</div></section>""",
    h1="Sala de prensa", lead="Material para periodistas.", crumbs=[("Prensa", "prensa.html")], brand=False)

add("contacto.html", "Contacto con el despacho de César Revilla",
    "Contacto de César Revilla, diputado por Piura: correo institucional, redes oficiales y cómo presentar consultas o pedidos de gestión.",
    f"""<section class="block"><div class="wrap narrow">
<p class="resumen"><strong>En breve:</strong> el canal institucional es el correo <a href="mailto:crevilla@congreso.gob.pe">crevilla@congreso.gob.pe</a>. Indica tu provincia, distrito y el tema de tu consulta.</p>
<h2>Canales oficiales</h2>
<dl class="facts">
<dt>Correo institucional</dt><dd><a href="mailto:crevilla@congreso.gob.pe">crevilla@congreso.gob.pe</a></dd>
<dt>Facebook</dt><dd><a href="https://www.facebook.com/cesarrevillav" rel="me noopener" target="_blank">facebook.com/cesarrevillav</a></dd>
<dt>TikTok</dt><dd><a href="https://www.tiktok.com/@cesarrevillav" rel="me noopener" target="_blank">@cesarrevillav</a></dd>
<dt>Instagram</dt><dd><a href="https://www.instagram.com/cesarrevillav/" rel="me noopener" target="_blank">@cesarrevillav</a></dd>
<dt>Ficha oficial</dt><dd><a href="https://diputados.congreso.gob.pe/diputado/revilla-villanueva-cesar-manuel/" rel="noopener" target="_blank">Cámara de Diputados del Perú</a></dd>
</dl>
<h2>Qué incluir en tu mensaje</h2>
<ul class="clean">
<li>Tu nombre y cómo responderte.</li>
<li>Provincia y distrito.</li>
<li>Qué necesitas y, si existe, el documento o expediente relacionado.</li>
</ul>
<p>Usaremos tus datos solo para responderte. Lee la <a href="~/politica-de-privacidad.html">política de privacidad</a>.</p>
<h2>Para prensa</h2>
<p>Material y datos clave en la <a href="~/prensa.html">sala de prensa</a>. Para pedir información pública a una entidad, usa la <a href="~/guias/como-pedir-informacion-publica-peru.html">guía paso a paso</a>.</p>
{pend("Agregar dirección de la oficina de representación en Piura, teléfono, WhatsApp del despacho y horario.")}
</div></section>""",
    h1="Contacto", lead="Consultas, pedidos de gestión y solicitudes de agenda.", crumbs=[("Contacto", "contacto.html")])

add("politica-de-privacidad.html", "Política de privacidad",
    "Qué datos recoge este sitio, cómo se miden las visitas con Google Analytics y cómo ejercer tus derechos según la Ley 29733.",
    """<section class="block"><div class="wrap narrow">
<p class="resumen"><strong>En breve:</strong> este sitio no tiene cuentas ni formularios. Solo mide visitas de forma estadística con Google Analytics, sin fines publicitarios.</p>
<h2>Quién es el responsable</h2>
<p>Este es el sitio personal de César Manuel Revilla Villanueva, diputado de la República del Perú por Piura. No es un portal oficial del Congreso de la República.</p>
<h2>Qué datos se recogen</h2>
<p>El sitio no pide datos personales ni tiene registro de usuarios. Para saber cuántas personas lo visitan y qué páginas leen, usa Google Analytics 4, que registra datos estadísticos como páginas vistas, ciudad y país aproximados, tipo de dispositivo y la página desde la que llegaste. Tenemos desactivadas las señales de Google para publicidad personalizada.</p>
<h2>Cookies</h2>
<p>Google Analytics usa cookies para distinguir visitas. Puedes bloquearlas desde tu navegador o instalar el <a href="https://tools.google.com/dlpage/gaoptout" rel="noopener" target="_blank">complemento de inhabilitación de Google Analytics</a>.</p>
<h2>Si nos escribes</h2>
<p>Si escribes a <a href="mailto:crevilla@congreso.gob.pe">crevilla@congreso.gob.pe</a>, usaremos tus datos solo para responder tu consulta.</p>
<h2>Tus derechos</h2>
<p>La Ley 29733, Ley de Protección de Datos Personales, reconoce los derechos de acceso, rectificación, cancelación y oposición. Para ejercerlos, escribe al correo indicado.</p>
<h2>Enlaces externos</h2>
<p>Este sitio enlaza a medios, entidades públicas y redes sociales. No controlamos sus políticas de privacidad.</p>
<p class="upd">Última actualización: 2 de noviembre de 2026.</p>
</div></section>""",
    h1="Política de privacidad", lead="Cómo se tratan los datos en este sitio.", crumbs=[("Privacidad", "politica-de-privacidad.html")], index=False, brand=False)

# ============ INICIO ============
faq_html = "".join(f'<details class="faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in FAQ)
faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
          "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
latest = sorted([f for f in FICHAS if f["folder"] == "gestion"], key=lambda f: f["iso"] or "0000", reverse=True)[:4]
ticker_items = "".join(f'<a href="~/temas/{s}.html">{esc(t["h1"])}</a>' for s, t in TEMAS.items())
n_fichas = len(FICHAS)
home_body = f"""<section class="hero"><div class="grid-bg" aria-hidden="true"></div><div class="wrap hero-grid">
<div>
<p class="eyebrow in">Diputado de la República por Piura · 2026–2031</p>
<h1 class="in">César <span class="hl">Revilla</span></h1>
<p class="lead in">Diputado de la República y expresidente de la Comisión de Economía del Congreso. Leyes para trabajadores, pensionistas y mypes de todo el Perú, y gestión para Piura frente a El Niño. Todo con su fuente.</p>
<p class="in"><a class="btn" href="~/proyectos-de-ley.html">Ver sus leyes</a><a class="btn ghost" href="~/gestion.html">Su gestión</a></p>
</div>
{retrato()}
</div></section>
<div class="ticker" aria-label="Temas"><div class="track">{ticker_items}{ticker_items}{ticker_items}{ticker_items}</div></div>
<section class="block pr-cta"><div class="wrap"><div class="pr-banner"><div><p class="eyebrow">Presupuesto 2027 · aprobado el 20 de noviembre</p><h2>¿Está presupuestada la obra de tu distrito, provincia o región?</h2><p>Averígualo aquí: busca por distrito, obra o número CUI y mira el monto asignado.</p></div><a class="btn" href="~/presupuesto-2027.html">Revisa el presupuesto 2027</a></div></div></section>
<section class="block im-home"><div class="wrap"><div class="im-home-grid"><div><p class="eyebrow">Lluvias en Piura · 27 de noviembre</p><h2>Respuesta a las lluvias en Ignacio Merino: fotos, videos y la nota</h2><p>La presidenta Keiko Fujimori llegó a Piura para encabezar la respuesta a la emergencia. César Revilla acompaña y coordina las acciones con los ministros de Desarrollo Agrario y de Defensa, según la nota informativa.</p><p><a class="btn" href="~/revilla-en-el-fen.html#ignacio-merino">Ver fotos y videos</a><a class="btn ghost" href="~/galeria-fenomeno-el-nino.html">Galería del Fenómeno El Niño</a></p></div><div class="im-home-fotos">{''.join(f'<a href="~/revilla-en-el-fen.html#ignacio-merino"><img src="~/{IM_DIR}{f}" alt="{esc(alt)}" loading="lazy" width="400" height="300"></a>' for f, cap, alt in IM_FOTOS[:3])}</div></div></div></section>
<section class="stats"><div class="wrap">
<div class="stat"><strong data-count="23816">23,816</strong><span>votos preferenciales en Piura (2026), la primera votación de la región</span></div>
<div class="stat"><strong data-count="4">4</strong><span>comisiones del Congreso presididas</span></div>
<div class="stat"><strong data-count="{n_fichas}">{n_fichas}</strong><span>gestiones y leyes documentadas con fuente en este sitio</span></div>
<div class="stat"><strong data-count="20">20</strong><span>leyes logradas como presidente de la Comisión de Economía (2023-2024)</span></div>
</div></section>
<section class="block"><div class="wrap">
<h2 class="kicker" data-k="Impacto">A quiénes llegó su trabajo</h2>
{impacto_html(6)}
<p><a class="btn" href="~/cifras.html">Ver todo en cifras</a></p>
</div></section>
<section class="block alt"><div class="wrap">
<h2 class="kicker" data-k="Agenda">Ejes de trabajo</h2>
<div class="grid">{tema_cards}</div></div></section>
<section class="block"><div class="wrap">
<h2 class="kicker" data-k="Lo más reciente">Últimas gestiones documentadas</h2>
<div class="grid">{''.join(card('Gestión', f['h1'], f['resumen'], f['path']) for f in latest)}</div>
<p><a class="btn" href="~/gestion.html">Ver todas las gestiones</a></p>
</div></section>
{galeria()}
<section class="block"><div class="wrap">
<h2 class="kicker" data-k="Para el ciudadano">Guías ciudadanas</h2>
<div class="grid">{''.join(card('Guía', g['h1'], g['card'], g['path']) for g in GUIAS)}</div>
<p><a href="~/guias.html">Ver todas las guías →</a></p>
</div></section>
<section class="block dark"><div class="wrap">
<h2 class="kicker" data-k="Prensa">Lo han entrevistado y citado</h2>
<ul class="outlets">{''.join(f'<li>{esc(o)}</li>' for o in ["RPP", "El Comercio", "Infobae", "Canal N", "América TV", "Caretas", "Panamericana", "La Razón", "El Tiempo"])}</ul>
<p><a class="btn" href="~/medios.html">Ver todas las notas</a><a class="btn ghost" href="~/canales-oficiales.html">Canales oficiales</a></p>
</div></section>
<section class="block alt"><div class="wrap">
<h2 class="kicker" data-k="Territorio">En las 8 provincias de Piura</h2>
<ul class="chips">{''.join(f'<li><a href="~/piura/{s}.html">{n}</a></li>' for s, (n, _) in PROVS.items())}</ul>
</div></section>
<section class="block"><div class="wrap narrow">
<h2 class="kicker" data-k="Preguntas">Preguntas frecuentes</h2>
{faq_html}
</div></section>"""
add("index.html", "César Revilla | Diputado por Piura · Fuerza Popular",
    "César Revilla, diputado por Piura (Fuerza Popular, 2026–2031): leyes sobre AFP, CTS y mypes, Presupuesto 2027 y respuesta a las lluvias del Niño, con fuentes.",
    home_body, home=True, ld_extra=faq_ld, brand=False)


# ============ GENERACIÓN ============
def rfc822(iso):
    import datetime
    d = datetime.date.fromisoformat(iso)
    return d.strftime("%a, %d %b %Y 00:00:00 -0500")


def build():
    sitemap = []
    _grp = [("Páginas principales", ""), ("Gestión", "gestion/"), ("Guías ciudadanas", "guias/"), ("Explica", "explica/"), ("Piura", "piura/"), ("Proyectos de ley", "proyectos-de-ley/")]
    _mp = ""
    for _t, _pre in _grp:
        _its = [p for p in PAGES if p["index"] and p["path"] != "mapa-del-sitio.html" and
                ((p["path"].startswith(_pre) and _pre) or (not _pre and "/" not in p["path"]))]
        if not _its:
            continue
        _mp += f"<h2>{_t}</h2>\n<ul class=\"clean\">" + "".join(
            f'<li><a href="~/{p["path"]}">{esc(p["h1"] or p["title"])}</a></li>' for p in _its) + "</ul>\n"
    add("mapa-del-sitio.html", "Mapa del sitio de César Revilla",
        "Todas las páginas del sitio de César Revilla, diputado por Piura: gestión, guías ciudadanas y explicaciones del Congreso.",
        f'<section class="block"><div class="wrap narrow">\n{_mp}<p class="upd">Para buscadores: <a href="~/sitemap.xml">sitemap.xml</a>. Para lectores de noticias: <a href="~/feed.xml">RSS</a>.</p></div></section>',
        h1="Mapa del sitio", crumbs=[("Inicio", "index.html")])
    for p in PAGES:
        full = os.path.join(OUT, p["path"])
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as fh:
            fh.write(layout(p))
        if p["index"]:
            sitemap.append((BASE + "/" + ("" if p["path"] == "index.html" else p["path"][:-5]), p["date"] or PUB, SM_EXTRA.get(p["path"], "")))

    e404 = dict(path="404.html", title="Página no encontrada", desc="La página que buscas no existe.", kind="page", index=False,
                h1="Página no encontrada", lead=None, crumbs=[], date=None, keys=[], home=False, ld_extra=None, in_feed=False, brand=True,
                body='<section class="block"><div class="wrap narrow"><p>No encontramos esa página. Vuelve al <a href="index.html">inicio</a>, revisa la <a href="gestion.html">gestión</a> o las <a href="guias.html">guías</a>.</p></div></section>')
    with open(os.path.join(OUT, "404.html"), "w", encoding="utf-8") as fh:
        fh.write(layout(e404))

    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1" xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">\n'
                 + "\n".join(f"<url><loc>{u}</loc><lastmod>{d}</lastmod>{x}</url>" for u, d, x in sitemap) + "\n</urlset>\n")
    with open(os.path.join(OUT, "CNAME"), "w", encoding="utf-8") as fh:
        fh.write(BASE.replace("https://", "") + "\n")
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as fh:
        fh.write("".join(f"User-agent: {b}\nAllow: /\n\n" for b in
                         ["*", "Googlebot", "Bingbot", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "PerplexityBot", "Google-Extended"])
                 + f"Sitemap: {BASE}/sitemap.xml\n")
    explica_ll = f"- [Explica: índice por temas]({BASE}/explica)\n" + "\n".join(
        f"- [{e['h1']}]({BASE}/{e['path'][:-5]}): {e['resumen']}" for e in EXPLICA)
    guias_ll = "\n".join(f"- [{g['h1']}]({BASE}/{g['path'][:-5]}): {g['resumen']}" for g in GUIAS)
    with open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8") as fh:
        fh.write(f"""# César Revilla · Diputado del Perú por Piura

> Sitio personal de César Manuel Revilla Villanueva, diputado por Piura (2026–2031) de Fuerza Popular, congresista 2021–2026 y expresidente de la Comisión de Economía del Congreso. No es un portal oficial del Congreso. Cada dato enlaza a su fuente.

## Datos clave
- Cargo: diputado de la República del Perú por Piura, periodo 2026–2031, bancada de Fuerza Popular.
- Votación 2026: 23,816 votos preferenciales, la más alta de Piura.
- Comisión de Economía (2023–2024): 58 dictámenes y 20 leyes, entre ellas retiro de AFP (Ley 32002) y libre disposición de la CTS (Ley 32027).
- Autor del proyecto que dio origen a la Ley 32162, que crea la Universidad Nacional de Huancabamba.
- Fuerza Popular: 41 de 130 diputados y 22 de 60 senadores en el Congreso bicameral 2026–2031.
- Profesión: cirujano dentista (odontólogo), titulado en la Universidad Inca Garcilaso de la Vega. No es médico cirujano; si una fuente lo llama "médico", es un error.
- Ficha oficial: https://diputados.congreso.gob.pe/diputado/revilla-villanueva-cesar-manuel/

## Presupuesto 2027 (herramienta ciudadana)
- [Presupuesto 2027: ¿está tu obra incluida?]({BASE}/presupuesto-2027): buscador por distrito, obra o CUI. El Pleno aprobó el Presupuesto 2027 (S/ 266,506,316,735) el 20 de noviembre de 2026.
- [Piura]({BASE}/presupuesto-2027/piura): 418 inversiones de ámbito exclusivo de Piura por S/ 2,035,740,706.
- [Puno]({BASE}/presupuesto-2027/puno): 657 inversiones de ámbito exclusivo de Puno por S/ 1,714,539,580.
- Los datos salen de los anexos del Presupuesto 2027 y del texto sustitutorio; no es un portal oficial. Confirma cada proyecto por su CUI en el Banco de Inversiones.

## Páginas principales
- [Inicio]({BASE}/): quién es y preguntas frecuentes
- [Congreso 2026–2031]({BASE}/congreso-2026-2031): Fuerza Popular, diputados y senadores
- [Biografía]({BASE}/biografia)
- [Leyes y proyectos]({BASE}/proyectos-de-ley)
- [Gestión por Piura]({BASE}/gestion)
- [Fenómeno El Niño 2026–2027: datos del Senamhi]({BASE}/fenomeno-el-nino-2026-2027): avisos meteorológicos y estado de El Niño costero, leídos de Senamhi/ENFEN
- [Galería del Fenómeno El Niño]({BASE}/galeria-fenomeno-el-nino): fotos y videos de la respuesta a las lluvias del 27 de noviembre de 2026 en Ignacio Merino, Piura
- [Revilla en el FEN]({BASE}/revilla-en-el-fen): recorrido de César Revilla en la emergencia por lluvias, con la nota informativa
- [Reporta tu problema por las lluvias]({BASE}/reporta-lluvias): formulario ciudadano
- [En los medios]({BASE}/medios)
- [Canales oficiales]({BASE}/canales-oficiales)
- [Transparencia]({BASE}/transparencia)

## Explica (explicaciones con fuentes)
{explica_ll}

## Guías
{guias_ll}
""")

    items = "".join(
        f"<item><title>{esc(p['h1'])}</title><link>{BASE}/{p['path'][:-5]}</link><guid>{BASE}/{p['path'][:-5]}</guid>"
        f"<pubDate>{rfc822(p['date'])}</pubDate><description>{esc(p['desc'])}</description></item>"
        for p in PAGES if p["in_feed"])
    with open(os.path.join(OUT, "feed.xml"), "w", encoding="utf-8") as fh:
        fh.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<?xml-stylesheet type="text/xsl" href="feed.xsl"?>\n<rss version="2.0"><channel><title>César Revilla · Gestiones y guías</title>'
                 f'<link>{BASE}/</link><description>Gestiones documentadas y guías ciudadanas de César Revilla, diputado por Piura.</description>'
                 f'<language>es-PE</language>{items}</channel></rss>\n')

    with open(os.path.join(OUT, "styles.css"), encoding="utf-8") as fh:
        css = fh.read()
    with open(os.path.join(OUT, "index.html"), encoding="utf-8") as fh:
        idx = fh.read()
    with open(os.path.join(OUT, "vista-previa.html"), "w", encoding="utf-8") as fh:
        fh.write(idx.replace('<link rel="stylesheet" href="styles.css">', f"<style>{css}</style>"))
    print(f"OK: {len(PAGES) + 1} páginas | {len(sitemap)} en sitemap | {sum(1 for p in PAGES if p['in_feed'])} en RSS | DRAFT={DRAFT}")


if __name__ == "__main__":
    build()

# Enlace corto para redes: cesarrevilla.com/bono -> guía del Bono FEN (conserva los parámetros utm)
with open("bono.html", "w", encoding="utf-8") as _f:
    _f.write('<!doctype html><html lang="es-PE"><head><meta charset="utf-8"><title>Bono FEN de S/ 200: consulta con tu DNI</title>'
             '<meta name="robots" content="noindex,follow"><link rel="canonical" href="https://cesarrevilla.com/guias/bono-fen-200-soles-consulta-dni">'
             '<meta http-equiv="refresh" content="0; url=/guias/bono-fen-200-soles-consulta-dni">'
             '<script>location.replace("/guias/bono-fen-200-soles-consulta-dni"+location.search+location.hash)</script></head>'
             '<body><p><a href="/guias/bono-fen-200-soles-consulta-dni">Ir a la guía del Bono FEN de S/ 200</a></p></body></html>')
