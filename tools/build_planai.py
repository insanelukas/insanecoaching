#!/usr/bin/env python3
"""Surenka planai/index.html: visų planų puslapis (ledo tema, 2026-12-12).

Paleidimas iš repozitorijos šaknies:  python3 tools/build_planai.py
(taip pat paleidžiamas iš tools/build.py). Puslapio HTML ranka neredaguok.

Kainos ir akcijų pabaigos: PROMOS žemiau. Po termino puslapis pats rodo įprastą kainą,
bet programėlėje kainą reikia pakeisti ranka.
"""
import os, importlib.util

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _load(name, file):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, "tools", file))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


A = _load("arm_build", "build_arm.py")   # šriftai, nuotraukos (img/arm), klientų nuotraukos
ST = _load("story_build", "story.py")      # Luko istorijos (img/story)
_b = A._b                                # bendri pagalbininkai: consent_script, write, fill, pic

APP = "https://www.insanecoaching.app"
IOS = "https://apps.apple.com/app/id6756788962"
ANDROID = "https://play.google.com/store/apps/details?id=com.insanepersona.coachpro"

# raktas: (akcijos kaina, įprasta kaina, pabaiga, pabaigos data žodžiais, kitos dienos data žodžiais)
PROMOS = {
    "s": (45, 95, "2026-12-26T23:59:59+02:00", "gruodžio 26&nbsp;d.", "gruodžio 27&nbsp;d."),
    "a": (15, 29, "2026-12-26T23:59:59+02:00", "gruodžio 26&nbsp;d.", "gruodžio 27&nbsp;d."),
}

# (pavadinimas, kaina per mėnesį, tekstas po pavadinimu, mėnesiai, ar rekomenduojamas, visa suma)
TIERS = [("9 mėnesiai", 160, "1&nbsp;440&nbsp;€ už 9 mėnesius", 9, False, 1440),
         ("6 mėnesiai", 190, "1&nbsp;140&nbsp;€ už 6 mėnesius", 6, False, 1140),
         ("3 mėnesiai", 250, "750&nbsp;€ už 3 mėnesius", 3, True, 750),
         ("1 mėnuo", 300, "300&nbsp;€ už mėnesį", 1, False, 300)]
FEATS = ["Individualus sporto planas",
         "Vaizdo instrukcija prie kiekvieno pratimo",
         "Mitybos planas su kalorijomis ir makroelementais",
         "Rekomendacijos prieš ir po treniruotės",
         "Savaitiniai progreso check-in'ai",
         "Grįžtamasis ryšys ir rekomendacijos",
         "Nuolatinis bendravimas su Luku",
         "Kas mėnesį atnaujinamas planas"]

# (failas img/arm, plotis, aukštis, užrašas, alt)
PROOF = [("c-4m", 720, 956, "4 mėnesiai", "Kliento nuotraukos prieš ir po keturių mėnesių"),
         ("c-recomp", 720, 720, "Mažiau riebalų, daugiau raumenų", "Kliento nuotraukos prieš ir po rekompozicijos"),
         ("c-9", 720, 403, "12 savaičių", "Kliento nuotraukos prieš ir po 12 savaičių"),
         ("c-47", 720, 719, "−47 kg", "Kliento nuotraukos prieš ir po: numetė 47 kg")]

# Daugiau klientų pokyčių juostoje (img/r-*.jpg): failas, plotis, aukštis, užrašas
MORE = [("r-12", 720, 700, "Kliento pokytis"), ("r-58", 720, 720, "Tas pats svoris, 58&nbsp;kg"),
        ("r-15", 720, 700, "−15&nbsp;kg"), ("r-her-side", 720, 721, "Klientės pokytis"),
        ("r-7", 720, 774, "Klientės pokytis"), ("r-medal", 720, 700, "Kliento pokytis"),
        ("r-abs", 720, 719, "Kliento pokytis"), ("r-4y", 720, 674, "Kliento pokytis"),
        ("r-8-2", 720, 581, "−8,2&nbsp;kg"), ("r-lean", 720, 771, "Kliento pokytis"),
        ("r-9-5", 720, 737, "−9,5&nbsp;kg"), ("r-16", 720, 572, "Klientės pokytis")]

COMPARE = [("Kaina", "15–45&nbsp;€ vieną kartą", "160–300&nbsp;€ per mėnesį"),
           ("Planas", "Paruoštas, tas pats visiems", "Sudarytas tau pagal kūną, tikslą ir grafiką"),
           ("Mityba", "Baltymų gairės sėdmenų programoje", "Mitybos planas su kalorijomis ir makroelementais"),
           ("Priežiūra", "Treniruojiesi savarankiškai", "Savaitiniai check-in'ai ir grįžtamasis ryšys"),
           ("Bendravimas su Luku", "Nėra", "Nuolat, programėlėje"),
           ("Pradžia", "Iškart po apmokėjimo", "Po nemokamo pokalbio")]

FAQ = [("Kaip gausiu programą?", "Programos puslapyje paspaudi pirkimo mygtuką, susikuri paskyrą ir apmoki kortele per „Stripe“. Programa iš karto atsiranda programėlėje „Insane Coaching PRO“ (iPhone ir Android). Prisijungi tuo pačiu el. paštu. Visi žingsniai: <a href=\"../pradzia/\">pradžia programėlėje</a>."),
       ("Ar mokėsiu kas mėnesį?", "Ne. Už programą moki vieną kartą, prieiga lieka visam laikui. Kas mėnesį mokamas tik 1:1 koučingas su Luku."),
       ("Ar tiks, jei sportuoju neseniai?", "Taip. Abiejose programose yra du lygiai: pradėk nuo LVL 1 ir svorį rinkis tokį, kad technika išliktų iki paskutinio kartojimo. Prie kiekvieno pratimo yra vaizdo instrukcija."),
       ("Ar reikia sporto salės?", "Taip, abi programos sudarytos sporto salei."),
       ("Ką daryti, jei salėje nėra kurio nors aparato?", "Prie kiekvieno pratimo parašyta, kuo jį pakeisti."),
       ("Ar gausiu asmeninę Luko priežiūrą?", "Programa skirta savarankiškoms treniruotėms: gauni paruoštą planą ir vaizdo instrukcijas. Asmeninis sporto ir mitybos planas, savaitinė progreso peržiūra ir atsakymai į klausimus yra 1:1 koučingas su Luku."),
       ("O jei programa netiks?", "Per 14 dienų nuo pirkimo parašyk @insane_lukas arba lukas@insanecoaching.com ir grąžinsiu pinigus."),
       ("Ar galiu padovanoti programą?", "Taip. <a href=\"../dovanos/\">Dovanų puslapyje</a> apmoki ir iš karto gauni kuponą PDF su kodu."),
       ("Kur užduoti klausimą prieš perkant?", "Parašyk „Instagram“ žinute @insane_lukas arba @paulina.smag.")]

CHECK = _b.uri("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'><path d='M6.5 12.5l3.5 3.5 7.5-8' fill='none' stroke='#0B1622' stroke-width='2.6' stroke-linecap='round' stroke-linejoin='round'/></svg>")

CSS = r"""
:root { --night: #071019; --night-2: #0B1A28; --deep: #0F2537; --ice: #BFE6FF; --ice-2: #7FC4EE; --steel: #33465A;
  --frost: #EEF3F7; --frost-2: #E3EBF2; --ink: #0B1622; --mute: #47596B; --line: #D2DCE5;
  --on-dark: #EAF3FA; --on-dark-2: #B4C6D6;
  --display: "Barlow Condensed", "Arial Narrow", Impact, sans-serif; --sans: "Instrument Sans", system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  --gut: clamp(1.1rem, 4.5vw, 2rem); --r: 24px; }
*, *::before, *::after { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; scroll-behavior: smooth; scroll-padding-top: 1rem; }
body { margin: 0; font: 400 1rem/1.55 var(--sans); color: var(--ink); background: var(--frost); -webkit-font-smoothing: antialiased; overflow-x: clip; }
img, video { max-width: 100%; display: block; }
h1, h2, h3, p, ul, ol, figure { margin: 0; }
a { color: inherit; }
button, input { font: inherit; }
.wrap { width: min(100% - 2 * var(--gut), 76rem); margin-inline: auto; }
.vh { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
:focus-visible { outline: 2px solid var(--ice-2); outline-offset: 3px; border-radius: 6px; }
.light :focus-visible { outline-color: var(--ink); }
h2 { font: 800 clamp(2.5rem, 7vw, 4.4rem)/.9 var(--display); text-transform: uppercase; letter-spacing: -.005em; text-wrap: balance; }
h3 { font: 800 1.65rem/1 var(--display); text-transform: uppercase; }
.sub { margin-top: .9rem; max-width: 38rem; font-size: 1.08rem; color: var(--mute); }
.sec { padding: clamp(4rem, 9vw, 6.5rem) 0; }
.btn { display: inline-flex; align-items: center; justify-content: center; gap: 0; min-height: 3.3rem; padding: .8rem 1.5rem; border-radius: 999px; border: 0; cursor: pointer;
  font: 800 1.12rem/1 var(--display); letter-spacing: .06em; text-transform: uppercase; text-decoration: none; text-align: center; transition: background .2s, color .2s, transform .2s; }
.btn:active { transform: translateY(1px); }
.btn-ink { background: var(--ink); color: #fff; } .btn-ink:hover { background: var(--steel); }
.btn-ice { background: #fff; color: var(--ink); box-shadow: 0 10px 34px rgba(127, 196, 238, .25); } .btn-ice:hover { background: var(--ice); }
.btn-line { background: transparent; color: var(--ink); box-shadow: inset 0 0 0 1.5px var(--ink); } .btn-line:hover { background: #fff; }

/* juosta ir antraštė */
.ribbon { margin: 0; background: #04090E; color: var(--on-dark); font-size: .8rem; line-height: 1.35; text-align: center; padding: .55rem var(--gut); }
.ribbon b { font-weight: 600; color: #fff; }
.ribbon > span { display: inline-block; margin: 0 .5rem; }
.ribbon [data-left] { font-variant-numeric: tabular-nums; }
.bar { position: absolute; left: 0; right: 0; z-index: 6; color: #fff; }
.bar .wrap { min-height: 4.2rem; display: flex; align-items: center; justify-content: space-between; gap: 1rem; }
.brand { text-decoration: none; display: grid; gap: .15rem; }
.brand b { font: 800 1.25rem/1 var(--display); letter-spacing: .14em; }
.brand span { font-size: .72rem; color: var(--on-dark-2); letter-spacing: .04em; }
.bar-link { font-size: .85rem; font-weight: 600; text-decoration: none; padding: .6rem 1rem; border-radius: 999px; background: rgba(255, 255, 255, .08); box-shadow: inset 0 0 0 1px rgba(191, 230, 255, .35); backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); }
.bar-link:hover { background: rgba(255, 255, 255, .16); }

/* hero: poliarinė naktis */
.hero { position: relative; isolation: isolate; overflow: hidden; color: var(--on-dark);
  background: radial-gradient(70rem 36rem at 78% -12%, rgba(127, 196, 238, .30), transparent 62%), radial-gradient(50rem 30rem at -5% 105%, rgba(70, 120, 170, .28), transparent 60%), linear-gradient(180deg, var(--night) 0%, var(--night-2) 58%, var(--deep) 100%);
  padding: clamp(6.2rem, 12vw, 8rem) 0 clamp(4.5rem, 9vw, 6.5rem); }
.hero::before { content: ""; position: absolute; z-index: -2; left: -15%; right: -15%; top: -35%; height: 95%; pointer-events: none;
  background: conic-gradient(from 210deg at 62% 45%, transparent 0deg, rgba(120, 205, 255, .34) 55deg, rgba(190, 245, 255, .16) 105deg, transparent 160deg, rgba(95, 150, 225, .22) 240deg, transparent 315deg);
  filter: blur(70px); animation: aurora 28s ease-in-out infinite alternate; }
.hero::after { content: ""; position: absolute; inset: 0; z-index: -1; pointer-events: none;
  background-image: linear-gradient(rgba(191, 230, 255, .07) 1px, transparent 1px), linear-gradient(90deg, rgba(191, 230, 255, .07) 1px, transparent 1px); background-size: 56px 56px;
  -webkit-mask-image: radial-gradient(75% 70% at 70% 35%, #000 25%, transparent 78%); mask-image: radial-gradient(75% 70% at 70% 35%, #000 25%, transparent 78%); }
@keyframes aurora { from { transform: translate3d(-5%, 0, 0) rotate(0deg); } to { transform: translate3d(5%, 4%, 0) rotate(9deg); } }
.horizon { position: absolute; left: 0; right: 0; bottom: 0; height: 1px; background: linear-gradient(90deg, transparent, rgba(191, 230, 255, .75), transparent); }
.hero-grid { display: grid; gap: 3rem; align-items: center; }
@media (min-width: 60rem) { .hero-grid { grid-template-columns: minmax(0, 1.08fr) minmax(0, .92fr); gap: 4rem; } }
.hero h1 { font: 800 clamp(3.4rem, 11vw, 7.2rem)/.84 var(--display); text-transform: uppercase; letter-spacing: -.01em; color: #fff; }
.hero h1 span { display: block; font-weight: 700; color: var(--ice); }
.lead { margin-top: 1.3rem; max-width: 34rem; font-size: clamp(1.08rem, 2.2vw, 1.22rem); line-height: 1.5; color: var(--on-dark); }
.goal { margin-top: 1.9rem; }
.goal p { font-size: .9rem; font-weight: 600; color: var(--on-dark-2); }
.chips { list-style: none; padding: 0; margin: .7rem 0 0; display: flex; flex-wrap: wrap; gap: .55rem; }
.chips a { display: inline-flex; align-items: center; gap: .55rem; min-height: 2.9rem; padding: .55rem 1.05rem; border-radius: 999px; text-decoration: none; font-weight: 600; font-size: .98rem; color: #fff;
  background: rgba(255, 255, 255, .07); box-shadow: inset 0 0 0 1px rgba(191, 230, 255, .38); backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); transition: background .2s, box-shadow .2s; }
.chips a:hover { background: rgba(191, 230, 255, .16); box-shadow: inset 0 0 0 1px rgba(191, 230, 255, .8); }
.chips small { font-size: .8rem; font-weight: 500; color: var(--ice); }
.visual { position: relative; }
.hero-phone { position: absolute; z-index: 3; left: -1%; top: 30%; width: 32%; max-width: 11rem; height: auto; border-radius: 1.3rem; box-shadow: 0 0 0 5px #0F1B27, 0 0 0 6px rgba(191, 230, 255, .35), 0 24px 60px rgba(0, 0, 0, .55); transform: rotate(-4deg); }
@media (min-width: 60rem) { .hero-phone { left: -13%; top: 7%; } }
.pers { margin: 1.1rem 0 0; font-size: .95rem; color: var(--on-dark-2); max-width: 34rem; }
.pers b { color: #fff; }
.pers a { color: var(--ice); font-weight: 700; white-space: nowrap; }
.auth { list-style: none; padding: 0; margin: 1.3rem 0 0; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: .5rem; max-width: 34rem; }
.auth li { display: grid; align-content: start; gap: .2rem; padding: .75rem .6rem .8rem; border-radius: 14px; background: rgba(191, 230, 255, .07); box-shadow: inset 0 0 0 1px rgba(191, 230, 255, .22); }
.auth .ic { width: 1.5rem; height: 1.5rem; color: var(--ice); margin-bottom: .3rem; }
.auth b { font: 800 clamp(1.1rem, 5vw, 1.45rem)/1 var(--display); text-transform: uppercase; color: #fff; white-space: nowrap; }
.auth span { font-size: .74rem; line-height: 1.25; color: var(--on-dark-2); }
@media (min-width: 600px) { .auth { gap: .8rem; } .auth li { padding: 1rem 1rem 1.05rem; } .auth span { font-size: .84rem; } }

.visual { position: relative; width: min(100%, 27rem); margin-inline: auto; padding-bottom: 5.5rem; }
@media (min-width: 60rem) { .visual { padding-bottom: 0; margin-right: 0; } }
.visual::before { content: ""; position: absolute; z-index: -1; inset: 8% -18% 12%; border-radius: 50%; background: radial-gradient(closest-side, rgba(127, 196, 238, .38), rgba(127, 196, 238, .08) 60%, transparent); filter: blur(30px); pointer-events: none; }
.slab { position: relative; border-radius: 30px; overflow: hidden; aspect-ratio: 3 / 4; background: #0B1A28;
  box-shadow: 0 50px 120px rgba(0, 0, 0, .55), 0 0 0 1px rgba(191, 230, 255, .22), 0 0 80px rgba(127, 196, 238, .16); animation: rise 1s cubic-bezier(.2, .7, .2, 1) both; }
.slab img { width: 100%; height: 100%; object-fit: cover; object-position: 50% 12%; }
.slab::before { content: ""; position: absolute; inset: 0; z-index: 1; background: linear-gradient(180deg, transparent 55%, rgba(7, 16, 25, .55)); }
.slab::after { content: ""; position: absolute; inset: 0; z-index: 2; background: linear-gradient(105deg, transparent 35%, rgba(255, 255, 255, .22) 48%, transparent 60%); transform: translateX(-120%); animation: sheen 2.4s .9s ease-out both; }
@keyframes rise { from { opacity: 0; transform: translateY(24px) scale(.98); } to { opacity: 1; transform: none; } }
@keyframes sheen { to { transform: translateX(120%); } }
.floats { position: absolute; z-index: 3; left: 50%; bottom: 0; transform: translateX(-50%); width: min(100% - 1rem, 22rem); display: grid; gap: .55rem; }
@media (min-width: 60rem) { .floats { left: -3.2rem; bottom: 2.4rem; transform: none; width: 18.5rem; } }
.float { display: grid; grid-template-columns: 3.6rem 1fr; gap: .8rem; align-items: center; padding: .55rem .9rem .55rem .55rem; border-radius: 18px; text-decoration: none; color: #fff;
  background: rgba(9, 21, 33, .72); box-shadow: inset 0 0 0 1px rgba(191, 230, 255, .32), 0 18px 40px rgba(0, 0, 0, .35); backdrop-filter: blur(16px) saturate(140%); -webkit-backdrop-filter: blur(16px) saturate(140%);
  transition: transform .2s, box-shadow .2s; animation: rise .9s cubic-bezier(.2, .7, .2, 1) both; }
.float:nth-child(1) { animation-delay: .35s; } .float:nth-child(2) { animation-delay: .5s; }
.float:hover { transform: translateY(-2px); box-shadow: inset 0 0 0 1px rgba(191, 230, 255, .7), 0 22px 46px rgba(0, 0, 0, .4); }
.float img { width: 3.6rem; height: 3.6rem; border-radius: 12px; object-fit: cover; object-position: 50% 20%; }
.float b { display: block; font: 800 1.15rem/1.05 var(--display); text-transform: uppercase; letter-spacing: .02em; }
.float .meta { display: block; margin-top: .25rem; font-size: .86rem; color: var(--on-dark); }
.float s { color: var(--on-dark-2); }

/* programos */
.light { background: radial-gradient(60rem 22rem at 50% 0, rgba(127, 196, 238, .18), transparent 70%), var(--frost); }
.shop { margin-top: 2.4rem; display: grid; gap: 1.3rem; }
@media (min-width: 46rem) { .shop { grid-template-columns: repeat(2, 1fr); } }
@media (min-width: 86rem) { .shop { grid-template-columns: repeat(4, 1fr); } }
.prod { position: relative; display: grid; grid-template-rows: auto 1fr; background: #fff; border-radius: var(--r); overflow: hidden; scroll-margin-top: 1.2rem;
  box-shadow: 0 0 0 1px var(--line), 0 20px 50px rgba(11, 22, 34, .08); transition: box-shadow .25s, transform .25s; }
.prod::before { content: ""; position: absolute; inset: 0; z-index: 2; pointer-events: none; opacity: 0; transition: opacity .3s;
  background: radial-gradient(22rem 22rem at var(--mx, 50%) var(--my, 30%), rgba(127, 196, 238, .22), transparent 60%); }
.prod:hover::before { opacity: 1; }
.prod:hover { box-shadow: 0 0 0 1px #B9CCDC, 0 28px 60px rgba(11, 22, 34, .14); }
.prod:target { box-shadow: 0 0 0 2px var(--ice-2), 0 0 0 8px rgba(127, 196, 238, .25), 0 28px 60px rgba(11, 22, 34, .14); }
.media { position: relative; display: block; aspect-ratio: 5 / 4; background: #0B1A28; overflow: hidden; }
.media img, .media video { width: 100%; height: 100%; object-fit: cover; object-position: 50% var(--y, 25%); transition: transform .6s cubic-bezier(.2, .7, .2, 1); }
.prod:hover .media img, .prod:hover .media video { transform: scale(1.03); }
.media::after { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, transparent 55%, rgba(7, 16, 25, .45)); pointer-events: none; }
.timer { position: absolute; z-index: 1; left: .8rem; bottom: .8rem; right: .8rem; width: fit-content; max-width: calc(100% - 1.6rem); padding: .45rem .8rem; border-radius: 999px; font-size: .84rem; font-weight: 600; line-height: 1.2; color: #fff;
  background: rgba(7, 16, 25, .78); box-shadow: inset 0 0 0 1px rgba(191, 230, 255, .35); backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); font-variant-numeric: tabular-nums; }
.timer i { font-style: normal; color: var(--ice); }
.body { position: relative; z-index: 3; padding: 1.35rem 1.35rem 1.5rem; display: grid; gap: .85rem; align-content: start; }
.for { color: var(--mute); font-size: .97rem; }
.specs { list-style: none; padding: 0; display: flex; flex-wrap: wrap; gap: .4rem; }
.specs li { padding: .32rem .68rem; border-radius: 999px; background: var(--frost); box-shadow: inset 0 0 0 1px var(--line); font-size: .82rem; font-weight: 600; }
.inside { list-style: none; padding: 0; display: grid; gap: .45rem; }
.inside li { position: relative; padding-left: 1.65rem; font-size: .97rem; line-height: 1.45; }
.inside li::before { content: ""; position: absolute; left: 0; top: .12rem; width: 1.15rem; height: 1.15rem; border-radius: 50%; background: var(--ice) @@CHECK@@ center / 80% no-repeat; }
.pr { display: flex; flex-wrap: wrap; align-items: baseline; gap: .15rem .7rem; margin-top: .2rem; }
.pr b { font: 800 2.7rem/1 var(--display); }
.pr s { font-size: 1.1rem; font-weight: 600; color: var(--mute); }
.pr small { flex-basis: 100%; font-size: .86rem; line-height: 1.4; color: var(--mute); }
.prod .btn { width: 100%; margin-top: .2rem; }
.wait { display: grid; gap: .55rem; }
.wait label { font-weight: 600; font-size: .95rem; }
.wait input[type=email] { width: 100%; min-height: 3.1rem; padding: .6rem .95rem; border-radius: 14px; border: 1.5px solid #AFC3D3; background: var(--frost); color: var(--ink); }
.wait input[type=email]:focus-visible { outline: 2px solid var(--ink); outline-offset: 2px; }
.wait .err { color: #B3261E; font-size: .9rem; }
.wait small { color: var(--mute); font-size: .84rem; line-height: 1.4; }
.hp { position: absolute; left: -9999px; }
.wait-done { font-weight: 600; background: var(--frost); border-radius: 14px; padding: .85rem .95rem; }

/* kaip tai veikia */
.steps { list-style: none; padding: 0; margin-top: 2.2rem; display: grid; gap: 1rem; counter-reset: s; }
@media (min-width: 46rem) { .steps { grid-template-columns: repeat(2, 1fr); } }
@media (min-width: 72rem) { .steps { grid-template-columns: repeat(4, 1fr); } }
.steps li { counter-increment: s; background: #fff; border-radius: 22px; padding: 1.4rem 1.35rem 1.45rem; box-shadow: 0 0 0 1px var(--line); display: grid; gap: .55rem; align-content: start; }
.steps li::before { content: counter(s); font: 800 3rem/.9 var(--display); color: var(--ice-2); }
.steps p { color: var(--mute); }
.stores { display: flex; flex-wrap: wrap; gap: .5rem; margin-top: .2rem; }
.stores a { font-size: .9rem; font-weight: 600; padding: .5rem .85rem; border-radius: 999px; box-shadow: inset 0 0 0 1.5px var(--ink); text-decoration: none; }
.stores a:hover { background: var(--frost); }

/* įrodymai */
.dark { position: relative; isolation: isolate; color: var(--on-dark); background: radial-gradient(50rem 26rem at 85% 0, rgba(127, 196, 238, .2), transparent 65%), linear-gradient(180deg, var(--night-2), var(--night)); }
.dark h2 { color: #fff; } .dark .sub { color: var(--on-dark-2); }
.proof { margin-top: 2.3rem; display: grid; grid-auto-flow: column; grid-auto-columns: minmax(15rem, 78%); gap: 1rem; overflow-x: auto; scroll-snap-type: x mandatory; padding-bottom: .6rem; scrollbar-width: thin; }
@media (min-width: 56rem) { .proof { grid-auto-flow: row; grid-template-columns: repeat(4, 1fr); overflow: visible; } }
.proof figure { scroll-snap-align: start; border-radius: 20px; overflow: hidden; background: #0B1A28; box-shadow: 0 0 0 1px rgba(191, 230, 255, .2); display: grid; grid-template-rows: 1fr auto; }
.proof img { width: 100%; height: 100%; aspect-ratio: 4 / 5; object-fit: cover; }
.proof figcaption { padding: .7rem .9rem .8rem; font-weight: 600; font-size: .95rem; color: #fff; }
.note { margin-top: 1rem; font-size: .9rem; color: var(--on-dark-2); max-width: 46rem; }
.bio { margin-top: 2.6rem; display: grid; gap: 1.3rem; align-items: center; padding: 1.2rem; border-radius: 24px; background: rgba(255, 255, 255, .05); box-shadow: inset 0 0 0 1px rgba(191, 230, 255, .2); }
@media (min-width: 46rem) { .bio { grid-template-columns: 9.5rem 1fr; padding: 1.3rem 1.6rem 1.3rem 1.3rem; } }
.bio img { width: 9.5rem; height: 9.5rem; border-radius: 18px; object-fit: cover; object-position: 50% 20%; }
.bio h3 { color: #fff; }
.bio p { margin-top: .5rem; color: var(--on-dark); max-width: 44rem; }

/* narystė */
.offer { margin-top: 2.3rem; display: grid; gap: 1.2rem; }
@media (min-width: 58rem) { .offer { grid-template-columns: 1.05fr 1fr; align-items: start; } }
.incl { list-style: none; margin: 0; padding: .5rem 1.3rem; background: #fff; border-radius: 22px; box-shadow: 0 0 0 1px var(--line); }
.incl li { position: relative; padding: .85rem 0 .85rem 2rem; border-bottom: 1px solid var(--frost-2); font-weight: 600; }
.incl li:last-child { border-bottom: 0; }
.incl li::before { content: ""; position: absolute; left: 0; top: .95rem; width: 1.3rem; height: 1.3rem; border-radius: 50%; background: var(--ice) @@CHECK@@ center / 80% no-repeat; }
.tiers { display: grid; gap: .65rem; }
.tier { display: grid; grid-template-columns: 1fr auto; gap: .2rem 1rem; align-items: center; padding: 1rem 1.2rem; background: #fff; border-radius: 20px; box-shadow: 0 0 0 1px var(--line); }
.tier h3, .tier .per { font: 800 1.55rem/1.05 var(--display); text-transform: uppercase; }
.tier .per { text-align: right; white-space: nowrap; }
.tier .tot { font-size: .9rem; color: var(--mute); }
.tier.best { box-shadow: 0 0 0 2px var(--ice-2), 0 18px 44px rgba(11, 22, 34, .1); }
.tag { grid-column: 1 / -1; justify-self: start; margin-bottom: .3rem; padding: .3rem .65rem; border-radius: 999px; background: var(--ink); color: #fff; font-size: .78rem; font-weight: 600; }
.talk { margin-top: 1.5rem; display: flex; flex-wrap: wrap; gap: .8rem 1.2rem; align-items: center; }
.talk small { font-size: .92rem; color: var(--mute); max-width: 28rem; }

/* palyginimas ir DUK */
.cmp { margin-top: 2.2rem; overflow-x: auto; border-radius: 22px; box-shadow: 0 0 0 1px var(--line); background: #fff; }
.cmp table { width: 100%; min-width: 34rem; border-collapse: collapse; }
.cmp th, .cmp td { padding: .95rem 1.1rem; text-align: left; vertical-align: top; border-bottom: 1px solid var(--frost-2); }
.cmp thead th { font: 800 1.25rem/1.1 var(--display); text-transform: uppercase; background: var(--ink); color: #fff; }
.cmp tbody th { font-weight: 600; width: 24%; color: var(--mute); }
.cmp tr:last-child th, .cmp tr:last-child td { border-bottom: 0; }
.cmp thead td { background: var(--ink); }
@media (max-width: 40rem) { .cmp table { min-width: 0; } .cmp table, .cmp tbody, .cmp tr { display: block; } .cmp thead { display: none; }
  .cmp tr { padding: .95rem 1.1rem; border-bottom: 1px solid var(--frost-2); } .cmp tr:last-child { border-bottom: 0; }
  .cmp tbody th { display: block; width: auto; padding: 0 0 .45rem; border: 0; color: var(--ink); font: 800 1.15rem/1.1 var(--display); text-transform: uppercase; }
  .cmp td { display: grid; grid-template-columns: 6.8rem 1fr; gap: .6rem; padding: .3rem 0; border: 0; }
  .cmp td::before { content: attr(data-l); font-weight: 600; color: var(--mute); } }
.faq { margin-top: 2.2rem; max-width: 48rem; border-top: 2px solid var(--ink); }
.faq details { border-bottom: 1px solid var(--line); }
.faq summary { cursor: pointer; list-style: none; position: relative; padding: 1.1rem 2.6rem 1.1rem 0; font-weight: 600; font-size: 1.06rem; line-height: 1.35; }
.faq summary::-webkit-details-marker { display: none; }
.faq summary::after { content: "+"; position: absolute; right: .2rem; top: .75rem; font: 400 1.8rem/1 var(--sans); color: var(--steel); }
.faq details[open] summary::after { content: "–"; }
.faq p { padding: 0 0 1.2rem; color: var(--mute); max-width: 42rem; }

/* pabaiga */
.final { text-align: left; }
.final .row { margin-top: 1.8rem; display: flex; flex-wrap: wrap; gap: .7rem; }
.final .ask { margin-top: 1.6rem; color: var(--on-dark-2); }
.final .ask a { color: #fff; }
.foot { background: #04090E; color: #9FB2C3; padding: 2.4rem 0 calc(2.4rem + env(safe-area-inset-bottom, 0px)); font-size: .9rem; }
.foot .wrap { display: grid; gap: 1rem; }
.foot b { color: #fff; }
.links { display: flex; flex-wrap: wrap; gap: .5rem 1.4rem; }
.links a, .links button { color: #C9D6E1; background: none; border: 0; padding: 0; cursor: pointer; text-decoration: underline; text-underline-offset: 3px; font-size: .9rem; }

/* lipnus mygtukas telefone */
.stick { position: fixed; z-index: 5; left: .6rem; right: .6rem; bottom: calc(.6rem + env(safe-area-inset-bottom, 0px)); display: flex; align-items: center; justify-content: space-between; gap: .8rem;
  padding: .55rem .55rem .55rem 1rem; border-radius: 999px; color: #fff; background: rgba(7, 16, 25, .9); box-shadow: inset 0 0 0 1px rgba(191, 230, 255, .3), 0 16px 40px rgba(0, 0, 0, .35);
  backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px); transform: translateY(160%); transition: transform .3s; }
.stick.on { transform: none; }
.stick p { font-size: .86rem; line-height: 1.25; }
.stick .btn { min-height: 2.8rem; padding: .6rem 1.1rem; font-size: 1rem; flex: none; }
@media (min-width: 56rem) { .stick { display: none; } }
body.cc-on .stick { display: none; }

/* slapukai */
.cc { position: fixed; left: 0; right: 0; bottom: 0; z-index: 7; background: #fff; color: var(--ink); border-radius: 22px 22px 0 0; box-shadow: 0 -10px 30px rgba(7, 16, 25, .25);
  padding: 1rem max(16px, env(safe-area-inset-right, 0px)) calc(1rem + env(safe-area-inset-bottom, 0px)) max(16px, env(safe-area-inset-left, 0px)); }
.cc-in { max-width: 36rem; margin-inline: auto; display: grid; gap: .7rem; }
.cc p { font-size: .9rem; line-height: 1.45; color: var(--mute); }
.cc p b { color: var(--ink); }
.cc-btns { display: grid; grid-template-columns: 1fr 1fr; gap: .5rem; }
.cc .btn { min-height: 2.8rem; padding: .5rem 1rem; font-size: 1rem; }
.cc .btn-ghost { background: transparent; color: var(--ink); box-shadow: inset 0 0 0 1.5px var(--ink); }
.cc .btn-main { background: var(--ink); color: #fff; }
body.cc-on .foot { padding-bottom: 12rem; }
[hidden] { display: none !important; }
@media (prefers-reduced-motion: reduce) { html { scroll-behavior: auto; } *, *::before, *::after { animation: none !important; transition: none !important; } }
"""

EXTRA_CSS = r"""
.guar-s { margin: .1rem 0 0; text-align: center; font-size: .85rem; color: var(--mute); }
.guar-s a { color: var(--ink); font-weight: 600; }
.more-rez { display: grid; grid-auto-flow: column; grid-auto-columns: min(70%, 15rem); gap: .8rem; overflow-x: auto; scroll-snap-type: x mandatory; padding: 1.2rem 0 .6rem; margin-top: 1rem; }
.more-rez figure { margin: 0; scroll-snap-align: start; }
.more-rez figure img { width: 100%; height: 15rem; max-height: none; object-fit: cover; border-radius: 16px; display: block; }
.more-rez figcaption { font-size: .85rem; color: var(--on-dark-2); margin-top: .4rem; }
.more-rez:focus-visible { outline: 3px solid var(--ice); outline-offset: 4px; }
.story-row { display: grid; gap: 2.4rem; align-items: center; }
@media (min-width: 860px) { .story-row { grid-template-columns: 1fr 1fr; } }
.gift-band .btn { margin-top: 1.2rem; }

.prod .tag { margin: .25rem 0 0; font: 800 1.15rem/1.1 var(--display); text-transform: uppercase; color: #1474B8; }
.shots { display: grid; grid-auto-flow: column; grid-auto-columns: min(62%, 15rem); gap: 1rem; overflow-x: auto; scroll-snap-type: x mandatory; margin-top: 2rem; padding-bottom: .8rem; }
.shots figure { margin: 0; scroll-snap-align: start; }
.shots video { width: 100%; height: auto; border-radius: 1.6rem; background: #000; box-shadow: 0 0 0 6px #0F1B27, 0 0 0 7px rgba(191, 230, 255, .25), 0 24px 60px rgba(0, 0, 0, .5); }
.shots img { width: 100%; height: auto; border-radius: 1.6rem; box-shadow: 0 0 0 6px #0F1B27, 0 0 0 7px rgba(191, 230, 255, .25), 0 24px 60px rgba(0, 0, 0, .45); }
.shots figcaption { margin-top: .9rem; text-align: center; font-size: .85rem; color: var(--on-dark-2); }
@media (min-width: 1000px) { .shots { grid-auto-columns: calc((100% - 6rem) / 7); overflow: visible; } }
.app-grid { display: grid; gap: 2.6rem; align-items: center; }
@media (min-width: 860px) { .app-grid { grid-template-columns: 1.1fr 1fr; } }
.feat { list-style: none; padding: 0; margin: 1.9rem 0 0; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 1.5rem 1rem; max-width: 54rem; }
@media (min-width: 760px) { .feat { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 2.1rem 1.8rem; } }
.feat li { display: grid; align-content: start; gap: .3rem; }
.feat .ic { box-sizing: border-box; width: 2.7rem; height: 2.7rem; padding: .62rem; border-radius: 12px; background: rgba(191, 230, 255, .1); color: var(--ice); margin-bottom: .45rem; }
.feat b { color: #fff; font-size: 1rem; line-height: 1.25; }
.feat span { color: var(--on-dark-2); font-size: .88rem; line-height: 1.35; }
.get-app { margin: 1.7rem 0 0; display: flex; flex-wrap: wrap; align-items: center; gap: .5rem .6rem; font-size: .92rem; color: var(--on-dark-2); }
.get-app .app-ic { width: 2.5rem; height: 2.5rem; border-radius: 22%; margin-right: .3rem; }
.get-app a { font-size: .9rem; font-weight: 600; padding: .5rem .9rem; border-radius: 999px; color: #fff; text-decoration: none; box-shadow: inset 0 0 0 1.5px rgba(191, 230, 255, .5); }
.get-app a:hover { background: rgba(191, 230, 255, .14); }
.phone { margin: 0 auto; width: min(100%, 20rem); }
.phone .scr { border-radius: 2.4rem; padding: 1.6rem 1.2rem 1.4rem; background: #F4F7FA; color: #0B1622; box-shadow: 0 0 0 9px #0F1B27, 0 0 0 10px rgba(191, 230, 255, .3), 0 40px 90px rgba(0, 0, 0, .5); }
.phone p { margin: 0; }
.ph-top { font-size: .72rem; font-weight: 700; color: #47596B; letter-spacing: .04em; }
.ph-ex { font: 800 1.55rem/1 var(--display); text-transform: uppercase; margin-top: .4rem !important; }
.ph-meta { font-size: .8rem; color: #47596B; margin-top: .3rem !important; }
.ph-last { margin-top: .9rem !important; padding: .55rem .7rem; border-radius: 12px; background: #E3EEF6; font-size: .82rem; }
.ph-sets { width: 100%; border-collapse: collapse; margin-top: .7rem; font-size: .88rem; font-variant-numeric: tabular-nums; }
.ph-sets th { font-size: .68rem; color: #47596B; text-align: left; padding: .3rem .4rem; }
.ph-sets td { padding: .5rem .4rem; border-top: 1px solid #D2DCE5; }
.ph-sets tr.ok td:last-child { color: #1A7F45; font-weight: 700; }
.ph-sets tr.now td { background: #fff; font-weight: 700; }
.ph-pr { margin-top: .7rem !important; font-size: .8rem; font-weight: 700; color: #1A7F45; }
.ph-hist { display: flex; align-items: end; gap: 6px; height: 3.6rem; margin-top: .9rem; }
.ph-hist i { flex: 1; height: var(--h); border-radius: 4px; background: #B9CCDC; }
.ph-hist i.cur { background: #0B1622; }
.ph-cap { font-size: .7rem; color: #47596B; margin-top: .35rem !important; }
.phone figcaption { text-align: center; font-size: .8rem; color: var(--on-dark-2); margin-top: 1.4rem; }
"""

SCRIPT = r"""(function () {
  /* Kalėdinės kainos. Po termino puslapis pats rodo įprastą kainą. */
  var P = @@PROMOS@@;
  function left(ms) {
    var m = Math.floor(ms / 60000), d = Math.floor(m / 1440), h = Math.floor(m % 1440 / 60), mm = m % 60;
    return d > 0 ? d + " d. " + h + " val." : h + " val. " + mm + " min.";
  }
  function tick() {
    var now = Date.now(), any = false;
    Object.keys(P).forEach(function (k) {
      var ms = new Date(P[k]).getTime() - now, over = ms <= 0;
      if (!over) any = true;
      document.querySelectorAll('[data-promo="' + k + '"]').forEach(function (e) { e.hidden = over; });
      document.querySelectorAll('[data-regular="' + k + '"]').forEach(function (e) { e.hidden = !over; });
      document.querySelectorAll('[data-price="' + k + '"]').forEach(function (e) { if (over) e.textContent = e.getAttribute("data-after"); });
      if (!over) document.querySelectorAll('[data-left="' + k + '"]').forEach(function (e) { e.textContent = left(ms); });
    });
    document.querySelectorAll("[data-anypromo]").forEach(function (e) { e.hidden = !any; });
    document.querySelectorAll("[data-nopromo]").forEach(function (e) { e.hidden = any; });
    return any;
  }
  if (tick()) setInterval(tick, 30000);

  /* Šviesa po pele ant programų kortelių. */
  if (window.matchMedia && matchMedia("(hover: hover) and (pointer: fine)").matches) {
    document.querySelectorAll(".prod").forEach(function (c) {
      c.addEventListener("pointermove", function (e) {
        var r = c.getBoundingClientRect();
        c.style.setProperty("--mx", (e.clientX - r.left) + "px"); c.style.setProperty("--my", (e.clientY - r.top) + "px");
      });
    });
  }

  /* Lipnus mygtukas: rodomas, kai hero nebesimato, ir slepiamas prie programų bei pabaigos. */
  var stick = document.getElementById("stick"), seen = {};
  if (stick && "IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { seen[e.target.id] = e.isIntersecting; });
      stick.classList.toggle("on", !seen.top && !seen.programos && !seen.pabaiga);
    }, { threshold: 0 });
    ["top", "programos", "pabaiga"].forEach(function (id) { var el = document.getElementById(id); if (el) io.observe(el); });
  }

  function consent() { try { return localStorage.getItem("ic-consent"); } catch (e) { return null; } }
  /* Paspaudimai: Google gauna tik įvykio pavadinimą ir tik po „Sutinku“. */
  document.querySelectorAll("[data-ev]").forEach(function (a) {
    a.addEventListener("click", function () {
      var kind = a.getAttribute("data-ev"), item = a.getAttribute("data-item") || "";
      try { window.dataLayer.push({ event: kind === "talk" ? "talk_click" : (kind === "goal" ? "goal_click" : "program_click"), item: item }); } catch (e) {}
      if (consent() !== "all") return;
      try { if (window.gtag) window.gtag("event", "select_item", { items: [{ item_name: item }] }); } catch (e) {}
      try { if (window.fbq) { if (kind === "gift") { window.fbq("track", "InitiateCheckout", { content_name: "gift_" + item, value: 109, currency: "EUR" }); if (window.gtag) window.gtag("event", "begin_checkout", { value: 109, currency: "EUR", items: [{ item_name: "gift_" + item }] }); } else if (kind === "program") window.fbq("trackCustom", "ProgramClick", { content_name: item }); } } catch (e) {}
    });
  });

  /* Laukiančiųjų sąrašas: adresas keliauja tik į MailerLite. */
  var URL_ = "https://assets.mailerlite.com/jsonp/292953/forms/206491984187098937/subscribe", form = document.getElementById("wl"), input = document.getElementById("wl-email"), btn = document.getElementById("wl-btn"),
      msg = document.getElementById("wl-msg"), done = document.getElementById("wl-done"), busy = false, label = btn.textContent;
  function say(t) { msg.textContent = t; msg.hidden = !t; if (t) input.setAttribute("aria-invalid", "true"); else input.removeAttribute("aria-invalid"); }
  function joined(real) {
    form.hidden = true; done.hidden = false; done.focus();
    if (!real) return;
    try { window.dataLayer.push({ event: "waitlist_join", item: "push_pull_legs" }); } catch (e) {}
    if (consent() !== "all") return;
    try {
      if (window.gtag) window.gtag("event", "sign_up", { method: "ppl_waitlist" });
      if (window.fbq) window.fbq("track", "Lead", { content_name: "ppl_waitlist" });
    } catch (e) {}
  }
  input.addEventListener("input", function () { if (!msg.hidden) say(""); });
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (busy) return;
    var v = input.value.trim();
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) { say(v ? "Patikrink adresą: atrodo, kad jame klaida." : "Įrašyk savo el. paštą."); input.focus(); return; }
    if (form.elements.website.value) { joined(false); return; }
    busy = true; btn.disabled = true; btn.textContent = "Siunčiu…"; say("");
    var fd = new FormData(); fd.append("fields[email]", v); fd.append("ml-submit", "1"); fd.append("anticsrf", "true");
    var ctl = window.AbortController ? new AbortController() : null, timer = setTimeout(function () { if (ctl) ctl.abort(); }, 15000);
    fetch(URL_, { method: "POST", body: fd, signal: ctl ? ctl.signal : undefined })
      .then(function (r) { return r.json(); })
      .then(function (j) {
        if (j && j.success) { joined(true); return; }
        var wrong = j && j.errors && j.errors.fields && j.errors.fields.email;
        say(wrong ? "Patikrink adresą: atrodo, kad jame klaida." : "Nepavyko išsiųsti. Pabandyk dar kartą.");
      })
      .catch(function () { say("Nepavyko išsiųsti. Patikrink ryšį ir pabandyk dar kartą arba parašyk lukas@insanecoaching.com."); })
      .then(function () { clearTimeout(timer); busy = false; btn.disabled = false; btn.textContent = label; });
  });
})();"""

HTML = r"""<!DOCTYPE html>
<html lang="lt">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>INSANE planai tavo telefone: Luko ir Paulinos programos | Insane Coaching</title>
<meta name="description" content="Paulinos sėdmenų programa, INSANE ARM DAY ir asmeninis 1:1 koučingas su IFBB PRO Luku Smagurausku. Vaizdo instrukcija prie kiekvieno pratimo, viskas programėlėje.">
<link rel="canonical" href="https://insanecoaching.app/planai/">
<meta property="og:url" content="https://insanecoaching.app/planai/">
<meta property="og:type" content="website">
<meta property="og:title" content="INSANE planai tavo telefone">
<meta property="og:description" content="Sėdmenų programa, rankų programa arba asmeninis planas su Luku. Vaizdo instrukcija prie kiekvieno pratimo.">
<meta property="og:image" content="https://insanecoaching.com/img/og-planai.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#071019">
<link rel="icon" href="../favicon.svg" type="image/svg+xml">
<link rel="icon" href="../favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="../apple-touch-icon.png">
<link rel="preload" href="../fonts/barlow-condensed-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="../fonts/instrument-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="../img/arm/pro.webp?v=c2" as="image" type="image/webp">
<script>window.dataLayer = window.dataLayer || [];</script>
<style>
@@FONTS@@
@@CSS@@
</style>
</head>
<body>
<p class="ribbon" data-anypromo><b>Kalėdinės kainos:</b><span data-promo="s">sėdmenų programa @@S_PROMO@@&nbsp;€, liko <span data-left="s">kelios dienos</span></span><span data-promo="a">INSANE ARM DAY @@A_PROMO@@&nbsp;€, liko <span data-left="a">kelios dienos</span></span></p>
<header class="bar">
  <div class="wrap">
    <a class="brand" href="../#lt" aria-label="Insane Coaching, pagrindinis puslapis"><b>INSANE COACHING</b><span>Lukas Smagurauskas</span></a>
    <a class="bar-link" href="#naryste">1:1 su Luku</a>
  </div>
</header>
<main>
<section class="hero" id="top" aria-labelledby="top-h">
  <div class="wrap hero-grid">
    <div>
      <h1 id="top-h">Treniruokis pagal planą<span>matyk savo progresą</span></h1>
      {{auth}}
      <p class="lead">Luko ir Paulinos programos tavo telefone: vaizdo instrukcija prie kiekvieno pratimo, aiškus planas ir tavo progresas vienoje programėlėje.</p>
      <nav class="goal" aria-label="Pasirink tikslą">
        <p>Ką nori treniruoti?</p>
        <ul class="chips">
          <li><a href="../sedmenys/" data-ev="goal" data-item="sedmenys">Sėdmenis <small><span data-price="s" data-after="@@S_REG@@">@@S_PROMO@@</span>&nbsp;€</small></a></li>
          <li><a href="../arm-day/" data-ev="goal" data-item="arm">Rankas <small><span data-price="a" data-after="@@A_REG@@">@@A_PROMO@@</span>&nbsp;€</small></a></li>
          <li><a href="#ppl" data-ev="goal" data-item="ppl">Visą kūną <small>jau greitai</small></a></li>
        </ul>
        <p class="pers"><b>Nori asmeninio plano?</b> Treniruotės, mityba ir savaitinė peržiūra. <a href="#naryste" data-ev="goal" data-item="naryste">1:1 su Luku</a></p>
      </nav>
    </div>
    <div class="visual">
      <figure class="slab">@@SLAB@@</figure>
      <img class="hero-phone" src="../img/app/serijos.webp" width="620" height="1129" alt="Programėlės ekranas: pratimas su vaizdo instrukcija ir svorių žymėjimu" decoding="async" fetchpriority="low">
      <div class="floats">
        <a class="float" href="../sedmenys/" data-ev="goal" data-item="float_sedmenys">@@F1@@<span><b>Sėdmenų programa</b><span class="meta"><span data-price="s" data-after="@@S_REG@@">@@S_PROMO@@</span>&nbsp;€ <s data-promo="s">@@S_REG@@&nbsp;€</s> <span data-promo="s">iki @@S_END@@</span></span></span></a>
        <a class="float" href="../arm-day/" data-ev="goal" data-item="float_arm">@@F2@@<span><b>INSANE ARM DAY</b><span class="meta"><span data-price="a" data-after="@@A_REG@@">@@A_PROMO@@</span>&nbsp;€ <s data-promo="a">@@A_REG@@&nbsp;€</s> <span data-promo="a">iki @@A_END@@</span></span></span></a>
      </div>
    </div>
  </div>
  <div class="horizon" aria-hidden="true"></div>
</section>

<section class="sec light" id="programos" aria-labelledby="programos-h">
  <div class="wrap">
    <h2 id="programos-h">Pasirink savo programą</h2>
    <p class="sub">Vienkartinis mokėjimas, jokios prenumeratos. Programa iškart atsiranda programėlėje ir lieka tau visam laikui.</p>
    <div class="shop">
      <article class="prod" id="sedmenys" aria-labelledby="sedmenys-h">
        <a class="media" href="../sedmenys/" tabindex="-1" aria-hidden="true" style="--y: 18%">@@P1@@<span class="timer" data-promo="s">Kalėdinė kaina, liko <i data-left="s">kelios dienos</i></span></a>
        <div class="body">
          <h3 id="sedmenys-h">Paulinos sėdmenų programa</h3>
          <p class="tag">8 savaitės stipresniems ir apvalesniems sėdmenims</p>
          <p class="for">Kojų dieną vis ieškai naujų pratimų sėdmenims? Paulina ir jos treneris Lukas jau sudėliojo visas 16 treniruočių.</p>
          <ul class="specs"><li>8 savaitės</li><li>2 kartai per savaitę</li><li>~60 min.</li><li>2 lygiai</li></ul>
          <ul class="inside">
            <li>16 treniruočių salėje: kojų ir sėdmenų diena</li>
            <li>Vaizdo instrukcija ir dažnos klaidos prie kiekvieno pratimo</li>
            <li>Bonusai: viršaus ir namų sėdmenų treniruotės, PDF „3 valgymų sistema“</li>
          </ul>
          <p class="pr"><b><span data-price="s" data-after="@@S_REG@@">@@S_PROMO@@</span>&nbsp;€</b> <s data-promo="s"><span class="vh">kaina po akcijos </span>@@S_REG@@&nbsp;€</s><small data-promo="s">Sutaupai @@S_SAVE@@&nbsp;€. Kalėdinė kaina iki @@S_END@@ imtinai.</small></p>
          <a class="btn btn-ink" href="https://www.insanecoaching.app/sedmenys" data-ev="program" data-item="sedmenu_programa">Peržiūrėti programą</a>
          <p class="guar-s">14 dienų pinigų grąžinimo garantija · <a href="../dovanos/#sedmenys">Dovanoti</a></p>
        </div>
      </article>
      <article class="prod" id="arm" aria-labelledby="arm-h">
        <a class="media" href="../arm-day/" tabindex="-1" aria-hidden="true"><video autoplay muted loop playsinline preload="metadata" poster="../img/story/s2.jpg" width="720" height="1280" style="--y: 35%"><source src="../img/story/s2.mp4" type="video/mp4"></video><span class="timer" data-promo="a">Kalėdinė kaina, liko <i data-left="a">kelios dienos</i></span></a>
        <div class="body">
          <h3 id="arm-h">INSANE ARM DAY</h3>
          <p class="tag">6 savaičių rankų programa, ne viena treniruotė</p>
          <p class="for">Bicepsui ir tricepsui lieka keli pratimai treniruotės gale? Pridėk prie savo plano vieną rankų dieną per savaitę.</p>
          <ul class="specs"><li>6 savaitės</li><li>1 kartas per savaitę</li><li>~55 min.</li><li>2 lygiai</li></ul>
          <ul class="inside">
            <li>LVL 1 (1–3 sav.), LVL 2 (4–5 sav.) ir lengvesnė 6-a savaitė</li>
            <li>Sunkūs pratimai ir bicepso bei tricepso supersetai</li>
            <li>Bonusai: INSANE ABS (12 min.) ir 10 min. pump finišas</li>
            <li>Dovanų PDF: „3 valgymų sistema“ ir „6–12–25 metodas“</li>
          </ul>
          <p class="pr"><b><span data-price="a" data-after="@@A_REG@@">@@A_PROMO@@</span>&nbsp;€</b> <s data-promo="a"><span class="vh">kaina po akcijos </span>@@A_REG@@&nbsp;€</s><small data-promo="a">Sutaupai @@A_SAVE@@&nbsp;€. Kalėdinė kaina iki @@A_END@@ imtinai.</small></p>
          <a class="btn btn-ink" href="https://www.insanecoaching.app/arm-day" data-ev="program" data-item="insane_arm_day">Peržiūrėti programą</a>
          <p class="guar-s">14 dienų pinigų grąžinimo garantija · <a href="../dovanos/#arm">Dovanoti</a></p>
        </div>
      </article>
      <article class="prod gift-prod" id="stack" aria-labelledby="stack-h">
        <a class="media" href="../dovanos/kuponas/?d=stack" tabindex="-1" aria-hidden="true"><img src="../img/dovanos/insane-stack-800.jpg" width="800" height="603" alt="" loading="lazy" decoding="async" style="--y: 50%"><span class="timer">Dovana · kuponas PDF iš karto</span></a>
        <div class="body">
          <h3 id="stack-h">INSANE STACK dovana</h3>
          <p class="for">Kalėdinė dovana sportuojančiam: papildai ir Luko rankų programa vienoje dėžėje.</p>
          <ul class="specs"><li>4 produktai</li><li>Siuntimas LT nemokamas</li></ul>
          <ul class="inside">
            <li>Insane Labs Pre-Workout 550&nbsp;g ir Protein 448&nbsp;g</li>
            <li>Creatine + Fiber guminukai</li>
            <li>INSANE ARM DAY programa programėlėje</li>
            <li>Dovanų kuponas PDF: iš karto po apmokėjimo ir el. paštu</li>
          </ul>
          <p class="pr"><b>109&nbsp;€</b> <s><span class="vh">atskirai </span>134,30&nbsp;€</s><small>Užsakyk iki gruodžio 20&nbsp;d., kad spėtų iki Kalėdų.</small></p>
          <a class="btn btn-ink" href="https://buy.stripe.com/9B6eVde20fSvfFLb7M9R61e" data-ev="gift" data-item="stack">Pirkti dovaną</a>
          <p class="guar-s"><a href="../dovanos/kuponas/?d=stack">Peržiūrėti kuponą</a> · <a href="../dovanos/">Visos dovanos</a></p>
        </div>
      </article>
      <article class="prod" id="ppl" aria-labelledby="ppl-h">
        <div class="media" style="--y: 6%">@@P2@@<span class="timer">Jau greitai</span></div>
        <div class="body">
          <h3 id="ppl-h">INSANE Push / Pull / Legs / Full Body</h3>
          <p class="tag">4 treniruotės per savaitę visam kūnui</p>
          <p class="for">Kas savaitę stūmimo, traukimo ir kojų diena, o ketvirta treniruotė visam kūnui. Programa ruošiama: palik el. paštą ir parašysiu, kai galėsi pradėti.</p>
          <ul class="specs"><li>4 savaitės</li><li>4 kartai per savaitę</li></ul>
          <form class="wait" id="wl" novalidate>
            <label for="wl-email">Sužinok pirmas, kada galėsi įsigyti</label>
            <input type="email" id="wl-email" name="email" autocomplete="email" inputmode="email" placeholder="tavo@pastas.lt" required aria-describedby="wl-msg">
            <button class="btn btn-line" type="submit" id="wl-btn">Pranešk man</button>
            <input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
            <p class="err" id="wl-msg" role="alert" hidden></p>
            <small>Parašysiu vieną laišką, kai programa bus paruošta. <a href="../privatumas/#lt">Privatumas</a></small>
          </form>
          <p class="wait-done" id="wl-done" tabindex="-1" hidden>Įrašyta. Patvirtink adresą laiške, kurį ką tik išsiunčiau.</p>
        </div>
      </article>
    </div>

  </div>
</section>

<section class="sec dark" id="app" aria-labelledby="app-h">
  <div class="wrap">
    <h2 id="app-h">Visos tavo treniruotės vienoje programėlėje</h2>
    <p class="sub">Atsidarai „Insane Coaching PRO“ ir matai, ką daryti šiandien ir kokį svorį naudojai praėjusį kartą. Joje jau atlikta daugiau nei 6&nbsp;000 treniruočių.</p>
    <ul class="feat">
      <li>{{ic:check}}<b>Žymi kiekvieną seriją</b><span>Svoris ir kartojimai išsaugomi</span></li>
      <li>{{ic:chart}}<b>Matai progresą</b><span>Istorija prie kiekvieno pratimo</span></li>
      <li>{{ic:play}}<b>Vaizdo instrukcijos</b><span>Technika ir dažnos klaidos</span></li>
      <li>{{ic:trophy}}<b>Pasiekimai</b><span>Ženkliukai už savaitės ir mėnesio serijas</span></li>
      <li>{{ic:heart}}<b>Apple Health ir Health Connect</b><span>Treniruotės, kalorijos ir žingsniai įsirašo patys</span></li>
      <li>{{ic:chat}}<b>Su 1:1 planu</b><span>Mityba, ataskaitos ir pokalbis su Luku</span></li>
    </ul>
    <p class="get-app"><img class="app-ic" src="../img/app/icon.webp" width="40" height="40" alt="Insane Coaching PRO"><span>iPhone ir Android:</span> <a href="@@IOS@@" target="_blank" rel="noopener">App Store</a> <a href="@@ANDROID@@" target="_blank" rel="noopener">Google Play</a></p>
    <div class="shots" role="region" aria-label="Programėlės ekranai" tabindex="0">
      <figure><video src="../img/app/demo.mp4" poster="../img/app/demo-poster.jpg" width="480" height="996" autoplay muted loop playsinline preload="metadata" aria-label="Programėlės įrašas: treniruotė telefone"></video><figcaption>Taip atrodo treniruotė</figcaption></figure>
      <figure><img src="../img/app/planai.webp?v=2" width="620" height="1129" alt="Programėlė: treniruočių planas su dienomis" loading="lazy" decoding="async"><figcaption>Tavo planas</figcaption></figure>
      <figure><img src="../img/app/video.webp" width="620" height="1129" alt="Programėlė: pratimas su vaizdo instrukcija ir serijomis" loading="lazy" decoding="async"><figcaption>Vaizdo instrukcija</figcaption></figure>
      <figure><img src="../img/app/serijos.webp" width="620" height="1129" alt="Programėlė: žymimi svoriai ir kartojimai" loading="lazy" decoding="async"><figcaption>Žymi svorius</figcaption></figure>
      <figure><img src="../img/app/pasiekimai.webp" width="620" height="805" alt="Programėlė: pasiekimų ženkliukai ir greiti veiksmai" loading="lazy" decoding="async"><figcaption>Pasiekimai</figcaption></figure>
      <figure><img src="../img/app/mityba.webp" width="620" height="1129" alt="Programėlė: mitybos planas su makroelementais" loading="lazy" decoding="async"><figcaption>Mityba (asmeninis planas)</figcaption></figure>
      <figure><img src="../img/app/dashboard.webp?v=2" width="620" height="999" alt="Programėlė: lygis, XP ir dienos aktyvumas" loading="lazy" decoding="async"><figcaption>Lygiai ir XP</figcaption></figure>
    </div>
  </div>
</section>

<section class="sec light" aria-labelledby="kaip-h">
  <div class="wrap">
    <h2 class="steps-h" id="kaip-h">Kaip tai veikia</h2>
    <ol class="steps" aria-labelledby="kaip-h">
      <li><h3>Susikurk paskyrą</h3><p>Programos puslapyje paspausk pirkimo mygtuką. Atsidarys Insane Coaching: įrašyk el. paštą ir sugalvok slaptažodį. Jį įsimink, prisijungsi juo ir telefone.</p></li>
      <li><h3>Apmokėk</h3><p>Kortele, „Apple Pay“ arba „Google Pay“ per „Stripe“. Mokėjimas vienkartinis, kvitas atkeliauja el. paštu.</p></li>
      <li><h3>Atsisiųsk programėlę</h3><p>„Insane Coaching PRO“ telefonui. Prisijunk tuo pačiu el. paštu ir slaptažodžiu, ir nupirkta programa jau bus tavo planuose.</p><p class="stores"><a href="@@IOS@@" target="_blank" rel="noopener">App Store</a><a href="@@ANDROID@@" target="_blank" rel="noopener">Google Play</a></p></li>
      <li><h3>Treniruokis</h3><p>Prie kiekvieno pratimo yra vaizdo instrukcija, serijos ir kartojimai. Svorius žymiesi programėlėje ir matai, kaip auga jėga. Nerandi programos? Parašyk @insane_lukas, sutvarkysim per kelias valandas.</p></li>
    </ol>
  </div>
</section>

<section class="sec dark" id="rezultatai" aria-labelledby="rez-h">
  <div class="wrap">
    <h2 id="rez-h">Luko klientų pokyčiai</h2>
    <p class="sub">Tai asmeninio koučingo ir „Insane Challenge“ klientai. Programa yra savarankiškas darbas, todėl rezultatas priklauso nuo tavo treniruočių ir mitybos.</p>
    <div class="proof">
@@PROOF@@
    </div>
    <div class="more-rez" role="region" aria-label="Daugiau klientų pokyčių" tabindex="0">
@@MORE@@
    </div>
    <div class="bio">
      @@BIO@@
      <div>
        <h3>Lukas Smagurauskas</h3>
        <p>IFBB PRO nuo 2026 m. lapkričio, kai laimėjo Marakešo Pro Qualifier varžybas. Dvejus metus Vankuveryje dirbo sporto klubo vadovo asistentu ir treneriu. Treneriu dirba daugiau nei 11 metų: 3&nbsp;000+ klientų transformacijų.</p>
      </div>
    </div>
  </div>
</section>

<section class="sec dark gift-band" id="dovana" aria-labelledby="dovana-h">
  <div class="wrap story-row">
    <div>
      <h2 id="dovana-h">Kalėdoms: dovanų kuponas</h2>
      <p class="sub">Padovanok programą arba INSANE STACK: Pre-Workout, Creatine + Fiber guminukai, Protein ir INSANE ARM DAY už 109&nbsp;€. Kuponą PDF gauni iš karto po apmokėjimo.</p>
      <a class="btn btn-ice" href="../dovanos/" data-ev="goal" data-item="dovanos">Rinktis dovaną</a>
    </div>
@@STORY@@
  </div>
</section>

<section class="sec light" id="naryste" aria-labelledby="naryste-h">
  <div class="wrap">
    <h2 id="naryste-h">1:1 koučingas su Luku</h2>
    <p class="sub">Lukas pats sudaro tavo sporto ir mitybos planą, kas savaitę peržiūri progresą ir kas mėnesį atnaujina planą.</p>
    <div class="offer">
      <ul class="incl">
@@FEATS@@
      </ul>
      <div class="tiers">
@@TIERS@@
      </div>
    </div>
    <div class="talk"><a class="btn btn-ink" href="../?go=quiz#lt" data-ev="talk" data-item="naryste">Registruokis nemokamam pokalbiui</a><small>Atsakyk į 9 trumpus klausimus ir pasirink pokalbio laiką. Kuo ilgesnis laikotarpis, tuo mažesnė mėnesio kaina.</small></div>

    <h2 id="duk-h" style="margin-top: clamp(4rem, 9vw, 6rem)">Dažni klausimai</h2>
    <div class="faq">
@@FAQ@@
    </div>
  </div>
</section>

<section class="sec dark final" id="pabaiga" aria-labelledby="fin-h">
  <div class="wrap">
    <h2 id="fin-h"><span data-anypromo>Kalėdinės kainos baigiasi</span><span data-nopromo hidden>Pradėk šiandien</span></h2>
    <p class="sub" data-anypromo><span data-promo="s">Sėdmenų programa už @@S_PROMO@@&nbsp;€ galioja iki @@S_END@@ imtinai. </span><span data-promo="a">INSANE ARM DAY už @@A_PROMO@@&nbsp;€ galioja iki @@A_END@@ imtinai.</span></p>
    <div class="row">
      <a class="btn btn-ice" href="../sedmenys/" data-ev="program" data-item="final_sedmenys">Sėdmenų programa&nbsp;·&nbsp;<span data-price="s" data-after="@@S_REG@@">@@S_PROMO@@</span>&nbsp;€</a>
      <a class="btn btn-ice" href="../arm-day/" data-ev="program" data-item="final_arm">INSANE ARM DAY&nbsp;·&nbsp;<span data-price="a" data-after="@@A_REG@@">@@A_PROMO@@</span>&nbsp;€</a>
    </div>
    <p class="ask">Klausimų? Parašyk „Instagram“ žinute <a href="https://www.instagram.com/insane_lukas/" target="_blank" rel="noopener">@insane_lukas</a> arba <a href="https://www.instagram.com/paulina.smag/" target="_blank" rel="noopener">@paulina.smag</a>.</p>
  </div>
</section>
</main>
<footer class="foot">
  <div class="wrap">
    <p><b>Insane Coaching, UAB</b><br>Įmonės kodas 305858689<br>Vilnius, Lietuva</p>
    <p class="links"><a href="../sedmenys/">Paulinos sėdmenų programa</a><a href="../arm-day/">INSANE ARM DAY</a><a href="../pradzia/">Jau nusipirkai? Pradėk čia</a><a href="../privatumas/#lt">Privatumas</a><button type="button" id="cc-again">Slapukai</button></p>
  </div>
</footer>
<div class="stick" id="stick" aria-hidden="false">
  <p><span data-anypromo>Kalėdinės kainos baigiasi</span><span data-nopromo hidden>IFBB PRO planai</span></p>
  <a class="btn btn-ice" href="#programos" data-ev="goal" data-item="sticky">Rinktis planą</a>
</div>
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


def build(consent=None):
    consent = consent or _b.consent_script()
    for name, per, tot, months, best, total in TIERS:
        assert per * months == total, (name, per, total)
    tiers = "\n".join(
        '        <div class="tier%s">%s<h3>%s</h3><p class="per">%d&nbsp;€<span class="vh"> per mėnesį</span><span aria-hidden="true">/mėn.</span></p><p class="tot">%s</p></div>'
        % (" best" if best else "", '<p class="tag">Rekomenduojama pradžiai</p>' if best else "", name, per, tot)
        for name, per, tot, months, best, total in TIERS)
    proof = "\n".join('      <figure>%s<figcaption>%s</figcaption></figure>' % (A.pic(f, w, h, alt), cap) for f, w, h, cap, alt in PROOF)
    compare = "\n".join('          <tr><th scope="row">%s</th><td data-l="Programa">%s</td><td data-l="Narystė">%s</td></tr>' % r for r in COMPARE)
    faq = "\n".join("      <details><summary>%s</summary><p>%s</p></details>" % q for q in FAQ)
    promos = "{%s}" % ", ".join('%s: "%s"' % (k, v[2]) for k, v in PROMOS.items())
    s, a = PROMOS["s"], PROMOS["a"]
    rep = {
        "@@FONTS@@": A.FONTS, "@@CSS@@": CSS.strip().replace("@@CHECK@@", CHECK) + EXTRA_CSS + ST.CSS, "@@CONSENT@@": consent,
        "@@SCRIPT@@": SCRIPT.strip().replace("@@PROMOS@@", promos) + "\n" + ST.script(),
        "@@S_PROMO@@": str(s[0]), "@@S_REG@@": str(s[1]), "@@S_END@@": s[3], "@@S_SAVE@@": str(s[1] - s[0]),
        "@@A_PROMO@@": str(a[0]), "@@A_REG@@": str(a[1]), "@@A_END@@": a[3], "@@A_SAVE@@": str(a[1] - a[0]),
        "@@IOS@@": IOS, "@@ANDROID@@": ANDROID,
        "@@SLAB@@": A.pic("pro", 720, 960, "Lukas scenoje su IFBB PRO korta", lazy=False),
        "@@F1@@": '<img src="../img/sedmenys/k-selfie-600.webp?v=3" width="600" height="900" alt="" decoding="async">',
        "@@F2@@": '<img src="../img/arm/flex.jpg?v=c2" width="720" height="960" alt="" decoding="async">',
        "@@P1@@": _b.pic_main("Paulina ir Lukas sporto salėje prie veidrodžio", "(min-width: 60rem) 34rem, 94vw"),
        "@@P2@@": A.pic("gym", 720, 900, "Lukas sporto salėje"),
        "@@PROOF@@": proof, "@@BIO@@": A.pic("coach2", 540, 675, "Lukas taiso kliento pozą prieš varžybas"),
        "@@FEATS@@": "\n".join("        <li>%s</li>" % f for f in FEATS), "@@TIERS@@": tiers,
        "@@FAQ@@": faq,
        "@@MORE@@": "\n".join('      <figure><img src="../img/%s.jpg" width="%d" height="%d" alt="Kliento nuotraukos prieš ir po" loading="lazy" decoding="async"><figcaption>%s</figcaption></figure>' % m for m in MORE),
        "@@STORY@@": ST.html("../", "#programos", "Rinktis programą", "story_planai"),
    }
    _b.write("planai/index.html", _b.fill(_load("icons", "icons.py").expand(HTML), rep))


if __name__ == "__main__":
    build()
