"""Bartın Garaj: uygulama ayarları, sayfalar ve herkese açık API."""
from flask import Flask, jsonify, render_template

import db
from dogrulama import ILCELER, KASALAR, RENKLER, VITESLER, YAKITLAR

SITE_ADI = "Bartın Garaj"
HEDEF_KITLE = "Bartın'da ikinci el araç almak veya satmak isteyen kişiler"

# Menü sırası ve adları şartnamede sabittir: Ana Sayfa · İçerikler · Ekle · Hakkında
MENU = [
    ("ana_sayfa", "Ana Sayfa"),
    ("icerikler", "İçerikler"),
    ("ekle", "Ekle"),
    ("hakkinda", "Hakkında"),
]

# "En yüksek fiyat" süzgecinin seçenekleri (TL)
FIYAT_SINIRLARI = [500_000, 750_000, 1_000_000, 1_250_000, 1_500_000]

app = Flask(__name__)
app.json.ensure_ascii = False  # JSON'da Türkçe harfler ş yerine ş olarak görünsün
db.uygulamaya_bagla(app)


@app.context_processor
def ortak_degiskenler():
    """Her şablona site adını ve menüyü verir."""
    return {"site_adi": SITE_ADI, "hedef_kitle": HEDEF_KITLE, "menu": MENU}


def ilce_sayilari():
    """Her ilçedeki yayındaki ilan sayısı. İlanı olmayan ilçe de 0 ile listede kalır."""
    satirlar = db.db().execute(
        "SELECT ilce, count(*) AS sayi FROM ilan WHERE durum = 'yayinda' GROUP BY ilce"
    ).fetchall()
    sayilar = {satir["ilce"]: satir["sayi"] for satir in satirlar}
    return [(ilce, sayilar.get(ilce, 0)) for ilce in ILCELER]


# ---------- Sayfalar ----------

@app.get("/")
def ana_sayfa():
    """Vitrin: tanıtım şeridi, ilçeye göre bağlantılar, son eklenen ilanlar (script.js doldurur)."""
    ilceler = ilce_sayilari()
    return render_template(
        "index.html",
        ilan_sayisi=sum(sayi for _, sayi in ilceler),
        ilceler=ilceler,
    )


@app.get("/icerikler")
def icerikler():
    return render_template("icerikler.html", fiyat_sinirlari=FIYAT_SINIRLARI)


@app.get("/ekle")
def ekle():
    return render_template("ekle.html")


@app.get("/hakkinda")
def hakkinda():
    return render_template("hakkinda.html")


# ---------- API ----------

@app.get("/api/ilanlar")
def api_ilanlar():
    """Yayındaki ilanlar, en yenisi önce.

    4. aşamada gönderenin kendi bekleyen ilanları da eklenecek ("benim": true).
    `sahip` sütunu hiçbir zaman yanıta konmaz.
    """
    satirlar = db.db().execute(
        """
        SELECT ilan.id, ilan.baslik, ilan.aciklama, ilan.kasa, ilan.renk, ilan.yakit, ilan.vites,
               ilan.yil, ilan.km, ilan.fiyat, ilan.ilce, ilan.durum, ilan.ornek, ilan.olusturma,
               model.id AS model_id, model.ad AS model, marka.id AS marka_id, marka.ad AS marka
        FROM ilan
        JOIN model ON model.id = ilan.model_id
        JOIN marka ON marka.id = model.marka_id
        WHERE ilan.durum = 'yayinda'
        ORDER BY ilan.olusturma DESC, ilan.id DESC
        """
    ).fetchall()
    ilanlar = []
    for satir in satirlar:
        ilan = dict(satir)
        renk = ilan.get("renk")
        ilan["renk"] = renk.strip() if isinstance(renk, str) and renk.strip() else "Belirtilmemiş"
        ilan["ornek"] = bool(ilan["ornek"])
        ilanlar.append(ilan)
    return jsonify(ilanlar)


@app.get("/api/secenekler")
def api_secenekler():
    """Süzgeçlerin ve formun seçenekleri: markalar (modelleriyle) ve sabit listeler."""
    baglanti = db.db()
    markalar = []
    for marka in baglanti.execute("SELECT id, ad FROM marka ORDER BY ad"):
        modeller = baglanti.execute(
            "SELECT id, ad FROM model WHERE marka_id = ? ORDER BY ad", (marka["id"],)
        ).fetchall()
        markalar.append({
            "id": marka["id"],
            "ad": marka["ad"],
            "modeller": [{"id": m["id"], "ad": m["ad"]} for m in modeller],
        })
    return jsonify({
        "markalar": markalar,
        "kasalar": KASALAR,
        "renkler": RENKLER,
        "yakitlar": YAKITLAR,
        "vitesler": VITESLER,
        "ilceler": ILCELER,
    })


if __name__ == "__main__":
    # debug=False: kullanıcıya hata izi gösterilmez (CLAUDE.md, 8. bölüm)
    app.run(debug=False)
