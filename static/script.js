// İlan kartları.
// - İçerikler: bütün ilanlar, arama ve süzgeçler. Veri sayfa açılırken API'den BİR KEZ çekilir;
//   süzme tamamen tarayıcıda yapılır.
// - Ana Sayfa (vitrin): son eklenen birkaç ilan, süzgeç yok.
// Güvenlik: kart içeriği yalnızca textContent ile yazılır, innerHTML kullanılmaz (XSS'e karşı).
(function () {
  "use strict";

  const kartListesi = document.getElementById("kartlar"); // İçerikler
  const vitrinListesi = document.getElementById("vitrin-kartlari"); // Ana Sayfa
  if (!kartListesi && !vitrinListesi) {
    return; // Bu sayfada ilan kartı yok.
  }

  const VITRIN_KART_SAYISI = 6;

  const form = document.getElementById("suzgec-formu");
  const alanlar = document.getElementById("suzgec-alanlari"); // veri gelene kadar kapalı
  const arama = document.getElementById("ara");
  const ilce = document.getElementById("ilce");
  const marka = document.getElementById("marka");
  const model = document.getElementById("model");
  const kasa = document.getElementById("kasa");
  const yakit = document.getElementById("yakit");
  const vites = document.getElementById("vites");
  const fiyat = document.getElementById("fiyat");
  const temizle = document.getElementById("temizle");
  const sayac = document.getElementById("sayac");
  const bosSonuc = document.getElementById("bos-sonuc");
  const durumMesaji = document.getElementById("durum-mesaji");

  const SVG = "http://www.w3.org/2000/svg";
  const KASA_SIMGESI = {
    "Sedan": "sedan",
    "Hatchback": "hatchback",
    "SUV": "suv",
    "Station wagon": "stationwagon",
    "Ticari": "ticari",
  };
  const MODEL_FOTOGRAFLARI = new Map([
    ["BYD|Atto 3", "/static/arabalar/byd-atto-3.webp"],
    ["Dacia|Duster", "/static/arabalar/dacia-duster.webp"],
    ["Dacia|Sandero", "/static/arabalar/dacia-sandero.webp"],
    ["Dacia|Logan", "/static/arabalar/dacia-logan.webp"],
    ["Fiat|Egea", "/static/arabalar/fiat-egea.webp"],
    ["Fiat|Doblo", "/static/arabalar/fiat-doblo.webp"],
    ["Fiat|Linea", "/static/arabalar/fiat-linea.webp"],
    ["Ford|Focus", "/static/arabalar/ford-focus.webp"],
    ["Ford|Fiesta", "/static/arabalar/ford-fiesta.webp"],
    ["Ford|Transit Courier", "/static/arabalar/ford-transit-courier.webp"],
    ["MG|MG4 Electric", "/static/arabalar/mg4-electric.webp"],
    ["Hyundai|i20", "/static/arabalar/hyundai-i20.webp"],
    ["Hyundai|Accent Blue", "/static/arabalar/hyundai-accent-blue.webp"],
    ["Hyundai|Tucson", "/static/arabalar/hyundai-tucson.webp"],
    ["Opel|Astra", "/static/arabalar/opel-astra.webp"],
    ["Opel|Corsa", "/static/arabalar/opel-corsa.webp"],
    ["Opel|Insignia", "/static/arabalar/opel-insignia.webp"],
    ["Renault|Clio", "/static/arabalar/renault-clio.webp"],
    ["Renault|Megane", "/static/arabalar/renault-megane.webp"],
    ["Renault|Symbol", "/static/arabalar/renault-symbol.webp"],
    ["Toyota|Corolla", "/static/arabalar/toyota-corolla.webp"],
    ["Toyota|Yaris", "/static/arabalar/toyota-yaris.webp"],
    ["Toyota|C-HR", "/static/arabalar/toyota-c-hr.webp"],
    ["Tesla|Model Y", "/static/arabalar/tesla-model-y.webp"],
    ["Volkswagen|Golf", "/static/arabalar/volkswagen-golf.webp"],
    ["Volkswagen|Passat", "/static/arabalar/volkswagen-passat.webp"],
    ["Volkswagen|Caddy", "/static/arabalar/volkswagen-caddy.webp"],
  ]);
  const sayi = new Intl.NumberFormat("tr-TR");

  let ilanlar = []; // { veri, kart, arananBaslik }
  let markalar = [];

  // Türkçe harf kuralı (CLAUDE.md, 4. bölüm). Başlığa da aramaya da aynen uygulanır.
  // "I" tr-TR'de "ı" olur; sonra "ı" → "i". Böylece "ışık", "IŞIK", "isik" aynı sayılır.
  function normallestir(metin) {
    return metin.trim().toLocaleLowerCase("tr-TR").replaceAll("ı", "i");
  }

  // ---------- Yardımcılar ----------

  function ogeOlustur(etiket, sinif, metin) {
    const oge = document.createElement(etiket);
    if (sinif) {
      oge.className = sinif;
    }
    if (metin !== undefined) {
      oge.textContent = metin;
    }
    return oge;
  }

  function secenekEkle(liste, deger, metin) {
    const secenek = document.createElement("option");
    secenek.value = String(deger);
    secenek.textContent = metin;
    liste.appendChild(secenek);
    return secenek;
  }

  // Kasa tipinin çizimi: static/kasalar.svg içindeki bir <symbol>'e başvurur.
  function kasaCizimi(kasaTipi) {
    const svg = document.createElementNS(SVG, "svg");
    svg.setAttribute("viewBox", "0 0 120 60");
    svg.setAttribute("aria-hidden", "true");
    svg.setAttribute("focusable", "false");
    const kullan = document.createElementNS(SVG, "use");
    kullan.setAttribute("href", "/static/kasalar.svg#" + (KASA_SIMGESI[kasaTipi] || "sedan"));
    svg.appendChild(kullan);
    return svg;
  }

  // ---------- Kart ----------

  function kartOlustur(ilan) {
    const li = ogeOlustur("li", "kart");
    const makale = ogeOlustur("article", "kart-ic");
    const baslikId = "ilan-" + ilan.id;
    makale.setAttribute("aria-labelledby", baslikId);

    const gorsel = ogeOlustur("div", "kart-gorsel");
    const etiketler = ogeOlustur("div", "etiketler");
    const fotografYolu = MODEL_FOTOGRAFLARI.get(ilan.marka + "|" + ilan.model);
    if (fotografYolu) {
      const fotograf = ogeOlustur("img", "kart-fotografi");
      const fotografEtiketi = ogeOlustur("span", "etiket", "Temsili fotoğraf");
      fotograf.src = fotografYolu;
      fotograf.alt = "Temsili fotoğraf: " + ilan.marka + " " + ilan.model;
      fotograf.loading = "lazy";
      fotograf.decoding = "async";
      // Fotoğraf yüklenemezse yerine kasa çizimi gelir; "Temsili fotoğraf" etiketi de kalkar.
      fotograf.addEventListener("error", function () {
        gorsel.replaceChild(kasaCizimi(ilan.kasa), fotograf);
        fotografEtiketi.remove();
      }, { once: true });
      gorsel.appendChild(fotograf);
      etiketler.appendChild(fotografEtiketi);
    } else {
      gorsel.appendChild(kasaCizimi(ilan.kasa));
    }
    if (ilan.ornek) {
      etiketler.appendChild(ogeOlustur("span", "etiket", "Örnek ilan"));
    }
    gorsel.appendChild(etiketler);
    makale.appendChild(gorsel);

    const govde = ogeOlustur("div", "kart-govde");
    const baslik = ogeOlustur("h3", "kart-baslik", ilan.baslik);
    baslik.id = baslikId;
    govde.appendChild(baslik);
    govde.appendChild(ogeOlustur("p", "kart-arac", ilan.marka + " " + ilan.model));
    govde.appendChild(ogeOlustur("p", "fiyat", sayi.format(ilan.fiyat) + " TL"));

    const ozellikler = ogeOlustur("ul", "ozellikler");
    ozellikler.setAttribute("aria-label", "Özellikler");
    const renk = typeof ilan.renk === "string" && ilan.renk.trim()
      ? ilan.renk.trim()
      : "Belirtilmemiş";
    [
      ilan.yil,
      sayi.format(ilan.km) + " km",
      ilan.yakit,
      ilan.vites,
      ilan.kasa,
      renk,
    ].forEach(function (bilgi) {
      ozellikler.appendChild(ogeOlustur("li", "", String(bilgi)));
    });
    govde.appendChild(ozellikler);

    govde.appendChild(ogeOlustur("p", "aciklama", ilan.aciklama));
    govde.appendChild(ogeOlustur("p", "konum", ilan.ilce + ", Bartın"));

    makale.appendChild(govde);
    li.appendChild(makale);
    return li;
  }

  // ---------- Süzgeç seçenekleri ----------

  function sabitListeyiDoldur(liste, degerler) {
    degerler.forEach(function (deger) {
      secenekEkle(liste, deger, deger);
    });
  }

  // Marka seçiliyse yalnızca o markanın modelleri; "Hepsi"yse bütün modeller markalara göre gruplu.
  function modelleriDoldur() {
    const onceki = model.value;
    while (model.children.length > 1) {
      model.removeChild(model.lastElementChild); // ilk seçenek "Hepsi" kalır
    }

    const seciliMarka = markalar.find(function (m) {
      return String(m.id) === marka.value;
    });
    if (seciliMarka) {
      seciliMarka.modeller.forEach(function (m) {
        secenekEkle(model, m.id, m.ad);
      });
    } else {
      markalar.forEach(function (m) {
        const grup = document.createElement("optgroup");
        grup.label = m.ad;
        m.modeller.forEach(function (mod) {
          secenekEkle(grup, mod.id, mod.ad);
        });
        model.appendChild(grup);
      });
    }

    // Önceki model yeni listede yoksa "Hepsi"ye döner.
    model.value = onceki;
    if (model.value !== onceki) {
      model.value = "";
    }
  }

  // ---------- Süzme ----------

  function listeyiSuz() {
    const s = {
      arama: normallestir(arama.value),
      ilce: ilce.value,
      marka: marka.value,
      model: model.value,
      kasa: kasa.value,
      yakit: yakit.value,
      vites: vites.value,
      fiyat: fiyat.value === "" ? Infinity : Number(fiyat.value),
    };

    let gorunen = 0;
    ilanlar.forEach(function (oge) {
      const ilan = oge.veri;
      const eslesir =
        oge.arananBaslik.includes(s.arama) &&
        (s.ilce === "" || ilan.ilce === s.ilce) &&
        (s.marka === "" || String(ilan.marka_id) === s.marka) &&
        (s.model === "" || String(ilan.model_id) === s.model) &&
        (s.kasa === "" || ilan.kasa === s.kasa) &&
        (s.yakit === "" || ilan.yakit === s.yakit) &&
        (s.vites === "" || ilan.vites === s.vites) &&
        ilan.fiyat <= s.fiyat;

      oge.kart.hidden = !eslesir;
      if (eslesir) {
        gorunen += 1;
      }
    });

    sayac.textContent = gorunen + " ilan gösteriliyor";
    bosSonuc.hidden = gorunen !== 0;
  }

  // Adres çubuğundaki ?ilce= değerini seçili ilçeyle aynı tutar. Böylece Ana Sayfa'daki
  // "Amasra" bağlantısıyla gelen ziyaretçi sayfayı yenilediğinde aynı süzgeci görür.
  function adresiGuncelle() {
    const adres = new URL(window.location.href);
    if (ilce.value) {
      adres.searchParams.set("ilce", ilce.value);
    } else {
      adres.searchParams.delete("ilce");
    }
    window.history.replaceState(null, "", adres);
  }

  // ---------- Olaylar (yalnızca İçerikler) ----------

  function olaylariBagla() {
    // Formdaki herhangi bir alan değişince (yazarken de) liste yeniden süzülür.
    form.addEventListener("input", function (olay) {
      if (olay.target === marka) {
        modelleriDoldur();
      }
      if (olay.target === ilce) {
        adresiGuncelle();
      }
      listeyiSuz();
    });

    // Arama kutusunda Enter'a basınca sayfa yenilenmesin.
    form.addEventListener("submit", function (olay) {
      olay.preventDefault();
    });

    // Temizle: arama kutusu ve BÜTÜN süzgeçler sıfırlanır, tüm kartlar görünür.
    temizle.addEventListener("click", function () {
      form.reset();
      modelleriDoldur();
      adresiGuncelle();
      listeyiSuz();
      arama.focus();
    });
  }

  // ---------- Başlangıç: veriyi bir kez çek ----------

  async function jsonAl(adres) {
    const yanit = await fetch(adres, { headers: { Accept: "application/json" } });
    if (!yanit.ok) {
      throw new Error(adres + " " + yanit.status);
    }
    return yanit.json();
  }

  // İçerikler: bütün ilanlar ve süzgeç seçenekleri.
  async function listeyiBaslat() {
    olaylariBagla();
    try {
      const [ilanVerisi, secenekler] = await Promise.all([
        jsonAl("/api/ilanlar"),
        jsonAl("/api/secenekler"),
      ]);

      markalar = secenekler.markalar;
      sabitListeyiDoldur(ilce, secenekler.ilceler);
      sabitListeyiDoldur(kasa, secenekler.kasalar);
      sabitListeyiDoldur(yakit, secenekler.yakitlar);
      sabitListeyiDoldur(vites, secenekler.vitesler);
      markalar.forEach(function (m) {
        secenekEkle(marka, m.id, m.ad);
      });
      modelleriDoldur();

      // Ana Sayfa'daki ilçe bağlantısından gelindiyse (/icerikler?ilce=Amasra) o ilçeyi seç.
      // Yalnızca listede olan bir ilçe kabul edilir.
      const adrestekiIlce = new URLSearchParams(window.location.search).get("ilce");
      if (adrestekiIlce && secenekler.ilceler.includes(adrestekiIlce)) {
        ilce.value = adrestekiIlce;
      }

      const parca = document.createDocumentFragment();
      ilanlar = ilanVerisi.map(function (ilan) {
        const kart = kartOlustur(ilan);
        parca.appendChild(kart);
        return { veri: ilan, kart: kart, arananBaslik: normallestir(ilan.baslik) };
      });
      kartListesi.appendChild(parca);

      durumMesaji.hidden = true;
      alanlar.disabled = false;
      listeyiSuz();
    } catch (hata) {
      durumMesaji.textContent = "İlanlar yüklenemedi. Sayfayı yenilemeyi dene.";
      sayac.textContent = "";
    }
  }

  // Ana Sayfa: API ilanları en yenisi önce verir; ilk birkaçı gösterilir.
  async function vitriniBaslat() {
    try {
      const ilanVerisi = await jsonAl("/api/ilanlar");
      const parca = document.createDocumentFragment();
      ilanVerisi.slice(0, VITRIN_KART_SAYISI).forEach(function (ilan) {
        parca.appendChild(kartOlustur(ilan));
      });
      vitrinListesi.appendChild(parca);
      if (ilanVerisi.length === 0) {
        durumMesaji.textContent = "Henüz yayında ilan yok.";
      } else {
        durumMesaji.hidden = true;
      }
    } catch (hata) {
      durumMesaji.textContent = "İlanlar yüklenemedi. Sayfayı yenilemeyi dene.";
    }
  }

  if (kartListesi) {
    listeyiBaslat();
  } else {
    vitriniBaslat();
  }
})();
