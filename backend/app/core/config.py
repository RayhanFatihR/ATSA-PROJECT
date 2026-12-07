
import os
from pathlib import Path
from dotenv import load_dotenv

# Mengambil lokasi file .env
ENV_PATH = Path(__file__).resolve().parents[2] / ".env"

# Membaca konfigurasi environment
load_dotenv(ENV_PATH)

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "atsa_db")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
