# VideoSuite TUI

[![Python 3.14+](https://img.shields.io/badge/python-3.14+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/github/license/marodriguezd/VideoSuite-TUI)](LICENSE)
[![CI](https://github.com/marodriguezd/VideoSuite-TUI/actions/workflows/ci.yml/badge.svg)](https://github.com/marodriguezd/VideoSuite-TUI/actions/workflows/ci.yml)

VideoSuite TUI découpe, divise, fusionne et compresse des fichiers vidéo à travers FFmpeg. Il fonctionne comme application de terminal construite avec Textual ou comme interface graphique de bureau construite avec CustomTkinter, avec les mêmes quatre outils dans les deux cas : Clipper, Splitter, Merger et Compressor.

[English](README.md) · [Español](README_ES.md) · [Deutsch](README_DE.md) · **Français** · [Italiano](README_IT.md) · [简体中文](README_ZH.md)

> Anciennement Video-Slice-TUI. Video-Compressor-TUI a été fusionné dans cette suite à la version 0.2.0 et son dépôt est archivé ; la compression et la conversion par lots vivent désormais ici.

![Écran du Hub](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/hub.png)

## Téléchargement

Les exécutables préconstruits sont joints à chaque version sur la [page des Releases](https://github.com/marodriguezd/VideoSuite-TUI/releases) : `VideoSuite-windows-x64.exe`, `VideoSuite-macos-arm64` et `VideoSuite-linux-x64`. Aucune installation de Python n'est requise.

FFmpeg n'est pas inclus dans les exécutables. VideoSuite pilote le `ffmpeg` et le `ffprobe` du système : installez FFmpeg (voir Prérequis) et vérifiez que les deux sont dans votre `PATH`. L'application le contrôle au démarrage et vous prévient s'ils manquent.

## Prérequis

- Python 3.14 ou plus récent (uniquement pour l'exécution depuis les sources)
- FFmpeg, installé et dans votre `PATH` :
  - Windows : [gyan.dev](https://www.gyan.dev/ffmpeg/builds/)
  - macOS : `brew install ffmpeg`
  - Linux : `sudo apt install ffmpeg`

## Installation

Clonez le dépôt et lancez le lanceur. À la première exécution, il crée `.venv` et installe les dépendances Python.

```bash
git clone https://github.com/marodriguezd/VideoSuite-TUI.git
cd VideoSuite-TUI
./arranque.sh
```

Pour préparer l'environnement à la main, exécutez `uv sync` (uv crée `.venv` depuis `uv.lock`).

## Usage

```bash
./arranque.sh            # TUI
./arranque.sh --gui      # Interface graphique de bureau

python src/main.py                       # TUI
python src/main.py --gui                 # Interface graphique de bureau
python src/main.py --tool clipper --video "/path/to/video.mp4"
python src/main.py --gui --tool splitter --video "/path/to/video.mp4"
```

| Option | Description |
|--------|-------------|
| `--gui`, `-g` | Lance l'interface graphique au lieu de la TUI |
| `--tool <nom>` | Ouvre un outil précis : `clipper`, `splitter`, `merger` ou `compressor` |
| `--video <chemin>` | Précharge un fichier vidéo (utilisé avec clipper et splitter) |

Les deux interfaces ouvrent les sélecteurs de fichiers et de dossiers natifs du système. Dans la TUI, si Tkinter ou un affichage de bureau est indisponible, le sélecteur demande un chemin collé. Sous Linux, installez Tkinter pour les boîtes de dialogue natives (`python3-tk` sur Debian/Ubuntu, `python3-tkinter` sur Fedora, `tk` sur Arch Linux).

| Touche | Action |
|--------|--------|
| `Tab` | Parcourir les contrôles |
| `q` / `Échap` | Quitter l'application (Échap ferme d'abord une boîte de dialogue ouverte) |
| Souris | Clic complet sur tous les boutons et onglets |

### Langues de l'interface

La TUI, l'interface graphique de bureau et la CLI parlent English, Español, Deutsch, Français, Italiano et 简体中文. La langue vient de la préférence enregistrée `language` et, à défaut, des paramètres régionaux du système. Définissez `VIDEOSUITE_LANG` avec un code de langue (`en`, `es`, `de`, `fr`, `it`, `zh`) pour en forcer une, ou choisissez la langue dans le Hub de l'une ou l'autre interface ; le changement s'applique au prochain démarrage de l'application.

## Outils

### Hub

Le Hub conserve la vidéo partagée et le dossier d'exportation partagé. Clipper et Splitter lisent les deux depuis le Hub, donc une seule sélection alimente les deux outils. Merger et Compressor gardent leurs propres files de fichiers et ne prennent du Hub que le dossier d'exportation.

### Clipper

Définissez des intervalles de temps dans une liste et exportez chacun comme un fichier séparé. Les intervalles peuvent être découpés en copie de flux, rapide et sans réencodage, ou avec réencodage pour des coupes précises à l'image près.

![Outil Clipper](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/clipper.png)

### Splitter

Divise une vidéo en morceaux de durée égale (un intervalle en MM:SS ou HH:MM:SS) ou en un nombre cible de morceaux. Les morceaux sont générés comme une liste d'intervalles et exportés comme les intervalles de Clipper.

![Outil Splitter](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/splitter.png)

### Merger

Mettez plusieurs fichiers vidéo en file, ordonnez-les et fusionnez-les en un seul fichier avec le démultiplexeur concat de FFmpeg. La file appartient au Merger : modifier ou vider la vidéo partagée du Hub ne la touche pas.

![Outil Merger](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/merger.png)

### Compressor

Compresse ou convertit par lots une file de fichiers. Ajoutez des fichiers ou un dossier (sous-dossiers en option), choisissez un format de sortie (MP4, MKV, MOV ou WEBM), un profil de qualité (CRF 19, 23, 26 ou 30), un préréglage d'encodage et un suffixe de nom de fichier (`_compressed` par défaut), puis lancez le lot avec une progression en direct par fichier. Comme le Merger, le Compressor garde sa propre file dans son onglet.

![Outil Compressor](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/compressor.png)

### Interface graphique de bureau

La même suite en application de bureau (CustomTkinter) :

![Écran du Hub (GUI)](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/gui-hub.png)

![Outil Clipper (GUI)](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/gui-clipper.png)

![Outil Splitter (GUI)](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/gui-splitter.png)

![Outil Merger (GUI)](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/gui-merger.png)

![Outil Compressor (GUI)](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/gui-compressor.png)

## Tests

Une seule commande vérifie tout : `./gauntlet.sh` exécute le contrôle de format de ruff, le lint de ruff, les tests garde-fous et la suite complète, et la CI exécute exactement cette commande sur chaque pull request. Dernière exécution vérifiée (Python 3.14, Linux, sous Xvfb) : 221 réussis, 13 ignorés.

```bash
./gauntlet.sh
```

La suite couvre l'analyse des temps, le nettoyage des chemins et la construction des commandes FFmpeg (unitaires), les opérations FFmpeg sur des fichiers réels (intégration) et les arguments de la CLI et les importations (E2E). Certains tests d'intégration utilisent un vrai fichier vidéo : définissez `TEST_VIDEO_PATH` avec l'un d'eux pour les activer.

## Structure du projet

```
VideoSuite-TUI/
├── src/
│   ├── main.py              # Point d'entrée unique
│   ├── logic/               # Logique centrale de traitement
│   │   ├── time_utils.py    # Analyse et formatage des temps
│   │   ├── ffmpeg_utils.py  # Exécuteurs de processus FFmpeg
│   │   ├── ffmpeg_builder.py # Construction des commandes FFmpeg
│   │   ├── input_parsing.py # Nettoyage des chemins collés
│   │   ├── output_utils.py  # Validation des chemins de sortie
│   │   ├── split_utils.py   # Génération des intervalles de division
│   │   └── models.py        # Modèles de domaine
│   ├── i18n/                # Catalogues de l'interface : en, es, de, fr, it, zh
│   └── ui/                  # Interfaces
│       ├── app.py           # Application Textual
│       ├── screens/         # Écrans TUI (hub + les quatre outils)
│       ├── components/      # Composants TUI partagés et écrans de base
│       ├── gui/             # Interface graphique CustomTkinter (hub + les quatre outils)
│       └── preferences.py   # Préférences d'interface enregistrées
├── tests/                   # Tests unitaires, d'intégration, E2E et garde-fous
├── packaging/               # Script de construction PyInstaller et notes de version
├── gauntlet.sh              # La seule commande de vérification
├── AGENTS.md                # Règles de la maison et contrat du gauntlet
├── arranque.sh              # Lanceur (crée .venv à la première exécution)
├── uv.lock                  # Dépendances verrouillées (uv)
└── pytest.ini               # Configuration de pytest
```

## Licence

Copyright (C) 2026 Miguel Ángel Rodríguez Dalí (@marodriguezd)

Ce projet est publié sous la GNU General Public License v3.0 (GPL-3.0-only). Voir le fichier [LICENSE](LICENSE) pour les détails.

---

*Créé par [marodriguezd](https://github.com/marodriguezd)*
