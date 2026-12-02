"""Settings routes: the API key, app settings, and the Books folder."""

import os
import json
import shutil
import subprocess
from flask import request, jsonify, Blueprint

from sjb import paths
from sjb.paths import (
    APP_STATE, DATA_FOLDER_FILE, DEFAULT_DATA_ROOT, GLOBAL_DIR,
    saved_data_folder, set_data_root,
)
from sjb.storage import save_json
from sjb.library import ensure_structure, load_app_state, edit_app_state

bp = Blueprint("settings", __name__)

# Native folder picker supplied by the packaged application launcher.
_native_folder_picker = None

def set_native_folder_picker(picker):
    global _native_folder_picker
    _native_folder_picker = picker


@bp.route('/save_api_key', methods=['POST'])
def api_save_api_key():
    data = request.json
    api_key = (data.get("apiKey") or "").strip()

    if not api_key:
        return jsonify({"error": "Missing API key"}), 400

    config_path = os.path.join(GLOBAL_DIR, "config.json")

    # Load existing config if exists
    if os.path.exists(config_path):
        with open(config_path, "r") as f:
            config = json.load(f)
    else:
        config = {}

    config["openrouter_api_key"] = api_key

    save_json(config_path, config)

    return jsonify({"status": "saved"})


@bp.route('/api_key_status', methods=['GET'])
def api_key_status():
    config_path = os.path.join(GLOBAL_DIR, "config.json")

    if not os.path.exists(config_path):
        return jsonify({"status": "missing"})

    with open(config_path, "r") as f:
        config = json.load(f)

    if config.get("openrouter_api_key"):
        return jsonify({"status": "saved"})
    else:
        return jsonify({"status": "missing"})


# ----- BOOKS FOLDER (Settings) -----

def has_books(root):
    return os.path.isdir(os.path.join(root, "Projects")) or \
        os.path.exists(os.path.join(root, "Global", "state.json"))


def inside(path, parent):
    path = os.path.normcase(os.path.realpath(path))
    parent = os.path.normcase(os.path.realpath(parent))

    try:
        return os.path.commonpath([path, parent]) == parent
    except ValueError:
        return False


def copy_books(src_root, dest_root):
    """Copy prompts, system rules, their menu, and all projects. The originals stay."""
    skip = shutil.ignore_patterns(".tmp-*", ".DS_Store")
    for part in (("Global", "prompts"), ("Global", "system"), ("Projects",)):
        src = os.path.join(src_root, *part)
        if os.path.isdir(src):
            shutil.copytree(src, os.path.join(dest_root, *part), ignore=skip, dirs_exist_ok=True)
    state = os.path.join(src_root, "Global", "state.json")
    if os.path.exists(state):
        shutil.copy2(state, os.path.join(dest_root, "Global", "state.json"))


def data_folder_status():
    saved = saved_data_folder()
    return {
        "path": paths.DATA_ROOT,
        "isAppFolder": paths.DATA_ROOT == DEFAULT_DATA_ROOT,
        "missing": saved if saved and not os.path.isdir(saved) else None
    }


@bp.route('/data_folder', methods=['GET'])
def api_data_folder():
    return jsonify(data_folder_status())


@bp.route('/choose_data_folder', methods=['POST'])
def api_choose_data_folder():
    """Open a native folder picker when available.

    Browser-based macOS development uses AppleScript.
    Other environments fall back to manual path entry.
    """
    if _native_folder_picker is not None:
        try:
            selected = _native_folder_picker()
        except Exception:
            bp_logger = __import__("logging").getLogger(__name__)
            bp_logger.exception("Native folder picker failed")
            return jsonify({"error": "no-picker"})

        if not selected:
            return jsonify({"cancelled": True})

        path = os.path.abspath(selected)
        return jsonify({"path": path, "hasBooks": has_books(path)})

    if shutil.which("osascript") is None:
        return jsonify({"error": "no-picker"})

    script = [
        "-e", "activate",
        "-e", 'POSIX path of (choose folder with prompt "Choose the folder for your books")'
    ]

    try:
        result = subprocess.run(
            ["osascript", *script],
            capture_output=True,
            text=True,
            timeout=600,
        )
    except subprocess.TimeoutExpired:
        return jsonify({"cancelled": True})

    if result.returncode != 0:
        return jsonify({"cancelled": True})

    path = os.path.abspath(result.stdout.strip())
    return jsonify({"path": path, "hasBooks": has_books(path)})


@bp.route('/folder_info', methods=['POST'])
def api_folder_info():
    """For a typed path: does it exist, and does it hold books already?"""
    path = os.path.abspath(os.path.expanduser(str((request.json or {}).get("path") or "")))
    return jsonify({"path": path, "exists": os.path.isdir(path), "hasBooks": has_books(path)})


@bp.route('/set_data_folder', methods=['POST'])
def api_set_data_folder():
    data = request.json or {}
    target = data.get("path")
    copy = bool(data.get("copy"))

    if target:
        target = os.path.abspath(os.path.expanduser(str(target)))
        if not os.path.isdir(target):
            return jsonify({"error": "That folder does not exist."}), 400
        if not os.access(target, os.W_OK):
            return jsonify({"error": "The app cannot write to that folder."}), 400
        if inside(target, paths.PROJECTS_DIR) or inside(target, paths.LIBRARY_DIR):
            return jsonify({"error": "Pick a folder outside your current books."}), 400
        if os.path.normcase(os.path.realpath(target)) == os.path.normcase(os.path.realpath(DEFAULT_DATA_ROOT)):
            target = None   # the default Books folder

    destination = target or DEFAULT_DATA_ROOT
    fresh_books = (
        not os.path.isdir(destination)
        or not os.listdir(destination)
    )

    if target and copy:
        if has_books(target):
            return jsonify({"error": "That folder already has books. Use them instead of copying."}), 400
        copy_books(paths.DATA_ROOT, target)
        fresh_books = False

    if target:
        save_json(DATA_FOLDER_FILE, {"path": target})
    elif os.path.exists(DATA_FOLDER_FILE):
        os.remove(DATA_FOLDER_FILE)
    set_data_root(destination)

    with edit_app_state() as app_state:
        existing_projects = sorted(
            p for p in (os.listdir(paths.PROJECTS_DIR) if os.path.isdir(paths.PROJECTS_DIR) else [])
            if not p.startswith(".") and os.path.isdir(os.path.join(paths.PROJECTS_DIR, p))
        )

        if paths.FROZEN and fresh_books:
            # A new empty Books folder should open the bundled Sample Project.
            app_state["current_project"] = "sample-project"
            app_state["recent_projects"] = ["sample-project"]
        elif existing_projects and app_state.get("current_project") not in existing_projects:
            app_state["current_project"] = (
                "sample-project" if "sample-project" in existing_projects
                else existing_projects[0]
            )

        app_state["recent_projects"] = [
            p for p in app_state.get("recent_projects", [])
            if p in existing_projects or (paths.FROZEN and fresh_books and p == "sample-project")
        ]

    # Initialize the selected Books folder after choosing a valid project.
    ensure_structure()

    return jsonify({"status": "set", **data_folder_status()})


@bp.route('/save_app_state', methods=['POST'])
def api_save_app_state():
    data = request.json

    with edit_app_state() as state:
        preferences = data.pop("preferences", None)

        if isinstance(preferences, dict):
            state.setdefault("preferences", {}).update(preferences)

        state.update(data)

    return jsonify({"status": "saved"})
