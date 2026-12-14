"""FFmpeg runner behaviour (audit 2026-12-14, behaviour mediums).

Failures must surface the REAL error at the end of stderr, not the
banner at the start; the progress variant is bounded by a timeout and
kills the process when it expires.

The "ffmpeg" under test is a small Python script: run_ffmpeg only
needs an executable that talks and exits.
"""

import sys
import time

from logic.ffmpeg_utils import run_ffmpeg, run_ffmpeg_with_progress

BANNER_THEN_ERROR = (
    "import sys;"
    "sys.stderr.write('ffmpeg version 8.0 banner line\\n' * 60);"
    "sys.stderr.write('Invalid stream: REAL_ERROR_MARKER\\n');"
    "sys.exit(3)"
)

HANG = "import time; time.sleep(30)"

WRITE_OUTPUT = (
    "import sys;"
    "open(sys.argv[1], 'wb').write(b'x');"
    "print('out_time_ms=500000', flush=True)"
)


def _cmd(script, *args):
    return [sys.executable, "-c", script, *args]


class TestRealErrorNotBanner:
    async def test_run_ffmpeg_logs_the_error_tail(self, tmp_path):
        logs = []
        ok = await run_ffmpeg(
            _cmd(BANNER_THEN_ERROR), logs.append, 1, str(tmp_path / "o.mp4")
        )
        assert ok is False
        assert "REAL_ERROR_MARKER" in "".join(logs)

    async def test_progress_variant_logs_the_error_tail(self, tmp_path):
        logs = []
        ok = await run_ffmpeg_with_progress(
            _cmd(BANNER_THEN_ERROR),
            logs.append,
            lambda ratio: None,
            1,
            str(tmp_path / "o.mp4"),
            None,
        )
        assert ok is False
        assert "REAL_ERROR_MARKER" in "".join(logs)


class TestProgressTimeout:
    async def test_hanging_process_is_killed_at_timeout(self, tmp_path):
        logs = []
        start = time.monotonic()
        ok = await run_ffmpeg_with_progress(
            _cmd(HANG),
            logs.append,
            lambda ratio: None,
            1,
            str(tmp_path / "o.mp4"),
            None,
            timeout=0.5,
        )
        elapsed = time.monotonic() - start
        assert ok is False
        assert "Timeout" in "".join(logs)
        assert elapsed < 10

    async def test_progress_success_still_works(self, tmp_path):
        out = tmp_path / "o.mp4"
        logs = []
        ratios = []
        ok = await run_ffmpeg_with_progress(
            _cmd(WRITE_OUTPUT, str(out)),
            logs.append,
            ratios.append,
            1,
            str(out),
            1.0,
        )
        assert ok is True
        assert ratios[-1] == 1.0
