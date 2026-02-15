"""
Entry point for the application.
"""

from primitive_db.engine import run_engine


def main():
    """Bootstraps the database engine."""
    run_engine()


if __name__ == "__main__":
    main()