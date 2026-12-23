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
  function src(f) { return IMG + f; }
  var WA = "https://wa.me/393791656864";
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

  var FIORE = "<div class=\"bloom load fiore-home\" aria-hidden=\"true\" style=\"position:absolute;pointer-events:none;-webkit-mask-image:radial-gradient(closest-side,#000 62%,rgba(0,0,0,0) 100%);mask-image:radial-gradient(closest-side,#000 62%,rgba(0,0,0,0) 100%);\"><div class=\"bl bl-base\" style=\"position:absolute;inset:0\"><img alt=\"\" src=\"/img/peonia-base.jpg\" style=\"position:absolute;inset:0;width:100%;height:100%;display:block\"></div><div class=\"bl bl-outer\" style=\"position:absolute;inset:0\"><img class=\"br1\" alt=\"\" src=\"/img/peonia-esterni.webp\" style=\"position:absolute;inset:0;width:100%;height:100%;display:block\"></div><div class=\"bl bl-mid\" style=\"position:absolute;inset:0\"><img class=\"br2\" alt=\"\" src=\"/img/peonia-centrali.webp\" style=\"position:absolute;inset:0;width:100%;height:100%;display:block\"></div><div class=\"bl bl-core\" style=\"position:absolute;inset:0\"><img class=\"br3\" alt=\"\" src=\"/img/peonia-cuore.webp\" style=\"position:absolute;inset:0;width:100%;height:100%;display:block\"></div><div class=\"bl-shine\" style=\"position:absolute;inset:0\"></div><span class=\"dust\" style=\"left:45%;top:46%;width:3px;height:4px;animation-delay:6.4s;--dx:-32px\"></span><span class=\"dust\" style=\"left:68%;top:38%;width:4px;height:3px;animation-delay:5.9s;--dx:-16px\"></span><span class=\"dust\" style=\"left:60%;top:68%;width:4px;height:3px;animation-delay:3.6s;--dx:-21px\"></span><span class=\"dust\" style=\"left:63%;top:62%;width:2px;height:2px;animation-delay:3.1s;--dx:35px\"></span><span class=\"dust\" style=\"left:32%;top:57%;width:2px;height:3px;animation-delay:5.3s;--dx:9px\"></span><span class=\"dust\" style=\"left:57%;top:63%;width:4px;height:3px;animation-delay:8.2s;--dx:-28px\"></span><span class=\"dust\" style=\"left:32%;top:46%;width:4px;height:3px;animation-delay:3.8s;--dx:15px\"></span><span class=\"dust\" style=\"left:49%;top:64%;width:4px;height:3px;animation-delay:5.7s;--dx:12px\"></span><span class=\"dust\" style=\"left:67%;top:52%;width:3px;height:2px;animation-delay:8.0s;--dx:37px\"></span><span class=\"dust\" style=\"left:40%;top:58%;width:2px;height:3px;animation-delay:6.4s;--dx:33px\"></span><span class=\"dust\" style=\"left:47%;top:56%;width:2px;height:2px;animation-delay:5.4s;--dx:21px\"></span><span class=\"dust\" style=\"left:35%;top:60%;width:2px;height:4px;animation-delay:8.3s;--dx:-38px\"></span></div>";

  // ---------- viste ----------
  var V = {};
  V.home = function () {
    var tag = CASE[casa] ? '<div><span class="casa-tag">' + esc(t("yourHome")) + " · " + esc(t(CASE[casa])) + "</span></div>" : "";
    return '<section class="hero velluto">' + FIORE + '<div class="caro">' + esc(t("dearGuest")) + "</div><h1>" + esc(t("welcomeBig")) + "</h1><p>" + esc(t("clickIcons")) + "</p>" + tag + "</section>" +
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
  // QR per collegarsi: creato sul telefono dai dati riservati, mai salvato come file pubblico
  function qrWifi() {
    if (!window.qrcode || !wifi.password) return "";
    function p(s) { return String(s).replace(/([\\;,:"])/g, "\\$1"); }
    try {
      var qr = window.qrcode(0, "M");
      qr.addData("WIFI:T:WPA;S:" + p(wifi.rete) + ";P:" + p(wifi.password) + ";;"); qr.make();
      return '<div class="filo"></div><div class="wifi-qr" role="img" aria-label="QR code Wi-Fi">' + qr.createSvgTag({ cellSize: 4, margin: 16, scalable: true }) + '</div><p style="text-align:center">' + esc(t("wifiQr")) + "</p>";
    } catch (e) { return ""; }
  }
  V.wifi = function () {
    var corpo;
    if (wifi) {
      corpo = '<p class="etic">' + esc(t("wifiNetwork")) + '</p><div class="wifi-campo">' + esc(wifi.rete) + "</div>" +
        '<p class="etic">' + esc(t("wifiPassword")) + '</p><div class="wifi-campo" id="pw">' + esc(wifi.password) + "</div>" +
        '<div class="azioni"><button class="btn" id="copia">' + ic("copy") + esc(t("copyPassword")) + "</button></div>" + qrWifi();
    } else {
      corpo = '<p class="etic">' + esc(t("wifiNetwork")) + '</p><div class="wifi-campo">EOLO_340440</div><p style="text-align:center">' + esc(t("wifiLocked")) + "</p>" +
        '<div class="azioni"><a class="btn wa" href="' + WA + '" target="_blank" rel="noopener">' + ic("message-circle") + esc(t("wifiAsk")) + "</a></div>";
    }
    return "<h1>" + esc(t("wifiTitle")) + '</h1><div class="scheda vel velluto-chiaro">' + corpo + "</div>";
  };
  V.rules = function () {
    return '<h1 class="voce-menu">' + esc(t("menuRules")) + '</h1><div class="scheda">' +
      [1, 2, 3, 4, 5, 6].map(function (n) { return '<h3 style="margin-top:' + (n > 1 ? "22px" : "0") + '">' + esc(t("rule" + n + "Title")) + "</h3><p>" + esc(t("rule" + n + "Desc")) + "</p>"; }).join("") +
      "</div><h2>" + esc(t("wasteManagementTitle")) + "</h2><p>" + esc(t("wasteManagementDesc")) + '</p><div class="scheda vel"><h3>' + esc(t("wasteScheduleTitle")) + '</h3><p class="pre">' + esc(t("wasteSchedule")) + "</p><p>" + esc(t("wasteNB")) + "</p></div><p>" + esc(t("wasteNote")) + "</p>";
  };
  V.faq = function () {
    return '<h1 class="voce-menu">' + esc(t("menuFaq")) + "</h1>" + [1, 2, 3, 4].map(function (n) {
      return "<details><summary>" + esc(t("faq" + n + "Q")) + '</summary><p class="pre">' + esc(t("faq" + n + "A")) + "</p></details>";
    }).join("");
  };
  V.supermarket = function () {
    return '<h1 class="voce-menu">' + esc(t("menuSupermarket")) + '</h1><p class="sotto">' + esc(t("supermarketSubtitle")) + "</p>" + SPESA.map(luogo).join("") +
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
      extra.map(function (s) { return '<div class="luogo"><div class="tondo"><img loading="lazy" src="' + src(s[2]) + '" alt=""></div><div><h4>' + esc(t(s[0])) + '</h4><p class="dist">' + esc(t(s[1])) + "</p></div></div>"; }).join("") +
      '</div><div class="azioni"><a class="btn wa" href="' + WA + '" target="_blank" rel="noopener">' + ic("message-circle") + "WhatsApp</a></div>";
  };
  V.review = function () {
    return "<h1>" + esc(t("reviewTitlePage")) + '</h1><p class="lead">' + esc(t("reviewDesc")) + '</p><div class="stelle">' + [1, 2, 3, 4, 5].map(function () { return ic("star"); }).join("") + "</div>" +
      '<a class="btn" target="_blank" rel="noopener" href="https://www.google.com/search?q=Dimora+delle+Storie+Tempio+Pausania">' + esc(t("writeReview")) + "</a>" +
      '<div class="filo"></div><h2 style="text-align:center">' + esc(t("thanksForChoosing")) + "</h2>" +
      '<div class="scheda vel velluto-chiaro contatti" id="contatti"><p class="serif" style="font-size:24px;color:var(--crema);margin-bottom:8px">Luca, Ornella e Alice</p>' +
      '<a href="' + WA + '" target="_blank" rel="noopener">' + ic("phone") + "+39 379 165 6864</a>" +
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
    if (!chiave) return; // si aggiorna sempre: la password può cambiare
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
