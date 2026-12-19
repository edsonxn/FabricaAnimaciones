/* «⚡ Máquina» del panel clásico (3-dic-2026, pedido del usuario): en qué trabajan la CPU y la GPU, qué espera turno,
   cuándo termina cada cosa y cuánto tarda cada proceso. Datos: /api/v2/maquina (nucleo/maquina.py, se recarga solo).
   Dibuja (1) la franja de arriba, en todas las pestañas (#maq-mini) y (2) la pestaña completa (#vista-maq).
   panel.html llama a MAQ.mostrar(true|false) al cambiar de pestaña. Editar este archivo NO exige reiniciar el panel.
   Sola en el celular (3-dic-2026): panel_maquina.html → /v2/maquina (puerta /maquina; dominio clicknbusiness.com.mx/maquina/).
   Por el túnel pregunta cada 5 s (no 2), el historial cada 90 s y nada con la pantalla apagada (cupo de ngrok). */
(() => {
"use strict";
if (document.documentElement.classList.contains("embebido")) return;
const $ = id => document.getElementById(id);
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"}[c]));
const RM = matchMedia("(prefers-reduced-motion: reduce)").matches;
const REMOTO = !/^(127\.0\.0\.1|localhost|\[::1\])$/.test(location.hostname);   // por la puerta y el túnel: preguntar menos
const TACTIL = matchMedia("(hover: none)").matches;
const COL = {render: "#5b9dff", montaje: "#9d7bff", final: "#2fc78a", seleccion: "#ff6fae", voz: "#ff8a4c", idioma: "#3fc6e0",
  transcribir: "#30b8b0", ocr: "#e07bd0",tiempo: "#c9a93a", mezcla: "#e0a53a", verificar: "#6cc75a", miniatura: "#c77dff", comprimir: "#8299b3",
  ia: "#ff4f7e", ffmpeg: "#7b88d8", render3d: "#22c49a", reescalar: "#b083ff", descarga: "#3fa9ff", consulta: "#6fc3ff", subida: "#ff5f5f", otro: "#8e94bd", claude: "#d97757"};
const col = t => COL[t] || COL.otro;
const REC = {gpu: "GPU", cpu: "CPU", red: "Red", claude: "Claude"};
const M = {d: null, serie: [], ultT: 0, hist: null, uso: [], histT: 0, vis: false, off: 0, val: {cpu: 0, gpu: 0, ram: 0, vram: 0},
  obj: {cpu: 0, gpu: 0, ram: 0, vram: 0, tok: 0}, fase: {}, span: (() => { try { return +(localStorage.getItem("mqSpan") || 3) || 3; } catch (e) { return 3; } })(), tk: 0, tkT: 0, pedido: 0,
  vuelo: false, recientes: "", osc: false, ganttT: 0, tips: new Map(), rot: new Map()};
const ahora = () => (Date.now() + M.off) / 1000;
const hhmm = t => t ? new Date(t * 1000).toLocaleTimeString("es-MX", {hour: "2-digit", minute: "2-digit", hour12: false}) : "—";
function reloj(s) {                                    // 4:05 · 1 h 12 min
  if (s == null || !isFinite(s)) return "—";
  s = Math.max(0, Math.round(s));
  if (s < 60) return s + " s";
  const m = Math.floor(s / 60);
  if (m < 60) return m + ":" + String(s % 60).padStart(2, "0");
  return Math.floor(m / 60) + " h " + String(m % 60).padStart(2, "0") + " min";
}
function corto(s) {                                    // 45 s · 12 min · 2 h 05
  s = Math.max(0, Math.round(s || 0));
  if (s < 60) return s + " s";
  const m = Math.round(s / 60);
  return m < 60 ? m + " min" : Math.floor(m / 60) + " h " + String(m % 60).padStart(2, "0");
}
const enCuanto = t => { const s = t - ahora(); return s <= 20 ? "ya" : "en " + corto(s); };
function tono(v, a = 1) {                             // verde (libre) → ámbar → rojo (al tope)
  v = Math.max(0, Math.min(100, v || 0));
  return `hsl(${Math.round(150 - 1.48 * v)} 80% ${M.osc ? 60 : 44}% / ${a})`;
}
const gb = mb => mb >= 1024 ? (mb / 1024).toFixed(1) + " GB" : Math.round(mb) + " MB";

// ================================================================ estilos (solo de esta pestaña y la franja)
const css = document.createElement("style");
css.textContent = `
#maq-mini{position:relative;display:flex;align-items:center;gap:14px;background:var(--panel);border:1px solid var(--line);border-radius:16px;
  padding:7px 16px 9px 10px;margin:-4px 0 14px;box-shadow:var(--shadow);cursor:pointer;overflow:hidden;min-height:54px;transition:border-color .3s}
#maq-mini:hover{border-color:var(--run)}
#maq-mini .mm-g{position:relative;width:42px;height:42px;flex:none}
#maq-mini .mm-g svg{width:42px;height:42px;display:block}
#maq-mini .mm-g b{position:absolute;inset:0;display:grid;place-items:center;font-size:12.5px;font-weight:700;font-variant-numeric:tabular-nums;padding-bottom:7px}
#maq-mini .mm-g span{position:absolute;left:0;right:0;bottom:6px;text-align:center;font-size:8.5px;letter-spacing:.6px;color:var(--mut);font-weight:700}
#maq-mini .mm-ahora{flex:1;min-width:0;display:flex;align-items:center;gap:10px}
#maq-mini .mm-lbl{flex:none;font-size:11px;text-transform:uppercase;letter-spacing:.8px;color:var(--mut);font-weight:700}
#maq-mini .mm-tk{min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:14px}
#maq-mini .mm-tk.va{animation:mmEntra .55s cubic-bezier(.2,.8,.2,1)}
@keyframes mmEntra{from{opacity:0;transform:translateY(9px)}to{opacity:1;transform:none}}
#maq-mini .mm-tk .mut{color:var(--mut)}
#maq-mini .mm-cola{flex:none;font-size:13px;color:var(--mut);display:flex;align-items:center;gap:6px}
#maq-mini .mm-cola b{display:inline-grid;place-items:center;min-width:24px;height:24px;padding:0 7px;border-radius:99px;background:var(--panel2);color:var(--txt);font-variant-numeric:tabular-nums}
#maq-mini .mm-cola b.hay{background:var(--warn);color:#fff;animation:mmLat 2.4s ease-in-out infinite}
@keyframes mmLat{50%{transform:scale(1.12)}}
#maq-mini .mm-prog{position:absolute;left:0;bottom:0;height:3px;width:0;background:linear-gradient(90deg,var(--run),var(--ok));transition:width 1.2s linear;border-radius:0 3px 3px 0}
#maq-mini .mm-prog::after{content:"";position:absolute;right:-2px;top:-2px;width:7px;height:7px;border-radius:50%;background:var(--ok);box-shadow:0 0 10px var(--ok)}
#maq-mini .mm-ver{flex:none;font-size:12px;color:var(--run);font-weight:600}
#maq-mini .mm-cl{flex:none;display:flex;align-items:center;gap:6px;font-size:13px;color:var(--mut);padding:4px 10px 4px 6px;border-radius:99px;
  border:1px solid color-mix(in srgb,#d97757 40%,var(--line));background:color-mix(in srgb,#d97757 8%,transparent);transition:background .2s}
#maq-mini .mm-cl:hover{background:color-mix(in srgb,#d97757 20%,transparent)}
#maq-mini .mm-cl b{display:inline-grid;place-items:center;min-width:22px;height:22px;padding:0 6px;border-radius:99px;background:#d97757;color:#fff;font-variant-numeric:tabular-nums}
#maq-mini .mm-cl.trab .mm-clb{animation:mqBot 1.6s ease-in-out infinite;display:inline-block}
#maq-mini .mm-cl.preg{border-color:#e0a23c}#maq-mini .mm-cl.preg b{background:#e0a23c;animation:mmLat 2.4s ease-in-out infinite}
@media (max-width:640px){#maq-mini .mm-cl .mm-clt{display:none}}
.r-bg{fill:none;stroke:var(--panel2);stroke-width:11}
.r-fg{fill:none;stroke-width:11;stroke-linecap:round;transform:rotate(-90deg);transform-origin:60px 60px}
.r-com{fill:none;stroke-width:11;stroke-linecap:round;transform:rotate(-90deg);transform-origin:60px 60px;stroke:#fff;opacity:.55;mix-blend-mode:overlay}
#vista-maq{--mq-gap:14px}
.mq h3{margin:0 0 10px;font-size:13px;text-transform:uppercase;letter-spacing:.9px;color:var(--mut);display:flex;align-items:center;gap:8px}
.mq h3 .n{display:inline-grid;place-items:center;min-width:22px;height:22px;padding:0 6px;border-radius:99px;background:var(--panel2);color:var(--txt);font-size:12px;letter-spacing:0}
.mq .caja{background:var(--panel);border:1px solid var(--line);border-radius:18px;padding:14px 16px;box-shadow:var(--shadow);min-width:0}
.mq-titular{font-size:17px;line-height:1.5;margin:0 0 var(--mq-gap);padding:12px 18px;border-radius:16px;
  background:linear-gradient(110deg,color-mix(in srgb,var(--run) 14%,var(--panel)),var(--panel) 60%);border:1px solid var(--line)}
.mq-titular b{font-weight:650}
.mq-top{display:flex;gap:10px;align-items:stretch;margin:0 0 var(--mq-gap)}.mq-top .mq-titular{flex:1;margin:0;min-width:0}
.mq-son{display:flex;flex-direction:column;gap:6px;justify-content:center}
.mq-son button{font:inherit;font-size:12.5px;padding:6px 12px;border-radius:12px;border:1px solid var(--line);background:var(--panel);color:var(--txt);cursor:pointer;white-space:nowrap}
.mq-son button.on{border-color:color-mix(in srgb,var(--ok) 60%,var(--line));background:color-mix(in srgb,var(--ok) 14%,var(--panel))}
@media (max-width:640px){.mq-top{flex-direction:column}.mq-son{flex-direction:row}}
.mq-titular .em{display:inline-block;animation:mqFlota 3s ease-in-out infinite}
@keyframes mqFlota{50%{transform:translateY(-3px)}}
.mq-hero{display:grid;grid-template-columns:repeat(4,minmax(0,1fr)) minmax(0,1.45fr) minmax(240px,1.25fr);gap:var(--mq-gap);margin-bottom:var(--mq-gap)}
@media (max-width:1050px){.mq-hero{grid-template-columns:repeat(2,minmax(0,1fr))}.mq-hero .mq-lado,.mq-hero .mq-tkc{grid-column:1/-1}}
.mq-tkc{border-color:color-mix(in srgb,#d97757 40%,var(--line))}.mq-tkc .v i{color:#d97757}
.mq-tkc .s b{color:var(--txt);font-variant-numeric:tabular-nums}
.mq-tkc .sem{display:flex;align-items:center;gap:6px;width:100%;font-size:11.5px;color:var(--mut);margin-top:4px}
.mq-tkc .sem u{flex:1;height:6px;border-radius:4px;background:var(--line);overflow:hidden;text-decoration:none}.mq-tkc .sem u i{display:block;height:100%;border-radius:4px}
.mq-tkc .sem b{color:var(--txt);font-variant-numeric:tabular-nums}.mq-tkc .est{font-size:10.5px;color:var(--mut);text-align:center;margin-top:3px;line-height:1.3}
.mq-g{position:relative;display:flex;flex-direction:column;align-items:center;padding:14px 12px 10px}
.mq-g .anillo{position:relative;width:118px;height:118px}
.mq-g svg{width:118px;height:118px;display:block;filter:drop-shadow(0 0 0 transparent);transition:filter .6s}
.mq-g.caliente svg{filter:drop-shadow(0 0 9px var(--glow))}
.mq-g .v{position:absolute;inset:0;display:grid;place-items:center;text-align:center}
.mq-g .v b{font-size:30px;font-weight:750;font-variant-numeric:tabular-nums;line-height:1}
.mq-g .v b small{font-size:14px;font-weight:600;color:var(--mut);margin-left:1px}
.mq-g .v i{display:block;font-style:normal;font-size:11px;letter-spacing:1px;color:var(--mut);font-weight:700;margin-top:4px}
.mq-g .s{font-size:12.5px;color:var(--mut);margin-top:6px;text-align:center;min-height:2.6em;line-height:1.3}
.mq-g canvas{width:100%;height:40px;display:block;margin-top:4px}
.mq-lado{display:flex;flex-direction:column;gap:12px}
.mq-nuc{display:grid;grid-template-columns:repeat(var(--n,16),1fr);gap:3px;height:54px;align-items:end}
.mq-nuc i{display:block;border-radius:3px 3px 1px 1px;min-height:3px;transition:height .9s cubic-bezier(.2,.8,.2,1),background-color .9s}
.mq-mini-t{font-size:11px;text-transform:uppercase;letter-spacing:.8px;color:var(--mut);font-weight:700;margin-bottom:5px;display:flex;justify-content:space-between}
.mq-disco{display:grid;grid-template-columns:28px 1fr auto;gap:8px;align-items:center;font-size:12.5px;margin-top:4px}
.mq-disco u{display:block;height:7px;border-radius:9px;background:var(--panel2);overflow:hidden;text-decoration:none}
.mq-disco u i{display:block;height:100%;border-radius:9px;background:linear-gradient(90deg,var(--run),#9d7bff);transition:width 1s}
.mq-disco em{font-style:normal;color:var(--mut);font-variant-numeric:tabular-nums}
.mq-red{display:flex;gap:14px;font-size:13px;font-variant-numeric:tabular-nums}
.mq-red span{display:flex;align-items:center;gap:4px}
.mq-red .fl{display:inline-block;color:var(--run);font-weight:800}
.mq-red .fl.on{animation:mqBaja 1s linear infinite}.mq-red .sube .fl.on{animation-name:mqSube}
@keyframes mqBaja{0%{transform:translateY(-4px);opacity:0}50%{opacity:1}100%{transform:translateY(4px);opacity:0}}
@keyframes mqSube{0%{transform:translateY(4px);opacity:0}50%{opacity:1}100%{transform:translateY(-4px);opacity:0}}
.mq-rep{display:grid;grid-template-columns:1fr 1fr;gap:var(--mq-gap);margin-bottom:var(--mq-gap)}
@media (max-width:900px){.mq-rep{grid-template-columns:1fr}}
.mq-barra{position:relative;display:flex;height:30px;border-radius:10px;overflow:hidden;background:var(--panel2)}
.mq-barra .sg{position:relative;height:100%;display:flex;align-items:center;justify-content:center;overflow:hidden;white-space:nowrap;font-size:12px;
  font-weight:700;color:#fff;text-shadow:0 1px 2px rgba(0,0,0,.35);transition:width 1s cubic-bezier(.2,.8,.2,1);min-width:0;border-right:1px solid rgba(0,0,0,.12)}
.mq-barra .sg.act{background-image:linear-gradient(110deg,transparent 30%,rgba(255,255,255,.28) 50%,transparent 70%);background-size:220% 100%;animation:mqBrillo 2.6s linear infinite}
@keyframes mqBrillo{from{background-position:120% 0}to{background-position:-120% 0}}
.mq-barra .sg.gris{background-color:color-mix(in srgb,var(--mut) 45%,transparent);color:var(--txt);text-shadow:none}
.mq-ley{display:flex;flex-wrap:wrap;gap:6px 12px;margin-top:9px;font-size:12.5px}
.mq-ley span{display:flex;align-items:center;gap:6px}
.mq-ley i{width:10px;height:10px;border-radius:3px;display:inline-block}
.mq-ley b{font-variant-numeric:tabular-nums}
.mq-cols{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:var(--mq-gap);margin-bottom:var(--mq-gap)}
@media (max-width:1000px){.mq-cols{grid-template-columns:1fr}}
.mq-lista{display:flex;flex-direction:column;gap:10px}
.mq-vacio{color:var(--mut);font-size:14px;padding:18px 6px;text-align:center}
.mq-vacio .z{display:inline-block;font-size:26px;animation:mqFlota 3s ease-in-out infinite}
.mq-job{position:relative;display:grid;grid-template-columns:54px 1fr;gap:12px;padding:12px 14px;border-radius:14px;background:var(--panel2);
  border-left:4px solid var(--c);overflow:hidden;transition:opacity .5s,transform .5s,max-height .6s,padding .6s,margin .6s;max-height:300px}
.mq-job::before{content:"";position:absolute;inset:0;background:radial-gradient(120% 90% at 0% 0%,color-mix(in srgb,var(--c) 16%,transparent),transparent 60%);pointer-events:none}
.entra{opacity:0;transform:translateY(14px) scale(.98)}
.mq-ico{position:relative;width:52px;height:52px;display:grid;place-items:center;font-size:24px}
.mq-ico svg{position:absolute;inset:0;width:52px;height:52px}
.mq-ico .orb{fill:none;stroke:var(--c);stroke-width:2.4;stroke-dasharray:5 6;stroke-linecap:round;transform-origin:26px 26px;opacity:.85}
.mq-ico .halo{fill:color-mix(in srgb,var(--c) 18%,transparent)}
.mq-job.gpu .mq-ico .halo{animation:mqHalo 1.6s ease-in-out infinite}
@keyframes mqHalo{50%{fill:color-mix(in srgb,var(--c) 38%,transparent)}}
.mq-ico span{position:relative;filter:drop-shadow(0 2px 3px rgba(0,0,0,.2))}
.mq-jt{display:flex;flex-wrap:wrap;align-items:center;gap:4px 8px;font-size:15px}
.mq-jt b{font-weight:650}
.mq-jt .sub{font-size:12px;color:var(--mut)}
.mq-res{font-size:10.5px;font-weight:800;letter-spacing:.8px;padding:2px 7px;border-radius:99px;color:#fff;background:var(--mut)}
.mq-res.gpu{background:#b45cff}.mq-res.cpu{background:#3d7dff}.mq-res.red{background:#1aa0e6}
.mq-jv{font-size:12.5px;color:var(--mut);margin-top:1px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.mq-jv b{color:var(--txt);font-weight:600}
.mq-bar{position:relative;height:10px;border-radius:99px;background:color-mix(in srgb,var(--mut) 22%,transparent);margin:9px 0 6px;overflow:visible}
.mq-bar>i{position:absolute;left:0;top:0;bottom:0;width:0;border-radius:99px;background-color:var(--c);transition:width 1.4s linear;
  background-image:linear-gradient(45deg,rgba(255,255,255,.22) 25%,transparent 25%,transparent 50%,rgba(255,255,255,.22) 50%,rgba(255,255,255,.22) 75%,transparent 75%);
  background-size:16px 16px;animation:mqRayas 1s linear infinite}
.mq-bar>i::after{content:"";position:absolute;right:-3px;top:50%;width:12px;height:12px;margin-top:-6px;border-radius:50%;background:var(--c);box-shadow:0 0 0 3px color-mix(in srgb,var(--c) 30%,transparent),0 0 14px var(--c)}
.mq-job.est .mq-bar>i{opacity:.62;background-image:repeating-linear-gradient(90deg,rgba(255,255,255,.35) 0 6px,transparent 6px 11px);animation:mqRayas2 1.4s linear infinite;background-size:22px 100%}
.mq-job.exc .mq-bar>i{background-color:var(--warn);animation:mqRayas 1s linear infinite,mqLatido 1.6s ease-in-out infinite}
@keyframes mqRayas{to{background-position:16px 0}}@keyframes mqRayas2{to{background-position:22px 0}}
@keyframes mqLatido{50%{filter:brightness(1.25)}}
.mq-jm{display:flex;flex-wrap:wrap;gap:4px 14px;font-size:12.5px;color:var(--mut);font-variant-numeric:tabular-nums}
.mq-jm b{color:var(--txt);font-weight:650}
.mq-jm .fu{margin-left:auto;font-size:11px;padding:1px 8px;border-radius:99px;border:1px solid var(--line)}
.mq-jm .fu.medido{border-color:color-mix(in srgb,var(--ok) 60%,transparent);color:var(--ok)}
.mq-jd{font-size:12px;color:var(--mut);margin-top:3px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.mq-jr{display:flex;flex-wrap:wrap;gap:4px 14px;margin-top:7px;font-size:12px;color:var(--mut);font-variant-numeric:tabular-nums}
.mq-jr span{display:flex;align-items:center;gap:6px}
.mq-jr u{display:inline-block;width:46px;height:5px;border-radius:9px;background:color-mix(in srgb,var(--mut) 22%,transparent);overflow:hidden;text-decoration:none}
.mq-jr u i{display:block;height:100%;border-radius:9px;transition:width 1s}
.mq-job.listo{max-height:0!important;padding-top:0!important;padding-bottom:0!important;margin-top:-10px;opacity:0;transition-delay:2.1s}
.mq-hecho{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:12px;font-size:16px;font-weight:700;
  background:color-mix(in srgb,var(--ok) 88%,var(--panel));color:#fff;animation:mqHecho .5s cubic-bezier(.2,.8,.2,1);z-index:2}
@keyframes mqHecho{from{clip-path:circle(0% at 30px 50%)}to{clip-path:circle(150% at 30px 50%)}}
.mq-hecho svg{width:30px;height:30px}.mq-hecho path{fill:none;stroke:#fff;stroke-width:3.5;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:30;stroke-dashoffset:30;animation:mqPalomita .5s .3s forwards}
@keyframes mqPalomita{to{stroke-dashoffset:0}}
.mq-hecho .p{position:absolute;left:44px;top:50%;width:7px;height:7px;border-radius:50%;background:#fff;animation:mqChispa .9s .35s ease-out forwards;opacity:0}
@keyframes mqChispa{0%{opacity:1;transform:translate(0,0) scale(1)}100%{opacity:0;transform:translate(var(--dx),var(--dy)) scale(.3)}}
.mq-fin{display:flex;align-items:baseline;gap:8px;flex-wrap:wrap;margin:-2px 0 12px;font-size:14px}
.mq-fin b{font-size:22px;font-weight:750;font-variant-numeric:tabular-nums}
.mq-fin em{font-style:normal;color:var(--mut)}
.mq-cinta{position:relative;padding-left:30px}
.mq-cinta::before{content:"";position:absolute;left:12px;top:6px;bottom:6px;width:4px;border-radius:9px;
  background:repeating-linear-gradient(180deg,var(--warn) 0 8px,transparent 8px 16px);opacity:.55;animation:mqCinta 1.2s linear infinite}
@keyframes mqCinta{to{background-position:0 -16px}}
.mq-q{position:relative;display:grid;grid-template-columns:36px 1fr;gap:10px;padding:10px 12px;border-radius:14px;background:var(--panel2);
  border:1px dashed color-mix(in srgb,var(--c) 70%,transparent);transition:opacity .5s,transform .5s}
.mq-q .num{position:absolute;left:-30px;top:50%;margin-top:-13px;width:26px;height:26px;border-radius:50%;display:grid;place-items:center;font-size:12px;
  font-weight:800;background:var(--panel);border:2px solid var(--c);color:var(--txt);font-variant-numeric:tabular-nums}
.mq-q:first-child .num{animation:mqLat 2s ease-in-out infinite}
@keyframes mqLat{50%{box-shadow:0 0 0 5px color-mix(in srgb,var(--c) 30%,transparent)}}
.mq-q .ic{font-size:22px;display:grid;place-items:center;opacity:.9}
.mq-q>div:last-child,.mq-job>div:last-child{min-width:0}          /* sin esto, un texto largo ensancha la tarjeta (en el celular se salía)*/
.mq-q .t1{display:flex;flex-wrap:wrap;gap:4px 8px;align-items:center;font-size:14px}
.mq-q .t1 b{font-weight:650}.mq-q .paso{font-size:11.5px;color:var(--mut)}
.mq-q .t2{font-size:12.5px;color:var(--mut);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.mq-q .t3{font-size:12.5px;margin-top:4px;font-variant-numeric:tabular-nums}.mq-q .t3 b{font-weight:700}
.mq-q .t4{font-size:12px;color:var(--mut);margin-top:2px}
.mq-q .ojo{font-size:10.5px;color:var(--mut);border:1px solid var(--line);border-radius:99px;padding:0 6px;margin-left:4px}
/* pasos de un mismo turno en UNA tarjeta (4-dic-2026): cuántos, barra de pasos y la lista plegada */
.mq-q .mq-np{font-size:11px;font-weight:700;padding:1px 8px;border-radius:99px;color:var(--txt);
  background:color-mix(in srgb,var(--c) 22%,transparent);border:1px solid color-mix(in srgb,var(--c) 55%,transparent)}
.mq-pasos{display:flex;gap:3px;margin:7px 0 3px}
.mq-pasos i{flex:1;min-width:3px;max-width:34px;height:6px;border-radius:3px;background:color-mix(in srgb,var(--c) 14%,transparent);
  border:1px solid color-mix(in srgb,var(--c) 45%,transparent)}
.mq-pasos i.h{background:var(--c);opacity:.5;border-color:transparent}
.mq-pasos i.s{background:color-mix(in srgb,var(--c) 60%,transparent);animation:mqPaso 1.6s ease-in-out infinite}
@keyframes mqPaso{50%{opacity:.35}}
.mq-det{margin-top:6px;font-size:12px;color:var(--mut)}
.mq-det summary{cursor:pointer;list-style:none;display:inline-flex;align-items:center;gap:5px;padding:2px 10px;border-radius:99px;border:1px solid var(--line);user-select:none}
.mq-det summary::-webkit-details-marker{display:none}
.mq-det summary::before{content:"▸";display:inline-block;transition:transform .2s}
.mq-det[open] summary::before{transform:rotate(90deg)}
.mq-det summary:hover{color:var(--txt);border-color:color-mix(in srgb,var(--c) 60%,transparent)}
.mq-det ol{list-style:none;margin:6px 0 0;padding:0;display:grid;gap:1px;max-height:260px;overflow:auto}
.mq-det li{display:grid;grid-template-columns:22px 1fr auto;gap:8px;align-items:center;padding:3px 6px;border-radius:8px;animation:mqFila .3s ease-out both}
.mq-det li:nth-child(odd){background:color-mix(in srgb,var(--panel) 65%,transparent)}
.mq-det li b{font-size:11px;color:var(--c);text-align:right;font-variant-numeric:tabular-nums}
.mq-det li span{min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:var(--txt)}
.mq-det li em{font-style:normal;font-variant-numeric:tabular-nums}
@keyframes mqFila{from{opacity:0;transform:translateY(-3px)}}
.mq-pasos[hidden],.mq-det[hidden],.mq-np[hidden]{display:none}
/* sesiones de Claude (4-dic-2026) */
.mq-cl-lista{display:grid;grid-template-columns:repeat(auto-fill,minmax(340px,1fr));gap:10px}
.mq-se{position:relative;padding:11px 13px 10px;border-radius:14px;background:var(--panel2);border:1px solid color-mix(in srgb,#d97757 45%,var(--line));
  overflow:hidden;transition:opacity .5s,transform .5s}
.mq-se::before{content:"";position:absolute;inset:0 auto 0 0;width:3px;background:#d97757}
.mq-se .c1{display:flex;align-items:center;gap:8px;min-width:0}
.mq-se .bot{flex:none;width:30px;height:30px;border-radius:10px;display:grid;place-items:center;font-size:17px;background:color-mix(in srgb,#d97757 20%,transparent);
  animation:mqBot 1.6s ease-in-out infinite}
@keyframes mqBot{50%{transform:translateY(-2px) rotate(-6deg);box-shadow:0 0 0 4px color-mix(in srgb,#d97757 18%,transparent)}}
.mq-se .nom{font-weight:650;font-size:14px;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;flex:1}
.mq-se .rel{flex:none;font-size:12px;font-weight:700;font-variant-numeric:tabular-nums;padding:2px 9px;border-radius:99px;background:color-mix(in srgb,#d97757 22%,transparent)}
.mq-se .c2{font-size:12px;color:var(--mut);margin:2px 0 0 38px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.mq-se .hace{margin:7px 0 0;font-size:12.5px;display:flex;gap:6px;align-items:baseline;min-width:0}
.mq-se .hace i{font-style:normal;flex:none;font-size:11px;font-weight:700;padding:0 7px;border-radius:99px;border:1px solid var(--line);color:var(--mut)}
.mq-se .hace span{min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.mq-se .num{display:grid;grid-template-columns:repeat(5,1fr);gap:6px;margin-top:8px}
.mq-se .num div{background:color-mix(in srgb,var(--panel) 70%,transparent);border-radius:9px;padding:4px 7px}
.mq-se .num b{display:block;font-size:14px;font-variant-numeric:tabular-nums}.mq-se .num small{font-size:10.5px;color:var(--mut)}
.mq-se .ctx{height:4px;border-radius:3px;background:var(--line);margin-top:3px;overflow:hidden}.mq-se .ctx i{display:block;height:100%;border-radius:3px;transition:width .6s}
.mq-se .lz{display:flex;flex-wrap:wrap;gap:5px;margin-top:8px;font-size:11.5px}
.mq-se .lz span{padding:2px 8px;border-radius:99px;background:color-mix(in srgb,var(--panel) 70%,transparent);border:1px solid var(--line)}
.mq-se .tn{display:flex;align-items:flex-end;gap:3px;height:22px;margin-top:8px}
.mq-se .tn i{flex:1;max-width:26px;min-height:3px;border-radius:3px 3px 1px 1px;background:color-mix(in srgb,#d97757 55%,transparent)}
.mq-se .tn i.ya{background:#d97757;animation:mqPaso 1.6s ease-in-out infinite}
.mq-se .tn em{font-style:normal;font-size:10.5px;color:var(--mut);margin-left:6px;align-self:center;white-space:nowrap}
.mq-cl-quietas{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}
.mq-cl-quietas .q{font-size:12px;padding:4px 10px;border-radius:99px;background:var(--panel2);border:1px solid var(--line);color:var(--mut);max-width:100%;
  white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.mq-cl-quietas .q b{color:var(--txt);font-weight:600}
@media (max-width:640px){.mq-cl-lista{grid-template-columns:1fr}.mq-se .num{grid-template-columns:repeat(2,1fr)}.mq-se .c2{margin-left:0}}
.mq-tl .zoom{margin-left:auto;display:flex;gap:4px}
.mq-tl .zoom button{background:var(--panel2);border:1px solid var(--line);color:var(--mut);border-radius:99px;padding:3px 10px;font:inherit;font-size:12px;cursor:pointer;letter-spacing:0;text-transform:none}
.mq-tl .zoom button.on{background:var(--txt);color:var(--bg);border-color:var(--txt)}
.mq-gantt{position:relative;margin-top:4px;user-select:none}
.mq-gantt{--lbl:58px}
.mq-eje{position:relative;height:20px;margin-left:var(--lbl);font-size:11px;color:var(--mut);font-variant-numeric:tabular-nums}
.mq-eje span{position:absolute;top:0;transform:translateX(-50%);white-space:nowrap}
.mq-carril{position:relative;display:flex;border-top:1px solid var(--line)}
.mq-carril .nom{flex:none;width:var(--lbl);font-size:11px;font-weight:800;letter-spacing:.8px;color:var(--mut);display:flex;align-items:center}
.mq-carril .pista{position:relative;flex:1;min-height:34px;overflow:hidden}
.mq-carril svg{position:absolute;inset:0;width:100%;height:100%}
.mq-bl{position:absolute;height:17px;border-radius:5px;background:var(--c);opacity:.88;transition:left 1s linear,width 1s linear,top .4s;
  font-size:10.5px;line-height:17px;color:#fff;overflow:hidden;white-space:nowrap;padding:0 4px;box-sizing:border-box;cursor:default;text-shadow:0 1px 1px rgba(0,0,0,.3)}
.mq-bl:hover{opacity:1;outline:2px solid var(--txt);z-index:3}
.mq-bl.encima{opacity:.6;transform:translateY(3px)}
.mq-bl.vivo{opacity:1;box-shadow:0 0 10px color-mix(in srgb,var(--c) 70%,transparent)}
.mq-bl.vivo::after{content:"";position:absolute;right:0;top:0;bottom:0;width:40%;background:linear-gradient(90deg,transparent,rgba(255,255,255,.4));animation:mqBrillo 1.8s linear infinite}
.mq-bl.prev{background:repeating-linear-gradient(135deg,color-mix(in srgb,var(--c) 50%,transparent) 0 5px,color-mix(in srgb,var(--c) 22%,transparent) 5px 10px);
  color:var(--txt);text-shadow:none;border:1px dashed var(--c);opacity:.95}
.mq-ahora{position:absolute;top:20px;bottom:0;width:2px;background:var(--bad);z-index:4;pointer-events:none;margin-left:-1px}
.mq-ahora::before{content:"ahora";position:absolute;top:-19px;left:50%;transform:translateX(-50%);font-size:10.5px;font-weight:800;color:var(--bad);background:var(--panel);padding:0 4px;border-radius:4px}
.mq-ahora::after{content:"";position:absolute;left:-4px;top:-3px;width:10px;height:10px;border-radius:50%;background:var(--bad);animation:mqPulso 1.6s infinite}
@keyframes mqPulso{0%{box-shadow:0 0 0 0 color-mix(in srgb,var(--bad) 60%,transparent)}100%{box-shadow:0 0 0 12px transparent}}
.mq-futuro{position:absolute;top:20px;bottom:0;right:0;background:repeating-linear-gradient(135deg,color-mix(in srgb,var(--mut) 7%,transparent) 0 8px,transparent 8px 16px);pointer-events:none}
.mq-tip{position:fixed;z-index:99;pointer-events:none;background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:9px 12px;font-size:12.5px;
  box-shadow:0 10px 30px rgba(0,0,0,.25);max-width:320px;opacity:0;transition:opacity .15s}
.mq-tip.on{opacity:1}.mq-tip b{font-weight:650}.mq-tip .m{color:var(--mut)}
.mq-tipos .fila{display:grid;grid-template-columns:30px minmax(110px,180px) 1fr;gap:10px;align-items:center;padding:7px 0;border-bottom:1px solid var(--line)}
.mq-tipos .fila:last-child{border:0}
.mq-tipos .ic{font-size:20px;text-align:center}
.mq-tipos .nm{font-size:13.5px;font-weight:600;line-height:1.25}.mq-tipos .nm small{display:block;font-weight:400;color:var(--mut);font-size:11.5px}
.mq-tipos u{display:block;height:12px;border-radius:9px;background:var(--panel2);overflow:hidden;text-decoration:none}
.mq-tipos u i{display:block;height:100%;width:0;border-radius:9px;background:var(--c);transition:width 1.4s cubic-bezier(.2,.8,.2,1)}
.mq-tipos .dt{font-size:11.5px;color:var(--mut);margin-top:3px;font-variant-numeric:tabular-nums}.mq-tipos .dt b{color:var(--txt)}
.mq-hoy{max-height:430px;overflow:auto}
.mq-hoy .r{display:grid;grid-template-columns:44px 24px 1fr auto;gap:8px;align-items:center;padding:6px 2px;border-bottom:1px solid var(--line);font-size:13px}
.mq-hoy .r:last-child{border:0}
.mq-hoy .h{color:var(--mut);font-variant-numeric:tabular-nums;font-size:12px}
.mq-hoy .xn{font-size:11px;font-weight:750;color:var(--c);background:color-mix(in srgb,var(--c) 16%,transparent);border-radius:99px;padding:0 6px}
.mq-hoy .x{min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.mq-hoy .x small{color:var(--mut)}
.mq-hoy .d{display:flex;align-items:center;gap:7px;font-variant-numeric:tabular-nums;font-weight:650}
.mq-hoy .d u{display:block;width:60px;height:6px;border-radius:9px;background:var(--panel2);overflow:hidden;text-decoration:none}.mq-hoy .d u i{display:block;height:100%;background:var(--c)}
.mq-chips{display:flex;flex-wrap:wrap;gap:7px}
.mq-chip{display:flex;align-items:center;gap:7px;background:var(--panel2);border-radius:99px;padding:5px 11px;font-size:12.5px;font-variant-numeric:tabular-nums}
.mq-chip .m{color:var(--mut)}
.mq-chip u{display:inline-block;width:34px;height:5px;border-radius:9px;background:color-mix(in srgb,var(--mut) 22%,transparent);overflow:hidden;text-decoration:none}
.mq-chip u i{display:block;height:100%;background:var(--run);border-radius:9px;transition:width 1s}
.mq-nota{font-size:12px;color:var(--mut);margin-top:10px;line-height:1.45}
/* ---- teléfono (3-dic-2026): dos anillos por fila, tarjetas a lo ancho, textos que caben, nada que dependa del ratón */
@media (max-width:640px){
  #vista-maq{--mq-gap:10px}
  .mq .caja{padding:12px;border-radius:16px}
  .mq h3{font-size:12px;flex-wrap:wrap}
  .mq-titular{font-size:14.5px;line-height:1.45;padding:10px 12px}
  .mq-g{padding:10px 8px 8px}
  .mq-g .anillo,.mq-g svg{width:96px;height:96px}
  .mq-g .v b{font-size:25px}.mq-g .v b small{font-size:12px}
  .mq-g .s{font-size:11.5px;min-height:2.4em}
  .mq-g canvas{height:30px}
  .mq-nuc{height:40px;gap:2px}
  .mq-disco{grid-template-columns:24px 1fr;font-size:12px}.mq-disco em{grid-column:1/-1;font-size:11.5px;margin-top:-2px}
  .mq-barra{height:26px}.mq-barra .sg{font-size:11px}
  .mq-ley{font-size:12px;gap:5px 10px}
  .mq-job{grid-template-columns:44px 1fr;gap:10px;padding:11px 11px 11px 10px;max-height:340px}
  .mq-ico{width:44px;height:44px;font-size:20px}.mq-ico svg{width:44px;height:44px}
  .mq-jt{font-size:14px}
  .mq-jm{gap:3px 10px;font-size:12px}.mq-jm .fu{margin-left:0}
  .mq-jd{white-space:normal;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
  .mq-cinta{padding-left:26px}.mq-cinta::before{left:10px}
  .mq-q{grid-template-columns:28px 1fr;gap:8px;padding:9px 10px}
  .mq-q .num{left:-27px;width:24px;height:24px;margin-top:-12px;font-size:11px}
  .mq-q .ic{font-size:19px}
  .mq-q .t1{font-size:13.5px}.mq-q .t3{font-size:12px}.mq-q .t4{font-size:11.5px}
  .mq-q .t2{white-space:normal;font-size:12px}
  .mq-tl .zoom{margin-left:0;width:100%}
  .mq-tl .zoom button{flex:1;padding:6px 0;font-size:12.5px}
  .mq-gantt{--lbl:34px}
  .mq-carril .nom{font-size:9.5px;letter-spacing:.3px}
  .mq-eje{font-size:10px}
  .mq-bl{height:15px;line-height:15px;font-size:9.5px}
  .mq-tipos .fila{grid-template-columns:26px 1fr;gap:4px 8px}
  .mq-tipos .fila>div:last-child{grid-column:1/-1}
  .mq-hoy{max-height:360px}
  .mq-hoy .r{grid-template-columns:38px 20px 1fr auto;gap:6px;font-size:12.5px}
  .mq-hoy .d u{display:none}
  .mq-chip{font-size:12px;padding:4px 9px}
  .mq-tip{max-width:calc(100vw - 20px)}
}
@media (hover:none){.mq-bl:hover{outline:none}.mq-bl.toque{opacity:1;outline:2px solid var(--txt);z-index:3}}
@media (prefers-reduced-motion:reduce){#vista-maq *,#maq-mini *{animation:none!important;transition:none!important}}
.mq-g[data-k="cpu"],.mq-g[data-k="gpu"],.mq-g[data-k="ram"],.mq-g[data-k="vram"]{cursor:pointer}
.mq-g[data-k="cpu"]:hover,.mq-g[data-k="gpu"]:hover,.mq-g[data-k="ram"]:hover,.mq-g[data-k="vram"]:hover{border-color:color-mix(in srgb,var(--txt) 35%,var(--line))}
.mq-g .ver{font-size:10.5px;color:var(--mut);margin-top:3px;opacity:.8}
.mq-pm{position:fixed;inset:0;z-index:80;background:rgba(5,8,20,.55);backdrop-filter:blur(3px);display:flex;justify-content:flex-end}
.mq-pm[hidden]{display:none}
.mq-pm-c{width:min(660px,100%);height:100%;overflow:auto;background:var(--panel);border-left:1px solid var(--line);padding:0 18px 18px;color:var(--txt);box-shadow:-20px 0 60px rgba(0,0,0,.35)}
.mq-pm .hd{display:flex;align-items:center;gap:8px;position:sticky;top:0;background:var(--panel);padding:14px 0 10px;z-index:2;flex-wrap:wrap}
.mq-pm .hd>b{font-size:17px;flex:1;min-width:150px}
.mq-pm .hd button,.mq-pm .bt button,.mq-acc button,.mq-pm .nota button{font:inherit;font-size:12px;padding:4px 11px;border-radius:99px;border:1px solid var(--line);background:var(--panel2);color:var(--txt);cursor:pointer}
.mq-pm .hd button.on{background:var(--txt);color:var(--panel);border-color:var(--txt)}
.mq-pm .bt button.on,.mq-acc button.on{background:#d97757;border-color:#d97757;color:#fff}
.mq-pm .bt button:disabled,.mq-acc button:disabled{opacity:.5;cursor:wait}
.mq-pm .rb{display:flex;height:16px;border-radius:8px;overflow:hidden;background:var(--panel2);margin:4px 0 6px;border:1px solid var(--line)}
.mq-pm .rb i{display:block;height:100%}
.mq-pm .ly{display:flex;flex-wrap:wrap;gap:4px 14px;font-size:12px;color:var(--mut)}
.mq-pm .ly b{color:var(--txt);font-variant-numeric:tabular-nums}
.mq-pm .ly i{display:inline-block;width:9px;height:9px;border-radius:3px;margin-right:5px;vertical-align:-1px}
.mq-pm .nota{font-size:12.5px;line-height:1.45;margin:10px 0 0;padding:9px 12px;border-radius:11px;background:var(--panel2);border-left:3px solid #e0a23c}
.mq-pm .nota.prio{border-left-color:#d97757}
.mq-pm .lista{margin-top:10px}
.mq-pm .fp{display:grid;grid-template-columns:26px minmax(0,1fr) 128px;gap:3px 10px;align-items:center;padding:8px 2px;border-bottom:1px solid var(--line)}
.mq-pm .fp .ic{font-size:17px;text-align:center}
.mq-pm .fp .nm{min-width:0}.mq-pm .fp .nm b{font-size:13.5px;font-weight:650}
.mq-pm .fp .nm em{font-style:normal;font-size:10.5px;padding:0 7px;border-radius:99px;margin-left:6px;vertical-align:1px;color:#fff}
.mq-pm .fp .nm small{display:block;color:var(--mut);font-size:11.5px;line-height:1.35;margin-top:1px}
.mq-pm .fp .vl{text-align:right;font-variant-numeric:tabular-nums;font-size:13px;font-weight:650}
.mq-pm .fp .vl small{display:block;font-weight:400;font-size:11px;color:var(--mut)}
.mq-pm .fp .vl u{display:block;height:5px;border-radius:3px;background:var(--line);margin-top:3px;overflow:hidden;text-decoration:none}
.mq-pm .fp .vl u i{display:block;height:100%;border-radius:3px}
.mq-pm .fp .bt{grid-column:2/-1;display:flex;gap:6px;flex-wrap:wrap}
.mq-acc{display:flex;gap:6px;flex-wrap:wrap;margin-top:7px}
.mq-job.pausado{opacity:.62}.mq-job.pausado .orb{animation:none}
.mq-toast{position:fixed;left:50%;bottom:22px;transform:translateX(-50%) translateY(20px);opacity:0;z-index:90;background:var(--txt);color:var(--panel);
  padding:9px 16px;border-radius:12px;font-size:13px;box-shadow:0 8px 30px rgba(0,0,0,.35);transition:.25s;pointer-events:none;max-width:90vw;text-align:center}
.mq-toast.on{opacity:1;transform:translateX(-50%)}
@media (max-width:640px){.mq-pm-c{padding:0 12px 14px}.mq-pm .fp{grid-template-columns:22px minmax(0,1fr) 96px}}

/* sesiones de Claude DETALLADAS (4-dic-2026, pedido del usuario): lo último que dijo, pensó y pidió, el plan y la actividad */
@property --mqAng{syntax:"<angle>";inherits:false;initial-value:0deg}
.mq-cl-modo{margin-left:auto;display:flex;gap:3px;padding:3px;border-radius:99px;background:var(--panel2);border:1px solid var(--line)}
.mq-cl-modo button{font:inherit;font-size:12px;letter-spacing:0;text-transform:none;padding:3px 11px;border-radius:99px;border:0;background:none;color:var(--mut);cursor:pointer;transition:background .25s,color .25s}
.mq-cl-modo button.on{background:#d97757;color:#fff;box-shadow:0 2px 10px color-mix(in srgb,#d97757 45%,transparent)}
.mq-cl.detallada .mq-cl-lista{grid-template-columns:repeat(auto-fill,minmax(400px,1fr));gap:12px}
.mq-cl.detallada .mq-cl-quietas{display:none}
.mq-cl:not(.detallada) .mq-se .xd,.mq-se [hidden]{display:none!important}
.mq-se.busy{border-color:transparent}
.mq-se.busy::after{content:"";position:absolute;inset:0;border-radius:inherit;padding:1.5px;pointer-events:none;
  background:conic-gradient(from var(--mqAng),#d97757,transparent 25%,transparent 55%,#ffc49e 80%,#d97757);
  -webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;animation:mqGiro 3.2s linear infinite}
@keyframes mqGiro{to{--mqAng:360deg}}
.mq-se.quieta{opacity:.78;border-color:var(--line)}.mq-se.quieta::before{background:var(--mut)}.mq-se.quieta .bot{filter:grayscale(.7)}
.mq-se.quieta:hover{opacity:1}
.mq-se.pregunta{border-color:#e0a23c}.mq-se.pregunta::before{background:#e0a23c}
.mq-se .rel.esp{background:color-mix(in srgb,#e0a23c 25%,transparent)}
.mq-se .rel.rep{background:color-mix(in srgb,var(--mut) 18%,transparent);color:var(--mut)}
.mq-se .pl{margin-top:9px}
.mq-se .plb{display:flex;gap:3px;height:6px}
.mq-se .plb i{flex:1;border-radius:3px;background:var(--line);transition:background .5s}
.mq-se .plb i.c{background:#d97757}
.mq-se .plb i.p{background:linear-gradient(90deg,#d97757 0 30%,color-mix(in srgb,#d97757 35%,transparent) 30%);background-size:200% 100%;animation:mqCorre 1.4s linear infinite}
@keyframes mqCorre{from{background-position:100% 0}to{background-position:-100% 0}}
.mq-se .plt{font-size:12px;margin-top:4px;display:flex;gap:6px;min-width:0}
.mq-se .plt b{flex:none;color:#d97757;font-variant-numeric:tabular-nums}.mq-se .plt span{min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.mq-se .cv{margin-top:9px;display:flex;flex-direction:column;gap:6px}
.mq-se .pd{font-size:12px;color:var(--mut);display:flex;gap:6px;min-width:0}
.mq-se .pd span{min-width:0;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.mq-se .pd b{flex:none;white-space:nowrap;color:var(--txt);font-weight:600}
.mq-se .dj{position:relative;padding:8px 11px;border-radius:4px 13px 13px 13px;background:color-mix(in srgb,#d97757 11%,var(--panel));
  border:1px solid color-mix(in srgb,#d97757 28%,var(--line));font-size:13px;line-height:1.45}
.mq-se .dj .tx{display:-webkit-box;-webkit-line-clamp:4;-webkit-box-orient:vertical;overflow:hidden}
.mq-se .eti{display:flex;gap:6px;align-items:baseline;font-size:10.5px;font-weight:750;letter-spacing:.5px;text-transform:uppercase;color:#d97757;margin-bottom:2px}
.mq-se .eti em{font-style:normal;font-weight:500;letter-spacing:0;text-transform:none;color:var(--mut)}
.mq-se .pn{font-size:12px;font-style:italic;color:var(--mut);padding-left:11px;border-left:2px dashed color-mix(in srgb,var(--mut) 45%,transparent)}
.mq-se .pn .tx{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.mq-se .pn .eti{color:var(--mut)}
.mq-se .nuevo{animation:mqNuevo .9s cubic-bezier(.2,.8,.2,1)}
@keyframes mqNuevo{0%{opacity:0;transform:translateY(6px)}40%{opacity:1;box-shadow:0 0 0 3px color-mix(in srgb,#d97757 35%,transparent)}100%{box-shadow:0 0 0 0 transparent}}
.mq-se .rc{margin-top:8px;font-size:12px;line-height:1.4;padding:7px 10px;border-radius:10px;background:color-mix(in srgb,var(--run) 10%,var(--panel));border-left:3px solid var(--run)}
.mq-se .rc .q{display:flex;gap:6px;align-items:center;margin-top:5px;font-weight:650;color:var(--txt)}
.mq-se .rc .q::before{content:"";flex:none;width:8px;height:8px;border-radius:50%;background:#e0a23c;animation:mqPulsoA 1.6s infinite}
@keyframes mqPulsoA{0%{box-shadow:0 0 0 0 color-mix(in srgb,#e0a23c 70%,transparent)}100%{box-shadow:0 0 0 9px transparent}}
.mq-se .ac{display:flex;gap:5px;margin-top:8px;overflow:hidden;mask-image:linear-gradient(90deg,#000 85%,transparent)}
.mq-se .ac span{flex:none;max-width:190px;font-size:11px;padding:2px 8px;border-radius:99px;background:color-mix(in srgb,var(--panel) 70%,transparent);
  border:1px solid var(--line);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;animation:mqFicha .45s cubic-bezier(.2,.8,.2,1) both}
.mq-se .ac span:first-child{border-color:color-mix(in srgb,#d97757 55%,var(--line))}
.mq-se .ac span small{color:var(--mut);margin-left:4px}
@keyframes mqFicha{from{opacity:0;transform:translateX(-12px) scale(.9)}}
.mq-se .pie{display:flex;justify-content:flex-end;margin-top:8px}
.mq-se .pie button{font:inherit;font-size:12px;padding:4px 12px;border-radius:99px;border:1px solid color-mix(in srgb,#d97757 50%,var(--line));background:none;color:var(--txt);cursor:pointer;transition:background .2s,transform .2s}
.mq-se .pie button:hover{background:color-mix(in srgb,#d97757 18%,transparent);transform:translateX(2px)}
.mq-cl.detallada .mq-se{cursor:pointer}
.mq-puntos::after{content:"";display:inline-block;width:1.4em;text-align:left;animation:mqPuntos 1.2s steps(4) infinite}
@keyframes mqPuntos{0%{content:""}25%{content:"."}50%{content:".."}75%{content:"..."}}
/* el cajón de una sesión */
.mq-sd{position:fixed;inset:0;z-index:81;background:rgba(5,8,20,.5);backdrop-filter:blur(4px);display:flex;justify-content:flex-end;animation:mqVelo .3s ease-out}
.mq-sd[hidden]{display:none}
@keyframes mqVelo{from{background:rgba(5,8,20,0);backdrop-filter:blur(0)}}
.mq-sd-c{width:min(720px,100%);height:100%;overflow:auto;background:var(--panel);border-left:1px solid var(--line);padding:0 20px 24px;color:var(--txt);
  box-shadow:-24px 0 70px rgba(0,0,0,.4);animation:mqCajon .42s cubic-bezier(.2,.9,.25,1)}
@keyframes mqCajon{from{transform:translateX(70px);opacity:0}}
.mq-sd .hd{position:sticky;top:0;z-index:2;background:var(--panel);padding:16px 0 10px;display:flex;gap:10px;align-items:center;border-bottom:1px solid var(--line)}
.mq-sd .hd .bot{flex:none;width:40px;height:40px;border-radius:13px;display:grid;place-items:center;font-size:22px;background:color-mix(in srgb,#d97757 22%,transparent)}
.mq-sd .hd.busy .bot{animation:mqBot 1.6s ease-in-out infinite}
.mq-sd .hd .tt{flex:1;min-width:0}.mq-sd .hd .tt b{display:block;font-size:17px;line-height:1.25}
.mq-sd .hd .tt small{display:block;font-size:12px;color:var(--mut);margin-top:2px}
.mq-sd .hd .rel{flex:none;font-size:12px;font-weight:700;padding:3px 10px;border-radius:99px;background:color-mix(in srgb,#d97757 22%,transparent);font-variant-numeric:tabular-nums}
.mq-sd .hd button{flex:none;font:inherit;font-size:14px;width:32px;height:32px;border-radius:50%;border:1px solid var(--line);background:var(--panel2);color:var(--txt);cursor:pointer}
.mq-sd .nums{display:grid;grid-template-columns:repeat(5,1fr);gap:7px;margin-top:12px}
.mq-sd .nums div{background:var(--panel2);border-radius:11px;padding:7px 9px}.mq-sd .nums b{display:block;font-size:16px;font-variant-numeric:tabular-nums}
.mq-sd .nums small{font-size:11px;color:var(--mut)}
.mq-sd sec{display:block;margin-top:16px;animation:mqSube .5s cubic-bezier(.2,.8,.2,1) both;animation-delay:calc(var(--i,0) * 60ms)}
@keyframes mqSube{from{opacity:0;transform:translateY(10px)}}
.mq-sd sec>h4{margin:0 0 7px;font-size:11.5px;font-weight:800;letter-spacing:.8px;text-transform:uppercase;color:var(--mut);display:flex;gap:7px;align-items:baseline}
.mq-sd sec>h4 em{font-style:normal;font-weight:500;letter-spacing:0;text-transform:none}
.mq-sd .ck{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:3px}
.mq-sd .ck li{display:flex;gap:9px;align-items:center;font-size:13.5px;padding:6px 10px;border-radius:10px;background:var(--panel2)}
.mq-sd .ck li i{flex:none;width:20px;height:20px;border-radius:50%;display:grid;place-items:center;font-style:normal;font-size:11px;border:2px solid var(--line);color:transparent}
.mq-sd .ck li.c i{background:#d97757;border-color:#d97757;color:#fff;animation:mqCheck .4s cubic-bezier(.3,1.6,.5,1) both}
.mq-sd .ck li.c span{color:var(--mut);text-decoration:line-through;text-decoration-color:color-mix(in srgb,var(--mut) 50%,transparent)}
.mq-sd .ck li.p{background:color-mix(in srgb,#d97757 14%,var(--panel2));font-weight:600}
.mq-sd .ck li.p i{border-color:#d97757 transparent #d97757 #d97757;animation:mqGira 1s linear infinite}
@keyframes mqCheck{from{transform:scale(.3)}}
@keyframes mqGira{to{transform:rotate(360deg)}}
.mq-sd .caja-t{font-size:13.5px;line-height:1.55;padding:11px 14px;border-radius:13px;background:var(--panel2);max-height:420px;overflow:auto;overflow-wrap:anywhere}
.mq-sd .caja-t.yo{white-space:pre-wrap;border-left:3px solid var(--mut)}
.mq-sd .caja-t.cl{background:color-mix(in srgb,#d97757 9%,var(--panel2));border:1px solid color-mix(in srgb,#d97757 25%,var(--line))}
.mq-sd .caja-t.pn{font-style:italic;color:var(--mut);white-space:pre-wrap;border-left:3px dashed color-mix(in srgb,var(--mut) 50%,transparent)}
.mq-sd .caja-t.rc{border-left:3px solid var(--run)}
.mq-sd .caja-t .q{margin-top:8px;padding:7px 10px;border-radius:9px;background:color-mix(in srgb,#e0a23c 16%,transparent);font-weight:650}
.mq-sd .md p{margin:0 0 8px}.mq-sd .md p:last-child{margin:0}
.mq-sd .md h5{margin:10px 0 4px;font-size:13.5px}
.mq-sd .md ul{margin:0 0 8px;padding-left:20px}.mq-sd .md li{margin:2px 0}
.mq-sd .md code{font-family:ui-monospace,Consolas,monospace;font-size:12px;padding:1px 5px;border-radius:5px;background:color-mix(in srgb,var(--txt) 9%,transparent)}
.mq-sd .md pre{margin:6px 0 8px;padding:8px 10px;border-radius:9px;background:color-mix(in srgb,var(--txt) 7%,transparent);overflow:auto;font-size:11.5px;line-height:1.45}
.mq-sd .md pre code{background:none;padding:0}
.mq-sd .md u{text-decoration-color:color-mix(in srgb,#d97757 60%,transparent)}
.mq-sd .tl{list-style:none;margin:0;padding:0 0 0 16px;position:relative}
.mq-sd .tl::before{content:"";position:absolute;left:5px;top:6px;bottom:6px;width:2px;background:linear-gradient(#d97757,var(--line))}
.mq-sd .tl li{position:relative;display:grid;grid-template-columns:58px 22px 1fr;gap:6px;align-items:baseline;padding:4px 0;font-size:12.5px;animation:mqSube .4s both;animation-delay:calc(var(--i,0) * 25ms)}
.mq-sd .tl li::before{content:"";position:absolute;left:-15px;top:10px;width:8px;height:8px;border-radius:50%;background:var(--panel);border:2px solid #d97757}
.mq-sd .tl li:first-child::before{background:#d97757;animation:mqPulso 1.6s infinite}
.mq-sd .tl .h{color:var(--mut);font-variant-numeric:tabular-nums;font-size:11.5px}
.mq-sd .tl .x{min-width:0;overflow-wrap:anywhere}.mq-sd .tl .x b{font-weight:650;margin-right:5px}
.mq-sd .tn2{display:flex;align-items:flex-end;gap:5px;height:56px}
.mq-sd .tn2 i{flex:1;max-width:44px;border-radius:5px 5px 2px 2px;background:color-mix(in srgb,#d97757 55%,transparent);transform-origin:bottom;animation:mqCrece .6s cubic-bezier(.2,.8,.2,1) both}
.mq-sd .tn2 i.ya{background:#d97757;animation:mqCrece .6s both,mqPaso 1.6s ease-in-out .6s infinite}
@keyframes mqCrece{from{transform:scaleY(0)}}
.mq-sd .vacio{font-size:12.5px;color:var(--mut);font-style:italic}
@media (max-width:640px){.mq-cl.detallada .mq-cl-lista{grid-template-columns:1fr}.mq-sd-c{padding:0 12px 18px}.mq-sd .nums{grid-template-columns:repeat(3,1fr)}
  .mq-cl-modo{margin-left:0}}

/* ocultar sesiones y vista «✨ Visual» (4-dic-2026) */
.mq-cl-herr{display:flex;gap:6px;align-items:center}
.mq-cl-herr button{font:inherit;font-size:12px;letter-spacing:0;text-transform:none;padding:4px 11px;border-radius:99px;border:1px solid var(--line);background:var(--panel2);color:var(--txt);cursor:pointer;transition:background .2s,transform .2s}
.mq-cl-herr button:hover{transform:translateY(-1px);background:color-mix(in srgb,#d97757 15%,var(--panel2))}
.mq-cl-herr button.on{background:var(--txt);color:var(--panel);border-color:var(--txt)}
.mq-cl-herr button[hidden]{display:none}
.mq-se .c1 .oc{flex:none;font-size:13px;width:26px;height:26px;border-radius:50%;border:1px solid transparent;background:none;cursor:pointer;opacity:.35;transition:opacity .2s,background .2s}
.mq-se:hover .c1 .oc,.mq-se .c1 .oc:focus{opacity:1;background:var(--panel)}
@media (hover:none){.mq-se .c1 .oc{opacity:.75}}
.mq-se.oculta,.mq-vt.oculta{opacity:.45;filter:saturate(.4)}
.mq-se.sale,.mq-vt.sale{transition:opacity .45s,transform .45s;opacity:0!important;transform:scale(.92) translateY(8px)}
.mq-cl.visual .mq-cl-lista,.mq-cl.visual .mq-cl-quietas{display:none}
.mq-cl-vis[hidden]{display:none}
.mq-vis-bar{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin-bottom:14px}
.mq-vis-bar .gen{font:inherit;font-weight:750;font-size:14px;padding:9px 20px;border-radius:99px;border:0;color:#fff;cursor:pointer;
  background:linear-gradient(120deg,#d97757,#c2417a,#7c5cff,#d97757);background-size:300% 100%;animation:mqGrad 6s linear infinite;
  box-shadow:0 6px 22px color-mix(in srgb,#c2417a 40%,transparent);transition:transform .2s}
.mq-vis-bar .gen:hover{transform:translateY(-2px) scale(1.02)}
.mq-vis-bar .gen:disabled{cursor:wait;opacity:.9}
@keyframes mqGrad{to{background-position:-300% 0}}
.mq-vis-bar .sec{font:inherit;font-size:12px;padding:5px 12px;border-radius:99px;border:1px solid var(--line);background:var(--panel2);color:var(--txt);cursor:pointer}
.mq-vis-bar .sec.on{border-color:#7c5cff;background:color-mix(in srgb,#7c5cff 18%,var(--panel2));font-variant-numeric:tabular-nums}
.mq-vis-bar .info{font-size:12.5px;color:var(--mut);flex:1;min-width:200px}
.mq-vis-bar .info b{color:var(--txt)}
.mq-vis-prog{height:6px;border-radius:4px;background:var(--line);overflow:hidden;margin:-6px 0 14px}
.mq-vis-prog i{display:block;height:100%;border-radius:4px;background:linear-gradient(90deg,#d97757,#c2417a,#7c5cff);transition:width .6s cubic-bezier(.2,.8,.2,1)}
.mq-vis-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:14px}
.mq-vt{--c:#d97757;position:relative;border-radius:22px;padding:16px 16px 14px;overflow:hidden;cursor:pointer;min-height:150px;
  background:radial-gradient(130% 100% at 0% 0%,color-mix(in srgb,var(--c) 32%,var(--panel)) 0%,var(--panel2) 62%);
  border:1px solid color-mix(in srgb,var(--c) 45%,var(--line));transition:transform .3s cubic-bezier(.2,.8,.2,1),box-shadow .3s}
.mq-vt:hover{transform:translateY(-4px);box-shadow:0 14px 34px color-mix(in srgb,var(--c) 32%,transparent)}
.mq-vt.busy::after{content:"";position:absolute;inset:0;border-radius:inherit;padding:2px;pointer-events:none;
  background:conic-gradient(from var(--mqAng),var(--c),transparent 25%,transparent 55%,#fff8 80%,var(--c));
  -webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;animation:mqGiro 3.2s linear infinite}
.mq-vt .em{font-size:44px;line-height:1;display:inline-block;animation:mqFlota 3.4s ease-in-out infinite;filter:drop-shadow(0 6px 12px color-mix(in srgb,var(--c) 55%,transparent))}
@keyframes mqFlota{50%{transform:translateY(-6px) rotate(5deg)}}
.mq-vt .anr{position:absolute;top:12px;right:12px;width:58px;height:58px}
.mq-vt .anr svg{width:100%;height:100%;transform:rotate(-90deg)}
.mq-vt .anr circle{fill:none;stroke-width:6}
.mq-vt .anr .f{stroke:var(--c);stroke-linecap:round;transition:stroke-dasharray 1.4s cubic-bezier(.2,.8,.2,1)}
.mq-vt .anr b{position:absolute;inset:0;display:grid;place-items:center;font-size:13px;font-weight:800;font-variant-numeric:tabular-nums}
.mq-vt .ti{font-weight:780;font-size:17px;margin-top:10px;line-height:1.2;padding-right:4px}
.mq-vt .nm{font-size:11px;color:var(--mut);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;margin-top:2px}
.mq-vt .es{display:inline-flex;gap:5px;align-items:center;margin-top:8px;font-size:11.5px;font-weight:750;padding:2px 10px;border-radius:99px;background:color-mix(in srgb,var(--c) 26%,transparent)}
.mq-vt .es.espera{background:#e0a23c;color:#fff;animation:mmLat 2.4s ease-in-out infinite}
.mq-vt .es.atorada{background:var(--bad);color:#fff}
.mq-vt .rs{font-size:13.5px;line-height:1.5;margin-top:9px}
.mq-vt .lg{list-style:none;padding:0;margin:9px 0 0;font-size:12px;display:flex;flex-direction:column;gap:3px}
.mq-vt .lg li{animation:mqSube .5s both}.mq-vt .lg li:nth-child(2){animation-delay:.08s}.mq-vt .lg li:nth-child(3){animation-delay:.16s}
.mq-vt .lg li::before{content:"✓ ";color:var(--c);font-weight:900}
.mq-vt .sg{margin-top:9px;font-size:12.5px;color:var(--mut)}.mq-vt .sg b{color:var(--txt)}
.mq-vt .tnc{margin-top:10px;padding:8px 11px;border-radius:13px;background:color-mix(in srgb,#e0a23c 24%,transparent);border:1px solid #e0a23c;font-size:13px;font-weight:650}
.mq-vt .nov{display:inline-block;margin-left:6px;font-size:10.5px;font-weight:700;padding:1px 8px;border-radius:99px;background:color-mix(in srgb,var(--run) 22%,transparent);color:var(--txt)}
.mq-vt .vivo{position:absolute;left:16px;bottom:-1px;right:16px;height:3px;border-radius:3px 3px 0 0;background:linear-gradient(90deg,transparent,var(--c),transparent);background-size:50% 100%;background-repeat:no-repeat;animation:mqBarre 1.8s linear infinite}
@keyframes mqBarre{from{background-position:-60% 0}to{background-position:160% 0}}
.mq-vt .oc{position:absolute;bottom:10px;right:10px;font-size:13px;width:28px;height:28px;border-radius:50%;border:0;background:var(--panel);cursor:pointer;opacity:0;transition:opacity .2s}
.mq-vt:hover .oc{opacity:.9}
@media (hover:none){.mq-vt .oc{opacity:.7}}
.mq-vt .hab{position:absolute;bottom:10px;right:44px;font-size:14px;width:32px;height:32px;border-radius:50%;cursor:pointer;
  border:1px solid color-mix(in srgb,var(--c) 55%,var(--line));background:color-mix(in srgb,var(--c) 20%,var(--panel));transition:transform .2s}
.mq-vt .hab:hover{transform:scale(1.12)}
.mq-vt.hablando{box-shadow:0 0 0 2px var(--c),0 10px 30px color-mix(in srgb,var(--c) 40%,transparent)}
.mq-vt.hablando .hab{background:var(--c);animation:mqHabla 1s ease-in-out infinite}
@keyframes mqHabla{50%{box-shadow:0 0 0 8px color-mix(in srgb,var(--c) 25%,transparent)}}
.mq-se .pl.viejo,.ck.viejo{opacity:.55;filter:saturate(.5)}
.mq-se .pl.viejo .plt b::after{content:" · de un turno cerrado";font-weight:500;color:#e0a23c}
.mq-vt.llega{animation:mqLlega .9s cubic-bezier(.2,.9,.25,1.15)}
@keyframes mqLlega{0%{transform:perspective(700px) rotateY(85deg) scale(.88);opacity:.15}60%{opacity:1}100%{transform:none}}
.mq-vt.vacio{background:var(--panel2);border-style:dashed;opacity:.75}
.mq-vt.vacio .em{filter:grayscale(1);opacity:.6;animation:none}
.mq-vt.leyendo .rs,.mq-vt.leyendo .ti{color:transparent;border-radius:8px;background:linear-gradient(90deg,var(--line) 0 40%,color-mix(in srgb,var(--line) 40%,var(--panel)) 50%,var(--line) 60% 100%);background-size:300% 100%;animation:mqBrilla 1.3s linear infinite}
.mq-vt.leyendo .rs{min-height:3.6em}
@keyframes mqBrilla{from{background-position:100% 0}to{background-position:-200% 0}}
.mq-chispa{position:absolute;width:7px;height:7px;border-radius:50%;pointer-events:none;z-index:3;animation:mqChispa .9s cubic-bezier(.2,.8,.2,1) forwards}
@keyframes mqChispa{from{transform:translate(0,0) scale(1);opacity:1}to{transform:translate(var(--dx),var(--dy)) scale(.2);opacity:0}}
@media (max-width:640px){.mq-vis-grid{grid-template-columns:1fr}.mq-cl-herr{width:100%}}
.mq-cl-herr{margin-left:auto}.mq-cl-herr+.mq-cl-modo{margin-left:0}
.mq-vt .anr .f{animation:mqAnillo 1.4s cubic-bezier(.2,.8,.2,1)}@keyframes mqAnillo{from{stroke-dasharray:0 100}}

`;
document.head.appendChild(css);

// ================================================================ esqueleto
const anillo = cls => `<svg viewBox="0 0 120 120" class="${cls}"><circle class="r-bg" cx="60" cy="60" r="50" pathLength="100"/>` +
  `<circle class="r-fg" cx="60" cy="60" r="50" pathLength="100" stroke-dasharray="0 100"/><circle class="r-com" cx="60" cy="60" r="50" pathLength="100" stroke-dasharray="0 100"/></svg>`;
const mini = $("maq-mini"), vista = $("vista-maq");
if (!mini || !vista) return;
mini.innerHTML = `<div class="mm-g" data-k="cpu">${anillo("")}<b>–</b><span>CPU</span></div><div class="mm-g" data-k="gpu">${anillo("")}<b>–</b><span>GPU</span></div>
  <div class="mm-ahora"><span class="mm-lbl">Ahora</span><span class="mm-tk">Midiendo la máquina…</span></div>
  <div class="mm-cl" title="Ver las sesiones de Claude: qué dijo, qué pensó y en qué anda cada una"><span class="mm-clb">🤖</span><b>0</b><span class="mm-clt">sesiones</span></div>
  <div class="mm-cola"><b>0</b><span class="mm-ct">en cola</span></div><span class="mm-ver">⚡ Máquina ›</span><i class="mm-prog"></i>`;
mini.title = "Abrir la pestaña Máquina: qué hace la CPU y la GPU, la cola y cuánto tarda cada cosa";
mini.addEventListener("click", e => {
  if (e.target.closest(".mm-cl")) M.irSes = true;          // el chip 🤖: abre la Máquina directo en las sesiones
  if (typeof pestana === "function") pestana("maq");
});
function irSesiones() {
  if (!M.irSes) return;
  M.irSes = false;
  const ir = suave => $("mq-cl").closest(".mq-cl").scrollIntoView({behavior: suave && !RM ? "smooth" : "auto", block: "start"});
  setTimeout(() => ir(true), 120);
  setTimeout(() => ir(false), 1300);                     // los anillos crecen al llegar los datos: se acomoda otra vez
}
const GAUGES = [["cpu", "CPU", 1], ["gpu", "GPU", 2], ["ram", "RAM", 3], ["vram", "VRAM", 4]];
vista.innerHTML = `<div class="mq">
  <div class="mq-top"><div class="mq-titular" id="mq-tit">Midiendo la máquina…</div>
    <div class="mq-son"><button data-a="sonidos" data-ids="off" id="mq-son" title="Sonidos en las bocinas de la PC: uno al empezar y otro al terminar cada trabajo (distintos para CPU y GPU); el tono sube con cuantos más trabajen y «todo listo» cuando ya no queda nada">🔊 Sonidos</button>
    <button data-a="probar_sonidos" title="Oír los 5 sonidos: inicio CPU, inicio GPU, fin CPU, fin GPU y todo listo">♪ Probar</button></div></div>
  <section class="mq-hero">
    ${GAUGES.map(([k, n]) => `<div class="caja mq-g" data-k="${k}"><div class="anillo">${anillo("")}<div class="v"><div><b>–<small>%</small></b><i>${n}</i></div></div></div><div class="s"></div><canvas></canvas><div class="ver">ver procesos ›</div></div>`).join("")}
    <div class="caja mq-g mq-tkc" data-k="tok" title="Tokens que procesan TODAS las sesiones de Claude Code de esta PC (con sus subagentes; la caché leída cuenta). El anillo es el límite de 5 horas del plan: la última lectura real + lo gastado desde entonces (≈ estimado).">
      <div class="anillo">${anillo("")}<div class="v"><div><b>–<small>%</small></b><i>LÍMITE 5 H</i></div></div></div>
      <div class="s">midiendo tokens…</div><div class="sem"><span>Semana</span><u><i></i></u><b>–</b></div><div class="est"></div><canvas></canvas></div>
    <div class="caja mq-lado">
      <div><div class="mq-mini-t"><span>Núcleos de la CPU</span><span id="mq-nuc-t"></span></div><div class="mq-nuc" id="mq-nuc"></div></div>
      <div><div class="mq-mini-t"><span>Discos</span><span>actividad</span></div><div id="mq-discos"></div></div>
      <div><div class="mq-mini-t"><span>Red</span></div><div class="mq-red" id="mq-red"></div></div>
    </div>
  </section>
  <section class="mq-rep">
    <div class="caja"><h3>¿Quién usa la CPU?</h3><div class="mq-barra" id="mq-rep-cpu"></div><div class="mq-ley" id="mq-ley-cpu"></div></div>
    <div class="caja"><h3>¿Quién usa la GPU?</h3><div class="mq-barra" id="mq-rep-gpu"></div><div class="mq-ley" id="mq-ley-gpu"></div></div>
  </section>
  <div class="mq-cols">
    <section class="caja"><h3>Trabajando ahora <span class="n" id="mq-nt">0</span> <button id="mq-toc" hidden title="Ver otra vez los trabajos ocultos" style="font-size:.7em;margin-left:.6em;background:none;border:1px solid var(--line);color:var(--mut);border-radius:999px;padding:1px 9px;cursor:pointer"></button></h3><div class="mq-lista" id="mq-trab"></div></section>
    <section class="caja"><h3>En cola <span class="n" id="mq-nc">0</span></h3><div id="mq-fin"></div><div class="mq-lista mq-cinta" id="mq-cola"></div>
      <div class="mq-nota">La cola sale de <b>turno.py</b> (comandos que esperan la GPU) y de <b>fab.py voz/seleccionar</b> esperando el candado de voz. Las horas se recalculan en cada lectura: «medido» = avance real; «≈» = lo que tardó lo mismo antes; «a ojo» = aún sin historial.</div></section>
  </div>
  <section class="caja mq-cl" style="margin-bottom:var(--mq-gap)"><h3>🤖 Sesiones de Claude <span class="n" id="mq-ncl">0</span>
    <span class="m" id="mq-cl-res" style="text-transform:none;letter-spacing:0;font-weight:400"></span>
    <span class="mq-cl-herr"><button data-cll="1" title="Ocultar del panel las sesiones sin nada pendiente tuyo (no trabajan, no te preguntan nada, no tienen pasos a medias ni trabajos lanzados). NO las cierra; si una se mueve, vuelve a salir sola">🧹 Limpiar</button><button data-clt="1" title="Ocultar TODAS las sesiones que no están trabajando en este momento (aunque te esperen o tengan algo a medias). NO las cierra: en cuanto una vuelve a trabajar o escribe algo, sale sola otra vez">🧽 Limpiar todas</button><button data-clv="1" hidden title="Ver también las ocultas (atenuadas), para mostrarlas otra vez"></button></span>
    <span class="mq-cl-modo" title="Detalladas: lo último que dijo, pensó y le pediste a cada sesión, su plan y lo que hace (clic en una tarjeta = ver todo) · Visual: un resumen sencillo de cada una, hecho por Claude cuando oprimes el botón"><button data-clm="compacta">Compactas</button><button data-clm="detallada">Detalladas</button><button data-clm="visual">✨ Visual</button></span></h3>
    <div class="mq-cl-lista" id="mq-cl"></div><div class="mq-cl-quietas" id="mq-cl-q"></div><div class="mq-cl-vis" id="mq-cl-vis" hidden></div>
    <div class="mq-nota">Cada sesión es un <b>claude.exe</b>: su CPU y RAM son las de sus procesos (bash, PowerShell, servidores). Lo que lanzó a la fábrica sale en «Lanzó» y se cuenta en «Trabajando ahora». <b>Contexto</b> = lo que la sesión carga en cada respuesta (más grande = más lenta y gasta más); <b>escribió</b> = tokens de salida del turno.</div></section>
  <section class="caja mq-tl" style="margin-bottom:var(--mq-gap)"><h3>Línea del tiempo <span class="m" style="text-transform:none;letter-spacing:0;font-weight:400">lo que corrió, lo que corre y lo que viene</span>
    <span class="zoom">${[1, 3, 8, 24].map(h => `<button data-mq-span="${h}" class="${h === M.span ? "on" : ""}">${h} h</button>`).join("")}</span></h3>
    <div class="mq-gantt" id="mq-gantt"></div></section>
  <div class="mq-cols">
    <section class="caja mq-tipos"><h3>¿En qué se va el tiempo? <span class="m" style="text-transform:none;letter-spacing:0;font-weight:400">últimos 7 días</span></h3><div id="mq-tipos"></div></section>
    <section class="caja"><h3>Lo que terminó hoy <span class="n" id="mq-nh">0</span></h3><div class="mq-hoy" id="mq-hoy"></div></section>
  </div>
  <div class="mq-cols">
    <section class="caja"><h3>Otros programas</h3><div class="mq-chips" id="mq-otros"></div></section>
    <section class="caja"><h3>Servicios de fondo</h3><div class="mq-chips" id="mq-serv"></div></section>
  </div>
</div><div class="mq-tip" id="mq-tip"></div>`;
$("mq-nuc").style.setProperty("--n", 16);

// ================================================================ utilidades de DOM
function sync(cont, items, clave, crear, poner, salir) {    // lista con clave: crea, actualiza, reordena y despide con animación
  const viejos = new Map();
  // solo los que tienen clave: el letrero «😴 Nada corriendo» no la tiene, y antes se despedía como trabajo terminado
  // (palomita verde a pantalla completa, porque él no tiene position:relative; 4-dic)
  for (const el of [...cont.children]) if (el.dataset.k !== undefined && !el.classList.contains("sale")) viejos.set(el.dataset.k, el);
  const antes = new Map([...cont.children].map(e => [e, e.getBoundingClientRect()]));
  let prev = null;
  for (const it of items) {
    const k = clave(it);
    let el = viejos.get(k);
    if (el) viejos.delete(k);
    else {
      el = crear(it);
      el.dataset.k = k;
      if (!RM) { el.classList.add("entra"); requestAnimationFrame(() => requestAnimationFrame(() => el.classList.remove("entra"))); }
    }
    poner(el, it);
    const sig = prev ? prev.nextSibling : cont.firstChild;
    if (sig !== el) cont.insertBefore(el, sig);
    prev = el;
  }
  for (const el of viejos.values()) {
    el.classList.add("sale");
    if (salir) salir(el); else el.remove();
  }
  if (RM) return;
  for (const el of cont.children) {                       // FLIP: lo que cambió de lugar se desliza
    const a = antes.get(el);
    if (!a || el.classList.contains("sale")) continue;
    const b = el.getBoundingClientRect(), dy = a.top - b.top, dx = a.left - b.left;
    if (Math.abs(dy) > 2 || Math.abs(dx) > 2) el.animate([{transform: `translate(${dx}px,${dy}px)`}, {transform: "none"}], {duration: 550, easing: "cubic-bezier(.2,.8,.2,1)"});
  }
}
const set = (el, sel, txt) => { const x = sel ? el.querySelector(sel) : el; if (x && x.textContent !== txt) x.textContent = txt; };
const html = (el, sel, h) => { const x = sel ? el.querySelector(sel) : el; if (x && x._h !== h) { x.innerHTML = h; x._h = h; } };
const vidTxt = it => it.video ? `<b>${esc(it.video)}</b>${it.canal_nombre ? ` · ${esc(it.canal_nombre)}` : ""}` : "sin proyecto";

// ================================================================ datos
async function pedir() {
  if (M.vuelo) return;
  M.vuelo = true;
  const t = ahora();
  const quiereHist = M.vis && (!M.hist || t - M.histT > (REMOTO ? 90 : 30));
  const q = `/api/v2/maquina?desde=${M.ultT.toFixed(1)}` + (quiereHist ? "&hist=1" : "") + (M.vis ? "" : "&mini=1");
  try {
    const r = await fetch(q, {cache: "no-store"});
    const d = await r.json();
    if (d.cargando) { setTimeout(pedir, 1200); return; }
    M.off = d.ahora * 1000 - Date.now();
    if (d.serie && d.serie.length) {
      M.serie.push(...d.serie);
      M.ultT = M.serie[M.serie.length - 1][0];
      const lim = d.ahora - 1200;
      while (M.serie.length && M.serie[0][0] < lim) M.serie.shift();
    }
    if (d.historial) { M.hist = d.historial; M.uso = d.uso || []; M.histT = d.ahora; }
    const rec = (d.recientes || []).map(x => x.fin).join(",");
    if (rec !== M.recientes) { if (M.recientes) M.histT = 0; M.recientes = rec; }   // terminó algo: el historial se pide ya
    if (!d.discos && M.d) { d.discos = M.d.discos; d.red = M.d.red; d.servicios = M.d.servicios; d.otros = M.d.otros; }
    M.d = d;
    M.osc = getComputedStyle(document.documentElement).getPropertyValue("--bg").trim() === "#0e1024";
    pinta();
    if (quiereHist || M.vis) pintaVista(!!d.historial);
    dispatchEvent(new CustomEvent("maq:datos", {detail: d}));
  } catch (e) {
    set(mini, ".mm-tk", "Sin conexión con el monitor de la máquina");
    dispatchEvent(new CustomEvent("maq:datos", {detail: {error_red: true}}));
  } finally {
    M.vuelo = false;
  }
}
function programa() {
  clearTimeout(M.timer);
  if (document.hidden && REMOTO) return;               // pantalla apagada por el túnel: nada (vuelve al despertar)
  const cada = document.hidden ? 15000 : (M.vis ? (REMOTO ? 5000 : 2000) : (REMOTO ? 10000 : 4000));
  M.timer = setTimeout(async () => { await pedir(); programa(); }, cada);
}

// ================================================================ la franja de arriba (todas las pestañas)
function pinta() {
  const d = M.d;
  M.obj.cpu = d.cpu && d.cpu.uso != null ? d.cpu.uso : 0;
  M.obj.gpu = d.gpu && d.gpu.uso != null ? d.gpu.uso : 0;
  M.obj.ram = d.ram ? d.ram.pct : 0;
  M.obj.vram = d.vram_pct || 0;
  const tr = d.trabajos || [], co = d.cola || [];
  const b = mini.querySelector(".mm-cola b");
  set(b, null, String(co.length));
  b.classList.toggle("hay", co.length > 0);
  set(mini, ".mm-ct", co.length ? `en cola · todo listo ≈ ${hhmm(d.fin_todo)}` : (tr.length ? `en cola · libre ≈ ${hhmm(d.fin_todo)}` : "en cola"));
  const cr = d.cl_res;
  if (cr) {
    const cl = mini.querySelector(".mm-cl");
    set(cl, "b", String(cr.busy));
    set(cl, ".mm-clt", `trabajando${cr.preg ? ` · ${cr.preg} te ${cr.preg > 1 ? "esperan" : "espera"}` : ""} · ${cr.n} abiertas`);
    cl.classList.toggle("trab", cr.busy > 0);
    cl.classList.toggle("preg", cr.preg > 0);
  }
  tickMini(true);
}
function tickMini(forzar) {
  const d = M.d;
  if (!d) return;
  const tr = d.trabajos || [];
  const t = Date.now();
  if (!forzar && t - M.tkT < 4500) return;
  if (!forzar || !M.tkT) M.tk = (M.tk + (forzar ? 0 : 1)) % Math.max(1, tr.length);
  M.tkT = t;
  const el = mini.querySelector(".mm-tk");
  let h;
  if (!tr.length) h = d.cola && d.cola.length ? `⏳ <b>Nadie trabaja</b> <span class="mut">· ${d.cola.length} esperan turno</span>` : `😴 <b>La máquina descansa</b> <span class="mut">· nada en marcha ni en cola</span>`;
  else {
    const j = tr[M.tk % tr.length];
    const fin = j.eta_fin ? ` <span class="mut">· termina ≈ ${hhmm(j.eta_fin)}</span>` : (j.excedido ? ` <span class="mut">· tarda más de lo normal</span>` : "");
    h = `${tr.length > 1 ? `<span class="mut">${M.tk % tr.length + 1}/${tr.length}</span> ` : ""}${j.icono} <b>${esc(j.etiqueta)}</b>${j.video ? ` <span class="mut">· ${esc(j.video)}</span>` : ""}` +
      `${j.progreso != null ? ` <span class="mut">· ${Math.round(j.progreso * 100)} %</span>` : ""}${fin}`;
    mini.querySelector(".mm-prog").style.width = (j.progreso != null ? Math.round(j.progreso * 100) : 0) + "%";
  }
  if (!tr.length) mini.querySelector(".mm-prog").style.width = "0";
  if (el._h !== h) { el.innerHTML = h; el._h = h; if (!RM) { el.classList.remove("va"); void el.offsetWidth; el.classList.add("va"); } }
}

// ================================================================ la pestaña
function pintaVista(conHist) {
  const d = M.d;
  if (!d || !M.vis) return;
  titular(d);
  const nuc = d.cpu && d.cpu.nucleos || [];
  const cont = $("mq-nuc");
  if (cont.children.length !== nuc.length) { cont.style.setProperty("--n", nuc.length || 16); cont.innerHTML = nuc.map(() => "<i></i>").join(""); }
  nuc.forEach((v, i) => { const e = cont.children[i]; e.style.height = Math.max(4, v) + "%"; e.style.backgroundColor = tono(v); });
  set($("mq-nuc-t"), null, `${nuc.length} hilos`);
  const g = d.gpu || {}, ram = d.ram || {};
  const subt = {cpu: `${d.ncpu || nuc.length} hilos · ${(d.trabajos || []).length} trabajos`,
    gpu: g.nombre ? `${esc(g.nombre.replace(/NVIDIA GeForce /, ""))}<br>${g.temp != null ? Math.round(g.temp) + " °C" : ""}${g.reloj ? " · " + Math.round(g.reloj) + " MHz" : ""}${g.ventilador != null ? " · ventilador " + Math.round(g.ventilador) + " %" : ""}` : "sin tarjeta",
    ram: ram.total_gb ? `${ram.usado_gb} de ${ram.total_gb} GB` : "", vram: g.mem_total ? `${(g.mem / 1024).toFixed(1)} de ${(g.mem_total / 1024).toFixed(0)} GB` : ""};
  vista.querySelectorAll(".mq-g").forEach(el => html(el, ".s", subt[el.dataset.k] || ""));
  html($("mq-discos"), null, (d.discos || []).filter(x => ["C:", "E:"].includes(x.unidad) || x.act).map(x =>
    `<div class="mq-disco"><b>${esc(x.unidad)}</b><u title="ocupado ${x.act ?? 0} % del tiempo"><i style="width:${Math.min(100, x.act || 0)}%"></i></u>` +
    `<em>${x.lee != null ? `↓${x.lee} ↑${x.esc} MB/s · ` : ""}${x.libre_gb} GB libres</em></div>`).join(""));
  const red = d.red || {};
  html($("mq-red"), null, `<span class="baja"><i class="fl ${red.baja > 0.05 ? "on" : ""}">↓</i> ${red.baja ?? "–"} MB/s</span>` +
    `<span class="sube"><i class="fl ${red.sube > 0.05 ? "on" : ""}">↑</i> ${red.sube ?? "–"} MB/s</span>`);
  reparto("cpu", d);
  reparto("gpu", d);
  trabajos(d);
  cola(d);
  sesiones(d);
  irSesiones();
  tokens(d);
  if (M.pm) procesosPm();
  if (d.sonidos != null) {
    const sb = $("mq-son");
    sb.classList.toggle("on", !!d.sonidos);
    sb.dataset.ids = d.sonidos ? "off" : "on";
    set(sb, null, d.sonidos ? "🔊 Sonidos" : "🔇 Sin sonidos");
  }
  chips(d);
  if (conHist || !M.ganttT) { historial(); }
  gantt();
}
function titular(d) {
  const tr = d.trabajos || [];
  const cpu = Math.round(d.cpu && d.cpu.uso || 0), gpu = Math.round(d.gpu && d.gpu.uso || 0);
  const topG = [...tr].sort((a, b) => b.gpu - a.gpu)[0], topC = [...tr].sort((a, b) => b.cpu - a.cpu)[0];
  const ot = (d.otros || [])[0];
  let fg = gpu < 8 ? `la <b>GPU</b> está libre` : (topG && topG.gpu >= 5 ? `la <b>GPU (${gpu} %)</b> la usa <span class="em">${topG.icono}</span> <b>${esc(topG.etiqueta)}</b>${topG.video ? ` de ${esc(topG.video)}` : ""}` :
    `la <b>GPU (${gpu} %)</b> la usan programas de fuera de la fábrica`);
  let fc = cpu < 12 ? `la <b>CPU</b> está tranquila (${cpu} %)` : (topC && topC.cpu >= 4 ? `la <b>CPU (${cpu} %)</b> trabaja sobre todo en <span class="em">${topC.icono}</span> <b>${esc(topC.etiqueta)}</b>${topC.video ? ` de ${esc(topC.video)}` : ""}` :
    `la <b>CPU (${cpu} %)</b> se va en otros programas${ot ? ` (más que nadie <b>${esc(ot.nombre)}</b>)` : ""}`);
  const co = d.cola || [];
  const cola = co.length ? ` · <b>${co.length}</b> ${co.length === 1 ? "espera" : "esperan"} turno y todo queda listo ≈ <b>${hhmm(d.fin_todo)}</b>` : "";
  html($("mq-tit"), null, `Ahora ${fg}, y ${fc}${cola}.`);
}
function reparto(k, d) {
  const tot = Math.max(0, Math.min(100, k === "cpu" ? (d.cpu && d.cpu.uso || 0) : (d.gpu && d.gpu.uso || 0)));
  const segs = [];
  let suma = 0;
  for (const j of d.trabajos || []) {
    const v = j[k] || 0;
    if (v < 0.5) continue;
    segs.push({k: "j" + j.id, n: `${j.icono} ${j.etiqueta}${j.video ? " · " + j.video : ""}`, v, c: col(j.tipo), act: true, ic: j.icono});
    suma += v;
  }
  const cl = (d.claude || []).reduce((s, x) => s + (k === "cpu" ? (x.cpu || 0) : 0), 0);    // sus procesos propios (lo que lanzó va en su trabajo)
  if (cl >= 0.5) { segs.push({k: "claude", n: "Sesiones de Claude", v: cl, c: "#d97757", ic: "🤖"}); suma += cl; }
  const serv = (d.servicios || []).reduce((s, x) => s + (x[k] || 0), 0);
  if (serv >= 0.5) { segs.push({k: "serv", n: "Servicios de la fábrica", v: serv, c: "#6f7ca8", ic: "🛠️"}); suma += serv; }
  const otros = [...(d.otros || [])].sort((a, b) => (b[k] || 0) - (a[k] || 0));
  const ot = otros.reduce((s, x) => s + (x[k] || 0), 0);
  if (ot >= 0.5) { segs.push({k: "otros", n: `Otros programas (${otros.filter(x => (x[k] || 0) >= 0.5).slice(0, 3).map(x => x.nombre).join(", ")})`, v: ot, c: "#a3a9c9", ic: "🪟"}); suma += ot; }
  const escala = suma > tot && suma > 0 ? tot / suma : 1;   // pmon suma por proceso y puede pasar del total
  segs.forEach(s => s.v *= escala);
  const resto = Math.max(0, tot - suma * escala);
  if (resto >= 1) segs.push({k: "resto", n: k === "cpu" ? "Windows y lo demás" : "Sin atribuir", v: resto, c: null, gris: true, ic: "·"});
  segs.push({k: "libre", n: "Libre", v: Math.max(0, 100 - tot), c: "transparent", libre: true});
  const bar = $("mq-rep-" + k);
  sync(bar, segs, s => s.k, () => { const e = document.createElement("div"); e.className = "sg"; return e; }, (e, s) => {
    e.style.width = s.v.toFixed(2) + "%";
    if (s.c && !s.gris) e.style.backgroundColor = s.c;
    e.classList.toggle("act", !!s.act && !RM);
    e.classList.toggle("gris", !!s.gris);
    e.title = `${s.n}: ${Math.round(s.v)} %`;
    set(e, null, s.libre ? "" : (s.v >= 7 ? `${s.ic || ""} ${Math.round(s.v)}%` : ""));
  });
  html($("mq-ley-" + k), null, segs.filter(s => !s.libre).map(s => `<span><i style="background:${s.c || "color-mix(in srgb,var(--mut) 45%,transparent)"}"></i>${esc(s.n)} <b>${Math.round(s.v)} %</b></span>`).join("") +
    `<span style="color:var(--mut)"><i style="background:var(--panel2);border:1px solid var(--line)"></i>libre ${Math.round(Math.max(0, 100 - tot))} %</span>`);
}

function trabajos(d) {
  const tr = d.trabajos || [];
  set($("mq-nt"), null, String(tr.length));
  const toc = $("mq-toc"), noc = (d.trab_ocultos || []).length;   // 18-dic: trabajos escondidos con 🙈
  if (toc) { toc.hidden = !noc; toc.textContent = `👁 ${noc} oculto${noc === 1 ? "" : "s"}`;
    toc.title = "Mostrar otra vez: " + (d.trab_ocultos || []).map(x => x.etiqueta).join(", ");
    if (!toc._on) { toc._on = 1; toc.addEventListener("click", () => { const b = document.createElement("button"); b.dataset.a = "mostrar_trab"; b.dataset.ids = "todos"; accionMq(b); }); } }
  const cont = $("mq-trab");
  let v = cont.querySelector(".mq-vacio");
  if (!tr.length && !v) { v = document.createElement("div"); v.className = "mq-vacio"; v.innerHTML = `<span class="z">😴</span><br>Nada de la fábrica corriendo ahora.`; }
  sync(cont, tr, j => j.id, j => {
    const e = document.createElement("article");
    e.className = "mq-job";
    e.innerHTML = `<div class="mq-ico"><svg viewBox="0 0 52 52"><circle class="halo" cx="26" cy="26" r="21"/><circle class="orb" cx="26" cy="26" r="24"/></svg><span></span></div>
      <div><div class="mq-jt"><b class="et"></b><span class="mq-res"></span><span class="sub"></span></div><div class="mq-jv"></div>
      <div class="mq-bar"><i></i></div><div class="mq-jm"><span class="ll"></span><span class="fa"></span><span class="te"></span><span class="fu"></span></div>
      <div class="mq-jd"></div><div class="mq-jr"></div><div class="mq-acc"></div></div>`;
    return e;
  }, (e, j) => {
    e.style.setProperty("--c", col(j.tipo));
    e._j = j;
    e.classList.toggle("gpu", j.recurso === "gpu");
    e.classList.toggle("est", !!j.estimado);
    e.classList.toggle("exc", !!j.excedido);
    set(e, ".mq-ico span", j.icono);
    set(e, ".et", j.etiqueta + (j.miembros > 1 ? ` ×${j.miembros}` : ""));
    const r = e.querySelector(".mq-res"); r.className = "mq-res " + j.recurso; set(r, null, REC[j.recurso] || "");
    set(e, ".sub", j.sub || "");
    html(e, ".mq-jv", vidTxt(j) + (j.en_turno ? ` · <span title="lo lanzó turno.py">en turno</span>` : "") +
      (j.pausado ? ` · <b>⏸ en pausa</b>` : "") + (j.prio ? ` · <b style="color:#d97757">⚡ con prioridad</b>` : ""));
    e.classList.toggle("pausado", !!j.pausado);
    html(e, ".mq-acc", botones(j));
    set(e, ".mq-jd", j.detalle || "");
    const fu = e.querySelector(".fu");
    fu.className = "fu " + (j.fuente || "");
    set(fu, null, j.fuente === "medido" ? "medido" : j.fuente === "historial" ? `≈ según ${j.n} ${j.n === 1 ? "vez" : "veces"}` : "a ojo");
    fu.title = j.fuente === "medido" ? "Avance real que mide el panel (segmentos, frases)" : j.fuente === "historial" ? `Lo típico: ${reloj(j.tipico)}` : "Aún no hay historial de este tipo de trabajo: valor aproximado";
    html(e, ".mq-jr", `<span>CPU <u><i style="width:${Math.min(100, j.cpu * 2)}%;background:${tono(j.cpu * 2)}"></i></u> ${j.cpu} %</span>` +
      `<span>GPU <u><i style="width:${Math.min(100, j.gpu)}%;background:${tono(j.gpu)}"></i></u> ${j.gpu} %</span><span>RAM ${gb(j.ram)}</span>` +
      (j.n_proc > 1 ? `<span>${j.n_proc} procesos</span>` : ""));
    relojJob(e);
  }, e => {                                              // terminó: palomita, chispas y se pliega
    const j = e._j || {};
    const n = 10, ch = Array.from({length: n}, (_, i) => { const a = i / n * Math.PI * 2; return `<i class="p" style="--dx:${Math.cos(a) * 60}px;--dy:${Math.sin(a) * 30}px"></i>`; }).join("");
    const capa = document.createElement("div");
    capa.className = "mq-hecho";
    capa.innerHTML = `<svg viewBox="0 0 30 30"><path d="M6 15.5l6 6L24 9"/></svg>${ch}<span>Terminó ${esc(j.etiqueta || "")} · ${reloj(ahora() - (j.ini || ahora()))}</span>`;
    e.appendChild(capa);
    requestAnimationFrame(() => e.classList.add("listo"));
    setTimeout(() => e.remove(), 3000);
  });
  if (!tr.length && v && !v.parentNode) cont.appendChild(v);
  else if (tr.length && v && v.parentNode) v.remove();
}
function relojJob(e) {                                   // lo que cambia cada segundo, sin repintar la tarjeta
  const j = e._j;
  if (!j) return;
  const t = ahora(), lleva = t - j.ini;
  let pr = j.progreso;
  if (j.estimado && j.tipico) pr = Math.min(0.97, lleva / j.tipico);
  const i = e.querySelector(".mq-bar>i");
  const w = (j.excedido ? 100 : Math.round((pr || 0) * 1000) / 10) + "%";
  if (i.style.width !== w) i.style.width = w;
  html(e, ".ll", `lleva <b>${reloj(lleva)}</b>`);
  if (j.excedido) {
    html(e, ".fa", `tarda más de lo normal <b>+${corto(lleva - (j.tipico || 0))}</b>`);
    html(e, ".te", `lo típico: ${reloj(j.tipico)}`);
  } else if (j.eta_fin) {
    html(e, ".fa", `faltan ≈ <b>${reloj(j.eta_fin - t)}</b>`);
    html(e, ".te", `termina <b>${hhmm(j.eta_fin)}</b>`);
  } else {
    html(e, ".fa", pr != null ? `<b>${Math.round(pr * 100)} %</b>` : "");
    html(e, ".te", "");
  }
}

function cola(d) {
  const co = d.cola || [];
  set($("mq-nc"), null, String(co.length));
  html($("mq-fin"), null, co.length ? `<em>La cola termina ≈</em> <b>${hhmm(d.fin_todo)}</b> <em>· ${enCuanto(d.fin_todo)}</em>` :
    ((d.trabajos || []).length ? `<em>Nadie espera turno. Lo que corre termina ≈</em> <b>${hhmm(d.fin_todo)}</b>` : `<em>Nadie espera turno</em> ✨`));
  const cont = $("mq-cola");
  sync(cont, agrupar(co), g => g.k, () => {
    const e = document.createElement("div");
    e.className = "mq-q";
    e.innerHTML = `<span class="num"></span><div class="ic"></div><div><div class="t1"><b class="et"></b><span class="mq-res"></span><span class="mq-np" hidden></span></div>
      <div class="t2"></div><div class="mq-pasos" hidden></div><div class="t3"></div><div class="t4"></div>
      <details class="mq-det" hidden><summary></summary><ol></ol></details></div>`;
    return e;
  }, (e, g) => {
    const c = g.items[0], z = g.items[g.items.length - 1], varios = g.items.length > 1;
    e.style.setProperty("--c", col(c.tipo));
    e._c = g;
    set(e, ".ic", c.icono);
    set(e, ".et", g.etiqueta);
    const r = e.querySelector(".mq-res"); r.className = "mq-res " + (g.gpu ? "gpu" : "cpu"); set(r, null, g.gpu ? "GPU" : "CPU");
    const np = e.querySelector(".mq-np"); np.hidden = !varios; set(np, null, `${g.items.length} pasos`);
    const [x, tot] = pasoDe(c), [y] = pasoDe(z);
    const subs = varios ? (c.sub && z.sub ? ` · ${esc(c.sub)} → ${esc(z.sub)}` : "") : (c.sub ? ` · ${esc(c.sub)}` : "");
    const rango = !tot ? "" : (varios ? `pasos ${x}–${y} de ${tot}` : `paso ${x} de ${tot}`);
    html(e, ".t2", vidTxt(c) + subs + (rango ? ` · <span class="paso">${rango}</span>` : ""));
    const pb = e.querySelector(".mq-pasos"); pb.hidden = !varios;
    if (varios) {                                        // un segmento por paso del turno: los de antes ya pasaron, el siguiente late
      const n = Math.min(60, tot || g.items.length), a = (x || 1) - 1;
      html(pb, null, Array.from({length: n}, (_, i) => `<i class="${i < a ? "h" : (i === a ? "s" : "")}"></i>`).join(""));
      pb.title = a ? `${a} de ${tot} pasos ya corrieron o están corriendo` : "ninguno ha corrido todavía";
    }
    const w = c.espera_a ? `espera a ${c.espera_a.icono || ""} ${esc(c.espera_a.etiqueta || "")}${c.espera_a.video ? " · " + esc(c.espera_a.video) : ""}` : "";
    html(e, ".t4", `⏳ ${esc(c.motivo)}${w ? ": " + w : ""}${c.espera_desde ? ` · esperando desde ${hhmm(c.espera_desde)}` : ""}`);
    const det = e.querySelector(".mq-det"); det.hidden = !varios;
    if (varios) {                                        // la lista vive dentro del <details>: abierto o cerrado, se conserva entre lecturas
      const mezcla = new Set(g.items.map(i => i.etiqueta)).size > 1;
      set(det, "summary", `ver los ${g.items.length} pasos`);
      html(det, "ol", g.items.map(i => `<li><b>${pasoDe(i)[0] || ""}</b><span>${mezcla ? `${i.icono} ${esc(i.etiqueta)}${i.sub ? " · " : ""}` : ""}${esc(i.sub || (mezcla ? "" : i.etiqueta))}</span>` +
        `<em>${hhmm(i.ini)} → ${hhmm(i.fin)}</em></li>`).join(""));
    }
    relojCola(e);
  });
  [...cont.children].forEach((e, i) => set(e, ".num", String(i + 1)));
}
const pasoDe = c => { const m = /(\d+)\s*de\s*(\d+)/.exec(c.paso || ""); return m ? [+m[1], +m[2]] : [0, 0]; };
function agrupar(co) {                                   // pasos SEGUIDOS de un mismo turno → una tarjeta (4-dic-2026, pedido del usuario)
  const out = [], veces = new Map();
  for (const c of co) {
    const t = c.id.includes(":") ? c.id.slice(0, c.id.lastIndexOf(":")) : c.id;   // id = «<turno>:<índice del comando>»
    const g = out[out.length - 1];
    if (g && g.turno === t) { g.items.push(c); continue; }
    const v = veces.get(t) || 0;                         // el mismo turno partido en dos tramos (raro): dos tarjetas
    veces.set(t, v + 1);
    out.push({turno: t, k: v ? `${t}#${v}` : t, items: [c]});
  }
  for (const g of out) {
    const it = g.items, a = it[0], z = it[it.length - 1], ets = [...new Set(it.map(c => c.etiqueta))];
    Object.assign(g, {ini: a.ini, fin: z.fin, dur: it.reduce((s, c) => s + (c.dur || 0), 0), gpu: it.some(c => c.gpu), n: a.n,
      fuente: it.some(c => c.fuente === "a_ojo") ? "a_ojo" : (it.every(c => c.fuente === "historial") ? "historial" : a.fuente),
      etiqueta: ets.length === 1 ? ets[0] : (ets.length <= 3 ? ets.join(" → ") : `${ets[0]} → ${ets[1]} → …`)});
  }
  return out;
}
function relojCola(e) {
  const c = e._c;
  if (!c) return;
  const ojo = c.fuente === "a_ojo" ? `<span class="ojo" title="Aún no hay historial de este tipo de trabajo">a ojo</span>` : (c.fuente === "historial" ? `<span class="ojo" title="Mediana de ${c.n} veces anteriores">≈ ${c.n}×</span>` : "");
  const k = c.items ? c.items.length : 1;
  const dura = k > 1 ? `${k} pasos ≈ <b>${corto(c.dur)}</b> <span class="paso">(≈ ${corto(c.dur / k)} c/u)</span>` : `dura ≈ <b>${corto(c.dur)}</b>`;
  html(e, ".t3", `empieza ≈ <b>${hhmm(c.ini)}</b> (${enCuanto(c.ini)}) · ${dura} · termina ≈ <b>${hhmm(c.fin)}</b>${ojo}`);
}

// ================================================================ sesiones de Claude (4-dic-2026)
const tok = n => n >= 1e9 ? (n / 1e9).toFixed(2) + " G" : n >= 1e6 ? (n / 1e6).toFixed(n >= 1e8 ? 0 : n >= 1e7 ? 1 : 2) + " M" : n >= 1000 ? Math.round(n / 1000) + " k" : String(n || 0);
const COMPACTA = 350000;                                 // Claude Code compacta el hilo a los 350 mil (CLAUDE.md, 26-nov)
const ICH = {Bash: "💻", PowerShell: "💻", Read: "📖", Edit: "✏️", Write: "📝", NotebookEdit: "📝", Grep: "🔎", Glob: "🔎", Agent: "🧑‍🚀",
  Workflow: "🧑‍🚀", WebSearch: "🌐", WebFetch: "🌐", ToolSearch: "🧰", Skill: "✨", SendMessage: "📨", start_session: "🚀", AskUserQuestion: "❓",
  Monitor: "👀", aviso: "🔔", SendUserFile: "📤", computer: "🧭", navigate: "🧭", javascript_tool: "🧭", find: "🧭", read_page: "🧭",
  browser_batch: "🧭", get_page_text: "🧭", preview_start: "🧭", TaskStop: "⏹️", ScheduleWakeup: "⏰"};
const ich = n => ICH[n] || (/^(publish|edit_version|read_artifact)/.test(n) ? "🖼️" : /^(list_|get_|read_|search)/.test(n) ? "🔍" : "🔧");
M.clModo = (() => { try { return localStorage.getItem("mqSesModo") || (localStorage.getItem("mqSesDet") === "0" ? "compacta" : "detallada"); } catch (e) { return "detallada"; } })();
const haceTxt = t => t ? "hace " + corto(Math.max(0, ahora() - t)) : "";
const busyDe = s => s.estado === "busy";
const preguntaDe = s => !busyDe(s) && s.recap && s.recap[1] && s.recap[2] >= (s.turno_ini || 0) - 5;
const planViejo = s => !!(s && s.plan && s.plan.length && s.recap && s.recap[2] > (s.plan_t || 0) + 1);   // lista de un turno ya cerrado
function pasoPlan(p) {
  if (!p || !p.length) return null;
  const k = p.findIndex(x => x[1] === "in_progress"), hechos = p.filter(x => x[1] === "completed").length;
  return {k, hechos, n: p.length, txt: k >= 0 ? p[k][0] : (hechos === p.length ? "todo hecho" : p.find(x => x[1] === "pending")?.[0] || "")};
}
function sesiones(d) {
  const todas = d.claude || [], nOc = todas.filter(s => s.oculta).length;
  const ss = M.verOc ? todas : todas.filter(s => !s.oculta);
  const modo = M.clModo, det = modo !== "compacta";
  const viva = s => busyDe(s) || (s.lanzo || []).length || s.cpu >= 5;
  const orden = (a, b) => busyDe(b) - busyDe(a) || (busyDe(a) ? (a.turno_ini || 0) - (b.turno_ini || 0) : 0) ||   // orden quieto: no saltan
    (!!preguntaDe(b)) - (!!preguntaDe(a)) || viva(b) - viva(a) || (b.desde_estado || 0) - (a.desde_estado || 0);
  const vivas = ss.filter(viva).sort((a, b) => busyDe(b) - busyDe(a) || (a.turno_ini || 0) - (b.turno_ini || 0));
  const quietas = ss.filter(s => !viva(s)).sort((a, b) => (b.desde_estado || 0) - (a.desde_estado || 0));
  const tarjetas = modo === "visual" ? [] : det ? [...ss].sort(orden) : vivas;
  const nb = ss.filter(busyDe).length, np = ss.filter(preguntaDe).length, ram = ss.reduce((x, s) => x + (s.ram || 0), 0);
  set($("mq-ncl"), null, String(ss.length));
  set($("mq-cl-res"), null, ss.length ? `${nb} trabajando${np ? ` · ${np} con pregunta para ti` : ""} · ${ss.length - nb} en reposo · ${gb(ram)} de RAM entre todas` : "");
  const sec = $("mq-cl").closest(".mq-cl");
  sec.classList.toggle("detallada", det);   // «det» NO: panel.html ya la usa con display:none
  sec.classList.toggle("visual", modo === "visual");
  vista.querySelectorAll("[data-clm]").forEach(b => b.classList.toggle("on", b.dataset.clm === modo));
  const nl = limpiables().length, bl = vista.querySelector("[data-cll]"), bv = vista.querySelector("[data-clv]");
  set(bl, null, nl ? `🧹 Limpiar ${nl}` : "🧹 Limpiar");
  bl.disabled = !nl;
  const nt = todasQuietas().length, bt = vista.querySelector("[data-clt]");
  set(bt, null, nt ? `🧽 Limpiar todas (${nt})` : "🧽 Limpiar todas");
  bt.disabled = !nt;
  bv.hidden = !nOc;
  bv.classList.toggle("on", !!M.verOc);
  set(bv, null, M.verOc ? `🙈 Esconder ${nOc} ocultas` : `👁 ${nOc} oculta${nOc > 1 ? "s" : ""}`);
  if (modo === "visual") {
    pintaVis(d, [...ss].sort(orden));
    if (!M.visD || Date.now() - M.visT > 15000) pideVis();
    visAutoToca();
  } else $("mq-cl-vis").hidden = true;
  const cont = $("mq-cl");
  sync(cont, tarjetas, s => s.id, () => {
    const e = document.createElement("article");
    e.className = "mq-se";
    e.innerHTML = `<div class="c1"><span class="bot">🤖</span><span class="nom"></span><span class="rel"></span><button class="oc" data-oc="1"></button></div><div class="c2"></div>
      <div class="hace"></div><div class="pl xd"></div><div class="cv xd"><div class="pd"></div><div class="dj"></div><div class="pn"></div></div>
      <div class="rc xd"></div><div class="ac xd"></div><div class="num"></div><div class="lz"></div><div class="tn"></div>
      <div class="pie xd"><button data-ses="1">Ver todo ›</button></div>`;
    return e;
  }, (e, s) => {
    e._s = s;
    const busy = busyDe(s), preg = preguntaDe(s);
    e.classList.toggle("busy", busy);
    e.classList.toggle("quieta", !viva(s));
    e.classList.toggle("pregunta", !!preg);
    e.classList.toggle("oculta", !!s.oculta);
    const ocb = e.querySelector(".c1 .oc");
    ocb.dataset.oc = s.oculta ? "m" : "1";
    set(ocb, null, s.oculta ? "👁" : "🙈");
    ocb.title = s.oculta ? "Mostrar otra vez en el panel" : "Ocultar del panel (no la cierra; si se mueve, vuelve a salir sola)";
    e.querySelector(".bot").style.animationPlayState = busy ? "running" : "paused";
    set(e, ".nom", s.nombre);
    e.querySelector(".nom").title = s.nombre;
    html(e, ".c2", [s.carpeta && s.carpeta !== "FabricaAnimaciones" ? `📁 ${esc(s.carpeta)}` : "", s.modelo ? esc(s.modelo.replace(/^claude-/, "")) : "",
      s.inicio ? `abierta desde ${new Date(s.inicio * 1000).toLocaleString("es-MX", {weekday: "short", hour: "2-digit", minute: "2-digit", hour12: false})}` : ""].filter(Boolean).join(" · "));
    const ctx = s.ctx || 0, pc = Math.min(100, ctx / COMPACTA * 100);
    html(e, ".num", `<div title="Desde tu último mensaje"><b class="tt"></b><small>${busy ? "turno en curso" : "último turno"}</small></div>` +
      `<div title="Herramientas que usó en el turno"><b>${s.herr || 0}</b><small>herramientas</small></div>` +
      `<div title="Todo lo que procesó en el turno (la caché leída incluida) · escribió y pensó ${tok(s.salida)}"><b>${tok(s.tok)}</b><small>tokens del turno</small></div>` +
      `<div title="Tokens de esta sesión y sus subagentes en los últimos 60 minutos"><b>${s.tok_h != null ? tok(s.tok_h) : "–"}</b><small>última hora</small></div>` +
      `<div title="Contexto: lo que carga en cada respuesta. A los ${tok(COMPACTA)} se compacta solo"><b>${tok(ctx)}</b><small>contexto</small><div class="ctx"><i style="width:${pc.toFixed(1)}%;background:${tono(pc)}"></i></div></div>`);
    const lz = (s.lanzo || []).map(x => `<span title="${x.cpu} % CPU · ${x.gpu} % GPU">${x.icono} ${esc(x.etiqueta || "")}${x.video ? " · " + esc(x.video) : ""}${x.cpu >= 1 ? ` <b>${Math.round(x.cpu)} %</b>` : ""}</span>`).join("");
    html(e, ".lz", (lz ? `<span style="border:0;background:none;padding-left:0;color:var(--mut)">Lanzó:</span>${lz}` : "") +
      `<span style="border:0;background:none;color:var(--mut)">CPU ${s.cpu} % · RAM ${gb(s.ram)} · ${s.n_proc} proc.</span>`);
    const tn = [...(s.turnos || []).map(t => ({d: t[1] - t[0], ini: t[0], herr: t[3], sal: t[2], tk: t[4]}))];
    if (busy && s.turno_ini) tn.push({d: ahora() - s.turno_ini, ini: s.turno_ini, herr: s.herr, sal: s.salida, tk: s.tok, ya: true});
    const mx = Math.max(60, ...tn.map(t => t.d));
    const med = tn.filter(t => !t.ya).map(t => t.d).sort((a, b) => a - b);
    html(e, ".tn", tn.map(t => `<i class="${t.ya ? "ya" : ""}" style="height:${Math.max(12, t.d / mx * 100).toFixed(0)}%" title="${hhmm(t.ini)} · ${reloj(t.d)} · ${t.herr} herramientas · ${t.tk != null ? tok(t.tk) + " tokens · " : ""}escribió ${tok(t.sal)}${t.ya ? " (en curso)" : ""}"></i>`).join("") +
      (med.length ? `<em>turnos recientes · el típico dura ${corto(med[Math.floor(med.length / 2)])}</em>` : ""));
    if (det) detalleTarjeta(e, s, busy, preg);
    relojSes(e);
  }, el => setTimeout(() => el.remove(), 450));
  html($("mq-cl-q"), null, det ? "" : quietas.map(s => `<span class="q" title="${esc(s.nombre)} · ${s.n_proc} procesos · contexto ${tok(s.ctx)}">💤 <b>${esc(s.nombre)}</b> · ${s.desde_estado ? "en reposo hace " + corto(ahora() - s.desde_estado) : "en reposo"} · ${gb(s.ram)}</span>`).join(""));
  if (M.sd) cajon();
}
function nuevo(el, clave) {                               // cambió el texto: entra con una animación
  if (el._k === clave) return false;
  const antes = el._k !== undefined;
  el._k = clave;
  if (antes && !RM) { el.classList.remove("nuevo"); void el.offsetWidth; el.classList.add("nuevo"); }
  return true;
}
function detalleTarjeta(e, s, busy, preg) {
  const pp = pasoPlan(s.plan);
  html(e, ".pl", pp ? `<div class="plb">${s.plan.map(p => `<i class="${p[1] === "completed" ? "c" : p[1] === "in_progress" ? "p" : ""}" title="${esc(p[0])}"></i>`).join("")}</div>` +
    `<div class="plt"><b>${pp.k >= 0 ? `Paso ${pp.k + 1}/${pp.n}` : `${pp.hechos}/${pp.n}`}</b><span title="${esc(pp.txt)}">${esc(pp.txt)}</span></div>` : "");
  e.querySelector(".pl").classList.toggle("viejo", planViejo(s));
  e.querySelector(".pl").title = planViejo(s) ? "Lista de un turno que ya cerró: la sesión no la ha vuelto a actualizar y puede no estar al día" : "";
  const pd = e.querySelector(".pd"), dj = e.querySelector(".dj"), pn = e.querySelector(".pn");
  pd.hidden = !s.pidio;
  if (s.pidio) html(pd, null, `<b>🗣 Tú</b><span>${esc(s.pidio[0])} <em data-hace="${s.pidio[1]}" style="font-style:normal;opacity:.75"></em></span>`);
  const pensando = busy && s.penso && (!s.dijo || s.penso[1] > s.dijo[1]) && (!s.ahora_h || s.penso[1] >= s.ahora_h[2]);
  dj.hidden = !s.dijo;
  if (s.dijo && nuevo(dj, s.dijo[1] + s.dijo[0].length))
    html(dj, null, `<div class="eti">💬 Claude dijo <em data-hace="${s.dijo[1]}"></em></div><div class="tx">${esc(s.dijo[0])}</div>`);
  pn.hidden = !s.penso;
  if (s.penso && nuevo(pn, s.penso[1] + (pensando ? "p" : "")))
    html(pn, null, `<div class="eti">💭 ${pensando ? `<span class="mq-puntos">pensando</span>` : "pensó"} <em data-hace="${s.penso[1]}"></em></div><div class="tx">${esc(s.penso[0])}</div>`);
  const rc = e.querySelector(".rc"), verRc = !busy && s.recap && s.recap[2] >= (s.turno_ini || 0) - 5;
  rc.hidden = !verRc;
  if (verRc) html(rc, null, `<b>✅ Cerró el turno:</b> ${esc(s.recap[0])}${preg ? `<div class="q">Te pregunta: ${esc(s.recap[1])}</div>` : ""}`);
  const ac = (s.act || []).slice().reverse();
  html(e, ".ac", ac.map(a => `<span title="${esc(a[0])} · ${esc(a[1] || "")} · ${hhmm(a[2])}">${ich(a[0])} ${esc(a[1] || a[0])}<small data-hace="${a[2]}"></small></span>`).join(""));
}
function relojSes(e) {
  const s = e._s;
  if (!s) return;
  const busy = busyDe(s), t = ahora(), preg = preguntaDe(s);
  const rel = e.querySelector(".rel");
  set(rel, null, busy ? (s.turno_ini ? "trabajando " + reloj(t - s.turno_ini) : "trabajando") : preg ? "❓ te espera" : (e.classList.contains("quieta") && s.desde_estado ? "💤 " + corto(t - s.desde_estado) : "esperando"));
  rel.classList.toggle("esp", !!preg);
  rel.classList.toggle("rep", !busy && !preg);
  set(e, ".tt", s.turno_ini ? reloj((busy ? t : (s.ult || t)) - s.turno_ini) : "—");
  const h = s.ahora_h;
  html(e, ".hace", h ? `<i>${ich(h[0])} ${esc(h[0])}</i><span>${esc(h[1] || (busy ? "trabajando…" : ""))}</span><span style="flex:none;color:var(--mut)">· hace ${corto(t - h[2])}</span>` :
    `<span style="color:var(--mut)">${busy ? "pensando…" : "sin herramientas en este turno"}</span>`);
  e.querySelectorAll("[data-hace]").forEach(x => set(x, null, (x.tagName === "SMALL" ? "" : "· ") + haceTxt(+x.dataset.hace)));
}


// ---------------------------------------------------------------- ocultar sesiones (4-dic-2026): no las cierra, vuelven solas si se mueven
async function postMq(ruta, body) {
  const r = await fetch(ruta, {method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify(body)});
  return r.json();
}
const limpiables = () => (M.d && M.d.claude || []).filter(s => !s.oculta && !busyDe(s) && !preguntaDe(s) && !(s.lanzo || []).length &&
  !(s.plan || []).some(p => p[1] === "in_progress"));
async function ocultarSes(ids, accion) {
  try { const d = await postMq("/api/v2/maquina/ocultar", {accion, ids}); aviso(d.msg || "Hecho"); }
  catch (e) { aviso("No se pudo: " + e.message); }
  pedir();
}
function limpiar() {
  const ls = limpiables();
  if (!ls.length) { aviso("No hay qué limpiar: las que se ven trabajan, te esperan o tienen algo a medias"); return; }
  ocultarSes(ls.map(s => s.id), "ocultar");
}
// «🧽 Limpiar todas» (10-dic-2026, pedido del usuario): esconde todas las que no trabajan ahora; las activas se quedan y
// las escondidas vuelven solas en cuanto trabajan o escriben algo (maquina._ocultas_aplicar)
const todasQuietas = () => (M.d && M.d.claude || []).filter(s => !s.oculta && !busyDe(s));
function limpiarTodas() {
  const ls = todasQuietas();
  if (!ls.length) { aviso("Todas las que se ven están trabajando: no hay qué esconder"); return; }
  ocultarSes(ls.map(s => s.id), "ocultar");
}

// ---------------------------------------------------------------- vista «✨ Visual» (4-dic-2026): resumen digerible hecho por Claude a pedido
M.visD = null; M.visT = 0; M.visVisto = null;
M.visSon = (() => { try { return localStorage.getItem("mqVisSon") !== "0"; } catch (e) { return true; } })();
M.visAuto = (() => { try { return localStorage.getItem("mqVisAuto") !== "0"; } catch (e) { return true; } })();   // 4-dic: cada 2 min
M.visAutoT = 0;
const VIS_CADA = 120000;
function visUltima() { return Math.max(0, ...Object.values((M.visD && M.visD.datos) || {}).map(x => (x.t || 0) * 1000)); }
function visAutoToca() {                                    // solo con la vista Visual en pantalla y sin otra tanda corriendo
  if (!M.visAuto || !M.visD || M.visD.gen || document.hidden || !M.vis || M.clModo !== "visual") return;
  if (Date.now() - Math.max(visUltima(), M.visAutoT) < VIS_CADA) return;
  M.visAutoT = Date.now();
  generarVis(false, true);
}
let AC = null;
function ac() {
  try {
    if (!AC) AC = new (window.AudioContext || window.webkitAudioContext)();
    if (AC.state === "suspended") AC.resume();
  } catch (e) { AC = null; }
  return AC;
}
function nota(semi, vol = .16, dur = .6, cuando = 0) {        // una campanita (do5 + semitonos), con un armónico suave
  const c = ac();
  if (!c) return;
  const t = c.currentTime + cuando, f = 523.25 * Math.pow(2, semi / 12);
  [[1, "sine", vol], [2.005, "triangle", vol * .22], [3.01, "sine", vol * .08]].forEach(([m, tipo, v]) => {
    const o = c.createOscillator(), g = c.createGain();
    o.type = tipo; o.frequency.value = f * m;
    g.gain.setValueAtTime(0, t);
    g.gain.linearRampToValueAtTime(v, t + .012);
    g.gain.exponentialRampToValueAtTime(.0001, t + dur);
    o.connect(g).connect(c.destination);
    o.start(t); o.stop(t + dur + .05);
  });
}
const ESCALA = [0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24];
function ding(i) { const s = ESCALA[i % ESCALA.length]; nota(s, .15, .7); nota(s + 7, .05, .5, .07); }
function tada() { [0, 4, 7, 12, 16].forEach((s, k) => nota(s, .13, 1.1, k * .085)); }
function chispas(el) {
  if (RM) return;
  const c = getComputedStyle(el).getPropertyValue("--c").trim() || "#d97757";
  for (let n = 0; n < 14; n++) {
    const s = document.createElement("i"), a = n / 14 * Math.PI * 2, r = 45 + Math.random() * 60;
    s.className = "mq-chispa";
    s.style.cssText = `left:38px;top:36px;background:${n % 3 ? c : "#fff"};--dx:${(Math.cos(a) * r).toFixed(0)}px;--dy:${(Math.sin(a) * r).toFixed(0)}px`;
    el.appendChild(s);
    setTimeout(() => s.remove(), 950);
  }
}
async function pideVis() {
  if (M.visVuelo) return;
  M.visVuelo = true;
  try {
    const r = await fetch("/api/v2/maquina/visual", {cache: "no-store"});
    llegaVis(await r.json());
  } catch (e) { /* la siguiente lectura lo intenta otra vez */ }
  M.visVuelo = false;
  M.visT = Date.now();
}
function llegaVis(d) {
  const visto = new Map(Object.entries(d.datos || {}).map(([k, v]) => [k, v.t]));
  const nuevos = [];
  if (M.visVisto) for (const [k, t] of visto) if (!M.visVisto.has(k) || M.visVisto.get(k) < t) nuevos.push(k);
  M.visVisto = visto;
  const acabo = M.visD && M.visD.gen && !d.gen;
  M.visD = d;
  if (M.d && M.clModo === "visual") pintaVis(M.d, M.visLista || []);
  nuevos.forEach((k, i) => setTimeout(() => celebra(k, Math.max(0, (d.hechos || []).indexOf(k))), i * 220));
  if (acabo) {
    const ne = Object.keys(d.errores || {}).length;
    setTimeout(() => { if (M.visSon) tada(); aviso(`Listo: ${(d.hechos || []).length - ne} sesiones resumidas${ne ? ` · ${ne} fallaron` : ""}`); }, nuevos.length * 220 + 350);
  }
  if (d.gen) setTimeout(pideVis, 1000);                   // mientras genera: cada segundo, para que lleguen una por una
}
function celebra(k, i) {
  const el = [...vista.querySelectorAll(".mq-vt")].find(x => x.dataset.k === k);
  if (!el) return;
  el.classList.remove("llega"); void el.offsetWidth; el.classList.add("llega");
  if (M.visSon) ding(i);
  chispas(el);
}
async function generarVis(todas, auto) {
  if (!auto) ac();                                         // el clic desbloquea el sonido del navegador
  try {
    const d = await postMq("/api/v2/maquina/visual", {todas, auto: !!auto});
    if (!auto || d.n) aviso(auto ? `⏱ Auto: ${d.msg}` : (d.msg || "Hecho"));
    if (d.ok && d.n && M.visSon) { nota(-5, .1, .35); nota(0, .1, .5, .12); }
  } catch (e) { aviso("No se pudo: " + e.message); }
  pideVis();
}
function pintaVis(d, lista) {
  M.visLista = lista;
  const box = $("mq-cl-vis");
  box.hidden = false;
  if (!box._ok) {
    box.innerHTML = `<div class="mq-vis-bar"><button class="gen" data-vis="1"></button>
      <button class="sec" data-vis="todas" title="Volver a resumir TODAS, aunque no tengan novedades">↻ Todas</button>
      <button class="sec" data-visauto="1" title="Cada 2 minutos vuelve a resumir SOLO las sesiones que cambiaron, y solo mientras esta vista está en pantalla (Haiku: ~13 mil tokens por sesión)"></button>
      <button class="sec" data-visson="1" title="Sonido al llegar cada resumen"></button><span class="info"></span></div>
      <div class="mq-vis-prog"><i></i></div><div class="mq-vis-grid"></div>`;
    box._ok = true;
  }
  const v = M.visD || {datos: {}, cola: [], hechos: [], errores: {}}, gen = !!v.gen, datos = v.datos || {};
  const hay = Object.keys(datos).length, nov = lista.filter(s => !datos[s.id] || datos[s.id].novedades).length;
  const btn = box.querySelector(".gen");
  set(btn, null, gen ? `⏳ Claude va en ${v.hechos.length} de ${v.cola.length}…` : hay ? "✨ Actualizar con Claude" : "✨ Generar con Claude");
  btn.disabled = gen;
  btn.title = "Claude (Haiku) lee cada sesión con novedades y la resume en sencillo; solo corre cuando oprimes";
  box.querySelector('[data-vis="todas"]').hidden = gen || !hay;
  set(box.querySelector("[data-visson]"), null, M.visSon ? "🔊" : "🔇");
  const ba = box.querySelector("[data-visauto]");
  ba.classList.toggle("on", M.visAuto);
  const falta = Math.max(0, VIS_CADA - (Date.now() - Math.max(visUltima(), M.visAutoT)));
  set(ba, null, M.visAuto ? (gen ? "⏱ Auto 2 min" : `⏱ Auto · ${reloj(falta / 1000)}`) : "⏱ Auto apagado");
  const ult = Math.max(0, ...Object.values(datos).map(x => x.t || 0));
  const ne = Object.keys(v.errores || {}).length;
  html(box, ".info", gen ? "Haiku lee cada sesión y la cuenta en sencillo; van llegando una por una." :
    ult ? `Generado <b>${haceTxt(ult)}</b> · <b>${nov}</b> con novedades desde entonces${ne ? ` · ${ne} fallaron la última vez` : ""}` :
    "Oprime el botón: Claude resume cada sesión (qué hace, cómo va, qué sigue y si te necesita).");
  const pr = box.querySelector(".mq-vis-prog");
  pr.style.display = gen ? "" : "none";
  pr.querySelector("i").style.width = gen && v.cola.length ? (v.hechos.length / v.cola.length * 100).toFixed(1) + "%" : "0";
  sync(box.querySelector(".mq-vis-grid"), lista, s => s.id, () => { const e = document.createElement("article"); e.className = "mq-vt"; return e; },
    (e, s) => tarjetaVis(e, s, datos[s.id], gen && v.cola.includes(s.id) && !v.hechos.includes(s.id)), el => setTimeout(() => el.remove(), 450));
}
function tarjetaVis(e, s, r, leyendo) {
  const busy = busyDe(s), preg = preguntaDe(s);
  e.classList.toggle("busy", busy);
  e.classList.toggle("vacio", !r && !leyendo);
  e.classList.toggle("leyendo", !!leyendo);
  e.classList.toggle("oculta", !!s.oculta);
  e.classList.toggle("hablando", M.hablaK === s.id);
  if (r) e.style.setProperty("--c", r.color); else e.style.removeProperty("--c");
  const est = busy ? "trabajando" : preg ? "te espera" : (r && r.estado && r.estado !== "trabajando" ? r.estado : "en reposo");   // lo vivo manda
  const ce = /espera/.test(est) ? "espera" : /atorad/.test(est) ? "atorada" : "";
  const ico = busy ? "⚙️" : ce === "espera" ? "🙋" : ce ? "⚠️" : /termin/.test(est) ? "🏁" : /pausa/.test(est) ? "⏸️" : "💤";
  const av = r ? r.avance : 0;
  html(e, null, `<span class="em">${esc(r ? r.emoji : leyendo ? "📖" : "🤖")}</span>` +
    (r ? `<div class="anr"><svg viewBox="0 0 60 60"><circle cx="30" cy="30" r="25" stroke="var(--line)"/><circle class="f" cx="30" cy="30" r="25" pathLength="100" stroke-dasharray="${av} 100"/></svg><b>${av}%</b></div>` : "") +
    `<div class="ti">${esc(r ? r.titulo : s.nombre)}</div><div class="nm">${esc(s.nombre)}${r && r.novedades ? `<span class="nov">● novedades</span>` : ""}</div>` +
    `<span class="es ${ce}">${ico} ${esc(est)}</span>` +
    (leyendo ? `<div class="rs">Claude está leyendo esta sesión…</div>` :
      r ? `<div class="rs">${esc(r.resumen)}</div>` + (r.logros && r.logros.length ? `<ul class="lg">${r.logros.map(x => `<li>${esc(x)}</li>`).join("")}</ul>` : "") +
        (r.siguiente ? `<div class="sg">Sigue: <b>${esc(r.siguiente)}</b></div>` : "") + (r.te_necesita && !busy ? `<div class="tnc">🙋 ${esc(r.te_necesita)}</div>` : "") :
      `<div class="rs" style="color:var(--mut)">Sin resumen todavía: oprime «✨ Generar con Claude».</div>`) +
    (busy ? `<i class="vivo"></i>` : "") +
    (leyendo ? "" : `<button class="hab" data-hab="1" title="${M.hablaK === s.id ? "Parar" : "Escuchar el resumen"}">${M.hablaK === s.id ? "⏹" : "🔈"}</button>`) +
    `<button class="oc" data-oc="${s.oculta ? "m" : "1"}" title="${s.oculta ? "Mostrar otra vez" : "Ocultar del panel (no la cierra; vuelve sola si se mueve)"}">${s.oculta ? "👁" : "🙈"}</button>`);
}


// ---------------------------------------------------------------- 🔈 escuchar el resumen de una tarjeta (4-dic-2026): voz GRATIS del navegador
// speechSynthesis = voces de Windows (Sabina, Raúl…), de Edge (Dalia/Jorge «Natural») o de Google en Chrome/Android. Cero créditos.
function vozEs() {
  const vs = (window.speechSynthesis && speechSynthesis.getVoices()) || [];
  const es = vs.filter(v => /^es\b|^es[-_]/i.test(v.lang));
  const nota = v => (/natural|online|neural/i.test(v.name) ? 40 : 0) + (/google/i.test(v.name) ? 25 : 0) +
    (/MX/i.test(v.lang) ? 15 : /US|419/i.test(v.lang) ? 10 : 0) + (v.localService ? 0 : 3);
  return es.sort((a, b) => nota(b) - nota(a))[0] || null;
}
if (window.speechSynthesis) speechSynthesis.onvoiceschanged = () => {};   // Chrome carga la lista tarde
const sinEmoji = t => String(t || "").replace(/[\p{Extended_Pictographic}\u{1F1E6}-\u{1F1FF}\uFE0F\u200D]/gu, "").replace(/\s+/g, " ").trim();
function textoVoz(s, r) {
  const busy = busyDe(s), preg = preguntaDe(s), partes = [];
  partes.push(`${r ? r.titulo : s.nombre}.`);
  partes.push(busy ? "Está trabajando ahora." : preg ? "Te está esperando." : r && r.estado ? `Estado: ${r.estado}.` : "");
  if (r) {
    partes.push(r.resumen);
    if (r.avance) partes.push(`Va en ${r.avance} por ciento.`);
    if (r.logros && r.logros.length) partes.push("Ya hizo: " + r.logros.join("; ") + ".");
    if (r.siguiente) partes.push(`Lo que sigue: ${r.siguiente}.`);
  }
  const pide = preg ? s.recap[1] : (r && r.te_necesita && !busy ? r.te_necesita : "");
  if (pide) partes.push(`Ojo, te necesita: ${pide}`);
  else if (!busy) partes.push("No espera nada de ti.");
  return sinEmoji(partes.filter(Boolean).join(" ").replace(/\.\./g, "."));
}
function marcaHabla(k) {
  M.hablaK = k;
  vista.querySelectorAll(".mq-vt").forEach(el => {
    const on = el.dataset.k === k;
    el.classList.toggle("hablando", on);
    const b = el.querySelector(".hab");
    if (b) { set(b, null, on ? "⏹" : "🔈"); b.title = on ? "Parar" : "Escuchar el resumen"; }
  });
}
function hablaVis(k) {
  if (!window.speechSynthesis) { aviso("Este navegador no tiene voz"); return; }
  const otra = M.hablaK !== k;
  speechSynthesis.cancel();
  marcaHabla(null);
  if (!otra) return;                                        // segundo clic en la misma = parar
  const s = (M.d && M.d.claude || []).find(x => x.id === k);
  if (!s) return;
  const u = new SpeechSynthesisUtterance(textoVoz(s, ((M.visD || {}).datos || {})[k]));
  const v = vozEs();
  if (v) { u.voice = v; u.lang = v.lang; } else u.lang = "es-MX";
  u.rate = 1.05;
  u.onend = u.onerror = () => { if (M.hablaK === k) marcaHabla(null); };
  marcaHabla(k);
  speechSynthesis.speak(u);
}

// ---------------------------------------------------------------- el cajón «Ver todo» de una sesión
const sd = document.createElement("div");
sd.className = "mq-sd"; sd.hidden = true;
sd.innerHTML = `<div class="mq-sd-c" role="dialog" aria-label="Sesión de Claude"><div class="hd"><span class="bot">🤖</span><div class="tt"><b></b><small></small></div>
  <span class="rel"></span><button class="x" aria-label="Cerrar">✕</button></div><div class="nums"></div><div class="cuerpo"></div></div>`;
document.body.appendChild(sd);
function md(t) {                                          // markdown ligero: bloques de código, títulos, listas, negritas, código y enlaces
  const partes = String(t || "").split(/```[\w-]*\n?/);
  return partes.map((p, i) => {
    if (i % 2) return `<pre><code>${esc(p.replace(/\n$/, ""))}</code></pre>`;
    return p.split(/\n{2,}/).map(b => {
      b = b.trim();
      if (!b) return "";
      const lin = b.split("\n");
      const inl = x => esc(x).replace(/`([^`]+)`/g, "<code>$1</code>").replace(/\*\*([^*]+)\*\*/g, "<b>$1</b>")
        .replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, "<u>$1</u>");
      if (lin.every(l => /^\s*\|/.test(l))) return `<pre><code>${esc(b)}</code></pre>`;
      if (lin.every(l => /^\s*([-*•]|\d+[.)])\s+/.test(l)))
        return `<ul>${lin.map(l => `<li>${inl(l.replace(/^\s*([-*•]|\d+[.)])\s+/, ""))}</li>`).join("")}</ul>`;
      return lin.map(l => /^#{1,6}\s/.test(l) ? `<h5>${inl(l.replace(/^#+\s*/, ""))}</h5>` : inl(l)).join("<br>").replace(/<\/h5><br>/g, "</h5>").replace(/^(?!<h5>)(.*)$/s, "<p>$1</p>");
    }).join("");
  }).join("");
}
async function abreSes(id) {
  M.sd = {id, det: null, t: 0};
  sd.hidden = false;
  sd.querySelector(".mq-sd-c").scrollTop = 0;
  html(sd, ".cuerpo", `<p class="vacio" style="margin-top:16px">Leyendo la sesión…</p>`);
  document.documentElement.style.overflow = "hidden";
  cajon();
  await pideSes();
}
function cierraSes() { M.sd = null; sd.hidden = true; document.documentElement.style.overflow = M.pm ? "hidden" : ""; }
async function pideSes() {
  const o = M.sd;
  if (!o || o.vuelo) return;
  o.vuelo = true;
  try {
    const r = await fetch(`/api/v2/maquina/sesion?id=${encodeURIComponent(o.id)}`, {cache: "no-store"});
    const d = await r.json();
    if (M.sd === o) { o.det = d; o.t = Date.now(); cajon(); }
  } catch (e) { /* vuelve a intentar con la siguiente lectura */ }
  o.vuelo = false;
}
function cajon() {
  const o = M.sd;
  if (!o) return;
  const s = (M.d && M.d.claude || []).find(x => x.id === o.id);
  if (Date.now() - o.t > (REMOTO ? 6000 : 3000)) pideSes();
  const hd = sd.querySelector(".hd");
  if (!s) { set(hd, ".tt b", "La sesión se cerró"); html(sd, ".nums", ""); return; }
  const busy = busyDe(s), t = ahora();
  hd.classList.toggle("busy", busy);
  set(hd, ".tt b", s.nombre);
  set(hd, ".tt small", [s.modelo && s.modelo.replace(/^claude-/, ""), s.carpeta, s.inicio && "abierta " + new Date(s.inicio * 1000).toLocaleString("es-MX", {weekday: "short", hour: "2-digit", minute: "2-digit", hour12: false}),
    `${s.n_proc} procesos · CPU ${s.cpu} % · RAM ${gb(s.ram)}`].filter(Boolean).join(" · "));
  set(hd, ".rel", busy ? (s.turno_ini ? "trabajando " + reloj(t - s.turno_ini) : "trabajando") : preguntaDe(s) ? "❓ te espera" : "en reposo");
  const pc = Math.min(100, (s.ctx || 0) / COMPACTA * 100);
  html(sd, ".nums", `<div><b>${s.turno_ini ? reloj((busy ? t : (s.ult || t)) - s.turno_ini) : "—"}</b><small>${busy ? "turno en curso" : "último turno"}</small></div>` +
    `<div><b>${s.herr || 0}</b><small>herramientas</small></div><div><b>${tok(s.tok)}</b><small>tokens del turno</small></div>` +
    `<div><b>${s.tok_h != null ? tok(s.tok_h) : "–"}</b><small>última hora</small></div>` +
    `<div><b>${tok(s.ctx)}</b><small>contexto · ${pc.toFixed(0)} %</small><div class="ctx" style="height:4px;border-radius:3px;background:var(--line);margin-top:3px;overflow:hidden"><i style="display:block;height:100%;width:${pc.toFixed(1)}%;background:${tono(pc)}"></i></div></div>`);
  const d = o.det;
  if (!d) return;
  if (!d.ok) { html(sd, ".cuerpo", `<p class="vacio" style="margin-top:16px">${esc(d.msg || "Sin datos")}</p>`); return; }
  let i = 0;
  const hz = x => `<span data-hace0="${x}">${haceTxt(x)}</span>`;
  const sec = (tit, extra, cuerpo) => `<sec style="--i:${i++}"><h4>${tit}${extra ? ` <em>${extra}</em>` : ""}</h4>${cuerpo}</sec>`;
  const ini = s.turno_ini || d.turno_ini || 0;
  const pp = pasoPlan(d.plan);
  let h = "";
  const pv = planViejo(d);
  if (pp) h += sec("📋 El plan", (pp.k >= 0 ? `paso ${pp.k + 1} de ${pp.n}` : `${pp.hechos} de ${pp.n} hechos`) +
    (pv ? ` · <span style="color:#e0a23c">de un turno ya cerrado, puede no estar al día</span>` : ""),
    `<ul class="ck${pv ? " viejo" : ""}">${d.plan.map(p => `<li class="${p[1] === "completed" ? "c" : p[1] === "in_progress" ? "p" : ""}"><i>✓</i><span>${esc(p[0])}</span></li>`).join("")}</ul>`);
  if (!busy && d.recap && d.recap[2] >= ini - 5)
    h += sec("✅ Cómo cerró el turno", hz(d.recap[2]), `<div class="caja-t rc">${esc(d.recap[0])}${d.recap[1] ? `<div class="q">❓ ${esc(d.recap[1])}</div>` : ""}</div>`);
  if (d.dijo) h += sec("💬 Lo último que dijo Claude", hz(d.dijo[1]) + (d.dijo[1] < ini ? " · antes de tu último mensaje" : ""), `<div class="caja-t cl md">${md(d.dijo[0])}</div>`);
  if (d.penso) h += sec(busy && (!d.dijo || d.penso[1] > d.dijo[1]) ? `💭 <span class="mq-puntos">Pensando</span>` : "💭 Lo que pensó", hz(d.penso[1]), `<div class="caja-t pn">${esc(d.penso[0])}</div>`);
  if (d.pidio) h += sec("🗣 Lo que le pediste", hz(d.pidio[1]), `<div class="caja-t yo">${esc(d.pidio[0])}</div>`);
  const act = (d.act || []).slice().reverse();
  h += sec("⏱ Actividad", act.length ? `las últimas ${act.length}` : "",
    act.length ? `<ul class="tl">${act.map((a, k) => `<li style="--i:${k}"><span class="h">${new Date(a[2] * 1000).toLocaleTimeString("es-MX", {hour12: false})}</span><span>${ich(a[0])}</span>` +
      `<span class="x"><b>${esc(a[0])}</b>${esc(a[1] || "")}</span></li>`).join("")}</ul>` : `<p class="vacio">Sin herramientas todavía.</p>`);
  const tn = (d.turnos || []).map(x => ({d: x[1] - x[0], ini: x[0], herr: x[3], tk: x[4]}));
  if (busy && ini) tn.push({d: t - ini, ini, herr: s.herr, tk: s.tok, ya: true});
  if (tn.length) {
    const mx = Math.max(60, ...tn.map(x => x.d));
    h += sec("📊 Turnos recientes", "alto = cuánto duró", `<div class="tn2">${tn.map((x, k) => `<i class="${x.ya ? "ya" : ""}" style="height:${Math.max(8, x.d / mx * 100).toFixed(0)}%;animation-delay:${k * 40}ms" title="${hhmm(x.ini)} · ${reloj(x.d)} · ${x.herr} herramientas${x.tk != null ? " · " + tok(x.tk) + " tokens" : ""}${x.ya ? " (en curso)" : ""}"></i>`).join("")}</div>`);
  }
  const clave = JSON.stringify([d.plan, d.recap, d.dijo && d.dijo[1], d.penso && d.penso[1], d.pidio && d.pidio[1], act.length && act[0][2], busy, tn.length]);
  const cu = sd.querySelector(".cuerpo");
  if (cu._c === clave) {                                  // nada nuevo: solo los «hace…»
    cu.querySelectorAll("[data-hace0]").forEach(x => set(x, null, haceTxt(+x.dataset.hace0)));
    return;
  }
  const primera = !cu._c;
  cu._c = clave;
  cu.innerHTML = h;
  if (!primera) cu.querySelectorAll("sec, .tl li, .tn2 i").forEach(x => x.style.animation = "none");   // al refrescar no se repite la entrada
}
sd.addEventListener("click", e => { if (e.target === sd || e.target.closest(".hd button.x")) cierraSes(); });
addEventListener("keydown", e => { if (e.key === "Escape" && M.sd) cierraSes(); });

function chips(d) {
  html($("mq-otros"), null, (d.otros || []).slice(0, 12).map(o => `<span class="mq-chip" title="${o.n} procesos"><b>${esc(o.nombre)}</b>` +
    `<u><i style="width:${Math.min(100, o.cpu * 3)}%"></i></u><span class="m">${o.cpu} % CPU · ${gb(o.ram)}${o.gpu >= 1 ? ` · ${Math.round(o.gpu)} % GPU` : ""}</span></span>`).join("") || `<span class="mq-vacio">—</span>`);
  html($("mq-serv"), null, (d.servicios || []).slice(0, 18).map(s => `<span class="mq-chip" title="desde ${hhmm(s.desde)}"><b>${esc(s.nombre)}</b>` +
    `<span class="m">${s.cpu} % · ${gb(s.ram)}</span></span>`).join("") || `<span class="mq-vacio">—</span>`);
}

function historial() {
  const h = M.hist;
  if (!h) return;
  const tipos = h.tipos || [];
  const mx = Math.max(1, ...tipos.map(t => t.total_7d));
  const cont = $("mq-tipos");
  if (!tipos.length) html(cont, null, `<div class="mq-vacio"><span class="z">⏱️</span><br>Aún no hay historial: cada trabajo que termine se mide y aparece aquí (y afina las horas de la cola).</div>`);
  else {
    if (cont.querySelector(".mq-vacio")) cont.innerHTML = "";
    sync(cont, tipos, t => t.tipo, () => {
      const e = document.createElement("div");
      e.className = "fila";
      e.innerHTML = `<div class="ic"></div><div class="nm"></div><div><u><i></i></u><div class="dt"></div></div>`;
      return e;
    }, (e, t) => {
      e.style.setProperty("--c", col(t.tipo));
      set(e, ".ic", t.icono);
      html(e, ".nm", `${esc(t.etiqueta)}<small>${corto(t.total_7d)} en 7 días</small>`);
      const w = (100 * t.total_7d / mx).toFixed(1) + "%";
      const i = e.querySelector("u i");
      if (i.style.width !== w) requestAnimationFrame(() => { i.style.width = w; });
      html(e, ".dt", `<b>${t.n}</b> ${t.n === 1 ? "vez" : "veces"} · típico <b>${reloj(t.mediana)}</b> · el más largo ${reloj(t.maximo)}` +
        (t.total_hoy ? ` · hoy <b>${corto(t.total_hoy)}</b>` : "") + (t.espera_media ? ` · espera media ${corto(t.espera_media)}` : ""));
    });
  }
  const hoy0 = new Date(); hoy0.setHours(0, 0, 0, 0);
  const crudo = (h.lista || []).filter(r => r.fin * 1000 >= hoy0.getTime()).sort((a, b) => b.fin - a.fin);
  set($("mq-nh"), null, String(crudo.length));
  // seguidos del mismo tipo, video y nombre (las descargas de una tanda…) = un renglón «×N» con la suma
  const lista = [];
  for (const r of crudo) {
    const u = lista[lista.length - 1];
    if (u && u.tipo === r.tipo && (u.video || "") === (r.video || "") && u.etiqueta === r.etiqueta && (r.tipo !== "claude" || u.ses === r.ses)) {
      u.n++; u.dur += r.dur; u.cpu = Math.max(u.cpu, r.cpu); u.gpu = Math.max(u.gpu, r.gpu); u.ram = Math.max(u.ram || 0, r.ram || 0);
      u.desde = r.ini; if (r.tipo !== "claude") u.sub = ""; continue;     // Claude: el nombre de la sesión se queda
    }
    lista.push(Object.assign({}, r, {n: 1, desde: r.ini}));
  }
  const mxd = Math.max(1, ...lista.map(r => r.dur));
  html($("mq-hoy"), null, lista.length ? lista.slice(0, 60).map(r => `<div class="r" style="--c:${col(r.tipo)}"><span class="h">${hhmm(r.fin)}</span><span>${r.icono || "⚙️"}</span>` +
    `<span class="x">${esc(r.etiqueta)}${r.n > 1 ? ` <b class="xn">×${r.n}</b>` : ""}${r.sub ? ` <small>${esc(r.sub)}</small>` : ""}${r.video ? ` <small>· ${esc(r.video)}</small>` : ""}</span>` +
    `<span class="d" title="${r.n > 1 ? `${r.n} seguidos, de ${hhmm(r.desde)} a ${hhmm(r.fin)} · suman ${reloj(r.dur)} · ` : ""}CPU ${r.cpu} % · GPU ${r.gpu} % · RAM ${gb(r.ram || 0)}${r.espera ? " · esperó " + corto(r.espera) : ""}"><u><i style="width:${(100 * r.dur / mxd).toFixed(1)}%"></i></u>${reloj(r.dur)}</span></div>`).join("")
    : `<div class="mq-vacio">Todavía nada terminado hoy desde que se mide.</div>`);
}

// ---------------------------------------------------------------- línea del tiempo
function gantt() {
  const d = M.d;
  if (!d || !M.vis) return;
  M.ganttT = Date.now();
  const t = ahora(), span = M.span * 3600;
  const fin = Math.max(t + Math.max(900, span * 0.18), Math.min((d.fin_todo || 0) + 300, t + span));
  const t0 = t - span, t1 = fin, X = x => (x - t0) / (t1 - t0) * 100;
  const items = [];
  const lane = (tipo, gpu, rec) => tipo === "claude" ? "claude" : rec === "red" || tipo === "subida" || tipo === "descarga" || tipo === "consulta" ? "red" : (rec === "gpu" || gpu >= 12 || ["voz", "seleccion", "idioma", "transcribir", "render3d", "reescalar", "ia"].includes(tipo) ? "gpu" : "cpu");
  for (const r of (M.hist && M.hist.lista) || []) if (r.fin >= t0) items.push(r.tipo === "claude" ?
    // Claude leyendo y escribiendo (4-dic): un bloque por racha de respuestas de una sesión; «pensó» = solo tiempo de modelo
    {k: `h${r.ini}${r.tipo}${r.ses || ""}`, a: r.ini, b: r.fin, l: "claude", tipo: "claude", cls: "", v: r.sub || "", ico: "🤖", et: r.sub || "Claude", dur: r.dur,
      tip: `<b>🤖 Claude leyendo y escribiendo</b>${r.sub ? "<br>" + esc(r.sub) : ""}<br><span class="m">${hhmm(r.ini)} – ${hhmm(r.fin)} · esperaste a Claude</span> <b>${reloj(r.dur)}</b>` +
        `<br><span class="m">${r.resp || 1} respuesta${(r.resp || 1) > 1 ? "s" : ""}${r.sal ? ` · ${(r.sal / 1000).toFixed(1)} mil tokens escritos` : ""}${r.fin - r.ini - r.dur > 5 ? ` · lo demás (${corto(r.fin - r.ini - r.dur)}) corrieron herramientas` : ""}</span>`,
      txt: `🤖 ${r.sub || "Claude"}`} :
    {k: `h${r.ini}${r.tipo}`, a: r.ini, b: r.fin, l: lane(r.tipo, r.gpu), tipo: r.tipo, cls: "", v: r.video || "", ico: r.icono || "", et: r.etiqueta, dur: r.dur,
    tip: `<b>${r.icono || ""} ${esc(r.etiqueta)}</b>${r.video ? "<br>" + esc(r.video) : ""}<br><span class="m">${hhmm(r.ini)} – ${hhmm(r.fin)} · duró</span> <b>${reloj(r.dur)}</b><br><span class="m">CPU ${r.cpu} % · GPU ${r.gpu} %${r.espera ? " · esperó " + corto(r.espera) : ""}</span>`, txt: `${r.icono || ""} ${r.etiqueta}`});
  for (const s of d.claude || []) if (s.pensando && busyDe(s) && t - s.pensando[1] < 45 && !s.oculta) items.push({k: `c${s.id}`, a: s.pensando[0], b: t, l: "claude", tipo: "claude", cls: "vivo",
    tip: `<b>🤖 Claude leyendo y escribiendo</b><br>${esc(s.nombre)}<br><span class="m">desde ${hhmm(s.pensando[0])} · ${s.pensando[3]} respuesta${s.pensando[3] > 1 ? "s" : ""}, ha pensado</span> <b>${reloj(s.pensando[2])}</b>`,
    txt: `🤖 ${s.nombre}`});
  for (const j of d.trabajos || []) items.push({k: `j${j.id}`, a: j.ini, b: Math.max(t, j.eta_fin || (t + 60)), l: lane(j.tipo, j.gpu, j.recurso), tipo: j.tipo, cls: "vivo",
    tip: `<b>${j.icono} ${esc(j.etiqueta)}</b>${j.video ? "<br>" + esc(j.video) : ""}<br><span class="m">desde ${hhmm(j.ini)} · lleva</span> <b>${reloj(t - j.ini)}</b>${j.eta_fin ? `<br><span class="m">termina ≈</span> <b>${hhmm(j.eta_fin)}</b>` : ""}`, txt: `${j.icono} ${j.etiqueta}${j.video ? " · " + j.video : ""}`});
  for (const c of d.cola || []) items.push({k: `q${c.id}`, a: c.ini, b: c.fin, l: c.gpu ? "gpu" : (c.tipo === "subida" || c.tipo === "descarga" || c.tipo === "consulta" ? "red" : "cpu"), tipo: c.tipo, cls: "prev",
    tip: `<b>${c.icono} ${esc(c.etiqueta)}</b> <span class="m">(en cola)</span>${c.video ? "<br>" + esc(c.video) : ""}<br><span class="m">≈ ${hhmm(c.ini)} – ${hhmm(c.fin)} · dura ≈</span> <b>${corto(c.dur)}</b>`, txt: `${c.icono} ${c.etiqueta}`});
  // lo ya terminado del mismo tipo y video, seguido (descargas, ffmpeg cortos…), va en UN bloque «×N»: si no, el carril se abre en decenas de filas
  const GAP = Math.max(120, span * 0.012), abiertos = new Map(), fusion = [];
  for (const it of items.filter(i => i.cls === "").sort((a, b) => a.a - b.a)) {
    const clave = `${it.l}|${it.tipo}|${it.v}`, gr = abiertos.get(clave);
    if (gr && it.a <= gr.b + GAP) { gr.b = Math.max(gr.b, it.b); gr.n++; gr.suma += it.dur || 0; continue; }
    const nuevo = Object.assign({}, it, {n: 1, suma: it.dur || 0});
    fusion.push(nuevo); abiertos.set(clave, nuevo);
  }
  for (const gr of fusion) if (gr.n > 1) {
    gr.tip = `<b>${gr.ico} ${esc(gr.et)} ×${gr.n}</b>${gr.v ? "<br>" + esc(gr.v) : ""}<br><span class="m">${hhmm(gr.a)} – ${hhmm(gr.b)} · ${gr.n} veces, suman</span> <b>${reloj(gr.suma)}</b>`;
    gr.txt = `${gr.ico} ${gr.et} ×${gr.n}`;
  }
  items.splice(0, items.length, ...fusion, ...items.filter(i => i.cls !== ""));
  const MAXF = 4;                                     // tope de filas por carril: lo que no cabe se encima en la fila que se libera antes
  const g = $("mq-gantt");
  if (!g.firstChild) {
    g.innerHTML = `<div class="mq-eje"></div>` + ["gpu", "cpu", "red", "claude"].map(l => `<div class="mq-carril" data-l="${l}"><span class="nom">${REC[l]}</span><div class="pista"><svg viewBox="0 0 1000 100" preserveAspectRatio="none"><path class="area"/><path class="lin" fill="none" vector-effect="non-scaling-stroke"/></svg></div></div>`).join("") +
      `<div class="mq-futuro"></div><div class="mq-ahora"></div>`;
  }
  // eje
  const base = [600, 1800, 3600, 10800][[1, 3, 8, 24].indexOf(M.span)] || 1800;
  const anchoEje = (g.querySelector(".mq-eje") || {}).clientWidth || 700;      // en el celular caben menos horas: que no se encimen
  const paso = Math.max(base, [600, 900, 1800, 3600, 7200, 10800, 21600].find(p => (t1 - t0) / p * 52 <= anchoEje) || 21600);
  const marcas = [];
  for (let x = Math.ceil(t0 / paso) * paso; x <= t1; x += paso) if (Math.abs(X(x) - X(t)) / 100 * anchoEje > 30) marcas.push(x);   // la que choca con «ahora» se calla
  html(g, ".mq-eje", marcas.map(x => `<span style="left:${X(x)}%">${hhmm(x)}</span>`).join(""));
  const curvaDe = {gpu: [2, "#b45cff", 100], cpu: [1, "#3d7dff", 100], red: [4, "#1aa0e6", null]};
  for (const l of ["gpu", "cpu", "red", "claude"]) {
    const car = g.querySelector(`.mq-carril[data-l="${l}"]`), pista = car.querySelector(".pista");
    const its = items.filter(i => i.l === l && i.b >= t0 && i.a <= t1).sort((a, b) => a.a - b.a);
    const finFila = [];
    for (const it of its) {
      let f = finFila.findIndex(x => x <= it.a);
      it.encima = false;
      if (f < 0 && finFila.length < MAXF) { f = finFila.length; finFila.push(0); }
      else if (f < 0) { f = finFila.indexOf(Math.min(...finFila)); it.encima = true; }
      finFila[f] = Math.max(finFila[f], it.b + (t1 - t0) * 0.004);
      it.f = f;
    }
    const filas = Math.max(1, finFila.length);
    pista.style.height = (filas * 21 + 12) + "px";
    // curva de uso real (minutos guardados + los últimos segundos)
    const [idx, color, tope] = curvaDe[l] || [-1, "", null];       // el carril de Claude no tiene curva
    const pts = (M.uso || []).filter(p => p[0] >= t0 - 60 && p[idx] != null).map(p => [p[0], p[idx]]);
    const ult = pts.length ? pts[pts.length - 1][0] : 0;
    for (const p of M.serie) if (p[0] > ult + 30 && p[idx] != null && idx !== 4) pts.push([p[0], p[idx]]);
    const mx = tope || Math.max(0.5, ...pts.map(p => p[1]));
    const sv = car.querySelector("svg");
    if (pts.length > 1) {
      const P = pts.map(p => `${(X(p[0]) * 10).toFixed(1)},${(100 - Math.min(100, p[1] / mx * 100) * 0.9).toFixed(1)}`);
      sv.querySelector(".lin").setAttribute("d", "M" + P.join("L"));
      sv.querySelector(".lin").setAttribute("stroke", color);
      sv.querySelector(".lin").setAttribute("stroke-opacity", ".55");
      sv.querySelector(".area").setAttribute("d", `M${P[0].split(",")[0]},100L` + P.join("L") + `L${P[P.length - 1].split(",")[0]},100Z`);
      sv.querySelector(".area").setAttribute("fill", color);
      sv.querySelector(".area").setAttribute("fill-opacity", ".10");
    } else { sv.querySelector(".lin").removeAttribute("d"); sv.querySelector(".area").removeAttribute("d"); }
    // bloques
    const viejos = new Map([...pista.querySelectorAll(".mq-bl")].map(e => [e.dataset.k, e]));
    for (const it of its) {
      let e = viejos.get(it.k);
      if (e) viejos.delete(it.k);
      else { e = document.createElement("div"); e.dataset.k = it.k; pista.appendChild(e); }
      const a = Math.max(0, X(it.a)), b = Math.min(100, X(it.b));
      e.className = "mq-bl " + it.cls + (it.encima ? " encima" : "");
      e.style.setProperty("--c", col(it.tipo));
      e.style.left = a + "%";
      e.style.width = Math.max(0.35, b - a) + "%";
      e.style.top = (6 + it.f * 21) + "px";
      e.textContent = b - a > 6 ? it.txt : "";
      M.tips.set(it.k, it.tip);
    }
    for (const e of viejos.values()) e.remove();
  }
  const xa = X(t);
  const ah = g.querySelector(".mq-ahora");
  ah.style.left = `calc(var(--lbl) + (100% - var(--lbl)) * ${xa / 100})`;
  g.querySelector(".mq-futuro").style.left = `calc(var(--lbl) + (100% - var(--lbl)) * ${xa / 100})`;
}

// ================================================================ animación continua (anillos, chispas de las gráficas, relojes)
let tPrev = performance.now(), cuadro = 0;
function anim(now) {
  const dt = Math.min(0.1, (now - tPrev) / 1000);
  tPrev = now;
  cuadro++;
  if (M.d && !document.hidden) {
    for (const k of ["cpu", "gpu", "ram", "vram", "tok"]) {
      M.val[k] = M.val[k] || 0;
      M.val[k] += (M.obj[k] - M.val[k]) * (1 - Math.exp(-dt * 5));
      const v = M.val[k];
      M.fase[k] = ((M.fase[k] || 0) + dt * (8 + v * 0.9)) % 100;      // la chispa corre más rápido cuanto más trabaja
      const p = Math.max(0, v - 3) > 0 ? M.fase[k] % Math.max(1, v - 2) : 0;
      const pinta1 = el => {
        if (!el) return;
        const fg = el.querySelector(".r-fg"), cm = el.querySelector(".r-com");
        fg.setAttribute("stroke-dasharray", `${v.toFixed(2)} 100`);
        fg.style.stroke = tono(v);
        cm.setAttribute("stroke-dasharray", v > 4 ? "2.5 97.5" : "0 100");
        cm.setAttribute("stroke-dashoffset", (-p).toFixed(2));
        const b = el.querySelector("b");
        const txt = String(Math.round(v));
        if (b && b.firstChild && b.firstChild.nodeType === 3) { if (b.firstChild.nodeValue !== txt) b.firstChild.nodeValue = txt; }
        else if (b && b.textContent !== txt) b.textContent = txt;
      };
      pinta1(mini.querySelector(`.mm-g[data-k="${k}"]`));
      if (M.vis) {
        const g = vista.querySelector(`.mq-g[data-k="${k}"]`);
        pinta1(g);
        g.classList.toggle("caliente", v > 80);
        g.style.setProperty("--glow", tono(v, .8));
        if (k === "tok") { if (cuadro % 30 === 0) chispaTk(g.querySelector("canvas")); }
        else if (cuadro % 3 === 0) chispa(g.querySelector("canvas"), GAUGES.find(x => x[0] === k)[2], v);
      }
    }
    if (M.vis) {
      vista.querySelectorAll(".mq-job").forEach(e => {        // la órbita de cada icono gira según lo que trabaja
        const j = e._j;
        if (!j) return;
        const vel = 20 + Math.min(100, Math.max(j.cpu * 2, j.gpu)) * 4;
        const a = ((M.rot.get(e) || 0) + dt * vel) % 360;
        M.rot.set(e, a);
        const o = e.querySelector(".orb");
        if (o) o.style.transform = `rotate(${a}deg)`;
      });
      if (cuadro % 15 === 0) { vista.querySelectorAll(".mq-job").forEach(relojJob); vista.querySelectorAll(".mq-q").forEach(relojCola); vista.querySelectorAll(".mq-se").forEach(relojSes); }
      if (Date.now() - M.ganttT > 5000) gantt();
    }
    if (cuadro % 30 === 0) tickMini(false);
  }
  requestAnimationFrame(anim);
}
function chispaTk(cv) {                                 // tokens por minuto, la última hora (barras)
  const t = M.d && M.d.tokens;
  if (!cv || !t || !t.serie) return;
  const r = cv.getBoundingClientRect(), dpr = devicePixelRatio || 1;
  const w = Math.round(r.width * dpr), h = Math.round(r.height * dpr);
  if (!w || !h) return;
  if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; }
  const c = cv.getContext("2d"), s = t.serie, mx = Math.max(1, ...s), bw = w / s.length;
  c.clearRect(0, 0, w, h);
  s.forEach((v, i) => {
    if (!v) return;
    const bh = Math.max(1.5 * dpr, v / mx * (h - 3 * dpr));
    c.fillStyle = i >= s.length - 5 ? "#d97757" : "rgba(217,119,87,.45)";
    c.fillRect(i * bw + .5 * dpr, h - bh, Math.max(1, bw - 1 * dpr), bh);
  });
}
function tokens(d) {
  const t = d.tokens, el = vista.querySelector(".mq-tkc");
  if (!t || !el) return;
  const h5 = t.h5, sem = t.sem;
  M.obj.tok = h5 && h5.pct != null ? h5.pct : 0;
  const est = x => x && x.pct != null && Math.abs(x.pct - x.real) >= 0.5 ? "≈ " : "";
  html(el, ".s", `<b>${tok(t.por_min)}</b>/min · <b>${tok(t.hora)}</b>/hora<br>hoy ${tok(t.hoy)} · escribió ${tok(t.salida_h)}/h${t.listo ? "" : " · leyendo historial…"}`);
  el.querySelector(".s").title = `Última hora: ${tok(t.hora)} tokens, de ellos ${tok(t.cache_h)} de caché leída (casi no pesan en el límite) y ${tok(t.salida_h)} escritos (los que más pesan)`;
  const sp = sem && sem.pct != null ? sem.pct : null;
  const si = el.querySelector(".sem i");
  si.style.width = (sp || 0) + "%"; si.style.background = tono(sp || 0);
  set(el, ".sem b", sp != null ? `${est(sem)}${Math.round(sp)} %` : "–");
  el.querySelector(".sem").title = sem ? `Límite semanal · reinicia ${dia(sem.reinicio)}${sem.ritmo_h ? ` · al ritmo de las últimas 24 h: +${sem.ritmo_h.toFixed(2)} % por hora` : ""}` : "";
  const pz = [];
  if (h5) {
    if (h5.reinicio) pz.push(`${est(h5)}reinicia ${hhmm(h5.reinicio)}`);
    else pz.push("ventana de 5 h sin abrir");
    if (h5.agota) pz.push(`<b style="color:#e5484d">se agota ≈ ${hhmm(h5.agota)}</b>`);
    else if (h5.ritmo_h) pz.push(`+${h5.ritmo_h.toFixed(1)} %/h`);
    pz.push(`lectura hace ${corto(ahora() - h5.lectura)}`);
    if (sem && sem.agota) pz.push(`<br><b style="color:#e5484d">⚠ la semana se agota ≈ ${dia(sem.agota)}</b>`);
  } else pz.push("sin lectura del plan: <code>python nucleo/limites_claude.py --anotar</code>");
  html(el, ".est", pz.join(" · ").replace(" · <br>", "<br>"));
}
const dia = t => t ? new Date(t * 1000).toLocaleString("es-MX", {weekday: "short", hour: "2-digit", minute: "2-digit", hour12: false}) : "—";
function chispa(cv, idx, v) {                           // las últimas 10 min, con la punta brillando
  if (!cv) return;
  const r = cv.getBoundingClientRect(), dpr = devicePixelRatio || 1;
  const w = Math.round(r.width * dpr), h = Math.round(r.height * dpr);
  if (!w || !h) return;
  if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; }
  const c = cv.getContext("2d");
  c.clearRect(0, 0, w, h);
  const t1 = ahora(), t0 = t1 - 600;
  const pts = M.serie.filter(p => p[0] >= t0 - 10 && p[idx] != null);
  if (pts.length < 2) return;
  const X = t => (t - t0) / (t1 - t0) * w, Y = y => h - 3 * dpr - (Math.min(100, y) / 100) * (h - 6 * dpr);
  c.beginPath();
  c.moveTo(X(pts[0][0]), Y(pts[0][idx]));
  for (let i = 1; i < pts.length; i++) {
    const a = pts[i - 1], b = pts[i], xm = (X(a[0]) + X(b[0])) / 2;
    c.bezierCurveTo(xm, Y(a[idx]), xm, Y(b[idx]), X(b[0]), Y(b[idx]));
  }
  const ul = pts[pts.length - 1];
  c.strokeStyle = tono(v);
  c.lineWidth = 1.7 * dpr;
  c.stroke();
  c.lineTo(X(ul[0]), h);
  c.lineTo(X(pts[0][0]), h);
  c.closePath();
  const gr = c.createLinearGradient(0, 0, 0, h);
  gr.addColorStop(0, tono(v, .32));
  gr.addColorStop(1, tono(v, 0));
  c.fillStyle = gr;
  c.fill();
  c.beginPath();
  c.arc(X(ul[0]), Y(ul[idx]), 2.8 * dpr, 0, Math.PI * 2);
  c.fillStyle = tono(v);
  c.shadowColor = tono(v);
  c.shadowBlur = 10 * dpr;
  c.fill();
  c.shadowBlur = 0;
}


// ================================================================ procesos (clic en CPU/GPU/RAM) y control de trabajos (4-dic)
const CAT = {fab: ["Fábrica", "#5b8def"], claude: ["Sesiones de Claude", "#d97757"], win: ["Windows", "#8a93b8"], otro: ["Otros programas", "#c9a04a"]};
const pm = document.createElement("div");
pm.className = "mq mq-pm"; pm.id = "mq-pm"; pm.hidden = true;
pm.innerHTML = `<div class="mq-pm-c" role="dialog" aria-label="Procesos activos"><div class="hd"><b>Procesos activos</b>
  <button data-o="cpu">CPU</button><button data-o="gpu">GPU</button><button data-o="ram">RAM</button><button class="x" aria-label="Cerrar">✕</button></div>
  <div class="res"></div><div class="notas"></div><div class="lista"></div></div>`;
document.body.appendChild(pm);
const toast = document.createElement("div");
toast.className = "mq-toast";
document.body.appendChild(toast);
function aviso(t) { toast.textContent = t; toast.classList.add("on"); clearTimeout(toast._t); toast._t = setTimeout(() => toast.classList.remove("on"), 4200); }
function abrePm(o) { M.pm = o; pm.hidden = false; document.documentElement.style.overflow = "hidden"; procesosPm(); }
function cierraPm() { M.pm = null; pm.hidden = true; document.documentElement.style.overflow = ""; }
function botones(j) {
  const ids = esc((j.ids || [j.id]).join(","));
  return `<button data-a="${j.prio ? "normal" : "prioridad"}" data-ids="${ids}" class="${j.prio ? "on" : ""}" title="${j.prio ? "Quitar la prioridad: todos vuelven a compartir por igual" :
    "Este trabajo va primero: sube su prioridad y baja la de los demás trabajos de la fábrica (el panel, las sesiones y tus programas no se tocan). Se quita sola cuando termina."}">${j.prio ? "⚡ Con prioridad · quitar" : "⚡ Darle prioridad"}</button>` +
    `<button data-a="${j.pausado ? "seguir" : "pausar"}" data-ids="${ids}" class="${j.pausado ? "on" : ""}" title="${j.pausado ? "Que siga trabajando donde se quedó" :
    "Congela este trabajo (no gasta CPU ni GPU) para que otro termine antes; sigue ocupando su RAM y VRAM. Si tiene el turno de la GPU, los que esperan siguen esperando."}">${j.pausado ? "▶ Seguir" : "⏸ Pausar"}</button>` +
    `<button data-a="ocultar_trab" data-ids="${esc(j.id)}" title="Esconde esta tarjeta de «Trabajando ahora» (el proceso sigue corriendo igual). Se vuelve a ver con 👁 junto al título.">🙈 Ocultar</button>`;
}
async function accionMq(b) {
  if (b.dataset.a === "pausar" && !confirm("¿Pausar este trabajo? Se congela donde va y sigue con ▶ Seguir.")) return;
  b.disabled = true;
  try {
    const r = await fetch("/api/v2/maquina/accion", {method: "POST", headers: {"Content-Type": "application/json"},
      body: JSON.stringify({accion: b.dataset.a, ids: (b.dataset.ids || "").split(",").filter(Boolean)})});
    const d = await r.json();
    aviso(d.msg || (d.ok ? "Hecho" : "No se pudo"));
  } catch (e) { aviso("No se pudo: " + e.message); }
  setTimeout(() => { b.disabled = false; pedir(); }, 600);
}
function procesosPm() {
  const d = M.d;
  if (!d || !M.pm) return;
  const o = M.pm, val = f => (o === "ram" ? f.ram : f[o]) || 0;
  pm.querySelectorAll(".hd button[data-o]").forEach(b => b.classList.toggle("on", b.dataset.o === o));
  const fs = (d.procesos || []).filter(f => val(f) > (o === "ram" ? 50 : 0.05)).sort((a, b) => val(b) - val(a));
  const por = {};
  fs.forEach(f => por[f.cat] = (por[f.cat] || 0) + val(f));
  let res;
  if (o === "ram") {
    const ram = d.ram || {}, tot = (ram.total_gb || 0) * 1024;
    const segs = Object.keys(CAT).filter(k => por[k]).map(k => ({k, v: tot ? por[k] / tot * 100 : 0}));
    res = `<div class="rb">${segs.map(s => `<i style="width:${s.v.toFixed(1)}%;background:${CAT[s.k][1]}"></i>`).join("")}</div>` +
      `<div class="ly">${segs.map(s => `<span><i style="background:${CAT[s.k][1]}"></i>${CAT[s.k][0]} <b>${gb(por[s.k])}</b></span>`).join("")}<span>en uso <b>${ram.usado_gb ?? "–"} de ${ram.total_gb ?? "–"} GB</b></span></div>`;
  } else {
    const tot = Math.max(0, Math.min(100, o === "cpu" ? (d.cpu && d.cpu.uso) || 0 : (d.gpu && d.gpu.uso) || 0));
    const suma = Object.values(por).reduce((a, b) => a + b, 0), k = suma > tot && suma ? tot / suma : 1;
    const segs = Object.keys(CAT).filter(c => por[c] >= 0.1).map(c => ({c, v: por[c] * k}));
    const sin = Math.max(0, tot - suma * k);
    res = `<div class="rb">${segs.map(s => `<i style="width:${s.v.toFixed(1)}%;background:${CAT[s.c][1]}" title="${CAT[s.c][0]} ${Math.round(s.v)} %"></i>`).join("")}` +
      (sin >= 0.5 ? `<i style="width:${sin.toFixed(1)}%;background:color-mix(in srgb,var(--mut) 40%,transparent)"></i>` : "") + `</div>` +
      `<div class="ly">${segs.map(s => `<span><i style="background:${CAT[s.c][1]}"></i>${CAT[s.c][0]} <b>${Math.round(s.v)} %</b></span>`).join("")}` +
      (sin >= 0.5 ? `<span>sin atribuir <b>${Math.round(sin)} %</b></span>` : "") + `<span>libre <b>${Math.round(100 - tot)} %</b></span></div>`;
  }
  html(pm, ".res", res);
  const notas = [];
  if (d.prio) notas.push(`<div class="nota prio">⚡ Un trabajo tiene prioridad: los demás de la fábrica trabajan con lo que sobre. <button data-a="normal">Quitar prioridad</button></div>`);
  const ram = d.ram || {};
  if (ram.pct >= 85) notas.push(`<div class="nota">La <b>RAM está al ${Math.round(ram.pct)} %</b>: Windows comprime memoria y la manda al disco, y eso gasta CPU (la «Compresión de memoria» y buena parte del modo núcleo) y frena a todos. Pausar un trabajo pesado o cerrar pestañas de Chrome lo baja.</div>`);
  const md = d.cpu_modo || {};
  if (o === "cpu" && md.nucleo != null) notas.push(`<div class="nota" style="border-left-color:var(--line)">De la CPU, <b>${md.nucleo} %</b> es modo núcleo (leer y escribir archivos, memoria, controladores: cuenta dentro de cada programa) e <b>${md.irq} %</b> interrupciones del hardware. «Procesos cortos» son los que nacen y mueren entre dos lecturas (cada comando de una sesión, ffprobe…).</div>`);
  if (o === "gpu") notas.push(`<div class="nota" style="border-left-color:var(--line)">La GPU se reparte por turnos de tiempo entre quien la pida. Para que una tarea la tenga toda, pausa las demás que la usan (⏸).</div>`);
  html(pm, ".notas", notas.join(""));
  const mx = Math.max(1, ...fs.map(val));
  html(pm, ".lista", fs.slice(0, 70).map(f => {
    const j = f.job ? (d.trabajos || []).find(t => (t.ids || [t.id]).includes(f.k)) : null;
    const v = val(f), c = CAT[f.cat] || CAT.otro;
    const otros = [o !== "cpu" ? `CPU ${f.cpu} %` : "", o !== "gpu" && f.gpu >= 0.5 ? `GPU ${f.gpu} %` : "", o !== "ram" ? gb(f.ram) : "", f.n > 1 ? `${f.n} proc.` : ""].filter(Boolean).join(" · ");
    return `<div class="fp"><div class="ic">${esc(f.icono || "·")}</div><div class="nm"><b>${esc(f.nombre)}</b><em style="background:${c[1]}">${esc(c[0])}</em>` +
      `<small>${esc([f.video, f.desc, f.exe && f.exe !== f.nombre.toLowerCase() ? f.exe + ".exe" : ""].filter(Boolean).join(" · "))}</small></div>` +
      `<div class="vl">${o === "ram" ? gb(v) : v.toFixed(1) + " %"}<u><i style="width:${(v / mx * 100).toFixed(1)}%;background:${c[1]}"></i></u><small>${esc(otros)}</small></div>` +
      (j ? `<div class="bt">${botones(j)}</div>` : "") + `</div>`;
  }).join("") || `<div class="mq-vacio">Sin datos todavía</div>`);
}
pm.addEventListener("click", e => {
  const b = e.target.closest("button");
  if (e.target === pm || (b && b.classList.contains("x"))) return cierraPm();
  if (!b) return;
  if (b.dataset.o) { M.pm = b.dataset.o; procesosPm(); return; }
  if (b.dataset.a) accionMq(b);
});
addEventListener("keydown", e => { if (e.key === "Escape" && M.pm) cierraPm(); });

// ================================================================ eventos
const tip = $("mq-tip");
vista.addEventListener("mousemove", e => {
  if (TACTIL) return;
  const b = e.target.closest(".mq-bl");
  if (!b) { tip.classList.remove("on"); return; }
  const h = M.tips.get(b.dataset.k);
  if (!h) return;
  if (tip._h !== h) { tip.innerHTML = h; tip._h = h; }
  const x = Math.min(innerWidth - 330, e.clientX + 14), y = Math.min(innerHeight - tip.offsetHeight - 10, e.clientY + 16);
  tip.style.left = x + "px";
  tip.style.top = y + "px";
  tip.classList.add("on");
});
vista.addEventListener("mouseleave", () => tip.classList.remove("on"));
if (TACTIL) addEventListener("scroll", () => tip.classList.remove("on"), {passive: true});
vista.addEventListener("click", e => {
  const ab = e.target.closest("button[data-a]");
  if (ab) { accionMq(ab); return; }
  const cm = e.target.closest("[data-clm]");
  if (cm) {
    M.clModo = cm.dataset.clm;
    try { localStorage.setItem("mqSesModo", M.clModo); } catch (x) { /* sin almacenamiento */ }
    if (M.d) sesiones(M.d);
    return;
  }
  if (e.target.closest("[data-cll]")) { limpiar(); return; }
  if (e.target.closest("[data-clt]")) { limpiarTodas(); return; }
  if (e.target.closest("[data-clv]")) { M.verOc = !M.verOc; if (M.d) sesiones(M.d); return; }
  const ocb = e.target.closest("[data-oc]");
  if (ocb) { const el = ocb.closest("[data-k]"); if (el) ocultarSes([el.dataset.k], ocb.dataset.oc === "m" ? "mostrar" : "ocultar"); return; }
  const vb = e.target.closest("[data-vis]");
  if (vb) { generarVis(vb.dataset.vis === "todas"); return; }
  if (e.target.closest("[data-visauto]")) {
    M.visAuto = !M.visAuto;
    try { localStorage.setItem("mqVisAuto", M.visAuto ? "1" : "0"); } catch (x) { /* sin almacenamiento */ }
    aviso(M.visAuto ? "⏱ Auto: cada 2 min resume las sesiones que cambiaron (solo con esta vista en pantalla)" : "⏱ Auto apagado: solo con el botón");
    if (M.d) sesiones(M.d);
    return;
  }
  if (e.target.closest("[data-visson]")) {
    M.visSon = !M.visSon;
    try { localStorage.setItem("mqVisSon", M.visSon ? "1" : "0"); } catch (x) { /* sin almacenamiento */ }
    if (M.visSon) ding(4);
    if (M.d) sesiones(M.d);
    return;
  }
  const hb = e.target.closest("[data-hab]");
  if (hb) { const el = hb.closest("[data-k]"); if (el) hablaVis(el.dataset.k); return; }
  const vt = e.target.closest(".mq-vt");
  if (vt && !String(getSelection() || "")) { abreSes(vt.dataset.k); return; }
  const se = e.target.closest(".mq-se");
  if (se && (M.clModo !== "compacta" || e.target.closest("[data-ses]")) && !String(getSelection() || "")) { abreSes(se.dataset.k); return; }
  const gg = e.target.closest(".mq-g");
  if (gg && ["cpu", "gpu", "ram", "vram"].includes(gg.dataset.k)) { abrePm(gg.dataset.k === "vram" ? "gpu" : gg.dataset.k); return; }
  const bl = e.target.closest(".mq-bl");
  vista.querySelectorAll(".mq-bl.toque").forEach(x => x !== bl && x.classList.remove("toque"));
  if (TACTIL || e.pointerType === "touch") {
    const h = bl && M.tips.get(bl.dataset.k);
    clearTimeout(tip._t);
    if (!h || bl.classList.contains("toque")) { tip.classList.remove("on"); if (bl) bl.classList.remove("toque"); }
    else {
      bl.classList.add("toque");
      tip.innerHTML = h; tip._h = h;
      tip.classList.add("on");
      const r = bl.getBoundingClientRect(), w = tip.offsetWidth, hh = tip.offsetHeight;
      tip.style.left = Math.max(10, Math.min(innerWidth - w - 10, e.clientX - w / 2)) + "px";
      tip.style.top = (r.top > hh + 16 ? r.top - hh - 8 : r.bottom + 8) + "px";
      tip._t = setTimeout(() => { tip.classList.remove("on"); bl.classList.remove("toque"); }, 5000);
    }
  }
  const z = e.target.closest("[data-mq-span]");
  if (!z) return;
  M.span = +z.dataset.mqSpan;
  try { localStorage.setItem("mqSpan", M.span); } catch (x) { /* sin almacenamiento */ }
  vista.querySelectorAll("[data-mq-span]").forEach(b => b.classList.toggle("on", +b.dataset.mqSpan === M.span));
  gantt();
});
document.addEventListener("visibilitychange", () => { if (!document.hidden) { pedir(); programa(); } });

window.MAQ = {
  mostrar(on) {
    M.vis = !!on;
    mini.style.display = on ? "none" : "";
    if (on) { M.histT = M.hist ? M.histT : 0; pedir(); }
    programa();
  },
};
M.vis = vista.style.display !== "none";
mini.style.display = M.vis ? "none" : "";
pedir();
programa();
requestAnimationFrame(anim);
})();
