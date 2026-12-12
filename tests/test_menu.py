import runpy
from pathlib import Path
from unittest.mock import Mock

import dcc_mcp_nuke.plugin as plugin
from dcc_mcp_nuke.plugin import install_menu

MENU_ENTRY = Path(plugin.__file__).with_name("nuke_plugin") / "menu.py"


class Menu:
    def __init__(self):
        self.items = {}

    def findItem(self, name):
        return self.items.get(name)

    def addMenu(self, name, icon=None):
        menu = Menu()
        menu.icon = icon
        self.items[name] = menu
        return menu

    def addCommand(self, name, callback):
        self.items[name] = callback

    def addSeparator(self):
        # Separators don't have labels — record a sentinel so idempotency
        # tests can still reason about item counts without knowing how
        # many separators were added.
        pass


class Nuke:
    def __init__(self):
        self.root = Menu()

    def menu(self, name):
        assert name == "Nuke"
        return self.root


def test_install_menu_is_idempotent():
    nuke = Nuke()

    install_menu(nuke)
    install_menu(nuke)

    menu = nuke.root.items["DCC Buddy"]
    assert Path(menu.icon).is_file()
    expected = {
        "OpenAPI Docs",
        "Admin Panel",
        "Copy Instance ID",
        "Server Info",
        "Start Server",
        "Stop Server",
        "About DCC Buddy",
    }
    assert set(menu.items) == expected


def test_reload_reuses_previous_menu_and_about_entry():
    nuke = Nuke()
    menu = nuke.root.addMenu("DCC-MCP")
    menu.addCommand("About DCC MCP", lambda: None)
    install_menu(nuke)
    assert list(nuke.root.items) == ["DCC-MCP"]
    assert "About DCC Buddy" not in menu.items
    assert "Admin Panel" in menu.items


def test_menu_entry_only_runs_in_gui_hosts(monkeypatch):
    install = Mock()
    monkeypatch.setattr(plugin, "is_gui_host", lambda: False)
    monkeypatch.setattr(plugin, "install_menu", install)

    runpy.run_path(str(MENU_ENTRY))

    install.assert_not_called()


def test_menu_entry_does_not_block_startup_on_registration_failure(monkeypatch, caplog):
    monkeypatch.setattr(plugin, "is_gui_host", lambda: True)
    monkeypatch.setattr(plugin, "install_menu", Mock(side_effect=RuntimeError("menu unavailable")))

    runpy.run_path(str(MENU_ENTRY))

    assert "Failed to install DCC Buddy menu" in caplog.text
