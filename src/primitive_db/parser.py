"""
Parsing logic for user commands.
"""

import shlex


def parse_command(input_str):
    """
    Parses the raw input string into command and arguments.
    Uses shlex to handle quoted strings correctly.
    """
    if not input_str:
        return None, []
    
    try:
        parts = shlex.split(input_str)
    except ValueError:
        print("Error: Unbalanced quotes in command.")
        return None, []

    if not parts:
        return None, []

    command = parts[0].upper()
    args = parts[1:]
    
    return command, args