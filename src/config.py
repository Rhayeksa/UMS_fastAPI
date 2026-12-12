import logging
import os
import urllib.parse
from pathlib import Path

from dotenv import load_dotenv
from fastapi.templating import Jinja2Templates
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

load_dotenv(dotenv_path="./.env")

# Konfigurasi untuk mencatat SEMUA aktivitas
# if False:
# logging.basicConfig(
#     filename="aplikasi_all.log",  # Nama file (bisa .txt atau .log)
#     filemode="a",  # 'a' berarti log baru akan ditambahkan di bawah log lama
#     level=logging.INFO,  # Mengizinkan level INFO, WARNING, ERROR, & CRITICAL masuk ke file
#     format="%(asctime)s | %(levelname)-8s | User: %(user_id)s | IP: %(ip_address)s | X: %(x)s | %(message)s",
#     datefmt="%Y-%m-%d %H:%M:%S",  # Format waktu agar lebih rapi
# )
logger = logging.getLogger(__name__)

# Web
root = Path(__file__).resolve().parents[1]
DIR_STATIC = root / "src" / "static"
templates = root / "src" / "template"
templates = Jinja2Templates(directory=templates)
NAV_TITLE = "UMS FastAPI"
NAV_ICON = "<i class='fa-solid fa-users-gear'></i>"

# JWT
JWT_SECRET_KEY = os.getenv(
    "JWT_SECRET_KEY",
    "ac6e7d3981195083c2654772653a8f7e72e987b12f13493b845b0cdd3839f2ef",
)  # python -c "import secrets; print(secrets.token_hex(32))"
JWT_ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")
JWT_ACCESS_TOKEN_EXPIRE_HOURS = os.getenv("JWT_ACCESS_TOKEN_EXPIRE_HOURS", "1")

# PostgreSQL
POSTGRES_USER = os.getenv("POSTGRES_USER", "postgres")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "postgres")
POSTGRES_HOST = os.getenv("POSTGRES_HOST", "127.0.0.1")
POSTGRES_PORT = os.getenv("POSTGRES_PORT", "5432")
POSTGRES_DB = os.getenv("POSTGRES_DB", "postgres")
# POSTGRES_SCHEMA = os.getenv("POSTGRES_SCHEMA", "public")
POSTGRES_SCHEMA = os.getenv("POSTGRES_SCHEMA", "fastapi_ums")
POSTGRES_SSL_MODE = os.getenv("POSTGRES_SSL_MODE", "").lower()
url = f"postgresql+psycopg2://{POSTGRES_USER}:{urllib.parse.quote_plus(POSTGRES_PASSWORD)}@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}"
if POSTGRES_SSL_MODE in ("require", "verify-ca", "verify-full"):
    url += f"?sslmode={POSTGRES_SSL_MODE}&channel_binding=require"
engine = create_engine(
    url=url,
    pool_size=10,
    max_overflow=5,
    pool_timeout=30,
    pool_pre_ping=True,
    pool_recycle=1800,
)
session = sessionmaker(bind=engine)
session = session()

# Image Storage
IMAGE_TYPE = os.getenv("IMAGE_TYPE", "base64")  # [base64 | imgbb | minio]
