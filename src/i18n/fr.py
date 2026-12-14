"""French string catalog for VideoSuite TUI.

Terminology, decided once and applied consistently:
- Tool names (Clipper, Splitter, Merger, Compressor, Hub) and the
  product name stay in English.
- "file" is always "fichier" and "folder" is always "dossier".
- CRF and FFmpeg keep their names; "re-encode" is "réencodage".
- Instructions use the tu form, matching the Spanish tú; status
  messages use neutral impersonal forms where English does.
- Punctuation: a no-break space precedes ":", "!", "?" and "%" in
  sentences and labels, per French typographic convention. It is
  written as an explicit escape in the literals below so it stays
  visible in the source. Colons inside time formats, paths and
  shell commands are left untouched.
"""

STRINGS = {
    # Common labels and messages shared by several screens/interfaces.
    "common.add_media": "Ajouter des médias",
    "common.all_files": "tous les fichiers",
    "common.browse": "Parcourir",
    "common.clear_all": "Tout effacer",
    "common.could_not_create_output_dir": (
        "Impossible de créer le dossier de sortie\u00a0: {error}"
    ),
    "common.completed_with_errors": "Terminé avec des erreurs",
    "common.error": "Erreur",
    "common.error_deleting": "Erreur lors de la suppression\u00a0: {error}",
    "common.error_detail": "Erreur\u00a0: {error}",
    "common.export_complete": (
        "Exportation terminée\u00a0: {completed}/{total} clips enregistrés "
        "dans {out_dir}"
    ),
    "common.export_finished_with_errors": (
        "Exportation terminée avec des erreurs\u00a0: "
        "{completed}/{total} clips enregistrés dans {out_dir} ({failed} en échec)"
    ),
    "common.export_finished": "Exportation terminée\u00a0!",
    "common.export_success": "Exportation terminée avec succès.",
    "common.exporting_progress": "Exportation de {completed}/{total} clips...",
    "common.file_chooser_error": "Erreur du sélecteur de fichiers",
    "common.file_not_found_export": "Fichier introuvable pour l’exportation",
    "common.folder_chooser_error": "Erreur du sélecteur de dossiers",
    "common.load_video_first": "Charge d’abord une vidéo",
    "common.media_picker_error": (
        "Impossible d’ouvrir le sélecteur de médias\u00a0:\n{error}"
    ),
    "common.no_valid_video_hub": (
        "Aucune vidéo d’entrée valide sélectionnée dans le Hub."
    ),
    "common.no_video_loaded": "Aucune vidéo chargée",
    "common.precise_cut_reencode": "Coupe précise (réencodage)",
    "common.precise_cut_slower": "Coupe précise (plus lente)",
    "common.ready": "Prêt",
    "common.remove_selected": "Retirer la sélection",
    "common.start_export": "LANCER L’EXPORTATION",
    "common.starting_export": (
        "Démarrage de l’exportation de {total} clips vers {out_dir}"
    ),
    "common.success": "Succès",
    "common.video_files": "Fichiers vidéo",
    # Textual application shell.
    "app.ffmpeg_not_found": "ffmpeg introuvable dans le PATH",
    "app.ffmpeg_warning": (
        "⚠️ Avertissement FFmpeg\u00a0: {error}.\n"
        "Installe FFmpeg pour utiliser cette application."
    ),
    "app.ffprobe_not_found": "ffprobe introuvable dans le PATH",
    "app.quit": "Quitter",
    # Command line interface (src/main.py).
    "cli.description_suffix": "Découper, diviser, fusionner et compresser des vidéos",
    "cli.gui_deps_missing": (
        "Erreur\u00a0: les dépendances de l’interface graphique sont manquantes. "
        "Exécute '.venv/bin/python -m pip install -r requirements.txt'.\n"
        "Détails\u00a0: {error}"
    ),
    "cli.gui_help": "Lancer la version avec interface graphique",
    "cli.gui_launch_failed": (
        "Échec du lancement de l’interface graphique\u00a0: {error}"
    ),
    "cli.tkinter_missing": (
        "Erreur\u00a0: l’interface graphique nécessite Tkinter, un paquet "
        "système que pip ne peut pas installer.\n"
        "Fedora: sudo dnf install python3-tkinter\n"
        "Debian/Ubuntu: sudo apt install python3-tk\n"
        "Arch Linux: sudo pacman -S tk"
    ),
    "cli.tool_help": "Démarrer directement dans l’outil indiqué",
    "cli.video_help": "Chemin du fichier vidéo à charger au démarrage",
    # Native dialogs and the in-app path prompt.
    "dialog.add_media_paths": "Ajouter des chemins de médias",
    "dialog.all_files": "Tous les fichiers",
    "dialog.cancel": "Annuler",
    "dialog.enter_media_path": "Saisis le chemin du média",
    "dialog.enter_output_folder": "Saisis le dossier de sortie",
    "dialog.native_unavailable": (
        "Sélecteur de fichiers natif indisponible\u00a0: {error}"
    ),
    "dialog.paste_instead": "⚠️ {message}. Colle un chemin à la place.",
    "dialog.paste_one_per_line": "Colle un chemin de fichier par ligne.",
    "dialog.paste_path_hint": (
        "Colle un chemin ici. Les guillemets autour du chemin sont acceptés."
    ),
    "dialog.select_media_file": "Sélectionne un fichier multimédia",
    "dialog.select_media_files": "Sélectionne des fichiers multimédias",
    "dialog.select_output_folder": "Sélectionne le dossier de sortie",
    "dialog.select_video_default": "Sélectionne une vidéo",
    "dialog.use_path": "Utiliser le chemin",
    "dialog.video_and_audio": "Vidéo et audio",
    # Status messages from the shared screen base.
    "status.file_not_found": "Fichier introuvable\u00a0: {path}",
    "status.media_loaded": "{name} chargé - {duration}",
    "status.no_duration": "Impossible d’obtenir la durée du média",
    # Data table column headers.
    "table.duration": "Durée",
    "table.end": "Fin",
    "table.path": "Chemin",
    "table.start": "Début",
    # Hub screen (TUI).
    "hub.export_placeholder": "Chemin par défaut (dossier de la vidéo)...",
    "hub.export_to": "📁 EXPORTER VERS",
    "hub.language": "🌐 LANGUE",
    "hub.language_auto": "Automatique (système)",
    "hub.language_restart_note": (
        "Le changement de langue s'appliquera au prochain démarrage de l'application."
    ),
    "hub.main_media": "🎬 MÉDIA PRINCIPAL (VIDÉO/AUDIO)",
    "hub.no_media_selected": "Aucun média sélectionné...",
    "hub.remove": "RETIRER",
    "hub.resize_note": (
        "⚠️ Remarque\u00a0: redimensionne le terminal à la verticale si les "
        "éléments de l’interface se chevauchent."
    ),
    "hub.select_export_folder": "Sélectionne le dossier d’exportation",
    "hub.select_folder": "SÉLECTIONNER UN DOSSIER",
    "hub.select_media": "SÉLECTIONNER UN MÉDIA",
    "hub.select_video_or_audio": "Sélectionne une vidéo ou un audio",
    # Clipper.
    "clipper.add_range": "Ajouter une plage",
    "clipper.auto_end_hint": (
        "Indique une heure de fin ou charge une vidéo pour utiliser la fin automatique"
    ),
    "clipper.clip_queue": "📋 FILE DE CLIPS",
    "clipper.clip_row": "Clip #{idx}\u00a0: {start} -> {end} ({duration}s)",
    "clipper.end_after_start": (
        "L’heure de fin doit être postérieure à l’heure de début."
    ),
    "clipper.end_label": "Fin\u00a0:",
    "clipper.end_placeholder": "Fin de la vidéo",
    "clipper.end_time": "⏱️ Heure de fin",
    "clipper.invalid_time": "Format d’heure invalide\u00a0: {error}",
    "clipper.no_ranges_delete": "Aucune plage à supprimer",
    "clipper.no_ranges_export": "Aucune plage à exporter",
    "clipper.no_ranges_queue": "Aucune plage ajoutée à la file.",
    "clipper.processing_clip": "Traitement du clip {current}/{total}...",
    "clipper.range_added": "Plage #{idx} ajoutée",
    "clipper.range_deleted": "Plage #{idx} supprimée",
    "clipper.ranges_to_export": "Plages à exporter\u00a0:",
    "clipper.start_label": "Début\u00a0:",
    "clipper.start_placeholder": "ex. 00:01:30",
    "clipper.end_placeholder_gui": "ex. 00:02:00",
    "clipper.start_required": "Tu dois indiquer une heure de début",
    "clipper.start_time": "⏱️ Heure de début",
    "clipper.times": "⏱️ Horaires",
    "clipper.using_auto_end": "Utilisation de la fin automatique\u00a0: {time}",
    # Splitter.
    "splitter.by_chunks_option": "Par segments",
    "splitter.by_time_option": "Par durée",
    "splitter.chunk_count_label": "Nombre de segments\u00a0:",
    "splitter.chunk_queue": "📋 FILE DE SEGMENTS",
    "splitter.could_not_get_duration": "Impossible d’obtenir la durée de la vidéo.",
    "splitter.count_label": "🔢 Nombre total de segments",
    "splitter.count_placeholder": "ex. 8",
    "splitter.enter_interval": "Saisis un intervalle de segment",
    "splitter.enter_total_chunks": "Saisis le nombre total de segments",
    "splitter.generate": "Générer les segments",
    "splitter.generated_chunks": "{count} segments générés",
    "splitter.generated_chunks_label": "Segments générés\u00a0:",
    "splitter.generated_chunks_status": "{count} segments générés.",
    "splitter.getting_duration": "Obtention de la durée de la vidéo...",
    "splitter.interval_format": "Utilise MM:SS ou HH:MM:SS pour l’intervalle",
    "splitter.interval_label": "⏱️ Intervalle de segment (MM:SS ou HH:MM:SS)",
    "splitter.interval_placeholder": "ex. 10:00",
    "splitter.interval_positive": "L’intervalle de segment doit être > 0",
    "splitter.interval_seconds_label": "Intervalle (s)\u00a0:",
    "splitter.invalid_input": "Saisie invalide\u00a0: {error}",
    "splitter.mode_by_chunks": "Mode\u00a0: par nombre total de segments",
    "splitter.mode_by_time": "Mode\u00a0: par durée",
    "splitter.mode_label": "🔀 Mode de division",
    "splitter.mode_label_gui": "Mode de division\u00a0:",
    "splitter.no_chunks": "Aucun segment généré.",
    "splitter.no_chunks_export": "Aucun segment à exporter",
    "splitter.part_row": "Partie #{idx}\u00a0: {start} -> {end} ({duration}s)",
    "splitter.processing_chunk": "Traitement du segment {current}/{total}...",
    "splitter.settings": "⏱️ Paramètres de division",
    "splitter.total_chunks_positive": "Le nombre total de segments doit être > 0",
    "splitter.value_placeholder": "ex. 60",
    # Merger.
    "merger.added_videos": "{count} vidéo(s) ajoutée(s)",
    "merger.deleted_file": "Supprimé\u00a0: {name}",
    "merger.error_during_merge": "Erreur pendant la fusion\u00a0: {error}",
    "merger.export_route": "📁 DOSSIER D’EXPORTATION",
    "merger.merge_complete": "Fusion terminée\u00a0! Enregistré dans\u00a0: {path}",
    "merger.merge_failed": "Échec de la fusion",
    "merger.merge_failed_gui": "Échec de la fusion\u00a0!",
    "merger.merge_finished": "Fusion terminée\u00a0!",
    "merger.merge_success": "Fusion terminée avec succès.",
    "merger.merging": "Fusion des vidéos...",
    "merger.need_two_videos": "Il te faut au moins deux vidéos pour fusionner",
    "merger.need_two_videos_gui": "Au moins deux vidéos sont requises pour fusionner.",
    "merger.no_videos_delete": "Aucune vidéo à supprimer",
    "merger.output_set": "Sortie définie sur\u00a0: {path}",
    "merger.path_placeholder": "Chemin...",
    "merger.queue": "📋 FILE DE FUSION",
    "merger.queue_cleared": "Toutes les vidéos ont été retirées de la file",
    "merger.select_files_to_merge": "Sélectionne les fichiers vidéo à fusionner",
    "merger.select_folder": "Sélectionner un dossier",
    "merger.source_files": "📁 FICHIERS SOURCE",
    "merger.start_merge": "LANCER LA FUSION",
    "merger.use_default": "Utiliser la valeur par défaut",
    "merger.using_default_output": "Utilisation de la sortie par défaut\u00a0: {path}",
    "merger.videos_to_merge": "Vidéos à fusionner (l’ordre compte)\u00a0:",
    # Compressor.
    "compressor.add_files": "Ajouter des fichiers",
    "compressor.add_files_first": "Ajoute d’abord des fichiers source à la file",
    "compressor.add_files_first_gui": "Ajoute d’abord des fichiers source à la file.",
    "compressor.add_folder": "Ajouter un dossier",
    "compressor.added_files": "{count} fichier(s) ajouté(s) à la file",
    "compressor.batch_errors": (
        "Réussis\u00a0: {completed}, Échoués\u00a0: {failed}, "
        "Pas plus petits\u00a0: {not_smaller}."
    ),
    "compressor.batch_notes": (
        "Lot terminé\u00a0: {completed}/{total} fichier(s) traité(s).\n"
        "{not_smaller} sortie(s) ne sont pas plus petites que leur source."
    ),
    "compressor.batch_queue": "📋 FILE PAR LOTS",
    "compressor.batch_success": (
        "Lot terminé\u00a0: {completed}/{total} fichier(s) traité(s)."
    ),
    "compressor.clear_queue": "Vider la file",
    "compressor.completed_with_errors": "Terminé avec des erreurs",
    "compressor.completed_with_notes": "Terminé avec des remarques",
    "compressor.done": "Terminé\u00a0! {completed}/{total} fichier(s) traité(s)",
    "compressor.done_not_smaller": (
        "Terminé\u00a0: {not_smaller} sortie(s) pas plus petites que la source"
    ),
    "compressor.done_with_errors": "Terminé avec des erreurs\u00a0: {failed} échoué(s)",
    "compressor.done_with_notes": (
        "Terminé, avec des remarques\u00a0: {completed}/{total} traités, "
        "{not_smaller} pas plus petits que la source."
    ),
    "compressor.error_removing": "Erreur lors du retrait\u00a0: {error}",
    "compressor.filename_suffix": "Suffixe du nom de fichier",
    "compressor.files_to_compress": "Fichiers à compresser\u00a0:",
    "compressor.finished_with_errors": (
        "Terminé avec des erreurs. Réussis\u00a0: {completed}, "
        "Échoués\u00a0: {failed}, Pas plus petits\u00a0: {not_smaller}"
    ),
    "compressor.folder_picker_error": (
        "Impossible d’ouvrir le sélecteur de dossiers\u00a0:\n{error}"
    ),
    "compressor.format_label": "Format\u00a0:",
    "compressor.format_mp4_recommended": "MP4 (recommandé)",
    "compressor.include_subfolders": "Inclure les sous-dossiers",
    "compressor.include_subfolders_long": (
        "Inclure les sous-dossiers lors de l’ajout d’un dossier"
    ),
    "compressor.media_files": "Fichiers multimédias",
    "compressor.no_files_remove": "Aucun fichier à retirer",
    "compressor.no_media_in_folder": (
        "Aucun fichier multimédia pris en charge dans ce dossier"
    ),
    "compressor.no_new_files": "Aucun nouveau fichier multimédia pris en charge ajouté",
    "compressor.output_format": "Format de sortie",
    "compressor.preset_fast": "rapide",
    "compressor.preset_medium": "moyen (recommandé)",
    "compressor.preset_slow": "lent",
    "compressor.processing": "Traitement de {current}/{total}\u00a0: {name}",
    "compressor.processing_percent": (
        "{percent}\u00a0% | {current}/{total}\u00a0: {name}"
    ),
    "compressor.processing_with_percent": (
        "Traitement de {current}/{total}\u00a0: {name} ({percent}\u00a0%)"
    ),
    "compressor.quality_balanced": "Équilibrée (CRF 23, par défaut)",
    "compressor.quality_highest": "Qualité maximale (CRF 19)",
    "compressor.quality_label": "Qualité\u00a0:",
    "compressor.quality_name_balanced": "Équilibrée",
    "compressor.quality_name_highest": "Maximale",
    "compressor.quality_name_smaller": "Plus petite",
    "compressor.quality_name_tiny": "Très petite",
    "compressor.quality_profile": "Profil de qualité",
    "compressor.quality_smaller": "Fichiers plus petits (CRF 26)",
    "compressor.quality_tiny": "Fichiers très petits (CRF 30)",
    "compressor.queue_cleared": "File vidée",
    "compressor.removed_file": "Retiré\u00a0: {name}",
    "compressor.select_folder_media": (
        "Sélectionne un dossier contenant des fichiers multimédias"
    ),
    "compressor.select_media_files": (
        "Sélectionne les fichiers multimédias à compresser"
    ),
    "compressor.source_file": "Fichier source",
    "compressor.speed_label": "Vitesse\u00a0:",
    "compressor.speed_preset": "Préréglage de vitesse d’encodage",
    "compressor.start_batch": "LANCER LE LOT",
    "compressor.suffix_label": "Suffixe\u00a0:",
    # Desktop GUI shell and Hub screen.
    "gui.export_dir": "Dossier d’exportation\u00a0:",
    "gui.export_picker_error": (
        "Impossible d’ouvrir le sélecteur de dossier d’exportation\u00a0:\n{error}"
    ),
    "gui.export_placeholder": "Chemin du dossier d’exportation...",
    "gui.ffmpeg_powered": "Propulsé par FFmpeg",
    "gui.input_video": "Vidéo d’entrée\u00a0:",
    "gui.select_export_directory": "Sélectionne le dossier d’exportation",
    "gui.select_video_file": "Sélectionne le fichier vidéo",
    "gui.subtitle_clipper": (
        "Crée des clips précis à partir des plages de temps sélectionnées"
    ),
    "gui.subtitle_compressor": "Compresse ou convertis par lots une file de fichiers",
    "gui.subtitle_hub": "Choisis ton média et l’emplacement d’exportation",
    "gui.subtitle_merger": "Organise et combine plusieurs fichiers vidéo",
    "gui.subtitle_splitter": "Divise une vidéo en parties uniformes",
    "gui.video_placeholder": "Chemin du fichier vidéo...",
    "gui.workspace": "ESPACE DE TRAVAIL VIDÉO",
    # Output path errors (src/logic/output_utils.py).
    "output.cannot_determine_writable": (
        "Impossible de déterminer un emplacement "
        "accessible en écriture pour\u00a0: {path}"
    ),
    "output.directory_not_writable": (
        "Répertoire non accessible en écriture\u00a0: {path}"
    ),
    "output.disk_full": "Disque plein",
    "output.folder_not_writable": "Dossier non accessible en écriture\u00a0: {path}",
    "output.os_error": "Erreur système\u00a0: {error}",
    "output.permission_denied": "Autorisation refusée\u00a0: {path}",
    "output.readonly_filesystem": "Système de fichiers en lecture seule\u00a0: {path}",
}
