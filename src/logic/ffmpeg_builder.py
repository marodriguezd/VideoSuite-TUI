"""Utilities for building FFmpeg commands."""

import os

# Clipper and Splitter share ONE output folder on purpose
# (escoba ES1, Miguel's verdict 25 Dec 2026): both tools cut a
# video into clips, and their results belong side by side in the
# same "clips_output" folder next to the source.
CLIPS_OUTPUT_NAME = "clips_output"
MERGER_OUTPUT_NAME = "merged_output"
COMPRESSOR_OUTPUT_NAME = "compressed_output"

# Quality profiles for compression/transcoding (H.264 CRF method):
# ~18-20 near-original, 23 default, 26+ smaller files.
QUALITY_PROFILES = {
    "highest": {"crf": 19, "audio_bitrate": "160k", "video_codec": "libx264"},
    "balanced": {"crf": 23, "audio_bitrate": "128k", "video_codec": "libx264"},
    "smaller": {"crf": 26, "audio_bitrate": "128k", "video_codec": "libx264"},
    "tiny": {"crf": 30, "audio_bitrate": "96k", "video_codec": "libx264"},
}

SUPPORTED_MEDIA_EXTENSIONS = {
    ".mp4",
    ".mkv",
    ".avi",
    ".mov",
    ".m4v",
    ".webm",
    ".wmv",
    ".flv",
    ".mpeg",
    ".mpg",
    ".3gp",
    ".mp3",
    ".wav",
    ".flac",
    ".m4a",
    ".ogg",
    ".aac",
}


def build_cut_command(
    input_path: str, start: float, duration: float, output_path: str, reencode: bool
) -> list[str]:
    """Build FFmpeg command for cutting a video segment."""
    if start < 0:
        raise ValueError(f"Start time cannot be negative: {start}")
    if duration <= 0:
        raise ValueError(f"Duration must be positive, got: {duration}")

    # Round to 3 decimal places to avoid float precision issues
    start_rounded = round(start, 3)
    duration_rounded = round(duration, 3)

    if reencode:
        return [
            "ffmpeg",
            "-y",
            "-ss",
            str(start_rounded),
            "-i",
            input_path,
            "-t",
            str(duration_rounded),
            "-c:v",
            "libx264",
            "-c:a",
            "aac",
            output_path,
        ]
    else:
        return [
            "ffmpeg",
            "-y",
            "-ss",
            str(start_rounded),
            "-i",
            input_path,
            "-t",
            str(duration_rounded),
            "-c",
            "copy",
            output_path,
        ]


def build_concat_command(input_list_path: str, output_path: str) -> list[str]:
    """Build FFmpeg command for concatenating videos."""
    return [
        "ffmpeg",
        "-y",
        "-f",
        "concat",
        "-safe",
        "0",
        "-i",
        input_list_path,
        "-c",
        "copy",
        output_path,
    ]


def generate_clip_filename(
    idx: int,
    start: float,
    end: float,
    start_formatted: str,
    end_formatted: str,
    extension: str = ".mp4",
) -> str:
    """Generate a filename for a clip based on its index and time range."""
    return f"clip_{idx}_{start_formatted}_to_{end_formatted}{extension}"


def build_transcode_command(
    input_path: str,
    output_path: str,
    crf: int = 23,
    preset: str = "medium",
    video_codec: str = "libx264",
    audio_bitrate: str = "128k",
    emit_progress: bool = False,
) -> list[str]:
    """Build FFmpeg command for re-encoding/compressing media.

    The output container decides the codec pair: a WebM output cannot
    carry H.264/AAC (FFmpeg rejects that combination), so .webm maps to
    VP9/Opus in constant-quality mode (-b:v 0 with -crf, and -cpu-used
    instead of the x264-style -preset). Every other container keeps the
    requested video codec with AAC audio.
    """
    if os.path.splitext(output_path)[1].lower() == ".webm":
        cmd = [
            "ffmpeg",
            "-y",
            "-i",
            input_path,
            "-map",
            "0",
            "-c:v",
            "libvpx-vp9",
            "-b:v",
            "0",
            "-crf",
            str(crf),
            "-deadline",
            "good",
            "-cpu-used",
            "2",
            "-c:a",
            "libopus",
            "-b:a",
            audio_bitrate,
        ]
    else:
        cmd = [
            "ffmpeg",
            "-y",
            "-i",
            input_path,
            "-map",
            "0",
            "-c:v",
            video_codec,
            "-preset",
            preset,
            "-crf",
            str(crf),
            "-c:a",
            "aac",
            "-b:a",
            audio_bitrate,
        ]

    if emit_progress:
        cmd.extend(["-progress", "pipe:1", "-nostats"])

    cmd.append(output_path)
    return cmd


def build_output_filename(
    source_path: str, suffix: str = "_compressed", extension: str | None = None
) -> str:
    """Build output filename preserving base name and replacing extension."""
    stem, source_ext = os.path.splitext(os.path.basename(source_path))
    ext = extension or source_ext or ".mp4"
    if not ext.startswith("."):
        ext = f".{ext}"
    return f"{stem}{suffix}{ext}"


def is_supported_media_file(path: str) -> bool:
    """Return True if path has a supported media extension."""
    return os.path.splitext(path)[1].lower() in SUPPORTED_MEDIA_EXTENSIONS


def list_media_files_from_directory(
    directory: str, recursive: bool = True
) -> list[str]:
    """List supported media files inside a directory."""
    if not os.path.isdir(directory):
        return []

    files: list[str] = []
    if recursive:
        for root, _, names in os.walk(directory):
            for name in names:
                path = os.path.join(root, name)
                if is_supported_media_file(path):
                    files.append(path)
    else:
        for name in os.listdir(directory):
            path = os.path.join(directory, name)
            if os.path.isfile(path) and is_supported_media_file(path):
                files.append(path)

    return sorted(files)
