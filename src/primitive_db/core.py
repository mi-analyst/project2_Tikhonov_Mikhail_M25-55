"""
Core business logic for database operations (CRUD).
"""

from prettytable import PrettyTable
from primitive_db.constants import (
    META_FILE,
    MSG_ROW_INSERTED,
    MSG_TABLE_CREATED,
    MSG_TABLE_DROPPED,
    MSG_TABLE_EXISTS,
    MSG_TABLE_NOT_FOUND,
)
from primitive_db.decorators import log_time
from primitive_db.utils import (
    get_table_path,
    load_json,
    remove_table_file,
    save_json,
)


def _get_meta():
    """Helper to load metadata."""
    return load_json(META_FILE)


def _save_meta(meta):
    """Helper to save metadata."""
    save_json(META_FILE, meta)


@log_time
def create_table(name, columns_str):
    """Creates a new table definition."""
    meta = _get_meta()
    
    if name in meta:
        print(MSG_TABLE_EXISTS.format(name))
        return

    # columns_str expected format: "id,name,age"
    columns = [col.strip() for col in columns_str.split(",")]
    
    meta[name] = {"columns": columns}
    _save_meta(meta)
    
    # Create empty data file
    save_json(get_table_path(name), [])
    print(MSG_TABLE_CREATED.format(name))


@log_time
def insert_row(name, values):
    """Inserts a row into the table."""
    meta = _get_meta()
    if name not in meta:
        print(MSG_TABLE_NOT_FOUND.format(name))
        return

    columns = meta[name]["columns"]
    if len(values) != len(columns):
        print(f"Error: Expected {len(columns)} values, got {len(values)}.")
        return

    # Create dictionary record
    row = dict(zip(columns, values))
    
    # Load current data, append, save
    path = get_table_path(name)
    data = load_json(path)
    if not isinstance(data, list):
        data = []
        
    data.append(row)
    save_json(path, data)
    print(MSG_ROW_INSERTED)


@log_time
def select_all(name):
    """Selects and displays all rows from a table."""
    meta = _get_meta()
    if name not in meta:
        print(MSG_TABLE_NOT_FOUND.format(name))
        return

    columns = meta[name]["columns"]
    path = get_table_path(name)
    data = load_json(path)

    table = PrettyTable()
    table.field_names = columns
    
    if isinstance(data, list):
        for row in data:
            # Ensure row matches column order
            table.add_row([row.get(col, "") for col in columns])
    
    print(table)


@log_time
def drop_table(name):
    """Deletes a table and its data file."""
    meta = _get_meta()
    if name not in meta:
        print(MSG_TABLE_NOT_FOUND.format(name))
        return

    # 1. Remove from meta
    del meta[name]
    _save_meta(meta)

    # 2. Remove file (BUG FIX HERE)
    remove_table_file(name)
    
    print(MSG_TABLE_DROPPED.format(name))