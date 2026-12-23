#!/usr/bin/env python3
"""Validate the desktop shell example profiles independently of application acceptance."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT / "standards/tauri-desktop-profiles.json").read_text(encoding="utf8"))


def require(test, reason):
    if not test:
        raise ValueError(reason)


require(data["contract"] == "ait.desktop.shell" and data["revision"] == 1, "unknown revision")
require(data["regions"] == ["title", "commands", "navigation", "workspace", "inspector", "status"], "region order")
profiles = data["profiles"]
for role in ("operator", "display"):
    p = profiles[role]
    require(p["window"] == ["drag", "minimize", "toggle-maximize", "close"], role + " window actions")
    require(len(p["commands"]) == len(set(p["commands"])), role + " duplicate commands")
    panels = "absent" if role == "display" else "collapsible"
    require(p["navigation"] == p["inspector"] == panels, role + " panel disposition")
require(not profiles["display"]["menus"], "display menu")
require(set(profiles["display"]["commands"]) == {"page", "fullscreen"}, "observer privilege")
require(profiles["operator"]["menus"] == ["file", "edit", "view", "help"], "menu order")
require("settings" in profiles["operator"]["commands"], "settings entry point")
require({"menus", "window-controls", "two-panes", "narrow", "appearance", "restart",
         "read-only", "cleanup"} == set(data["evidence"]), "missing checks")
print("Desktop shell profiles v1 OK. Runtime verification is separate.")
