import re

from app_utils import add_class_to_sidebar_layout
from htmltools import tags
from shiny import ui


def test_adds_class_to_sidebar_layout_of_page_sidebar():
    page = ui.page_sidebar(ui.sidebar("sidebar"), tags.div("main"), fillable=True)

    add_class_to_sidebar_layout(page, "chat-full-width")

    layout_classes = re.findall(
        r'class="([^"]*\bbslib-sidebar-layout\b[^"]*)"', str(page)
    )
    assert len(layout_classes) == 1
    assert "chat-full-width" in layout_classes[0].split()
