import os
from pathlib import Path
from typing import Any

from htmltools import Tag, TagList
from shiny.ui._card import CardItem

app_dir = Path(__file__).parent
env_file = app_dir / ".env"


def add_class_to_sidebar_layout(page: Tag, class_: str) -> None:
    """
    Add `class_` to the sidebar layout inside a `ui.page_sidebar()` page.

    The layout's position in the page changes between Shiny versions (1.11 nests it
    inside a `<main>` element; older versions put it directly under `<body>`), so
    this searches the whole tree. If the layout isn't found, this does nothing.
    """
    layout = find_sidebar_layout(page)
    if layout is not None:
        layout.add_class(class_)


def find_sidebar_layout(node: object) -> Tag | None:
    if isinstance(node, CardItem):
        node = node._item

    if isinstance(node, Tag):
        if node.has_class("bslib-sidebar-layout"):
            return node
        children = node.children
    elif isinstance(node, TagList):
        children = node
    else:
        return None

    for child in children:
        found = find_sidebar_layout(child)
        if found is not None:
            return found
    return None


def load_dotenv(dotenv_path: os.PathLike[str] = env_file, **kwargs: Any) -> None:
    """
    A convenience wrapper around `dotenv.load_dotenv` that warns if `dotenv` is not installed.
    It also returns `None` to make it easier to ignore the return value.
    """
    try:
        import dotenv

        dotenv.load_dotenv(dotenv_path=dotenv_path, **kwargs)
    except ImportError:
        import warnings

        warnings.warn(
            "Could not import `dotenv`. If you want to use `.env` files to "
            "load environment variables, please install it using "
            "`pip install python-dotenv`.",
            stacklevel=2,
        )
