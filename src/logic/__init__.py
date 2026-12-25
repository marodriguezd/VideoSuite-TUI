"""Logic module exports."""

from .ffmpeg_builder import (
    CLIPS_OUTPUT_NAME,
    COMPRESSOR_OUTPUT_NAME,
    MERGER_OUTPUT_NAME,
    QUALITY_PROFILES,
    build_concat_command,
    build_cut_command,
    build_output_filename,
    build_transcode_command,
    generate_clip_filename,
    is_supported_media_file,
    list_media_files_from_directory,
)
from .ffmpeg_utils import get_video_duration, run_ffmpeg, run_ffmpeg_with_progress
from .input_parsing import clean_pasted_path, clean_video_path
from .models import Range
from .output_utils import (
    ensure_output_dir,
    ensure_output_dir_verbose,
    get_default_output_path,
    get_output_directory,
    validate_output_path,
)
from .split_utils import build_ranges_by_count, build_ranges_by_interval
from .time_utils import format_hhmmss, parse_time

__all__ = [
    "parse_time",
    "format_hhmmss",
    "build_ranges_by_interval",
    "build_ranges_by_count",
    "get_video_duration",
    "run_ffmpeg",
    "run_ffmpeg_with_progress",
    "clean_video_path",
    "clean_pasted_path",
    "Range",
    "get_default_output_path",
    "get_output_directory",
    "validate_output_path",
    "ensure_output_dir",
    "ensure_output_dir_verbose",
    "build_cut_command",
    "build_concat_command",
    "build_transcode_command",
    "QUALITY_PROFILES",
    "build_output_filename",
    "is_supported_media_file",
    "list_media_files_from_directory",
    "generate_clip_filename",
    "CLIPS_OUTPUT_NAME",
    "MERGER_OUTPUT_NAME",
    "COMPRESSOR_OUTPUT_NAME",
]
