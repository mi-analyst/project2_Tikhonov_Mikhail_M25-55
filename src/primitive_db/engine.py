"""
Main execution loop and command routing.
"""

import sys

from primitive_db.constants import MSG_ARGS_ERROR, MSG_BYE, MSG_INVALID_CMD, MSG_WELCOME
from primitive_db.core import create_table, drop_table, insert_row, select_all
from primitive_db.decorators import handle_db_errors
from primitive_db.parser import parse_command
from primitive_db.utils import initialize_storage


def print_help():
    """Prints available commands."""
    print("\nAvailable Commands:")
    print("  CREATE <table_name> <col1,col2...>")
    print("  INSERT <table_name> <val1> <val2> ...")
    print("  SELECT <table_name>")
    print("  DROP <table_name>")
    print("  EXIT")


@handle_db_errors
def run_engine():
    """
    Starts the main database loop.
    """
    initialize_storage()
    print(MSG_WELCOME)

    while True:
        try:
            user_input = input("db> ").strip()
            command, args = parse_command(user_input)
            
            if not command:
                continue

            if command == "EXIT":
                print(MSG_BYE)
                sys.exit(0)
                
            elif command == "HELP":
                print_help()
                
            elif command == "CREATE":
                if len(args) < 2:
                    print(MSG_ARGS_ERROR)
                else:
                    create_table(args[0], args[1])
            
            elif command == "INSERT":
                if len(args) < 2:
                    print(MSG_ARGS_ERROR)
                else:
                    insert_row(args[0], args[1:])
            
            elif command == "SELECT":
                if len(args) < 1:
                    print(MSG_ARGS_ERROR)
                else:
                    select_all(args[0])
            
            elif command == "DROP":
                if len(args) < 1:
                    print(MSG_ARGS_ERROR)
                else:
                    drop_table(args[0])
            
            else:
                print(MSG_INVALID_CMD)

        except KeyboardInterrupt:
            print(f"\n{MSG_BYE}")
            break