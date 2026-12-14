"""German string catalog for VideoSuite TUI.

Terminology, decided once and applied consistently:
- Tool names (Clipper, Splitter, Merger, Compressor, Hub) and the
  product name stay in English.
- "file" is always "Datei" and "folder" is always "Ordner".
- CRF and FFmpeg keep their names; "re-encode" is "neu kodieren".
- Instructions use the informal du form, matching the Spanish tú;
  status messages use neutral impersonal forms where English does.
"""

STRINGS = {
    # Common labels and messages shared by several screens/interfaces.
    "common.add_media": "Medien hinzufügen",
    "common.all_files": "alle Dateien",
    "common.browse": "Durchsuchen",
    "common.clear_all": "Alles löschen",
    "common.could_not_create_output_dir": (
        "Ausgabeordner konnte nicht erstellt werden: {error}"
    ),
    "common.completed_with_errors": "Mit Fehlern abgeschlossen",
    "common.error": "Fehler",
    "common.error_deleting": "Fehler beim Löschen: {error}",
    "common.error_detail": "Fehler: {error}",
    "common.export_complete": (
        "Export abgeschlossen: {completed}/{total} Clips in {out_dir} gespeichert"
    ),
    "common.export_finished_with_errors": (
        "Export mit Fehlern beendet: {completed}/{total} Clips "
        "in {out_dir} gespeichert ({failed} fehlgeschlagen)"
    ),
    "common.export_finished": "Export abgeschlossen!",
    "common.export_success": "Export erfolgreich abgeschlossen.",
    "common.exporting_progress": "Exportiere {completed}/{total} Clips...",
    "common.file_chooser_error": "Fehler bei der Dateiauswahl",
    "common.file_not_found_export": "Datei für den Export nicht gefunden",
    "common.folder_chooser_error": "Fehler bei der Ordnerauswahl",
    "common.load_video_first": "Lade zuerst ein Video",
    "common.media_picker_error": (
        "Die Medienauswahl konnte nicht geöffnet werden:\n{error}"
    ),
    "common.no_valid_video_hub": "Kein gültiges Eingabevideo im Hub ausgewählt.",
    "common.no_video_loaded": "Kein Video geladen",
    "common.precise_cut_reencode": "Präziser Schnitt (neu kodieren)",
    "common.precise_cut_slower": "Präziser Schnitt (langsamer)",
    "common.ready": "Bereit",
    "common.remove_selected": "Auswahl entfernen",
    "common.start_export": "EXPORT STARTEN",
    "common.starting_export": "Starte Export von {total} Clips nach {out_dir}",
    "common.success": "Erfolg",
    "common.video_files": "Videodateien",
    # Textual application shell.
    "app.ffmpeg_not_found": "ffmpeg nicht im PATH gefunden",
    "app.ffmpeg_warning": (
        "⚠️ FFmpeg-Warnung: {error}.\n"
        "Bitte installiere FFmpeg, um diese Anwendung zu nutzen."
    ),
    "app.ffprobe_not_found": "ffprobe nicht im PATH gefunden",
    "app.quit": "Beenden",
    # Command line interface (src/main.py).
    "cli.description_suffix": (
        "Videos schneiden, teilen, zusammenführen und komprimieren"
    ),
    "cli.gui_deps_missing": (
        "Fehler: GUI-Abhängigkeiten fehlen. Führe "
        "'.venv/bin/python -m pip install -r requirements.txt' aus.\n"
        "Details: {error}"
    ),
    "cli.gui_help": "Die GUI-Version starten",
    "cli.gui_launch_failed": "GUI konnte nicht gestartet werden: {error}",
    "cli.tkinter_missing": (
        "Fehler: Die GUI benötigt Tkinter, ein Systempaket, "
        "das pip nicht installieren kann.\n"
        "Fedora: sudo dnf install python3-tkinter\n"
        "Debian/Ubuntu: sudo apt install python3-tk\n"
        "Arch Linux: sudo pacman -S tk"
    ),
    "cli.tool_help": "Direkt mit dem angegebenen Tool starten",
    "cli.video_help": "Pfad zur Videodatei, die beim Start geladen wird",
    # Native dialogs and the in-app path prompt.
    "dialog.add_media_paths": "Medienpfade hinzufügen",
    "dialog.all_files": "Alle Dateien",
    "dialog.cancel": "Abbrechen",
    "dialog.enter_media_path": "Medienpfad eingeben",
    "dialog.enter_output_folder": "Ausgabeordner eingeben",
    "dialog.native_unavailable": "Native Dateiauswahl nicht verfügbar: {error}",
    "dialog.paste_instead": "⚠️ {message}. Füge stattdessen einen Pfad ein.",
    "dialog.paste_one_per_line": "Füge einen Dateipfad pro Zeile ein.",
    "dialog.paste_path_hint": (
        "Füge hier einen Pfad ein. Anführungszeichen um den Pfad sind OK."
    ),
    "dialog.select_media_file": "Mediendatei auswählen",
    "dialog.select_media_files": "Mediendateien auswählen",
    "dialog.select_output_folder": "Ausgabeordner auswählen",
    "dialog.select_video_default": "Ein Video auswählen",
    "dialog.use_path": "Pfad verwenden",
    "dialog.video_and_audio": "Video und Audio",
    # Status messages from the shared screen base.
    "status.file_not_found": "Datei nicht gefunden: {path}",
    "status.media_loaded": "{name} geladen - {duration}",
    "status.no_duration": "Mediendauer konnte nicht ermittelt werden",
    # Data table column headers.
    "table.duration": "Dauer",
    "table.end": "Ende",
    "table.path": "Pfad",
    "table.start": "Start",
    # Hub screen (TUI).
    "hub.export_placeholder": "Standardpfad (Videoordner)...",
    "hub.export_to": "📁 EXPORTIEREN NACH",
    "hub.language": "🌐 SPRACHE",
    "hub.language_auto": "Automatisch (System)",
    "hub.language_restart_note": (
        "Die Sprachänderung wird beim nächsten Start der App wirksam."
    ),
    "hub.main_media": "🎬 HAUPTMEDIUM (VIDEO/AUDIO)",
    "hub.no_media_selected": "Kein Medium ausgewählt...",
    "hub.remove": "ENTFERNEN",
    "hub.resize_note": (
        "⚠️ Hinweis: Vergrößere das Terminal vertikal, wenn sich UI-Elemente überlappen."
    ),
    "hub.select_export_folder": "Exportordner auswählen",
    "hub.select_folder": "ORDNER AUSWÄHLEN",
    "hub.select_media": "MEDIUM AUSWÄHLEN",
    "hub.select_video_or_audio": "Video oder Audio auswählen",
    # Clipper.
    "clipper.add_range": "Bereich hinzufügen",
    "clipper.auto_end_hint": (
        "Gib eine Endzeit an oder lade ein Video, um das automatische Ende zu verwenden"
    ),
    "clipper.clip_queue": "📋 CLIP-WARTESCHLANGE",
    "clipper.clip_row": "Clip #{idx}: {start} -> {end} ({duration}s)",
    "clipper.end_after_start": "Die Endzeit muss nach der Startzeit liegen.",
    "clipper.end_label": "Ende:",
    "clipper.end_placeholder": "Ende des Videos",
    "clipper.end_time": "⏱️ Endzeit",
    "clipper.invalid_time": "Ungültiges Zeitformat: {error}",
    "clipper.no_ranges_delete": "Keine Bereiche zum Löschen",
    "clipper.no_ranges_export": "Keine Bereiche zum Exportieren",
    "clipper.no_ranges_queue": "Keine Bereiche zur Warteschlange hinzugefügt.",
    "clipper.processing_clip": "Verarbeite Clip {current}/{total}...",
    "clipper.range_added": "Bereich #{idx} hinzugefügt",
    "clipper.range_deleted": "Bereich #{idx} gelöscht",
    "clipper.ranges_to_export": "Zu exportierende Bereiche:",
    "clipper.start_label": "Start:",
    "clipper.start_placeholder": "z. B. 00:01:30",
    "clipper.end_placeholder_gui": "z. B. 00:02:00",
    "clipper.start_required": "Du musst eine Startzeit angeben",
    "clipper.start_time": "⏱️ Startzeit",
    "clipper.times": "⏱️ Zeiten",
    "clipper.using_auto_end": "Automatisches Ende wird verwendet: {time}",
    # Splitter.
    "splitter.by_chunks_option": "Nach Segmenten",
    "splitter.by_time_option": "Nach Zeit",
    "splitter.chunk_count_label": "Segmentanzahl:",
    "splitter.chunk_queue": "📋 SEGMENT-WARTESCHLANGE",
    "splitter.could_not_get_duration": "Videodauer konnte nicht ermittelt werden.",
    "splitter.count_label": "🔢 Segmente insgesamt",
    "splitter.count_placeholder": "z. B. 8",
    "splitter.enter_interval": "Bitte gib ein Segmentintervall ein",
    "splitter.enter_total_chunks": "Bitte gib die Gesamtzahl der Segmente ein",
    "splitter.generate": "Segmente generieren",
    "splitter.generated_chunks": "{count} Segmente generiert",
    "splitter.generated_chunks_label": "Generierte Segmente:",
    "splitter.generated_chunks_status": "{count} Segmente generiert.",
    "splitter.getting_duration": "Videodauer wird ermittelt...",
    "splitter.interval_format": "Verwende MM:SS oder HH:MM:SS für das Intervall",
    "splitter.interval_label": "⏱️ Segmentintervall (MM:SS oder HH:MM:SS)",
    "splitter.interval_placeholder": "z. B. 10:00",
    "splitter.interval_positive": "Das Segmentintervall muss > 0 sein",
    "splitter.interval_seconds_label": "Intervall (s):",
    "splitter.invalid_input": "Ungültige Eingabe: {error}",
    "splitter.mode_by_chunks": "Modus: Nach Gesamtzahl der Segmente",
    "splitter.mode_by_time": "Modus: Nach Zeit",
    "splitter.mode_label": "🔀 Aufteilungsmodus",
    "splitter.mode_label_gui": "Aufteilungsmodus:",
    "splitter.no_chunks": "Keine Segmente generiert.",
    "splitter.no_chunks_export": "Keine Segmente zum Exportieren",
    "splitter.part_row": "Teil #{idx}: {start} -> {end} ({duration}s)",
    "splitter.processing_chunk": "Verarbeite Segment {current}/{total}...",
    "splitter.settings": "⏱️ Aufteilungseinstellungen",
    "splitter.total_chunks_positive": "Die Gesamtzahl der Segmente muss > 0 sein",
    "splitter.value_placeholder": "z. B. 60",
    # Merger.
    "merger.added_videos": "{count} Video(s) hinzugefügt",
    "merger.deleted_file": "Gelöscht: {name}",
    "merger.error_during_merge": "Fehler beim Zusammenführen: {error}",
    "merger.export_route": "📁 EXPORTPFAD",
    "merger.merge_complete": "Zusammenführen abgeschlossen! Gespeichert unter: {path}",
    "merger.merge_failed": "Zusammenführen fehlgeschlagen",
    "merger.merge_failed_gui": "Zusammenführen fehlgeschlagen!",
    "merger.merge_finished": "Zusammenführen abgeschlossen!",
    "merger.merge_success": "Zusammenführen erfolgreich abgeschlossen.",
    "merger.merging": "Videos werden zusammengeführt...",
    "merger.need_two_videos": "Du brauchst mindestens zwei Videos zum Zusammenführen",
    "merger.need_two_videos_gui": (
        "Zum Zusammenführen sind mindestens zwei Videos erforderlich."
    ),
    "merger.no_videos_delete": "Keine Videos zum Löschen",
    "merger.output_set": "Ausgabe gesetzt auf: {path}",
    "merger.path_placeholder": "Pfad...",
    "merger.queue": "📋 MERGE-WARTESCHLANGE",
    "merger.queue_cleared": "Alle Videos aus der Warteschlange entfernt",
    "merger.select_files_to_merge": "Videodateien zum Zusammenführen auswählen",
    "merger.select_folder": "Ordner auswählen",
    "merger.source_files": "📁 QUELLDATEIEN",
    "merger.start_merge": "ZUSAMMENFÜHREN STARTEN",
    "merger.use_default": "Standard verwenden",
    "merger.using_default_output": "Standardausgabe wird verwendet: {path}",
    "merger.videos_to_merge": "Zusammenzuführende Videos (Reihenfolge ist wichtig):",
    # Compressor.
    "compressor.add_files": "Dateien hinzufügen",
    "compressor.add_files_first": "Füge zuerst Quelldateien zur Warteschlange hinzu",
    "compressor.add_files_first_gui": (
        "Füge zuerst Quelldateien zur Warteschlange hinzu."
    ),
    "compressor.add_folder": "Ordner hinzufügen",
    "compressor.added_files": "{count} Datei(en) zur Warteschlange hinzugefügt",
    "compressor.batch_errors": (
        "Erfolgreich: {completed}, Fehlgeschlagen: {failed}, "
        "Nicht kleiner: {not_smaller}."
    ),
    "compressor.batch_notes": (
        "Batch abgeschlossen: {completed}/{total} Datei(en) verarbeitet.\n"
        "{not_smaller} Ausgabe(n) sind nicht kleiner als ihre Quelle."
    ),
    "compressor.batch_queue": "📋 BATCH-WARTESCHLANGE",
    "compressor.batch_success": (
        "Batch abgeschlossen: {completed}/{total} Datei(en) verarbeitet."
    ),
    "compressor.clear_queue": "Warteschlange leeren",
    "compressor.completed_with_errors": "Mit Fehlern abgeschlossen",
    "compressor.completed_with_notes": "Mit Hinweisen abgeschlossen",
    "compressor.done": "Fertig! {completed}/{total} Datei(en) verarbeitet",
    "compressor.done_not_smaller": (
        "Fertig: {not_smaller} Ausgabe(n) nicht kleiner als die Quelle"
    ),
    "compressor.done_with_errors": "Mit Fehlern fertig: {failed} fehlgeschlagen",
    "compressor.done_with_notes": (
        "Mit Hinweisen fertig: {completed}/{total} verarbeitet, "
        "{not_smaller} nicht kleiner als die Quelle."
    ),
    "compressor.error_removing": "Fehler beim Entfernen: {error}",
    "compressor.filename_suffix": "Dateinamen-Suffix",
    "compressor.files_to_compress": "Zu komprimierende Dateien:",
    "compressor.finished_with_errors": (
        "Mit Fehlern beendet. Erfolgreich: {completed}, "
        "Fehlgeschlagen: {failed}, Nicht kleiner: {not_smaller}"
    ),
    "compressor.folder_picker_error": (
        "Die Ordnerauswahl konnte nicht geöffnet werden:\n{error}"
    ),
    "compressor.format_label": "Format:",
    "compressor.format_mp4_recommended": "MP4 (empfohlen)",
    "compressor.include_subfolders": "Unterordner einbeziehen",
    "compressor.include_subfolders_long": (
        "Unterordner beim Hinzufügen eines Ordners einbeziehen"
    ),
    "compressor.media_files": "Mediendateien",
    "compressor.no_files_remove": "Keine Dateien zum Entfernen",
    "compressor.no_media_in_folder": (
        "Keine unterstützten Mediendateien in diesem Ordner"
    ),
    "compressor.no_new_files": "Keine neuen unterstützten Mediendateien hinzugefügt",
    "compressor.output_format": "Ausgabeformat",
    "compressor.preset_fast": "schnell",
    "compressor.preset_medium": "mittel (empfohlen)",
    "compressor.preset_slow": "langsam",
    "compressor.processing": "Verarbeite {current}/{total}: {name}",
    "compressor.processing_percent": "{percent}% | {current}/{total}: {name}",
    "compressor.processing_with_percent": (
        "Verarbeite {current}/{total}: {name} ({percent}%)"
    ),
    "compressor.quality_balanced": "Ausgewogen (CRF 23, Standard)",
    "compressor.quality_highest": "Höchste Qualität (CRF 19)",
    "compressor.quality_label": "Qualität:",
    "compressor.quality_name_balanced": "Ausgewogene",
    "compressor.quality_name_highest": "Höchste",
    "compressor.quality_name_smaller": "Kleinere",
    "compressor.quality_name_tiny": "Winzige",
    "compressor.quality_profile": "Qualitätsprofil",
    "compressor.quality_smaller": "Kleinere Dateien (CRF 26)",
    "compressor.quality_tiny": "Winzige Dateien (CRF 30)",
    "compressor.queue_cleared": "Warteschlange geleert",
    "compressor.removed_file": "Entfernt: {name}",
    "compressor.select_folder_media": "Ordner mit Mediendateien auswählen",
    "compressor.select_media_files": "Zu komprimierende Mediendateien auswählen",
    "compressor.source_file": "Quelldatei",
    "compressor.speed_label": "Geschwindigkeit:",
    "compressor.speed_preset": "Voreinstellung der Kodiergeschwindigkeit",
    "compressor.start_batch": "BATCH STARTEN",
    "compressor.suffix_label": "Suffix:",
    # Desktop GUI shell and Hub screen.
    "gui.export_dir": "Exportordner:",
    "gui.export_picker_error": (
        "Die Auswahl des Exportordners konnte nicht geöffnet werden:\n{error}"
    ),
    "gui.export_placeholder": "Pfad zum Exportverzeichnis...",
    "gui.ffmpeg_powered": "Angetrieben von FFmpeg",
    "gui.input_video": "Eingabevideo:",
    "gui.select_export_directory": "Exportverzeichnis auswählen",
    "gui.select_video_file": "Videodatei auswählen",
    "gui.subtitle_clipper": "Erstelle präzise Clips aus ausgewählten Zeitbereichen",
    "gui.subtitle_compressor": (
        "Komprimiere oder konvertiere eine Dateiwarteschlange im Batch"
    ),
    "gui.subtitle_hub": "Wähle deine Medien und den Exportort",
    "gui.subtitle_merger": "Ordne mehrere Videodateien an und kombiniere sie",
    "gui.subtitle_splitter": "Teile ein Video in gleichmäßige Teile",
    "gui.video_placeholder": "Pfad zur Videodatei...",
    "gui.workspace": "VIDEO-ARBEITSBEREICH",
    # Output path errors (src/logic/output_utils.py).
    "output.cannot_determine_writable": (
        "Kein beschreibbarer Speicherort bestimmbar für: {path}"
    ),
    "output.directory_not_writable": "Verzeichnis nicht beschreibbar: {path}",
    "output.disk_full": "Datenträger voll",
    "output.folder_not_writable": "Ordner nicht beschreibbar: {path}",
    "output.os_error": "Systemfehler: {error}",
    "output.permission_denied": "Zugriff verweigert: {path}",
    "output.readonly_filesystem": "Schreibgeschütztes Dateisystem: {path}",
}
