# Río Cautín: su desarrollo natural y cómo evitar su impacto ecológico

**Formato:** reel vertical 9:16, 1080 × 1920, 30 fps · **Duración:** 71 s
**Tono visual:** semi atardecer (luz dorada cálida, sombras levemente frías, viñeta, grano fino)
**Música:** ambiental electrónica original con sonidos de naturaleza (río, viento, aves), 84 BPM, normalizada a −14 LUFS

---

## Estructura y libreto

| Tiempo | Plano (clip) | Texto en pantalla | Esquema | Narración sugerida (opcional, voz en off) |
|---|---|---|---|---|
| 0:00–0:07 | Río con álamos y nubes (VID_150207) | **Río CAUTÍN**. Su desarrollo natural y cómo evitar su impacto ecológico · La Araucanía, Chile | — | «Este es el Cautín, el río que da vida a La Araucanía.» |
| 0:07–0:15 | Mismo plano, continúa | **01 · Nacimiento.** Nace en la cordillera de Las Raíces, a unos 1.850 m s.n.m., en la falda del volcán Lonquimay | Perfil longitudinal: Lonquimay → Curacautín → Lautaro → Temuco → Nueva Imperial → río Imperial → Pacífico | «Nace a casi dos mil metros, junto al volcán Lonquimay, y baja hacia el valle y la costa.» |
| 0:15–0:28 | Orilla con sendero (VID_150242) | **02 · Recorrido.** ~174 km · cuenca ~3.100 km² · caudal medio ~214 m³/s · régimen pluvio-nival | Fichas de datos y línea de recorrido. Se une al Cholchol y forma el río Imperial (cuenca ~12.700 km²) | «Recorre unos 174 kilómetros. Se alimenta de lluvias y deshielos, y al unirse al Cholchol forma el río Imperial.» |
| 0:28–0:39 | Barras de grava (VID_150257, VID_150306) | **03 · Desarrollo natural.** El río transporta grava y sedimentos y forma barras e islas que cambian con cada crecida | Corte transversal: bosque ribereño, llanura de inundación, cauce activo, barra de grava, nivel de crecida | «Su cauce está vivo: mueve grava, forma barras e islas y se rehace con cada crecida.» |
| 0:39–0:52 | Aves acuáticas sobre el río (VID_150226) | **04 · Vida en el río.** Agua limpia, oxigenada y un caudal continuo sostienen a toda la comunidad | Cadena: bosque ribereño → insectos acuáticos → peces nativos → aves acuáticas | «De esa dinámica dependen insectos, peces nativos y aves como yecos y garzas.» |
| 0:52–0:59 | Sauces agitados por el viento (VID_150329) | **05 · Amenazas.** Extracción de áridos sin control · descargas y basura · especies exóticas invasoras · tala y relleno de riberas | Lista de riesgos con íconos | «Pero la extracción de áridos sin control, la basura y la pérdida de ribera lo ponen en riesgo.» |
| 0:59–1:06 | Pastizal ribereño y río (VID_150341) | **06 · Cómo evitar el impacto.** Respeta la franja ribereña · llévate tu basura · denuncia ante la SMA · reforesta con nativas (canelo, maqui, temu, pitra) | Lista de acciones con checks | «Protegerlo está en nuestras manos: respeta la ribera, no dejes basura, denuncia y reforesta con nativas.» |
| 1:06–1:11 | Mismo plano, cierre | **Cuidar el Cautín es cuidar nuestra agua.** Fuentes y hashtags | — | «Cuidar el Cautín es cuidar nuestra agua.» |

Hashtags: `#RíoCautín #LaAraucanía #CuidemosElAgua`

---

## Fuentes

1. Ministerio del Medio Ambiente (2017). *Cuenca del río Imperial* (ficha de cuenca). https://mma.gob.cl/wp-content/uploads/2017/12/Imperial.pdf
2. Dirección General de Aguas, MOP (2021). *Plan Estratégico de Gestión Hídrica en la Cuenca del Río Imperial*. Repositorio DIRPLAN-MOP.
3. Superintendencia del Medio Ambiente, SNIFA. Expedientes de fiscalización a extracción de áridos en el río Cautín, sector Trañi Trañi, Temuco. https://snifa.sma.gob.cl
4. Servicio de Evaluación Ambiental (SEA). Evaluaciones de proyectos de extracción de áridos en el río Cautín. https://www.sea.gob.cl
5. EcuRed. «Río Cautín». https://www.ecured.cu/Río_Cautín
6. Wikipedia. «Cautín River» (caudal medio en la estación Cautín en Almagro, dato DGA). https://en.wikipedia.org/wiki/Caut%C3%ADn_River
7. Meteored (2025). «Siguiendo el curso del río Cautín». https://www.meteored.cl/noticias/actualidad/siguiendo-el-curso-del-rio-cautin-una-ruta-entre-bosques-volcanes-y-culturas-ancestrales-en-la-araucania.html

> Nota: longitud, superficie de cuenca y caudal varían según la fuente y el punto de medición, por eso se presentan como valores aproximados (~). Los esquemas son ilustrativos y no están a escala.

---

## Tratamiento técnico

- **Reencuadre 9:16:** recorte vertical de los clips 16:9 con un paneo lento (efecto Ken Burns), escalado Lanczos a 1080 × 1920.
- **Cámara lenta:** ×1,57 (×2 en el plano final) para dar un ritmo contemplativo. Los clips grabados a 55–60 fps se reproducen a 30 fps.
- **Gradación de color (filtros):** contraste suave, saturación +18 %, balance teal & orange (sombras frías, altas luces cálidas), curvas RGB, máscara de nitidez, viñeta, capa de luz dorada desde arriba a la derecha (atardecer) y grano de película animado.
- **Transiciones:** fundidos cruzados de 0,6 s y fundido desde y hacia negro.
- **Rótulos:** tipografías Poppins y DM Serif Display (Google Fonts, licencia OFL), entradas con fundido y desplazamiento suave, paneles semitransparentes y zonas seguras para la interfaz de Reels/TikTok.
- **Audio:** composición original por síntesis (Am9 – Fmaj7 – Cmaj7 – G6): pad, arpegio con delay estéreo, sub-bajo, pulso suave, río, viento y aves sintetizados, reverb por convolución. Libre de derechos.

## Cómo regenerarlo

```bash
scripts/render.sh <carpeta_clips> <carpeta_fuentes_ttf> <carpeta_trabajo> reel_rio_cautin_9x16_1080.mp4
```
Requiere ffmpeg, Python 3, Pillow, NumPy y SciPy.
