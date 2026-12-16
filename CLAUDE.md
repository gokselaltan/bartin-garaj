# BPR201 Final Projesi: Bartın Araç İlanları

> Sürüm 2: tema düğmesi, hava durumu ve küçük ekler listesi eklendi.
> Bu dosyanın adını `CLAUDE.md` yap ve repo köküne koy. Kod yazmadan önce tamamını oku.
> **[Ş]** şartnamede zorunlu. **[K]** bizim kararımız, Göksel değiştirebilir. "Denendi" yazanlar küçük bir deneme uygulamasında sınandı.

## 1. Proje

- Site adı: **Bartın Garaj** (çalışma adı, Göksel kesinleştirecek)
- Hedef kitle: "Bartın'da ikinci el araç almak veya satmak isteyen kişiler"
- Ziyaretçi ilanları arar ve süzer, kendi ilanını gönderir. İlan, yönetici onayından sonra herkese görünür.
- Eğitim projesidir. Örnek ilanlar uydurmadır ve sitede "Örnek ilan" etiketi taşır.
- Stajdaki projenin kodu ve verisi kullanılmaz.

**Kapsam dışı [K]:** üyelik, telefon, plaka, satıcı adı, ziyaretçinin fotoğraf yüklemesi, ziyaretçinin ilan silmesi, il ve mahalle, React, Bootstrap, CDN.

## 2. Teknoloji

- [Ş] HTML, CSS, düz JavaScript. Python + Flask. SQLite.
- [K] `sqlite3` modülü, ORM yok. Ek paketler: `Flask-WTF` (CSRF), `Flask-Limiter` (hız sınırı). Sürümler `requirements.txt` içinde sabitlenir.

```
bartin-garaj/
├── app.py              Uygulama ayarları, sayfalar, herkese açık API
├── yonetim.py          Yönetici girişi ve onay paneli (Blueprint)
├── dogrulama.py        İlan alanlarının denetimi
├── db.py               SQLite bağlantısı
├── hava.py             Open-Meteo'dan Bartın hava durumu
├── schema.sql
├── seed.py             Marka, model ve örnek ilanlar
├── yonetici_ekle.py    Yönetici hesabını terminalden oluşturur
├── requirements.txt
├── .gitignore          data/  .venv/  __pycache__/  .env
├── data/               site.db ve gizli_anahtar burada üretilir, repoya girmez
├── templates/          base, index, icerikler, ekle, hakkinda, yonetim_giris, yonetim (.html)
├── static/             style.css, script.js, tema.js, kasalar.svg, arabalar/ (yerel WebP), gorsel-kaynaklari.txt
├── screenshots/
├── README.md  AI_NOTLARI.md  TEST_NOTLARI.md  CLAUDE.md
```

## 3. Sayfalar

[Ş] Menü her sayfada aynı, adlar değişmez: **Ana Sayfa · İçerikler · Ekle · Hakkında**

- **Ana Sayfa (vitrin)** [K, Göksel'in kararı, 2026-12-16]: üstte şerit: site adı, hedef kitle, kısa tanıtım, yayındaki ilan sayısı, İçerikler bağlantısı [Ş]. Altında ilçe kartları (ilçe adı ve ilan sayısı, `/icerikler?ilce=...` bağlantısı), Bartın hava durumu kutusu [K] ve süzgeçsiz "Son eklenen ilanlar" (6 kart). Arama ve süzgeç Ana Sayfa'da yoktur; İçerikler'le aynı sayfa olmasın diye.
- **İçerikler** (başlık: "İlanlar"): solda arama ve süzgeçler, sağda kartlar. 390 px'te süzgeçler kartların üstüne iner. Arama testleri ve "normal arama" ekran görüntüsü bu sayfada yapılır [Ş]. `?ilce=` ile gelinirse o ilçe seçili açılır; doğrudan açılınca bütün süzgeçler "Hepsi"dir.
- **Ekle** (başlık: "İlan ver"): form. Gönderince "İlanın alındı, onaydan sonra yayınlanacak" mesajı.
- **Hakkında:** konuyu seçme gerekçesi ve ziyaretçiye faydası. Gerekçeyi Göksel yazar.
- **Yönetim** (`/yonetim`): menüde bağlantısı yoktur. Adresi gizlemek güvenlik sayılmaz, koruma giriş denetimidir.

## 4. Arama ve süzgeçler

- [Ş] Arama kutusu **yalnızca başlıkta** arar, yazdıkça çalışır. Kenar boşlukları ve harf büyüklüğü sonucu değiştirmez.
- [Ş] Veri sayfa açılırken API'den bir kez çekilir, süzme tarayıcıda yapılır.
- [Ş] Sayaç görünen kart sayısıdır. 0 sonuçta boş sonuç mesajı çıkar.
- [K] Süzgeçler: ilçe, marka, model, kasa, yakıt, vites, en yüksek fiyat. Başlangıçta hepsi "Hepsi". Marka seçilince model listesi daralır.
- **Temizle** arama kutusunu ve bütün süzgeçleri sıfırlar. Yoksa [Ş] "tüm kartları gösterir" kuralı bozulur.
- Türkçe harf kuralı (denendi), başlığa ve aramaya aynen uygulanır:

```js
metin.trim().toLocaleLowerCase("tr-TR").replaceAll("ı", "i")
```

## 5. Onay akışı

```
gönderildi → beklemede → yayinda
                       → reddedildi
```

**Dikkat, T7 [Ş]:** "Kart kaydet, sayfayı yenile, kart listede kalıcı görünür." Onay beklerken kart hiç görünmezse bu test kalır. Çözüm (denendi):

- İlan gönderen tarayıcıya imzalı oturum çerezinde rastgele bir kimlik verilir (`sahip`).
- Gönderen, kendi bekleyen ilanını listede **"Onay bekliyor"** etiketiyle görür. Başkaları görmez.
- Onaylanınca herkes görür.

**Dikkat, T8 [Ş]:** `SECRET_KEY` her açılışta yeniden üretilirse çerez geçersizleşir ve bekleyen ilan sunucu yeniden başlayınca gönderene görünmez olur (denendi). Anahtar ilk çalıştırmada `data/gizli_anahtar` dosyasına yazılır, sonra oradan okunur.

Yönetim panelinde: bekleyenler (en eski üstte), her ilanın bütün alanları, **Onayla** ve **Reddet**; ayrıca yayındakiler için **Yayından kaldır** (`reddedildi` olur). Karar sorgusu mevcut durumu da koşula koyar (`WHERE id = ? AND durum = 'beklemede'`), çift tıklama iki kez işlemez.

Yönetici hesabı `python yonetici_ekle.py` ile oluşturulur: şifre `getpass` ile sorulur, en az 12 karakterdir, veritabanına yalnızca özeti yazılır. Varsayılan şifre yoktur. README bu adımı anlatır ki hoca kendi hesabını açabilsin.

## 6. Veritabanı

```sql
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
```

Denenen tuzaklar:
- `STRICT` olmadan SQLite, yıla `"abc"` ve fiyata `10.5` yazılmasını kabul ediyor.
- `PRAGMA foreign_keys = ON` her bağlantıda açılmazsa olmayan model numarası kabul ediliyor.
- Bağlantı kapatılmazsa sonraki yazma "database is locked" hatası verebiliyor. Her istek sonunda kapat.

**seed.py:** 11 marka, 27 model ve 22 uydurma ilan (`ornek = 1`, `durum = 'yayinda'`); BYD Atto 3, MG4 Electric ve Tesla Model Y elektrikli örnekler arasındadır. Her örnek ilanın rengi veritabanında tutulur. [Ş] En az 5 kart. Tekrar çalışınca kayıtları çoğaltmaz, yalnızca kendi örnek ilanlarının renklerini günceller ve ziyaretçi ilanlarına dokunmaz.

Mevcut veritabanına `renk` sütunu yoksa `db.py` bunu `Belirtilmemiş` varsayılanıyla ekler; mevcut ilanlar korunur.

## 7. API

| Uç | Açıklama | Yanıt |
|---|---|---|
| `GET /api/ilanlar` | Yayındakiler ve gönderenin kendi bekleyenleri | 200 |
| `GET /api/secenekler` | Marka, model ve sabit listeler | 200 |
| `GET /api/hava` | Bartın'ın güncel hava durumu | 200, 503 |
| `POST /api/ilanlar` | Yeni ilan, her zaman `beklemede` | 201, 400, 413, 429 |

- Hatalar JSON döner: `{"hata": "...", "alanlar": {"baslik": "Başlık boş olamaz"}}`.
- `sahip` yanıtta yer almaz. Gönderenin ilanı `"benim": true` ile işaretlenir. İlan yanıtlarında `renk`; seçenekler yanıtında izin verilen `renkler` listesi bulunur.
- [Ş] Boş veya yalnızca boşluktan oluşan başlık 400 döner ve form hata mesajı gösterir. Formda `novalidate` kullan, yoksa tarayıcı isteği hiç göndermez ve sunucu denetimi T9'da kanıtlanamaz.

## 8. Güvenlik

Temel kural: **tarayıcıdan gelen hiçbir şeye güvenme, denetim sunucuda yapılır.**

| Saldırı | Önlem |
|---|---|
| Kendi ilanını onaylama: istekte `"durum": "yayinda"` göndermek | İzinli alan listesi. `durum`, `ornek`, `sahip` istekten asla okunmaz (denendi) |
| SQL injection | Bütün sorgular `?` parametreli. Metin birleştirerek SQL yazılmaz (denendi) |
| XSS: ilana script gömüp yöneticinin panelinde çalıştırmak | JS'te `textContent`, Jinja'da otomatik kaçış; `innerHTML` ve Jinja'nın `safe` süzgeci yasak. Ek katman: CSP başlığı |
| CSRF: yöneticiye fark ettirmeden onay tıklatmak | Bütün POST'larda CSRF belirteci (denendi), çerezde `SameSite=Lax`. Onay ve çıkış asla GET olmaz |
| Şifre deneme | 15 dakikada 5 hatalı giriş, sonra 429 (denendi). Tek mesaj: "Kullanıcı adı veya şifre hatalı" |
| Şifre sızması | `werkzeug.security` özeti. Şifre koda, README'ye, loga yazılmaz |
| Yetkisiz erişim | Her yönetim rotasında `@yonetici_gerekli`. Düğmeyi gizlemek yetmez (denendi) |
| Spam ilan | IP başına saatte 10 **başarılı** kayıt. Hatalı denemeler sayılmaz, T9 engellenmez (denendi) |
| Dev istek | `MAX_CONTENT_LENGTH = 16 KB`, sonra 413 (denendi) |
| Bilgi sızması | `debug=False`, kullanıcıya hata izi gösterilmez |
| Tıklama tuzağı | CSP `frame-ancestors 'none'` |
| Dış servisten gelen veri | Hava durumu sunucuda alınır, yalnızca beklenen alanlar okunur. Adres koddadır, kullanıcıdan adres veya koordinat alınmaz |

Yanıt başlıkları:
```
Content-Security-Policy: default-src 'self'; base-uri 'none'; form-action 'self'; frame-ancestors 'none'
X-Content-Type-Options: nosniff
Referrer-Policy: same-origin
```
Bu CSP yüzünden HTML içinde `<script>` bloğu, `onclick` ve `style="..."` kullanılmaz.

- Çerezler `HttpOnly` ve `SameSite=Lax`. HTTPS'te yayınlanırsa `Secure` de açılır.
- Yönetici oturumu 2 saatte biter, çıkış düğmesi vardır. Çıkış, `sahip` kimliğini silmez.
- [Ş] Repoda şifre, anahtar, `.env` yok. `data/` klasörü repoya da ZIP'e de girmez.
- **Bilinen sınırlar (rapora yazılır):** hız sınırı bellekte tutulur, yeniden başlatınca sıfırlanır; yerel çalışmada HTTPS yok; iki adımlı doğrulama yok.

## 9. Tasarım ve erişilebilirlik

### Tema düğmesi [K, Göksel'in kesin isteği]
- Aydınlık/karanlık düğmesi `base.html` içinde, yani yönetim dahil **her sayfada** durur.
- Renkler 1. aşamadan itibaren CSS değişkenidir: `:root` ve `[data-tema="karanlik"]`. Başka yerde doğrudan renk kodu yazılmaz.
- İlk ziyarette cihazın tercihi (`prefers-color-scheme`) geçerlidir. Seçim `localStorage`'da tutulur, erişim `try/catch` içindedir.
- `tema.js`, `<head>` içinde `style.css`'ten önce ve `defer` olmadan yüklenir. Yoksa karanlık temada sayfa açılırken beyaz parlar. CSP yüzünden satır içi script yazılamaz.
- Gerçek bir `<button>`dır. Metni veya `aria-label`'ı yapacağı işi söyler: "Karanlık temaya geç".
- Yazı ve arka plan karşıtlığı iki temada da en az 4,5:1.

### Genel

- [Ş] 390 px'te yatay taşma yok. Her alanın `<label>`'ı var, odak çerçevesi görünür, her şeye Tab ile ulaşılır.
- [K] Sayaç ve mesajlar `aria-live="polite"`. Hata mesajı ilgili alanın yanında.
- [K] Kartlarda marka/model ile eşleşen, yerel ve sıkıştırılmış temsili fotoğraf kullanılır; seed ilanlarında yıl ve kasa da eşleşmeye yardımcı olur. Fotoğraf dosyaları veritabanına yazılmaz ve kartta "Temsili fotoğraf" etiketi görünür. Görsel oranı geniş ekranda 16:9, dar ekranda 4:3'tür. Kaynak ve lisanslar `static/gorsel-kaynaklari.txt` içinde belirtilir ve Hakkında sayfasından açılır. Fotoğraf yoksa kasa tipine göre özgün çizim gösterilir. Marka logosu kullanılmaz.
- [K] İlanın gövde rengi kontrollü seçeneklerden seçilir ve kartın özelliklerinde gösterilir. Elektrikli örnek ilanlar Opel Corsa-e'nin yanına BYD Atto 3, MG4 Electric ve Tesla Model Y'yi ekler; marka/model için yerel temsili görseller kullanılır.

### Hava durumu [K, Göksel'in kesin isteği]
- Kaynak: **Open-Meteo** (`api.open-meteo.com/v1/forecast`), enlem 41.63, boylam 32.34. Anahtar istemez. `current=temperature_2m,apparent_temperature,weather_code,wind_speed_10m,is_day`, `timezone=Europe/Istanbul`.
- İstek tarayıcıdan değil **sunucudan** atılır (`hava.py`, standart `urllib`). Böylece CSP gevşetilmez.
- Zaman aşımı 3 saniye. Başarılı yanıt 10 dakika, hata 60 saniye bellekte tutulur (denendi). Her ziyaretçide yeniden istek atılmaz.
- Bağlantı yok, yavaş yanıt, HTTP hatası, bozuk JSON, eksik alan: hepsinde `/api/hava` 503 döner (hata yakalama denendi).
- Tarayıcıda hem 503 hem bağlantı hatası aynı kısa yazıyı gösterir: **"Hava durumu şu an alınamıyor."** Sayfanın kalanı etkilenmez, konsola yakalanmamış hata düşmez.
- Ana Sayfa hava durumunu beklemeden açılır, kutu sonradan dolar.
- Gösterilen: derece, hissedilen, durum, rüzgâr, verinin saati. WMO kodu Türkçeye çevrilir, tanınmayan kodda yalnızca derece gösterilir.
- Kutunun altında kaynak yazılır: "Hava verisi: Open-Meteo.com (CC BY 4.0)", bağlantılı. Raporun kaynaklarına da girer.
- Veri model hesabıdır, Bartın'daki bir istasyonun ölçümü değildir. Raporda böyle anlatılır.

### Küçük ekler [K]
Yalnızca Göksel'in `[x]` koyduklarını yap, 7. aşamada.

- [ ] Sıralama: en yeni, fiyat, km, yıl. Sayaç ve arama etkilenmez. Temizle "en yeni"ye döndürür.
- [ ] Fiyat ve km yazarken binlik nokta: `845.000`. Sunucuya tam sayı gider.
- [ ] İlan tarihi "3 gün önce" biçiminde.
- [ ] Yağışlı havada hava kutusunda ipucu: "Islak boyada çizikler zor görünür, aracı kuruyken incele."
- [ ] Siteye uygun 404 sayfası, İçerikler bağlantısıyla.
- [ ] Yönetim panelinde "3 ilan onay bekliyor" sayacı.

## 10. Testler

[Ş] `TEST_NOTLARI.md`: girdi, beklenen, gerçekleşen, geçti/kaldı, ekran görüntüsü. **Çalıştırılmamış test "geçti" yazılmaz.**

| No | Test | Beklenen |
|---|---|---|
| T1 | Başlığın ayırt edici bölümünü yaz | Yalnızca eşleşenler, sayaç doğru |
| T2 | Harf büyüklüğünü değiştir, kenarlara boşluk ekle | Aynı başlıklar |
| T3 | Olmayan ifade | Sayaç 0, boş sonuç mesajı |
| T4 | Temizle; sonra yalnızca boşluk | İkisinde de tüm kartlar |
| T5 | Her sayfada menü bağlantıları | Doğru sayfalar |
| T6 | 390 px ve Tab | Taşma yok, alanlara ulaşılır |
| T7 | İlan ver, sayfayı yenile | Kart "Onay bekliyor" etiketiyle listede |
| T8 | Sunucuyu durdur, başlat | Bütün kayıtlar ve bekleyen ilan duruyor |
| T9 | Boş başlık gönder | Kayıt yok, hata mesajı |

[K] Ek güvenlik testleri, ayrı tabloda:

| No | Test | Beklenen |
|---|---|---|
| G1 | Gizli pencerede listeyi aç | Bekleyen ilan görünmez; onaydan sonra görünür |
| G2 | İstekte `"durum": "yayinda"` gönder | Kayıt yine `beklemede` |
| G3 | Başlığa `<img src=x onerror=alert(1)>` yaz | Listede ve panelde düz metin |
| G4 | Girişsiz `/yonetim` ve onay isteği | Girişe yönlenir, istek reddedilir |
| G5 | Kullanıcı adına `admin' --` yaz | Giriş olmaz |
| G6 | 6 kez yanlış şifre | 6. denemede 429 |
| G7 | CSRF belirteci olmadan POST | 400 |

[K] Ek özellik testleri:

| No | Test | Beklenen |
|---|---|---|
| E1 | Temayı değiştir, başka sayfaya geç, yenile | Seçim korunur, beyaz parlama olmaz |
| E2 | İnternet açıkken Ana Sayfa | Derece, durum ve saat görünür |
| E3 | İnterneti kes, **sunucuyu yeniden başlat**, Ana Sayfa'yı aç | Kısa uyarı yazısı; ilanlar ve arama çalışır |

E3'te sunucu yeniden başlatılmazsa bellekteki son veri 10 dakikaya kadar görünebilir. Bu hata değildir.

## 11. Yapay zekâ kaydı (AI_NOTLARI.md) [Ş]

- En az 5 prompt: tarih, araç, amaç, **tam metin**, yanıt özeti, karar, gerekçe. Planlama sohbeti de dürüstçe yazılır.
- Claude Code: her aşama sonunda Göksel'in promptunu **kelimesi kelimesine** ekle. Kısaltma, düzeltme, sonradan prompt uydurma.
- Karar ve gerekçeyi doldurma, `> GÖKSEL YAZACAK` bırak.
- İki kod açıklamasını (bir event listener, arama süzme koşulu) **Göksel yazar**. Sen yalnızca kod parçasını ve dosya adını koy.

## 12. Aşamalar

[Ş] En az 5 anlamlı commit. Her aşama çalışır durumda biter.

1. İskelet: Flask, `base.html`, dört sayfa, menü, tema düğmesi ve renk değişkenleri
2. Veritabanı: şema, `db.py`, `seed.py`, `GET` uçları
3. İçerikler: kartlar, arama, süzgeçler
4. İlan ver: form, doğrulama, CSRF, `sahip` ve "Onay bekliyor"
5. Yönetim: hesap oluşturma, giriş, onay paneli
6. Güvenlik: başlıklar, hız sınırları, G1–G7
7. Tasarım, iki tema, mobil, klavye erişimi, hava durumu ve seçilen küçük ekler
8. T1–T9 ve E1–E3, ekran görüntüleri, README

Her aşama sonunda **dur**: ne yaptığını kısaca anlat, o aşamanın kodundan Göksel'e 2 soru sor, onay bekle. Commit ve push yalnızca Göksel isteyince. Sonraki aşamanın işine erken başlama.

## 13. Teslim [Ş]

- [ ] `ÖĞRNO_GOKSEL_ALTAN.zip` ve `.pdf`. Ad kuralı hocanın, sürüm numarası eklenmez.
- [ ] ZIP'te tek ana klasör; içinde ZIP, `.venv`, `.git`, `data/` içeriği yok.
- [ ] README: amaç, kurulum, seed, yönetici oluşturma, çalıştırma, şema, API, GitHub bağlantısı.
- [ ] README adımları temiz klasörde baştan sona denendi.
- [ ] Repo hocaya açık, gizli pencerede denendi.
- [ ] 5 ekran görüntüsü ZIP'te ve raporda: ana sayfa (ilk sırada), arama, boş sonuç, form ve yeni kart, 390 px. Ek olarak onay paneli.
- [ ] Rapor sırası: kapak, GitHub, tanım, mimari, yapay zekâ kaydı, kod açıklamaları, testler, görüntüler, commit geçmişi, sonuç, kaynaklar.
- [ ] Doğru dersin Classroom'una yüklendi, "Teslim et" onaylandı.
