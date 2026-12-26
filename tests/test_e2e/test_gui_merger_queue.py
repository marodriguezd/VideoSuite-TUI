"""The Merger GUI queue must render its rows without raising.

Regression test for the escoba P0 find (25 Dec 2026): the queue
row label carried a ``tooltip=`` keyword that the pinned
CustomTkinter rejects with ValueError for ANY value, so adding a
file to the merge queue crashed ``_update_queue_display``. No
test rendered the queue before this one.
"""

import customtkinter as ctk
import pytest

from src.ui.gui.screens.merger import MergerGUI


class MockApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.shared_state = {"video_path": "", "export_path": ""}


@pytest.fixture
def mock_app():
    app = MockApp()
    yield app
    app.destroy()


def test_queue_display_renders_one_row_per_file(mock_app):
    screen = MergerGUI(mock_app, mock_app.shared_state)
    screen.media_list = ["/videos/uno.mp4", "/videos/dos.mp4"]
    screen._update_queue_display()
    rows = screen.queue_frame.winfo_children()
    assert len(rows) == 2
