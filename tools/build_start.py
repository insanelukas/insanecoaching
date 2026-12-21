#!/usr/bin/env python3
"""Surenka /pradzia/ (ką daryti nusipirkus) ir /app/ (protinga programėlės atsisiuntimo nuoroda).

/app/  — viena nuoroda visur (IG bio, laiškai, kuponai): iPhone iškart veda į App Store,
         Android į Google Play, kompiuteryje rodo QR kodą ir abu mygtukus.
/pradzia/ — žingsniai po pirkimo: atsisiųsk, prisijunk tuo pačiu el. paštu, rask programą,
            dažnos problemos. Nuorodą galima dėti į programėlės sėkmės puslapį ir laiškus.
Paleidimas: python3 tools/build_start.py (taip pat iš tools/build.py). HTML ranka neredaguok.
"""
import os, importlib.util, io
import qrcode, qrcode.image.svg

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _load(name, file):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, "tools", file))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


P = _load("planai_build", "build_planai.py")
A, _b = P.A, P._b
IOS, ANDROID = A.IOS, A.ANDROID
APP_URL = "https://insanecoaching.com/app/"


def qr_svg(url):
    img = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, box_size=10, border=2)
    buf = io.BytesIO(); img.save(buf)
    svg = buf.getvalue().decode()
    svg = svg[svg.index("<svg"):]
    return svg.replace("<svg ", '<svg role="img" aria-label="QR kodas programėlei atsisiųsti" class="qr" ', 1)


CSS = r"""
.start-hero { background: radial-gradient(70% 60% at 80% 10%, rgba(127, 196, 238, .28), transparent 70%), linear-gradient(180deg, var(--night), var(--night-2)); color: var(--on-dark); padding: clamp(6.5rem, 12vw, 8.5rem) 0 clamp(2.5rem, 6vw, 4rem); }
.start-hero h1 { font: 800 clamp(2.8rem, 10vw, 5.6rem)/.88 var(--display); text-transform: uppercase; margin: 0; }
.start-hero h1 span { display: block; color: var(--ice); }
.start-hero .lead { max-width: 34rem; font-size: 1.12rem; color: var(--on-dark-2); margin: 1.1rem 0 0; }
.dl { display: flex; flex-wrap: wrap; gap: .8rem; margin-top: 1.6rem; }
.dl a { display: inline-flex; align-items: center; gap: .6rem; min-height: 3.4rem; padding: .7rem 1.3rem; border-radius: 999px; background: #fff; color: #071019; font-weight: 700; text-decoration: none; }
.dl a.alt { background: transparent; color: #fff; box-shadow: inset 0 0 0 1.5px rgba(191, 230, 255, .55); }
.dl svg { width: 1.3rem; height: 1.3rem; }
.qr-box { display: none; align-items: center; gap: 1.2rem; margin-top: 1.8rem; padding: 1rem 1.2rem; border-radius: 18px; background: rgba(255, 255, 255, .06); box-shadow: inset 0 0 0 1px rgba(191, 230, 255, .22); max-width: 30rem; }
.qr-box .qr { width: 7.5rem; height: 7.5rem; background: #fff; border-radius: 10px; flex: none; }
.qr-box p { margin: 0; color: var(--on-dark-2); }
.qr-box b { color: #fff; }
@media (hover: hover) and (pointer: fine) { .qr-box { display: flex; } }
.st { list-style: none; counter-reset: s; padding: 0; margin: 2rem 0 0; display: grid; gap: 1rem; }
.st > li { counter-increment: s; display: grid; grid-template-columns: 3rem 1fr; gap: 1rem; background: #fff; border-radius: var(--r); padding: 1.3rem; box-shadow: 0 1px 0 var(--line); }
.st > li::before { content: counter(s); font: 800 2.6rem/1 var(--display); color: var(--steel); }
.st h3 { margin: .2rem 0 .35rem; font-size: 1.15rem; }
.st p { margin: 0 0 .5rem; color: var(--mute); }
.st p:last-child { margin-bottom: 0; }
.st .tip { margin-top: .6rem; padding: .7rem .9rem; border-radius: 12px; background: var(--frost-2); color: var(--ink); font-size: .95rem; }
.st .stores a { color: var(--ink); font-weight: 600; margin-right: 1rem; }
.help { display: grid; gap: 1rem; margin-top: 1.6rem; }
@media (min-width: 760px) { .help { grid-template-columns: repeat(2, 1fr); } }
.help div { padding: 1.2rem; border-radius: var(--r); background: rgba(255, 255, 255, .06); box-shadow: inset 0 0 0 1px rgba(191, 230, 255, .22); }
.help h3 { margin: 0 0 .4rem; font-size: 1.05rem; color: #fff; }
.help p { margin: 0; color: var(--on-dark-2); }
.help a { color: var(--ice); }
.redir { margin-top: 1rem; color: var(--on-dark-2); font-size: .95rem; }
"""

APPLE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M16.4 12.6c0-2.6 2.1-3.8 2.2-3.9-1.2-1.8-3.1-2-3.7-2-1.6-.2-3.1.9-3.9.9-.8 0-2-.9-3.4-.9-1.7 0-3.3 1-4.2 2.6-1.8 3.1-.5 7.7 1.3 10.2.8 1.2 1.8 2.6 3.1 2.5 1.3-.1 1.7-.8 3.2-.8s1.9.8 3.2.8c1.3 0 2.2-1.2 3-2.4.9-1.4 1.3-2.7 1.3-2.8-.1 0-2.6-1-2.1-4.2zM13.9 4.9c.7-.8 1.2-2 1-3.1-1 0-2.2.7-2.9 1.5-.6.7-1.2 1.9-1 3 1.1.1 2.2-.6 2.9-1.4z"/></svg>'
PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4 2.6v18.8c0 .5.5.8 1 .6l10.6-10-10.6-10c-.5-.2-1 .1-1 .6zm12.6 8.4 2.8-2.6-11.3-6.5 8.5 9.1zm0 2-8.5 9.1 11.3-6.5-2.8-2.6zm1 .9 3.1 1.8c.7.4.7 1.4 0 1.8l-3.1 1.8-3-2.7 3-2.7z"/></svg>'


def page(path, title, desc, body, script=""):
    html = HEAD.replace("@@TITLE@@", title).replace("@@DESC@@", desc).replace("@@PATH@@", path) + body + FOOT
    html = html.replace("@@SCRIPT@@", script)
    rep = {"@@FONTS@@": A.FONTS, "@@CSS@@": P.CSS.strip().replace("@@CHECK@@", P.CHECK) + CSS, "@@CONSENT@@": _b.consent_script(),
           "@@IOS@@": IOS, "@@ANDROID@@": ANDROID, "@@APPLE@@": APPLE, "@@PLAY@@": PLAY, "@@QR@@": qr_svg(APP_URL)}
    _b.write(path + "index.html", _b.fill(html, rep))


HEAD = r"""<!DOCTYPE html>
<html lang="lt">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>@@TITLE@@</title>
<meta name="description" content="@@DESC@@">
<link rel="canonical" href="https://insanecoaching.com/@@PATH@@">
<meta property="og:title" content="@@TITLE@@">
<meta property="og:description" content="@@DESC@@">
<meta property="og:image" content="https://insanecoaching.com/img/og-planai.jpg">
<meta name="theme-color" content="#071019">
<link rel="icon" href="../favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="../apple-touch-icon.png">
<link rel="preload" href="../fonts/barlow-condensed-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<script>window.dataLayer = window.dataLayer || [];</script>
<style>
@@FONTS@@
@@CSS@@
</style>
</head>
<body>
<header class="bar">
  <div class="wrap">
    <a class="brand" href="https://insanecoaching.app/planai/" aria-label="Insane Coaching, visi planai"><b>INSANE COACHING</b><span>Lukas Smagurauskas</span></a>
    <a class="bar-link" href="https://insanecoaching.app/planai/">Visi planai</a>
  </div>
</header>
<main>
"""

FOOT = r"""
</main>
<footer class="foot">
  <div class="wrap">
    <p><b>Insane Coaching, UAB</b><br>Įmonės kodas 305858689<br>Vilnius, Lietuva</p>
    <p class="links"><a href="https://insanecoaching.app/planai/">Visi planai</a><a href="../pradzia/">Pradžia programėlėje</a><a href="../dovanos/">Dovanos</a><a href="../privatumas/#lt">Privatumas</a><button type="button" id="cc-again">Slapukai</button></p>
  </div>
</footer>
<div class="cc" id="cc" role="region" aria-label="Slapukai" hidden>
  <div class="cc-in">
    <p><b>Slapukai.</b> Analitikos ir reklamos slapukus (Google, Meta) įjungiu tik tau sutikus. <a href="../privatumas/#lt">Privatumas</a></p>
    <div class="cc-btns"><button type="button" class="btn btn-ghost" id="cc-no">Tik būtini</button><button type="button" class="btn btn-main" id="cc-yes">Sutinku</button></div>
  </div>
</div>
<script>
@@CONSENT@@
@@SCRIPT@@
</script>
</body>
</html>
"""

STORES = """    <div class="dl" id="dl">
      <a href="@@IOS@@" id="dl-ios" target="_blank" rel="noopener" data-ev="app" data-item="ios">@@APPLE@@ Atsisiųsti iPhone</a>
      <a href="@@ANDROID@@" id="dl-android" class="alt" target="_blank" rel="noopener" data-ev="app" data-item="android">@@PLAY@@ Atsisiųsti Android</a>
    </div>
    <div class="qr-box">@@QR@@<p><b>Esi kompiuteryje?</b> Nuskenuok kodą telefono kamera ir atsidarys tinkama parduotuvė.</p></div>"""

# Telefone pirmiausia rodomas tinkamas mygtukas
DEVICE_JS = r"""(function () {
  var ua = navigator.userAgent || "", ios = /iPhone|iPad|iPod/.test(ua) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1), android = /Android/.test(ua);
  var a = document.getElementById("dl-ios"), b = document.getElementById("dl-android");
  if (android && a && b) { b.className = ""; a.className = "alt"; b.parentNode.insertBefore(b, a); }
  document.querySelectorAll("[data-ev=app]").forEach(function (el) { el.addEventListener("click", function () { try { window.dataLayer.push({ event: "app_download_click", store: el.getAttribute("data-item") }); } catch (e) {} }); });
  window.__ic = { ios: ios, android: android };
})();"""

REDIRECT_JS = DEVICE_JS + r"""
(function () {
  /* /app/: telefone iškart į parduotuvę, nebent ?stay=1 */
  if (/[?&]stay=1/.test(location.search)) return;
  var t = window.__ic.ios ? "@@IOS@@" : window.__ic.android ? "@@ANDROID@@" : null;
  if (t) { document.getElementById("redir").hidden = false; setTimeout(function () { location.replace(t); }, 350); }
})();"""

APP_BODY = """<section class="start-hero" aria-labelledby="app-h">
  <div class="wrap">
    <h1 id="app-h">Insane Coaching PRO<span>programėlė</span></h1>
    <p class="lead">Luko ir Paulinos programos, video prie kiekvieno pratimo ir tavo svorių istorija. Programėlė nemokama: prisijunk tuo pačiu el. paštu, kuriuo pirkai.</p>
""" + STORES + """
    <p class="redir" id="redir" hidden>Atidarome parduotuvę…</p>
    <p class="redir">Jau atsisiuntei? <a href="../pradzia/" style="color: var(--ice)">Kaip pradėti</a></p>
  </div>
</section>
"""

START_BODY = """<section class="start-hero" aria-labelledby="start-h">
  <div class="wrap">
    <h1 id="start-h">Ačiū! Pradėk<span>per 3 minutes</span></h1>
    <p class="lead">Tavo programa jau laukia programėlėje „Insane Coaching PRO“. Atsisiųsk ją ir prisijunk tuo pačiu el. paštu, kuriuo pirkai.</p>
""" + STORES + """
  </div>
</section>
<section class="sec light" aria-labelledby="steps-h">
  <div class="wrap">
    <h2 id="steps-h">3 žingsniai iki pirmos treniruotės</h2>
    <ol class="st">
      <li><div><h3>Atsisiųsk „Insane Coaching PRO“</h3><p>Programėlė nemokama, veikia iPhone ir Android.</p><p class="stores"><a href="@@IOS@@" target="_blank" rel="noopener">App Store</a><a href="@@ANDROID@@" target="_blank" rel="noopener">Google Play</a></p></div></li>
      <li><div><h3>Prisijunk tuo pačiu el. paštu</h3><p>Naudok tą el. paštą ir slaptažodį, kuriuos įvedei pirkdamas. Naujos paskyros kurti nereikia.</p><p class="tip">Nepavyksta prisijungti ar pamiršai slaptažodį? Parašyk mums el. paštą, kuriuo pirkai, ir padėsime.</p></div></li>
      <li><div><h3>Atidaryk savo programą</h3><p>Nupirkta programa jau bus tavo planuose. Pradėk nuo 1 treniruotės: prie kiekvieno pratimo yra video, serijos ir kartojimai.</p><p class="tip">Kiekvieną seriją užsirašyk: svorį ir kartojimus. Kitą savaitę programėlė parodys, ką darei, ir bandysi pagerinti.</p></div></li>
    </ol>
  </div>
</section>
<section class="sec dark" aria-labelledby="help-h">
  <div class="wrap">
    <h2 id="help-h">Kažkas neveikia?</h2>
    <div class="help">
      <div><h3>Nerandu programos</h3><p>Patikrink, ar prisijungei tuo pačiu el. paštu, kuriuo pirkai. Jei vis tiek nėra, parašyk mums el. pašto adresą ir sutvarkysim per kelias valandas.</p></div>
      <div><h3>Pirkau kitu el. paštu</h3><p>Parašyk abu el. pašto adresus ir programą perkelsime į tavo paskyrą.</p></div>
      <div><h3>Gavau dovanų kuponą</h3><p>Atsisiųsk programėlę, susikurk paskyrą ir atsiųsk kupono kodą bei savo el. paštą. Programą įjungsime tą pačią arba kitą dieną.</p></div>
      <div><h3>Parašyk mums</h3><p>„Instagram“ žinute <a href="https://www.instagram.com/insane_lukas/" target="_blank" rel="noopener">@insane_lukas</a> arba <a href="mailto:lukas@insanecoaching.com">lukas@insanecoaching.com</a>.</p></div>
    </div>
  </div>
</section>
"""


def build():
    page("app/", "Atsisiųsk Insane Coaching PRO programėlę", "Insane Coaching PRO programėlė iPhone ir Android: Luko ir Paulinos programos, video prie kiekvieno pratimo, svorių istorija.", APP_BODY, REDIRECT_JS)
    page("pradzia/", "Pradėk: tavo programa Insane Coaching PRO programėlėje", "Kaip atsisiųsti programėlę, prisijungti ir rasti nupirktą programą.", START_BODY, DEVICE_JS)


if __name__ == "__main__":
    build()
