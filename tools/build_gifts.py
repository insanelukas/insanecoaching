#!/usr/bin/env python3
"""Surenka dovanos/index.html (Kalėdinės dovanos) ir dovanos/kuponas/index.html (dovanų kuponas PDF).

Paleidimas iš repozitorijos šaknies:  python3 tools/build_gifts.py  (taip pat iš tools/build.py).
Puslapių HTML ranka neredaguok.

Mokėjimo nuorodos (Stripe, Insane Coaching paskyra, 2026-12-13). Kainos jose fiksuotos:
pasibaigus akcijai, dovanos kortelė pati pasislepia (data-promo), o nuorodą reikia pakeisti nauja.
Po apmokėjimo Stripe nukreipia į /dovanos/kuponas/?d=<raktas>&s=<sesijos id>.
"""
import os, importlib.util

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _load(name, file):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, "tools", file))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


P = _load("planai_build", "build_planai.py")
S = _load("story_build", "story.py")
A, _b = P.A, P._b

CDN = "https://cdn.shopify.com/s/files/1/0442/3093/4694/files/"
STACK_PRICE = 109
# (pavadinimas, kas tai, kaina parduotuvėje, nuotrauka)
STACK = [("Insane Labs Pre-Workout", "550&nbsp;g, citrinų skonis", 49.90, CDN + "protein1_1.jpg?v=1787306933&width=600"),
         ("Creatine + Fiber guminukai", "Rūgščių obuolių arba sultingo arbūzo skonis", 34.50, CDN + "Gemini_Generated_Image_7ztiug7ztiug7zti.jpg?v=1795332569&width=600"),
         ("Insane Labs Protein", "448&nbsp;g, 14 porcijų po 25&nbsp;g baltymų", 34.90, CDN + "insane-labs-protein-448g-indelis-brownie.jpg?v=1795757515&width=600")]

# raktas: (pavadinimas, akcijos raktas PROMOS, Stripe nuoroda)
GIFTS = {
    "stack": ("INSANE STACK", None, "https://buy.stripe.com/9B6eVde20fSvfFLb7M9R61e"),
    "sedmenys": ("Paulinos sėdmenų programa", "s", "https://buy.stripe.com/14A7sL0baaybeBH3Fk9R61c"),
    "arm": ("INSANE ARM DAY", "a", "https://buy.stripe.com/00waEXf649u779fgs69R61d"),
}

GIFT_CSS = r"""
.gift-hero { position: relative; isolation: isolate; overflow: hidden; background: radial-gradient(70% 60% at 80% 10%, rgba(127, 196, 238, .28), transparent 70%), linear-gradient(180deg, var(--night), var(--night-2)); color: var(--on-dark); padding: clamp(6.5rem, 12vw, 8.5rem) 0 clamp(3rem, 7vw, 5rem); }
.gift-hero h1 { font: 800 clamp(3rem, 11vw, 6.6rem)/.86 var(--display); text-transform: uppercase; margin: 0; letter-spacing: -.01em; }
.gift-hero h1 span { display: block; color: var(--ice); }
.gift-hero .lead { max-width: 34rem; font-size: 1.12rem; color: var(--on-dark-2); margin: 1.2rem 0 0; }
.gift-hero .when { display: inline-block; margin-top: 1.4rem; padding: .6rem 1rem; border-radius: 999px; box-shadow: inset 0 0 0 1px rgba(191, 230, 255, .4); font-size: .92rem; }
.gifts { display: grid; gap: 1.4rem; margin-top: 2rem; }
@media (min-width: 900px) { .gifts { grid-template-columns: 1.25fr 1fr 1fr; align-items: start; } }
.gift { background: #fff; border-radius: var(--r); overflow: hidden; box-shadow: 0 1px 0 var(--line), 0 24px 60px rgba(11, 22, 34, .08); display: grid; }
.gift .ph { position: relative; overflow: hidden; aspect-ratio: 4 / 3; background: var(--frost-2); display: grid; grid-template-columns: repeat(3, 1fr); grid-template-rows: minmax(0, 1fr); gap: 2px; }
.gift .ph.one > * { position: absolute; inset: 0; }
.gift .ph img, .gift .ph video { width: 100%; height: 100%; object-fit: cover; display: block; }
.gift .ph.one { grid-template-columns: 1fr; }
.gift .ph.one img, .gift .ph.one video { object-position: 50% 25%; }
.gift .bd { padding: 1.3rem 1.3rem 1.5rem; display: grid; gap: .8rem; }
.gift h3 { font: 800 2rem/.95 var(--display); text-transform: uppercase; margin: 0; }
.gift .gtag { margin: 0; font-size: .8rem; font-weight: 700; letter-spacing: .02em; color: var(--steel); }
.gift ul { margin: 0; padding: 0; list-style: none; display: grid; gap: .45rem; }
.gift li { display: grid; grid-template-columns: 1fr auto; gap: .8rem; font-size: .95rem; border-bottom: 1px solid var(--line); padding-bottom: .45rem; }
.gift li small { display: block; color: var(--mute); font-size: .82rem; }
.gift li span:last-child { font-variant-numeric: tabular-nums; color: var(--mute); white-space: nowrap; }
.gift .sum { display: flex; align-items: baseline; gap: .7rem; flex-wrap: wrap; margin: .2rem 0 0; }
.gift .sum b { font: 800 2.6rem/1 var(--display); }
.gift .sum s { color: var(--mute); }
.gift .sum small { flex-basis: 100%; color: var(--mute); font-size: .85rem; }
.gift .btn { width: 100%; }
.gift.top { box-shadow: 0 0 0 2px var(--ink), 0 30px 70px rgba(11, 22, 34, .14); }
.gift .more { justify-self: center; color: var(--ink); font-weight: 600; font-size: .92rem; }
.gift .note { margin: 0; font-size: .85rem; color: var(--mute); }
.guar { display: grid; grid-template-columns: auto 1fr; gap: 1rem; align-items: center; margin-top: 2.2rem; padding: 1.1rem 1.3rem; border-radius: var(--r); background: #fff; box-shadow: 0 1px 0 var(--line); }
.guar b.n { font: 800 2.6rem/1 var(--display); }
.guar p { margin: 0; }
.how { display: grid; gap: 1rem; counter-reset: s; list-style: none; padding: 0; margin: 2rem 0 0; }
@media (min-width: 760px) { .how { grid-template-columns: repeat(3, 1fr); } }
.how li { counter-increment: s; padding: 1.3rem; border-radius: var(--r); background: rgba(255, 255, 255, .06); box-shadow: inset 0 0 0 1px rgba(191, 230, 255, .22); }
.how li::before { content: counter(s); display: block; font: 800 2.4rem/1 var(--display); color: var(--ice); margin-bottom: .5rem; }
.how h3 { margin: 0 0 .35rem; font-size: 1.1rem; }
.how p { margin: 0; color: var(--on-dark-2); }
.story-row { display: grid; gap: 2rem; align-items: center; }
@media (min-width: 860px) { .story-row { grid-template-columns: 1fr 1fr; } }
"""

STEPS = [("Apmokėk dovaną", "Kortele, „Apple Pay“ arba „Google Pay“ per „Stripe“. Sąskaitą gausi el. paštu."),
         ("Gauk kuponą", "Po apmokėjimo iš karto atsidaro kuponas su kodu, o nuoroda į jį ateina ir el. paštu. Įrašyk vardą ir palinkėjimą, išsaugok PDF arba atsispausdink."),
         ("Gavėjas pradeda", "Atsisiunčia „Insane Coaching PRO“, susikuria paskyrą ir atsiunčia kodą. Programą įjungiame tą pačią arba kitą dieną.")]

GIFT_FAQ = [
    ("Kada atkeliaus INSANE STACK?", "Rinkinį siunčiame Lietuvoje jūsų nurodytu adresu. Kad spėtų iki Kalėdų, užsakyk iki gruodžio 20&nbsp;d. Kuponą su programa gauni iš karto po apmokėjimo, tad jį gali įteikti ir anksčiau."),
    ("Kaip gavėjas gaus programą?", "Atsisiunčia programėlę „Insane Coaching PRO“, susikuria paskyrą ir atsiunčia kupono kodą bei paskyros el. paštą „Instagram“ žinute @insane_lukas arba į lukas@insanecoaching.com. Programą priskiriame jo paskyrai, ir ji atsiranda programėlėje."),
    ("Ar galiu dovanoti, jei nežinau gavėjo el. pašto?", "Taip. Kuponas nepririštas prie el. pašto, gavėjas kodą panaudos su savo paskyra."),
    ("Ar kuponą gausiu el. paštu?", "Taip. Kuponas atsidaro iš karto po apmokėjimo, o el. laiške su sąskaita yra nuoroda į jį. Atsidaręs nuorodą įrašyk sąskaitos numerį ir atsisiųsk kuponą PDF."),
    ("Iki kada galioja kuponas?", "12 mėnesių nuo apmokėjimo."),
    ("O jei programa netiks?", "Per 14 dienų nuo programos įjungimo parašyk mums ir grąžinsime pinigus už programą. Papildams galioja įprastos grąžinimo sąlygos, jei pakuotė neatidaryta."),
]


def page():
    s, a = P.PROMOS["s"], P.PROMOS["a"]
    value = sum(x[2] for x in STACK) + a[0]
    stack_rows = "\n".join('            <li><span>%s<small>%s</small></span><span>%s&nbsp;€</span></li>' % (n, d, ("%.2f" % p).replace(".", ",")) for n, d, p, _ in STACK)
    stack_rows += '\n            <li><span>INSANE ARM DAY programa<small>6 savaitės programėlėje, presas ir pump finišas</small></span><span>%d&nbsp;€</span></li>' % a[0]
    stack_ph = "".join('<img src="%s" width="600" height="600" alt="%s" loading="lazy" decoding="async">' % (u, n) for n, d, p, u in STACK)
    stack = '''      <article class="gift top" id="stack" aria-labelledby="stack-h">
        <div class="ph one"><img src="../img/dovanos/insane-stack-800.jpg" width="800" height="603" alt="Lukas komikso stiliumi su Insane Labs Pre-Workout, Creatine + Fiber guminukais ir Protein" loading="lazy" decoding="async" style="object-position: 50%% 30%%"></div>
        <div class="bd">
          <p class="gtag">Daugiausia dovanai</p>
          <h3 id="stack-h">INSANE STACK</h3>
          <ul>
%s
          </ul>
          <p class="sum"><b>%d&nbsp;€</b> <s><span class="vh">atskirai </span>%s&nbsp;€</s><small>Atskirai kainuotų %s&nbsp;€. Siuntimas Lietuvoje nemokamas. Baltymų ir guminukų skonį pasirinksi apmokėjimo metu.</small></p>
          <a class="btn btn-ink" href="%s" data-ev="gift" data-item="stack">Dovanoti INSANE STACK</a>
          <p class="note">Užsakyk iki gruodžio 20&nbsp;d., kad spėtų iki Kalėdų.</p>
          <a class="more" href="kuponas/?d=stack">Peržiūrėti kuponą</a>
        </div>
      </article>''' % (stack_rows, STACK_PRICE, ("%.2f" % value).replace(".", ","), ("%.2f" % value).replace(".", ","), GIFTS["stack"][2])
    sed = '''      <article class="gift" id="sedmenys" aria-labelledby="sed-h" data-promo="s">
        <div class="ph one"><img src="../img/sedmenys/k-selfie-600.webp?v=3" width="600" height="900" alt="Paulina ir Lukas sporto salėje" loading="lazy" decoding="async"></div>
        <div class="bd">
          <p class="gtag">Jai</p>
          <h3 id="sed-h">Paulinos sėdmenų programa</h3>
          <p class="note">8 savaitės, 2 treniruotės per savaitę, video prie kiekvieno pratimo ir 3 bonusai.</p>
          <p class="sum"><b>%d&nbsp;€</b> <s><span class="vh">įprasta kaina </span>%d&nbsp;€</s><small>Dovanų kaina iki %s</small></p>
          <a class="btn btn-ink" href="%s" data-ev="gift" data-item="sedmenys">Dovanoti programą</a>
          <a class="more" href="kuponas/?d=sedmenys">Peržiūrėti kuponą</a>
        </div>
      </article>''' % (s[0], s[1], s[3], GIFTS["sedmenys"][2])
    arm = '''      <article class="gift" id="arm" aria-labelledby="arm-h" data-promo="a">
        <div class="ph one"><video autoplay muted loop playsinline preload="metadata" poster="../img/story/s2.jpg" width="720" height="1280"><source src="../img/story/s2.mp4" type="video/mp4"></video></div>
        <div class="bd">
          <p class="gtag">Jam (ar jai)</p>
          <h3 id="arm-h">INSANE ARM DAY</h3>
          <p class="note">6 savaičių rankų programa su dviem lygiais, presu ir 10 min. pump finišu.</p>
          <p class="sum"><b>%d&nbsp;€</b> <s><span class="vh">įprasta kaina </span>%d&nbsp;€</s><small>Dovanų kaina iki %s</small></p>
          <a class="btn btn-ink" href="%s" data-ev="gift" data-item="arm">Dovanoti programą</a>
          <a class="more" href="kuponas/?d=arm">Peržiūrėti kuponą</a>
        </div>
      </article>''' % (a[0], a[1], a[3], GIFTS["arm"][2])
    steps = "\n".join("      <li><h3>%s</h3><p>%s</p></li>" % x for x in STEPS)
    faq = "\n".join("      <details><summary>%s</summary><p>%s</p></details>" % q for q in GIFT_FAQ)
    promos = "{%s}" % ", ".join('%s: "%s"' % (k, v[2]) for k, v in P.PROMOS.items())
    html = HTML.replace("@@GIFTS@@", "\n".join([stack, sed, arm])).replace("@@STEPS@@", steps).replace("@@FAQ@@", faq)
    html = html.replace("@@STORY@@", S.html("../", "#dovanos", "Rinktis dovaną", "story_gifts"))
    rep = {"@@FONTS@@": A.FONTS, "@@CSS@@": P.CSS.strip().replace("@@CHECK@@", P.CHECK) + GIFT_CSS + S.CSS,
           "@@CONSENT@@": _b.consent_script(), "@@SCRIPT@@": SCRIPT.replace("@@PROMOS@@", promos) + "\n" + S.script()}
    _b.write("dovanos/index.html", _b.fill(html, rep))


SCRIPT = r"""(function () {
  var P = @@PROMOS@@;
  function tick() {
    var now = Date.now();
    Object.keys(P).forEach(function (k) { var over = new Date(P[k]).getTime() <= now; document.querySelectorAll('[data-promo="' + k + '"]').forEach(function (e) { e.hidden = over; }); });
  }
  tick(); setInterval(tick, 60000);
  function consent() { try { return localStorage.getItem("ic-consent"); } catch (e) { return null; } }
  document.querySelectorAll("[data-ev]").forEach(function (a) {
    a.addEventListener("click", function () {
      var item = a.getAttribute("data-item") || "";
      try { window.dataLayer.push({ event: a.getAttribute("data-ev") === "gift" ? "gift_click" : "program_click", item: item }); } catch (e) {}
      if (consent() !== "all") return;
      try {
        if (a.getAttribute("data-ev") === "gift") {
          if (window.gtag) window.gtag("event", "begin_checkout", { items: [{ item_name: "gift_" + item }] });
          if (window.fbq) window.fbq("track", "InitiateCheckout", { content_name: "gift_" + item });
        }
      } catch (e) {}
    });
  });
})();"""

HTML = r"""<!DOCTYPE html>
<html lang="lt">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Kalėdinės dovanos sportuojančiam: programos ir INSANE STACK | Insane Coaching</title>
<meta name="description" content="Padovanok IFBB PRO Luko programą arba INSANE STACK rinkinį su papildais. Dovanų kuponą PDF gauni iš karto po apmokėjimo.">
<link rel="canonical" href="https://insanecoaching.com/dovanos/">
<meta property="og:url" content="https://insanecoaching.com/dovanos/">
<meta property="og:type" content="website">
<meta property="og:title" content="Kalėdinės dovanos sportuojančiam">
<meta property="og:description" content="INSANE STACK, Paulinos sėdmenų programa arba INSANE ARM DAY. Kuponą gauni iš karto.">
<meta property="og:image" content="https://insanecoaching.com/img/og-planai.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#071019">
<link rel="icon" href="../favicon.svg" type="image/svg+xml">
<link rel="icon" href="../favicon-32.png" sizes="32x32" type="image/png">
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
    <a class="brand" href="../#lt" aria-label="Insane Coaching, pagrindinis puslapis"><b>INSANE COACHING</b><span>Lukas Smagurauskas</span></a>
    <a class="bar-link" href="https://insanecoaching.app/planai/">Visi planai</a>
  </div>
</header>
<main>
<section class="gift-hero" aria-labelledby="top-h">
  <div class="wrap">
    <h1 id="top-h">Kalėdinės dovanos<span>sportuojančiam</span></h1>
    <p class="lead">Luko arba Paulinos programa programėlėje, o INSANE STACK rinkinyje dar ir papildai. Dovanų kuponą su kodu gauni iš karto po apmokėjimo.</p>
    <p class="when">INSANE STACK užsakyk iki gruodžio 20&nbsp;d., kad spėtų iki Kalėdų</p>
  </div>
</section>
<section class="sec light" id="dovanos" aria-labelledby="dov-h">
  <div class="wrap">
    <h2 id="dov-h">Išsirink dovaną</h2>
    <div class="gifts">
@@GIFTS@@
    </div>
    <div class="guar"><b class="n">14</b><p><b>dienų garantija programoms.</b> Jei programa netiks, per 14 dienų nuo jos įjungimo parašyk ir grąžinsime pinigus.</p></div>
  </div>
</section>
<section class="sec dark" aria-labelledby="how-h">
  <div class="wrap">
    <h2 id="how-h">Kaip veikia dovana</h2>
    <ol class="how">
@@STEPS@@
    </ol>
    <div class="story-row" style="margin-top: clamp(3rem, 7vw, 5rem)">
      <div>
        <h2>Kas tas Lukas</h2>
        <p class="sub">IFBB PRO nuo 2026 m. lapkričio. 11 metų treneriu, daugiau nei 3&nbsp;000 klientų pokyčių. Programose yra tie patys pratimai, kuriuos jis daro pats.</p>
      </div>
@@STORY@@
    </div>
  </div>
</section>
<section class="sec light" aria-labelledby="duk-h">
  <div class="wrap">
    <h2 id="duk-h">Dažni klausimai</h2>
    <div class="faq">
@@FAQ@@
    </div>
    <p class="ask" style="margin-top: 2rem">Klausimų? Parašyk „Instagram“ žinute <a href="https://www.instagram.com/insane_lukas/" target="_blank" rel="noopener">@insane_lukas</a>.</p>
  </div>
</section>
</main>
<footer class="foot">
  <div class="wrap">
    <p><b>Insane Coaching, UAB</b><br>Įmonės kodas 305858689<br>Vilnius, Lietuva</p>
    <p class="links"><a href="https://insanecoaching.app/planai/">Visi planai</a><a href="../sedmenys/">Paulinos sėdmenų programa</a><a href="../arm-day/">INSANE ARM DAY</a><a href="../pradzia/">Jau nusipirkai? Pradėk čia</a><a href="../privatumas/#lt">Privatumas</a><button type="button" id="cc-again">Slapukai</button></p>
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

# ---------------- Kuponas ----------------

COUPON = r"""<!DOCTYPE html>
<html lang="lt">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Dovanų kuponas | Insane Coaching</title>
<meta name="robots" content="noindex">
<meta name="theme-color" content="#071019">
<link rel="icon" href="../../favicon.svg" type="image/svg+xml">
<script>window.dataLayer = window.dataLayer || [];</script>
<style>
@@FONTS@@
:root { --night: #071019; --ice: #BFE6FF; --ice-2: #7FC4EE; --frost: #EEF3F7; --ink: #0B1622; --mute: #47596B; --line: #D2DCE5;
  --display: "Barlow Condensed", "Arial Narrow", Impact, sans-serif; --sans: "Instrument Sans", system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; }
*, *::before, *::after { box-sizing: border-box; }
[hidden] { display: none !important; }
body { margin: 0; font: 400 1rem/1.5 var(--sans); color: var(--ink); background: var(--frost); -webkit-font-smoothing: antialiased; }
.wrap { width: min(100% - 2rem, 62rem); margin-inline: auto; }
.top { background: var(--night); color: #EAF3FA; padding: 2.2rem 0 2.4rem; }
.top h1 { font: 800 clamp(2.4rem, 8vw, 4rem)/.9 var(--display); text-transform: uppercase; margin: 0; }
.top p { margin: .8rem 0 0; color: #B4C6D6; max-width: 38rem; }
.grid { display: grid; gap: 2rem; padding: 2rem 0 4rem; }
@media (min-width: 900px) { .grid { grid-template-columns: 1.35fr 1fr; align-items: start; } }
.card { position: relative; overflow: hidden; aspect-ratio: 210 / 148; border-radius: 22px; color: #fff; padding: 6% 6.5%; display: grid; grid-template-rows: auto 1fr auto; gap: 3%;
  background: radial-gradient(60% 70% at 85% 10%, rgba(127, 196, 238, .45), transparent 70%), radial-gradient(50% 60% at 0% 100%, rgba(191, 230, 255, .18), transparent 70%), linear-gradient(160deg, #0B1A28, #071019 70%);
  box-shadow: 0 30px 80px rgba(7, 16, 25, .35); container-type: inline-size; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.card::after { content: ""; position: absolute; inset: 3.2%; border: 1px solid rgba(191, 230, 255, .35); border-radius: 14px; pointer-events: none; }
.card .head { display: flex; justify-content: space-between; align-items: baseline; font: 700 2.6cqw/1 var(--sans); letter-spacing: .08em; }
.card .head span { color: var(--ice); }
.card .mid { align-self: center; }
.card .kind { margin: 0; color: var(--ice); font: 700 2.6cqw/1.2 var(--sans); }
.card h2 { margin: 1.2cqw 0 0; font: 800 10.5cqw/.86 var(--display); text-transform: uppercase; }
.card .what { margin: 1.6cqw 0 0; font-size: 2.5cqw; color: #CFE0EC; max-width: 80%; }
.card .who { margin: 2.6cqw 0 0; font-size: 2.9cqw; }
.card .who b { color: #fff; }
.card .msg { margin: 1cqw 0 0; font-size: 2.7cqw; font-style: italic; color: #DCEAF4; max-width: 85%; }
.card .foot { display: grid; grid-template-columns: 1fr auto; gap: 3cqw; align-items: end; font-size: 2.15cqw; color: #CFE0EC; }
.card .foot ol { margin: 0; padding-left: 1.1em; }
.card .code { text-align: right; }
.card .code small { display: block; color: var(--ice); letter-spacing: .08em; font-weight: 700; }
.card .code b { font: 800 5.4cqw/1 var(--display); letter-spacing: .04em; }
.panel { background: #fff; border-radius: 22px; padding: 1.4rem; box-shadow: 0 1px 0 var(--line); display: grid; gap: 1rem; }
.panel h2 { margin: 0; font-size: 1.15rem; }
label { display: grid; gap: .35rem; font-weight: 600; font-size: .92rem; }
input, textarea { font: inherit; padding: .8rem .9rem; border-radius: 12px; border: 1px solid var(--line); background: var(--frost); width: 100%; }
textarea { min-height: 5rem; resize: vertical; }
input:focus-visible, textarea:focus-visible, .btn:focus-visible { outline: 3px solid var(--ice-2); outline-offset: 2px; }
.btn { display: inline-flex; justify-content: center; align-items: center; min-height: 3.2rem; padding: .8rem 1.3rem; border-radius: 999px; border: 0; font: 700 1rem/1 var(--sans); cursor: pointer; text-decoration: none; background: var(--ink); color: #fff; }
.btn.line { background: transparent; color: var(--ink); box-shadow: inset 0 0 0 1.5px var(--ink); }
.ok { margin: 0; padding: .9rem 1rem; border-radius: 14px; background: #E5F4EA; color: #0F4A25; font-size: .95rem; }
.demo { margin: 0; padding: .9rem 1rem; border-radius: 14px; background: #FFF3D6; color: #5A3F00; font-size: .95rem; }
.steps { margin: 0; padding-left: 1.2rem; display: grid; gap: .5rem; color: var(--mute); }
.steps b { color: var(--ink); }
.small { font-size: .88rem; color: var(--mute); margin: 0; }
.small a, .steps a { color: inherit; }
@page { size: A5 landscape; margin: 0; }
@media print {
  body { background: #fff; }
  .top, .panel, .noprint { display: none !important; }
  .grid { display: block; padding: 0; }
  .wrap { width: 100%; }
  .card { width: 210mm; height: 148mm; aspect-ratio: auto; border-radius: 0; box-shadow: none; }
}
</style>
</head>
<body>
<header class="top">
  <div class="wrap">
    <h1>Tavo dovanų kuponas</h1>
    <p>Įrašyk, kam dovana, ir išsaugok kuponą PDF formatu arba atsispausdink. Kodą gavėjas panaudos programėlėje „Insane Coaching PRO“.</p>
  </div>
</header>
<main class="wrap grid">
  <section aria-label="Kuponas">
    <article class="card" id="card">
      <p class="head">INSANE COACHING <span>DOVANŲ KUPONAS</span></p>
      <div class="mid">
        <p class="kind" id="c-kind">Dovana tau</p>
        <h2 id="c-title">INSANE STACK</h2>
        <p class="what" id="c-what"></p>
        <p class="who" id="c-who" hidden></p>
        <p class="msg" id="c-msg" hidden></p>
      </div>
      <div class="foot">
        <ol>
          <li>Atsisiųsk „Insane Coaching PRO“: insanecoaching.com/app</li>
          <li>Susikurk paskyrą</li>
          <li>Atsiųsk kodą ir paskyros el. paštą: IG @insane_lukas arba lukas@insanecoaching.com</li>
        </ol>
        <p class="code"><small>KODAS</small><b id="c-code">IC-PAVYZDYS</b></p>
      </div>
    </article>
  </section>
  <aside class="panel" aria-labelledby="p-h">
    <p class="ok" id="paid" hidden>Ačiū, apmokėjimas gautas. Sąskaitą ir kvitą atsiuntėme el. paštu. Kuponą su šiuo kodu gali atsidaryti bet kada iš šios nuorodos: išsaugok ją.</p>
    <p class="demo" id="demo" hidden>Tai kupono pavyzdys. Jei jau nupirkai dovaną, įrašyk sąskaitos numerį iš laiško ir kuponas bus su tavo kodu. Dar neturi? <a href="../">Rinktis dovaną</a></p>
    <label id="inv-l" hidden>Sąskaitos numeris iš laiško<input id="f-inv" maxlength="30" autocomplete="off" placeholder="Pvz., A1B2C3D4-0001"></label>
    <h2 id="p-h">Kam dovana?</h2>
    <label>Kam dovanoji<input id="f-to" maxlength="40" autocomplete="off" placeholder="Pvz., Tomui"></label>
    <label>Kas dovanoja<input id="f-from" maxlength="40" autocomplete="off" placeholder="Pvz., Rūta"></label>
    <label>Palinkėjimas (nebūtina)<textarea id="f-msg" maxlength="140" placeholder="Pvz., Stiprių 2027-ųjų!"></textarea></label>
    <button class="btn" type="button" id="print">Išsaugoti PDF arba spausdinti</button>
    <p class="small">Telefone pasirink „Spausdinti“, tada „Išsaugoti kaip PDF“ arba „Bendrinti“. Kompiuteryje „Paskirties vieta: išsaugoti kaip PDF“.</p>
    <ol class="steps noprint" id="stack-note" hidden>
      <li><b>Papildus siunčiame paštu</b> tavo nurodytu adresu. Apie išsiuntimą parašysime el. paštu.</li>
      <li>INSANE ARM DAY programą gavėjas įsijungs su šiuo kodu.</li>
    </ol>
    <p class="small">Kuponas galioja 12 mėnesių. Klausimai: <a href="https://www.instagram.com/insane_lukas/" target="_blank" rel="noopener">@insane_lukas</a> arba <a href="mailto:lukas@insanecoaching.com">lukas@insanecoaching.com</a>.</p>
  </aside>
</main>
<script>
@@PURCHASE_JS@@
(function () {
  var D = {
    stack: { t: "INSANE STACK", w: "INSANE ARM DAY programa programėlėje + Pre-Workout, Creatine + Fiber guminukai ir Protein. Papildai atkeliaus paštu." },
    sedmenys: { t: "Paulinos sėdmenų programa", w: "8 savaičių programa programėlėje „Insane Coaching PRO“: 2 treniruotės per savaitę, video prie kiekvieno pratimo." },
    arm: { t: "INSANE ARM DAY", w: "6 savaičių Luko rankų programa programėlėje „Insane Coaching PRO“, su presu ir pump finišu." }
  };
  var q = new URLSearchParams(location.search), key = D[q.get("d")] ? q.get("d") : "stack", s = q.get("s") || "", real = /^cs_(live|test)_[A-Za-z0-9]{8,}$/.test(s);
  var $ = function (id) { return document.getElementById(id); };
  $("c-title").textContent = D[key].t; $("c-what").textContent = D[key].w;
  $("c-code").textContent = real ? "IC-" + s.slice(-8).toUpperCase() : "IC-PAVYZDYS";
  $(real ? "paid" : "demo").hidden = false; $("inv-l").hidden = real;
  function inv() { var v = $("f-inv").value.toUpperCase().replace(/[^A-Z0-9-]/g, ""); if (!real) $("c-code").textContent = v ? "IC-" + v : "IC-PAVYZDYS"; return v; }
  $("f-inv").addEventListener("input", function () { inv(); draw(); });
  $("stack-note").hidden = key !== "stack";
  var store = "ic-gift-" + (real ? s.slice(-8) : "inv-" + key);
  function load() { try { return JSON.parse(localStorage.getItem(store)) || {}; } catch (e) { return {}; } }
  function save(v) { try { localStorage.setItem(store, JSON.stringify(v)); } catch (e) {} }
  var v = load(); if (v.inv) $("f-inv").value = v.inv; inv(); $("f-to").value = v.to || ""; $("f-from").value = v.from || ""; $("f-msg").value = v.msg || "";
  function draw() {
    var to = $("f-to").value.trim(), fr = $("f-from").value.trim(), m = $("f-msg").value.trim();
    $("c-kind").textContent = to ? "Dovana " + to : "Dovana tau";
    $("c-who").hidden = !fr; $("c-who").textContent = fr ? "Dovanoja: " + fr : "";
    $("c-msg").hidden = !m; $("c-msg").textContent = m ? "„" + m + "“" : "";
    save({ to: to, from: fr, msg: m, inv: $("f-inv").value });
  }
  ["f-to", "f-from", "f-msg"].forEach(function (id) { $(id).addEventListener("input", draw); });
  draw();
  $("print").addEventListener("click", function () { window.print(); });
  if (real) { try { icPurchase({ value: { stack: 109, sedmenys: 45, arm: 15 }[key], item: "gift_" + key, order: s }); } catch (e) {} }
})();
</script>
</body>
</html>
"""


def coupon():
    T = _load("thanks_build", "build_thanks.py")
    _b.write("dovanos/kuponas/index.html", COUPON.replace("@@FONTS@@", A.FONTS.replace("../fonts/", "../../fonts/")).replace("@@PURCHASE_JS@@", T.PURCHASE_JS.strip()))


def build():
    page()
    coupon()


if __name__ == "__main__":
    build()
