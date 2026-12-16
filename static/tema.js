// Aydınlık / karanlık tema.
// Bu dosya <head> içinde, style.css'ten önce ve defer OLMADAN yüklenir.
// Böylece sayfa çizilmeden <html data-tema="..."> belli olur ve karanlık temada beyaz parlama olmaz.
// CSP satır içi script'e izin vermediği için bu kod ayrı dosyadadır.
(function () {
  "use strict";

  const ANAHTAR = "tema";
  const kok = document.documentElement;
  const cihaz = window.matchMedia ? window.matchMedia("(prefers-color-scheme: dark)") : null;

  // localStorage gizli pencerede veya kapalı çerezlerde hata verebilir: her erişim try/catch içinde.
  function kayitliTema() {
    try {
      const tema = localStorage.getItem(ANAHTAR);
      return tema === "acik" || tema === "karanlik" ? tema : null;
    } catch (hata) {
      return null;
    }
  }

  function kaydet(tema) {
    try {
      localStorage.setItem(ANAHTAR, tema);
    } catch (hata) {
      // Kaydedilemezse tema yalnızca bu sayfada geçerli olur, sorun değil.
    }
  }

  function cihazTemasi() {
    return cihaz && cihaz.matches ? "karanlik" : "acik";
  }

  // Temayı uygular. Topuzun yerini CSS, data-tema'ya bakarak belirler.
  // Düğmenin (ekranda görünmeyen) adı ve fare ipucu, düğmeye basınca olacak işi söyler.
  function uygula(tema) {
    kok.setAttribute("data-tema", tema);
    const metin = document.getElementById("tema-metni");
    const dugme = document.getElementById("tema-dugmesi");
    const is = tema === "karanlik" ? "Aydınlık temaya geç" : "Karanlık temaya geç";
    if (metin) {
      metin.textContent = is;
    }
    if (dugme) {
      dugme.title = is;
    }
  }

  // 1) Sayfa çizilmeden önce: kayıtlı seçim varsa o, yoksa cihazın tercihi.
  uygula(kayitliTema() || cihazTemasi());

  // Ziyaretçi henüz seçim yapmadıysa cihazın tercihi değişince ona uy.
  if (cihaz && cihaz.addEventListener) {
    cihaz.addEventListener("change", function () {
      if (!kayitliTema()) {
        uygula(cihazTemasi());
      }
    });
  }

  // 2) Sayfa yüklenince: düğmeyi görünür yap ve tıklamayı dinle.
  document.addEventListener("DOMContentLoaded", function () {
    const dugme = document.getElementById("tema-dugmesi");
    if (!dugme) {
      return;
    }
    uygula(kok.getAttribute("data-tema"));
    dugme.hidden = false;

    dugme.addEventListener("click", function () {
      const yeni = kok.getAttribute("data-tema") === "karanlik" ? "acik" : "karanlik";
      uygula(yeni);
      kaydet(yeni);
    });
  });
})();
