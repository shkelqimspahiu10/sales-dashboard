from sqlalchemy import create_engine
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "sales.db")

def get_engine():
    return create_engine(f"sqlite:///{DB_PATH}")