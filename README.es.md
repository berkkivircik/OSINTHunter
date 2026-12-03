<div align="center">

<img src="docs/banner-es.svg" alt="OsintHunter" width="100%">

[🇬🇧 English](README.md) · **🇪🇸 Español** · [🇯🇵 日本語](README.ja.md) · [🇹🇷 Türkçe](README.tr.md)

<br>

[![Versiones](https://img.shields.io/badge/GitHub-Releases-ff7a1a?style=for-the-badge&labelColor=0d0a07&logo=github)](https://github.com/berkkivircik/OSINTHunter/releases)
[![Python](https://img.shields.io/badge/Python-3.11+-ff7a1a?style=for-the-badge&labelColor=0d0a07&logo=python&logoColor=ffb066)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-backend-ff7a1a?style=for-the-badge&labelColor=0d0a07&logo=fastapi&logoColor=ffb066)](https://fastapi.tiangolo.com/)
[![License](https://img.shields.io/badge/licencia-MIT-ff7a1a?style=for-the-badge&labelColor=0d0a07)](LICENSE)

[![Módulos](https://img.shields.io/badge/m%C3%B3dulos-49-ffb066?style=flat-square&labelColor=1c1209)](#-módulos)
[![Sitios](https://img.shields.io/badge/sitios_por_usuario-400+-ffb066?style=flat-square&labelColor=1c1209)](#-módulos)
[![Sin claves](https://img.shields.io/badge/funciona_sin_API_keys-s%C3%AD-ffb066?style=flat-square&labelColor=1c1209)](#-claves-de-api-opcionales)
[![Idiomas](https://img.shields.io/badge/UI-ES%20%7C%20EN%20%7C%20TR-ffb066?style=flat-square&labelColor=1c1209)](#)
[![Local](https://img.shields.io/badge/100%25-local-ffb066?style=flat-square&labelColor=1c1209)](#-privacidad)

### ${\color{#ff7a1a}\textsf{Encuentra.\ Conecta.\ Confirma.}}$

**Plataforma OSINT de escritorio** que parte de un usuario, email, teléfono, nombre, dominio, IP o RUT<br>
y construye un **grafo de investigación** con puntuación de confianza, mapa, línea de tiempo e informe.

[**Versiones**](https://github.com/berkkivircik/OSINTHunter/releases) ·
[**🚀 Inicio rápido**](#-inicio-rápido) ·
[**🧩 Módulos**](#-módulos) ·
[**📸 Capturas**](#-capturas)

</div>

---

<div align="center">
<img src="docs/screenshots/es/graph.png" alt="Grafo de investigación" width="100%">
<sub><i>Grafo de un caso de demostración. Todas las capturas usan una persona <b>ficticia</b> y dominios <code>.example</code>.</i></sub>
</div>

## ✨ Qué lo hace distinto

${\color{#ff7a1a}\textsf{De\ un\ solo\ dato\ a\ un\ perfil\ completo,\ con\ pruebas\ de\ cada\ conexión.}}$

| | |
|---|---|
| 🕸️ **Grafo vivo** | Cada hallazgo es un nodo; las relaciones se dibujan solas. Agrupa en burbujas por tipo, plataforma o **familia de alias**. |
| 🎯 **Puntuación de confianza** | Cada cuenta recibe una nota 0-100 según nombre, foto, ubicación y enlaces cruzados. Separa a la persona real de sus **homónimos**. |
| 🧬 **Familias de alias** | Detecta que `nyxaluna`, `nyxa.lun4` y `xnyxax` son la misma raíz (leet, repeticiones, prefijos) y prueba variantes. |
| 🔁 **Verificación de usuarios** | Si se agota el tiempo de conexión, se reintenta la consulta. Si LinkedIn exige iniciar sesión, aparece **Acceso restringido**. Usa **Revisar a mano** para registrar lo que veas en el navegador. |
| 🇨🇱 **Fuentes de Chile** | RUT, patentes, NIC Chile, InfoProbidad, empresas por RUT y tesis universitarias. |
| 🗺️ **Mapa y línea de tiempo** | Geocodifica ubicaciones y ordena cronológicamente creaciones de cuentas, commits, filtraciones y archivos. |
| 📄 **Informe** | Exporta el caso a HTML/PDF listo para entregar. |
| 🤖 **IA opcional** | Resumen y análisis del caso con Ollama local o un proveedor compatible con OpenAI. |
| ⌨️ **Flujo rápido** | Paleta de comandos `Ctrl+K`, atajos con `?`, barra de progreso con cancelación en vivo y **Deshacer** al borrar. |
| 🔒 **Todo local y endurecido** | Una sola `.exe`, base de datos SQLite a su lado. Claves API cifradas (Administrador de credenciales de Windows / DPAPI) y protección contra DNS rebinding y CSRF. |

## 🆕 Novedades en v1.2.0

- Ya puedes elegir **Türkçe** para la interfaz, los informes y el análisis opcional con IA. Al cambiar de idioma se guardan la preferencia, las notas pendientes y los cambios en la disposición del grafo. Los nombres y las notas que introduces conservan su texto original.
- La búsqueda de usuarios muestra el resultado de cada plataforma. El barrido contrasta las posibles coincidencias con un usuario inventado y las posibles ausencias con un perfil conocido. Si faltan pruebas o los resultados se contradicen, la verificación queda inconclusa.
- Instagram puede confirmar el nombre exacto en el perfil público si su API devuelve un 404. El bloqueo de inicio de sesión de LinkedIn con HTTP 999 y la página de verificación de TikTok aparecen como **Acceso restringido**. En **Revisar a mano** puedes registrar lo que compruebes en el navegador.
- Las 23 comprobaciones específicas de perfiles se ejecutan en grupos de hasta cinco consultas simultáneas. El barrido reintenta las conexiones que agotan el tiempo con menos consultas en paralelo. Se corrigieron redirecciones, indicadores de error y cuentas de referencia en WordPress, DeviantArt, Dribbble y servidores de Mastodon.
- Las instrucciones de instalación y los enlaces a las versiones apuntan a este fork. El README también está disponible en turco. Las pruebas de regresión cubren las respuestas de los servicios, las reglas del catálogo, la configuración de idioma y las plantillas de traducción.

### Cambios anteriores de la versión 1.1

- **Seguridad y privacidad:** Validación de `Host` contra DNS rebinding, token CSRF por sesión, validación de `ai_base_url` y cifrado de claves API en el Administrador de credenciales de Windows (`keyring`) / DPAPI con migración automática.
- **Control del escaneo:** Barra de progreso en tiempo real con tiempo estimado y botón **Cancelar** que conserva los hallazgos parciales.
- **UX y navegación:** Paleta de comandos `Ctrl+K`, modal de atajos `?`, notificaciones apilables con **Deshacer** (5 s) al eliminar nodos, detalles en secciones plegables con medidor visual de confianza, pantalla de bienvenida y estados vacíos con guía.
- **Rendimiento y robustez:** Migraciones versionadas en SQLite, escrituras por lotes, consultas puntuales al pivotar y validación estricta al importar casos.

## 📸 Capturas

<table>
  <tr>
    <td width="50%"><img src="docs/screenshots/es/confidence.png" alt="Confianza"><br><b>🎯 Confianza</b> · por qué una cuenta es (o no) la persona</td>
    <td width="50%"><img src="docs/screenshots/es/alias.png" alt="Alias"><br><b>🧬 Familias de alias</b> · raíz común y variantes probadas</td>
  </tr>
  <tr>
    <td><img src="docs/screenshots/es/bubbles.png" alt="Burbujas"><br><b>🫧 Burbujas</b> · el grafo agrupado por familia de alias</td>
    <td><img src="docs/screenshots/es/map.png" alt="Mapa"><br><b>🗺️ Mapa</b> · ubicaciones geocodificadas</td>
  </tr>
  <tr>
    <td><img src="docs/screenshots/es/timeline.png" alt="Línea de tiempo"><br><b>🕒 Línea de tiempo</b> · la historia digital en orden</td>
    <td><img src="docs/screenshots/es/list.png" alt="Lista"><br><b>📋 Lista</b> · todas las entidades con filtros</td>
  </tr>
  <tr>
    <td><img src="docs/screenshots/es/report.png" alt="Informe"><br><b>📄 Informe</b> · exportable a HTML/PDF</td>
    <td><img src="docs/screenshots/es/english.png" alt="English UI"><br><b>🌐 Idiomas</b> · elige español, inglés o turco</td>
  </tr>
</table>

## 🚀 Inicio rápido

### Instalación desde el código

Usa Python 3.11 o posterior. La aplicación se abre en `http://127.0.0.1:8787`. Elige English, Español o Türkçe en la barra superior.

```bash
git clone https://github.com/berkkivircik/OSINTHunter.git
cd OSINTHunter
```

En Windows

```powershell
.\start.bat
```

En Linux / macOS:

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m app
```

### Generar tu propio .exe

Consulta las descargas publicadas en la [página de versiones de este fork](https://github.com/berkkivircik/OSINTHunter/releases). Para compilar el código actual en Windows, ejecuta este comando desde la carpeta del repositorio.

```powershell
.\build_exe.bat
```

El script genera `dist\OsintHunter.exe`.

> [!NOTE]
> Los datos del ejecutable se guardan en una carpeta `data` junto al `.exe`. Windows SmartScreen puede avisar porque el ejecutable no está firmado: *Más información → Ejecutar de todas formas*.

## 🧩 Módulos

<details open>
<summary><b>49 módulos</b> organizados por tipo de dato</summary>

<br>

| Entrada | Módulos |
|---|---|
| 👤 **Usuario** | Perfiles detallados (Instagram, TikTok, GitHub, Reddit…), barrido en **400+ sitios** (base de Sherlock), variantes y familias de alias, reintento de bloqueados, GitHub a fondo, perfiles archivados en Wayback, menciones en foros, lectura de la página del perfil |
| 📧 **Email** | Validación MX, Gravatar, filtraciones (XposedOrNot, HIBP), cuentas registradas en apps, Hunter.io |
| 📱 **Teléfono** | Operador, país y tipo de línea, Numverify |
| 🧑 **Persona** | Búsqueda web (DuckDuckGo, Bing, Serper, Brave), dorks, Wikidata, publicaciones académicas |
| 🌐 **Dominio / URL** | DNS, RDAP/WHOIS, subdominios (crt.sh), análisis del sitio, Wayback, VirusTotal, URLScan, URLhaus |
| 🖥️ **IP** | Geolocalización, Shodan InternetDB, DNS inverso, Shodan, AbuseIPDB, GreyNoise |
| 🇨🇱 **Chile** | RUT, patentes, NIC Chile, InfoProbidad / lobby, empresas por RUT, tesis |
| 📎 **Otros** | Metadatos de documentos e imágenes (EXIF/GPS), hashes, MalwareBazaar, carteras cripto, invitaciones de Discord, Flickr geo |

</details>

## 🔑 Claves de API opcionales

OsintHunter **funciona sin ninguna clave**. Si añades alguna en *Ajustes*, se activan más fuentes:

<details>
<summary>Ver las 13 integraciones</summary>

<br>

| Servicio | Para qué |
|---|---|
| Serper.dev / Brave Search | Búsqueda web más fiable (Google) |
| GitHub token | Sube el límite de 60 a 5000 peticiones/h |
| Have I Been Pwned | Filtraciones de un email |
| Hunter.io | Verificación de emails |
| Numverify | Datos del teléfono |
| Shodan · AbuseIPDB · GreyNoise | Reputación de IPs |
| VirusTotal · URLScan · abuse.ch | Reputación de dominios y URLs |
| Proveedor de IA | Análisis con IA (no hace falta con Ollama local) |

</details>

## 🔒 Privacidad

- Todo se ejecuta en **tu equipo** (`127.0.0.1`); no hay servidores intermedios ni telemetría.
- Los casos y ajustes se guardan en `data/` (excluido del repositorio), y las claves de API se almacenan cifradas en el Administrador de credenciales de Windows / DPAPI.

## ⚖️ Uso responsable

> [!WARNING]
> OsintHunter consulta **solo fuentes públicas**. Está pensado para investigación legítima: ciberseguridad, periodismo, verificación de identidad, búsqueda de personas desaparecidas o auditar tu propia huella digital.
> **No lo uses para acosar, acechar ni vulnerar la privacidad de nadie.** Respeta las leyes de protección de datos de tu país y los términos de cada servicio. El autor no se hace responsable del mal uso.

---


<div align="center">

### ${\color{#ff7a1a}\textsf{Hecho\ por\ letox4}}$

Si te sirve, deja una ⭐. Ayuda mucho.

<sub>MIT © 2026 letox4</sub>

</div>
