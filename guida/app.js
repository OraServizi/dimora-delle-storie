// Guida per gli ospiti — Dimora delle Storie
// Una sola pagina: ogni sezione è una "vista" (#welcome, #checkin, ...).
// Link personale: /guida?k=CHIAVE&casa=loft|suite|latteria
//  - k    sblocca la password del Wi-Fi (verificata da /api/guida)
//  - casa mostra subito le istruzioni della casa prenotata
(function () {
  "use strict";
  var T = window.T, I = window.I;
  var app = document.getElementById("app");
  var sel = document.getElementById("lingua");
  var homeBtn = document.getElementById("home");
  var IMG = "/img/guida/";
  // Anteprima: foto ancora prese da Squadd finché non sono copiate in /img/guida/
  var PROVV = {"benvenuto.webp": "https://vibe.filesafe.space/1779007851570627521/attachments/17c22780-33f7-4b84-a0c4-e7abaecd5a06.jpg", "latteria-parcheggio.webp": "https://vibe.filesafe.space/1779007851570627521/attachments/06739584-b707-468d-9ebb-6c2827bc84aa.png", "checkin.webp": "https://vibe.filesafe.space/1779007851570627521/attachments/4f8eaa2e-b9b8-42a8-95aa-35614ac09d23.png", "checkout.webp": "https://vibe.filesafe.space/1779007851570627521/attachments/3d185199-ab06-4472-8ac9-7693218e6f6c.png", "indicazioni.webp": "https://vibe.filesafe.space/1779007851570627521/attachments/47194fbc-eb14-4496-b4e1-cb9ee09025d1.webp", "spesa-ad.webp": "https://vibe.filesafe.space/1779007851570627521/attachments/9ada93c7-3775-4030-aee3-7b6e4aacf79a.png", "spesa-mini.webp": "https://vibe.filesafe.space/1779007851570627521/attachments/c454d1d9-6bfd-4b7f-8d3f-eaa02667639b.png", "spesa-conad.webp": "https://vibe.filesafe.space/1779007851570627521/attachments/cae5a441-3460-4d8b-9457-fbe827e1c127.png", "spesa-panetteria.webp": "https://vibe.filesafe.space/1779007851570627521/attachments/85181432-efa5-4320-bbee-1b6bd84fe476.png", "baffigo-uomo.webp": "https://vibe.filesafe.space/1779007851570627521/attachments/ee22f8bc-9b5a-4bc7-b798-a97af33c4201.png", "baffigo-donna.webp": "https://vibe.filesafe.space/1779007851570627521/attachments/c2da9839-4e2a-4c31-a0ca-076efd9a3c11.png", "caffetteria-piazza.webp": "https://vibe.filesafe.space/1779007851570627521/attachments/d71e4dd0-bfaa-492f-87b6-2df0da17934a.png", "pizzeria-trenino.webp": "https://vibe.filesafe.space/1779007851570627521/attachments/5711bbea-66d0-4683-8844-de33fcac10ac.png", "pizzeria-pietra-viva.webp": "https://vibe.filesafe.space/1779007851570627521/attachments/7caed076-f8e9-42cc-8500-b5015a57fe20.png", "ristorante-purgatorio.webp": "https://vibe.filesafe.space/1779007851570627521/attachments/3614b0e3-7c09-42e0-a4b0-de25ef4ba814.png", "ristorante-vecchio-corso.webp": "https://vibe.filesafe.space/1779007851570627521/attachments/bad8bf8a-d9e5-4618-8743-094316680481.png", "ristorante-civico18.webp": "https://vibe.filesafe.space/1779007851570627521/attachments/f4964ecf-d2f4-4c6a-be8e-aa5a16769b55.png", "luogo-1.webp": "https://vibe.filesafe.space/1779007851570627521/attachments/a76b558b-c302-4742-befd-4a5b75ea4bc2.png", "luogo-2.webp": "https://vibe.filesafe.space/1779007851570627521/attachments/07971f8a-fbf2-49f4-b59a-893d23bee37b.png", "luogo-3.webp": "https://vibe.filesafe.space/1779007851570627521/attachments/691c478a-cb23-406a-a050-d576ff8f106a.png", "luogo-4.webp": "https://vibe.filesafe.space/1779007851570627521/attachments/bd8ad113-fab1-4b34-be9f-670b4ff7a06a.png", "spiaggia-badesi.webp": "https://vibe.filesafe.space/1779007851570627521/attachments/2740babe-cb63-46be-88ba-0d6cbfe309c7.png", "spiaggia-isola-rossa.webp": "https://vibe.filesafe.space/1779007851570627521/attachments/f5078a9b-8bba-40fd-813f-d77a39bdcd15.png", "veldidonna.webp": "https://vibe.filesafe.space/1779007851570627521/attachments/9236225a-dffc-4956-9e83-631d66f61331.png", "lavanderia-giuly.webp": "https://vibe.filesafe.space/1779007851570627521/assets/b84b410a-9b90-47b4-aeba-c3d37f9b504b.jpg", "pulizia-extra.webp": "https://vibe.filesafe.space/1779007851570627521/assets/12d5a5a0-589f-4646-b8d3-aa6d6d08778f.jpg", "biancheria.webp": "https://vibe.filesafe.space/1779007851570627521/assets/450dca14-254f-4aac-a58b-9683020302ec.jpg"};
  function src(f) { return PROVV[f] || IMG + f; }
  var WA = "https://wa.me/393651656864";
  var MAPS = "https://www.google.com/maps/dir/?api=1&destination=";

  // ---------- stato ----------
  var q = new URLSearchParams(location.search);
  function salva(k, v) { try { localStorage.setItem("guida_" + k, v); } catch (e) {} }
  function leggi(k) { try { return localStorage.getItem("guida_" + k); } catch (e) { return null; } }
  if (q.get("k")) salva("k", q.get("k"));
  if (q.get("casa")) salva("casa", q.get("casa"));
  if (q.get("k") || q.get("casa")) history.replaceState(null, "", "/guida" + location.hash);
  var chiave = leggi("k");
  var casa = leggi("casa") || "";
  var lingua = leggi("lingua") || ((navigator.language || "it").slice(0, 2));
  if (["it", "en", "de", "fr", "es"].indexOf(lingua) < 0) lingua = "en";
  sel.value = lingua;
  var wifi = null; // { rete, password }

  function t(k) { var v = T[k]; return v ? (v[lingua] || v.it || "") : k; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function ic(n) { return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + (I[n] || "") + "</svg>"; }
  function img(file, alt, cls) { return '<div class="foto ' + (cls || "r43") + '"><img loading="lazy" src="' + src(file) + '" alt="' + esc(alt || "") + '"></div>'; }
  function maps(dest) { return MAPS + encodeURIComponent(dest); }

  // ---------- menu ----------
  var MENU = [
    ["welcome", "house", "menuWelcome"], ["directions", "map-pin", "menuDirections"],
    ["checkin", "key-round", "menuCheckInOut"], ["wifi", "wifi", "menuWifi"],
    ["rules", "scroll-text", "menuRules"], ["faq", "message-circle-question", "menuFaq"],
    ["supermarket", "shopping-basket", "menuSupermarket"], ["food", "utensils", "menuFood"],
    ["places", "map", "menuPlaces"], ["experiences", "ship", "menuExperiences"],
    ["services", "bike", "menuServices"], ["review", "star", "menuReview"]
  ];
  var CASE = { loft: "loftName", suite: "suiteName", latteria: "latteriaName" };

  function chips(attiva) {
    return '<nav class="chips" aria-label="Sezioni">' + MENU.map(function (m) {
      return '<button class="chip' + (m[0] === attiva ? " on" : "") + '" data-vai="' + m[0] + '" aria-label="' + esc(t(m[2])) + '" title="' + esc(t(m[2])) + '">' + ic(m[1]) + "</button>";
    }).join("") + "</nav>";
  }

  // ---------- luoghi ----------
  function luogo(p) {
    var dist = p.dist ? '<p class="dist">' + esc(t(p.dist)) + "</p>" : "";
    var insta = p.ig ? '<a class="link-mini" href="' + p.ig + '" target="_blank" rel="noopener">' + ic("instagram") + "Instagram</a>" : "";
    return '<div class="luogo"><div class="tondo' + (p.logo ? " logo" : "") + '"><img loading="lazy" src="' + src(p.img) + '" alt="' + esc(p.nome) + '"></div><div>' +
      "<h4>" + esc(p.nome) + '</h4><p class="ind">' + esc(p.ind) + "</p>" + dist +
      '<a class="link-mini" href="' + maps(p.nome + ", " + p.ind) + '" target="_blank" rel="noopener">' + ic("map-pin") + esc(t("directionsBtn")) + "</a>" + insta + "</div></div>";
  }
  var SPESA = [
    { nome: "AD Alimentari", ind: "Via Padre S. Vico, 23, 07029 Tempio Pausania SS", dist: "dist1", img: "spesa-ad.webp" },
    { nome: "Mini - La bottega della natura", ind: "Corso Giacomo Matteotti, 36, 07029 Tempio Pausania SS", dist: "dist2", img: "spesa-mini.webp" },
    { nome: "Conad", ind: "Via Sicilia, snc, 07029 Tempio Pausania SS", dist: "dist3", img: "spesa-conad.webp" },
    { nome: "Panetteria Cossu", ind: "Corso Giacomo Matteotti, 31, 07029 Tempio Pausania SS", dist: "dist4", img: "spesa-panetteria.webp" }
  ];
  var ABITI = [
    { nome: "Baffigo Uomo", ind: "Via Roma, 1, 07029 Tempio Pausania SS", dist: "dist1", img: "baffigo-uomo.webp", logo: 1, ig: "https://www.instagram.com/baffigoabbigliamento/" },
    { nome: "Baffigo Donna", ind: "Via Antonio Gramsci, 18, 07029 Tempio Pausania SS", dist: "dist4", img: "baffigo-donna.webp", logo: 1, ig: "https://www.instagram.com/baffigoabbigliamento/" }
  ];
  var COLAZIONE = [{ nome: "Caffetteria della Piazza", ind: "Piazza Gallura 18, 07029 Tempio Pausania SS", dist: "dist1minWalk", img: "caffetteria-piazza.webp" }];
  var PIZZE = [
    { nome: "Il Trenino", ind: "Piazza Gallura 11, 07029 Tempio Pausania SS", dist: "dist1minWalk", img: "pizzeria-trenino.webp" },
    { nome: "Pizzeria Pietra Viva", ind: "Corso Giacomo Matteotti, 20, 07029 Tempio Pausania SS", dist: "dist2minWalk", img: "pizzeria-pietra-viva.webp" }
  ];
  var RISTORANTI = [
    { nome: "Il Purgatorio", ind: "Via Garibaldi, 9, 07029 Tempio Pausania SS", dist: "dist1minWalk", img: "ristorante-purgatorio.webp", ig: "https://www.instagram.com/ilpurgatorioristorante/" },
    { nome: "Locanda il Vecchio Corso", ind: "Via Roma, 96, 07029 Tempio Pausania SS", dist: "dist2minWalk", img: "ristorante-vecchio-corso.webp" },
    { nome: "Civico 18", ind: "Corso Giacomo Matteotti, 34, 07029 Tempio Pausania SS", dist: "dist3minWalk", img: "ristorante-civico18.webp", ig: "https://www.instagram.com/civico18tempio/" }
  ];
  var LAVANDERIA = [{ nome: "Lavanderia Giuly", ind: "Piazza Giuseppe Mazzini, 8, 07029 Tempio Pausania SS", img: "lavanderia-giuly.webp" }];

  // ---------- viste ----------
  var V = {};
  V.home = function () {
    var tag = CASE[casa] ? '<div><span class="casa-tag">' + esc(t("yourHome")) + " · " + esc(t(CASE[casa])) + "</span></div>" : "";
    return '<section class="hero velluto"><div class="caro">' + esc(t("dearGuest")) + "</div><h1>" + esc(t("welcomeBig")) + "</h1><p>" + esc(t("clickIcons")) + "</p>" + tag + "</section>" +
      '<div class="griglia">' + MENU.map(function (m) { return '<button class="voce" data-vai="' + m[0] + '">' + ic(m[1]) + "<span>" + esc(t(m[2])) + "</span></button>"; }).join("") + "</div>" +
      '<div class="azioni"><a class="btn" href="#review" data-vai="review" data-ancora="contatti">' + esc(t("contactBtn")) + "</a>" +
      '<a class="btn vuoto" href="/">www.dimoradellestorie.com</a></div>' + installa();
  };
  V.welcome = function () {
    return "<h1>" + esc(t("welcomeTitle")) + "</h1>" + img("benvenuto.webp", "", "r43") +
      '<p class="lead">' + esc(t("welcomeDesc")) + "</p><p>" + esc(t("welcomeAssist")) + "</p>";
  };
  V.checkin = function () {
    var scelta = '<div class="case">' + Object.keys(CASE).map(function (c) {
      return '<button data-casa="' + c + '" class="' + (casa === c ? "on" : "") + '">' + esc(t(CASE[c])) + "</button>";
    }).join("") + "</div>";
    var dettaglio = "";
    if (casa === "latteria") {
      dettaglio = '<div class="filo"></div><h2>' + esc(t("latteriaName")) + "</h2>" +
        "<h3>" + esc(t("lateriaParkingTitle")) + "</h3><p>" + esc(t("lateriaParkingDesc")) + "</p>" + img("latteria-parcheggio.webp", "Antica Latteria 1930", "r169") +
        '<div class="scheda vel"><h3>' + esc(t("lateriaSafeTitle")) + "</h3><p>" + esc(t("lateriaSafeDesc")) + "</p>" +
        '<div class="video"><iframe loading="lazy" src="https://www.youtube-nocookie.com/embed/HtZrCLSzOAY" title="' + esc(t("lateriaSafeTitle")) + '" allow="encrypted-media; picture-in-picture" allowfullscreen></iframe></div>' +
        '<p class="sotto" style="margin:18px 0 6px">' + esc(t("lateriaSafeStepsTitle")) + '</p><ol class="passi">' +
        [1, 2, 3, 4].map(function (n) { return "<li>" + esc(t("lateriaSafeStep" + n)) + "</li>"; }).join("") + "</ol>" +
        '<p style="font-style:italic">' + esc(t("lateriaSafeVideoHint")) + "</p></div>" +
        '<div class="scheda"><h3>' + esc(t("lateriaRecommendationsTitle")) + '</h3><p class="pre">' + esc(t("lateriaRecommendationsDesc")) + "</p></div>";
    } else if (casa === "loft" || casa === "suite") {
      dettaglio = '<div class="scheda"><h3>' + esc(t(CASE[casa])) + "</h3><p>" + esc(t("comingSoon")) + '</p><a class="btn wa" href="' + WA + '" target="_blank" rel="noopener">' + ic("message-circle") + "WhatsApp</a></div>";
    }
    return '<div class="scheda vel"><h2 style="margin-top:0">' + esc(t("accommodationTitle")) + "</h2><p>" + esc(t("accommodationSubtitle")) + "</p>" + scelta +
      "<h3>" + esc(t("selfCheckinTitle")) + "</h3><p>" + esc(t("selfCheckinDesc")) + "</p>" + dettaglio + "</div>" +
      '<div class="filo"></div><h1>' + esc(t("checkInTitle")) + '</h1><p class="sotto">' + esc(t("checkInTime")) + "</p><p>" + esc(t("checkInNotice")) + "</p>" +
      img("checkin.webp", "Check-in") + "<p>" + esc(t("checkInLate")) + "</p>" +
      '<div class="filo"></div><h1>' + esc(t("checkOutTitle")) + '</h1><p class="sotto">' + esc(t("checkOutTime")) + '</p><p class="pre">' + esc(t("checkOutReason")) + "</p>" +
      img("checkout.webp", "Check-out") + "<p>" + esc(t("checkOutRules")) + "</p>";
  };
  V.directions = function () {
    return "<h1>" + esc(t("directionsTitlePage")) + "</h1><p>" + esc(t("directionsDesc")) + "</p><p>" + esc(t("directionsClick")) + "</p>" +
      '<a class="btn" target="_blank" rel="noopener" href="' + maps("Piazza Eleonora D'Arborea, 6, 07029 Tempio Pausania SS") + '">' + ic("map-pin") + esc(t("directionsBtn")) + "</a>" +
      img("indicazioni.webp", "", "r34");
  };
  V.wifi = function () {
    var corpo;
    if (wifi) {
      corpo = '<p class="etic">' + esc(t("wifiNetwork")) + '</p><div class="wifi-campo">' + esc(wifi.rete) + "</div>" +
        '<p class="etic">' + esc(t("wifiPassword")) + '</p><div class="wifi-campo" id="pw">' + esc(wifi.password) + "</div>" +
        '<div class="azioni"><button class="btn" id="copia">' + ic("copy") + esc(t("copyPassword")) + "</button></div>";
    } else {
      corpo = '<p class="etic">' + esc(t("wifiNetwork")) + '</p><div class="wifi-campo">Dimora delle Storie</div><p style="text-align:center">' + esc(t("wifiLocked")) + "</p>" +
        '<div class="azioni"><a class="btn wa" href="' + WA + '" target="_blank" rel="noopener">' + ic("message-circle") + esc(t("wifiAsk")) + "</a></div>";
    }
    return "<h1>" + esc(t("wifiTitle")) + '</h1><div class="scheda vel velluto-chiaro">' + corpo + "</div>";
  };
  V.rules = function () {
    return "<h1>" + esc(t("menuRules")) + '</h1><div class="scheda">' +
      [1, 2, 3, 4, 5, 6].map(function (n) { return '<h3 style="margin-top:' + (n > 1 ? "22px" : "0") + '">' + esc(t("rule" + n + "Title")) + "</h3><p>" + esc(t("rule" + n + "Desc")) + "</p>"; }).join("") +
      "</div><h2>" + esc(t("wasteManagementTitle")) + "</h2><p>" + esc(t("wasteManagementDesc")) + '</p><div class="scheda vel"><h3>' + esc(t("wasteScheduleTitle")) + '</h3><p class="pre">' + esc(t("wasteSchedule")) + "</p><p>" + esc(t("wasteNB")) + "</p></div><p>" + esc(t("wasteNote")) + "</p>";
  };
  V.faq = function () {
    return "<h1>" + esc(t("menuFaq")) + "</h1>" + [1, 2, 3, 4].map(function (n) {
      return "<details><summary>" + esc(t("faq" + n + "Q")) + '</summary><p class="pre">' + esc(t("faq" + n + "A")) + "</p></details>";
    }).join("");
  };
  V.supermarket = function () {
    return "<h1>" + esc(t("menuSupermarket")) + '</h1><p class="sotto">' + esc(t("supermarketSubtitle")) + "</p>" + SPESA.map(luogo).join("") +
      "<h2>" + esc(t("whereToBuy")) + "</h2><h3>" + esc(t("clothing")) + "</h3>" + ABITI.map(luogo).join("");
  };
  V.food = function () {
    return "<h1>" + esc(t("whereToEat")) + "</h1><h3>" + esc(t("breakfastAfterDinner")) + "</h3>" + COLAZIONE.map(luogo).join("") +
      "<h2>" + esc(t("pizzerias")) + "</h2>" + PIZZE.map(luogo).join("") + "<h2>" + esc(t("restaurants")) + "</h2>" + RISTORANTI.map(luogo).join("");
  };
  V.places = function () {
    var foto = ["luogo-1.webp", "luogo-2.webp", "luogo-3.webp", "luogo-4.webp"];
    function riga(s) { var i = s.indexOf(":"); return i > 0 ? "<li><strong>" + esc(s.slice(0, i)) + ":</strong>" + esc(s.slice(i + 1)) + "</li>" : "<li>" + esc(s) + "</li>"; }
    return "<h1>" + esc(t("placesTitlePage")) + "</h1>" + [1, 2, 3, 4].map(function (n) {
      return img(foto[n - 1], t("place" + n + "Title")) + "<h3>" + esc(t("place" + n + "Title")) + "</h3><p>" + esc(t("place" + n + "Desc")) + "</p>";
    }).join('<div class="filo" style="margin:28px 0"></div>') +
      '<div class="filo"></div><h1>' + esc(t("beachesTitle")) + "</h1><h3>" + esc(t("costaRossaTitle")) + '</h3><ul style="color:var(--fioco);padding-left:18px">' + riga(t("badesiMare")) + riga(t("isolaRossa")) + "</ul>" +
      '<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px">' + img("spiaggia-badesi.webp", "Badesi", "r43") + img("spiaggia-isola-rossa.webp", "Isola Rossa", "r43") + "</div>";
  };
  V.experiences = function () {
    return "<h1>" + esc(t("experiencesTitle")) + "</h1>" + img("veldidonna.webp", "Veldidonna", "r34") + "<h2>" + esc(t("veldidonnaTitle")) + "</h2><p>" + esc(t("veldidonnaDesc")) + "</p>" +
      '<div class="scheda vel" style="text-align:center"><p class="sotto" style="margin:0 0 14px">' + esc(t("contactToBook")) + '</p><div class="azioni"><a class="btn wa" href="' + WA + '" target="_blank" rel="noopener">' + ic("message-circle") + 'WhatsApp</a><a class="link-mini" href="https://www.instagram.com/veldidonna" target="_blank" rel="noopener">' + ic("instagram") + "Veldidonna</a></div></div>";
  };
  V.services = function () {
    var extra = [["extraCleaning", "extraCleaningPrice", "pulizia-extra.webp"], ["bathLinen", "linenPrice", "biancheria.webp"]];
    return "<h1>" + esc(t("servicesTitlePage")) + "</h1><h3>" + esc(t("laundryTitle")) + "</h3>" + LAVANDERIA.map(luogo).join("") +
      "<h2>" + esc(t("extraServicesTitle")) + '</h2><p class="sotto">' + esc(t("contactToRequest")) + '</p><div class="scheda">' +
      extra.map(function (s) { return '<div class="luogo"><div class="tondo" style="width:72px;height:72px"><img loading="lazy" src="' + src(s[2]) + '" alt=""></div><div><h4>' + esc(t(s[0])) + '</h4><p class="dist">' + esc(t(s[1])) + "</p></div></div>"; }).join("") +
      '</div><div class="azioni"><a class="btn wa" href="' + WA + '" target="_blank" rel="noopener">' + ic("message-circle") + "WhatsApp</a></div>";
  };
  V.review = function () {
    return "<h1>" + esc(t("reviewTitlePage")) + '</h1><p class="lead">' + esc(t("reviewDesc")) + '</p><div class="stelle">' + [1, 2, 3, 4, 5].map(function () { return ic("star"); }).join("") + "</div>" +
      '<a class="btn" target="_blank" rel="noopener" href="https://www.google.com/search?q=Dimora+delle+Storie+Tempio+Pausania">' + esc(t("writeReview")) + "</a>" +
      '<div class="filo"></div><h2 style="text-align:center">' + esc(t("thanksForChoosing")) + "</h2>" +
      '<div class="scheda vel velluto-chiaro contatti" id="contatti"><p class="serif" style="font-size:24px;color:var(--crema);margin-bottom:8px">Luca, Ornella e Alice</p>' +
      '<a href="' + WA + '" target="_blank" rel="noopener">' + ic("phone") + "+39 365 165 6864</a>" +
      '<a href="mailto:info@dimoradellestorie.com">' + ic("mail") + "info@dimoradellestorie.com</a></div>" +
      '<h2 style="text-align:center">' + esc(t("keepInTouchTitle")) + '</h2><p class="firma">Luca, Ornella e Alice</p>';
  };

  // ---------- installazione (app sul telefono) ----------
  var promptInst = null;
  window.addEventListener("beforeinstallprompt", function (e) { e.preventDefault(); promptInst = e; if (vista() === "home") disegna(); });
  function installata() { return matchMedia("(display-mode: standalone)").matches || navigator.standalone; }
  function installa() {
    if (installata()) return "";
    var ios = /iphone|ipad|ipod/i.test(navigator.userAgent);
    if (!promptInst && !ios) return "";
    return '<div class="filo"></div><div class="scheda vel installa"><h3>' + esc(t("installTitle")) + "</h3><p>" + esc(t("installDesc")) + "</p>" +
      (promptInst ? '<button class="btn" id="installa">' + ic("download") + esc(t("installBtn")) + "</button>" : "<p><em>" + esc(t("installIos")) + "</em></p>") + "</div>";
  }

  // ---------- Wi-Fi riservato ----------
  function caricaWifi() {
    if (!chiave || wifi) return;
    fetch("/api/guida?k=" + encodeURIComponent(chiave)).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) {
      if (j && j.ok) { wifi = j.wifi; salva("wifi", JSON.stringify(wifi)); if (vista() === "wifi") disegna(); }
    }).catch(function () {
      var c = leggi("wifi"); if (c) { try { wifi = JSON.parse(c); if (vista() === "wifi") disegna(); } catch (e) {} }
    });
  }

  // ---------- disegno e navigazione ----------
  function vista() { var h = location.hash.slice(1); return V[h] ? h : "home"; }
  function disegna(ancora) {
    var v = vista();
    document.documentElement.lang = lingua;
    homeBtn.style.visibility = v === "home" ? "hidden" : "visible";
    app.innerHTML = (v === "home" ? "" : chips(v)) + '<div class="vista">' + V[v]() + "</div>" +
      (v === "home" ? "" : '<div class="indietro"><a class="btn vuoto" href="#">' + ic("arrow-left") + esc(t("backToHome")) + "</a></div>") +
      '<p class="piede">Dimora delle Storie · Tempio Pausania</p>';
    if (ancora) { var el = document.getElementById(ancora); if (el) el.scrollIntoView({ behavior: "smooth", block: "start" }); }
    else window.scrollTo(0, 0);
  }
  homeBtn.innerHTML = ic("arrow-left");
  homeBtn.hidden = false;
  homeBtn.addEventListener("click", function () { location.hash = ""; });
  sel.addEventListener("change", function () { lingua = sel.value; salva("lingua", lingua); disegna(); });
  window.addEventListener("hashchange", function () { disegna(); });
  app.addEventListener("click", function (e) {
    var b = e.target.closest("[data-vai],[data-casa],#copia,#installa");
    if (!b) return;
    if (b.dataset.vai) {
      e.preventDefault();
      var anc = b.dataset.ancora;
      if (location.hash.slice(1) === b.dataset.vai) disegna(anc);
      else { location.hash = b.dataset.vai; if (anc) setTimeout(function () { disegna(anc); }, 0); }
    } else if (b.dataset.casa) {
      casa = casa === b.dataset.casa ? "" : b.dataset.casa; salva("casa", casa); disegna();
    } else if (b.id === "copia" && wifi) {
      (navigator.clipboard ? navigator.clipboard.writeText(wifi.password) : Promise.reject()).then(function () {
        b.innerHTML = ic("check") + esc(t("copied")); setTimeout(function () { b.innerHTML = ic("copy") + esc(t("copyPassword")); }, 2000);
      }).catch(function () {});
    } else if (b.id === "installa" && promptInst) {
      promptInst.prompt(); promptInst.userChoice.finally(function () { promptInst = null; disegna(); });
    }
  });

  var c = leggi("wifi"); if (c && chiave) { try { wifi = JSON.parse(c); } catch (e) {} }
  disegna();
  caricaWifi();
  if ("serviceWorker" in navigator) navigator.serviceWorker.register("/guida/sw.js", { scope: "/guida" }).catch(function () {});
})();
