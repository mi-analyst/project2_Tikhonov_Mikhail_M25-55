"""
Constants for the database application.
"""


# Файловые пути
STORAGE_DIR = "db_storage"
META_FILE = "db_meta.json"

# Сообщения об ошибках и статусах
MSG_WELCOME = "Primitive DB v1.0 started. Type 'HELP' for commands."
MSG_BYE = "Exiting database. Goodbye!"
MSG_TABLE_EXISTS = "Error: Table '{}' already exists."
MSG_TABLE_NOT_FOUND = "Error: Table '{}' not found."
MSG_TABLE_CREATED = "Table '{}' created successfully."
MSG_TABLE_DROPPED = "Table '{}' dropped and file removed."
MSG_ROW_INSERTED = "Row inserted successfully."
MSG_INVALID_CMD = "Invalid command. Type 'HELP'."
MSG_ARGS_ERROR = "Error: Invalid arguments."