"""Italian string catalog for VideoSuite TUI.

Terminology, decided once and applied consistently:
- Tool names (Clipper, Splitter, Merger, Compressor, Hub) and the
  product name stay in English.
- "file" is always "file" and "folder" is always "cartella".
- CRF and FFmpeg keep their names; "re-encode" is "ricodifica".
- Instructions use the tu form, matching the Spanish tú; status
  messages use neutral impersonal forms where English does.
"""

STRINGS = {
    # Common labels and messages shared by several screens/interfaces.
    "common.add_media": "Aggiungi file multimediali",
    "common.all_files": "tutti i file",
    "common.browse": "Sfoglia",
    "common.clear_all": "Cancella tutto",
    "common.could_not_create_output_dir": (
        "Impossibile creare la cartella di output: {error}"
    ),
    "common.completed_with_errors": "Completato con errori",
    "common.error": "Errore",
    "common.error_deleting": "Errore durante l’eliminazione: {error}",
    "common.error_detail": "Errore: {error}",
    "common.export_complete": (
        "Esportazione completa: {completed}/{total} clip salvati in {out_dir}"
    ),
    "common.export_finished_with_errors": (
        "Esportazione completata con errori: {completed}/{total} clip "
        "salvati in {out_dir} ({failed} non riuscite)"
    ),
    "common.export_finished": "Esportazione terminata!",
    "common.export_success": "Esportazione completata correttamente.",
    "common.exporting_progress": "Esportazione di {completed}/{total} clip...",
    "common.file_chooser_error": "Errore del selettore di file",
    "common.file_not_found_export": "File non trovato per l’esportazione",
    "common.folder_chooser_error": "Errore del selettore di cartelle",
    "common.load_video_first": "Carica prima un video",
    "common.media_picker_error": (
        "Impossibile aprire il selettore di file multimediali:\n{error}"
    ),
    "common.no_valid_video_hub": ("Nessun video di input valido selezionato nell’Hub."),
    "common.no_video_loaded": "Nessun video caricato",
    "common.precise_cut_reencode": "Taglio preciso (ricodifica)",
    "common.precise_cut_slower": "Taglio preciso (più lento)",
    "common.ready": "Pronto",
    "common.remove_selected": "Rimuovi selezionati",
    "common.start_export": "AVVIA ESPORTAZIONE",
    "common.starting_export": "Avvio dell’esportazione di {total} clip in {out_dir}",
    "common.success": "Successo",
    "common.video_files": "File video",
    # Textual application shell.
    "app.ffmpeg_not_found": "ffmpeg non trovato nel PATH",
    "app.ffmpeg_warning": (
        "⚠️ Avviso FFmpeg: {error}.\nInstalla FFmpeg per usare questa applicazione."
    ),
    "app.ffprobe_not_found": "ffprobe non trovato nel PATH",
    "app.quit": "Esci",
    # Command line interface (src/main.py).
    "cli.description_suffix": "Ritaglia, dividi, unisci e comprimi video",
    "cli.gui_deps_missing": (
        "Errore: mancano le dipendenze dell’interfaccia grafica. Esegui "
        "'.venv/bin/python -m pip install -r requirements.txt'.\n"
        "Dettagli: {error}"
    ),
    "cli.gui_help": "Avvia la versione con interfaccia grafica",
    "cli.gui_launch_failed": "Impossibile avviare l’interfaccia grafica: {error}",
    "cli.tkinter_missing": (
        "Errore: l’interfaccia grafica richiede Tkinter, un pacchetto "
        "di sistema che pip non può installare.\n"
        "Fedora: sudo dnf install python3-tkinter\n"
        "Debian/Ubuntu: sudo apt install python3-tk\n"
        "Arch Linux: sudo pacman -S tk"
    ),
    "cli.tool_help": "Avvia direttamente nello strumento indicato",
    "cli.video_help": "Percorso del file video da caricare all’avvio",
    # Native dialogs and the in-app path prompt.
    "dialog.add_media_paths": "Aggiungi percorsi multimediali",
    "dialog.all_files": "Tutti i file",
    "dialog.cancel": "Annulla",
    "dialog.enter_media_path": "Inserisci il percorso del file",
    "dialog.enter_output_folder": "Inserisci la cartella di output",
    "dialog.native_unavailable": "Selettore di file nativo non disponibile: {error}",
    "dialog.paste_instead": "⚠️ {message}. Incolla invece un percorso.",
    "dialog.paste_one_per_line": "Incolla un percorso di file per riga.",
    "dialog.paste_path_hint": (
        "Incolla un percorso qui. Le virgolette intorno al percorso sono accettate."
    ),
    "dialog.select_media_file": "Seleziona un file multimediale",
    "dialog.select_media_files": "Seleziona file multimediali",
    "dialog.select_output_folder": "Seleziona la cartella di output",
    "dialog.select_video_default": "Seleziona un video",
    "dialog.use_path": "Usa percorso",
    "dialog.video_and_audio": "Video e audio",
    # Status messages from the shared screen base.
    "status.file_not_found": "File non trovato: {path}",
    "status.media_loaded": "{name} caricato - {duration}",
    "status.no_duration": "Impossibile ottenere la durata del file multimediale",
    # Data table column headers.
    "table.duration": "Durata",
    "table.end": "Fine",
    "table.path": "Percorso",
    "table.start": "Inizio",
    # Hub screen (TUI).
    "hub.export_placeholder": "Percorso predefinito (cartella del video)...",
    "hub.export_to": "📁 ESPORTA IN",
    "hub.language": "🌐 LINGUA",
    "hub.language_auto": "Automatica (sistema)",
    "hub.language_restart_note": (
        "Il cambio di lingua verrà applicato al prossimo avvio dell'applicazione."
    ),
    "hub.main_media": "🎬 FILE PRINCIPALE (VIDEO/AUDIO)",
    "hub.no_media_selected": "Nessun file selezionato...",
    "hub.remove": "RIMUOVI",
    "hub.resize_note": (
        "⚠️ Nota: ridimensiona il terminale in verticale se gli elementi "
        "dell’interfaccia si sovrappongono."
    ),
    "hub.select_export_folder": "Seleziona la cartella di esportazione",
    "hub.select_folder": "SELEZIONA CARTELLA",
    "hub.select_media": "SELEZIONA FILE",
    "hub.select_video_or_audio": "Seleziona un video o un audio",
    # Clipper.
    "clipper.add_range": "Aggiungi intervallo",
    "clipper.auto_end_hint": (
        "Indica un tempo di fine o carica un video per usare la fine automatica"
    ),
    "clipper.clip_queue": "📋 CODA DEI CLIP",
    "clipper.clip_row": "Clip #{idx}: {start} -> {end} ({duration}s)",
    "clipper.end_after_start": (
        "Il tempo di fine deve essere successivo a quello di inizio."
    ),
    "clipper.end_label": "Fine:",
    "clipper.end_placeholder": "Fine del video",
    "clipper.end_time": "⏱️ Tempo di fine",
    "clipper.invalid_time": "Formato del tempo non valido: {error}",
    "clipper.no_ranges_delete": "Nessun intervallo da eliminare",
    "clipper.no_ranges_export": "Nessun intervallo da esportare",
    "clipper.no_ranges_queue": "Nessun intervallo aggiunto alla coda.",
    "clipper.processing_clip": "Elaborazione del clip {current}/{total}...",
    "clipper.range_added": "Intervallo #{idx} aggiunto",
    "clipper.range_deleted": "Intervallo #{idx} eliminato",
    "clipper.ranges_to_export": "Intervalli da esportare:",
    "clipper.start_label": "Inizio:",
    "clipper.start_placeholder": "es. 00:01:30",
    "clipper.end_placeholder_gui": "es. 00:02:00",
    "clipper.start_required": "Devi indicare il tempo di inizio",
    "clipper.start_time": "⏱️ Tempo di inizio",
    "clipper.times": "⏱️ Tempi",
    "clipper.using_auto_end": "Fine automatica in uso: {time}",
    # Splitter.
    "splitter.by_chunks_option": "Per segmenti",
    "splitter.by_time_option": "Per tempo",
    "splitter.chunk_count_label": "Numero di segmenti:",
    "splitter.chunk_queue": "📋 CODA DEI SEGMENTI",
    "splitter.could_not_get_duration": "Impossibile ottenere la durata del video.",
    "splitter.count_label": "🔢 Segmenti totali",
    "splitter.count_placeholder": "es. 8",
    "splitter.enter_interval": "Inserisci un intervallo di segmento",
    "splitter.enter_total_chunks": "Inserisci il numero totale di segmenti",
    "splitter.generate": "Genera segmenti",
    "splitter.generated_chunks": "{count} segmenti generati",
    "splitter.generated_chunks_label": "Segmenti generati:",
    "splitter.generated_chunks_status": "{count} segmenti generati.",
    "splitter.getting_duration": "Recupero della durata del video...",
    "splitter.interval_format": "Usa MM:SS o HH:MM:SS per l’intervallo",
    "splitter.interval_label": "⏱️ Intervallo di segmento (MM:SS o HH:MM:SS)",
    "splitter.interval_placeholder": "es. 10:00",
    "splitter.interval_positive": "L’intervallo di segmento deve essere > 0",
    "splitter.interval_seconds_label": "Intervallo (s):",
    "splitter.invalid_input": "Input non valido: {error}",
    "splitter.mode_by_chunks": "Modalità: per numero totale di segmenti",
    "splitter.mode_by_time": "Modalità: per tempo",
    "splitter.mode_label": "🔀 Modalità di divisione",
    "splitter.mode_label_gui": "Modalità di divisione:",
    "splitter.no_chunks": "Nessun segmento generato.",
    "splitter.no_chunks_export": "Nessun segmento da esportare",
    "splitter.part_row": "Parte #{idx}: {start} -> {end} ({duration}s)",
    "splitter.processing_chunk": "Elaborazione del segmento {current}/{total}...",
    "splitter.settings": "⏱️ Impostazioni di divisione",
    "splitter.total_chunks_positive": "Il numero totale di segmenti deve essere > 0",
    "splitter.value_placeholder": "es. 60",
    # Merger.
    "merger.added_videos": "Aggiunti {count} video",
    "merger.deleted_file": "Eliminato: {name}",
    "merger.error_during_merge": "Errore durante l’unione: {error}",
    "merger.export_route": "📁 PERCORSO DI ESPORTAZIONE",
    "merger.merge_complete": "Unione completa! Salvato in: {path}",
    "merger.merge_failed": "Unione non riuscita",
    "merger.merge_failed_gui": "Unione non riuscita!",
    "merger.merge_finished": "Unione terminata!",
    "merger.merge_success": "Unione completata correttamente.",
    "merger.merging": "Unione dei video in corso...",
    "merger.need_two_videos": "Servono almeno due video per unire",
    "merger.need_two_videos_gui": "Per unire servono almeno due video.",
    "merger.no_videos_delete": "Nessun video da eliminare",
    "merger.output_set": "Output impostato su: {path}",
    "merger.path_placeholder": "Percorso...",
    "merger.queue": "📋 CODA DI UNIONE",
    "merger.queue_cleared": "Tutti i video sono stati rimossi dalla coda",
    "merger.select_files_to_merge": "Seleziona i file video da unire",
    "merger.select_folder": "Seleziona cartella",
    "merger.source_files": "📁 FILE DI ORIGINE",
    "merger.start_merge": "AVVIA UNIONE",
    "merger.use_default": "Usa predefinito",
    "merger.using_default_output": "Output predefinito in uso: {path}",
    "merger.videos_to_merge": "Video da unire (l’ordine conta):",
    # Compressor.
    "compressor.add_files": "Aggiungi file",
    "compressor.add_files_first": "Aggiungi prima i file di origine alla coda",
    "compressor.add_files_first_gui": "Aggiungi prima i file di origine alla coda.",
    "compressor.add_folder": "Aggiungi cartella",
    "compressor.added_files": "Aggiunti {count} file alla coda",
    "compressor.batch_errors": (
        "Riusciti: {completed}, Non riusciti: {failed}, Non più piccoli: {not_smaller}."
    ),
    "compressor.batch_notes": (
        "Lotto completato: {completed}/{total} file elaborati.\n"
        "{not_smaller} output non sono più piccoli dell’originale."
    ),
    "compressor.batch_queue": "📋 CODA DEL LOTTO",
    "compressor.batch_success": "Lotto completato: {completed}/{total} file elaborati.",
    "compressor.clear_queue": "Svuota coda",
    "compressor.completed_with_errors": "Completato con errori",
    "compressor.completed_with_notes": "Completato con note",
    "compressor.done": "Fatto! {completed}/{total} file elaborati",
    "compressor.done_not_smaller": (
        "Fatto: {not_smaller} output non più piccoli dell’originale"
    ),
    "compressor.done_with_errors": "Fatto con errori: {failed} non riusciti",
    "compressor.done_with_notes": (
        "Fatto, con note: {completed}/{total} elaborati, "
        "{not_smaller} non più piccoli dell’originale."
    ),
    "compressor.error_removing": "Errore durante la rimozione: {error}",
    "compressor.filename_suffix": "Suffisso del nome file",
    "compressor.files_to_compress": "File da comprimere:",
    "compressor.finished_with_errors": (
        "Terminato con errori. Riusciti: {completed}, "
        "Non riusciti: {failed}, Non più piccoli: {not_smaller}"
    ),
    "compressor.folder_picker_error": (
        "Impossibile aprire il selettore di cartelle:\n{error}"
    ),
    "compressor.format_label": "Formato:",
    "compressor.format_mp4_recommended": "MP4 (consigliato)",
    "compressor.include_subfolders": "Includi sottocartelle",
    "compressor.include_subfolders_long": (
        "Includi le sottocartelle quando aggiungi una cartella"
    ),
    "compressor.media_files": "File multimediali",
    "compressor.no_files_remove": "Nessun file da rimuovere",
    "compressor.no_media_in_folder": (
        "Nessun file multimediale supportato in quella cartella"
    ),
    "compressor.no_new_files": "Nessun nuovo file multimediale supportato aggiunto",
    "compressor.output_format": "Formato di output",
    "compressor.preset_fast": "veloce",
    "compressor.preset_medium": "media (consigliata)",
    "compressor.preset_slow": "lenta",
    "compressor.processing": "Elaborazione di {current}/{total}: {name}",
    "compressor.processing_percent": "{percent}% | {current}/{total}: {name}",
    "compressor.processing_with_percent": (
        "Elaborazione di {current}/{total}: {name} ({percent}%)"
    ),
    "compressor.quality_balanced": "Bilanciata (CRF 23, predefinita)",
    "compressor.quality_highest": "Qualità massima (CRF 19)",
    "compressor.quality_label": "Qualità:",
    "compressor.quality_name_balanced": "Bilanciata",
    "compressor.quality_name_highest": "Massima",
    "compressor.quality_name_smaller": "Più piccola",
    "compressor.quality_name_tiny": "Piccolissima",
    "compressor.quality_profile": "Profilo di qualità",
    "compressor.quality_smaller": "File più piccoli (CRF 26)",
    "compressor.quality_tiny": "File piccolissimi (CRF 30)",
    "compressor.queue_cleared": "Coda svuotata",
    "compressor.removed_file": "Rimosso: {name}",
    "compressor.select_folder_media": "Seleziona una cartella con file multimediali",
    "compressor.select_media_files": "Seleziona i file multimediali da comprimere",
    "compressor.source_file": "File di origine",
    "compressor.speed_label": "Velocità:",
    "compressor.speed_preset": "Velocità di codifica preimpostata",
    "compressor.start_batch": "AVVIA LOTTO",
    "compressor.suffix_label": "Suffisso:",
    # Desktop GUI shell and Hub screen.
    "gui.export_dir": "Cartella di esportazione:",
    "gui.export_picker_error": (
        "Impossibile aprire il selettore della cartella di esportazione:\n{error}"
    ),
    "gui.export_placeholder": "Percorso della cartella di esportazione...",
    "gui.ffmpeg_powered": "Basato su FFmpeg",
    "gui.input_video": "Video di input:",
    "gui.select_export_directory": "Seleziona la cartella di esportazione",
    "gui.select_video_file": "Seleziona il file video",
    "gui.subtitle_clipper": "Crea clip precisi dagli intervalli di tempo selezionati",
    "gui.subtitle_compressor": "Comprimi o converti in lotto una coda di file",
    "gui.subtitle_hub": "Scegli il file multimediale e la posizione di esportazione",
    "gui.subtitle_merger": "Disponi e combina più file video",
    "gui.subtitle_splitter": "Dividi un video in parti uniformi",
    "gui.video_placeholder": "Percorso del file video...",
    "gui.workspace": "AREA DI LAVORO VIDEO",
    # Output path errors (src/logic/output_utils.py).
    "output.cannot_determine_writable": (
        "Impossibile determinare una posizione scrivibile per: {path}"
    ),
    "output.directory_not_writable": "Cartella non scrivibile: {path}",
    "output.disk_full": "Disco pieno",
    "output.folder_not_writable": "Cartella non scrivibile: {path}",
    "output.os_error": "Errore di sistema: {error}",
    "output.permission_denied": "Autorizzazione negata: {path}",
    "output.readonly_filesystem": "File system di sola lettura: {path}",
}
