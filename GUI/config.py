import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

DB_USER = os.getenv("DB_USER", "LIBRARYMANAGEMENT")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")

DB_HOST = os.getenv("DB_HOST", "192.168.32.128")
DB_PORT = int(os.getenv("DB_PORT", "1521"))
DB_SERVICE = os.getenv("DB_SERVICE", "orcl")

ORACLE_CLIENT_PATH = os.getenv("ORACLE_CLIENT_PATH", "")