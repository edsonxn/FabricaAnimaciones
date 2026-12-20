// ¿Qué comemos? · Juchipila — lógica de la página (buscador, categorías, ruleta, mapa 3D, alta)
const QC = window.QC || { raiz: "./", pagina: "inicio" };
// 19-dic: raíz ABSOLUTA. Antes era relativa («./», «../») y al cambiar de categoría (history.replaceState) la dirección
// cambiaba de carpeta pero R no: los íconos daban 404 (círculos en blanco) y la siguiente categoría salía en
// /gorditas/restaurantes-y-comida-corrida/ («Página web no disponible» en la app).
const R = new URL(QC.raiz, location.href).href;
// La portada cambia su dirección a /<categoría>/ sin recargar: con <base> en la raíz, los enlaces e imágenes relativas del HTML
// («./gorditas/», «./assets/…») siguen apuntando a la raíz y no a /<categoría>/<categoría>/.
if (QC.pagina === "inicio" && !document.querySelector("base")) { const bs = document.createElement("base"); bs.href = R; document.head.prepend(bs); }
// App nativa (app/qc-app.js; solo existe dentro de la app): formularios y estadísticas van a la web con dirección completa.
// En la página web APP no existe y todo queda igual que siempre.
const APP = window.QC_APP;
const API = APP ? APP.api : R;
const RUTA = f => {   // la app pone la foto de un negocio nuevo con su dirección web; lo que no trae empacado lo pide a la web
  if (!f || /^https?:\/\//.test(f)) return f;
  const x = window.QC_APP && QC_APP.ruta ? QC_APP.ruta(f) : f;
  return /^https?:\/\//.test(x) ? x : R + x;
};
const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];
const sin = s => (s || "").normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase();
const fmt = t => (t ? `${t.slice(0, 3)} ${t.slice(3, 6)} ${t.slice(6)}` : "");
const esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

// ---------- estadísticas propias (sin cookies; evento.php) ----------
const AL = () => Math.random().toString(36).slice(2, 12);
const VIS = (() => { try { return localStorage.getItem("qc-v") || (localStorage.setItem("qc-v", AL()), localStorage.getItem("qc-v")); } catch { return ""; } })();
const SES = (() => { try { return sessionStorage.getItem("qc-s") || (sessionStorage.setItem("qc-s", AL()), sessionStorage.getItem("qc-s")); } catch { return ""; } })();
const NO_MEDIR = APP ? APP.noMedir : /^(localhost|127\.|\[::1\])/.test(location.hostname) || navigator.webdriver;
let cola = [], tMedir = null;
function medir(t, datos = {}) {
  if (NO_MEDIR) return;
  cola.push({ t, p: location.pathname.replace(/index\.html$/, "").replace(/^.*?(\/negocio\/|\/[a-z-]+\/$|\/$)/, "$1").slice(0, 80), ...datos });
  clearTimeout(tMedir); tMedir = setTimeout(enviarMedidas, 4000);
}
function enviarMedidas() {
  if (!cola.length) return;
  const cuerpo = JSON.stringify({ v: VIS, s: SES, e: cola.splice(0, 60) });
  if (!(navigator.sendBeacon && navigator.sendBeacon(`${API}evento.php`, new Blob([cuerpo], { type: "text/plain" }))))
    fetch(`${API}evento.php`, { method: "POST", body: cuerpo, keepalive: true }).catch(() => {});
}
const T0 = Date.now(); let hondo = 0;
addEventListener("scroll", () => { hondo = Math.max(hondo, Math.round(100 * (scrollY + innerHeight) / document.documentElement.scrollHeight)); }, { passive: true });
addEventListener("pagehide", () => { medir("salida", { seg: Math.round((Date.now() - T0) / 1000), scroll: hondo, slug: QC.slug || "" }); enviarMedidas(); });
document.addEventListener("visibilitychange", () => document.visibilityState === "hidden" && enviarMedidas());
// 20-dic: MEMORIA DE LA PANTALLA. Al ir a una ficha y regresar (gesto atrás), la portada queda donde estaba: scroll, categoría,
// lista abierta y cámara del mapa. Con la caché de atrás/adelante (bfcache: Chrome, y la app con MainActivity) ni se recarga;
// si el teléfono la sacó de memoria, se restaura con esto sin telón, sin vuelo de entrada y sin animaciones repetidas.
const llaveVuelta = () => "qc-vuelta:" + location.pathname.replace(/index\.html$/, "");
addEventListener("pagehide", () => {
  if (QC.pagina === "negocio") return;
  const c = mapa && mapa.camara;
  try { sessionStorage.setItem(llaveVuelta(), JSON.stringify({ y: Math.round(scrollY), f: filtro, n: cuantos, t: Date.now(),
    cam: c ? { tx: c.tx, ty: c.ty, d: c.d, giro: c.giro, inc: c.inc } : null })); } catch {}
});
const VUELTA = (() => {
  try {
    const nav = performance.getEntriesByType("navigation")[0];
    if (!nav || nav.type !== "back_forward") return null;
    const v = JSON.parse(sessionStorage.getItem(llaveVuelta()) || "null");
    return v && Date.now() - v.t < 3 * 3600e3 ? v : null;
  } catch { return null; }
})();
if (VUELTA) { document.documentElement.classList.add("de-vuelta"); try { history.scrollRestoration = "manual"; } catch {} }
addEventListener("pageshow", e => {
  if (!e.persisted) return;
  document.documentElement.classList.add("de-vuelta");
  medir("vista", { slug: QC.slug || "", cat: QC.cat || "", bf: 1, w: innerWidth });
});
{
  const u = new URLSearchParams(location.search);
  medir("vista", { slug: QC.slug || "", cat: QC.cat || "", ref: document.referrer && !document.referrer.includes(location.host) ? document.referrer.split("?")[0] : "",
                   utm: u.get("utm_source") || u.get("fbclid") && "facebook" || (APP ? "app-" + APP.plataforma : ""), w: innerWidth });
}
// clics en llamar / WhatsApp / cómo llegar / menú, con el negocio al que pertenecen
document.addEventListener("click", ev => {
  const a = ev.target.closest("a, .carta, button.cat, [data-k]");
  if (!a) return;
  const slug = a.closest("[data-slug]")?.dataset.slug || QC.slug || "";
  const de = a.closest(".hoja") ? "hoja" : a.closest(".ficha") ? "ficha" : a.closest("#lista, .lista") ? "lista" : a.closest("#ruleta") ? "ruleta" : "";
  const h = a.getAttribute("href") || "";
  if (h.startsWith("tel:")) medir("llamar", { slug, de });
  else if (h.includes("wa.me/")) medir("whatsapp", { slug, de });
  else if (h.includes("google.com/maps")) medir("llegar", { slug, de });
  else if (h.includes("/negocio/")) medir("ficha", { slug: h.split("/negocio/")[1].replace(/\/.*$/, ""), de });
  else if (a.closest("#ruleta")) medir("ruleta", { cat: a.dataset.k || "", slug });
  else if (h.includes("#menu") || a.closest(".menu-fotos")) medir("menu", { slug });
}, true);

let D = null, CAT = {}, filtro = QC.cat || "todos", texto = "", mapa = null, cargandoMapa = null, cuantos = 24;
// 19-dic (Edson): en la portada, sin búsqueda ni categoría, solo 3 destacados AL AZAR (cambian en cada visita) + «Ver todos»
let verTodos = false;
const SUERTE = new Map();
// 19-dic (Edson): Chenda y El Davis con MÁS probabilidad de salir en destacados (no siempre). Sorteo con peso:
// clave = azar^(1/peso), gana la clave más alta (con 13 lugares con teléfono, cada uno sale ~5 de cada 10 visitas; los demás ~2).
const PESO_DEST = { "cenaduria-chenda": 3.5, "burguers-el-davis": 3.5 };
const suerte = b => { if (!SUERTE.has(b.slug)) SUERTE.set(b.slug, -(Math.random() ** (1 / (PESO_DEST[b.slug] || 1)))); return SUERTE.get(b.slug); };


// ---------- ¿abierto ahora? (20-dic, Edson) ----------
// altas.json → horas = {lun:"18:00-23:00", mar:"…", …}; día que falta = cerrado; "?" = hora sin confirmar (8 a.m.-10 p.m.).
// Sin «horas» no sabemos su horario: nunca se apaga. Hora de Juchipila = Centro de México (UTC-6, sin horario de verano).
const DIAS_H = ["dom", "lun", "mar", "mie", "jue", "vie", "sab"];
const NOM_DIA = ["domingo", "lunes", "martes", "miércoles", "jueves", "viernes", "sábado"];
const minH = (t, def) => { if (!t || t === "?") return def; const [h, m] = t.split(":").map(Number); return h * 60 + (m || 0); };
function rangosDia(b, d) {
  const t = b.horas && b.horas[DIAS_H[(d + 7) % 7]];
  if (!t) return [];
  return String(t).split(",").map(x => x.trim()).filter(Boolean).map(x => {
    if (x === "?") return [480, 1320];
    const [a, z] = x.split("-"); const i = minH(a, 480); let f = minH(z, 1320); if (f <= i) f += 1440;   // cruza la medianoche
    return [i, f];
  });
}
function relojJch() { const t = new Date(Date.now() - 6 * 3600e3); return { d: t.getUTCDay(), m: t.getUTCHours() * 60 + t.getUTCMinutes() }; }
function fmtHora(m) { m %= 1440; const h = Math.floor(m / 60), mm = m % 60; return `${h % 12 || 12}${mm ? ":" + String(mm).padStart(2, "0") : ""} ${h < 12 ? "a.m." : "p.m."}`; }
function estadoHoras(b) {
  if (!b || !b.horas) return null;
  const { d, m } = relojJch();
  for (const [i, f] of rangosDia(b, d)) if (m >= i && m < f) return { abierto: true, txt: `Cierra ${f >= 1440 ? (f === 1440 ? "a medianoche" : fmtHora(f)) : fmtHora(f)}` };
  for (const [i, f] of rangosDia(b, d - 1)) if (f > 1440 && m < f - 1440) return { abierto: true, txt: `Cierra ${fmtHora(f)}` };
  for (let k = 0; k < 8; k++) {
    const sig = rangosDia(b, d + k).map(r => r[0]).filter(i => k > 0 || i > m).sort((x, y) => x - y)[0];
    if (sig != null) return { abierto: false, txt: `Abre ${k === 0 ? "hoy" : k === 1 ? "mañana" : "el " + NOM_DIA[(d + k) % 7]} ${fmtHora(sig)}` };
  }
  return { abierto: false, txt: "Sin días confirmados" };
}
const cerradoAhora = b => { const e = estadoHoras(b); return !!(e && !e.abierto); };

// ---------- barra superior ----------
addEventListener("scroll", () => $(".tope")?.classList.toggle("con-borde", scrollY > 8), { passive: true });

// ---------- tarjeta (misma que genera.py) ----------
// 19-dic: cada tarjeta con la identidad del negocio (altas.json → marca: c1 color, c2 fondo oscuro, tinta sobre c1, letra, patrón)
function lum(h) { const n = parseInt(String(h).slice(1), 16), f = v => { v /= 255; return v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; };
  return .2126 * f(n >> 16 & 255) + .7152 * f(n >> 8 & 255) + .0722 * f(n & 255); }
function contraste(a, b) { const x = lum(a), y = lum(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); }
function estiloMarca(m) {
  if (!m || !/^#[0-9a-f]{6}$/i.test(m.c1 || "")) return "";
  let fondo = /^#[0-9a-f]{6}$/i.test(m.c2 || "") ? m.c2 : "#1c120c";
  if (lum(fondo) > .18) fondo = "#1c120c";                       // la tarjeta va oscura para que el color de la marca brille
  const nom = contraste(m.c1, fondo) >= 3 ? m.c1 : "#ffffff";    // el nombre en su color solo si se lee
  const tinta = contraste(m.c1, "#141414") > contraste(m.c1, "#ffffff") ? "#141414" : "#ffffff";
  return `;--m1:${m.c1};--m2:${fondo};--mn:${nom};--mt:${tinta}`;
}
function tarjeta(b, i = 0) {
  const c = CAT[b.cat] || { e: "🍴", n: "Comida", color: "#7d6b5d", slug: "" };
  const mapa = b.lat ? `<a class="bt mapa" href="https://www.google.com/maps/search/?api=1&query=${b.lat},${b.lng}" target="_blank" rel="noopener" aria-label="Cómo llegar a ${esc(b.nombre)}">📍 <span class="tx">Cómo llegar</span></a>` : "";
  const ver = `<a class="bt ver" href="${R}negocio/${b.slug}/${b.menu ? "#menu" : ""}">${b.menu ? "Ver menú y pedir" : "Ver negocio"} <span class="fl">→</span></a>`;
  const eh = estadoHoras(b);
  const sellos = [
    eh ? `<span class="sello ${eh.abierto ? "abre" : "cerr"}">${eh.abierto ? "● Abierto" : "🌙 Cerrado"} · ${esc(eh.txt)}</span>` : "",
    b.destacado ? `<span class="sello top">★ Destacado</span>` : "",
    b.confirmado ? `<span class="sello ok">✔ Confirmado</span>` : "",
    b.domicilio === true ? `<span class="sello dom">🛵 ${b.envio === "gratis" ? "Envío gratis" : typeof b.envio === "number" ? "Envío $" + b.envio : String(b.envio || "").startsWith("desde") ? "Envío " + b.envio.replace("desde ", "desde $") : "A domicilio"}</span>` : "",
    b.horario ? `<span class="sello">🕑 ${esc(b.horario)}</span>` : "",
    b.menu ? `<span class="sello menu-s">📋 Menú con precios</span>` : "",
    b.n_res ? `<span class="sello estr">★ ${b.calif} (${b.n_res})</span>` : "",
    b.estado === "reportado" ? `<span class="sello rep">Reportado como cerrado</span>` : "",
  ].join("");
  const acc = b.tel
    ? `<a class="bt llama" href="tel:+52${b.tel}" aria-label="Llamar al ${fmt(b.tel)}"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg><span class="tx">${fmt(b.tel)}</span></a><a class="bt wa" href="https://wa.me/52${b.tel}?text=${encodeURIComponent("Hola, los encontré en ¿Qué comemos? Juchipila. ¿Me toman un pedido?")}" target="_blank" rel="noopener" aria-label="WhatsApp"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" d="M3.6 20.4l1.2-4.1A8.4 8.4 0 1 1 8 19.2z"/><path fill="currentColor" d="M9.1 7.6c.3-.4.8-.4 1 .1l.7 1.6c.1.3 0 .6-.2.8l-.5.5c.5 1.1 1.4 2 2.5 2.5l.5-.5c.2-.2.5-.3.8-.2l1.6.7c.5.2.5.7.1 1-.8.8-2 1-3 .6-2-.9-3.6-2.5-4.5-4.5-.5-1-.2-2.2.6-3z"/></svg><span class="tx">WhatsApp</span></a><span class="salto"></span>${mapa}${ver}`
    : `<a class="bt falta" href="${R}agrega-tu-negocio/?de=${encodeURIComponent(b.slug)}">¿Tienes su teléfono? Pásalo</a><span class="salto"></span>${mapa}${ver}`;
  const ft = b.foto ? RUTA(b.foto) : R + "assets/cats/" + b.cat + ".jpg";
  return `<article class="tarj con-ft${b.destacado ? " dest" : ""}${b.marca ? " marca" : ""}${eh && !eh.abierto ? " cerrado" : ""}" data-slug="${b.slug}"${b.marca ? ` data-letra="${esc(b.marca.letra || "")}" data-patron="${esc(b.marca.patron || "")}"` : ""} style="--i:${Math.min(i, 12)};--c:${c.color}${estiloMarca(b.marca)}"><i class="tarj-ft" aria-hidden="true" style="background-image:url('${ft}')"></i>
    ${b.logo ? `<div class="ico foto logo" aria-hidden="true" style="background-image:url(${RUTA(b.logo)})"></div>` : c.k && c.k !== "otros" ? `<div class="ico foto" aria-hidden="true" style="background-image:url(${R}assets/cats/ico/${c.k}.jpg)"></div>` : `<div class="ico" aria-hidden="true">${c.e}</div>`}
    <a class="nom" href="${R}negocio/${b.slug}/">${esc(b.nombre)} <span class="fl" aria-hidden="true">›</span></a>
    <div><div class="det">${esc(b.vende || c.n)}${b.dir ? " · " + esc(b.dir) : ""}</div><div class="sellos">${sellos}</div></div>
    <div class="acc">${acc}</div></article>`;
}

// ---------- lista ----------
let soloDom = (() => { try { return localStorage.getItem("qc-dom") === "1"; } catch { return false; } })();
// buscador tolerante (18-dic): sin acentos, sin letras dobles, z/c→s, v→b, sin h; cada palabra puede fallar 1-2 letras
const suave = s => sin(s).replace(/h/g, "").replace(/[zc](?=[eiy])/g, "s").replace(/z/g, "s").replace(/v/g, "b").replace(/(.)\1+/g, "$1");
let difuso = false;             // primero exacto; solo si nada coincide, tolerante a faltas
function cerca(a, b) {          // ¿a (lo que escribió) se parece a b (palabra del negocio)?
  if (b.startsWith(a) || (a.length > 4 && b.includes(a))) return true;
  if (!difuso) return false;
  const tope = a.length > 6 ? 2 : a.length > 3 ? 1 : 0;
  if (!tope || Math.abs(a.length - b.length) > tope + 2) return false;
  const B = b.slice(0, a.length + tope);
  let prev = Array.from({ length: B.length + 1 }, (_, k) => k);
  for (let x = 1; x <= a.length; x++) {
    const cur = [x];
    for (let y = 1; y <= B.length; y++) cur[y] = Math.min(prev[y] + 1, cur[y - 1] + 1, prev[y - 1] + (a[x - 1] === B[y - 1] ? 0 : 1));
    prev = cur;
  }
  return Math.min(...prev.slice(Math.max(1, a.length - tope))) <= tope;
}
const pajar = new WeakMap();
function coincideTexto(b, q) {
  if (!pajar.has(b)) { const c = CAT[b.cat] || {}; pajar.set(b, suave(`${b.nombre} ${c.n} ${b.vende} ${b.platos || ""} ${b.dir} ${b.col}`).split(/[^a-z0-9ñ]+/).filter(Boolean)); }
  const pal = pajar.get(b);
  return suave(q).split(/[^a-z0-9ñ]+/).filter(w => w.length > 1).every(w => pal.some(p => cerca(w, p)));
}
function coincide(b) {
  if (soloDom && b.domicilio !== true) return false;
  if (texto) return coincideTexto(b, texto);          // al buscar se busca en TODO, no dentro de la categoría elegida
  if (filtro === "domicilio" ? b.domicilio !== true : filtro !== "todos" && b.cat !== filtro) return false;
  return true;
}
function fijarDifuso() {
  difuso = false;
  if (texto && D && !D.negocios.some(coincide)) difuso = true;
}
function pintarLista() {
  const caja = $("#lista");
  if (!caja || !D) return;
  const todos = D.negocios.filter(coincide);
  let orden = todos.sort((a, b) => cerradoAhora(a) - cerradoAhora(b) || (b.destacado | 0) - (a.destacado | 0) || (a.estado === "reportado") - (b.estado === "reportado") || (b.domicilio ? 1 : 0) - (a.domicilio ? 1 : 0) || (!!b.tel) - (!!a.tel) || (b.confirmado | 0) - (a.confirmado | 0) || (b.puntaje || 3.5) - (a.puntaje || 3.5) || ((CAT[a.cat] || {}).grupo === "comer" ? 0 : 1) - ((CAT[b.cat] || {}).grupo === "comer" ? 0 : 1));
  const conTel = orden.filter(b => b.tel).length;
  const c = CAT[filtro];
  const total = orden.length;
  const tres = !texto && filtro === "todos" && !verTodos && total > 3;
  if (tres) orden = [...orden].sort((a, b) => cerradoAhora(a) - cerradoAhora(b) || (b.estado !== "reportado") - (a.estado !== "reportado") || (!!b.tel) - (!!a.tel) || suerte(a) - suerte(b)).slice(0, 3);
  $("#lista-h").textContent = texto ? `Resultados para «${$("#q").value.trim()}»` : c ? `${c.e} ${c.n}` : filtro === "domicilio" ? "🛵 A domicilio"
    : tres ? "⭐ Destacados de hoy" : "Todos los lugares";
  const resto = () => D.negocios.filter(b => !soloDom || b.domicilio === true).slice(0, 6).map(tarjeta).join("");
  $("#lista-n").textContent = tres ? `3 de ${total} lugares${soloDom ? " a domicilio" : ""} · cambian cada que entras`
    : `${total} ${total === 1 ? "lugar" : "lugares"}${soloDom ? " a domicilio" : ""} · ${conTel} con teléfono`;
  $(".ver-todos", caja)?.addEventListener("click", () => ponerDom(false));
  caja.innerHTML = orden.length
    ? orden.slice(0, cuantos).map(tarjeta).join("")
    : soloDom ? `<div class="vacio">🛵 Todavía estamos confirmando quién lleva a domicilio${c ? " en " + esc(c.n.toLowerCase()) : ""}.<br>
        ¿Tu negocio lleva? <a href="${R}agrega-tu-negocio/">Date de alta gratis</a> y sales aquí.<br>
        <button type="button" class="ver-todos">Ver todos los lugares</button></div>`
    : !D.negocios.length ? `<div class="vacio estreno">🆕 <b>El directorio acaba de abrir.</b><br>Lo vamos llenando con los negocios que la gente nos comparte.<br><a href="${R}agrega-tu-negocio/">¿Vendes comida o conoces un lugar? Agrégalo gratis</a></div>`
    : texto ? `<div class="vacio">No encontramos «${esc($("#q").value.trim())}» todavía. <a href="${R}agrega-tu-negocio/">¿Conoces un lugar? Agrégalo gratis</a><br><b>Mientras, mira estos:</b></div>${resto()}`
    : `<div class="vacio">Todavía no hay lugares aquí: el directorio acaba de abrir. <a href="${R}agrega-tu-negocio/">¿Conoces uno? Agrégalo gratis</a><br><b>Mientras, mira estos:</b></div>${resto()}`;
  const mas = $("#mas");
  if (mas) {
    mas.textContent = tres ? `Ver los ${total} lugares ↓` : "Ver más lugares";
    mas.hidden = tres ? false : orden.length <= cuantos;
  }
}

// ---------- categorías ----------
function marcar() {
  $$("[data-cat]").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.cat === filtro)));
  const t = $("#cat-sel-t"), c = CAT[filtro];
  if (t) { t.textContent = c ? `${c.e} ${c.n}` : "✨ Todas las categorías"; $("#cat-sel").classList.toggle("activo", !!c); }
}
// menú de categorías del mapa (antes una tira que no se podía recorrer en la compu)
function panelCats(abrir) {
  const p = $("#cat-panel"), b = $("#cat-sel"); if (!p) return;
  abrir = abrir ?? p.hidden;
  p.hidden = !abrir; b.setAttribute("aria-expanded", String(abrir));
  if (abrir) p.querySelector('[aria-pressed="true"]')?.scrollIntoView({ block: "nearest" });
}
$("#cat-sel")?.addEventListener("click", ev => { ev.stopPropagation(); panelCats(); });
document.addEventListener("click", ev => { if (!ev.target.closest("#cat-panel, #cat-sel")) panelCats(false); });
document.addEventListener("keydown", ev => { if (ev.key === "Escape") panelCats(false); });
let tBuscaMedir = null;
function ponerDom(v, { medirlo = true } = {}) {
  soloDom = v;
  try { localStorage.setItem("qc-dom", v ? "1" : "0"); } catch {}
  $$(".solo-dom").forEach(x => {
    const sw = x.closest(".dom-sw"); x.checked = v; sw.classList.toggle("on", v);
    if (v && medirlo) { sw.classList.remove("prende"); void sw.offsetWidth; sw.classList.add("prende"); navigator.vibrate?.(12); }
  });
  if (medirlo) medir("cat", { cat: v ? "+domicilio" : "-domicilio" });
  cuantos = 24; pintarLista();
  if (mapa) mapa.filtrar(filtro, { dom: v, volar: false });
  if (medirlo && D) aviso(v ? `🛵 ${D.negocios.filter(coincide).length} lugares a domicilio` : "Mostrando todos los lugares", "Ver ↓", () => $("#lista-sec")?.scrollIntoView({ behavior: "smooth" }));
}
$$(".solo-dom").forEach(x => x.addEventListener("change", () => ponerDom(x.checked)));
function elegir(k, { desplazar = true, historial = true } = {}) {
  filtro = filtro === k && k !== "todos" ? "todos" : k;
  medir("cat", { cat: filtro });
  cuantos = 24;
  marcar(); pintarLista();
  const ley = $("#mapa-ley");
  if (ley && D) {
    const c = CAT[filtro], sel = D.negocios.filter(b => filtro === "todos" || b.cat === filtro);
    ley.innerHTML = c ? `<b>${sel.length}</b> ${esc(c.n.toLowerCase())} en el mapa` : `<b>${D.negocios.length}</b> lugares para comprar comida`;
  }
  if (texto) { texto = ""; $$("input[type=search]").forEach(i => { i.value = ""; contadorBusca(i); }); pintarLista(); }
  if (mapa) mapa.filtrar(filtro);
  if (historial && QC.pagina === "inicio") {
    const c = CAT[filtro];
    history.replaceState({ k: filtro }, "", c ? `${R}${c.slug}/` : `${R}`);
    document.title = c ? `${c.n} en Juchipila · ¿Qué comemos?` : "¿Qué comemos? Juchipila · teléfonos para pedir comida";
  }
  if (desplazar) $("#lista-sec")?.scrollIntoView({ behavior: "smooth", block: "start" });
}
document.addEventListener("click", ev => {
  const b = ev.target.closest("[data-cat]");
  if (!b || QC.pagina === "negocio") return;
  if (b.tagName === "A" && (ev.metaKey || ev.ctrlKey)) return;
  ev.preventDefault();
  const enMapa = !!b.closest(".mapa-chips");
  elegir(b.dataset.cat, { desplazar: !enMapa });
  if (enMapa) panelCats(false);
});

// ---------- buscador ----------
let tBusca;
$$("input[type=search]").forEach(inp => inp.addEventListener("input", () => {
  $$("input[type=search]").forEach(o => { if (o !== inp) o.value = inp.value; });
  clearTimeout(tBusca);
  tBusca = setTimeout(() => {
    texto = sin(inp.value.trim()); fijarDifuso();
    // si lo que escribe es una categoría, se elige
    pintarLista();
    contadorBusca(inp);
    clearTimeout(tBuscaMedir);
    const q = inp.value.trim();
    if (q.length > 2) tBuscaMedir = setTimeout(() => medir("busca", { q, n: D ? D.negocios.filter(coincide).length : -1, cat: filtro }), 1500);
  }, 160);
}));
$$("form.busca").forEach(f => f.addEventListener("submit", ev => { ev.preventDefault(); $("#lista-sec")?.scrollIntoView({ behavior: "smooth" }); $$("input[type=search]").forEach(i => i.blur()); }));
// mientras escribe: «3 lugares ↓» pegado al buscador (los resultados quedan más abajo)
function contadorBusca(inp) {
  const f = inp.closest("form.busca"); if (!f || !D) return;
  let ch = $(".busca-n", f);
  if (!ch) { ch = document.createElement("button"); ch.type = "button"; ch.className = "busca-n"; f.append(ch);
    ch.onclick = () => { $("#lista-sec")?.scrollIntoView({ behavior: "smooth" }); inp.blur(); }; }
  const n = D.negocios.filter(coincide).length;
  ch.hidden = !inp.value.trim();
  ch.textContent = n ? `${n} ${n === 1 ? "lugar" : "lugares"} ↓` : "Ver sugerencias ↓";
}
$("#mas")?.addEventListener("click", () => {
  if (!verTodos && !texto && filtro === "todos") { verTodos = true; pintarLista(); return; }
  cuantos += 24; pintarLista();
});

// ---------- hoja del negocio (pin) ----------
window.__hoja = b => abrirHoja(b);
// el dedo (o la ruedita) sobre la tarjeta no desplaza la página de atrás: solo la tarjeta, si es más alta que la pantalla
(() => {
  const h = $("#hoja"); if (!h) return;
  let y0 = 0;
  h.addEventListener("touchstart", e => { y0 = e.touches[0].clientY; }, { passive: true });
  const atrapa = (e, dy) => {
    const c = e.target.closest && e.target.closest(".hoja .cont, .rep-caja textarea");
    if (!c || c.scrollHeight <= c.clientHeight + 1) { e.preventDefault(); return; }
    if ((dy < 0 && c.scrollTop <= 0) || (dy > 0 && c.scrollTop + c.clientHeight >= c.scrollHeight - 1)) e.preventDefault();
  };
  h.addEventListener("touchmove", e => { if (e.touches.length > 1) { e.preventDefault(); return; } const y = e.touches[0].clientY; atrapa(e, y0 - y); y0 = y; }, { passive: false });
  h.addEventListener("wheel", e => atrapa(e, e.deltaY), { passive: false });
})();
window.__abrirHoja = b => abrirHoja(b);   // para pruebas automáticas
function abrirHoja(b) {
  const h = $("#hoja");
  if (!h) return;
  const c = CAT[b.cat] || {}, fbk = `${R}assets/cats/${b.cat}.jpg`, foto = b.foto ? RUTA(b.foto) : fbk;
  h.querySelector(".cont").innerHTML = `<div class="portada" style="--c:${c.color || "#c8442a"}"><img class="ft" src="${foto}" alt="" onerror="this.onerror=null;this.src='${fbk}'">
    <div class="vel"></div><span class="cat-chip">${c.e || "🍽️"} ${esc(c.n || "")}</span>${b.foto ? "" : `<span class="ilus">Foto ilustrativa</span>`}
    ${b.logo ? `<span class="logo-h" style="background-image:url(${RUTA(b.logo)})" role="img" aria-label="Logo de ${esc(b.nombre)}"></span>` : ""}
    <a class="tit" href="${R}negocio/${b.slug}/">${esc(b.nombre)}</a></div>` + tarjeta(b).replace('class="tarj', 'class="tarj en-hoja') + `<div class="rep-mini"><button class="rep-bt" type="button">🚩 Reportar un problema</button>
    <div class="rep-caja"><div class="rep-ops">${[["cerrado", "Ya no existe / cerró"], ["telefono", "El teléfono no sirve"], ["ubicacion", "Está en otro lugar"],
      ["datos", "Datos equivocados"], ["otro", "Otro"]].map(([v, t]) => `<button type="button" data-m="${v}">${t}</button>`).join("")}</div>
    <textarea maxlength="300" placeholder="Cuéntanos (opcional)"></textarea>
    <div class="rep-pie"><button class="enviar" type="button">Enviar</button><button class="no" type="button">Cancelar</button><span class="msj" role="status"></span></div></div></div>`;
  repMini(h, b.slug);
  h.dataset.slug = b.slug; medir("hoja", { slug: b.slug, de: "mapa" });
  // 20-dic: la hoja sube cuando su foto ya está decodificada (antes subía mientras la foto cargaba y el mapa volaba: «se traba»);
  // si ya estaba abierta, solo cambia el contenido con un fundido corto
  const n = (abrirHoja.n = (abrirHoja.n || 0) + 1);
  if (h.classList.contains("abierta")) {
    h.classList.remove("cambia"); void h.offsetWidth; h.classList.add("cambia");
  } else {
    const img = h.querySelector("img.ft");
    const listo = img && img.decode ? Promise.race([img.decode().catch(() => {}), new Promise(z => setTimeout(z, 280))]) : Promise.resolve();
    listo.then(() => requestAnimationFrame(() => { if (n === abrirHoja.n && h.dataset.slug === b.slug) h.classList.add("abierta"); }));
  }
  conAtras("hoja", () => h.classList.remove("abierta", "cambia"));
}
// el botón Atrás del cel cierra la hoja abierta en vez de salir de la página
const atras = {};
function conAtras(k, cerrar) {
  if (atras[k]) return;
  atras[k] = cerrar; history.pushState({ qcHoja: k }, "");
}
function soltarAtras(k) { if (atras[k]) { delete atras[k]; if (history.state && history.state.qcHoja === k) history.back(); } }
addEventListener("popstate", () => { const ks = Object.keys(atras); if (!ks.length) return; const k = ks.pop(), f = atras[k]; delete atras[k]; f(); });
// aviso flotante con acción
function aviso(txt, accion, fn) {
  let a = $("#qc-aviso");
  if (!a) { a = document.createElement("div"); a.id = "qc-aviso"; a.setAttribute("role", "status"); document.body.append(a); }
  a.innerHTML = `<span>${esc(txt)}</span>${accion ? `<button type="button">${esc(accion)}</button>` : ""}`;
  if (accion) $("button", a).onclick = () => { a.classList.remove("ver"); fn && fn(); };
  a.classList.add("ver"); clearTimeout(a._t); a._t = setTimeout(() => a.classList.remove("ver"), 3800);
}
function repMini(h, slug) {
  const r = $(".rep-mini", h), msj = $(".msj", r); let motivo = "";
  const llave = `qc-reporte-${slug}`;
  $(".rep-bt", r).onclick = () => { r.classList.add("abierto"); if (localStorage.getItem(llave)) msj.textContent = "Ya habías reportado este lugar. ¡Gracias!"; };
  $(".no", r).onclick = () => r.classList.remove("abierto");
  $$(".rep-ops button", r).forEach(b => b.onclick = () => { motivo = b.dataset.m; $$(".rep-ops button", r).forEach(x => x.classList.toggle("sel", x === b)); msj.textContent = ""; });
  $(".enviar", r).onclick = async ev => {
    if (localStorage.getItem(llave)) { msj.textContent = "Ya habías reportado este lugar. ¡Gracias!"; return; }
    if (!motivo) { msj.textContent = "Elige qué pasa 👆"; return; }
    const texto = $("textarea", r).value.trim();
    const fd = new FormData(); fd.append("tipo", "reporte"); fd.append("slug", slug);
    fd.append("motivo", motivo === "ubicacion" ? "datos" : motivo);
    fd.append("texto", (motivo === "ubicacion" ? "[Está en otro lugar] " : "") + texto);
    ev.target.disabled = true; msj.textContent = "Enviando…";
    try {
      const j = await fetch(`${API}opinar.php`, { method: "POST", body: fd }).then(x => x.json());
      if (!j.ok) throw new Error(j.error);
      localStorage.setItem(llave, "1"); medir("reporte", { slug, de: "mapa", motivo });
      $(".rep-caja", r).innerHTML = `<p style="margin:4px 0">🚩 Gracias por avisar. Lo vamos a revisar.</p>`;
    } catch (e) { ev.target.disabled = false; msj.textContent = e.message && e.message !== "Failed to fetch" ? e.message : "No se pudo enviar ahorita."; }
  };
}
$("#hoja .cierra")?.addEventListener("click", () => { $("#hoja").classList.remove("abierta"); soltarAtras("hoja"); });

// ---------- mapa 3D (se carga al acercarse) ----------
function abrirMapa() {
  const caja = $("#mapa");
  if (!caja || cargandoMapa) return cargandoMapa;
  cargandoMapa = (async () => {
    try {
      const prueba = document.createElement("canvas");
      if (!(prueba.getContext("webgl2") || prueba.getContext("webgl"))) throw new Error("sin webgl");
      const [{ crearMapa }, valle] = await Promise.all([import("./mapa3d.js"), fetch(`${R}assets/valle.json`).then(r => r.json())]);
      await datos;
      const enfoque = QC.pagina === "negocio" ? D.negocios.find(b => b.slug === QC.slug) : null;
      caja.addEventListener("pointerdown", () => medir("mapa", { cat: filtro }), { once: true, passive: true });
      mapa = await crearMapa(caja, {
        valle, negocios: D.negocios, categorias: D.categorias, raiz: R, cerrado: cerradoAhora,
        alTocar: b => abrirHoja(b), inicio: enfoque || VUELTA?.cam ? "foco" : "intro",
      });
      if (soloDom && !enfoque) mapa.filtrar(filtro, { dom: true, volar: false });
      if (enfoque) { mapa.filtrar(enfoque.cat, { volar: false }); setTimeout(() => mapa.enfocar(enfoque, 600), 50); }
      else if (VUELTA?.cam) { mapa.filtrar(filtro, { volar: false }); mapa.fijar(VUELTA.cam); }
      else if (filtro !== "todos") setTimeout(() => mapa.filtrar(filtro), 2600);
      $("#mapa-cubre")?.classList.add("fuera");
      window.__mapa = mapa;
    } catch (e) {
      console.warn("mapa", e);
      const c = $("#mapa-cubre");
      if (c) c.innerHTML = "Tu teléfono no pudo abrir el mapa 3D, pero abajo está toda la lista. 👇";
    }
  })();
  return cargandoMapa;
}
const cajaMapa = $("#mapa");
if (cajaMapa) new IntersectionObserver((en, o) => { if (en[0].isIntersecting) { abrirMapa(); o.disconnect(); } }, { rootMargin: "400px" }).observe(cajaMapa);
$("#zoom-mas")?.addEventListener("click", () => mapa && mapa.zoom(0.7));
$("#zoom-menos")?.addEventListener("click", () => mapa && mapa.zoom(1.4));

// ---------- ruleta de videos ----------
function ruleta(destacados) {
  const caja = $("#ruleta");
  if (!caja) return;
  if (D && destacados.some(d => !cerradoAhora(D.negocios.find(x => x.slug === d.slug)))) destacados = destacados.filter(d => !cerradoAhora(D.negocios.find(x => x.slug === d.slug)));
  const tarjetas = destacados.map(d => {
    const b = D.negocios.find(x => x.slug === d.slug) || {};
    const media = d.video
      ? `<video src="${RUTA(d.video)}" ${d.poster ? `poster="${RUTA(d.poster)}"` : ""} muted loop playsinline preload="metadata"></video>`
      : `<img class="fondo" src="${RUTA(d.poster)}" alt="" loading="lazy">`;
    return `<a class="carta" href="${R}negocio/${d.slug}/">${media}<div class="velo"></div><span class="marca">Destacado</span>
      <div class="txt"><b>${esc(d.titulo || b.nombre)}</b><small>${esc(d.frase || (CAT[b.cat] || {}).n || "")}</small></div></a>`;
  });
  // mientras no haya destacados de pago, la ruleta invita a antojarse por categoría
  const antojos = [...D.categorias].filter(c => c.con_tel).sort((a, b) => b.con_tel - a.con_tel).slice(0, 8).map(c => {
    const otro = c.color;
    return `<a class="carta antojo" href="${R}${c.slug}/" data-cat="${c.k}" style="--c1:${otro};--c2:#3a1a0c">
      <div class="fondo"><span>${c.e}</span></div><img class="foto" src="${R}assets/cats/${c.k}.jpg" alt="" loading="lazy" onerror="this.remove()">
      <div class="velo"></div><span class="insignia">${c.e}</span>
      <div class="txt"><b>${c.grupo === "comer" ? "¿Antojo de" : "¿Necesitas"} ${esc(c.n.split(",")[0].split(" y ")[0].toLowerCase())}?</b><small>${c.con_tel} con teléfono para pedir</small><span class="ver-mas">Ver lugares →</span></div></a>`;
  });
  const tuyo = `<a class="carta tuyo" href="${R}anunciate/"><div class="mosaico">${["tacos", "pizzas", "alitas", "gorditas"].map(k => `<img src="${R}assets/cats/${k}.jpg" alt="" loading="lazy">`).join("")}</div>
    <div class="fondo">📣</div><div class="velo"></div>
    <div class="txt"><b>Tu negocio aquí</b><small>Te hacemos el video con tus fotos</small></div></a>`;
  caja.innerHTML = [...tarjetas, ...antojos.slice(0, Math.max(3, 8 - tarjetas.length)), tuyo].join("");
  const cartas = $$(".carta", caja), puntos = $("#ruleta-puntos");
  if (puntos) puntos.innerHTML = cartas.map(() => "<i></i>").join("");
  // video solo mientras se ve
  const vio = new IntersectionObserver(en => en.forEach(e => {
    const v = e.target.querySelector("video");
    if (v) e.isIntersecting && e.intersectionRatio > 0.6 ? v.play().catch(() => {}) : v.pause();
    if (e.isIntersecting && e.intersectionRatio > 0.6 && puntos) {
      const i = cartas.indexOf(e.target);
      $$("i", puntos).forEach((p, j) => p.classList.toggle("si", j === i));
    }
  }), { root: caja, threshold: [0, 0.6, 1] });
  cartas.forEach(c => vio.observe(c));
  // gira sola; se detiene si la tocan
  let quieta = false, idx = 0;
  ["pointerdown", "touchstart", "wheel"].forEach(t => caja.addEventListener(t, () => (quieta = true), { passive: true }));
  // en la compu: arrastrar con el mouse con física (inercia, resorte en las orillas y acomodo suave a la tarjeta)
  let arrM = null, vuelo = 0;
  const maxS = () => caja.scrollWidth - caja.clientWidth;
  const estirar = px => { caja.style.transform = px ? `translateX(${px}px)` : ""; };
  function acomodar(hacia = null) {                       // a la tarjeta más cercana (o a la que se pida), con resorte
    const x0 = caja.scrollLeft, ref = hacia ?? x0, objetivo = Math.min(maxS(), Math.max(0, cartas.reduce((m, c) => {
      const o = c.offsetLeft - caja.offsetLeft - 14; return Math.abs(o - ref) < Math.abs(m - ref) ? o : m; }, 0)));
    caja.style.scrollSnapType = "none";
    let x = x0, v = 0, t = performance.now();
    cancelAnimationFrame(vuelo);
    const paso = ahora => {
      const dt = Math.min(0.032, (ahora - t) / 1000); t = ahora;
      v += ((objetivo - x) * 170 - v * 24) * dt; x += v * dt;              // resorte amortiguado
      caja.scrollLeft = x;
      if (Math.abs(objetivo - x) > 0.5 || Math.abs(v) > 5) vuelo = requestAnimationFrame(paso);
      else { caja.scrollLeft = objetivo; caja.style.scrollSnapType = ""; }
    };
    vuelo = requestAnimationFrame(paso);
  }
  caja.addEventListener("pointerdown", ev => {
    if (ev.pointerType !== "mouse" || ev.button !== 0) return;
    cancelAnimationFrame(vuelo);
    arrM = { x: ev.clientX, s: caja.scrollLeft, movio: false, v: 0, t: performance.now(), ux: ev.clientX };
    caja.style.scrollSnapType = "none"; caja.style.scrollBehavior = "auto"; caja.style.cursor = "grabbing";
  });
  addEventListener("pointermove", ev => {
    if (!arrM) return;
    const dx = ev.clientX - arrM.x, ahora = performance.now();
    if (Math.abs(dx) > 5) arrM.movio = true;
    const dt = Math.max(8, ahora - arrM.t) / 1000;
    arrM.v = arrM.v * 0.6 + (-(ev.clientX - arrM.ux) / dt) * 0.4; arrM.t = ahora; arrM.ux = ev.clientX;
    let pos = arrM.s - dx, extra = 0;
    if (pos < 0) { extra = -pos; pos = 0; } else if (pos > maxS()) { extra = maxS() - pos; pos = maxS(); }
    caja.scrollLeft = pos;
    estirar(extra ? Math.sign(extra) * Math.pow(Math.abs(extra), 0.75) : 0);   // se estira, pero cada vez menos
  });
  addEventListener("pointerup", () => {
    if (!arrM) return;
    caja.style.cursor = "";
    if (arrM.movio) caja.addEventListener("click", e => { e.preventDefault(); e.stopPropagation(); }, { capture: true, once: true });
    // regreso del estirón con resorte
    const tr = parseFloat((caja.style.transform.match(/-?[\d.]+/) || [0])[0]);
    if (tr) { caja.style.transition = "transform .45s cubic-bezier(.2,1.4,.4,1)"; estirar(0); setTimeout(() => (caja.style.transition = ""), 460); }
    // inercia: sigue resbalando con fricción y al final se acomoda
    let v = performance.now() - arrM.t > 90 ? 0 : Math.max(-4000, Math.min(4000, arrM.v)), t = performance.now();
    arrM = null;
    const resbala = ahora => {
      const dt = Math.min(0.032, (ahora - t) / 1000); t = ahora;
      v *= Math.exp(-3.2 * dt);
      const antes = caja.scrollLeft; caja.scrollLeft += v * dt;
      if (Math.abs(v) > 60 && caja.scrollLeft !== antes) vuelo = requestAnimationFrame(resbala); else acomodar();
    };
    vuelo = requestAnimationFrame(resbala);
  });
  caja.addEventListener("dragstart", e => e.preventDefault());
  const flecha = (dir, txt) => {
    const b = document.createElement("button");
    b.type = "button"; b.className = `rul-flecha ${dir}`; b.setAttribute("aria-label", dir === "izq" ? "Anteriores" : "Siguientes"); b.textContent = txt;
    b.addEventListener("click", () => { quieta = true; acomodar(caja.scrollLeft + (dir === "izq" ? -1 : 1) * caja.clientWidth * 0.7); });
    caja.parentElement.style.position = "relative"; caja.parentElement.append(b);
  };
  flecha("izq", "‹"); flecha("der", "›");
  setInterval(() => {
    if (quieta || document.hidden) return;
    const r = caja.getBoundingClientRect();
    if (r.bottom < 0 || r.top > innerHeight) return;
    idx = (idx + 1) % cartas.length;
    caja.scrollTo({ left: cartas[idx].offsetLeft - caja.offsetLeft - 14 + 14, behavior: "smooth" });
  }, 3800);
}

// ---------- alta (sin cuenta) ----------
const form = $("#form-alta");
// achica la foto en el teléfono (lado mayor 1600 px, JPEG) para que suba rápido con datos
async function achicar(f, lado = 1600, q = 0.82) {
  try {
    const img = await createImageBitmap(f);
    const k = Math.min(1, lado / Math.max(img.width, img.height));
    const c = Object.assign(document.createElement("canvas"), { width: Math.round(img.width * k), height: Math.round(img.height * k) });
    c.getContext("2d").drawImage(img, 0, 0, c.width, c.height);
    return await new Promise(r => c.toBlob(r, "image/jpeg", q));
  } catch { return f; }
}
if (form) {
  const de = new URLSearchParams(location.search).get("de");
  const envio = $("#envio"), monto = $(".envio-monto", form || document);
  $$('input[name="domicilio"]', form).forEach(x => x.addEventListener("change", () => {
    const si = form.domicilio.value === "si";
    envio.hidden = !si; $$('input[name="envio"]', form).forEach(r => r.required = si);
  }));
  $$('input[name="envio"]', form).forEach(x => x.addEventListener("change", () => {
    monto.hidden = form.envio.value !== "costo"; $("input", monto).required = form.envio.value === "costo";
  }));
  const mf = $("#menu-f");
  let fotos = [];
  const productos = () => $$(".fila", form).map(f => [$("input[name='prod[]']", f).value.trim(), parseFloat($("input[name='precio[]']", f).value)])
    .filter(([n, p]) => n && p > 0);
  const contar = () => {
    if (!mf) return;
    const n = productos().length, chk = $(".chk input", mf);
    $(".chk", mf).hidden = !fotos.length;
    $(".cuenta-menu", mf).textContent = n >= 3 ? `✔ ${n} productos con precio` : fotos.length && chk.checked ? "✔ Foto del menú con precios"
      : `Llevas ${n} de 3 productos con precio`;
    $(".cuenta-menu", mf).classList.toggle("ok", n >= 3 || (fotos.length > 0 && chk.checked));
  };
  // «reclama tu negocio»: ?editar=<slug> llena el formulario con lo que ya tenemos; el dueño corrige y lo manda a revisión
  const editar = new URLSearchParams(location.search).get("editar");
  if (editar) (async () => {
    try {
      const [D, M] = await Promise.all([fetch(`${R}assets/negocios.json?editar=${Date.now()}`).then(r => r.json()), fetch(`${R}assets/menus/${encodeURIComponent(editar)}.json?t=${Date.now()}`).then(r => r.json()).catch(() => ({ menu: [] }))]);
      const b = D.negocios.find(x => x.slug === editar); if (!b) return;
      form.tipo.value = "editar";
      const caja = form.closest(".alta");
      if (caja) { $("h2", caja).innerHTML = `Edita <span>«${esc(b.nombre)}»</span>`;
        $(".sub", caja).textContent = "Corrige lo que haga falta: precios, productos, horario o envío. Lo mandas a revisión y lo revisamos en persona antes de publicarlo."; }
      const pon = (n, v) => { if (form[n] && v != null) form[n].value = v; };
      pon("nombre", b.nombre); pon("cat", b.cat); pon("vende", b.vende); pon("tel", b.tel); pon("dir", [b.dir, b.col].filter(Boolean).join(", ")); pon("horario", b.horario);
      if (b.domicilio != null) { const r = $(`input[name=domicilio][value=${b.domicilio ? "si" : "no"}]`, form); if (r) { r.checked = true; r.dispatchEvent(new Event("change")); } }
      if (b.envio != null) { const r = $(`input[name=envio][value=${b.envio === "gratis" ? "gratis" : "costo"}]`, form); if (r) { r.checked = true; r.dispatchEvent(new Event("change")); if (b.envio !== "gratis") pon("envio_costo", b.envio); } }
      const items = M.menu.flatMap(s => s.items).filter(i => i.p);
      if (mf && items.length) {
        const cont = $(".filas-menu", mf), molde = $(".fila", mf);
        cont.innerHTML = "";
        items.forEach(i => { const f = molde.cloneNode(true); $("input[name='prod[]']", f).value = i.n.slice(0, 60); $("input[name='precio[]']", f).value = i.p; cont.append(f); });
      }
      const quien = $("input[name=contacto]", form);
      if (quien) { quien.required = true; quien.placeholder = "Tu nombre (te marcamos para confirmar que eres el dueño)"; quien.closest("label").firstChild.textContent = "Tu nombre"; }
      $(".enviar", form).textContent = "Mandar cambios a revisión";
      contar(); medir("reclamar", { slug: editar });
    } catch {}
  })();
  if (mf) {
    $(".mas-prod", mf).addEventListener("click", () => {
      const f = $(".fila", mf).cloneNode(true); $$("input", f).forEach(i => { i.value = ""; i.placeholder = i.name === "prod[]" ? "Producto" : "0"; });
      $(".filas-menu", mf).append(f); $("input", f).focus();
    });
    mf.addEventListener("input", contar);
    $("input[type=file]", mf).addEventListener("change", async ev => {
      const nuevas = [...ev.target.files].filter(f => f.type.startsWith("image/"));
      ev.target.value = "";
      for (const f of nuevas) if (fotos.length < 3) fotos.push(await achicar(f));
      $(".miniaturas", mf).innerHTML = fotos.map((b, i) => `<figure><img src="${URL.createObjectURL(b)}" alt="Foto ${i + 1} del menú"><button type="button" data-i="${i}" aria-label="Quitar foto">✕</button></figure>`).join("");
      contar();
    });
    $(".miniaturas", mf).addEventListener("click", ev => {
      const i = ev.target.dataset.i; if (i === undefined) return;
      fotos.splice(+i, 1); ev.target.closest("figure").remove(); contar();
    });
    contar();
  }
  form.addEventListener("submit", async ev => {
    ev.preventDefault();
    const msj = $(".f-msj", form), bt = $(".enviar", form);
    const fd = new FormData(form);
    fd.delete("fotos");
    fotos.forEach((b, i) => fd.append("fotos[]", b, `menu${i + 1}.jpg`));
    if (de || editar) fd.append("de", de || editar);
    const tel = String(fd.get("tel") || "").replace(/\D/g, "");
    if (tel.length < 10) { msj.textContent = "El teléfono debe tener 10 dígitos."; form.tel.focus(); return; }
    if (mf && !(productos().length >= 3 || (fotos.length && fd.get("foto_precios")))) {
      msj.textContent = "Falta tu menú: pon al menos 3 productos con su precio, o sube la foto de tu menú con precios.";
      mf.scrollIntoView({ behavior: "smooth", block: "center" }); return;
    }
    bt.disabled = true; msj.textContent = fotos.length ? "Subiendo tu menú…" : "Enviando…";
    try {
      const r = await fetch(`${API}alta.php`, { method: "POST", body: fd });
      const j = await r.json();
      if (!j.ok) throw new Error(j.error || "error");
      medir("alta", { de: String(fd.get("tipo") || ""), cat: String(fd.get("cat") || ""), n: fotos.length });
      if (editar) { form.outerHTML = `<div class="gracias entra"><div class="e">✅</div><h3>¡Cambios enviados a revisión!</h3>
        <p>Los revisamos en persona y te marcamos para confirmar que eres el dueño. En cuanto quede, tu ficha se actualiza.</p></div>`; return; }
      form.outerHTML = `<div class="gracias entra"><div class="e">🎉</div><h3>¡Listo, ya lo recibimos!</h3>
        <p>Revisamos los datos y en cuanto quede, tu negocio aparece en el directorio. Si falta algo te marcamos.</p></div>`;
    } catch (e) {
      bt.disabled = false;
      msj.textContent = e.message && e.message !== "error" && e.message !== "Failed to fetch" ? e.message : "No se pudo enviar ahorita. Inténtalo otra vez en un momento.";
    }
  });
}

// ---------- opiniones EN VIVO (18-dic: se publican al momento; Edson revisa después con revisar.py ocultar) ----------
const estr = n => "★".repeat(n) + "☆".repeat(5 - n);
async function opinionesVivas(sec) {
  if (!sec) return;
  const ul = $(".resenas", sec), slug = sec.dataset.slug;
  let vivas = [];
  try { vivas = await fetch(`${API}opiniones.php?slug=${encodeURIComponent(slug)}`, { cache: "no-store" }).then(r => (r.ok ? r.json() : [])); } catch (e) { return; }
  const hay = new Set($$("li[data-id]", ul).map(li => li.dataset.id).filter(Boolean));
  const nuevas = vivas.filter(r => !hay.has(r.id));
  if (!nuevas.length) return;
  ul.insertAdjacentHTML("afterbegin", nuevas.map(r => `<li data-id="${esc(r.id)}" data-e="${r.estrellas}" class="entra"><b class="est" aria-label="${r.estrellas} de 5">${estr(r.estrellas)}</b>
    <span class="quien">${esc(r.nombre || "Vecino de Juchipila")} · ${esc(r.fecha)}</span>${r.texto ? `<p>${esc(r.texto)}</p>` : ""}${r.fotos.length ? `<div class="res-fotos">${r.fotos.map(f =>
      `<a href="${API}${esc(f)}" target="_blank" rel="noopener"><img src="${API}${esc(f)}" alt="Foto de un cliente" loading="lazy"></a>`).join("")}</div>` : ""}</li>`).join(""));
  const es = $$("li[data-e]", ul).map(li => +li.dataset.e).filter(n => n >= 1 && n <= 5);   // promedio con todas
  const prom = $(".prom", sec), m = (es.reduce((a, b) => a + b, 0) / es.length).toFixed(1).replace(/\.0$/, "");
  if (prom && es.length) prom.outerHTML = `<p class="prom"><b>${m}</b> <span class="est">${estr(Math.round(+m))}</span> <span>${es.length} ${es.length === 1 ? "opinión" : "opiniones"}</span></p>`;
}
opinionesVivas($("section.opin"));

// ---------- opiniones y reportes (sin cuenta; la reseña sale al momento, el reporte es privado) ----------
$$("form.f-op").forEach(f => {
  // fotos de la reseña: se achican en el teléfono (1280 px, ~150 KB) antes de subir
  f._fotos = [];
  const inp = $("input[type=file]", f), mini = $(".miniaturas", f);
  if (inp) {
    inp.addEventListener("change", async () => {
      for (const x of [...inp.files].filter(x => x.type.startsWith("image/"))) if (f._fotos.length < 3) f._fotos.push(await achicar(x, 1280, 0.78));
      inp.value = "";
      mini.innerHTML = f._fotos.map((b, i) => `<figure><img src="${URL.createObjectURL(b)}" alt="Foto ${i + 1}"><button type="button" data-i="${i}" aria-label="Quitar foto">✕</button></figure>`).join("");
    });
    mini.addEventListener("click", ev => {
      const i = ev.target.dataset.i; if (i === undefined) return;
      f._fotos.splice(+i, 1); ev.target.closest("figure").remove();
    });
  }
});
$$("form.f-op").forEach(f => f.addEventListener("submit", async ev => {
  ev.preventDefault();
  const msj = $(".f-msj", f), bt = $(".enviar", f), slug = f.closest("[data-slug]").dataset.slug;
  const llave = `qc-${f.dataset.tipo}-${slug}`;
  if (localStorage.getItem(llave)) { msj.textContent = "Ya habías enviado una desde este teléfono. ¡Gracias!"; return; }
  const fd = new FormData(f); fd.append("tipo", f.dataset.tipo); fd.append("slug", slug);
  fd.delete("fotos"); (f._fotos || []).forEach((b, i) => fd.append("fotos[]", b, `foto${i + 1}.jpg`));
  bt.disabled = true; msj.textContent = f._fotos && f._fotos.length ? "Subiendo tus fotos…" : "Enviando…";
  try {
    const j = await fetch(`${API}opinar.php`, { method: "POST", body: fd }).then(r => r.json());
    if (!j.ok) throw new Error(j.error);
    localStorage.setItem(llave, "1"); medir(f.dataset.tipo === "resena" ? "opinion" : "reporte", { slug, n: (f._fotos || []).length });
    f.outerHTML = `<div class="gracias entra" style="padding:14px"><div class="e" style="font-size:44px">${f.dataset.tipo === "resena" ? "⭐" : "🚩"}</div>
      <p>${f.dataset.tipo === "resena" ? "¡Gracias! Tu opinión ya está publicada 👇" : "Gracias por avisar. Lo vamos a revisar."}</p></div>`;
    if (f.dataset.tipo === "resena") opinionesVivas($("section.opin"));
  } catch (e) { bt.disabled = false; msj.textContent = e.message && e.message !== "Failed to fetch" ? e.message : "No se pudo enviar ahorita. Inténtalo en un momento."; }
}));

// ---------- arranque ----------
const datos = fetch(`${R}assets/negocios.json`).then(r => r.json()).then(async d => {
  D = d;
  CAT = Object.fromEntries(d.categorias.map(c => [c.k, c]));
  if (soloDom) ponerDom(true, { medirlo: false });
  if (VUELTA) {
    if (VUELTA.f && VUELTA.f !== filtro && (VUELTA.f === "todos" || CAT[VUELTA.f])) filtro = VUELTA.f;
    if (VUELTA.n > cuantos) cuantos = VUELTA.n;
  }
  if ($("#lista")) pintarLista();
  marcar();
  if (VUELTA) requestAnimationFrame(() => requestAnimationFrame(() => scrollTo({ top: VUELTA.y, behavior: "instant" })));
  if ($("#ruleta")) {
    const dest = await fetch(`${R}assets/destacados.json`).then(r => (r.ok ? r.json() : [])).catch(() => []);
    ruleta(dest);
  }
});
setTimeout(() => $(".telon")?.remove(), 1400);
// 20-dic: en la ficha, letrero de abierto / cerrado ahora; y cada minuto se repinta si alguien abrió o cerró
function letreroFicha() {
  if (QC.pagina !== "negocio" || !D) return;
  const b = D.negocios.find(x => x.slug === QC.slug), e = estadoHoras(b), cab = $(".ficha h1")?.parentElement;
  if (!cab) return;
  let s = $(".hora-ya", cab);
  if (!e) { s?.remove(); return; }
  if (!s) { s = document.createElement("span"); cab.append(s); }
  s.className = "hora-ya " + (e.abierto ? "abre" : "cerr");
  s.textContent = (e.abierto ? "● Abierto ahora · " : "🌙 Cerrado ahora · ") + e.txt;
}
datos.then(letreroFicha);
let firmaHoras = "";
setInterval(() => {
  if (!D) return;
  const f = D.negocios.map(b => (cerradoAhora(b) ? 1 : 0)).join("");
  if (f === firmaHoras) return;
  const primera = !firmaHoras; firmaHoras = f;
  if (primera) return;
  letreroFicha();
  if ($("#lista") && !$("#lista").contains(document.activeElement)) pintarLista();
  mapa?.horas?.();
}, 60000);
datos.then(() => { firmaHoras = D.negocios.map(b => (cerradoAhora(b) ? 1 : 0)).join(""); });


// ---------- ruleta «¿No sabes qué comer?» ----------
(async () => {
  const cv = $("#rueda"), bt = $("#girar"), res = $("#suerte-res");
  if (!cv || !bt) return;
  await datos;
  const quiero = ["gorditas", "tacos", "birria", "pizzas", "alitas", "mariscos", "cocinas", "jugos", "pan", "bar"];
  const segs = quiero.map(k => D.categorias.find(c => c.k === k)).filter(c => c && D.negocios.some(b => b.cat === c.k && b.tel));
  const colores = ["#c8442a", "#f2b632", "#2f8f5b", "#e07a3f", "#8e3b2e", "#4f9fc0", "#d65f7a", "#7a5cb0", "#b8862b", "#3f7f6a"];
  const ctx = cv.getContext("2d"), R = cv.width / 2, n = segs.length, paso = (Math.PI * 2) / n;
  let ang = 0, girando = false;
  function pintar() {
    ctx.clearRect(0, 0, cv.width, cv.height);
    ctx.save(); ctx.translate(R, R); ctx.rotate(ang);
    segs.forEach((c, i) => {
      ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, R - 8, i * paso, (i + 1) * paso); ctx.closePath();
      ctx.fillStyle = colores[i % colores.length]; ctx.fill();
      ctx.strokeStyle = "rgba(255,255,255,.85)"; ctx.lineWidth = 4; ctx.stroke();
      ctx.save(); ctx.rotate(i * paso + paso / 2); ctx.textAlign = "right"; ctx.textBaseline = "middle";
      ctx.font = "58px system-ui"; ctx.fillText(c.e, R - 34, 0);
      ctx.font = "800 26px Titulo, system-ui"; ctx.fillStyle = "#fff";
      ctx.fillText(({ cocinas: "Comida", pan: "Pan", bar: "Botana", jugos: "Jugos" })[c.k] || c.n.split(/[ ,]/)[0], R - 104, 2);
      ctx.restore();
    });
    ctx.restore();
    ctx.beginPath(); ctx.arc(R, R, R - 6, 0, Math.PI * 2); ctx.lineWidth = 10; ctx.strokeStyle = "#26170f"; ctx.stroke();
    for (let i = 0; i < n * 2; i++) {            // foquitos de feria
      const a = i / (n * 2) * Math.PI * 2; ctx.beginPath(); ctx.arc(R + Math.cos(a) * (R - 6), R + Math.sin(a) * (R - 6), 6, 0, Math.PI * 2);
      ctx.fillStyle = (i + Math.floor(ang * 3)) % 2 ? "#fff3c4" : "#f2b632"; ctx.fill();
    }
  }
  pintar();
  bt.addEventListener("click", () => {
    if (girando) return;
    girando = true; bt.disabled = true; res.classList.remove("ver");
    const elegido = Math.floor(Math.random() * n);
    // la flecha está arriba (−90°): el centro del segmento elegido debe quedar ahí
    const meta = -Math.PI / 2 - (elegido * paso + paso / 2) + (Math.random() - 0.5) * paso * 0.6;
    const de = ang, vueltas = 5 + Math.floor(Math.random() * 3);
    let a = meta; while (a < de + vueltas * Math.PI * 2) a += Math.PI * 2;
    const dur = 4300, t0 = performance.now(); let ultimoSeg = -1;
    const fx = k => 1 - Math.pow(1 - k, 4);
    (function paso2(ahora) {
      const k = Math.min(1, (ahora - t0) / dur);
      ang = de + (a - de) * fx(k); pintar();
      const seg = Math.floor(((-Math.PI / 2 - ang) % (Math.PI * 2) + Math.PI * 4) % (Math.PI * 2) / paso);
      if (seg !== ultimoSeg) { ultimoSeg = seg; navigator.vibrate?.(6); cv.parentElement.classList.remove("tic"); void cv.offsetWidth; cv.parentElement.classList.add("tic"); }
      if (k < 1) requestAnimationFrame(paso2);
      else {
        girando = false; bt.disabled = false; bt.textContent = "🎲 Otra vez";
        const c = segs[elegido], lista0 = D.negocios.filter(b => b.cat === c.k && b.tel && b.estado !== "reportado");
        const lista = lista0.filter(b => !cerradoAhora(b)).length ? lista0.filter(b => !cerradoAhora(b)) : lista0;   // 20-dic: no recomienda cerrados
        const b = lista[Math.floor(Math.random() * lista.length)];
        medir("cat", { cat: "suerte:" + c.k, slug: b?.slug });
        res.innerHTML = `<div class="suerte-dice">¡Hoy toca <b>${esc(c.e + " " + c.n.split(",")[0].toLowerCase())}</b>!</div>
          ${b ? tarjeta(b) : ""}
          <div class="suerte-acc"><a class="bt" href="${R}${c.slug}/">Ver todos los de ${esc(c.n.split(",")[0].toLowerCase())}</a>
          ${b && b.x != null ? `<button type="button" class="bt ver-mapa">📍 Verlo en el mapa</button>` : ""}</div>`;
        res.classList.add("ver");
        setTimeout(() => res.scrollIntoView({ behavior: "smooth", block: "center" }), 250);
        confeti(cv.parentElement);
        res.querySelector(".ver-mapa")?.addEventListener("click", () => {
          $("#mapa-sec")?.scrollIntoView({ behavior: "smooth", block: "center" });
          setTimeout(() => { if (mapa) { mapa.filtrar(b.cat, { volar: false }); mapa.enfocar(b, 500); } }, 600);
        });
      }
    })(t0);
  });
  function confeti(caja) {
    const em = ["🎉", "✨", "🌮", "🫓", "🍕", "🎊"];
    for (let i = 0; i < 18; i++) {
      const s2 = document.createElement("span"); s2.className = "confeti"; s2.textContent = em[i % em.length];
      s2.style.setProperty("--dx", (Math.random() - 0.5) * 420 + "px"); s2.style.setProperty("--dy", -(120 + Math.random() * 260) + "px");
      s2.style.setProperty("--r", (Math.random() - 0.5) * 720 + "deg"); s2.style.animationDelay = Math.random() * 0.15 + "s";
      caja.appendChild(s2); setTimeout(() => s2.remove(), 1700);
    }
  }
})();

// ---------- tour gastronómico en el mapa ----------
(() => {
  const bt = $("#tour-bt"), tj = $("#tour-tarj");
  if (!bt) return;
  const parar = () => { bt.classList.remove("on"); bt.textContent = "✈️ Tour gastronómico"; tj.classList.remove("ver"); };
  bt.addEventListener("click", ev => {
    ev.stopPropagation();
    if (!mapa) return;
    if (mapa.tour.activo()) { mapa.tour.parar(); return; }
    medir("mapa", { cat: "tour" });
    bt.classList.add("on"); bt.textContent = "⏹ Parar tour";
    mapa.tour.iniciar({
      filtro: b => (filtro === "todos" || b.cat === filtro) && (!soloDom || b.domicilio === true),
      alEmpezar: (b, modo) => {
        tj.innerHTML = `<div class="tour-va">${modo === "tierra" ? "🛵 Por la calle hacia…" : "✈️ Volando hacia…"}</div><div class="tour-nom">${esc(b.nombre)}</div>`;
        tj.classList.add("ver", "chico");
      },
      alLlegar: b => { tj.innerHTML = tarjeta(b); tj.classList.remove("chico"); tj.classList.add("ver"); },
      alTerminar: parar,
    });
  });
})();

// ---------- pedido armado → WhatsApp (ficha con menú con precios; sin pagos: el negocio cobra) ----------
(() => {
  const m = $("#menu[data-pedido]");
  if (!m) return;
  const N = m.dataset, clave = "qc-pedido-" + N.slug, $$li = $$("li[data-p]", m);
  if (!$$li.length) return;
  const pesos = n => "$" + n.toLocaleString("es-MX", { maximumFractionDigits: 2 });
  let carro = {};
  try { carro = JSON.parse(localStorage.getItem(clave) || "{}"); } catch (e) {}
  $$li.forEach((li, i) => {
    li.dataset.i = i;
    li.insertAdjacentHTML("beforeend", `<div class="cant" role="group" aria-label="Cantidad de ${esc(li.dataset.n)}">
      <button type="button" class="menos" aria-label="Quitar uno">−</button><output>0</output><button type="button" class="mas" aria-label="Agregar uno">+</button></div>`);
  });
  document.body.insertAdjacentHTML("beforeend", `
  <div class="pedido-barra" id="pedido-barra" hidden><button type="button" class="ver"><span class="carrito">🛒 <b class="n">0</b></span>
    <span class="tot">$0</span><span class="ir">Armar pedido →</span></button></div>
  <div class="hoja-pedido" id="hoja-pedido" role="dialog" aria-modal="true" aria-labelledby="hp-tit"><div class="caja">
    <button type="button" class="cierra" aria-label="Cerrar">✕</button>
    <h2 id="hp-tit">Tu pedido a ${esc(N.nombre)}</h2>
    <ul class="hp-lista"></ul>
    <div class="hp-modo" role="radiogroup" aria-label="Cómo lo quieres">
      <label><input type="radio" name="hp-modo" value="dom"><span>🛵 A domicilio</span></label>
      <label><input type="radio" name="hp-modo" value="rec"><span>🏃 Paso por él</span></label></div>
    <p class="hp-nodom" hidden>Este negocio no lleva a domicilio: el pedido es para recoger.</p>
    <label class="hp-campo hp-dir"><span>Tu dirección <small>(calle, número y una referencia)</small></span><textarea rows="2" maxlength="200" placeholder="Ej. Hidalgo 45, casa azul frente a la tienda"></textarea></label>
    <label class="hp-campo"><span>Tu nombre <small>(opcional)</small></span><input class="hp-nom" maxlength="60" autocomplete="given-name"></label>
    <label class="hp-campo"><span>Algo más <small>(opcional)</small></span><input class="hp-nota" maxlength="160" placeholder="Ej. sin cebolla, salsa aparte, pago con $500"></label>
    <div class="hp-total"></div>
    <a class="bt wa hp-enviar" target="_blank" rel="noopener">Mandar pedido por WhatsApp</a>
    <p class="hp-nota-legal">El pedido le llega al negocio por WhatsApp. Ellos te confirman precio, tiempo y forma de pago: tú le pagas a ellos.</p>
  </div></div>`);
  const barra = $("#pedido-barra"), hoja = $("#hoja-pedido");
  const recuerda = JSON.parse(localStorage.getItem("qc-pedido-yo") || "{}");
  $(".hp-dir textarea", hoja).value = recuerda.dir || "";
  $(".hp-nom", hoja).value = recuerda.nom || "";
  const puedeDom = N.dom !== "no";
  if (!puedeDom) { $(".hp-modo", hoja).hidden = true; $(".hp-nodom", hoja).hidden = false; }
  $(`input[value="${puedeDom ? "dom" : "rec"}"]`, hoja).checked = true;
  $(`input[value="${N.dom === "si" ? "dom" : "rec"}"]`, hoja).checked = true;   // sin confirmar el domicilio: «Paso por él»
  const envio = () => (N.envio === "gratis" ? 0 : N.envio && !/^desde/.test(N.envio) ? Number(N.envio) : null);
  const envDesde = /^desde/.test(N.envio || "") ? N.envio.replace("desde ", "desde $") : "";
  const modo = () => (puedeDom ? $('input[name="hp-modo"]:checked', hoja).value : "rec");
  function cuentas() {
    const items = $$li.map(li => ({ li, n: li.dataset.n, p: Number(li.dataset.p), c: carro[li.dataset.i] || 0 })).filter(x => x.c > 0);
    const sub = items.reduce((s, x) => s + x.p * x.c, 0), piezas = items.reduce((s, x) => s + x.c, 0);
    return { items, sub, piezas };
  }
  function pintar() {
    $$li.forEach(li => {
      const c = carro[li.dataset.i] || 0;
      $("output", li).textContent = c; li.classList.toggle("en-carro", c > 0);
    });
    const { items, sub, piezas } = cuentas();
    $$("details.menu-sec", m).forEach(dt => {   // en el encabezado de cada sección: cuántos llevas de ahí
      const n = $$("li[data-p]", dt).reduce((s, li) => s + (carro[li.dataset.i] || 0), 0), et = $(".ms-lleva", dt);
      if (et) { et.hidden = !n; et.textContent = `🛒 ${n}`; }
    });
    barra.hidden = !piezas;
    document.body.classList.toggle("con-pedido", piezas > 0);
    $(".n", barra).textContent = piezas; $(".tot", barra).textContent = pesos(sub);
    localStorage.setItem(clave, JSON.stringify(carro));
    // hoja
    $(".hp-lista", hoja).innerHTML = items.map(x => `<li><span>${esc(x.n)}</span><b>${pesos(x.p * x.c)}</b>
      <span class="hp-cant"><button type="button" data-i="${x.li.dataset.i}" data-d="-1" aria-label="Quitar uno">−</button><output>${x.c}</output><button type="button" data-i="${x.li.dataset.i}" data-d="1" class="mas" aria-label="Agregar uno">+</button></span></li>`).join("") || "<li><span>Tu pedido está vacío.</span></li>";
    const dom = modo() === "dom", e = envio();
    $(".hp-dir", hoja).hidden = !dom;
    const envTxt = !dom ? "" : e === 0 ? "Envío gratis" : e ? `Envío ${pesos(e)}` : envDesde ? `Envío: según mi colonia (${envDesde})` : "Envío: te lo confirman al pedir";
    const total = sub + (dom && e ? e : 0);
    $(".hp-total", hoja).innerHTML = `<div><span>Productos</span><b>${pesos(sub)}</b></div>` + (dom ? `<div><span>Envío</span><b>${e === 0 ? "Gratis" : e ? pesos(e) : envDesde ? envDesde.replace("desde", "Desde") + " (según tu colonia)" : "por confirmar"}</b></div>` : "")
      + `<div class="gran"><span>Total${dom && e == null ? " (sin envío)" : ""}</span><b>${pesos(total)}</b></div>`;
    $(".hp-enviar", hoja).href = "https://wa.me/52" + N.tel + "?text=" + encodeURIComponent(mensaje(items, sub, total, dom, envTxt));
  }
  function mensaje(items, sub, total, dom, envTxt) {
    const dir = $(".hp-dir textarea", hoja).value.trim(), nom = $(".hp-nom", hoja).value.trim(), nota = $(".hp-nota", hoja).value.trim();
    return [`¡Hola! Quiero hacer un pedido 🙌`, ``, ...items.map(x => `• ${x.c} × ${x.n} — ${pesos(x.p * x.c)}`), ``,
      `Productos: ${pesos(sub)}`, dom ? envTxt : null, `*Total: ${pesos(total)}*${dom && envio() == null ? " + envío" : ""}`, ``,
      dom ? `🛵 A domicilio: ${dir || "(te paso la dirección)"}` : `🏃 Paso a recogerlo`,
      nom ? `Nombre: ${nom}` : null, nota ? `Nota: ${nota}` : null, ``,
      `Lo armé en ¿Qué comemos? Juchipila (quecomemosjuchipila.com)`].filter(x => x !== null).join("\n");
  }
  function abrir(si) {
    hoja.classList.toggle("abierta", si); document.body.classList.toggle("sin-scroll", si);
    if (si) conAtras("pedido", () => abrir(false)); else soltarAtras("pedido");
    if (si) { pintar(); medir("pedido_ver", { slug: N.slug }); }
  }
  m.addEventListener("click", e => {
    const bt = e.target.closest(".cant button"); if (!bt) return;
    const i = bt.closest("li").dataset.i, c = (carro[i] || 0) + (bt.classList.contains("mas") ? 1 : -1);
    if (c > 0) carro[i] = Math.min(c, 99); else delete carro[i];
    if (bt.classList.contains("mas")) { bt.closest("li").classList.remove("brinca"); void bt.offsetWidth; bt.closest("li").classList.add("brinca"); navigator.vibrate?.(8); }
    pintar();
  });
  $(".ver", barra).onclick = () => abrir(true);
  $(".cierra", hoja).onclick = () => abrir(false);
  hoja.addEventListener("click", e => {
    if (e.target === hoja) return abrir(false);
    const q = e.target.closest(".hp-lista button");
    if (q) { const i = q.dataset.i; carro[i] = Math.min(99, (carro[i] || 0) + Number(q.dataset.d || -1)); if (carro[i] <= 0) delete carro[i]; pintar(); if (!cuentas().piezas) abrir(false); }
  });
  hoja.addEventListener("input", pintar);
  hoja.addEventListener("change", pintar);
  document.addEventListener("keydown", e => { if (e.key === "Escape" && hoja.classList.contains("abierta")) abrir(false); });
  $(".hp-enviar", hoja).addEventListener("click", e => {
    const { piezas, sub } = cuentas(), dom = modo() === "dom", dir = $(".hp-dir textarea", hoja);
    if (!piezas) { e.preventDefault(); return; }
    if (dom && !dir.value.trim()) { e.preventDefault(); dir.focus(); dir.closest("label").classList.add("falta"); return; }
    localStorage.setItem("qc-pedido-yo", JSON.stringify({ dir: dir.value.trim(), nom: $(".hp-nom", hoja).value.trim() }));
    medir("pedido", { slug: N.slug, piezas, total: Math.round(sub), modo: dom ? "dom" : "rec" });
    setTimeout(() => { carro = {}; pintar(); abrir(false); }, 600);
  });
  pintar();
})();

// 18-dic: toda la tarjeta abre la ficha (antes solo el nombre, y casi nadie lo descubría)
document.addEventListener("click", ev => {
  if (ev.defaultPrevented || ev.button) return;
  const t = ev.target.closest && ev.target.closest("article.tarj");
  if (!t || ev.target.closest("a,button,input,select,textarea,label")) return;
  const a = t.querySelector("a.nom");
  if (a) a.click();
});

// 18-dic: menú por secciones = acordeón + fila de atajos a cada sección
(() => {
  const secs = $$("#menu details.menu-sec");
  if (secs.length < 2) return;
  secs.forEach(d => d.addEventListener("toggle", () => {
    if (!d.open) return;
    secs.forEach(o => { if (o !== d && o.open) o.open = false; });
  }));
  const fila = document.createElement("nav");
  fila.className = "menu-atajos"; fila.setAttribute("aria-label", "Secciones del menú");
  fila.innerHTML = secs.map((d, i) => `<button type="button" data-i="${i}">${esc($(".ms-n", d).textContent.replace(/\s*\(.*\)$/, ""))}</button>`).join("");
  secs[0].before(fila);
  fila.addEventListener("click", e => {
    const b = e.target.closest("button"); if (!b) return;
    const d = secs[b.dataset.i]; d.open = true;
    $$("button", fila).forEach(x => x.classList.toggle("on", x === b));
    setTimeout(() => d.scrollIntoView({ behavior: "smooth", block: "start" }), 30);
  });
})();

// ---------- reels: deslizar hacia arriba, negocio por negocio, a pantalla completa (18-dic) ----------
// Primero los negocios con video (al azar entre ellos), luego los demás al azar; al acabarse, otra vuelta revuelta.
const catFoto = k => R + "assets/cats/" + k + ".jpg";
const MEDIA = f => (APP && !/^https?:/.test(f) ? new URL(f, APP.api.replace(/\/?$/, "/")).href : RUTA(f));
const revolver = a => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
let RL = null;
function reelsActivos() {
  const todos = (D?.negocios || []).filter(b => b.estado !== "reportado" && b.estado !== "baja" && (b.tel || b.video));   // 19-dic: La Frioteka (sin teléfono) también sale con su video
  const dom0 = RL?.dom ? todos.filter(b => b.domicilio === true) : todos;
  const dom = dom0.filter(b => !cerradoAhora(b)).length >= 2 ? dom0.filter(b => !cerradoAhora(b)) : dom0;   // 20-dic: Antojos no recomienda cerrados
  return dom.length ? dom : todos;
}
function vueltaReels(primera) {
  const xs = reelsActivos();
  if (!primera) return revolver(xs);
  return [...revolver(xs.filter(b => b.video)), ...revolver(xs.filter(b => !b.video))];
}
const menuCache = {};
function menuDe(slug) {
  return (menuCache[slug] ||= fetch(`${R}assets/menus/${slug}.json`).then(r => (r.ok ? r.json() : null)).catch(() => null));
}
function reelHTML(b, i) {
  const c = CAT[b.cat] || { e: "🍴", n: "Comida", color: "#7d6b5d" };
  const foto = b.foto ? RUTA(b.foto) : catFoto(b.cat);
  const fondo = b.video
    ? (b.video_poster ? `<div class="rl-difu" style="background-image:url('${MEDIA(b.video_poster)}')"></div>` : "") + `<video class="rl-vid" data-src="${MEDIA(b.video)}" data-foto="${foto}" data-fbk="${catFoto(b.cat)}" ${b.video_poster ? `poster="${MEDIA(b.video_poster)}"` : ""} muted loop playsinline preload="none"></video>`
    : `<div class="rl-difu rl-difu-ft"></div><div class="rl-ft" data-bg="${foto}" data-fbk="${catFoto(b.cat)}"><i class="rl-mfoto" hidden></i></div>`;
  const envio = b.domicilio === true ? (b.envio === "gratis" ? "🛵 Envío gratis" : typeof b.envio === "number" ? `🛵 Envío $${b.envio}` : String(b.envio || "").startsWith("desde") ? "🛵 Envío " + b.envio.replace("desde ", "desde $") : "🛵 A domicilio") : "🏃 Pasas por él";
  const wa = `https://wa.me/52${b.tel}?text=${encodeURIComponent("Hola, los encontré en ¿Qué comemos? Juchipila. ¿Me toman un pedido?")}`;
  const ico = (svg, txt, extra = "") => `<span class="rl-ic" ${extra}>${svg}</span><small>${txt}</small>`;
  return `<section class="reel${b.video ? " con-video" : ""}" data-slug="${b.slug}" data-i="${i}" style="--c:${c.color || "#c8442a"}">
    ${fondo}<div class="rl-velo"></div>
    ${b.video ? `<button class="rl-sonido" type="button" aria-label="Sonido">${botonSonido()}</button><div class="rl-barra"><i></i></div>` : ""}
    <div class="rl-info">
      <span class="rl-cat">${c.e} ${esc(c.n.split(",")[0])}</span>${b.video ? `<span class="rl-cat rl-v">▶ Video</span>` : ""}
      <h2>${esc(b.nombre)}</h2>
      <p class="rl-vende">${esc(b.vende || c.n)}</p>
      <div class="rl-platos" aria-label="Algunos platillos"></div>
      <div class="rl-sellos"><span class="${b.domicilio === true ? "si" : ""}">${envio}</span>${b.horario ? `<span>🕑 ${esc(b.horario)}</span>` : ""}${b.n_res ? `<span>★ ${b.calif} (${b.n_res})</span>` : ""}</div>
      ${b.dir ? `<p class="rl-dir">📍 ${esc(b.dir)}${b.col ? ", " + esc(b.col) : ""}</p>` : ""}
    </div>
    <nav class="rl-riel" aria-label="Acciones">
      ${b.tel ? `<a class="rl-a llama" href="tel:+52${b.tel}">${ico("📞", "Llamar")}</a>` : ""}
      ${b.tel ? `<a class="rl-a wa" href="${wa}" target="_blank" rel="noopener">${ico(`<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" d="M3.6 20.4l1.2-4.1A8.4 8.4 0 1 1 8 19.2z"/><path fill="currentColor" d="M9.1 7.6c.3-.4.8-.4 1 .1l.7 1.6c.1.3 0 .6-.2.8l-.5.5c.5 1.1 1.4 2 2.5 2.5l.5-.5c.2-.2.5-.3.8-.2l1.6.7c.5.2.5.7.1 1-.8.8-2 1-3 .6-2-.9-3.6-2.5-4.5-4.5-.5-1-.2-2.2.6-3z"/></svg>`, "WhatsApp")}</a>` : ""}
      <a class="rl-a menu" href="${R}negocio/${b.slug}/${b.menu ? "#menu" : ""}">${ico("📋", b.menu ? "Pedir" : "Ver")}</a>
      ${b.lat ? `<a class="rl-a llegar" href="https://www.google.com/maps/search/?api=1&query=${b.lat},${b.lng}" target="_blank" rel="noopener">${ico("📍", "Llegar")}</a>` : ""}
      <button class="rl-a comparte" type="button">${ico("↗", "Compartir")}</button>
    </nav>
  </section>`;
}
function finVueltaHTML() {
  return `<section class="reel rl-fin"><div class="rl-fin-in"><b>🍽️</b><h2>¿Tu negocio no sale aquí?</h2>
    <p>Date de alta gratis: nombre, teléfono, dirección y tu menú con precios.</p>
    <a class="rl-fin-bt" href="${R}agrega-tu-negocio/">+ Agregar mi negocio</a><p class="rl-fin-sig">Sigue deslizando para ver más ↑</p></div></section>`;
}
function armarReels() {
  const caja = document.createElement("div");
  caja.className = "reels"; caja.setAttribute("role", "dialog"); caja.setAttribute("aria-label", "Antojos: videos de los negocios");
  caja.innerHTML = `<div class="rl-tope"><button class="rl-cierra" type="button" aria-label="Cerrar">✕</button><b>🔥 <span>Antojos</span></b>
    <button class="rl-dom" type="button" aria-pressed="false">🛵 Solo a domicilio</button></div>
    <div class="rl-pista"></div><div class="rl-pista-desliza" aria-hidden="true"><i>↑</i>Desliza para ver más</div>
    <div class="rl-flechas"><button type="button" data-d="-1" aria-label="Anterior">▲</button><button type="button" data-d="1" aria-label="Siguiente">▼</button></div>`;
  document.body.append(caja);
  const pista = $(".rl-pista", caja);
  RL = { caja, pista, n: 0, dom: soloDom, sonido: SONIDO_INI(), vistos: new Set() };
  $(".rl-dom", caja).classList.toggle("on", RL.dom); $(".rl-dom", caja).setAttribute("aria-pressed", RL.dom);
  const obs = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting && e.intersectionRatio > 0.6) activarReel(e.target); }), { root: pista, threshold: [0.6] });
  RL.obs = obs;
  pista.addEventListener("scroll", () => {
    if (pista.scrollTop > 40) caja.classList.add("ya-deslizo");
    if (pista.scrollTop + pista.clientHeight * 3 > pista.scrollHeight) agregarVuelta(false);
  }, { passive: true });
  $(".rl-cierra", caja).addEventListener("click", () => { soltarAtras("reels"); cerrarReels(); });
  $(".rl-dom", caja).addEventListener("click", ev => {
    RL.dom = !RL.dom; ev.currentTarget.classList.toggle("on", RL.dom); ev.currentTarget.setAttribute("aria-pressed", RL.dom);
    medir("reels_dom", { on: RL.dom ? 1 : 0 });
    pista.querySelectorAll(".reel").forEach(s => { obs.unobserve(s); s.remove(); }); RL.n = 0; pista.scrollTop = 0; agregarVuelta(true);
  });
  $$(".rl-flechas button", caja).forEach(bt => bt.addEventListener("click", () => moverReel(+bt.dataset.d)));
  caja.addEventListener("click", ev => {
    const s = ev.target.closest(".reel"); if (!s) return;
    if (ev.target.closest(".rl-sonido")) {
      RL.sonido = RL.bloq ? true : !RL.sonido; RL.bloq = false;            // bloqueado por el navegador → este toque lo prende
      try { localStorage.setItem("qc-son", RL.sonido ? "1" : "0"); } catch {}
      ponerSonido(); quitarTip(); medir("reels_sonido", { on: RL.sonido ? 1 : 0 });
      const v = $("video", s); if (v && RL.sonido) v.play().catch(() => {});
      return;
    }
    if (ev.target.closest(".comparte")) { compartirReel(s.dataset.slug); return; }
    if (ev.target.closest(".rl-a")) { medir("reels_accion", { slug: s.dataset.slug, a: ev.target.closest(".rl-a").classList[1] }); return; }
    const v = $("video", s);                                        // tocar el video: pausa / sigue
    if (v && !ev.target.closest("a, button")) { v.paused ? v.play().catch(() => {}) : v.pause(); s.classList.toggle("pausa", v.paused); }
  });
  agregarVuelta(true);
}
function agregarVuelta(primera) {
  const xs = vueltaReels(primera);
  if (!xs.length) return;
  const ult = RL.pista.querySelector(".reel[data-slug]:last-of-type")?.dataset.slug;
  if (!primera && xs.length > 1 && xs[0].slug === ult) xs.push(xs.shift());     // nunca el mismo dos veces seguidas
  const html = xs.map(b => reelHTML(b, RL.n++)).join("") + finVueltaHTML();
  RL.pista.insertAdjacentHTML("beforeend", html);
  $$(".reel:not([data-obs])", RL.pista).forEach(s => { s.dataset.obs = 1; RL.obs.observe(s); });
}
// 20-dic: si el video no carga (sin internet o el servidor caído), el reel se queda con la foto del negocio en vez de
// trabarse en negro con «Toca para oír».
function videoFalla(s) {
  const v = $("video", s); if (!v || !s.isConnected) return;
  const ft = v.dataset.foto, fbk = v.dataset.fbk;
  $$(".rl-difu, .rl-sonido, .rl-barra, .rl-son-tip, .rl-v", s).forEach(x => x.remove()); v.remove();
  s.classList.remove("con-video", "pausa");
  s.insertAdjacentHTML("afterbegin", `<div class="rl-difu rl-difu-ft"></div><div class="rl-ft" data-bg="${ft}" data-fbk="${fbk}"><i class="rl-mfoto" hidden></i></div>`);
  delete s.dataset.listo; cargarMedios(s);
  medir("reels_video_falla", { slug: s.dataset.slug });
}
function cargarMedios(s) {
  if (!s || s.dataset.listo) return;
  s.dataset.listo = 1;
  const v = $("video", s); if (v && v.dataset.src) { v.onerror = () => videoFalla(s); v.src = v.dataset.src; v.preload = "auto"; }
  const f = $(".rl-ft", s);
  const dif = $(".rl-difu-ft", s);
  if (f) { const img = new Image(); img.onload = () => { f.style.backgroundImage = `url("${img.src}")`; f.classList.add("ok"); if (dif) dif.style.backgroundImage = `url("${img.src}")`; };
           img.onerror = () => { if (img.src !== new URL(f.dataset.fbk, location.href).href) img.src = f.dataset.fbk; }; img.src = f.dataset.bg; }
  const caja = $(".rl-platos", s);
  if (caja && s.dataset.slug) menuDe(s.dataset.slug).then(m => {
    const conVideo = s.classList.contains("con-video");
    const items = (m?.menu || []).flatMap(x => x.items || []).filter(i => i.p).slice(0, conVideo ? 3 : 5);
    if (conVideo || !items.length) { caja.innerHTML = items.map((i, k) => `<span style="--k:${k}">${esc(i.n)} <b>$${i.p}</b></span>`).join(""); }
    else {                                                     // sin video: carta de papel con 5 platillos (19-dic)
      const total = (m.menu || []).reduce((n, x) => n + (x.items || []).length, 0);
      caja.classList.add("carta-rl");
      caja.innerHTML = `<div class="cr-t">📋 Menú</div>` + items.map((i, k) => `<div class="cr-i" style="--k:${k}"><span>${esc(i.n)}</span><i></i><b>$${i.p}</b></div>`).join("")
        + (total > items.length ? `<div class="cr-mas">+${total - items.length} más en su menú →</div>` : "");
    }
    const mf = $(".rl-mfoto", s), fm = (m?.fotos || [])[0];
    if (mf && fm) { mf.style.backgroundImage = `url("${RUTA(fm)}")`; mf.hidden = false; }
  });
}
// 20-dic (Edson): Antojos con SONIDO de entrada (se recuerda si alguien lo apaga) + aviso animado del botón las primeras veces.
// Si el navegador no deja sonar sin tocar, el video sigue en silencio y el botón late con «Toca para oír».
const SONIDO_INI = () => { try { return localStorage.getItem("qc-son") !== "0"; } catch { return true; } };
function botonSonido() {
  const on = RL ? RL.sonido && !RL.bloq : SONIDO_INI();
  return on ? `<span class="ic">🔊</span><span class="eq" aria-hidden="true"><i></i><i></i><i></i></span>` : `<span class="ic">🔇</span><span class="tx">Toca para oír</span>`;
}
function ponerSonido() {
  const on = RL.sonido && !RL.bloq;
  $$(".reel video", RL.caja).forEach(v => { v.muted = !on; });
  $$(".rl-sonido", RL.caja).forEach(b => { b.innerHTML = botonSonido(); b.classList.toggle("on", on); b.classList.toggle("bloq", !!RL.bloq);
    b.setAttribute("aria-label", on ? "Silenciar" : "Activar sonido"); });
}
function quitarTip() { $$(".rl-son-tip", RL?.caja).forEach(t => { t.classList.add("fuera"); setTimeout(() => t.remove(), 400); }); }
function tipSonido(s) {
  let n = 0; try { n = +(localStorage.getItem("qc-son-tip") || 0); } catch {}
  if ((n >= 3 && !(RL.bloq && !RL.tipBloq)) || $(".rl-son-tip", RL.caja)) return;
  if (RL.bloq) RL.tipBloq = true;                                  // bloqueado: avisa una vez por visita
  const bt = $(".rl-sonido", s); if (!bt) return;
  try { localStorage.setItem("qc-son-tip", n + 1); } catch {}
  const t = document.createElement("div");
  t.className = "rl-son-tip"; t.setAttribute("role", "status");
  t.innerHTML = RL.bloq ? `<b>🔇 Está en silencio</b><span>Toca aquí para oírlo</span>` : RL.sonido ? `<b>🔊 Con sonido</b><span>Toca aquí si quieres silenciarlo</span>` : `<b>🔇 Sin sonido</b><span>Toca aquí para oírlo</span>`;
  s.append(t);
  bt.classList.add("llama");
  setTimeout(() => { bt.classList.remove("llama"); quitarTip(); }, 4800);
}
function activarReel(s) {
  if (RL.actual === s) return;
  RL.actual = s;
  $$(".reel.activo", RL.pista).forEach(x => { x.classList.remove("activo", "pausa"); const v = $("video", x); if (v) v.pause(); });
  s.classList.add("activo");
  cargarMedios(s); cargarMedios(s.nextElementSibling); cargarMedios(s.nextElementSibling?.nextElementSibling);
  const v = $("video", s);
  if (v) {
    v.muted = !(RL.sonido && !RL.bloq); v.currentTime = 0;
    v.play().then(() => { if (!v.muted) ponerSonido(); })
      .catch(e => { if (v.error || !v.isConnected || e?.name === "NotSupportedError") return;   // sin video: videoFalla pone la foto
        v.muted = true; if (RL.sonido) { RL.bloq = true; ponerSonido(); } v.play().catch(() => {}); })
      .finally(() => setTimeout(() => RL.actual === s && tipSonido(s), 700));
    const barra = $(".rl-barra i", s);
    v.ontimeupdate = () => { if (v.duration) barra.style.transform = `scaleX(${v.currentTime / v.duration})`; };
  }
  if (s.dataset.slug) { const i = +s.dataset.i; medir("reels_ver", { slug: s.dataset.slug, i, video: v ? 1 : 0 }); RL.vistos.add(s.dataset.slug); }
}
function moverReel(d) {
  const ss = $$(".reel", RL.pista), i = Math.max(0, ss.indexOf(RL.actual));
  const dest = ss[Math.min(ss.length - 1, Math.max(0, i + d))];
  if (dest) RL.pista.scrollTo({ top: dest.offsetTop, behavior: "smooth" });
}
async function compartirReel(slug) {
  const b = D.negocios.find(x => x.slug === slug); if (!b) return;
  const url = (APP ? APP.api.replace(/\/?$/, "/") : new URL(R, location.href).href) + `negocio/${slug}/`;
  medir("reels_accion", { slug, a: "comparte" });
  try { if (navigator.share) { await navigator.share({ title: b.nombre, text: `${b.nombre} en ¿Qué comemos? Juchipila`, url }); return; } } catch { return; }
  try { await navigator.clipboard.writeText(url); aviso("Liga copiada: pégala en WhatsApp o Face"); } catch { aviso(url); }
}
function teclasReels(ev) {
  if (!RL?.caja.classList.contains("abierto")) return;
  if (["ArrowDown", "PageDown", "j", " "].includes(ev.key)) { ev.preventDefault(); moverReel(1); }
  else if (["ArrowUp", "PageUp", "k"].includes(ev.key)) { ev.preventDefault(); moverReel(-1); }
  else if (ev.key === "Escape") { soltarAtras("reels"); cerrarReels(); }
}
async function abrirReels(de = "") {
  await datos;
  if (!reelsActivos().length) { aviso("Todavía no hay negocios: ¡agrega el tuyo!"); return; }
  if (!RL) armarReels();
  RL.caja.classList.add("abierto"); document.documentElement.classList.add("con-reels");
  medir("reels_abre", { de });
  conAtras("reels", cerrarReels);
  addEventListener("keydown", teclasReels);
  const s = RL.actual || $(".reel", RL.pista);
  if (s) { RL.actual = null; activarReel(s); }
}
function cerrarReels() {
  if (!RL) return;
  RL.caja.classList.remove("abierto"); document.documentElement.classList.remove("con-reels");
  $$(".reel video", RL.caja).forEach(v => v.pause());
  removeEventListener("keydown", teclasReels);
  medir("reels_cierra", { vistos: RL.vistos.size });
}
document.addEventListener("click", ev => {
  const b = ev.target.closest("[data-reels]");
  if (b) { ev.preventDefault(); abrirReels(b.dataset.reels || "boton"); }
});
if (/[?&](reels|antojos)\b/.test(location.search) || location.hash === "#reels" || location.hash === "#antojos") abrirReels("liga");

// 20-dic: los saltos dentro de la misma página («Ver menú y pedir» en la ficha, «Ver los N lugares») bajan suave
// SIN agregar un paso al historial (antes el atrás de Android primero te subía y había que darle dos veces para salir).
document.addEventListener("click", ev => {
  if (ev.defaultPrevented || ev.button) return;
  const a = ev.target.closest && ev.target.closest('a[href^="#"]');
  const id = a && decodeURIComponent(a.getAttribute("href").slice(1));
  const el = id && document.getElementById(id);
  if (!el) return;
  ev.preventDefault();
  // scrollIntoView no mueve la página aquí (un contenedor con overflow la atrapa): se calcula a mano con su scroll-margin
  const y = el.getBoundingClientRect().top + scrollY - (parseFloat(getComputedStyle(el).scrollMarginTop) || 0);
  scrollTo({ top: Math.max(0, y), behavior: "smooth" });
});
// 20-dic: al llegar con «#menu» (desde «Ver menú y pedir» de la lista o de Antojos) la página abre ya en el menú
if (location.hash.length > 1) {
  const el = document.getElementById(decodeURIComponent(location.hash.slice(1)));
  if (el) setTimeout(() => { if (scrollY < 40) scrollTo({ top: Math.max(0, el.getBoundingClientRect().top + scrollY - (parseFloat(getComputedStyle(el).scrollMarginTop) || 0)), behavior: "instant" }); }, 60);
}
