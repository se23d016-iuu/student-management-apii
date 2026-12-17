# Өгөгдлийн сантай холбогдох тохиргоо
import os                                   # орчны хувьсагч унших
import psycopg                              # PostgreSQL-д холбогдох сан
from psycopg.rows import dict_row           # мөрийг {"id": 1, "name": ...} dict хэлбэрээр буцаана
from dotenv import load_dotenv              # .env файл унших

load_dotenv()                               # .env доторх DATABASE_URL-ийг os.environ руу ачаална
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:                        # тохируулаагүй бол шууд зогсоно
    raise RuntimeError("DATABASE_URL тохируулаагүй байна (.env файлыг шалгана уу)")


def get_conn():
    """Шинэ холболт нээнэ. sslmode, channel_binding-ийг connection string-ээс libpq өөрөө уншина."""
    return psycopg.connect(DATABASE_URL, row_factory=dict_row, connect_timeout=10)
