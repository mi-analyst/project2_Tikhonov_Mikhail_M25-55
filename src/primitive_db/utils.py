"""
Utility functions for file system operations.
"""

import json
import os

from primitive_db.constants import STORAGE_DIR


def initialize_storage():
    """Creates the data directory if not exists."""
    if not os.path.exists(STORAGE_DIR):
        os.makedirs(STORAGE_DIR)


def load_json(filepath):
    """Loads JSON data from a file."""
    if not os.path.exists(filepath):
        return {}
    with open(filepath, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}


def save_json(filepath, data):
    """Saves data to a JSON file."""
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


def get_table_path(table_name):
    """Returns the file path for a table."""
    return os.path.join(STORAGE_DIR, f"{table_name}.json")


def remove_table_file(table_name):
    """
    Removes the JSON file associated with the table.
    Fixes the bug where data persisted after DROP TABLE.
    """
    path = get_table_path(table_name)
    if os.path.exists(path):
        os.remove(path)