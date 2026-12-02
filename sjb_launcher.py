"""Packaged SJB Writer native-window launcher."""

import os
import sys
import threading

import webview
from waitress import create_server
from waitress import wasyncore

# Locate application resources.
if getattr(sys, "frozen", False):
    RESOURCE_ROOT = sys._MEIPASS
else:
    RESOURCE_ROOT = os.path.dirname(os.path.abspath(__file__))

APP_DIR = os.path.join(RESOURCE_ROOT, "app")

sys.path.insert(0, APP_DIR)

from app import app as flask_app
from sjb import paths
from sjb.settings import set_native_folder_picker

flask_app.template_folder = os.path.join(APP_DIR, "templates")
flask_app.static_folder = os.path.join(APP_DIR, "static")

def configure_macos():
    """Configure native macOS menus and window behavior."""
    if sys.platform != "darwin":
        return

    import AppKit
    from webview.platforms.cocoa import BrowserView

    # SJB Writer uses individual windows, not native tabs.
    AppKit.NSWindow.setAllowsAutomaticWindowTabbing_(False)

    original_add_edit_menu = BrowserView._add_edit_menu

    def add_edit_menu(self, main_menu):
        original_add_edit_menu(self, main_menu)

        edit_menu = main_menu.itemAtIndex_(1).submenu()

        undo_item = AppKit.NSMenuItem.alloc().initWithTitle_action_keyEquivalent_(
            "Undo", "undo:", "z"
        )

        redo_item = AppKit.NSMenuItem.alloc().initWithTitle_action_keyEquivalent_(
            "Redo", "redo:", "z"
        )

        redo_item.setKeyEquivalentModifierMask_(
            AppKit.NSCommandKeyMask | AppKit.NSShiftKeyMask
        )

        edit_menu.insertItem_atIndex_(undo_item, 0)
        edit_menu.insertItem_atIndex_(redo_item, 1)
        edit_menu.insertItem_atIndex_(
            AppKit.NSMenuItem.separatorItem(), 2
        )

    BrowserView._add_edit_menu = add_edit_menu

def main():
    configure_macos()
    server = create_server(
        flask_app,
        host="127.0.0.1",
        port=0,
    )

    port = server.effective_port
    url = f"http://127.0.0.1:{port}"

    server_thread = threading.Thread(
        target=server.run,
        daemon=True
    )

    server_thread.start()

    try:
        window = webview.create_window(
            "SJB Writer",
            url,
            width=1400,
            height=900,
            min_size=(900, 600),
        )

        def choose_books_folder():
            selected = window.create_file_dialog(
                webview.FileDialog.FOLDER,
                directory=paths.DATA_ROOT,
                allow_multiple=False,
            )
            return selected[0] if selected else None

        set_native_folder_picker(choose_books_folder)

        webview.start()

    finally:
        # Allow active requests to finish.
        server.task_dispatcher.shutdown(
            cancel_pending=False,
            timeout=5
        )

        # Close sockets from within the server's own thread.
        def close_server():
            wasyncore.close_all(map=server._map)

        if server_thread.is_alive():
            server.trigger.pull_trigger(close_server)
            server_thread.join(timeout=5)


if __name__ == "__main__":
    main()
