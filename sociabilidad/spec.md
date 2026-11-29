# Especificación funcional — App de sociabilidad (nombre provisional)

> **Estado:** borrador v0.1 · 29-11-2026
> **Origen:** derivada de `docs/informe-investigacion.md` (investigación funcional de apps del sector).
> **Método:** sala limpia. Este documento describe *qué* hace el producto en términos neutrales. No contiene ni debe contener código, pantallas, textos, íconos ni marcas de apps de terceros. La implementación se escribe solo a partir de esta especificación (ver `docs/registro-sala-limpia.md`).

---

## 1. Propósito

Una app para **conocer gente y hacer amistades a través de comunidades por interés, eventos y encuentros grupales presenciales en espacios públicos**, pensada primero para Nueva Imperial y comunas vecinas de La Araucanía.

El producto no vende "ver más perfiles": organiza el encuentro. La tecnología se ocupa de la logística (armar grupos, proponer actividades, coordinar); el vínculo se forma en persona, con apoyo de facilitadores humanos.

### 1.1 Problema

- Alta soledad declarada en Chile (21,9 % general; 28,5 % en menores de 29; 49,2 % de soledad no deseada en personas mayores).
- En la RM, el 55 % de quienes usan apps de citas las usa para conocer amigos; las apps existentes no están hechas para eso.
- Las apps del sector son mayoritariamente inaccesibles para personas con discapacidad y exponen la ubicación de sus usuarios.
- Una comuna pequeña no tiene densidad para modelos de grilla por proximidad ni de swipe.

### 1.2 Propuesta de valor

1. Encuentros grupales pequeños (4–6 personas) en lugares institucionales (biblioteca, centros comunitarios, clubes).
2. Accesibilidad real: lector de pantalla, texto escalable, alternativa a todo gesto, versión web.
3. Privacidad y cumplimiento de la Ley 21.719 como sello de confianza.
4. Sin mensajes privados con desconocidos: el chat 1 a 1 solo se abre por elección mutua después de conocerse.

### 1.3 Métrica principal

**Asistencia repetida:** proporción de personas que asisten a un segundo encuentro dentro de 30 días tras el primero. Métricas secundarias: asistencia vs. RSVP, elecciones mutuas de "volver a vernos", reportes por cada 100 asistentes.

---

## 2. Alcance

### 2.1 Dentro del MVP

Las ocho piezas de la sección 5, en ese orden.

### 2.2 Fuera del MVP (explícito)

| Excluido | Motivo |
|---|---|
| Swipe o tarjetas deslizables como mecánica | Accesibilidad; no aporta al encuentro grupal |
| Grilla o lista de personas ordenada por cercanía | Riesgo de triangulación de ubicación |
| Emparejamiento con IA / embeddings | Se deja el modelo de datos preparado, no se implementa |
| Asistentes que escriben o dan "me gusta" por el usuario | Resta autenticidad |
| Video en vivo | Costo y moderación |
| Pagos y suscripciones | El piloto se financia como servicio público |
| Cifrado de extremo a extremo | Choca con la moderación por reportes (decisión pendiente, sección 12) |
| Menores de 18 años | Evita el régimen especial de datos de niños y adolescentes |
| Orientación sexual, identidad de género, datos de salud | No se necesitan para sociabilidad general |
| Verificación biométrica (selfie / prueba de vida) | En el piloto la verificación es presencial |
| SDK de publicidad o analítica de terceros | Privacidad (no negociable) |

---

## 3. Usuarios y roles

| Rol | Descripción | Permisos clave |
|---|---|---|
| **Persona usuaria** | Adulta (18+), residente o vinculada a la zona | Perfil, unirse a comunidades, RSVP, encuentros, chat, reportar/bloquear |
| **Persona verificada** | Usuaria cuya identidad y edad fue comprobada en persona por un facilitador | Además: participar en encuentros grupales |
| **Facilitador/a** | Persona identificada de una institución ancla | Verificar en persona, crear eventos y encuentros en su sede, registrar asistencia, modo asistido |
| **Moderador/a** | Equipo del proyecto | Cola de moderación, ocultar contenido, suspender cuentas |
| **Administración** | Responsable del tratamiento | Gestión de instituciones, sedes, roles; atención de derechos ARCO+ |
| **Institución ancla** (entidad, no cuenta) | Biblioteca, centro comunitario, club | Agrupa sedes y facilitadores |

### 3.1 Perfiles de referencia (personas)

- Joven de 22 años recién llegado a la comuna, solo internet móvil.
- Mujer de 35 que desconfía de las apps de citas y quiere conocer amigas.
- Persona mayor de 70 que usa los computadores de la biblioteca con ayuda (modo asistido).
- Persona ciega usuaria de TalkBack en un Android de gama baja.

Cada flujo del MVP debe poder completarlo cualquiera de estas cuatro personas.

---

## 4. Principios de diseño (no negociables)

1. **Mínimo de datos.** Solo se recolecta lo necesario para cada finalidad declarada.
2. **Privacidad desde el diseño y por defecto.** Lo más privado es la opción por defecto.
3. **Se publica la ubicación del lugar, nunca la de las personas.**
4. **Accesible primero.** Ningún flujo depende solo de un gesto, del color o de la vista.
5. **Conexiones lentas.** Todo funciona con datos móviles limitados y señal intermitente.
6. **Lo humano es parte del producto.** Facilitadores identificados en cada encuentro.
7. **Sin contacto privado no solicitado.** El 1 a 1 requiere consentimiento mutuo.
8. **Funciones propias, no copiadas.** Sala limpia; ningún elemento de terceros.

---

## 5. Funcionalidades del MVP

Formato de cada pieza: descripción · requisitos (R) · criterios de aceptación (CA).

### Pieza 1 — Registro 18+, términos y consentimientos

**Descripción.** Alta de cuenta con correo electrónico (enlace mágico u OTP) y, opcionalmente, número de teléfono. Declaración de mayoría de edad, aceptación de términos y normas de la comunidad, y consentimientos granulares por tipo de dato y finalidad.

- **R1.1** La persona declara fecha de nacimiento; si es menor de 18, se rechaza el registro y no se guarda la fecha.
- **R1.2** Antes de poder publicar cualquier contenido, debe aceptar términos de uso y normas de la comunidad (versión registrada con fecha).
- **R1.3** Consentimientos separados, cada uno con finalidad, datos involucrados, duración y si se comparten con terceros:
  - `ubicacion_aproximada` (comuna / celda amplia) — necesaria para sugerir comunidades y eventos cercanos; puede reemplazarse eligiendo la comuna a mano.
  - `notificaciones` — push y correo.
  - `fotos_perfil` — almacenamiento de fotos.
  - Ningún consentimiento opcional viene marcado por defecto.
- **R1.4** Cada otorgamiento y revocación queda registrado (quién, qué, versión del texto, fecha).
- **R1.5** La cuenta queda en estado `no_verificada` hasta la verificación presencial (pieza 5).

**CA.** Un registro con fecha de nacimiento menor a 18 años falla y no deja datos. No es posible crear una publicación sin términos aceptados. Revocar `ubicacion_aproximada` borra la celda guardada y la app sigue funcionando con comuna manual.

### Pieza 2 — Perfil por intereses y comuna

**Descripción.** Perfil mínimo orientado a la amistad.

- **R2.1** Campos: nombre visible (no necesariamente legal), comuna, intereses (de un catálogo + etiquetas libres moderadas), breve presentación (≤ 300 caracteres), idiomas, hasta 3 fotos (opcionales).
- **R2.2** No existen campos de orientación sexual, identidad de género, salud, religión, etnia ni afiliación política.
- **R2.3** Cada foto exige **texto alternativo** (con sugerencia editable; nunca vacío).
- **R2.4** Al subir una foto se eliminan los metadatos EXIF en el cliente **y** se verifica en el servidor; se genera una miniatura comprimida.
- **R2.5** Las fotos se guardan en almacenamiento privado y se sirven con URL firmadas de corta duración.
- **R2.6** La persona controla la visibilidad de su perfil: `miembros de mis comunidades` (por defecto) o `todas las personas verificadas`.
- **R2.7** No se muestra la edad exacta; opcionalmente un tramo (18–29, 30–44, 45–59, 60+).

**CA.** Una foto subida con coordenadas GPS en EXIF no conserva ningún metadato al descargarla. Un perfil no puede guardarse con una foto sin texto alternativo. No hay columna en la base de datos para orientación sexual ni salud.

### Pieza 3 — Comunidades por interés y comuna

**Descripción.** Grupos temáticos (p. ej. lectura, caminatas, juegos de mesa, huerta, tejido) asociados a una o más comunas, con un muro de publicaciones y chat grupal.

- **R3.1** Cualquier persona verificada puede proponer una comunidad; queda visible tras aprobación de un facilitador o moderador.
- **R3.2** Descubrimiento por interés y comuna (texto y filtros con botones; sin mapa de personas).
- **R3.3** Membresía abierta o con aprobación (definido por quien administra la comunidad).
- **R3.4** Chat grupal en tiempo real, con cola de envío fuera de línea y paginación.
- **R3.5** Roles internos: administración de la comunidad (puede fijar mensajes, aprobar miembros, expulsar) y miembro.
- **R3.6** Todo mensaje y publicación puede reportarse; toda persona puede bloquearse (pieza 7).
- **R3.7** Solo los miembros leen el contenido de una comunidad.

**CA.** Una persona que no es miembro no puede leer mensajes de la comunidad ni siquiera llamando directamente a la API con la clave pública. Un mensaje escrito sin conexión se envía al recuperarla y conserva su orden.

### Pieza 4 — Eventos con calendario, RSVP y asistentes

**Descripción.** Actividades con fecha, hora y lugar público, creadas por facilitadores o por comunidades.

- **R4.1** Un evento tiene: título, descripción, comunidad (opcional), **sede** (lugar público registrado), inicio, término, cupo, accesibilidad del lugar (rampa, baño accesible, etc.), facilitador responsable.
- **R4.2** Solo se pueden usar sedes previamente registradas por la administración o un facilitador (lugares públicos o institucionales). No se aceptan domicilios particulares.
- **R4.3** RSVP: `voy`, `tal vez`, `no voy`; lista de espera si se llena el cupo.
- **R4.4** La lista de asistentes muestra nombre visible y foto solo a quienes confirmaron asistencia.
- **R4.5** Vista calendario y lista; exportación a calendario del dispositivo (archivo .ics).
- **R4.6** Recordatorio 24 h y 2 h antes (si hay consentimiento de notificaciones).
- **R4.7** El facilitador registra asistencia real (para la métrica principal).

**CA.** Crear un evento con una dirección que no sea una sede registrada falla. Una persona sin RSVP no ve la lista de asistentes.

### Pieza 5 — Encuentros grupales (4 a 6 personas)

**Descripción.** El corazón del producto. La persona se inscribe a una "ronda" de encuentros en una sede y fecha; el sistema arma grupos de 4–6 personas con intereses afines y un facilitador identificado los acompaña.

- **R5.1** Solo personas **verificadas** pueden inscribirse. La verificación la hace un facilitador en persona (documento a la vista, sin fotografiarlo ni guardarlo); se registra solo `verificada_por`, `verificada_en` y `sede`.
- **R5.2** Una ronda tiene sede, fecha, hora, cupo total, tamaño de grupo objetivo (4–6) y fecha de cierre de inscripción.
- **R5.3** Al cierre, un algoritmo determinista y explicable agrupa por: intereses compartidos (puntaje de coincidencia), tramo de edad preferido (opcional), y evita repetir grupos de rondas anteriores. Los bloqueos entre personas impiden ponerlas en el mismo grupo.
- **R5.4** El facilitador puede revisar y ajustar manualmente los grupos antes de publicarlos.
- **R5.5** Cada participante recibe: sede, hora, nombre del facilitador y nombres visibles del grupo (sin fotos hasta el día del encuentro — decisión a confirmar).
- **R5.6** Sugerencia de actividad o temas de conversación por grupo (contenido redactado por el equipo, no generado por IA en el MVP).
- **R5.7** Confirmación de asistencia 24 h antes; los cupos liberados se reasignan desde la lista de espera.
- **R5.8** Modo asistido: un facilitador puede inscribir a una persona presente en la sede desde el computador de la biblioteca, con su consentimiento explícito registrado.

**CA.** Dos personas que se bloquearon nunca quedan en el mismo grupo. Una persona no verificada no puede inscribirse. El agrupamiento con las mismas entradas produce siempre el mismo resultado.

### Pieza 6 — "Volver a vernos" (elección mutua post-encuentro)

**Descripción.** Tras el encuentro, cada participante indica en privado con quién le gustaría volver a verse. Solo si la elección es mutua se abre un chat 1 a 1.

- **R6.1** La ventana de elección se abre al término del encuentro y dura 72 h.
- **R6.2** Por cada persona del grupo: `me gustaría volver a verte` / `prefiero no indicar`. (Opción `interés romántico`: detrás de una bandera de configuración, desactivada en el piloto; ver sección 12.)
- **R6.3** Las elecciones son secretas; nunca se revela una elección no correspondida.
- **R6.4** Si la elección es mutua, se crea una conversación 1 a 1 y ambas personas reciben aviso.
- **R6.5** **No existe otra forma de iniciar un mensaje privado** con alguien en el MVP.
- **R6.6** Breve encuesta opcional sobre el encuentro (para mejorar la facilitación y detectar problemas).

**CA.** Si A elige a B y B no elige a A, ninguno puede escribir al otro y A no sabe nada de la decisión de B. Ningún endpoint permite crear una conversación 1 a 1 sin elección mutua previa.

### Pieza 7 — Seguridad y moderación

- **R7.1** Reportar desde cualquier perfil, mensaje, publicación, comunidad o evento, con motivo (catálogo) y comentario opcional.
- **R7.2** Bloquear a una persona: deja de verla y de ser vista en todo el producto; se excluye de sus grupos futuros; el bloqueo no se notifica.
- **R7.3** Cola de moderación con priorización (acoso, amenaza, menores, contenido sexual primero), estados y registro de cada acción.
- **R7.4** Revisión automática de fotos (desnudos/violencia) antes de publicarlas; si el servicio externo no está disponible, la foto queda pendiente de revisión humana.
- **R7.5** Filtro de lenguaje ofensivo en mensajes con aviso previo al envío ("¿Seguro que quieres enviar esto?"), sin bloquear automáticamente.
- **R7.6** Sanciones: advertencia, ocultar contenido, suspensión temporal, expulsión. La persona afectada recibe motivo y puede apelar.
- **R7.7** Centro de seguridad dentro de la app: consejos, normas de la comunidad, contacto, cómo reportar.
- **R7.8** Contacto público del responsable visible en la app y en las tiendas.

**CA.** Una persona bloqueada no aparece en búsquedas, listas de asistentes ni grupos de quien la bloqueó (ni viceversa). Cada acción de moderación queda auditada con autor y fecha.

### Pieza 8 — Derechos sobre los datos

- **R8.1** Borrar la cuenta desde la app, en ≤ 3 pasos, con confirmación. El borrado elimina perfil, fotos y consentimientos; los mensajes en espacios compartidos se anonimizan ("cuenta eliminada"). Plazo máximo de borrado efectivo: 30 días (incluye respaldos).
- **R8.2** Descargar los datos propios en formato legible por máquina (JSON) y legible por personas.
- **R8.3** Ver, otorgar y revocar consentimientos en cualquier momento.
- **R8.4** Rectificar datos del perfil; solicitar oposición o portabilidad mediante formulario dentro de la app.
- **R8.5** Registro de solicitudes de derechos con fecha y estado, para responder en los plazos legales.

**CA.** Tras borrar la cuenta, ninguna tabla conserva datos personales identificables de esa persona salvo los registros de moderación que la ley permita retener (documentado). La descarga incluye todos los datos asociados al usuario.

---

## 6. Modelo de datos (esbozo)

Todas las tablas viven en Postgres (Supabase) con **RLS activado** y pruebas de acceso cruzado. Nombres de tablas y columnas en inglés.

| Tabla | Contenido principal | Notas de privacidad |
|---|---|---|
| `profiles` | id (= auth.uid), display_name, comuna_code, age_band, bio, languages, visibility, verification_status, verified_by, verified_at | Sin orientación, salud ni fecha de nacimiento completa |
| `profile_location` | profile_id, h3_cell, h3_resolution, updated_at | Celda amplia; solo legible por el propio usuario y funciones de servidor |
| `profile_photos` | profile_id, storage_path, alt_text, moderation_status | Bucket privado, URL firmadas |
| `interests`, `profile_interests` | catálogo y relación | |
| `consents` | profile_id, kind, granted, text_version, created_at | Historial inmutable (solo inserción) |
| `terms_acceptances` | profile_id, doc, version, accepted_at | |
| `institutions`, `venues` | sede: nombre, dirección, `geography(Point)`, accesibilidad | Ubicación pública de lugares, índice GiST |
| `staff_roles` | profile_id, role (facilitator, moderator, admin), institution_id | |
| `communities`, `community_members` | | Lectura solo para miembros |
| `posts`, `community_messages` | | |
| `events`, `event_rsvps`, `event_attendance` | | |
| `gathering_rounds`, `gathering_signups`, `gathering_groups`, `gathering_group_members` | | |
| `reconnect_choices` | round/group, chooser_id, target_id, choice | Nunca legible por el target |
| `conversations`, `conversation_members`, `direct_messages` | | Creación solo vía función tras elección mutua |
| `blocks` | blocker_id, blocked_id | Legible solo por quien bloquea |
| `reports`, `moderation_actions` | | Auditoría |
| `data_requests` | profile_id, kind, status, timestamps | |
| `interactions` | registro mínimo de acciones (RSVP, asistencia, elección) | Base para emparejamiento futuro; sin analítica externa |

Funciones de servidor (Postgres RPC o Edge Functions) para: crear conversación tras elección mutua, armar grupos, borrar cuenta, exportar datos, procesar fotos (EXIF + moderación).

---

## 7. Privacidad y ubicación

- **P1.** La ubicación de personas se guarda como **comuna** o **celda H3** de resolución amplia (≤ res 7 en zona urbana; ≤ res 5–6 en zona rural). Nunca coordenadas exactas.
- **P2.** No existe ninguna lista de personas ordenada por distancia.
- **P3.** Las distancias, si se muestran, son de persona a **sede** y en tramos ("menos de 2 km", "2 a 5 km", "más de 5 km").
- **P4.** Si en el futuro se agrega ruido a una ubicación, debe ser estable por par de usuarios y por día (no aleatorio por consulta).
- **P5.** Ningún SDK de publicidad, analítica o atribución de terceros. Las métricas se calculan en la base propia.
- **P6.** Fotos sin EXIF, en buckets privados, con URL firmadas.
- **P7.** Registro de actividad de seguridad (accesos administrativos, moderación) sin contenido de mensajes.
- **P8.** Plan de respuesta a filtraciones con notificación a la Agencia y, si hay datos sensibles, a las personas afectadas.
- **P9.** Retención definida por tipo de dato (tabla en `docs/privacidad.md`, a crear en la etapa 3).
- **P10.** Región de Supabase elegida tras medir latencia desde Chile (pendiente).

## 8. Accesibilidad

- **A1.** Todo control interactivo tiene `accessibilityRole` y `accessibilityLabel` (y `accessibilityHint` cuando la acción no es obvia), en es-CL.
- **A2.** Ningún flujo depende solo de gestos; cada gesto tiene un botón etiquetado equivalente.
- **A3.** Texto escalable con la configuración del sistema (sin cortar contenido hasta 200 %).
- **A4.** Contraste mínimo WCAG 2.1 AA (4,5:1 texto normal); modo oscuro y alto contraste.
- **A5.** Áreas táctiles ≥ 44×44 pt (iOS) / 48×48 dp (Android).
- **A6.** El color nunca es el único portador de información.
- **A7.** Orden de foco lógico y anuncios de cambios dinámicos (mensajes nuevos, errores) para lectores de pantalla.
- **A8.** Versión web completa usable con teclado y lector de pantalla.
- **A9.** Lenguaje claro: frases cortas, sin jerga; mensajes de error que dicen qué hacer.
- **A10.** Prueba manual obligatoria en Android de gama baja con TalkBack antes de cada entrega de etapa.

## 9. Requisitos no funcionales

| Área | Requisito |
|---|---|
| Plataformas | Android, iOS y web desde una sola base de código |
| Conectividad | Miniaturas comprimidas, carga diferida, cola de mensajes fuera de línea, modo ahorro de datos |
| Rendimiento | Pantalla principal usable en < 3 s con 3G en dispositivo de gama baja |
| Idioma | es-CL en toda la interfaz; textos externalizados para futura traducción |
| Seguridad | RLS en toda tabla; claves de servicio solo en el servidor; dependencias auditadas |
| Costo | Piloto USD 0–25/mes de infraestructura (+ cuotas de tiendas) |
| Escalabilidad | Columna de celda geográfica y tabla de interacciones desde el inicio; sin microservicios |
| Calidad | Pruebas automáticas de RLS, de accesibilidad (rol y etiqueta) y de reglas de arquitectura en CI |

## 10. Stack técnico

| Capa | Elección |
|---|---|
| App | Expo + React Native + TypeScript (Expo Router); compilación con EAS |
| Servidor | Supabase: Postgres + PostGIS, Auth, Storage, Realtime, Edge Functions (Deno/TypeScript) |
| Ubicación | PostGIS `geography` + índice GiST para sedes; H3 para celdas de personas |
| Chat | Supabase Realtime; componente de chat con licencia MIT (evaluar accesibilidad antes de adoptar) |
| Moderación de imágenes | Servicio externo por imagen (p. ej. AWS Rekognition), invocado solo desde Edge Functions |
| Pruebas | Vitest/Jest, React Native Testing Library, pgTAP o pruebas SQL para RLS, Playwright para web |
| Estructura | Monorepo: `apps/mobile`, `supabase/` (migraciones, funciones, pruebas), `packages/shared` |

Diseño de servidor inspirado (con atribución en `THIRD_PARTY_NOTICES.md`) en proyectos MIT revisados previamente; **no** se hace fork. Ver auditoría pendiente en la etapa 0.

## 11. Plan por etapas

| Etapa | Contenido | Resultado verificable |
|---|---|---|
| 0. Fundaciones | Esta spec, `CLAUDE.md`, registro de sala limpia, auditoría de bases MIT de referencia | Documentos en el repositorio |
| 1. Esqueleto | Monorepo Expo + Supabase local; migraciones de todas las tablas; pruebas de RLS; inicio de sesión | Login funcionando en Android, iOS y web |
| 2. Núcleo social | Piezas 3–6; pruebas de accesibilidad automáticas | Prueba interna con grupo reducido |
| 3. Confianza | Piezas 7–8; términos, política de privacidad, normas de la comunidad | Prueba cerrada en tiendas |
| 4. Piloto | Lanzamiento con 1–2 instituciones ancla y modo asistido | Métricas de asistencia repetida |

(Las piezas 1–2 se construyen en la etapa 1 junto con el esqueleto.)

## 12. Decisiones pendientes

| # | Decisión | Opciones | Por defecto mientras tanto |
|---|---|---|---|
| D1 | Cifrado de extremo a extremo en 1 a 1 | E2E vs. moderación por reportes | Sin E2E; cifrado en tránsito y en reposo |
| D2 | Opción "interés romántico" en pieza 6 | Activar / no activar | Desactivada (bandera) |
| D3 | Fotos de compañeros de grupo antes del encuentro | Mostrar / ocultar | Ocultas hasta el día del encuentro |
| D4 | Registro con teléfono | Sí / no | Solo correo |
| D5 | Región de Supabase | São Paulo / EE. UU. | Medir latencia antes de elegir |
| D6 | Nombre y marca | — | Nombre provisional; búsqueda en INAPI pendiente |

## 13. Tareas fuera del alcance de un agente

1. Definir el **responsable del tratamiento** (persona jurídica, requisito para publicar en App Store con datos sensibles).
2. Buscar y registrar la **marca** en INAPI.
3. Revisión de términos, política de privacidad y normas por un **abogado**.
4. Acuerdos con **instituciones ancla** y selección/capacitación de facilitadores.
5. Confirmar la **fecha de vigencia** de la Ley 21.719 (1-12-2026, o 15-10-2027 si se publica la postergación). El diseño asume que rige.

## 14. Marco legal resumido

- **Ley 17.336, art. 71 Ñ:** ingeniería inversa solo para interoperabilidad o I+D; no para producir un programa similar infractor → sala limpia.
- **Ley 21.719:** datos sensibles con consentimiento expreso; geolocalización con información de finalidad y duración; privacidad desde el diseño; notificación de filtraciones; multas hasta 20.000 UTM.
- **Ley 19.039, art. 37:** métodos de negocio no patentables en Chile.
- **Apple App Review:** filtrar contenido, reportar y bloquear, contacto publicado, borrar cuenta dentro de la app, sin copias de apps populares, publicador persona jurídica si hay datos sensibles.
- **Google Play:** aceptación de términos antes de publicar contenido, moderación, reportar y bloquear en la app.

## Anexo A — Trazabilidad funcional

Cada pieza nace de una mecánica genérica observada públicamente en el sector (comunidades por interés, eventos con RSVP, encuentros grupales organizados, elección mutua post-encuentro, centros de seguridad). El detalle de qué app inspiró qué patrón está en `docs/informe-investigacion.md`. Ninguna pieza reproduce flujos, pantallas, textos o elementos gráficos específicos de esas apps.
