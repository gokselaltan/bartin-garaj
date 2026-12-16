# Yapay Zekâ Kaydı

Bu dosya projede kullanılan yapay zekâ araçlarının kaydıdır. Promptlar kelimesi kelimesine yazılır.
"Karar" ve "Gerekçe" alanlarını Göksel doldurur.

## Planlama sohbeti

> GÖKSEL YAZACAK (CLAUDE.md'nin hazırlandığı planlama sohbeti: tarih, araç, promptlar, özet)

---

## 1. aşama: İskelet

- **Tarih:** 2026-12-16
- **Araç:** Claude Code (Claude Opus 5.5), Claude masaüstü uygulaması
- **Amaç:** CLAUDE.md'deki planın 1. aşaması: Flask iskeleti, `base.html`, dört sayfa, menü, tema düğmesi ve renk değişkenleri.

**Prompt (tam metin):**

```
@"C:\Users\gksel\OneDrive\Desktop\Eğitim Materyalleri\İnternet Tabanlı Programlama\BPR201_CLAUDE_v2.md"
Sen buna çalışmaya bir başla. Sonra seninle tartışalım.
```

**Yanıt özeti:**
- `app.py`: dört sayfa rotası (`/`, `/icerikler`, `/ekle`, `/hakkinda`), menü listesi ve site adı tek yerde, `debug=False`.
- `templates/base.html`: ortak menü (bulunulan sayfa `aria-current="page"`), "İçeriğe geç" bağlantısı, tema düğmesi, alt bilgi.
- `static/tema.js`: `<head>` içinde, `style.css`'ten önce, `defer` olmadan. Kayıtlı seçim yoksa cihaz tercihi; `localStorage` erişimi `try/catch` içinde. Düğme JavaScript yoksa gizli kalır.
- `static/style.css`: bütün renkler `:root` ve `[data-tema="karanlik"]` içinde değişken. Karşıtlıklar hesaplandı (yazı en düşük 6,9:1, çerçeve en düşük 3,5:1).
- `CLAUDE.md`, `.gitignore`, `requirements.txt` (sürümler sabit).

**Karar:**
> GÖKSEL YAZACAK

**Gerekçe:**
> GÖKSEL YAZACAK

---

## 1. aşama, düzeltme: Kayan tema anahtarı

- **Tarih:** 2026-12-16
- **Araç:** Claude Code (Claude Opus 5.5), Claude masaüstü uygulaması
- **Amaç:** Yazılı tema düğmesini güneş ve ay simgeli, kayan bir anahtara çevirmek.

**Prompt (tam metin):**

```
Karanlık aydınlık tema geçişini direkt olarak bir tarafta güneş diğer tarafta ay olacak şekilde butonun sağa sola gitmesi şeklinde tasarla.
```

**Yanıt özeti:**
- Düğme yine gerçek bir `<button>`. İçinde solda güneş, sağda ay (özgün, satır içi SVG) ve kayan bir topuz var. Topuz aydınlıkta solda, karanlıkta sağda duruyor.
- Simgeler `aria-hidden`. Düğmenin adı ekranda görünmeyen bir metinden geliyor ve yapacağı işi söylüyor ("Karanlık temaya geç"); aynı metin fare ipucu (`title`) olarak da çıkıyor.
- Kayma 0,25 sn'lik CSS geçişi; "hareketi azalt" tercihinde kapanıyor. Renkler yine yalnızca değişkenlerden geliyor.

**Karar:**
> GÖKSEL YAZACAK

**Gerekçe:**
> GÖKSEL YAZACAK

---

## 2. ve 3. aşama: Veritabanı, API, kartlar, arama ve süzgeçler; tasarım

- **Tarih:** 2026-12-16
- **Araç:** Claude Code (Claude Opus 5.5), Claude masaüstü uygulaması
- **Amaç:** Siteyi güzelleştirmek; Ana Sayfa'yı solda süzgeçler, ortada araç kartları olacak biçimde düzenlemek.

**Prompt (tam metin).** Mesajla birlikte hocanın derste verdiği örnek arayüz promptunun ekran görüntüsü de gönderildi. Görüntüdeki metin:

```
"Projedeki server.js API yapısıyla tam uyumlu public/index.html dosyasını tek dosya halinde (HTML, CSS ve JavaScript içinde) oluştur. Sayfa ortalanmış, açık temalı, modern kart tasarımına sahip olsun. Üst bölümde 'Kitap Adı' ve 'Yazar' input kutuları ile 'Kitap Ekle' butonu yer alsın. Sayfa yüklendiğinde fetch('/api/kitaplar') ile veritabanındaki kayıtları çekip şık bir tabloda listele. Her satırda kitap adı, yazar, durum etiketi (Okundu / Okunmadı), durumu değiştiren 'Durum Değiştir' (PUT isteği) butonu ve kaydı kaldıran kırmızı 'Sil' (DELETE isteği) butonu bulunsun. Tüm işlemler sayfa yenilenmeden gerçekleşsin."
```

Mesajın metni:

```
Hocamızın derste verdiği arayüz promptunu da sallıyorum sana. Şu siteyi güzelleştirelim. Bu arada anasayfa direkt olarak sol tarafta filtreler ve ana ekranda da araba kartları olacak şekilde düzenlensin.
```

**Claude'un sorduğu iki soru ve Göksel'in seçimleri:**
1. Şartname Ana Sayfa'da site adı, hedef kitle, kısa tanıtım, içerik sayısı ve İçerikler bağlantısını istiyor; arama İçerikler'de isteniyor. Seçilen: "Üstte ince şerit + altta liste". Ana Sayfa'nın üstünde şartnamenin istediği şerit, altında İçerikler'le aynı liste.
2. Kartlar veriye dayandığı için sıra. Seçilen: "2. ve 3. aşamayı şimdi yap".

**Yanıt özeti:**
- Hocanın promptundan yalnızca görsel yön alındı (ortalanmış, açık tema, modern kartlar). "Tek dosya, CSS ve JS içinde" kısmı uygulanmadı: projenin CSP kuralı satır içi script ve stile izin vermiyor, rubrik de ortak `style.css` istiyor.
- 2. aşama: `schema.sql` (STRICT tablolar), `db.py` (her istekte bağlantı, `foreign_keys = ON`, istek sonunda kapatma), `seed.py` (8 marka, 24 model, 19 uydurma örnek ilan; tekrar çalışınca çoğaltmıyor), `GET /api/ilanlar`, `GET /api/secenekler`, Ana Sayfa'da yayındaki ilan sayısı.
- 3. aşama: `templates/_liste.html` (iki sayfanın ortak listesi), `static/script.js` (veri bir kez çekiliyor, süzme tarayıcıda; kartlar `textContent` ile), `static/kasalar.svg` (beş kasa tipi için özgün çizim).
- Tasarım: kart düzeni, fiyat vurgusu, özellik rozetleri, 820 px altında süzgeçler kartların üstüne iniyor, iki temada da renk değişkenleri.
- Denenenler: harf/boşluk kuralı, boş sonuç, Temizle (bütün süzgeçler), marka seçilince model daralması, 390 px'te taşma yok. Bunlar resmi test kaydı değil.

**Karar:**
> GÖKSEL YAZACAK

**Gerekçe:**
> GÖKSEL YAZACAK

---

## 3. aşama, düzeltme: Ana Sayfa vitrin oldu

- **Tarih:** 2026-12-16
- **Araç:** Claude Code (Claude Opus 5.5), Claude masaüstü uygulaması
- **Amaç:** Ana Sayfa ile İçerikler'in neredeyse aynı olması sorununu çözmek.

**Promptlar (tam metin, sırayla):**

```
Önce soruları konuşalım
```

```
Şimdi onu bırak. Anasayfa ve İçerikler birbirinin bire bir aynısı neredeyse İçerikler sayfasına ihtiyacımız var mı gerçekten? Bu siteyi oluştururken hangi gereklilikten doğdunu hesaplayarak mı yaptın yoksa sadece varsayımla ve iş olsun torba dolsun düşüncesiyle mi hareket ettin. Hakkında kısmında Göksel Yazacak demişsin. Bu kısmı Claude'a prompt olarak verir yazdırırız.
```

```
A: Vitrin
```

**Yanıt özeti:**
- İçerikler sayfası şartnamede zorunlu: menü adları sabit, arama/sayaç/Temizle İçerikler'de isteniyor, raporda "İçerikler sayfasında normal arama" görüntüsü ve T5 testi var.
- Claude, iki sayfayı neredeyse aynı yapan "üstte şerit + altta liste" seçeneğini kendisinin önerdiğini ve bu sonucu baştan söylemediğini kabul etti. Kaynağa dayanan kararlar ile kendi varsayımlarını ayırdı.
- İki seçenek sundu: A) Ana Sayfa vitrin, arama yalnızca İçerikler'de; B) olduğu gibi kalsın. Göksel A'yı seçti.
- Yapılan: Ana Sayfa'da şerit + ilçe kartları (ilan sayılarıyla) + süzgeçsiz "Son eklenen ilanlar" (6 kart). İlçe kartı `/icerikler?ilce=Amasra` gibi açılır ve İçerikler o ilçe seçili gelir. Ortak liste parçası (`_liste.html`) kaldırıldı, liste yalnızca `icerikler.html`'de.
- Hakkında'daki gerekçe: Claude'a yazdırılabilir; ancak kişisel gerekçe olduğu için Göksel'in promptta bir iki cümlelik ham bilgi vermesi gerekiyor, yoksa uydurulmuş olur.

**Karar:**
> GÖKSEL YAZACAK

**Gerekçe:**
> GÖKSEL YAZACAK

---

## Laboratuvar hazırlığı: GitHub ve Codespaces

- **Tarih:** 2026-12-16
- **Araç:** Claude Code (Claude Opus 5.5), Claude masaüstü uygulaması
- **Amaç:** Laboratuvardaki, program kurulamayan bilgisayarda projeye devam edebilmek.

**Promptlar (tam metin, sırayla):**

```
Bugün 13:30 da derste bunu geliştirmeye devam edeceğiz ama laboratuvarda farklı bir bilgisayarda bunu yapmak açıkçası canımı sıkıyor. Oradaki bilgisayara bir şey yükleyemiyorum. Bu problem oluşturur mu?
```

```
https://github.com/gokselaltan/bartin-garaj

Açtım şimdi ne yapacağız
```

**Yanıt özeti:**
- Öneri: GitHub Codespaces (şartnamede adı geçiyor). Tarayıcıda çalışır, laboratuvar bilgisayarına kurulum gerekmez; `data/` repoda olmadığı için veritabanı orada `seed.py` ile sıfırdan kurulur.
- Proje Git deposu yapıldı, çalışır durumda üç commit oluşturuldu (proje planı; veritabanı; sayfalar, API, liste ve vitrin) ve GitHub'a gönderildi. Göndermeden önce temiz bir kopyada `seed.py` ve bütün sayfalar denendi.
- Dört commit'e bölmek, ara aşamalardaki dosyaları yeniden yazmayı (olmayan bir geçmiş uydurmayı) gerektireceği için üç commit'te kalındı.
- Ortak bilgisayar için uyarılar: şifre kaydettirmemek, oturumları kapatmak, Codespace'i durdurmak.

**Karar:**
> GÖKSEL YAZACAK

**Gerekçe:**
> GÖKSEL YAZACAK

---

## Copilot: Marka/model araç fotoğrafları

- **Tarih:** 2026-12-16
- **Araç:** Copilot SDK in VS Code
- **Amaç:** Ders projesindeki araç kartlarına, veritabanını büyütmeden marka/model ile eşleşen temsili görseller eklemek.

**Promptlar (tam metin):**

```
sitede araba kartlarında hiç fotoğraf yok. Database i çok fazla yormayacak küçük boyutta, aracın marka modeliyle doğrudan ilgili fotoğraf koysak nasıl olur?
```

```
Bu site sadece dersimizin final projesi. Dolayısıyla live a zaten çıkmayacağız. Önemli olan geliştirmeyi yapmak ve göze hitap eden bir tasarımla bunu yapmak tabii ki güzel olur.
```

```
görselleri doğrudan başlıktaki gibi arayıp öyle bulup koyduğunu varsayıyorum. Bazı görsellerde yanlışlar var. Mesela toyota corolla 2022 sedan. Google a basitçe zaten başlıktaki yazıyı yazdığında alakalı birden fazla fotoğraf mutlaka gelecektir.
```

**Seçim:** Tüm seed marka/modelleri için.

**Yanıt özeti:**
- Fotoğraflar SQLite yerine yerel WebP dosyaları olarak eklendi; kart görseli dosya yolunu marka/model eşleşmesiyle seçer.
- Kartlar görselin temsili olduğunu belirtir. Yüklenemeyen veya eşleşmeyen görselde kasa çizimi gösterilir.
- Kaynaklar ve Creative Commons lisansları `static/gorsel-kaynaklari.txt` içinde listelenir.
- İlk seçimde bazı görseller ilanlardaki yıl ve kasa biçimiyle yeterince uyuşmuyordu. Seed ilanlarının belirgin örnekleri (Corolla 2022 sedan, Clio V, Focus 2018 sedan, Doblo 2017 van, Caddy Maxi 2015 ve Passat Variant) bu ayrıntılara göre güncellendi; dar ekranda fotoğraf oranı 4:3, genişte 16:9 yapıldı. Kaynak listesi Hakkında sayfasına taşındı.

**Karar:**
> GÖKSEL YAZACAK

**Gerekçe:**
> GÖKSEL YAZACAK

---

## Copilot: İlan rengi ve elektrikli araç örnekleri

- **Tarih:** 2026-12-16
- **Araç:** Copilot SDK in VS Code
- **Amaç:** İlan rengi verisini veritabanında saklamak ve gerçek elektrikli araç marka/modellerini örnek ilanlara eklemek.

**Prompt (tam metin):**

```
Arabaların rengi databasede yok. Bu veriyi de tutalım artık.
Bir diğer husus ise üretilen kartlarda 1 tane bile elektrikli araç yok. Lütfen buna göre internetten yapılacak küçük bir araştırma ile elektrikli marka model araçlar database'e eklensin ve kartlarda yerini alsın.
```

**Yanıt özeti:**
- `renk` alanı `ilan` tablosuna eklendi; eski SQLite veritabanında sütun yoksa mevcut kayıtları silmeden `Belirtilmemiş` varsayılanıyla migration yapılır.
- İzinli renkler hem veritabanı kısıtında hem seçenekler API'sinde tanımlandı; kartlarda renk görünür. Seed tekrar çalıştırıldığında yalnızca örnek ilanların rengi güncellenir.
- Üç yeni örnek elektrikli araç eklendi: BYD Atto 3, MG4 Electric ve Tesla Model Y. Var olan Opel Corsa-e korunur. Bu örnek ilanların fiyat ve kullanım verileri eğitim amacıyla uydurmadır.
- Model araştırmasında MG'nin resmi sayfası MG4 EV'yi elektrikli hatchback olarak tanımlar. BYD Atto 3 ve Tesla Model Y türleri, görsel kaynaklarının Wikimedia Commons açıklamalarında elektrikli araç olarak doğrulandı:
  - https://www.mgmotor.eu/model/mg4-ev
  - https://commons.wikimedia.org/wiki/File:BYD_Atto_3_in_Tanah_Merah_Ferry_Terminal_-_Singapore_(13_July_%2724).jpg
  - https://commons.wikimedia.org/wiki/File:Tesla_Model_Y_CRI_12_2021_2486.jpg
- Yeni yerel görsellerin lisans/atıf kayıtları `static/gorsel-kaynaklari.txt` dosyasına eklendi.

**Karar:**
> GÖKSEL YAZACAK

**Gerekçe:**
> GÖKSEL YAZACAK

---

## Copilot: Kartlarda undefined renk değeri

- **Tarih:** 2026-12-16
- **Araç:** Copilot SDK in VS Code
- **Amaç:** Kartlarda renk alanı eksik geldiğinde görünen `undefined` metnini gidermek.

**Prompt (tam metin):**

```
Renkler undefined görünüyor. Bu problemi aşalım. Hata nerede? Önce onu açıkla. Daha sonra düzeltmeye girişelim
```

**Yanıt özeti:**
- Kart kodu `ilan.renk` değerini doğrudan metne ekliyordu; renk alanı olmayan/eski bir API yanıtında JavaScript bunu `"undefined"` olarak gösteriyordu.
- Güncel API ve SQLite verisi kontrol edildi; renk değerleri mevcut. `tema.js` tema seçimini yapıyor ve ilan kartı verisini üretmiyor. Eski çalışan Flask süreci ile güncel `script.js` sürümlerinin uyuşmaması olası nedendi.
- API artık eksik/boş rengi `Belirtilmemiş` olarak döndürür; kart da eski veya eksik API yanıtında `undefined` yazmak yerine aynı geri dönüşü kullanır.

**Karar:**
> GÖKSEL YAZACAK

**Gerekçe:**
> GÖKSEL YAZACAK

---

## Laboratuvar değişikliklerinin incelenmesi ve düzeltmeler

- **Tarih:** 2026-12-16
- **Araç:** Claude Code (Claude Opus 5.5), Claude masaüstü uygulaması
- **Amaç:** Codespaces'te Copilot ile yapılan değişiklikleri incelemek ve bulunan sorunları gidermek.

**Promptlar (tam metin, sırayla):**

```
Bartın-garaj lab setup diye bir konuşmamız var. Onu burayla birleştir. Üzerine de benim laboratuvarda codespacesteki AI ile yaptığım değişikliklere de bir bak. Private a çektim tekrar repoyu. Ama sen de yazarlar arasında olduğun için görebiliyorsundur diye düşünüyorum
```

```
Düzelt
```

**Yanıt özeti:**
- "Bartın-garaj lab setup" adlı konuşma bu bilgisayardaki Claude Code oturumlarında bulunamadı; claude.ai sohbetiyse Claude Code'un ona erişimi yok. Metni verilirse kararları ve promptları bu dosyaya işlenecek.
- Gizli repoya erişim commit'teki "Co-Authored-By" satırından değil, bu bilgisayardaki Git'in kayıtlı GitHub girişinden geliyor.
- Laboratuvardaki üç commit buraya çekildi ve denendi: 22 kartın hepsinde fotoğraf yükleniyor, eski veritabanına renk sütunu kayıpsız eklendi.
- Bulunan sorunlar ve yapılan düzeltmeler:
  1. "undefined" hatasının kök nedeni eski Flask süreciydi (`debug=False` iken kod değişince sunucu kendini yenilemez). API'ye eklenen renk yedeği gereksizdi (sütun NOT NULL ve CHECK'li); kaldırıldı.
  2. Renk listesi üç yerde yazılıydı. `db.py`'deki güncelleme artık listeyi `dogrulama.RENKLER`'den üretiyor.
  3. Fotoğraf yüklenemeyince kasa çizimi geliyor ama "Temsili fotoğraf" etiketi kalıyordu; artık etiket de kalkıyor.
- Dokunulmayanlar: fotoğraf eşlemesinin `script.js`'te elle tutulması ve bazı fotoğraflarda yabancı plakaların görünmesi.

**Karar:**
> GÖKSEL YAZACAK

**Gerekçe:**
> GÖKSEL YAZACAK

---

## Kod açıklamaları

İki açıklamayı Göksel kendi sözleriyle yazar. Aşağıda yalnızca kod parçaları ve dosya adları var.

### 1. Bir event listener: `static/script.js`

```js
form.addEventListener("input", function (olay) {
  if (olay.target === marka) {
    modelleriDoldur();
  }
  if (olay.target === ilce) {
    adresiGuncelle();
  }
  listeyiSuz();
});
```

> GÖKSEL YAZACAK

### 2. Arama süzme koşulu: `static/script.js`

```js
function normallestir(metin) {
  return metin.trim().toLocaleLowerCase("tr-TR").replaceAll("ı", "i");
}

const eslesir =
  oge.arananBaslik.includes(s.arama) &&
  (s.ilce === "" || ilan.ilce === s.ilce) &&
  (s.marka === "" || String(ilan.marka_id) === s.marka) &&
  (s.model === "" || String(ilan.model_id) === s.model) &&
  (s.kasa === "" || ilan.kasa === s.kasa) &&
  (s.yakit === "" || ilan.yakit === s.yakit) &&
  (s.vites === "" || ilan.vites === s.vites) &&
  ilan.fiyat <= s.fiyat;
```

> GÖKSEL YAZACAK
