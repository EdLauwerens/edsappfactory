// Taalkeuze NL / EN / DE. Elke pagina zet vóór dit script window.T = { en: {...}, de: {...}, titles: {...} }.
// De Nederlandse tekst staat in de HTML zelf.
(function () {
  const T = window.T || {};
  const NL = {};
  document.querySelectorAll("[data-t]").forEach(el => { NL[el.dataset.t] = el.innerHTML; });
  document.querySelectorAll("[data-href]").forEach(el => { NL["href:" + el.dataset.href] = el.getAttribute("href"); });
  T.nl = Object.assign(NL, T.nl || {});

  function setLang(lang) {
    if (!T[lang]) lang = "en";
    document.documentElement.lang = lang;
    if (T.titles && T.titles[lang]) document.title = T.titles[lang];
    document.querySelectorAll("[data-t]").forEach(el => {
      const v = T[lang][el.dataset.t];
      if (v !== undefined) el.innerHTML = v;
    });
    document.querySelectorAll("[data-href]").forEach(el => {
      const v = T[lang]["href:" + el.dataset.href];
      if (v !== undefined) el.setAttribute("href", v);
    });
    const shotLang = lang === "nl" ? "nl" : "en";
    document.querySelectorAll("img[data-shot]").forEach(img => {
      img.src = "assets/shots/" + img.dataset.shot + "-" + shotLang + ".jpg";
    });
    document.querySelectorAll(".lang button").forEach(b => b.setAttribute("aria-pressed", b.dataset.lang === lang));
    document.querySelectorAll("a[data-keeplang]").forEach(a => {
      a.href = a.getAttribute("href").split("?")[0].split("#")[0] + "?lang=" + lang + (a.hash || "");
    });
    try { localStorage.setItem("lang", lang); } catch (e) {}
  }

  document.querySelectorAll(".lang button").forEach(b => b.addEventListener("click", () => setLang(b.dataset.lang)));
  const fromUrl = new URLSearchParams(location.search).get("lang");
  let saved = null; try { saved = localStorage.getItem("lang"); } catch (e) {}
  const browser = (navigator.language || "en").slice(0, 2);
  setLang(fromUrl || saved || (T[browser] ? browser : "en"));
})();
