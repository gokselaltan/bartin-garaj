-- Bartın Garaj veritabanı şeması.
-- STRICT: SQLite'ın yıla "abc", fiyata 10.5 yazılmasını kabul etmesini engeller.
-- Bu dosya her açılışta çalıştırılabilir; IF NOT EXISTS sayesinde var olan veriye dokunmaz.

CREATE TABLE IF NOT EXISTS marka (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  ad TEXT NOT NULL UNIQUE
) STRICT;

CREATE TABLE IF NOT EXISTS model (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  marka_id INTEGER NOT NULL REFERENCES marka(id),
  ad TEXT NOT NULL,
  UNIQUE (marka_id, ad)
) STRICT;

CREATE TABLE IF NOT EXISTS ilan (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  baslik TEXT NOT NULL CHECK (length(trim(baslik)) BETWEEN 1 AND 120),
  aciklama TEXT NOT NULL CHECK (length(trim(aciklama)) BETWEEN 1 AND 1000),
  model_id INTEGER NOT NULL REFERENCES model(id),
  kasa TEXT NOT NULL CHECK (kasa IN ('Sedan','Hatchback','SUV','Station wagon','Ticari')),
  renk TEXT NOT NULL DEFAULT 'Belirtilmemiş'
    CHECK (renk IN ('Beyaz','Siyah','Gri','Gümüş','Kırmızı','Mavi','Lacivert','Yeşil',
                    'Kahverengi','Bej','Sarı','Turuncu','Mor','Diğer','Belirtilmemiş')),
  yakit TEXT NOT NULL CHECK (yakit IN ('Benzin','Dizel','LPG','Hibrit','Elektrik')),
  vites TEXT NOT NULL CHECK (vites IN ('Manuel','Otomatik')),
  yil INTEGER NOT NULL CHECK (yil BETWEEN 1950 AND 2100),
  km INTEGER NOT NULL CHECK (km BETWEEN 0 AND 2000000),
  fiyat INTEGER NOT NULL CHECK (fiyat BETWEEN 1 AND 100000000),
  ilce TEXT NOT NULL CHECK (ilce IN ('Merkez','Amasra','Kurucaşile','Ulus')),
  durum TEXT NOT NULL DEFAULT 'beklemede' CHECK (durum IN ('beklemede','yayinda','reddedildi')),
  ornek INTEGER NOT NULL DEFAULT 0 CHECK (ornek IN (0, 1)),
  sahip TEXT,
  olusturma TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  karar_tarihi TEXT
) STRICT;

CREATE INDEX IF NOT EXISTS ilan_durum ON ilan(durum);

CREATE TABLE IF NOT EXISTS yonetici (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  kullanici TEXT NOT NULL UNIQUE,
  sifre_ozeti TEXT NOT NULL
) STRICT;
