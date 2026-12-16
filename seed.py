"""Veritabanını kurar ve marka, model ve örnek ilanlarla doldurur.

Çalıştırma:  python seed.py

- Tekrar çalıştırılınca kayıtları çoğaltmaz (marka ve model UNIQUE; örnek ilan başlığa göre denetlenir).
- Ziyaretçilerin gönderdiği ilanlara dokunmaz, hiçbir şey silmez.
- Örnek ilanlar uydurmadır; sitede "Örnek ilan" etiketiyle görünür (ornek = 1).
"""
from db import baglan, semayi_kur

MARKALAR = {
    "BYD": ["Atto 3"],
    "Dacia": ["Duster", "Sandero", "Logan"],
    "Fiat": ["Egea", "Doblo", "Linea"],
    "Ford": ["Focus", "Fiesta", "Transit Courier"],
    "Hyundai": ["i20", "Accent Blue", "Tucson"],
    "MG": ["MG4 Electric"],
    "Opel": ["Astra", "Corsa", "Insignia"],
    "Renault": ["Clio", "Megane", "Symbol"],
    "Tesla": ["Model Y"],
    "Toyota": ["Corolla", "Yaris", "C-HR"],
    "Volkswagen": ["Golf", "Passat", "Caddy"],
}

# (marka, model, başlık, açıklama, kasa, renk, yakıt, vites, yıl, km, fiyat, ilçe, kaç gün önce)
ORNEK_ILANLAR = [
    ("Fiat", "Egea", "Egea 1.3 Multijet Easy, bakımları tam",
     "Bakımları yetkili serviste yapıldı, kayıtları duruyor. Sağ arka kapıda lokal boya var. Lastikler bir yıllık.",
     "Sedan", "Gümüş", "Dizel", "Manuel", 2019, 112000, 735000, "Merkez", 1),
    ("Fiat", "Doblo", "Doblo Combi 1.6 Safeline, geniş aile aracı",
     "Beş kişilik, bagajı geniş. Köy yolunda da rahat. Ön takım geçen ay yenilendi.",
     "Ticari", "Beyaz", "Dizel", "Manuel", 2017, 168000, 640000, "Ulus", 9),
    ("Renault", "Clio", "Clio 5 Joy, şehir içi için ekonomik",
     "Şehir içinde 6 litre civarı yakıyor. Park sensörü ve hız sabitleyici var. Boyasız.",
     "Hatchback", "Turuncu", "Benzin", "Manuel", 2021, 46000, 890000, "Merkez", 3),
    ("Renault", "Megane", "Megane 1.5 dCi Touch EDC, otomatik dizel",
     "Çift kavramalı otomatik şanzıman, yağı 10 bin km önce değişti. Uzun yolda 5 litre yakar.",
     "Sedan", "Gümüş", "Dizel", "Otomatik", 2018, 134000, 915000, "Amasra", 6),
    ("Renault", "Symbol", "Symbol 0.9 Turbo, fabrika çıkışı LPG'li",
     "Fabrika çıkışı LPG sistemi, muayenesi yeni. Masrafsız, öğrenci veya ilk araç için uygun.",
     "Sedan", "Kırmızı", "LPG", "Manuel", 2016, 151000, 455000, "Kurucaşile", 14),
    ("Toyota", "Corolla", "Corolla 1.8 Hybrid Flame X-Pack",
     "Hibrit sistemle şehir içinde 4,5 litre yakar. Geri görüş kamerası ve şerit takip var.",
     "Sedan", "Beyaz", "Hibrit", "Otomatik", 2022, 38000, 1485000, "Merkez", 2),
    ("Toyota", "Yaris", "Yaris 1.5 Hybrid, düşük yakıt tüketimi",
     "Küçük ve çevik, park yeri sorunu yaşatmaz. Batarya garantisi devam ediyor.",
     "Hatchback", "Kırmızı", "Hibrit", "Otomatik", 2020, 61000, 1050000, "Amasra", 11),
    ("Toyota", "C-HR", "C-HR 1.8 Hybrid Dream, garaj aracı",
     "Kapalı garajda durdu, iç döşeme temiz. Kış lastikleri jantlarıyla birlikte veriliyor.",
     "SUV", "Gri", "Hibrit", "Otomatik", 2021, 54000, 1390000, "Merkez", 5),
    ("Volkswagen", "Golf", "Golf 1.0 TSI Comfortline, hasar kaydı yok",
     "Hasar kaydı ve değişeni yok. Triger seti zincir, düzenli yağ bakımı yapıldı.",
     "Hatchback", "Beyaz", "Benzin", "Manuel", 2019, 88000, 1020000, "Merkez", 4),
    ("Volkswagen", "Passat", "Passat Variant 1.6 TDI, geniş bagajlı",
     "Station wagon kasa, bagajı çok geniş. DSG şanzıman bakımı yapıldı.",
     "Station wagon", "Gümüş", "Dizel", "Otomatik", 2017, 179000, 1095000, "Ulus", 15),
    ("Volkswagen", "Caddy", "Caddy 2.0 TDI Maxi, iş için hazır",
     "Uzun şasi, yük bölmesi kaplamalı. Esnaf aracı olarak kullanıldı, motoru sağlam.",
     "Ticari", "Sarı", "Dizel", "Manuel", 2015, 236000, 610000, "Kurucaşile", 20),
    ("Hyundai", "i20", "i20 1.4 Jump otomatik, ilk araç için ideal",
     "Tam otomatik vites, kullanımı kolay. Multimedya ekranı ve geri kamera sonradan takıldı.",
     "Hatchback", "Beyaz", "Benzin", "Otomatik", 2020, 52000, 815000, "Amasra", 7),
    ("Hyundai", "Accent Blue", "Accent Blue 1.6 CRDi Mode Plus, temiz kasa",
     "Yaşına göre temiz. Kaput ve tavan orijinal. Debriyaj seti yeni değişti.",
     "Sedan", "Kırmızı", "Dizel", "Manuel", 2015, 198000, 520000, "Ulus", 12),
    ("Hyundai", "Tucson", "Tucson 1.6 CRDi Elite, dört mevsim lastikli",
     "Panoramik cam tavan, ısıtmalı koltuklar. Dört mevsim lastikleri bu yıl alındı.",
     "SUV", "Gri", "Dizel", "Otomatik", 2019, 97000, 1420000, "Merkez", 8),
    ("Ford", "Focus", "Focus 1.5 TDCi Trend X, düzenli bakımlı",
     "Her 15 bin km'de bakım yapıldı, faturaları mevcut. Sol ön çamurlukta küçük göçük var.",
     "Sedan", "Mavi", "Dizel", "Manuel", 2018, 125000, 760000, "Kurucaşile", 10),
    ("Ford", "Transit Courier", "Transit Courier 1.5 TDCi Deluxe, esnaf aracı",
     "İki kişilik, arkası kapalı yük bölmesi. Şehir içi dağıtıma uygun.",
     "Ticari", "Gümüş", "Dizel", "Manuel", 2020, 104000, 720000, "Amasra", 13),
    ("Opel", "Corsa", "Corsa-e Elegance, tamamen elektrikli",
     "Gerçek kullanımda 300 km civarı menzil. Evde şarj ünitesiyle birlikte verilir.",
     "Hatchback", "Kırmızı", "Elektrik", "Otomatik", 2022, 29000, 1180000, "Merkez", 0),
    ("Dacia", "Duster", "Duster 1.5 dCi 4x4 Prestige, köy yolu dostu",
     "Dört çeker, yerden yüksek. Bartın'ın yayla yollarında sorunsuz. Çeki demiri var.",
     "SUV", "Kahverengi", "Dizel", "Manuel", 2018, 118000, 935000, "Ulus", 16),
    ("Opel", "Astra", "Astra 1.4 Turbo Enjoy, LPG'li ekonomik",
     "Sonradan takılma LPG, ruhsata işli. Uzun yolda yakıt masrafı düşük.",
     "Hatchback", "Beyaz", "LPG", "Manuel", 2016, 142000, 590000, "Merkez", 18),
    ("BYD", "Atto 3", "BYD Atto 3 Comfort, elektrikli SUV",
     "Tam elektrikli SUV. Şarj kablosu ve kış lastikleriyle birlikte verilir.",
     "SUV", "Gri", "Elektrik", "Otomatik", 2023, 34000, 1590000, "Merkez", 5),
    ("MG", "MG4 Electric", "MG4 Electric Comfort, elektrikli hatchback",
     "Tam elektrikli hatchback. Evde ve istasyonda şarj edilebilir.",
     "Hatchback", "Kırmızı", "Elektrik", "Otomatik", 2023, 28000, 1390000, "Amasra", 7),
    ("Tesla", "Model Y", "Tesla Model Y Long Range, elektrikli SUV",
     "Tam elektrikli SUV. Panoramik cam tavan ve geniş bagaj alanı.",
     "SUV", "Gri", "Elektrik", "Otomatik", 2022, 48000, 2090000, "Ulus", 9),
]


def main():
    baglanti = baglan()
    try:
        semayi_kur(baglanti)
        with baglanti:  # tek işlem: ya hepsi yazılır ya hiçbiri
            for marka, modeller in MARKALAR.items():
                baglanti.execute("INSERT OR IGNORE INTO marka (ad) VALUES (?)", (marka,))
                marka_id = baglanti.execute("SELECT id FROM marka WHERE ad = ?", (marka,)).fetchone()["id"]
                for model in modeller:
                    baglanti.execute(
                        "INSERT OR IGNORE INTO model (marka_id, ad) VALUES (?, ?)", (marka_id, model)
                    )

            eklenen = 0
            for (marka, model, baslik, aciklama, kasa, renk, yakit, vites,
                 yil, km, fiyat, ilce, gun_once) in ORNEK_ILANLAR:
                var_mi = baglanti.execute(
                    "SELECT 1 FROM ilan WHERE ornek = 1 AND baslik = ?", (baslik,)
                ).fetchone()
                if var_mi:
                    baglanti.execute(
                        "UPDATE ilan SET renk = ? WHERE ornek = 1 AND baslik = ?", (renk, baslik)
                    )
                    continue
                model_id = baglanti.execute(
                    "SELECT model.id FROM model JOIN marka ON marka.id = model.marka_id "
                    "WHERE marka.ad = ? AND model.ad = ?",
                    (marka, model),
                ).fetchone()["id"]
                baglanti.execute(
                    "INSERT INTO ilan (baslik, aciklama, model_id, kasa, renk, yakit, vites, yil, km, fiyat, "
                    "ilce, durum, ornek, olusturma, karar_tarihi) "
                    "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'yayinda', 1, "
                    "datetime('now', ?), datetime('now', ?))",
                    (baslik, aciklama, model_id, kasa, renk, yakit, vites, yil, km, fiyat, ilce,
                     f"-{gun_once} days", f"-{gun_once} days"),
                )
                eklenen += 1

        toplam = baglanti.execute("SELECT count(*) FROM ilan WHERE durum = 'yayinda'").fetchone()[0]
        print(f"{eklenen} örnek ilan eklendi. Yayındaki ilan sayısı: {toplam}.")
    finally:
        baglanti.close()


if __name__ == "__main__":
    main()
