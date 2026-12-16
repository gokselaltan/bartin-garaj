"""İlan alanlarının denetimi.

2. aşama: yalnızca sabit listeler. Bunlar schema.sql'deki CHECK kurallarıyla aynı olmalıdır.
Gönderilen ilanın denetimi 4. aşamada buraya eklenecek.
"""

KASALAR = ["Sedan", "Hatchback", "SUV", "Station wagon", "Ticari"]
RENKLER = [
    "Beyaz", "Siyah", "Gri", "Gümüş", "Kırmızı", "Mavi", "Lacivert", "Yeşil",
    "Kahverengi", "Bej", "Sarı", "Turuncu", "Mor", "Diğer", "Belirtilmemiş",
]
YAKITLAR = ["Benzin", "Dizel", "LPG", "Hibrit", "Elektrik"]
VITESLER = ["Manuel", "Otomatik"]
ILCELER = ["Merkez", "Amasra", "Kurucaşile", "Ulus"]
