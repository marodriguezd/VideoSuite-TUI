"""Guardrail: the Hub's five tabs must register and open.

Regression guard for the nesting bug found on 16 Dec 2026:
HubScreen.compose() composed the four tool TabPanes inside the Hub
pane's content Vertical, so TabbedContent only ever registered the
Hub tab, the tool screens stacked inside it, and starting the app
with --tool crashed with "ValueError: No Tab with id
'--content-tab-clipper'". The five panes must stay direct children
of TabbedContent.
"""

import pytest
from textual.widgets import ContentSwitcher, TabPane

from ui import VideoSliceApp
from ui.screens import HubScreen

EXPECTED_TABS = ["hub", "clipper", "splitter", "merger", "compressor"]


@pytest.mark.asyncio
async def test_all_five_panes_are_registered_with_tabbed_content():
    app = VideoSliceApp()
    async with app.run_test() as pilot:
        await pilot.pause()
        hub = app.query_one(HubScreen)
        switcher = hub.tabbed_content.query_one(ContentSwitcher)
        pane_ids = [
            pane.id for pane in switcher.children if isinstance(pane, TabPane)
        ]
        assert pane_ids == EXPECTED_TABS


@pytest.mark.asyncio
async def test_every_tab_can_be_activated():
    app = VideoSliceApp()
    async with app.run_test() as pilot:
        await pilot.pause()
        hub = app.query_one(HubScreen)
        for tab_id in EXPECTED_TABS:
            hub.active_tab_id = tab_id
            await pilot.pause()
            assert hub.tabbed_content.active == tab_id
            pane = hub.tabbed_content.get_pane(tab_id)
            assert pane is not None and pane.display


@pytest.mark.asyncio
@pytest.mark.parametrize("tool", ["clipper", "splitter", "merger", "compressor"])
async def test_start_tab_opens_the_tool(tool):
    """The `--tool <name>` startup path (app.on_mount sets the tab)."""
    app = VideoSliceApp(start_tab=tool)
    async with app.run_test() as pilot:
        await pilot.pause()
        hub = app.query_one(HubScreen)
        assert hub.tabbed_content.active == tool
