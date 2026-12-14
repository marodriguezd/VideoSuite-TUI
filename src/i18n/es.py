"""Spanish string catalog for VideoSuite TUI.

Terminology, decided once and applied consistently:
- Tool names (Clipper, Splitter, Merger, Compressor, Hub) and the
  product name stay in English.
- "file" is always "archivo" and "folder" is always "carpeta".
- CRF and FFmpeg keep their names; "re-encode" is "recodificar".
- Instructions use the tú form; status messages use neutral
  impersonal forms where English does.
"""

STRINGS = {
    # Common labels and messages shared by several screens/interfaces.
    "common.add_media": "Añadir archivos",
    "common.all_files": "todos los archivos",
    "common.browse": "Examinar",
    "common.clear_all": "Borrar todo",
    "common.could_not_create_output_dir": (
        "No se pudo crear la carpeta de salida: {error}"
    ),
    "common.completed_with_errors": "Completado con errores",
    "common.error": "Error",
    "common.error_deleting": "Error al eliminar: {error}",
    "common.error_detail": "Error: {error}",
    "common.export_complete": (
        "Exportación completa: {completed}/{total} clips guardados en {out_dir}"
    ),
    "common.export_finished_with_errors": (
        "Exportación terminada con errores: {completed}/{total} clips "
        "guardados en {out_dir} ({failed} fallidos)"
    ),
    "common.export_finished": "¡Exportación terminada!",
    "common.export_success": "La exportación se completó correctamente.",
    "common.exporting_progress": "Exportando {completed}/{total} clips...",
    "common.file_chooser_error": "Error del selector de archivos",
    "common.file_not_found_export": "Archivo no encontrado para exportar",
    "common.folder_chooser_error": "Error del selector de carpetas",
    "common.load_video_first": "Carga primero un vídeo",
    "common.media_picker_error": "No se pudo abrir el selector de medios:\n{error}",
    "common.no_valid_video_hub": (
        "No hay un vídeo de entrada válido seleccionado en el Hub."
    ),
    "common.no_video_loaded": "No hay ningún vídeo cargado",
    "common.precise_cut_reencode": "Corte preciso (recodificar)",
    "common.precise_cut_slower": "Corte preciso (más lento)",
    "common.ready": "Listo",
    "common.remove_selected": "Eliminar seleccionado",
    "common.start_export": "INICIAR EXPORTACIÓN",
    "common.starting_export": "Iniciando la exportación de {total} clips a {out_dir}",
    "common.success": "Éxito",
    "common.video_files": "Archivos de vídeo",
    # Textual application shell.
    "app.ffmpeg_not_found": "ffmpeg no encontrado en el PATH",
    "app.ffmpeg_warning": (
        "⚠️ Aviso de FFmpeg: {error}.\nInstala FFmpeg para usar esta aplicación."
    ),
    "app.ffprobe_not_found": "ffprobe no encontrado en el PATH",
    "app.quit": "Salir",
    # Command line interface (src/main.py).
    "cli.description_suffix": "Recorta, divide, une y comprime vídeos",
    "cli.gui_deps_missing": (
        "Error: faltan las dependencias de la interfaz gráfica. Ejecuta "
        "'.venv/bin/python -m pip install -r requirements.txt'.\n"
        "Detalles: {error}"
    ),
    "cli.gui_help": "Iniciar la versión con interfaz gráfica",
    "cli.gui_launch_failed": "No se pudo iniciar la interfaz gráfica: {error}",
    "cli.tkinter_missing": (
        "Error: la interfaz gráfica necesita Tkinter, un paquete del sistema "
        "que pip no puede instalar.\n"
        "Fedora: sudo dnf install python3-tkinter\n"
        "Debian/Ubuntu: sudo apt install python3-tk\n"
        "Arch Linux: sudo pacman -S tk"
    ),
    "cli.tool_help": "Iniciar directamente en la herramienta indicada",
    "cli.video_help": "Ruta del archivo de vídeo que se cargará al iniciar",
    # Native dialogs and the in-app path prompt.
    "dialog.add_media_paths": "Añadir rutas de archivos",
    "dialog.all_files": "Todos los archivos",
    "dialog.cancel": "Cancelar",
    "dialog.enter_media_path": "Introduce la ruta del archivo",
    "dialog.enter_output_folder": "Introduce la carpeta de salida",
    "dialog.native_unavailable": (
        "El selector de archivos nativo no está disponible: {error}"
    ),
    "dialog.paste_instead": "⚠️ {message}. Pega una ruta en su lugar.",
    "dialog.paste_one_per_line": "Pega una ruta de archivo por línea.",
    "dialog.paste_path_hint": (
        "Pega una ruta aquí. Puedes incluir comillas alrededor de la ruta."
    ),
    "dialog.select_media_file": "Selecciona un archivo multimedia",
    "dialog.select_media_files": "Selecciona archivos multimedia",
    "dialog.select_output_folder": "Selecciona la carpeta de salida",
    "dialog.select_video_default": "Selecciona un vídeo",
    "dialog.use_path": "Usar ruta",
    "dialog.video_and_audio": "Vídeo y audio",
    # Status messages from the shared screen base.
    "status.file_not_found": "Archivo no encontrado: {path}",
    "status.media_loaded": "{name} cargado - {duration}",
    "status.no_duration": "No se pudo obtener la duración del medio",
    # Data table column headers.
    "table.duration": "Duración",
    "table.end": "Fin",
    "table.path": "Ruta",
    "table.start": "Inicio",
    # Hub screen (TUI).
    "hub.export_placeholder": "Ruta predeterminada (carpeta del vídeo)...",
    "hub.export_to": "📁 EXPORTAR A",
    "hub.language": "🌐 IDIOMA",
    "hub.language_auto": "Automático (sistema)",
    "hub.language_restart_note": (
        "El cambio de idioma se aplicará la próxima vez que inicies la aplicación."
    ),
    "hub.main_media": "🎬 ARCHIVO PRINCIPAL (VÍDEO/AUDIO)",
    "hub.no_media_selected": "Ningún archivo seleccionado...",
    "hub.remove": "ELIMINAR",
    "hub.resize_note": (
        "⚠️ Nota: redimensiona el terminal en vertical si los elementos "
        "de la interfaz se solapan."
    ),
    "hub.select_export_folder": "Selecciona la carpeta de exportación",
    "hub.select_folder": "SELECCIONAR CARPETA",
    "hub.select_media": "SELECCIONAR ARCHIVO",
    "hub.select_video_or_audio": "Selecciona un vídeo o audio",
    # Clipper.
    "clipper.add_range": "Añadir rango",
    "clipper.auto_end_hint": (
        "Indica el tiempo de fin o carga un vídeo para usar el fin automático"
    ),
    "clipper.clip_queue": "📋 COLA DE CLIPS",
    "clipper.clip_row": "Clip #{idx}: {start} -> {end} ({duration}s)",
    "clipper.end_after_start": "El tiempo de fin debe ser posterior al de inicio.",
    "clipper.end_label": "Fin:",
    "clipper.end_placeholder": "Fin del vídeo",
    "clipper.end_time": "⏱️ Tiempo de fin",
    "clipper.invalid_time": "Formato de tiempo no válido: {error}",
    "clipper.no_ranges_delete": "No hay rangos para eliminar",
    "clipper.no_ranges_export": "No hay rangos para exportar",
    "clipper.no_ranges_queue": "No se han añadido rangos a la cola.",
    "clipper.processing_clip": "Procesando clip {current}/{total}...",
    "clipper.range_added": "Rango #{idx} añadido",
    "clipper.range_deleted": "Rango #{idx} eliminado",
    "clipper.ranges_to_export": "Rangos para exportar:",
    "clipper.start_label": "Inicio:",
    "clipper.start_placeholder": "ej. 00:01:30",
    "clipper.end_placeholder_gui": "ej. 00:02:00",
    "clipper.start_required": "Debes indicar el tiempo de inicio",
    "clipper.start_time": "⏱️ Tiempo de inicio",
    "clipper.times": "⏱️ Tiempos",
    "clipper.using_auto_end": "Usando fin automático: {time}",
    # Splitter.
    "splitter.by_chunks_option": "Por trozos",
    "splitter.by_time_option": "Por tiempo",
    "splitter.chunk_count_label": "Número de trozos:",
    "splitter.chunk_queue": "📋 COLA DE TROZOS",
    "splitter.could_not_get_duration": "No se pudo obtener la duración del vídeo.",
    "splitter.count_label": "🔢 Número total de trozos",
    "splitter.count_placeholder": "ej. 8",
    "splitter.enter_interval": "Introduce un intervalo de trozo",
    "splitter.enter_total_chunks": "Introduce el número total de trozos",
    "splitter.generate": "Generar trozos",
    "splitter.generated_chunks": "Se han generado {count} trozos",
    "splitter.generated_chunks_label": "Trozos generados:",
    "splitter.generated_chunks_status": "Se han generado {count} trozos.",
    "splitter.getting_duration": "Obteniendo la duración del vídeo...",
    "splitter.interval_format": "Usa MM:SS o HH:MM:SS para el intervalo",
    "splitter.interval_label": "⏱️ Intervalo de trozo (MM:SS o HH:MM:SS)",
    "splitter.interval_placeholder": "ej. 10:00",
    "splitter.interval_positive": "El intervalo de trozo debe ser > 0",
    "splitter.interval_seconds_label": "Intervalo (s):",
    "splitter.invalid_input": "Entrada no válida: {error}",
    "splitter.mode_by_chunks": "Modo: por número de trozos",
    "splitter.mode_by_time": "Modo: por tiempo",
    "splitter.mode_label": "🔀 Modo de división",
    "splitter.mode_label_gui": "Modo de división:",
    "splitter.no_chunks": "No se han generado trozos.",
    "splitter.no_chunks_export": "No hay trozos para exportar",
    "splitter.part_row": "Parte #{idx}: {start} -> {end} ({duration}s)",
    "splitter.processing_chunk": "Procesando trozo {current}/{total}...",
    "splitter.settings": "⏱️ Ajustes de división",
    "splitter.total_chunks_positive": "El número de trozos debe ser > 0",
    "splitter.value_placeholder": "ej. 60",
    # Merger.
    "merger.added_videos": "Se han añadido {count} vídeo(s)",
    "merger.deleted_file": "Eliminado: {name}",
    "merger.error_during_merge": "Error durante la unión: {error}",
    "merger.export_route": "📁 RUTA DE EXPORTACIÓN",
    "merger.merge_complete": "¡Unión completa! Guardado en: {path}",
    "merger.merge_failed": "La unión ha fallado",
    "merger.merge_failed_gui": "¡La unión ha fallado!",
    "merger.merge_finished": "¡Unión terminada!",
    "merger.merge_success": "La unión se completó correctamente.",
    "merger.merging": "Uniendo vídeos...",
    "merger.need_two_videos": "Necesitas al menos dos vídeos para unir",
    "merger.need_two_videos_gui": "Se necesitan al menos dos vídeos para unir.",
    "merger.no_videos_delete": "No hay vídeos para eliminar",
    "merger.output_set": "Salida establecida en: {path}",
    "merger.path_placeholder": "Ruta...",
    "merger.queue": "📋 COLA DE UNIÓN",
    "merger.queue_cleared": "Todos los vídeos se han eliminado de la cola",
    "merger.select_files_to_merge": "Selecciona los archivos de vídeo para unir",
    "merger.select_folder": "Seleccionar carpeta",
    "merger.source_files": "📁 ARCHIVOS DE ORIGEN",
    "merger.start_merge": "INICIAR UNIÓN",
    "merger.use_default": "Usar predeterminada",
    "merger.using_default_output": "Usando la salida predeterminada: {path}",
    "merger.videos_to_merge": "Vídeos para unir (el orden importa):",
    # Compressor.
    "compressor.add_files": "Añadir archivos",
    "compressor.add_files_first": "Añade primero archivos de origen a la cola",
    "compressor.add_files_first_gui": "Añade primero archivos de origen a la cola.",
    "compressor.add_folder": "Añadir carpeta",
    "compressor.added_files": "Se han añadido {count} archivo(s) a la cola",
    "compressor.batch_errors": (
        "Correctos: {completed}, Fallidos: {failed}, No más pequeños: {not_smaller}."
    ),
    "compressor.batch_notes": (
        "Lote completado: {completed}/{total} archivo(s) procesados.\n"
        "{not_smaller} salida(s) no son más pequeñas que su original."
    ),
    "compressor.batch_queue": "📋 COLA POR LOTES",
    "compressor.batch_success": (
        "Lote completado: {completed}/{total} archivo(s) procesados."
    ),
    "compressor.clear_queue": "Vaciar cola",
    "compressor.completed_with_errors": "Completado con errores",
    "compressor.completed_with_notes": "Completado con notas",
    "compressor.done": "¡Listo! {completed}/{total} archivo(s) procesados",
    "compressor.done_not_smaller": (
        "Listo: {not_smaller} salida(s) no más pequeñas que el original"
    ),
    "compressor.done_with_errors": "Listo con errores: {failed} fallidos",
    "compressor.done_with_notes": (
        "Listo, con notas: {completed}/{total} procesados, "
        "{not_smaller} no más pequeños que el original."
    ),
    "compressor.error_removing": "Error al eliminar: {error}",
    "compressor.filename_suffix": "Sufijo del nombre de archivo",
    "compressor.files_to_compress": "Archivos para comprimir:",
    "compressor.finished_with_errors": (
        "Terminado con errores. Correctos: {completed}, "
        "Fallidos: {failed}, No más pequeños: {not_smaller}"
    ),
    "compressor.folder_picker_error": (
        "No se pudo abrir el selector de carpetas:\n{error}"
    ),
    "compressor.format_label": "Formato:",
    "compressor.format_mp4_recommended": "MP4 (recomendado)",
    "compressor.include_subfolders": "Incluir subcarpetas",
    "compressor.include_subfolders_long": "Incluir subcarpetas al añadir una carpeta",
    "compressor.media_files": "Archivos multimedia",
    "compressor.no_files_remove": "No hay archivos para eliminar",
    "compressor.no_media_in_folder": (
        "No hay archivos multimedia compatibles en esa carpeta"
    ),
    "compressor.no_new_files": (
        "No se han añadido archivos multimedia nuevos compatibles"
    ),
    "compressor.output_format": "Formato de salida",
    "compressor.preset_fast": "rápida",
    "compressor.preset_medium": "media (recomendada)",
    "compressor.preset_slow": "lenta",
    "compressor.processing": "Procesando {current}/{total}: {name}",
    "compressor.processing_percent": "{percent}% | {current}/{total}: {name}",
    "compressor.processing_with_percent": (
        "Procesando {current}/{total}: {name} ({percent}%)"
    ),
    "compressor.quality_balanced": "Equilibrado (CRF 23, predeterminado)",
    "compressor.quality_highest": "Calidad máxima (CRF 19)",
    "compressor.quality_label": "Calidad:",
    "compressor.quality_name_balanced": "Equilibrada",
    "compressor.quality_name_highest": "Máxima",
    "compressor.quality_name_smaller": "Más pequeña",
    "compressor.quality_name_tiny": "Muy pequeña",
    "compressor.quality_profile": "Perfil de calidad",
    "compressor.quality_smaller": "Archivos más pequeños (CRF 26)",
    "compressor.quality_tiny": "Archivos mínimos (CRF 30)",
    "compressor.queue_cleared": "Cola vaciada",
    "compressor.removed_file": "Eliminado: {name}",
    "compressor.select_folder_media": "Selecciona una carpeta con archivos multimedia",
    "compressor.select_media_files": (
        "Selecciona los archivos multimedia para comprimir"
    ),
    "compressor.source_file": "Archivo de origen",
    "compressor.speed_label": "Velocidad:",
    "compressor.speed_preset": "Velocidad de codificación",
    "compressor.start_batch": "INICIAR LOTE",
    "compressor.suffix_label": "Sufijo:",
    # Desktop GUI shell and Hub screen.
    "gui.export_dir": "Carpeta de exportación:",
    "gui.export_picker_error": (
        "No se pudo abrir el selector de carpeta de exportación:\n{error}"
    ),
    "gui.export_placeholder": "Ruta de la carpeta de exportación...",
    "gui.ffmpeg_powered": "Impulsado por FFmpeg",
    "gui.input_video": "Vídeo de entrada:",
    "gui.select_export_directory": "Selecciona la carpeta de exportación",
    "gui.select_video_file": "Selecciona el archivo de vídeo",
    "gui.subtitle_clipper": (
        "Crea clips precisos a partir de los rangos de tiempo seleccionados"
    ),
    "gui.subtitle_compressor": "Comprime o convierte por lotes una cola de archivos",
    "gui.subtitle_hub": "Elige tu archivo multimedia y la ubicación de exportación",
    "gui.subtitle_merger": "Ordena y combina varios archivos de vídeo",
    "gui.subtitle_splitter": "Divide un vídeo en partes uniformes",
    "gui.video_placeholder": "Ruta del archivo de vídeo...",
    "gui.workspace": "ESPACIO DE TRABAJO DE VÍDEO",
    # Output path errors (src/logic/output_utils.py).
    "output.cannot_determine_writable": (
        "No se puede determinar una ubicación con permisos de escritura para: {path}"
    ),
    "output.directory_not_writable": (
        "El directorio no tiene permisos de escritura: {path}"
    ),
    "output.disk_full": "Disco lleno",
    "output.folder_not_writable": "La carpeta no tiene permisos de escritura: {path}",
    "output.os_error": "Error del sistema operativo: {error}",
    "output.permission_denied": "Permiso denegado: {path}",
    "output.readonly_filesystem": "Sistema de archivos de solo lectura: {path}",
}
