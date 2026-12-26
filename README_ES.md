# VideoSuite TUI

[![Python 3.14+](https://img.shields.io/badge/python-3.14+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/github/license/marodriguezd/VideoSuite-TUI)](LICENSE)
[![CI](https://github.com/marodriguezd/VideoSuite-TUI/actions/workflows/ci.yml/badge.svg)](https://github.com/marodriguezd/VideoSuite-TUI/actions/workflows/ci.yml)

VideoSuite TUI corta, divide, une y comprime archivos de vídeo a través de FFmpeg. Funciona como aplicación de terminal construida con Textual o como GUI de escritorio construida con CustomTkinter, con las mismas cuatro herramientas en ambas: Clipper, Splitter, Merger y Compressor.

[English](README.md) · **Español** · [Deutsch](README_DE.md) · [Français](README_FR.md) · [Italiano](README_IT.md) · [简体中文](README_ZH.md)

> Antes Video-Slice-TUI. Video-Compressor-TUI se fusionó en esta suite en la versión 0.2.0 y su repositorio está archivado; la compresión y la conversión por lotes viven ahora aquí.

![Pantalla del Hub](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/hub.png)

## Descarga

Los ejecutables preconstruidos se adjuntan a cada versión en la [página de Releases](https://github.com/marodriguezd/VideoSuite-TUI/releases): `VideoSuite-windows-x64.exe`, `VideoSuite-macos-arm64` y `VideoSuite-linux-x64`. No hace falta instalar Python.

FFmpeg no viene incluido en los ejecutables. VideoSuite usa el `ffmpeg` y el `ffprobe` del sistema, así que instala FFmpeg (ver Requisitos) y comprueba que ambos están en tu `PATH`. La aplicación lo comprueba al arrancar y te avisa si faltan.

## Requisitos

- Python 3.14 o posterior (solo para ejecutar desde el código fuente)
- FFmpeg, instalado y en tu `PATH`:
  - Windows: [gyan.dev](https://www.gyan.dev/ffmpeg/builds/)
  - macOS: `brew install ffmpeg`
  - Linux: `sudo apt install ffmpeg`

## Instalación

Clona el repositorio y ejecuta el lanzador. La primera vez crea `.venv` e instala las dependencias de Python.

```bash
git clone https://github.com/marodriguezd/VideoSuite-TUI.git
cd VideoSuite-TUI
./arranque.sh
```

Para preparar el entorno a mano, ejecuta `uv sync` (uv crea `.venv` desde `uv.lock`).

## Uso

```bash
./arranque.sh            # TUI
./arranque.sh --gui      # GUI de escritorio

python src/main.py                       # TUI
python src/main.py --gui                 # GUI de escritorio
python src/main.py --tool clipper --video "/path/to/video.mp4"
python src/main.py --gui --tool splitter --video "/path/to/video.mp4"
```

| Parámetro | Descripción |
|-----------|-------------|
| `--gui`, `-g` | Abre la GUI en lugar de la TUI |
| `--tool <nombre>` | Abre una herramienta concreta: `clipper`, `splitter`, `merger` o `compressor` |
| `--video <ruta>` | Precarga un archivo de vídeo (se usa con clipper y splitter) |

Ambas interfaces abren selectores nativos de archivos y carpetas. En la TUI, si Tkinter o una pantalla de escritorio no están disponibles, el selector pasa a pedir una ruta pegada. En Linux, instala Tkinter para los diálogos nativos (`python3-tk` en Debian/Ubuntu, `python3-tkinter` en Fedora, `tk` en Arch Linux).

| Tecla | Acción |
|-------|--------|
| `Tab` | Recorrer los controles |
| `q` / `Esc` | Salir de la aplicación (Esc cierra antes un diálogo abierto) |
| Ratón | Clic completo en todos los botones y pestañas |

### Idiomas de la interfaz

La TUI, la GUI de escritorio y la CLI hablan English, Español, Deutsch, Français, Italiano y 简体中文. El idioma sale de la preferencia guardada `language` y, si no hay ninguna, de la configuración regional del sistema. Define `VIDEOSUITE_LANG` con un código de idioma (`en`, `es`, `de`, `fr`, `it`, `zh`) para forzar uno, o elige el idioma en el Hub de cualquiera de las dos interfaces; el cambio se aplica la próxima vez que la aplicación arranca.

## Herramientas

### Hub

El Hub guarda el vídeo compartido y la carpeta de exportación compartida. Clipper y Splitter leen ambos del Hub, así que una sola selección alimenta las dos herramientas. Merger y Compressor mantienen sus propias colas de archivos y del Hub solo toman la carpeta de exportación.

### Clipper

Define intervalos de tiempo en una lista y exporta cada uno como un archivo propio. Los intervalos se pueden cortar con copia de flujo, que es rápida y no recodifica, o con recodificación para cortes exactos al fotograma.

![Herramienta Clipper](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/clipper.png)

### Splitter

Divide un vídeo en trozos de igual duración (un intervalo en MM:SS o HH:MM:SS) o en un número objetivo de trozos. Los trozos se generan como una lista de intervalos y se exportan igual que los intervalos de Clipper.

![Herramienta Splitter](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/splitter.png)

### Merger

Pon en cola varios archivos de vídeo, ordénalos y únelos en un solo archivo con el demuxer concat de FFmpeg. La cola es del Merger: cambiar o vaciar el vídeo compartido del Hub no la toca.

![Herramienta Merger](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/merger.png)

### Compressor

Comprime o convierte por lotes una cola de archivos. Añade archivos o una carpeta (subcarpetas opcionales), elige un formato de salida (MP4, MKV, MOV o WEBM), un perfil de calidad (CRF 19, 23, 26 o 30), un preset de codificación y un sufijo de nombre (`_compressed` por defecto), y ejecuta el lote con progreso en directo por archivo. Como el Merger, el Compressor mantiene su propia cola dentro de su pestaña.

![Herramienta Compressor](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/compressor.png)

### Interfaz gráfica de escritorio

La misma suite como aplicación de escritorio (CustomTkinter):

![Pantalla del Hub (GUI)](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/gui-hub.png)

![Herramienta Clipper (GUI)](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/gui-clipper.png)

![Herramienta Splitter (GUI)](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/gui-splitter.png)

![Herramienta Merger (GUI)](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/gui-merger.png)

![Herramienta Compressor (GUI)](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/gui-compressor.png)

## Pruebas

Un solo comando lo verifica todo: `./gauntlet.sh` ejecuta la comprobación de formato de ruff, el lint de ruff, las pruebas guardarraíl y la suite completa, y CI ejecuta exactamente ese comando en cada pull request. Última ejecución verificada (Python 3.14, Linux, bajo Xvfb): 221 superadas, 13 omitidas.

```bash
./gauntlet.sh
```

La suite cubre el análisis de tiempos, la limpieza de rutas y la construcción de comandos FFmpeg (unitarias), operaciones FFmpeg contra archivos reales (integración) y los argumentos de la CLI y las importaciones (E2E). Algunas pruebas de integración usan un archivo de vídeo real: define `TEST_VIDEO_PATH` con uno para activarlas.

## Estructura del proyecto

```
VideoSuite-TUI/
├── src/
│   ├── main.py              # Punto de entrada único
│   ├── logic/               # Lógica central de procesado
│   │   ├── time_utils.py    # Análisis y formato de tiempos
│   │   ├── ffmpeg_utils.py  # Ejecutores de procesos FFmpeg
│   │   ├── ffmpeg_builder.py # Construcción de comandos FFmpeg
│   │   ├── input_parsing.py # Limpieza de rutas pegadas
│   │   ├── output_utils.py  # Validación de rutas de salida
│   │   ├── split_utils.py   # Generación de intervalos de división
│   │   └── models.py        # Modelos de dominio
│   ├── i18n/                # Catálogos de la interfaz: en, es, de, fr, it, zh
│   └── ui/                  # Interfaces
│       ├── app.py           # Aplicación Textual
│       ├── screens/         # Pantallas TUI (hub + las cuatro herramientas)
│       ├── components/      # Componentes TUI compartidos y pantallas base
│       ├── gui/             # GUI CustomTkinter (hub + las cuatro herramientas)
│       └── preferences.py   # Preferencias guardadas de la interfaz
├── tests/                   # Pruebas unitarias, de integración, E2E y guardarraíl
├── packaging/               # Script de empaquetado PyInstaller y notas de versión
├── gauntlet.sh              # El único comando de verificación
├── AGENTS.md                # Normas de la casa y el contrato del guantelete
├── arranque.sh              # Lanzador (crea .venv la primera vez)
├── uv.lock                  # Dependencias fijadas (uv)
└── pytest.ini               # Configuración de pytest
```

## Licencia

Copyright (C) 2026 Miguel Ángel Rodríguez Dalí (@marodriguezd)

Este proyecto se publica bajo la GNU General Public License v3.0 (GPL-3.0-only). Consulta el archivo [LICENSE](LICENSE) para más detalles.

---

*Creado por [marodriguezd](https://github.com/marodriguezd)*
