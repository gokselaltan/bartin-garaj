"""SQLite bağlantısı.

Her istek kendi bağlantısını açar ve istek bitince kapatır. Kapatılmayan bağlantı,
sonraki yazmada "database is locked" hatasına yol açabiliyor (CLAUDE.md, 6. bölüm).
"""
import sqlite3
from pathlib import Path

from flask import g

from dogrulama import RENKLER

KOK = Path(__file__).resolve().parent
VERI_KLASORU = KOK / "data"
DB_YOLU = VERI_KLASORU / "site.db"
SEMA_YOLU = KOK / "schema.sql"


def baglan(yol=DB_YOLU):
    """Yeni bir bağlantı açar. Flask dışında (seed.py, yonetici_ekle.py) da kullanılır."""
    VERI_KLASORU.mkdir(exist_ok=True)
    baglanti = sqlite3.connect(yol)
    baglanti.row_factory = sqlite3.Row  # satırlara sutun adıyla erişim: satir["baslik"]
    # SQLite yabancı anahtarları varsayılan olarak denetlemez; her bağlantıda açılmalı.
    baglanti.execute("PRAGMA foreign_keys = ON")
    return baglanti


def semayi_kur(baglanti):
    """Şemayı kurar ve eski ilan tablolarına renk sütununu veri kaybı olmadan ekler."""
    baglanti.executescript(SEMA_YOLU.read_text(encoding="utf-8"))
    sutunlar = {satir["name"] for satir in baglanti.execute("PRAGMA table_info(ilan)")}
    if "renk" not in sutunlar:
        # ALTER TABLE'da ? parametresi kullanılamaz. Değerler kullanıcıdan değil,
        # koddaki sabit RENKLER listesinden gelir; liste burada ikinci kez yazılmaz.
        izinli = ", ".join("'" + renk + "'" for renk in RENKLER)
        baglanti.execute(
            "ALTER TABLE ilan ADD COLUMN renk TEXT NOT NULL DEFAULT 'Belirtilmemiş' "
            f"CHECK (renk IN ({izinli}))"
        )


def db():
    """Bu isteğin bağlantısı. İlk çağrıda açılır, istek bitince kapat() kapatır."""
    if "db" not in g:
        g.db = baglan()
    return g.db


def kapat(_hata=None):
    baglanti = g.pop("db", None)
    if baglanti is not None:
        baglanti.close()


def uygulamaya_bagla(app):
    """İstek sonunda bağlantıyı kapatır ve şemanın var olduğundan emin olur."""
    app.teardown_appcontext(kapat)
    with baglan() as baglanti:
        semayi_kur(baglanti)
    baglanti.close()
