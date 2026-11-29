# CLAUDE.md — App de sociabilidad (nombre provisional)

App para hacer amistades mediante comunidades, eventos y encuentros grupales presenciales en espacios públicos (piloto: Nueva Imperial, La Araucanía). **La fuente de verdad es `spec.md`.** Si una tarea contradice la spec, detente y pregunta; si la spec cambia, actualízala en el mismo commit.

## Estado actual

Etapa 0 (fundaciones). Aún no hay código. Próximo paso: auditar las bases MIT de referencia (Weekend y Unite by Faith) y dejar el informe en `docs/auditoria-bases.md`; luego etapa 1 (esqueleto).

## Stack

- App: Expo + React Native + TypeScript estricto (Expo Router), Android/iOS/web.
- Servidor: Supabase (Postgres + PostGIS, Auth, Storage, Realtime, Edge Functions en TypeScript).
- Estructura prevista: `apps/mobile`, `supabase/migrations`, `supabase/functions`, `supabase/tests`, `packages/shared`.
- Comandos: se documentarán aquí al crear el esqueleto (etapa 1).

## Reglas de sala limpia (legales, no opcionales)

1. Nunca copiar ni reproducir código, pantallas, textos, íconos, nombres o marcas de apps de terceros (Boo, Tinder, Bumble, Grindr, Timeleft, etc.). Implementa solo desde `spec.md`.
2. No descompilar apps, no hacer scraping, no llamar APIs privadas de terceros.
3. No usar código de repositorios **sin licencia**, con licencias **no comerciales** (CC BY-NC, toogether) ni **AGPL** (Duolicious, Pegada) sin autorización explícita del responsable.
4. Código MIT/Apache/BSD reutilizado o adaptado: registrarlo en `THIRD_PARTY_NOTICES.md` (proyecto, licencia, URL, qué se tomó) en el mismo commit.
5. Anotar cada etapa en `docs/registro-sala-limpia.md` (fecha, qué se hizo, a partir de qué fuente).

## Privacidad (Ley 21.719 desde el día uno)

- **RLS activado en toda tabla nueva**, en la misma migración que la crea, con su prueba que intenta leer/escribir datos de otro usuario usando la clave anónima. Sin prueba de RLS, la migración no está terminada.
- Nunca guardar coordenadas exactas de personas: solo `comuna_code` o celda H3 amplia. Las coordenadas exactas solo existen para **sedes** (lugares públicos).
- Nunca ordenar ni listar personas por distancia. Distancias solo a sedes y en tramos.
- No crear campos de orientación sexual, identidad de género, salud, etnia, religión ni política.
- Sin SDK de publicidad, analítica, atribución o crash reporting de terceros que reciban datos de uso o ubicación. Antes de añadir una dependencia, revisa qué datos envía.
- Fotos: quitar EXIF en cliente y verificar en servidor; buckets privados; URL firmadas de corta duración.
- No subir documentos de identidad ni selfies de verificación: la verificación es presencial.
- Mensajes privados 1 a 1 solo vía la función de elección mutua (pieza 6). No crear otra vía.
- La `service_role` key solo en Edge Functions/servidor; jamás en la app ni en el repositorio. Nada de secretos en commits.
- Datos personales nunca en logs.

## Accesibilidad (obligatoria, se revisa en cada PR)

- Todo `Pressable`/`TouchableOpacity`/control propio lleva `accessibilityRole` y `accessibilityLabel` en es-CL (y `accessibilityHint` si la acción no es obvia).
- Toda imagen de contenido lleva texto alternativo; las decorativas se ocultan al lector.
- Ningún gesto sin botón equivalente. Nada de swipe como mecánica.
- Texto escalable (no fijar `allowFontScaling={false}`), contraste AA, áreas táctiles ≥ 44 pt / 48 dp, el color nunca como único indicador.
- Pensar en conexiones lentas: miniaturas, carga diferida, cola fuera de línea.

## Convenciones

- Interfaz y documentación en **español de Chile**; identificadores de código, tablas y columnas en **inglés**.
- Textos de UI externalizados (no strings sueltos en componentes).
- TypeScript estricto, sin `any` salvo justificación en comentario.
- Migraciones SQL versionadas e idempotentes; nunca editar una migración ya aplicada.
- Lógica sensible (crear conversaciones, armar grupos, borrar cuenta, exportar datos, procesar fotos) en funciones de servidor, no en el cliente.
- El agrupamiento de encuentros debe ser determinista y explicable; respeta bloqueos.

## Definición de terminado

Una tarea está terminada cuando:
1. Cumple los criterios de aceptación de la pieza correspondiente en `spec.md`.
2. Pasan pruebas unitarias, de RLS y de accesibilidad (rol + etiqueta).
3. No introduce dependencias que envíen datos a terceros.
4. `THIRD_PARTY_NOTICES.md` y `docs/registro-sala-limpia.md` están al día si aplica.

## Fuera del MVP (no implementar sin cambiar la spec)

Swipe, grilla por proximidad, emparejamiento con IA, asistentes que escriben por el usuario, video en vivo, pagos, cifrado E2E, menores de 18, verificación biométrica.

## Lo que requiere decisión humana

Responsable del tratamiento (persona jurídica), marca/INAPI, revisión legal, acuerdos con instituciones, decisiones pendientes D1–D6 de `spec.md`. No las resuelvas por tu cuenta: déjalas señaladas.

## Documentos

- `spec.md` — especificación funcional (fuente de verdad).
- `docs/informe-investigacion.md` — investigación original (contexto; no se implementa directamente desde aquí).
- `docs/registro-sala-limpia.md` — bitácora fechada del proceso.
- `THIRD_PARTY_NOTICES.md` — atribuciones de código y diseño de terceros.
