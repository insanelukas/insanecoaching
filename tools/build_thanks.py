#!/usr/bin/env python3
"""Surenka aciu/index.html: padėkos puslapis po apmokėjimo programėlėje.

Paleidimas iš repozitorijos šaknies:  python3 tools/build_thanks.py  (taip pat iš tools/build.py).
Puslapio HTML ranka neredaguok.

Programėlė (insanecoaching.app) po sėkmingo apmokėjimo turi nukreipti čia:
  https://insanecoaching.com/aciu/?plan=arm&value=15.00&order=<užsakymo ar Stripe sesijos id>
  plan: arm | sedmenys | ppl   value: tikra sumokėta suma eurais   order: unikalus užsakymo id
Meta Pixel „Purchase“ siunčiamas tik kai yra order (dedupe pagal eventID = order) ir tik
kai lankytojas sutiko su slapukais (ic-consent = all). Tas pats order antrą kartą nesiunčiamas.
"""
import os, importlib.util

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _load(name, file):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, "tools", file))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


A = _load("arm_build_t", "build_arm.py")
_b = A._b

VIDEO = "https://d8j0ntlcm91z4.cloudfront.net/user_3MPJSUjilmNLdPB2lfi6BMrs1ga/@@VID@@"
BONUS = "../dl/arm-bonus-k7q2x9/"

# Meta Pixel + GA4 pirkimas. Naudojamas ir dovanų kupono puslapyje.
PURCHASE_JS = r"""
function icPurchase(o) {
  /* o = { value: 15, item: "arm", order: "cs_live_..." } */
  var c; try { c = localStorage.getItem("ic-consent"); } catch (e) {}
  if (c !== "all" || !o.order) return false;
  var k = "ic-buy-" + o.order.slice(-24);
  try { if (localStorage.getItem(k)) return false; localStorage.setItem(k, "1"); } catch (e) {}
  var PIXEL = "487235582379743", GA4 = "G-WPXGFQC5H6";
  function add(src) { var el = document.createElement("script"); el.async = true; el.src = src; document.head.appendChild(el); }
  if (!window.fbq) {
    var f = window.fbq = function () { if (f.callMethod) f.callMethod.apply(f, arguments); else f.queue.push(arguments); };
    if (!window._fbq) window._fbq = f; f.push = f; f.loaded = true; f.version = "2.0"; f.queue = [];
    add("https://connect.facebook.net/en_US/fbevents.js");
    f("init", PIXEL); f("track", "PageView");
  }
  window.fbq("trackSingle", PIXEL, "Purchase", { value: o.value, currency: "EUR", content_name: o.item, content_type: "product", content_ids: [o.item] }, { eventID: o.order });
  window.dataLayer = window.dataLayer || [];
  if (!window.gtag) { window.gtag = function () { window.dataLayer.push(arguments); }; window.gtag("js", new Date()); window.gtag("config", GA4); add("https://www.googletagmanager.com/gtag/js?id=" + GA4); }
  window.gtag("event", "purchase", { transaction_id: o.order, value: o.value, currency: "EUR", items: [{ item_id: o.item, item_name: o.item, price: o.value, quantity: 1 }] });
  return true;
}
"""

CSS = r"""
:root { --ice: #EEF3F7; --frost: #DCE5EC; --glacier: #AFC3D3; --steel: #5A6F82; --night: #0B131B; --ink: #0E1620; --cyan: #BFE6FF; --pow: #FFD84D;
  --cond: "Barlow Condensed", "Arial Narrow", Impact, sans-serif; --mono: "IBM Plex Mono", ui-monospace, Menlo, monospace; --sans: "Instrument Sans", "Helvetica Neue", Arial, sans-serif;
  --gut-l: max(20px, env(safe-area-inset-left, 0px)); --gut-r: max(20px, env(safe-area-inset-right, 0px)); }
* { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; }
[hidden] { display: none !important; }
body { margin: 0; background: var(--night); color: #E8EEF3; font: 400 1.0625rem/1.6 var(--sans); }
h1, h2, h3, p, ul, ol, figure { margin: 0; }
a { color: inherit; text-underline-offset: 3px; }
a:focus-visible, button:focus-visible { outline: 2px solid var(--cyan); outline-offset: 3px; }
img, video { display: block; max-width: 100%; }
.wrap { width: 100%; max-width: 64rem; margin-inline: auto; padding-left: var(--gut-l); padding-right: var(--gut-r); }
.mono { font: 500 .72rem/1.35 var(--mono); letter-spacing: .06em; text-transform: uppercase; }

/* Komikso kadras */
.hero { padding: calc(1.2rem + env(safe-area-inset-top, 0px)) 0 2.2rem; background: radial-gradient(120% 70% at 50% 0%, #1E3346 0%, var(--night) 70%); }
.stage { display: grid; gap: 1.6rem; align-items: center; }
@media (min-width: 52rem) { .stage { grid-template-columns: minmax(0, 23rem) 1fr; gap: 3rem; } }
.panel { position: relative; aspect-ratio: 9 / 16; width: min(100%, 23rem, calc(74svh * 9 / 16)); margin-inline: auto; background: #0F1A24; border: 4px solid #fff; border-radius: 6px; box-shadow: 8px 8px 0 #000, 0 30px 70px rgba(0, 0, 0, .55); overflow: hidden; transform: rotate(-1.2deg); }
.panel video, .panel img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.panel::after { content: ""; position: absolute; inset: 0; pointer-events: none; background: radial-gradient(circle, rgba(0,0,0,.22) 1px, transparent 1.4px) 0 0 / 5px 5px; mix-blend-mode: multiply; opacity: .5; }
.cap { position: absolute; z-index: 2; left: .7rem; right: .7rem; font: 800 1.15rem/1.02 var(--cond); text-transform: uppercase; letter-spacing: .01em; color: var(--ink); background: var(--pow); border: 3px solid #000; box-shadow: 4px 4px 0 #000; padding: .45rem .6rem .4rem; opacity: 0; transform: translateY(8px) scale(.96); }
.cap.top { top: .8rem; right: 3.2rem; }
.cap.bot { bottom: .9rem; left: 2.4rem; background: #fff; }
.cap.bot b { color: #1474B8; }
.play .cap { animation: pop .45s cubic-bezier(.2, 1.6, .4, 1) forwards; }
.play .cap.top { animation-delay: .6s; }
.play .cap.bot { animation-delay: 5.2s; }
@keyframes pop { to { opacity: 1; transform: none; } }
.boom { position: absolute; z-index: 2; right: .6rem; top: 42%; width: 5.6rem; aspect-ratio: 1; display: grid; place-items: center; font: 800 1.3rem/1 var(--cond); color: #000; text-transform: uppercase; transform: rotate(10deg) scale(0); }
.boom svg { position: absolute; inset: 0; width: 100%; height: 100%; }
.boom span { position: relative; }
.play .boom { animation: boom .4s cubic-bezier(.2, 1.8, .4, 1) 3.2s forwards; }
@keyframes boom { to { transform: rotate(10deg) scale(1); } }
.replay { position: absolute; z-index: 3; right: .55rem; bottom: .55rem; width: 2.2rem; height: 2.2rem; border-radius: 50%; border: 2px solid #000; background: #fff; color: #000; font: 700 1rem/1 var(--sans); cursor: pointer; display: grid; place-items: center; }

.intro .k { color: var(--cyan); }
.intro h1 { margin-top: .7rem; font: 800 clamp(2.8rem, 11vw, 5.2rem)/.86 var(--cond); text-transform: uppercase; color: #fff; }
.intro h1 .ed { display: block; margin-top: .35rem; font-size: .5em; color: var(--glacier); letter-spacing: .02em; }
.intro p.sub { margin-top: 1rem; max-width: 30rem; color: #C5D2DD; }
.order { margin-top: 1rem; display: inline-flex; gap: .6rem; flex-wrap: wrap; align-items: center; padding: .5rem .8rem; border: 1px solid #2A3E50; border-radius: 10px; color: #AFC3D3; }

/* Žingsniai */
.sec { padding-block: clamp(2.6rem, 7vw, 4.5rem); }
.light { background: var(--ice); color: var(--ink); }
h2 { font: 800 clamp(2.1rem, 8vw, 3.4rem)/.9 var(--cond); text-transform: uppercase; }
.steps { list-style: none; padding: 0; margin-top: 1.6rem; display: grid; gap: .9rem; counter-reset: s; }
@media (min-width: 52rem) { .steps { grid-template-columns: repeat(3, 1fr); } }
.steps li { background: #fff; border-radius: 20px; padding: 1.2rem 1.2rem 1.3rem; border: 1px solid #D3DDE5; counter-increment: s; position: relative; }
.steps li::before { content: counter(s); display: grid; place-items: center; width: 2.2rem; height: 2.2rem; border-radius: 50%; background: var(--night); color: #fff; font: 800 1.2rem/1 var(--cond); margin-bottom: .7rem; }
.steps h3 { font: 800 1.45rem/1 var(--cond); text-transform: uppercase; }
.steps p { margin-top: .45rem; color: #4A5968; font-size: .97rem; }
.stores { display: flex; gap: .5rem; flex-wrap: wrap; margin-top: .8rem; }
.store { display: inline-flex; align-items: center; min-height: 2.9rem; padding: .5rem 1.1rem; border-radius: 999px; background: var(--night); color: #fff; text-decoration: none; font: 700 1.05rem/1 var(--cond); letter-spacing: .05em; text-transform: uppercase; }
.store.alt { background: #fff; color: var(--night); border: 2px solid var(--night); }

/* Dovanos */
.gifts { display: grid; gap: 1rem; margin-top: 1.6rem; }
@media (min-width: 40rem) { .gifts { grid-template-columns: 1fr 1fr; } }
.gift { display: grid; grid-template-columns: 6.6rem 1fr; gap: 1rem; align-items: center; background: #13202C; border: 1px solid #263A4C; border-radius: 20px; padding: .9rem; }
.gift img { border-radius: 10px; width: 100%; height: auto; box-shadow: 4px 4px 0 #000; }
.gift h3 { font: 800 1.5rem/1 var(--cond); text-transform: uppercase; color: #fff; }
.gift p { margin-top: .35rem; color: #AFC3D3; font-size: .93rem; }
.dl { display: inline-flex; margin-top: .7rem; align-items: center; min-height: 2.8rem; padding: .5rem 1.1rem; border-radius: 999px; background: var(--pow); color: #000; text-decoration: none; font: 800 1.05rem/1 var(--cond); letter-spacing: .05em; text-transform: uppercase; border: 2px solid #000; box-shadow: 3px 3px 0 #000; }
.help { display: grid; gap: .8rem; margin-top: 1.4rem; }
@media (min-width: 52rem) { .help { grid-template-columns: repeat(3, 1fr); } }
.help div { border-top: 2px solid var(--night); padding-top: .7rem; }
.help b { font: 800 1.2rem/1.05 var(--cond); text-transform: uppercase; display: block; }
.help p { color: #4A5968; font-size: .95rem; margin-top: .3rem; }
.foot { padding: 2rem 0 calc(2rem + env(safe-area-inset-bottom, 0px)); color: #8EA4B7; font-size: .85rem; }
.foot .wrap { display: flex; flex-wrap: wrap; gap: .4rem 1.4rem; justify-content: space-between; }
.cc { position: fixed; z-index: 9; left: .8rem; right: .8rem; bottom: calc(.8rem + env(safe-area-inset-bottom, 0px)); max-width: 34rem; margin-inline: auto; background: #fff; color: var(--ink); border-radius: 16px; padding: .9rem 1rem; box-shadow: 0 20px 50px rgba(0,0,0,.45); display: grid; gap: .7rem; font-size: .92rem; }
.cc div { display: flex; gap: .5rem; justify-content: flex-end; }
.cc button { min-height: 2.7rem; padding: .4rem 1rem; border-radius: 999px; border: 2px solid var(--night); background: #fff; font: 700 1rem/1 var(--cond); text-transform: uppercase; letter-spacing: .04em; cursor: pointer; }
.cc #cc-yes { background: var(--night); color: #fff; }
@media (prefers-reduced-motion: reduce) { .cap, .boom { opacity: 1 !important; transform: none !important; animation: none !important; } }
"""

STAR = '<svg viewBox="0 0 100 100" aria-hidden="true"><path d="M50 2l9 22 22-12-6 24 24 4-20 14 16 18-24-2 2 24-19-15-12 21-7-24-23 8 10-22L2 54l23-9-15-19 24 1-2-24 18 15z" fill="#FFD84D" stroke="#000" stroke-width="4" stroke-linejoin="round"/></svg>'

HTML = r"""<!doctype html>
<html lang="lt">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Ačiū! Sveikas INSANE komandoje</title>
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#0B131B">
<link rel="icon" href="../favicon.ico">
<link rel="preload" as="image" href="@@POSTER@@">
<style>
@@FONTS@@
@@CSS@@
</style>
</head>
<body>
<main>
<section class="hero">
  <div class="wrap stage">
    <figure class="panel" id="panel">
      <video id="vid" muted playsinline preload="auto" poster="@@POSTER@@" aria-label="Lukas komikso stiliumi eina link kameros">
        <source src="@@VIDEO@@" type="video/mp4">
      </video>
      <script>(function(){try{if(new URLSearchParams(location.search).get("plan")==="sedmenys"){var v=document.getElementById("vid");v.poster="";v.setAttribute("aria-label","Paulina komikso stiliumi su katinais eina link kameros");v.querySelector("source").src="@@VID_SED@@";v.load();}}catch(e){}})();</script>
      <p class="cap top">Ačiū, kad prisijungei prie <b>INSANE</b> komandos!</p>
      <p class="cap bot" id="cap-bot">Laikas <b>INSANE ARM DAY</b>: winter edition</p>
      <button class="replay" type="button" id="replay" aria-label="Paleisti video iš naujo">↻</button>
    </figure>
    <div class="intro">
      <p class="mono k">Apmokėjimas gautas</p>
      <h1 id="h1">Sveikas komandoje<span class="ed" id="h1-ed">INSANE ARM DAY · winter edition</span></h1>
      <p class="sub" id="sub">Programa jau priskirta tavo paskyrai. Atsisiųsk „Insane Coaching PRO“, prisijunk tuo pačiu el. paštu ir slaptažodžiu, ir pirmoji treniruotė lauks planuose.</p>
      <p class="order mono" id="order" hidden></p>
    </div>
  </div>
</section>

<section class="sec light" aria-labelledby="st-h">
  <div class="wrap">
    <h2 id="st-h">3 žingsniai iki pirmos treniruotės</h2>
    <ol class="steps">
      <li><h3>Atsisiųsk programėlę</h3><p>„Insane Coaching PRO“ iPhone ir Android telefonams.</p>
        <div class="stores" data-stores><a class="store" href="@@IOS@@" target="_blank" rel="noopener" data-os="ios">App Store</a><a class="store alt" href="@@ANDROID@@" target="_blank" rel="noopener" data-os="android">Google Play</a></div></li>
      <li><h3>Prisijunk</h3><p>Tuo pačiu el. paštu ir slaptažodžiu, kuriuos įvedei pirkdamas. Naujos paskyros nekurk.</p></li>
      <li><h3>Atidaryk planą</h3><p id="st3">Skiltyje „Planai“ rasi INSANE ARM DAY. Pradėk nuo LVL 1 ir žymėk svorius kiekvienoje serijoje.</p></li>
    </ol>
  </div>
</section>

<section class="sec" id="gifts" aria-labelledby="g-h">
  <div class="wrap">
    <p class="mono" id="g-lab" style="color:var(--cyan)">Dovanos prie INSANE ARM DAY</p>
    <h2 id="g-h" style="color:#fff;margin-top:.5rem">Tavo 2 PDF gidai</h2>
    <div class="gifts">
      <article class="gift"><img src="../img/arm/bonus-3valgymai.jpg" width="600" height="751" alt="Gido „3 valgymų sistema“ viršelis" loading="lazy"><div><h3>3 valgymų sistema</h3><p>Kaip valgyti, kad riebalai eitų, o raumenys liktų. Tikslūs gramai ir 10 receptų.</p><a class="dl" href="@@BONUS@@3-valgymu-sistema-insane-lukas.pdf" download data-dl="3valgymai">Atsisiųsti PDF</a></div></article>
      <article class="gift" id="gift-2"><img src="../img/arm/bonus-61225.jpg" width="600" height="751" alt="Gido „6–12–25 metodas“ viršelis" loading="lazy"><div><h3>6–12–25 metodas</h3><p>4 savaičių planas: 3 pratimai vienam raumeniui, 43 kartojimai per ratą.</p><a class="dl" href="@@BONUS@@6-12-25-metodas-insane-lukas.pdf" download data-dl="61225">Atsisiųsti PDF</a></div></article>
    </div>
  </div>
</section>

<section class="sec light" aria-labelledby="h-h">
  <div class="wrap">
    <h2 id="h-h">Jei kas nors stringa</h2>
    <div class="help">
      <div><b>Nematai plano</b><p>Patikrink, ar prisijungei tuo pačiu el. paštu, kuriuo pirkai. Jei vis tiek nėra, parašyk ir priskirsime ranka.</p></div>
      <div><b>Pamiršai slaptažodį</b><p>Prisijungimo lange spausk „Pamiršai slaptažodį?“ arba parašyk mums el. paštą, kuriuo pirkai.</p></div>
      <div><b>Parašyk Lukui</b><p><a href="mailto:lukas@insanecoaching.com">lukas@insanecoaching.com</a> arba Instagram <a href="https://instagram.com/insane_lukas" target="_blank" rel="noopener">@insane_lukas</a>. Atsakome per dieną.</p></div>
    </div>
  </div>
</section>
</main>
<footer class="foot">
  <div class="wrap"><span><b>Insane Coaching, UAB</b> · Vilnius</span><span><a href="../pradzia/">Pradžios gidas</a> · <a href="https://insanecoaching.app/planai/">Visi planai</a> · <a href="../privatumas/#lt">Privatumas</a></span></div>
</footer>
<div class="cc" id="cc" role="region" aria-label="Slapukai" hidden>
  <p><b>Slapukai.</b> Analitikos ir reklamos slapukus (Google, Meta) įjungiu tik tau sutikus. <a href="../privatumas/#lt">Privatumas</a></p>
  <div><button type="button" id="cc-no">Tik būtini</button><button type="button" id="cc-yes">Sutinku</button></div>
</div>
<script>
@@PURCHASE_JS@@
(function () {
  var P = {
    arm: { v: 15, h: "Sveikas komandoje", ed: "INSANE ARM DAY · winter edition", plan: "INSANE ARM DAY", cap: "Laikas <b>INSANE ARM DAY</b>: winter edition", gifts: true },
    sedmenys: { v: 45, h: "Sveika komandoje", ed: "Paulinos sėdmenų programa", plan: "Paulinos sėdmenų programą", cap: "Laikas <b>tavo sėdmenų programai</b>", gifts: 1 },
    ppl: { v: 49, h: "Sveikas komandoje", ed: "INSANE PPL", plan: "PPL programą", cap: "Laikas <b>INSANE PPL</b>", gifts: false }
  };
  var q = new URLSearchParams(location.search), key = P[q.get("plan")] ? q.get("plan") : "arm", c = P[key];
  var order = (q.get("order") || q.get("session_id") || "").replace(/[^A-Za-z0-9_-]/g, "").slice(0, 80);
  var val = parseFloat(String(q.get("value") || "").replace(",", "."));
  if (!(val > 0 && val < 2000)) val = c.v;
  var $ = function (id) { return document.getElementById(id); };
  $("h1").firstChild.nodeValue = c.h; $("h1-ed").textContent = c.ed; $("cap-bot").innerHTML = c.cap;
  $("st3").textContent = "Skiltyje „Planai“ rasi " + c.plan + ". Pradėk nuo pirmos savaitės ir žymėk svorius kiekvienoje serijoje.";
  if (key === "arm") $("st3").textContent = "Skiltyje „Planai“ rasi INSANE ARM DAY. Pradėk nuo LVL 1 ir žymėk svorius kiekvienoje serijoje.";
  $("gifts").hidden = !c.gifts;
  if (c.gifts === 1) { $("gift-2").hidden = true; $("g-lab").textContent = "Dovana prie Paulinos sėdmenų programos"; $("g-h").textContent = "Tavo PDF gidas"; }
  if (order) { $("order").hidden = false; $("order").textContent = "Užsakymas " + order.slice(-10).toUpperCase() + " · " + val.toFixed(2).replace(".", ",") + " €"; }
  /* Telefonui: savo parduotuvė pirma */
  var ua = navigator.userAgent || "", and = /Android/i.test(ua);
  if (and) { var s = document.querySelector("[data-stores]"), a = s.querySelector('[data-os="android"]'); s.insertBefore(a, s.firstChild); a.className = "store"; s.querySelector('[data-os="ios"]').className = "store alt"; }
  /* Video ir komikso tekstai */
  var panel = $("panel"), vid = $("vid"), reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  function play() { panel.classList.remove("play"); void panel.offsetWidth; panel.classList.add("play"); if (!reduce) { try { vid.currentTime = 0; var p = vid.play(); if (p && p.catch) p.catch(function () {}); } catch (e) {} } }
  $("replay").addEventListener("click", play);
  vid.addEventListener("error", function () { panel.classList.add("play"); }, true);
  play();
  /* Pirkimo įvykis */
  var buy = { value: Math.round(val * 100) / 100, item: key, order: order }, cc;
  try { cc = localStorage.getItem("ic-consent"); } catch (e) {}
  if (order) {
    if (cc === "all") icPurchase(buy);
    else if (cc !== "none") {
      $("cc").hidden = false;
      $("cc-yes").addEventListener("click", function () { try { localStorage.setItem("ic-consent", "all"); } catch (e) {} $("cc").hidden = true; icPurchase(buy); });
      $("cc-no").addEventListener("click", function () { try { localStorage.setItem("ic-consent", "none"); } catch (e) {} $("cc").hidden = true; });
    }
  }
  document.querySelectorAll("[data-dl]").forEach(function (a) { a.addEventListener("click", function () { try { if (window.gtag) window.gtag("event", "file_download", { file_name: a.getAttribute("data-dl") }); } catch (e) {} }); });
})();
</script>
</body>
</html>
"""


def build(vid="", poster=""):
    html = HTML
    rep = {"@@FONTS@@": A.FONTS, "@@CSS@@": CSS, "@@PURCHASE_JS@@": PURCHASE_JS.strip(),
           "@@VIDEO@@": VIDEO.replace("@@VID@@", vid or VID), "@@POSTER@@": poster or POSTER, "@@BONUS@@": BONUS, "@@VID_SED@@": VIDEO.replace("@@VID@@", VID_SED),
           "@@IOS@@": A.IOS, "@@ANDROID@@": A.ANDROID}
    for k, v in rep.items():
        assert k in html, k
        html = html.replace(k, v)
    assert "@@" not in html
    _b.write("aciu/index.html", html)


VID = "hf_20261214_070821_059568f1-5bb8-4164-9c89-00bdbcbe01a4.mp4"
POSTER = "../img/aciu/poster.jpg"
VID_SED = "hf_20261214_160615_d4eb2f68-0a63-4df5-b6ba-a7409b78aa4b.mp4"

if __name__ == "__main__":
    build()
