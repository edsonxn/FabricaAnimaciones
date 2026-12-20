/* ¿Qué comemos? Juchipila — puente de la APP NATIVA (Capacitor). Solo se empaca en la app (build_www.py lo copia a
   www/assets/qc-app.js y lo mete en cada página, antes de app.js); la página web nunca lo carga.
   - Datos vivos: negocios.json y destacados.json se piden a la web al abrir; sin red, la última copia guardada o la empacada.
   - Fichas vivas: la ficha de un negocio se refresca con la de la web (opiniones, menú, fotos nuevas); un negocio dado de
     alta después de compilar la app se abre en negocio/_ficha/?s=<slug> con su ficha bajada de la web.
   - Rutas: el servidor local de Capacitor no sirve «carpeta/» → «carpeta/index.html»: se corrige en enlaces e historial.
   - Formularios y estadísticas: app.js usa QC_APP.api (la web); CapacitorHttp los manda desde Android, sin CORS.
   - Sensación de app: barra de estado con el color de la marca, botón atrás que cierra paneles, «Tomar foto / Galería». */
(function () {
  "use strict";
  var C = window.Capacitor;
  if (!C || !C.isNativePlatform || !C.isNativePlatform()) return;
  var CFG = /*__QC_CFG__*/ { remoto: "https://quecomemosjuchipila.com/", version: "dev", prueba: false };
  var PAQ = /*__QC_PAQ__*/ { slugs: [], archivos: [] };
  var REMOTO = CFG.remoto, P = C.Plugins || {};
  var SLUGS = new Set(PAQ.slugs), ARCH = new Set(PAQ.archivos);
  var QC = window.QC || (window.QC = { raiz: "./", pagina: "inicio" });
  window.QC_APP = { plataforma: C.getPlatform(), api: REMOTO, version: CFG.version, noMedir: !!CFG.prueba };
  document.documentElement.classList.add("qc-app", "qc-" + C.getPlatform());

  // ---------- estilos solo de la app: franja de la barra de estado y márgenes seguros ----------
  var css = document.createElement("style");
  css.textContent =
    "html.qc-app{--qc-arriba:var(--safe-area-inset-top,0px);--qc-abajo:var(--safe-area-inset-bottom,0px)}" +
    "html.qc-app body{padding-top:var(--qc-arriba);padding-bottom:var(--qc-abajo)}" +
    "html.qc-app body::before{content:'';position:fixed;left:0;right:0;top:0;height:var(--qc-arriba);background:#b8401f;z-index:99999;pointer-events:none}" +
    "html.qc-app .tope{top:var(--qc-arriba)}" +
    "html.qc-app .hoja{padding-bottom:max(10px,var(--qc-abajo))}" +
    "html.qc-app{-webkit-tap-highlight-color:transparent}" +
    ".qc-hoja-foto{position:fixed;inset:0;z-index:100000;background:rgba(30,15,5,.45);display:flex;align-items:flex-end;justify-content:center;animation:qcF .2s}" +
    ".qc-hoja-foto .caja{width:100%;max-width:560px;background:#fffaf2;border-radius:24px 24px 0 0;padding:18px 16px calc(16px + var(--qc-abajo));box-shadow:0 -10px 40px rgba(40,20,5,.35);animation:qcS .28s cubic-bezier(.2,.9,.2,1)}" +
    ".qc-hoja-foto h3{margin:2px 4px 12px;font:800 19px Titulo,system-ui,sans-serif;color:#2a1a10}" +
    ".qc-hoja-foto button{display:flex;align-items:center;gap:12px;width:100%;height:58px;margin:0 0 10px;border:0;border-radius:16px;font:700 17px system-ui,sans-serif;padding:0 18px;background:#fff;color:#2a1a10;box-shadow:inset 0 0 0 2px #eadcc6}" +
    ".qc-hoja-foto button.cam{background:#b8401f;color:#fff;box-shadow:none}" +
    ".qc-hoja-foto button.no{justify-content:center;background:transparent;box-shadow:none;color:#7d6b5d;height:46px;margin:0}" +
    ".qc-hoja-foto b{font-size:24px}" +
    ".qc-sin-red{margin:40px 8px;text-align:center;font-size:17px}.qc-sin-red .e{font-size:52px}.qc-sin-red button{margin-top:14px;height:48px;padding:0 22px;border:0;border-radius:14px;background:#b8401f;color:#fff;font:700 16px system-ui}" +
    ".qc-sin-anim,.qc-sin-anim *{animation:none!important}" +
    ".qc-carga{position:fixed;left:0;top:0;height:3px;width:100%;z-index:100001;pointer-events:none;background:linear-gradient(90deg,#e0a526,#b8401f);transform-origin:0 50%;transform:scaleX(0);animation:qcC 1.6s cubic-bezier(.1,.7,.2,1) forwards;box-shadow:0 0 8px rgba(224,165,38,.8)}" +
    "@keyframes qcC{0%{transform:scaleX(0)}15%{transform:scaleX(.35)}100%{transform:scaleX(.9)}}" +
    "@keyframes qcF{from{opacity:0}}@keyframes qcS{from{transform:translateY(100%)}}";
  document.head.appendChild(css);

  // ---------- rutas: «carpeta/» → «carpeta/index.html» ----------
  function aLocal(url) {
    var u = new URL(url, location.href);
    if (u.origin !== location.origin) return null;
    var m = u.pathname.match(/^\/negocio\/([^\/]+)\/(?:index\.html)?$/);
    if (m && m[1] !== "_ficha" && !SLUGS.has(decodeURIComponent(m[1]))) {   // negocio nuevo: ficha bajada de la web
      return "/negocio/_ficha/index.html?s=" + m[1] + u.hash;
    }
    if (u.pathname !== "/" && u.pathname.slice(-1) === "/") return u.pathname + "index.html" + u.search + u.hash;
    return null;
  }
  // 20-dic: barra de carga al instante: al tocar algo que cambia de pantalla, la pantalla vieja se quedaba quieta ~0.5 s
  // (se armaba la nueva) y parecía que el toque no había entrado.
  function cargando() {
    if (document.querySelector(".qc-carga")) return;
    var b = document.createElement("div"); b.className = "qc-carga"; document.body.appendChild(b);
    setTimeout(function () { b.remove(); }, 8000);
  }
  window.QC_APP.cargando = cargando;
  addEventListener("pageshow", function (e) { if (e.persisted) [].forEach.call(document.querySelectorAll(".qc-carga"), function (x) { x.remove(); }); });
  addEventListener("click", function (ev) {               // burbuja en window: va después de los clics de app.js
    if (ev.defaultPrevented || ev.button) return;
    var a = ev.target.closest && ev.target.closest("a[href]");
    if (!a) return;
    var h = a.getAttribute("href");
    if (!h || h.charAt(0) === "#" || /^(tel|mailto|sms|whatsapp|geo|intent):/i.test(h)) return;
    // 18-dic: archivos nuestros (PDF del menú, fotos) y «pestaña nueva»: la vista de la app no abre PDFs ni ventanas nuevas
    // (salía «página no encontrada»). Un archivo se abre desde la web en el navegador del cel; una página, aquí mismo.
    var u0 = new URL(a.href, location.href);
    if (u0.origin === location.origin && /\.(pdf|jpe?g|png|webp|mp4)$/i.test(u0.pathname)) {
      ev.preventDefault(); cargando(); location.href = REMOTO + rutaRel(u0) + u0.search; return;
    }
    if (a.target === "_blank" && u0.origin === location.origin) { ev.preventDefault(); cargando(); location.href = aLocal(a.href) || a.href; return; }
    if (a.target === "_blank" || a.hasAttribute("download")) return;
    var nuevo = aLocal(a.href);
    if (u0.origin === location.origin && (u0.pathname !== location.pathname || u0.search !== location.search)) cargando();
    if (nuevo) { ev.preventDefault(); location.href = nuevo; }
  });
  ["pushState", "replaceState"].forEach(function (k) {
    var orig = history[k];
    history[k] = function (st, t, url) {
      if (url != null) { var n = aLocal(String(url)); if (n) url = n; }
      return orig.call(this, st, t, url);
    };
  });
  // buscador del encabezado (GET a la raíz): la raíz sí la sirve Capacitor; las demás carpetas no
  document.addEventListener("submit", function (ev) {
    var f = ev.target;
    if ((f.method || "get").toLowerCase() !== "get" || !f.getAttribute("action")) return;
    var n = aLocal(f.action);
    if (n) { ev.preventDefault(); location.href = n.split("?")[0] + "?" + new URLSearchParams(new FormData(f)).toString(); }
  }, true);

  // ---------- archivos que no vienen en la app → de la web ----------
  var RAIZ_LOCAL = new URL(QC.raiz || "./", location.href);
  function rutaRel(abs) { return decodeURIComponent(abs.pathname.replace(/^\//, "")); }
  function remotoSiFalta(rel) {                         // rel = ruta desde la raíz del sitio (fotos/x.jpg)
    if (!rel || /^(https?:|data:|blob:)/.test(rel)) return rel;
    return ARCH.has(rel.split("?")[0]) ? rel : REMOTO + rel;
  }
  window.QC_APP.ruta = remotoSiFalta;
  function arreglarHTML(raiz, baseRemota) {             // <main> bajado de la web: imágenes/videos que no traemos → web
    raiz.querySelectorAll("[src],[poster],a[href],[style*='url(']").forEach(function (el) {
      ["src", "poster", "href"].forEach(function (at) {
        var v = el.getAttribute(at);
        if (!v || /^(https?:|data:|blob:|tel:|mailto:|#|javascript:)/i.test(v)) return;
        var abs = new URL(v, baseRemota), rel = rutaRel(abs);
        var esArchivo = /\.[a-z0-9]{2,5}$/i.test(abs.pathname) && !/\.html$/i.test(abs.pathname);
        if (esArchivo && !ARCH.has(rel)) el.setAttribute(at, REMOTO + rel + abs.search);
      });
      var st = el.getAttribute("style");
      if (st && st.indexOf("url(") >= 0) el.setAttribute("style", st.replace(/url\((['"]?)([^'")]+)\1\)/g, function (t, q, u) {
        if (/^(https?:|data:)/.test(u)) return t;
        var rel = rutaRel(new URL(u, baseRemota));
        return ARCH.has(rel) ? t : "url(" + q + REMOTO + rel + q + ")";
      }));
    });
  }

  // ---------- datos vivos ----------
  var fetchBase = window.fetch.bind(window);           // ya viene con CapacitorHttp (sin CORS hacia la web)
  function conTiempo(p, ms) {
    return Promise.race([p, new Promise(function (_, no) { setTimeout(function () { no(new Error("tiempo")); }, ms); })]);
  }
  function leer(k) { try { return JSON.parse(localStorage.getItem(k) || "null"); } catch (e) { return null; } }
  function guardar(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function arreglarDatos(nombre, d) {
    if (nombre === "negocios" && d && d.negocios) d.negocios.forEach(function (b) { if (b.foto) b.foto = remotoSiFalta(b.foto); });
    if (nombre === "destacados" && Array.isArray(d)) d.forEach(function (x) {
      if (x.video) x.video = remotoSiFalta(x.video); if (x.poster) x.poster = remotoSiFalta(x.poster);
    });
    return d;
  }
  function respuesta(d) { return new Response(JSON.stringify(d), { status: 200, headers: { "Content-Type": "application/json" } }); }
  function bajar(nombre) {
    return conTiempo(fetchBase(REMOTO + "assets/" + nombre + ".json?app=" + Math.floor(Date.now() / 60000)), 3500)
      .then(function (r) { if (!r.ok) throw new Error("http " + r.status); return r.json(); })
      .then(function (d) {
        if (nombre === "negocios" && !(d && d.negocios && d.categorias)) throw new Error("formato");
        guardar("qc-app-" + nombre, { t: Date.now(), d: d });
        return d;
      });
  }
  function datosVivos(nombre, local, opt) {
    var cache = leer("qc-app-" + nombre);
    var empacado = function () { return fetchBase(local, opt).then(function (r) { return r.json(); }); };
    var elegir = function (d) {                         // la copia guardada vs. la empacada: gana la más nueva
      if (nombre !== "negocios" || !cache) return Promise.resolve(cache ? cache.d : null).then(function (x) { return x || empacado(); });
      // 20-dic: se compara la hora de generación (antes solo la fecha «actualizado», que casi no cambia: sin red ganaba
      // una copia guardada vieja, sin los horarios de la 1.3.2, y ningún negocio salía cerrado).
      var marca = function (x) { return (x && (x.generado || x.actualizado)) || ""; };
      return empacado().then(function (e) { return marca(e) >= marca(cache.d) ? e : cache.d; }, function () { return cache.d; });
    };
    var p;
    if (cache && Date.now() - cache.t < 5 * 60 * 1000) {   // bajada hace menos de 5 min: al instante, y se renueva atrás
      p = Promise.resolve(cache.d); bajar(nombre).catch(function () {});
    } else {
      p = bajar(nombre).catch(function () { return elegir(); });
    }
    return p.then(function (d) { return respuesta(arreglarDatos(nombre, JSON.parse(JSON.stringify(d)))); });
  }
  window.fetch = function (res, opt) {
    var u = typeof res === "string" ? res : (res && res.url) || "";
    var m = /(?:^|\/)assets\/(negocios|destacados)\.json/.exec(u);
    if (m && new URL(u, location.href).origin === location.origin) return datosVivos(m[1], u, opt);
    return fetchBase(res, opt);
  };

  // ---------- ficha viva ----------
  function fichaViva() {
    var main = document.querySelector("main.ficha");
    if (QC.pagina !== "negocio" || !main) return Promise.resolve();
    var slug = QC.slug || new URLSearchParams(location.search).get("s") || "";
    if (!/^[a-z0-9-]{1,90}$/.test(slug)) slug = "";
    QC.slug = slug;
    if (!slug) return Promise.resolve();
    var enApp = SLUGS.has(slug), clave = "qc-app-ficha-" + slug;
    var base = REMOTO + "negocio/" + slug + "/";
    // 20-dic: la ficha ya NO se redibuja si la de la web dice lo mismo (antes se reemplazaba siempre a los ~2 s y las
    // animaciones de entrada arrancaban dos veces: «se traba»). Si cambia, se cambia sin volver a animar.
    var firma = function (el) {
      return (el.textContent || "").replace(/\s+/g, " ").trim() + "|" +
        [].map.call(el.querySelectorAll("img[src],[style*='url(']"), function (x) { return (x.getAttribute("src") || x.getAttribute("style") || "").split("/").pop(); }).join(",");
    };
    var poner = function (html) {
      var doc = new DOMParser().parseFromString(html, "text/html");
      var m = doc.querySelector("main.ficha");
      if (!m) throw new Error("sin ficha");
      arreglarHTML(m, base);
      if (doc.title) document.title = doc.title;
      if (main.querySelector(".qc-sin-red, p.det:only-child") === null && firma(m) === firma(main)) return true;
      if (main.childElementCount && !main.querySelector(".qc-sin-red")) main.classList.add("qc-sin-anim");
      main.innerHTML = m.innerHTML;
      return true;
    };
    var guardar2 = function (html) { try { localStorage.setItem(clave, html); localStorage.setItem(clave + ":t", String(Date.now())); } catch (e) {} };
    var remotoLargo = fetchBase(base).then(function (r) { if (!r.ok) throw new Error("http " + r.status); return r.text(); });
    remotoLargo.catch(function () {});
    // 20-dic (medido en el cel): antes la ficha empacada esperaba hasta 1.5 s a la web ANTES de cargar app.js
    // (el menú y el pedido no respondían). Ahora: la web tiene 0.4 s; si no llega, se usa la copia guardada
    // (o la empacada) y la de la web se guarda para la próxima vez.
    var remoto = conTiempo(remotoLargo, enApp ? 400 : 9000);
    var cacheT = 0, cacheH = null;
    try { cacheT = +localStorage.getItem(clave + ":t") || 0; cacheH = localStorage.getItem(clave); } catch (e) {}
    if (cacheH && Date.now() - cacheT < 15 * 60 * 1000) {
      try { poner(cacheH); remotoLargo.then(guardar2, function () {}); return Promise.resolve(); } catch (e) {}
    }
    if (cacheH && Date.now() - cacheT < 7 * 864e5) {       // copia de hace < 7 días: al instante, y se renueva atrás
      try { poner(cacheH); remotoLargo.then(guardar2, function () {}); return Promise.resolve(); } catch (e) {}
    }
    if (enApp) remotoLargo.then(guardar2, function () {});
    return remoto
      .then(function (html) { poner(html); guardar2(html); })
      .catch(function () {
        if (enApp) return;                              // sin red: se queda la ficha empacada
        var guardada = null; try { guardada = localStorage.getItem(clave); } catch (e) {}
        if (guardada) { try { poner(guardada); return; } catch (e) {} }
        main.innerHTML = '<div class="qc-sin-red"><div class="e">📡</div><p><b>Necesitas internet para ver este negocio.</b><br>Es nuevo en el directorio y todavía no viene guardado en la app.</p>' +
          '<button type="button" onclick="location.reload()">Reintentar</button></div>';
      });
  }

  // ---------- «Tomar foto» o «Elegir de la galería» en las fotos del alta y las opiniones ----------
  var hojaFoto = null;
  function cerrarHojaFoto() { if (hojaFoto) { hojaFoto.remove(); hojaFoto = null; return true; } return false; }
  document.addEventListener("click", function (ev) {
    var t = ev.target, inp = null;
    if (!t || !t.closest) return;
    if (t.matches("input[type=file]")) inp = t;
    else { var lb = t.closest("label"); if (lb) inp = lb.querySelector("input[type=file]") || (lb.control && lb.control.type === "file" ? lb.control : null); }
    if (!inp || inp.disabled) return;
    if (inp._qcPasa) { inp._qcPasa = false; return; }
    ev.preventDefault(); ev.stopPropagation();
    cerrarHojaFoto();
    hojaFoto = document.createElement("div");
    hojaFoto.className = "qc-hoja-foto";
    hojaFoto.innerHTML = '<div class="caja" role="dialog" aria-label="Agregar foto"><h3>Agregar foto</h3>' +
      '<button type="button" class="cam"><b>📷</b> Tomar foto con la cámara</button>' +
      '<button type="button" class="gal"><b>🖼️</b> Elegir de la galería</button>' +
      '<button type="button" class="no">Cancelar</button></div>';
    document.body.appendChild(hojaFoto);
    var abrir = function (camara) {
      cerrarHojaFoto();
      if (camara) inp.setAttribute("capture", "environment"); else inp.removeAttribute("capture");
      inp._qcPasa = true; inp.click();
    };
    hojaFoto.querySelector(".cam").onclick = function () { abrir(true); };
    hojaFoto.querySelector(".gal").onclick = function () { abrir(false); };
    hojaFoto.querySelector(".no").onclick = cerrarHojaFoto;
    hojaFoto.onclick = function (e) { if (e.target === hojaFoto) cerrarHojaFoto(); };
  }, true);

  // ---------- botón atrás de Android: primero cierra lo que esté abierto ----------
  function cerrarAlgo() {
    if (cerrarHojaFoto()) return true;
    var ped = document.querySelector("#hoja-pedido.abierta");
    if (ped) { ped.querySelector(".cierra").click(); return true; }
    var panel = document.getElementById("cat-panel");
    if (panel && !panel.hidden) { document.dispatchEvent(new KeyboardEvent("keydown", { key: "Escape", bubbles: true })); return true; }
    var hoja = document.querySelector("#hoja.abierta");
    if (hoja) { var x = hoja.querySelector(".cierra"); x ? x.click() : hoja.classList.remove("abierta"); return true; }
    var rl = document.querySelector(".reels.abierto .rl-cierra");
    if (rl) { rl.click(); return true; }
    var tour = document.querySelector("#tour-bt.on");
    if (tour) { tour.click(); return true; }
    return false;
  }
  var manejaAtras = function (e) {
    if (cerrarAlgo()) return;
    if (e && e.canGoBack) { cargando(); history.back(); }
    else P.App.exitApp();
  };
  var asaAtras = null;
  function oirAtras() {
    if (!(P.App && P.App.addListener)) return;
    var viejo = asaAtras; asaAtras = null;
    Promise.resolve(viejo && viejo.remove && viejo.remove()).catch(function () {}).then(function () {
      return P.App.addListener("backButton", manejaAtras);
    }).then(function (h) { asaAtras = h; }, function () {});
  }
  oirAtras();
  // 20-dic: la pantalla vuelve de la memoria (bfcache): al cargar la ficha, Capacitor borró los oyentes (Bridge.reset);
  // sin esto el gesto atrás ya no cerraba la hoja del mapa ni el pedido.
  addEventListener("pageshow", function (e) { if (e.persisted) oirAtras(); });

  // ---------- arranque: barras, ficha viva, app.js y fuera la pantalla de inicio ----------
  function arrancar() {
    try {
      if (P.SystemBars) {
        P.SystemBars.setStyle({ style: "DARK", bar: "StatusBar" });
        P.SystemBars.setStyle({ style: "LIGHT", bar: "NavigationBar" });
      }
    } catch (e) {}
    fichaViva().catch(function () {}).then(function () {
      // la ficha de un negocio nuevo se arma después de cargar: el salto «#menu» se hace a mano
      if (location.hash.length > 1 && QC.pagina === "negocio") {
        var el = document.getElementById(decodeURIComponent(location.hash.slice(1)));
        if (el) setTimeout(function () {
          scrollTo(0, Math.max(0, el.getBoundingClientRect().top + scrollY - (parseFloat(getComputedStyle(el).scrollMarginTop) || 0)));
        }, 30);
      }
      if (window.QC_APPJS) return import(new URL(window.QC_APPJS, location.href).href);
    }).catch(function (e) { console.error("app.js", e); }).then(function () {
      setTimeout(function () { try { P.SplashScreen && P.SplashScreen.hide({ fadeOutDuration: 250 }); } catch (e) {} }, 120);
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", arrancar);
  else arrancar();
})();
