#!/usr/bin/env python3
"""Surenka arm-day/index.html: INSANE ARM DAY landingas (žiemos tema).

Paleidimas iš repozitorijos šaknies:  python3 tools/build_arm.py
Puslapio HTML ranka neredaguok: pakeisk tekstus ar duomenis čia ir paleisk iš naujo.
Kaina ir akcijos pabaiga: konstantos PROMO, REGULAR, END (ir tokios pat skripte SCRIPT).
"""
import os, re, importlib.util

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location("site_build", os.path.join(ROOT, "tools", "build.py"))
_b = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_b)

APP = "https://www.insanecoaching.app"
BUY = APP + "/workout-plans/45a1b605-496e-4533-abe4-c9f24309f659?utm_source=insanecoaching.com&amp;utm_medium=landing&amp;utm_campaign=armday"
SITE = "https://insanecoaching.com/arm-day/"
IOS = "https://apps.apple.com/app/id6756788962"
ANDROID = "https://play.google.com/store/apps/details?id=com.insanepersona.coachpro"
PROMO, REGULAR, END = 15, 29, "2026-12-26T23:59:59+02:00"

LATIN = "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD"
LATIN_EXT = "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF"


def face(fam, w, f, rng, wrange=None):
    return '@font-face { font-family: "%s"; font-style: normal; font-weight: %s; font-display: swap; src: url(../fonts/%s.woff2) format("woff2"); unicode-range: %s; }' % (fam, wrange or w, f, rng)


FONTS = "\n".join([
    face("Barlow Condensed", 800, "barlow-condensed-latin-ext-800-normal", LATIN_EXT),
    face("Barlow Condensed", 800, "barlow-condensed-latin-800-normal", LATIN),
    face("Barlow Condensed", 700, "barlow-condensed-latin-ext-700-normal", LATIN_EXT),
    face("Barlow Condensed", 700, "barlow-condensed-latin-700-normal", LATIN),
    face("IBM Plex Mono", 500, "ibm-plex-mono-latin-ext-500-normal", LATIN_EXT),
    face("IBM Plex Mono", 500, "ibm-plex-mono-latin-500-normal", LATIN),
    face("Permanent Marker", 400, "permanent-marker-latin-400-normal", LATIN),
    face("Instrument Sans", None, "instrument-sans-latin-ext-wght-normal", LATIN_EXT, "400 700"),
    face("Instrument Sans", None, "instrument-sans-latin-wght-normal", LATIN, "400 700"),
])


def pic(name, w, h, alt, lazy=True, cls=""):
    extra = ' loading="lazy" decoding="async"' if lazy else ' decoding="async" fetchpriority="high"'
    return ('<picture%s><source type="image/webp" srcset="../img/arm/%s.webp?v=c2">'
            '<img src="../img/arm/%s.jpg?v=c2" width="%d" height="%d" alt="%s"%s></picture>') % (
        (' class="%s"' % cls) if cls else "", name, name, w, h, alt, extra)


# Programėlės video (YouTube id), pavadinimas, serijos, lygis
LOCK_SVG = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="10.5" width="16" height="10" rx="2.5"/><path d="M8 10.5V7.5a4 4 0 0 1 8 0v3"/></svg>'
FAKE = ['Pratimas su vaizdo instrukcija', 'Bicepso ir tricepso pratimas', 'Pratimas programėlėje', 'Video ir technikos paaiškinimas']

VIDEOS = [
    ("on1Gzn02frA", "Incline seated biceps curl", "3 × 10–12 · supersetas A", "LVL 1"),
    ("0VqpgR_MWLs", "Overhead triceps extension", "3 × 10–12 · supersetas A", "LVL 1"),
    ("ark3sGiFzzU", "Hammer curl", "3 × 12–15 · supersetas B", "LVL 1"),
    ("pFsHey9wCAs", "Cable triceps pushdown", "3 × 12–15 · supersetas B", "LVL 1"),
    ("X6jDPZ5-ulw", "Machine preacher curl", "4 × 8–10 · dropsetas", "LVL 2"),
    ("sjLGJATklNQ", "Spider curl", "3 × 12 · supersetas A", "LVL 2"),
    ("e-wXaxnvmxI", "Cable isolated biceps curl", "3 × 12–15 · supersetas B", "LVL 2"),
    ("sC_JvUYcPTs", "Bicepso „21“ finišas", "2 × 21 (7 + 7 + 7)", "LVL 2"),
    ("Efvxx2fQbFY", "Double rope triceps extension", "2 × 15 · po „21“", "LVL 2"),
]

# Klientų nuotraukos: failas, plotis, aukštis, užrašas, alt
CLIENTS = [
    ("c-47", 720, 719, "−47 kg", "Klientas prieš ir po: numetė 47 kg"),
    ("c-12", 720, 700, "Prieš / po", "Klientas prieš ir po, raumenys aiškiai didesni"),
    ("c-15", 720, 700, "101,6 → 86,4 kg", "Klientas prieš, 101,6 kg, ir po, 86,4 kg"),
    ("c-recomp", 720, 720, "Rekompozicija", "Klientas prieš ir po: mažiau riebalų, daugiau raumenų"),
    ("c-abs", 720, 719, "Prieš / po", "Klientas prieš ir po: liesesnis, matosi pilvo raumenys"),
    ("c-4m", 720, 956, "4 mėnesiai", "Klientas prieš ir po keturių mėnesių"),
    ("c-12-4", 720, 308, "88 → 75,6 kg", "Klientas prieš, 88 kg, ir po, 75,6 kg"),
    ("c-medal", 720, 700, "Prieš / po", "Kliento nuotraukos prieš ir po riebalų deginimo"),
    ("c-9", 720, 403, "12 savaičių", "Klientas prieš ir po 12 savaičių"),
]

# Galerija: failas, plotis, aukštis, alt
GALLERY = [
    ("gym", 720, 900, "Lukas sporto salėje rodo raumenis"),
    ("curl", 720, 960, "Lukas lenkia rankas su trosu"),
    ("coach", 519, 649, "Lukas taiso kliento pozą"),
    ("hang", 720, 960, "Lukas kabo ant skersinio"),
    ("g63", 720, 900, "Lukas su hanteliais prie automobilio"),
    ("flex", 720, 960, "Lukas įtempia bicepsą prie trosų"),
    ("pump", 720, 960, "Lukas po serijos su pumpu"),
]

# (nuotrauka, pavadinimas, serijos, lygis, alt)
MOVES = [
    ("flex", "Sunkūs lenkimai su hanteliais", "4 × 8–10 · 1 kartojimas atsargoje", "LVL 1", "Lukas įtempia bicepsą prie trosų"),
    ("bent", "Lenkimai pasilenkus", "3 × 12 · 2 sek. suspaudimas", "LVL 2", "Lukas daro lenkimus pasilenkęs"),
    ("curl", "Supersetas: biceps + triceps", "3 × 10–12 · be poilsio tarp pratimų", "LVL 1–2", "Lukas lenkia rankas su trosu"),
    ("hammer", "Hammer curl", "3 × 12–15 · dilbis ir rankos storis", "LVL 1", "Lukas daro plaktuko lenkimus"),
    ("pump", "Pump finišas", "4 × 15–20 · nuolatinis įtempimas", "Bonusas", "Lukas po serijos su pumpu"),
    ("cable", "Bicepso „21“ finišas", "7 + 7 + 7 · supersetas su tricepsu", "LVL 2", "Lukas lenkia ranką su trosu"),
]

LVL = {
    "1": [
        ("Pilvo presas apšilimui", "Pradžioje, kad įšiltum", [
            ("Hanging leg raise", "2 × 12–15"),
            ("Reverse crunch", "2 × 15"),
        ]),
        ("Sunkūs pratimai", "Be supersetų, poilsis 2 min.", [
            ("Dumbbell biceps curl", "4 × 8–10"),
            ("Dumbbell triceps press", "4 × 8–10"),
        ]),
        ("Supersetai", "Du pratimai iš eilės, poilsis tik po antrojo", [
            ("A · Incline seated biceps curl + Overhead triceps extension", "3 × 10–12"),
            ("B · Hammer curl + Cable triceps pushdown", "3 × 12–15"),
            ("Dropsetas: paskutinė pushdown serija", "−30 % ir iki galo"),
        ]),
        ("Dilbiai", "Be supersetų, poilsis iki 1 min.", [
            ("Forearm biceps curl (delnais žemyn)", "3 × 12–15"),
            ("Riešo lenkimas dilbiams (wrist curl)", "2 × 15–20"),
        ]),
    ],
    "2": [
        ("Pilvo presas apšilimui", "Pradžioje, kad įšiltum", [
            ("Incline leg raise", "3 × 12–15"),
            ("Toe touch crunch", "2 × 20"),
        ]),
        ("Sunkūs pratimai", "Be supersetų, poilsis 2 min.", [
            ("Machine preacher curl + dropset", "4 × 8–10"),
            ("Skull crusher su hanteliais", "4 × 8–10"),
        ]),
        ("Supersetai", "Du pratimai iš eilės, poilsis tik po antrojo", [
            ("A · Spider curl + Rope triceps extension", "3 × 12"),
            ("B · Cable isolated biceps curl + Triangle pushdown", "3 × 12–15"),
            ("C · Single arm cable curl + Single arm triceps extension", "3 × 12 / ranką"),
        ]),
        ("Finišas", "Supersetas D: bicepso „21“ ir iškart tricepsas", [
            ("D · Bicepso „21“ (7 + 7 + 7) + Double rope extension", "2 × 21 / 15"),
        ]),
    ],
}

# Serijų tipai, aiškinami prieš pavyzdinę treniruotę
SET_TYPES = [
    ("Supersetas", "Du pratimai iš eilės be poilsio, dažniausiai bicepsui ir tricepsui. Ilsiesi tik po antrojo."),
    ("„21“ finišas", "7 kartojimai apatinėje pusėje, 7 viršutinėje ir 7 pilna amplitude be sustojimo. LVL 2 gale, supersete su tricepsu."),
    ("Dropsetas", "Paskutinę seriją padaręs iki galo, sumažini svorį maždaug 30 % ir tęsi be poilsio."),
]

DAYS = ["Pr", "A", "T", "K", "Pn", "Š", "S"]
SPLITS = [
    ("Push / Pull / Legs", ["Push", "Pull", "ARM", "Kojos", "Push", "Pull", "–"]),
    ("Viršus / apačia", ["Viršus", "Apačia", "–", "Viršus", "Apačia", "ARM", "–"]),
    ("3 × viso kūno", ["Visas", "–", "Visas", "–", "Visas", "ARM", "–"]),
]

FAQ = [
    ("Ar tiks, jei sportuoju neseniai?", "Jei salėje sportuoji bent kelis mėnesius ir moki pagrindinius pratimus, pradėk nuo LVL 1. Svorį rinkis tokį, kad technika išliktų iki paskutinio kartojimo."),
    ("Kaip pridėti prie savo plano?", "Daryk kaip atskirą dieną, geriausia ne dieną prieš krūtinės ar nugaros treniruotę. Jei rankas jau treniruoji su krūtine ar nugara, tą dieną palik po 1–2 pratimus rankoms."),
    ("Ko reikės salėje?", "Trosų bloko, grifo (tinka ir EZ), hantelių, suolo ir lygiagrečių. Prie kiekvieno pratimo parašyta, kuo jį pakeisti, jei aparatas užimtas."),
    ("Ar tinka merginoms?", "Taip. Pratimai tie patys, svorius rinkiesi pagal save."),
    ("Kiek trunka treniruotė?", "Apie 50–60 minučių kartu su pilvo presu pradžioje."),
    ("Kaip gausiu programą?", "Paspaudi mygtuką, susikuri paskyrą (el. paštas ir slaptažodis) ir apmoki kortele, „Apple Pay“ arba „Google Pay“. Tada atsisiunti „Insane Coaching PRO“ (iPhone ir Android), prisijungi tuo pačiu el. paštu ir slaptažodžiu, ir programa jau būna tavo planuose. Visi žingsniai: insanecoaching.com/pradzia."),
    ("Kaip gausiu dovanų PDF?", "Iš karto po apmokėjimo, padėkos puslapyje, galėsi atsisiųsti abu gidus: „3 valgymų sistema“ ir „6–12–25 metodas“. Nuorodas rasi ir programos aprašyme programėlėje."),
    ("Ar mokėsiu kas mėnesį?", "Ne. Mokėjimas vienkartinis, prieiga visam laikui."),
    ("Ar Lukas prižiūrės mano progresą?", "Ne, tai programa savarankiškoms treniruotėms. Asmeninis sporto ir mitybos planas su savaitine Luko peržiūra yra 1:1 koučingas."),
    ("O jei programa netiks?", "Per 14 dienų nuo pirkimo parašyk @insane_lukas arba lukas@insanecoaching.com ir grąžinsiu pinigus."),
    ("Ar galiu padovanoti?", "Taip. Dovanų puslapyje apmoki ir iš karto gauni kuponą PDF su kodu. Yra ir INSANE STACK rinkinys su papildais."),
]


def mountains(cls, tint=("#E9F0F5", "#C3D2DD", "#8EA4B7"), uid="a"):
    a, b, c = tint
    return ('<svg class="%s" viewBox="0 0 1440 360" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
            '<defs><linearGradient id="m1%s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>'
            '<linearGradient id="m2%s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s"/><stop offset=".55" stop-color="%s"/></linearGradient></defs>'
            '<path fill="%s" opacity=".55" d="M0 210 L120 150 L210 190 L330 92 L420 160 L520 120 L610 175 L735 70 L850 150 L960 110 L1070 170 L1190 96 L1300 150 L1440 118 L1440 360 L0 360Z"/>'
            '<path fill="url(#m1%s)" d="M0 260 L90 230 L190 250 L300 170 L370 205 L470 150 L560 215 L650 190 L760 120 L835 168 L905 140 L1010 215 L1120 180 L1230 222 L1330 168 L1440 205 L1440 360 L0 360Z"/>'
            '<path fill="url(#m2%s)" d="M0 300 L140 272 L260 296 L400 250 L520 288 L640 262 L780 300 L930 268 L1060 296 L1200 270 L1330 294 L1440 280 L1440 360 L0 360Z"/>'
            '</svg>') % (cls, uid, a, b, uid, "#FFFFFF", a, c, uid, uid)


CSS = r"""
:root { --ice: #EEF3F7; --frost: #DCE5EC; --glacier: #AFC3D3; --steel: #5A6F82; --slate: #33465A; --night: #101922; --ink: #0E1620; --cyan: #BFE6FF;
  --cond: "Barlow Condensed", "Arial Narrow", Impact, sans-serif; --mono: "IBM Plex Mono", ui-monospace, Menlo, monospace; --sans: "Instrument Sans", "Helvetica Neue", Arial, sans-serif; --tag: "Permanent Marker", "Comic Sans MS", cursive;
  --gut-l: max(20px, env(safe-area-inset-left, 0px)); --gut-r: max(20px, env(safe-area-inset-right, 0px)); }
* { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; scroll-behavior: smooth; }
[hidden] { display: none !important; }
body { margin: 0; background: var(--ice); color: var(--ink); font: 400 1.0625rem/1.6 var(--sans); padding-bottom: 4.6rem; }
img, video { max-width: 100%; display: block; }
picture { display: block; }
h1, h2, h3, p, ul, ol, figure, dl, dd { margin: 0; }
a { color: inherit; text-underline-offset: 3px; }
a:focus-visible, button:focus-visible, summary:focus-visible { outline: 2px solid currentColor; outline-offset: 3px; }
.vh { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
.wrap { width: 100%; max-width: 76rem; margin-inline: auto; padding-left: var(--gut-l); padding-right: var(--gut-r); }
.mono { font: 500 .72rem/1.35 var(--mono); letter-spacing: .06em; text-transform: uppercase; }
h2 { font: 800 clamp(2.6rem, 10vw, 5rem)/.88 var(--cond); text-transform: uppercase; letter-spacing: -.005em; max-width: 14em; }
h3 { font: 700 1.45rem/1.05 var(--cond); text-transform: uppercase; letter-spacing: .01em; }
.sec { padding-block: clamp(3.5rem, 9vw, 6.5rem); position: relative; }
.lead-in { margin-top: 1rem; max-width: 36rem; color: #4A5968; }
.example-tag { display: inline-block; margin: 0 0 .8rem; padding: .35rem .8rem; border-radius: 999px; background: #0B1622; color: #fff; font-size: .85rem; font-weight: 700; }
.settypes { display: grid; gap: .8rem; margin: 1.6rem 0 2rem; }
@media (min-width: 760px) { .settypes { grid-template-columns: repeat(3, 1fr); } }
.settypes .st { background: #fff; border-radius: 18px; padding: 1.1rem 1.2rem; box-shadow: 0 1px 0 #D2DCE5; }
.settypes h3 { margin: 0 0 .4rem; font: 800 1.6rem/1 "Barlow Condensed", "Arial Narrow", sans-serif; text-transform: uppercase; }
.settypes p { margin: 0; color: #4A5968; font-size: .95rem; }
.btn { display: inline-flex; align-items: center; justify-content: center; gap: .7rem; min-height: 3.6rem; padding: .85rem 1.8rem; font: 800 1.2rem/1 var(--cond); letter-spacing: .06em; text-transform: uppercase; text-decoration: none; border: 0; border-radius: 999px; cursor: pointer; transition: transform .15s ease, background-color .15s ease; }
.btn:active { transform: scale(.98); }
.btn-ice { background: #fff; color: var(--night); box-shadow: 0 10px 30px rgba(10, 20, 30, .28); }
.btn-ice:hover { background: var(--cyan); }
.btn-night { background: var(--night); color: #fff; }
.btn-night:hover { background: var(--slate); }
.btn .arr { width: 1.6rem; height: 1.6rem; border-radius: 50%; display: grid; place-items: center; background: var(--night); color: #fff; font: 700 .95rem/1 var(--sans); }
.btn-night .arr { background: #fff; color: var(--night); }
/* juosta ir antraštė */
.ribbon { background: var(--night); color: #E4ECF2; text-align: center; padding: calc(.5rem + env(safe-area-inset-top, 0px)) var(--gut-r) .5rem var(--gut-l); font: 500 .72rem/1.4 var(--mono); letter-spacing: .06em; text-transform: uppercase; }
.ribbon b { color: var(--cyan); font-weight: 500; }
.bar { position: absolute; left: 0; right: 0; z-index: 5; }
.bar .wrap { display: flex; align-items: center; gap: 1rem; min-height: 4rem; color: #fff; }
.brand { display: grid; text-decoration: none; margin-right: auto; line-height: 1.1; }
.brand b { font: 800 1.15rem/1 var(--cond); letter-spacing: .14em; }
.brand span { font: 500 .62rem/1.3 var(--mono); letter-spacing: .08em; text-transform: uppercase; opacity: .75; }
.bar a.lnk { font: 500 .7rem/1 var(--mono); letter-spacing: .08em; text-transform: uppercase; text-decoration: none; padding: .7rem .2rem; opacity: .85; }
.bar a.lnk:hover { opacity: 1; }
/* hero */
.hero { position: relative; overflow: hidden; color: #fff; background: linear-gradient(180deg, #3E5367 0%, #5C7387 38%, #8399AC 68%, #B9C9D6 100%); padding-top: 4.6rem; isolation: isolate; }
.hero::before { content: ""; position: absolute; inset: 0; z-index: -1; background: radial-gradient(60% 45% at 75% 18%, rgba(191, 230, 255, .35), transparent 70%), radial-gradient(40% 35% at 10% 80%, rgba(255, 255, 255, .25), transparent 70%); }
.grain { position: absolute; inset: 0; pointer-events: none; z-index: 4; opacity: .16; mix-blend-mode: overlay; background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 .9 0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E"); }
.snow { position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; z-index: 3; }
.mtn { position: absolute; left: 0; right: 0; bottom: -1px; width: 100%; height: clamp(9rem, 26vw, 22rem); z-index: 0; }
.hero-grid { position: relative; z-index: 2; display: grid; gap: 2rem; padding-bottom: clamp(4.5rem, 12vw, 8rem); }
.specs { display: flex; flex-wrap: wrap; gap: .4rem 1.4rem; opacity: .9; }
.specs span::before { content: "■ "; color: var(--cyan); }
.title { position: relative; margin-top: 1.2rem; margin-bottom: 1.6rem; }
h1 { font: 800 clamp(5rem, 24vw, 12.5rem)/.8 var(--cond); text-transform: uppercase; letter-spacing: -.01em; }
h1 .out { display: block; color: transparent; -webkit-text-stroke: 2px #fff; }
h1 .sol { display: block; text-shadow: 0 12px 40px rgba(16, 25, 34, .35); }
h1 sup { font: 500 .8rem/1 var(--mono); letter-spacing: .08em; vertical-align: top; margin-left: .3rem; position: relative; top: 1.2em; -webkit-text-stroke: 0; color: #fff; }
.tag { position: absolute; font: 400 clamp(1.7rem, 7vw, 3.6rem)/1 var(--tag); color: var(--cyan); transform: rotate(-9deg); right: 0; bottom: -2.4rem; text-shadow: 0 3px 0 rgba(16, 25, 34, .35); white-space: nowrap; pointer-events: none; }
.hero-copy { display: grid; gap: 1.4rem; justify-items: start; align-content: start; }
.hero-copy .sub { max-width: 32rem; font-size: clamp(1.05rem, 2.6vw, 1.2rem); line-height: 1.5; color: #F1F6FA; }
.deal { display: grid; gap: .9rem; width: 100%; max-width: 30rem; padding: 1.1rem 1.2rem 1.25rem; border: 1px solid rgba(255, 255, 255, .35); border-radius: 22px; background: rgba(16, 25, 34, .28); backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); }
.deal-top { display: flex; align-items: flex-end; flex-wrap: wrap; gap: .3rem 1rem; }
.deal .now { font: 800 4.2rem/.85 var(--cond); }
.deal s { font: 700 1.7rem/1 var(--cond); opacity: .75; text-decoration-thickness: 3px; text-decoration-color: var(--cyan); }
.deal .when { flex-basis: 100%; }
.clock { display: grid; grid-template-columns: repeat(4, 1fr); gap: .45rem; }
.clock div { text-align: center; border-radius: 12px; background: rgba(255, 255, 255, .12); padding: .45rem 0 .35rem; }
.clock b { display: block; font: 800 1.9rem/1 var(--cond); font-variant-numeric: tabular-nums; }
.clock span { font: 500 .58rem/1.3 var(--mono); letter-spacing: .08em; text-transform: uppercase; opacity: .8; }
.deal .btn { width: 100%; }
.deal small { font-size: .82rem; line-height: 1.45; opacity: .85; }
.vid { position: relative; border-radius: 28px; overflow: hidden; background: #1A2633; box-shadow: 0 30px 70px rgba(10, 20, 30, .45); aspect-ratio: 4 / 5; max-width: 30rem; width: 100%; justify-self: center; }
.vid video, .vid img { width: 100%; height: 100%; object-fit: cover; }
.vid .hud { position: absolute; left: 0; right: 0; padding: .9rem 1rem; display: flex; justify-content: space-between; gap: .5rem; color: #fff; text-shadow: 0 1px 8px rgba(0, 0, 0, .5); }
.vid .hud.t { top: 0; } .vid .hud.b { bottom: 0; background: linear-gradient(transparent, rgba(10, 18, 26, .55)); }
.rec::before { content: ""; display: inline-block; width: .55rem; height: .55rem; border-radius: 50%; background: #FF4D4D; margin-right: .45rem; animation: blink 1.2s steps(2, start) infinite; }
@keyframes blink { to { visibility: hidden; } }
.vid::after { content: ""; position: absolute; inset: .7rem; border: 1px solid rgba(255, 255, 255, .25); border-radius: 22px; pointer-events: none; }
/* bėganti eilutė */
.ticker { background: var(--night); color: #fff; overflow: hidden; padding: .9rem 0; border-block: 1px solid rgba(255, 255, 255, .08); }
.ticker p { display: flex; width: max-content; font: 800 clamp(1.5rem, 4vw, 2.2rem)/1 var(--cond); text-transform: uppercase; letter-spacing: .03em; animation: slide 36s linear infinite; }
.ticker span { padding-right: 2rem; }
.ticker span:nth-child(even) { color: transparent; -webkit-text-stroke: 1px #fff; }
.ticker span::after { content: "✦"; color: var(--cyan); -webkit-text-stroke: 0; margin-left: 2rem; font-size: .6em; vertical-align: .25em; }
@keyframes slide { to { transform: translateX(-50%); } }
/* skaičiai */
.stats { display: grid; grid-template-columns: repeat(2, 1fr); gap: 1px; background: var(--line, #C9D5DF); border: 1px solid #C9D5DF; border-radius: 22px; overflow: hidden; margin-top: 2.2rem; }
.stats div { background: #fff; padding: 1.2rem 1.1rem 1.3rem; display: grid; gap: .3rem; }
.stats b { font: 800 clamp(3rem, 11vw, 4.6rem)/.85 var(--cond); }
.stats span { color: #4A5968; font-size: .95rem; line-height: 1.35; }
@media (min-width: 48rem) { .stats { grid-template-columns: repeat(4, 1fr); } }
/* pratimai */
.drop { background: var(--steel); color: #fff; overflow: hidden; }
.drop .lead-in { color: #E2EAF0; }
.drop-head { display: grid; gap: 1rem; }
@media (min-width: 56rem) { .drop-head { grid-template-columns: 1fr auto; align-items: end; } }
.grid6 { margin-top: 2.2rem; display: grid; grid-template-columns: repeat(2, 1fr); gap: .8rem; list-style: none; padding: 0; }
@media (min-width: 56rem) { .grid6 { grid-template-columns: repeat(3, 1fr); gap: 1.1rem; } }
.move { background: #6B8194; border-radius: 18px; overflow: hidden; position: relative; display: grid; }
.move picture { aspect-ratio: 3 / 4; overflow: hidden; }
.move img { width: 100%; height: 100%; object-fit: cover; transition: transform .5s ease; }
.move:hover img { transform: scale(1.04); }
.move .lv { position: absolute; top: .7rem; left: .7rem; background: rgba(16, 25, 34, .72); color: #fff; border-radius: 999px; padding: .35rem .6rem; }
.move .n { position: absolute; top: .7rem; right: .8rem; font: 800 1.6rem/1 var(--cond); color: #fff; text-shadow: 0 2px 10px rgba(0, 0, 0, .4); }
.move div { padding: .8rem .85rem 1rem; display: grid; gap: .35rem; }
.move h3 { font-size: clamp(1.15rem, 3.6vw, 1.5rem); }
.move .mono { color: #DCE6EE; font-size: .64rem; }
/* programa */
.plan-tabs { margin-top: 2rem; display: inline-flex; padding: .3rem; border-radius: 999px; background: var(--frost); gap: .3rem; }
.plan-tabs button { font: 800 1.15rem/1 var(--cond); letter-spacing: .06em; text-transform: uppercase; border: 0; background: transparent; color: var(--slate); padding: .85rem 1.3rem; border-radius: 999px; cursor: pointer; }
.plan-tabs button[aria-pressed="true"] { background: var(--night); color: #fff; }
.plan-tabs small { font: 500 .62rem/1 var(--mono); letter-spacing: .06em; margin-left: .35rem; opacity: .75; }
.blocks { margin-top: 1.6rem; list-style: none; padding: 0; display: grid; gap: 1rem; counter-reset: b; }
@media (min-width: 56rem) { .blocks { grid-template-columns: 1fr 1fr; gap: 1.2rem; } }
.block { counter-increment: b; background: #fff; border: 1px solid #D3DDE5; border-radius: 22px; padding: 1.2rem 1.2rem .6rem; }
.block-h { display: flex; gap: .9rem; align-items: baseline; }
.block-h::before { content: "0" counter(b); font: 800 2.4rem/.8 var(--cond); color: var(--glacier); }
.block-h p { color: #5A6878; font-size: .9rem; margin-top: .3rem; }
.block ul { list-style: none; padding: 0; margin-top: .8rem; }
.block li { display: flex; justify-content: space-between; gap: 1rem; padding: .7rem 0; border-top: 1px dashed #C9D5DF; font-size: .98rem; line-height: 1.35; }
.block li span:last-child { font: 700 1.15rem/1.2 var(--cond); white-space: nowrap; letter-spacing: .02em; }
/* savaitė */
.split { background: var(--frost); }
.weeks { margin-top: 2rem; display: grid; gap: 1rem; }
@media (min-width: 56rem) { .weeks { grid-template-columns: repeat(3, 1fr); } }
.week { background: #fff; border-radius: 22px; padding: 1.1rem 1rem 1.2rem; display: grid; gap: .9rem; }
.days { display: grid; grid-template-columns: repeat(7, 1fr); gap: .3rem; list-style: none; padding: 0; }
.days li { display: grid; gap: .3rem; text-align: center; }
.days .d { font: 500 .62rem/1 var(--mono); color: #6A7886; }
.days .w { font: 700 .82rem/1 var(--cond); text-transform: uppercase; background: var(--ice); border-radius: 8px; padding: .55rem 0; letter-spacing: .02em; overflow: hidden; }
.days .arm .w { background: var(--night); color: #fff; }
.days .off .w { color: #9AA7B3; }
.rule { margin-top: 1.4rem; max-width: 46rem; color: #3E4C5A; }
/* apie */
.about { background: var(--night); color: #E4ECF2; overflow: hidden; isolation: isolate; }
.about .mtn { opacity: .22; top: auto; }
.about .giant { color: transparent; }
.giant { font: 800 clamp(3.4rem, 15vw, 9.5rem)/.82 var(--cond); text-transform: uppercase; color: transparent; -webkit-text-stroke: 1.5px rgba(255, 255, 255, .55); letter-spacing: -.01em; }
.giant b { color: #fff; -webkit-text-stroke: 0; font-weight: 800; }
.about-grid { margin-top: 2.4rem; display: grid; gap: 2rem; align-items: center; position: relative; z-index: 1; }
@media (min-width: 56rem) { .about-grid { grid-template-columns: 1fr 1fr; gap: 3.5rem; } }
.pair { display: grid; grid-template-columns: 1fr 1fr; gap: .8rem; align-items: start; }
.pair picture { border-radius: 20px; overflow: hidden; aspect-ratio: 3 / 4; }
.pair picture:last-child { margin-top: 2.4rem; }
.pair img { width: 100%; height: 100%; object-fit: cover; }
.facts { list-style: none; padding: 0; display: grid; gap: 0; margin-top: 1.4rem; border-top: 1px solid rgba(255, 255, 255, .15); }
.facts li { display: grid; grid-template-columns: 6.2rem 1fr; gap: 1rem; padding: .85rem 0; border-bottom: 1px solid rgba(255, 255, 255, .15); align-items: baseline; }
.facts b { font: 800 1.9rem/1 var(--cond); color: #fff; }
.about h3 { font-size: 2.2rem; color: #fff; }
.about p { color: #C7D3DD; }
/* pasiūlymas */
.offer-grid { margin-top: 2.2rem; display: grid; gap: 1.2rem; align-items: start; }
@media (min-width: 56rem) { .offer-grid { grid-template-columns: 1.1fr .9fr; gap: 2rem; } }
.incl { list-style: none; padding: 0; background: #fff; border-radius: 22px; padding: .3rem 1.2rem; border: 1px solid #D3DDE5; }
.incl li { padding: .9rem 0; border-bottom: 1px solid #E2E9EF; display: grid; grid-template-columns: 2.6rem minmax(0, 1fr); column-gap: .9rem; align-items: center; }
.incl li:last-child { border-bottom: 0; }
.incl .ic { grid-row: span 2; box-sizing: border-box; width: 2.6rem; height: 2.6rem; padding: .58rem; border-radius: 12px; background: var(--night); color: var(--cyan); }
.incl b { font-size: 1rem; line-height: 1.25; align-self: end; }
.incl span { grid-column: 2; font-size: .9rem; line-height: 1.35; color: #4A5968; align-self: start; }
.auth { list-style: none; padding: 0; margin: 0; width: 100%; max-width: 32rem; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: .5rem; }
.auth li { display: grid; align-content: start; gap: .2rem; padding: .75rem .6rem .8rem; border-radius: 14px; background: rgba(16, 25, 34, .42); box-shadow: inset 0 0 0 1px rgba(255, 255, 255, .22); color: #fff; }
.auth .ic { width: 1.5rem; height: 1.5rem; color: var(--cyan); margin-bottom: .3rem; }
.auth b { font: 800 clamp(1.3rem, 5.8vw, 1.7rem)/.95 var(--cond); text-transform: uppercase; white-space: nowrap; }
.auth span { font-size: .74rem; line-height: 1.25; color: #D5E0E9; }
@media (min-width: 600px) { .auth li { padding: .95rem .9rem 1rem; } .auth span { font-size: .82rem; } }
.sec.appx { background: #0B131B; color: #E8EEF3; }
.sec.appx h2 { color: #fff; }
.app-id { display: flex; align-items: center; gap: .8rem; margin: 1.2rem 0 0; font-size: .9rem; color: #C3CEDA; line-height: 1.3; }
.app-id img { width: 3.2rem; height: 3.2rem; border-radius: 22%; box-shadow: 0 0 0 1px rgba(255,255,255,.15); }
.app-id b { display: block; color: #fff; font-size: 1rem; }
.appx-why { list-style: none; margin: 1.6rem 0 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(14rem, 1fr)); gap: 1rem 1.6rem; max-width: 62rem; }
.appx-why li { padding-left: 1.9rem; position: relative; color: #C3CEDA; font-size: .95rem; line-height: 1.45; }
.appx-why li::before { content: "✓"; position: absolute; left: 0; top: 0; width: 1.35rem; height: 1.35rem; border-radius: 50%; background: #1FD1E6; color: #071018; font-weight: 800; font-size: .8rem; display: grid; place-items: center; }
.appx-why b { display: block; color: #fff; font-size: 1rem; margin-bottom: .15rem; }
.appx-sub { margin: 1rem 0 0; max-width: 36rem; color: #D5DDE6; }
.appx-grid { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 1.6rem; margin-top: 2rem; align-items: start; max-width: 62rem; }
.appx-grid figure { margin: 0; scroll-snap-align: start; }
.appx-grid video { display: block; width: 100%; height: auto; border-radius: 1.5rem; background: #000; box-shadow: 0 0 0 5px #1A2836, 0 20px 50px rgba(0, 0, 0, .5); }
.appx-grid img { display: block; width: 100%; height: auto; border-radius: 1.5rem; box-shadow: 0 0 0 5px #1A2836, 0 20px 50px rgba(0, 0, 0, .5); }
.appx-grid figcaption { margin-top: .9rem; font-size: .88rem; line-height: 1.4; color: #C3CEDA; }
.appx-grid figcaption b { display: block; color: #fff; font-size: 1rem; margin-bottom: .2rem; }
.appx-note { margin: 1.6rem 0 0; font-size: .92rem; color: #C3CEDA; max-width: 40rem; }
@media (max-width: 52rem) { .appx-grid { grid-template-columns: none; grid-auto-flow: column; grid-auto-columns: min(60%, 15rem); gap: 1rem; overflow-x: auto; scroll-snap-type: x mandatory; padding: 6px 6px 1rem; margin-inline: -6px; } }
.gifts { display: grid; grid-template-columns: 1fr 1fr; gap: .7rem; }
.gifts figure { margin: 0; background: rgba(255,255,255,.08); border-radius: 14px; padding: .5rem; }
.gifts img { border-radius: 9px; width: 100%; height: auto; aspect-ratio: 600/751; object-fit: cover; }
.gifts figcaption { font: 800 1.05rem/1.05 var(--cond); text-transform: uppercase; margin-top: .45rem; }
.gifts figcaption span { display: block; font: 500 .66rem/1.3 var(--mono); letter-spacing: .06em; opacity: .75; margin-top: .2rem; }
.price { background: linear-gradient(160deg, #5A6F82, #33465A); color: #fff; border-radius: 26px; padding: 1.5rem 1.3rem; display: grid; gap: .9rem; position: relative; overflow: hidden; }
@media (min-width: 56rem) { .price { position: sticky; top: 1rem; } }
.price .now { font: 800 6rem/.8 var(--cond); }
.price s { font: 700 2rem/1 var(--cond); opacity: .7; text-decoration-color: var(--cyan); text-decoration-thickness: 3px; }
.price .row { display: flex; align-items: flex-end; gap: 1rem; flex-wrap: wrap; }
.price .btn { width: 100%; }
.price small { font-size: .84rem; opacity: .85; line-height: 1.5; }
.stores { display: flex; gap: .5rem; flex-wrap: wrap; }
.stores a { font: 500 .66rem/1 var(--mono); letter-spacing: .06em; text-transform: uppercase; text-decoration: none; border: 1px solid rgba(255, 255, 255, .45); border-radius: 999px; padding: .6rem .8rem; }
/* DUK */
.faq { margin-top: 2rem; max-width: 50rem; border-top: 2px solid var(--night); }
.faq details { border-bottom: 1px solid #C9D5DF; }
.faq summary { cursor: pointer; list-style: none; padding: 1.1rem 2.5rem 1.1rem 0; position: relative; font: 700 1.35rem/1.15 var(--cond); text-transform: uppercase; letter-spacing: .01em; }
.faq summary::-webkit-details-marker { display: none; }
.faq summary::after { content: "+"; position: absolute; right: .2rem; top: .9rem; font: 400 1.8rem/1 var(--sans); }
.faq details[open] summary::after { content: "–"; }
.faq p { padding-bottom: 1.2rem; max-width: 42rem; color: #3E4C5A; }
/* pabaiga */
.last { position: relative; overflow: hidden; background: linear-gradient(180deg, #33465A, #5A6F82 60%, #AFC3D3); color: #fff; text-align: center; isolation: isolate; padding-block: clamp(4.5rem, 12vw, 8rem) clamp(9rem, 22vw, 15rem); }
.last .wrap { position: relative; z-index: 2; display: grid; justify-items: center; gap: 1.2rem; }
.last h2 { max-width: none; font-size: clamp(3.4rem, 14vw, 8rem); }
.last p { max-width: 32rem; color: #EAF1F6; }
.foot { background: var(--night); color: #9FB0BF; padding-block: 1.8rem calc(1.8rem + env(safe-area-inset-bottom, 0px)); font-size: .85rem; }
.foot .wrap { display: grid; gap: .7rem; }
.foot b { color: #fff; }
.foot .links { display: flex; flex-wrap: wrap; gap: .4rem 1.3rem; }
.foot .links a, .foot .links button { background: none; border: 0; padding: 0; font: inherit; color: inherit; text-decoration: underline; cursor: pointer; }
body.cc-on .foot { padding-bottom: 12rem; }
/* lipni juosta */
.price .guar { margin: .4rem 0 0; font-size: .88rem; opacity: .85; }
.price .guar a { color: inherit; font-weight: 700; }
.stick { position: fixed; left: 0; right: 0; bottom: 0; z-index: 6; display: flex; align-items: center; justify-content: space-between; gap: .8rem; padding: .55rem max(14px, env(safe-area-inset-right, 0px)) calc(.55rem + env(safe-area-inset-bottom, 0px)) max(14px, env(safe-area-inset-left, 0px)); background: rgba(16, 25, 34, .92); backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); color: #fff; transition: transform .25s ease; }
.stick.off { transform: translateY(115%); }
.stick b { display: block; font: 800 1.7rem/1 var(--cond); }
.stick b s { font-size: 1rem; opacity: .6; margin-left: .4rem; text-decoration-color: var(--cyan); }
.stick .btn { min-height: 2.9rem; padding: .5rem 1.1rem; font-size: 1rem; }
body.cc-on .stick { display: none; }
.cc { position: fixed; left: 0; right: 0; bottom: 0; z-index: 7; background: #fff; color: var(--ink); border-radius: 22px 22px 0 0; box-shadow: 0 -10px 30px rgba(0, 0, 0, .25); padding: 1rem max(16px, env(safe-area-inset-right, 0px)) calc(1rem + env(safe-area-inset-bottom, 0px)) max(16px, env(safe-area-inset-left, 0px)); }
.cc-in { max-width: 36rem; margin-inline: auto; display: grid; gap: .7rem; }
.cc p { font-size: .875rem; line-height: 1.45; color: #4A5968; }
.cc-btns { display: grid; grid-template-columns: 1fr 1fr; gap: .5rem; }
.cc .btn { min-height: 2.8rem; padding: .5rem 1rem; font-size: 1rem; }
.cc .btn-ghost { background: transparent; border: 1.5px solid var(--ink); color: var(--ink); }
.vcard { display: grid; gap: .55rem; }
.yt { position: relative; display: block; width: 100%; padding: 0; border: 0; border-radius: 18px; overflow: hidden; background: #1A2633; aspect-ratio: 16 / 9; cursor: pointer; }
.yt img { width: 100%; height: 100%; object-fit: cover; filter: grayscale(.85) contrast(1.08) brightness(1.04); }
.yt::before { content: ""; position: absolute; inset: 0; background: linear-gradient(160deg, rgba(90, 111, 130, .35), rgba(16, 25, 34, .55)); mix-blend-mode: multiply; }
.yt .play { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%); width: 3.6rem; height: 3.6rem; border-radius: 50%; background: rgba(255, 255, 255, .92); display: grid; place-items: center; box-shadow: 0 10px 30px rgba(0, 0, 0, .35); }
.yt .play::after { content: ""; border-left: 15px solid var(--night); border-top: 10px solid transparent; border-bottom: 10px solid transparent; margin-left: 4px; }
.yt .lv { position: absolute; top: .7rem; left: .7rem; background: rgba(16, 25, 34, .72); color: #fff; border-radius: 999px; padding: .35rem .6rem; z-index: 1; }
.yt iframe { position: absolute; inset: 0; width: 100%; height: 100%; border: 0; }
.yt.on::before, .yt.on .play, .yt.on .lv { display: none; }
@media (max-width: 39.99rem) { .vgrid { grid-template-columns: 1fr 1fr; gap: 1.2rem .8rem; } .vcard:not(.vlock) { grid-column: 1 / -1; } .vlock h3 { font-size: 1.05rem; } }
.vlock .yt { cursor: default; } .vlock .yt img { filter: grayscale(.85) blur(9px); transform: scale(1.12); }
.vlock .lk { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%); width: 3.2rem; height: 3.2rem; border-radius: 50%; background: rgba(255, 255, 255, .92); color: var(--night); display: grid; place-items: center; z-index: 1; }
.vlock .lk svg { width: 1.4rem; height: 1.4rem; } .vlock h3 { opacity: .8; }
.block.locked ul { filter: blur(5px); user-select: none; pointer-events: none; }
.lock-note { display: flex; align-items: center; gap: .5rem; margin: .4rem 0 .6rem; font-weight: 600; font-size: .92rem; color: var(--night); }
.vcard h3 { font-size: 1.4rem; color: #fff; } .vcard .mono { color: #DCE6EE; font-size: .64rem; }
.vgrid { margin-top: 2.2rem; display: grid; gap: 1.4rem 1rem; list-style: none; padding: 0; }
@media (min-width: 40rem) { .vgrid { grid-template-columns: repeat(2, 1fr); } }
@media (min-width: 64rem) { .vgrid { grid-template-columns: repeat(3, 1fr); gap: 1.8rem 1.2rem; } }
.vnote { margin-top: 1.4rem; color: #DCE6EE; font-size: .9rem; }
/* kelias */
.road { display: grid; gap: 1.6rem; margin-top: 2.2rem; align-items: start; }
@media (min-width: 60rem) { .road { grid-template-columns: 1fr 1fr 1.25fr; gap: 1.6rem; } .road .yr:nth-child(2) { margin-top: 3rem; } }
.yr { position: relative; }
.yr picture { border-radius: 22px; overflow: hidden; aspect-ratio: 3 / 4; box-shadow: 0 20px 50px rgba(16, 25, 34, .25); }
.yr img { width: 100%; height: 100%; object-fit: cover; object-position: 50% 30%; }
.yr .big { position: absolute; left: 1rem; bottom: 3.2rem; font: 800 clamp(3.6rem, 12vw, 5.8rem)/.8 var(--cond); color: #fff; text-shadow: 0 6px 30px rgba(0, 0, 0, .45); }
.yr p { margin-top: .7rem; }
.timeline { list-style: none; padding: 0; border-left: 2px solid var(--glacier); display: grid; gap: 1.3rem; margin-top: 1.2rem; }
.timeline li { padding-left: 1.2rem; position: relative; }
.timeline li::before { content: ""; position: absolute; left: -.48rem; top: .35rem; width: .8rem; height: .8rem; border-radius: 50%; background: var(--night); box-shadow: 0 0 0 4px var(--ice); }
.timeline b { display: block; font: 800 1.6rem/1 var(--cond); text-transform: uppercase; }
.timeline span { color: #4A5968; }
.quote { font: 400 1.7rem/1.1 var(--tag); color: var(--slate); transform: rotate(-2deg); }
/* klientai */
.wall { margin-top: 2.2rem; columns: 2 10rem; column-gap: .9rem; }
@media (min-width: 56rem) { .wall { columns: 3 16rem; column-gap: 1.2rem; } }
.wall figure { break-inside: avoid; margin-bottom: 1rem; background: #fff; border-radius: 18px; overflow: hidden; box-shadow: 0 14px 34px rgba(0, 0, 0, .25); }
.wall img { width: 100%; height: auto; }
.wall figcaption { display: flex; justify-content: space-between; align-items: baseline; gap: .5rem; padding: .7rem .85rem .8rem; color: var(--ink); }
.wall figcaption b { font: 800 1.4rem/1 var(--cond); text-transform: uppercase; }
.wall figcaption .mono { color: #6A7886; }
.disclaim { margin-top: 1.2rem; color: #C7D3DD; max-width: 46rem; font-size: .88rem; }
.res-stats { display: flex; flex-wrap: wrap; gap: 1rem 2.6rem; margin-top: 1.6rem; }
.res-stats b { display: block; font: 800 clamp(2.8rem, 9vw, 4.2rem)/.85 var(--cond); color: #fff; }
.res-stats span { color: #C7D3DD; font-size: .92rem; }
/* galerija */
.gal { display: grid; grid-auto-flow: column; grid-auto-columns: min(62vw, 17rem); gap: .9rem; overflow-x: auto; scroll-snap-type: x mandatory; padding: 2rem var(--gut-r) 1rem var(--gut-l); scrollbar-width: none; }
.gal::-webkit-scrollbar { display: none; }
.gal picture { scroll-snap-align: center; border-radius: 20px; overflow: hidden; aspect-ratio: 3 / 4; box-shadow: 0 16px 40px rgba(16, 25, 34, .25); }
.gal picture:nth-child(even) { transform: translateY(1.6rem); }
.gal img { width: 100%; height: 100%; object-fit: cover; }
.gal-sec { padding-bottom: clamp(3.5rem, 8vw, 5rem); overflow: hidden; }
@media (min-width: 72rem) { .gal { grid-auto-flow: row; grid-template-columns: repeat(7, 1fr); overflow: visible; max-width: 90rem; margin-inline: auto; } }
.price .per { margin: .3rem 0 .6rem; font-size: .95rem; font-weight: 600; }
.after .promo { display: none !important; }
@media (min-width: 56rem) {
  body { padding-bottom: 0; }
  .stick { display: none; }
  .hero { padding-top: 5.2rem; }
  .hero-grid { grid-template-columns: minmax(0, 1.25fr) minmax(0, .75fr); grid-template-areas: "t v" "c v"; align-items: start; column-gap: 3rem; row-gap: 1.6rem; }
  .title { grid-area: t; margin-top: .6rem; }
  .vid { grid-area: v; align-self: center; max-width: 26rem; }
  .hero-copy { grid-area: c; }
  h1 { font-size: clamp(5rem, 10.6vw, 10.4rem); }
  .tag { right: 4%; top: 22%; bottom: auto; }
  .title { margin-bottom: 0; }
  .deal { max-width: 36rem; grid-template-columns: auto 1fr; align-items: center; column-gap: 1.2rem; }
  .deal .btn, .deal small { grid-column: 1 / -1; }
  .deal .when { display: none; }
}
@media (prefers-reduced-motion: reduce) { html { scroll-behavior: auto; } *, *::before, *::after { animation: none !important; transition: none !important; } }
""".strip()

SCRIPT = r"""
(function () {
  /* Kalėdinė kaina 15 € galioja iki 2026-12-26 23:59 Lietuvos laiku, po to puslapis pats rodo 29 €. */
  var ITEM = "insane_arm_day", END = new Date("@@END@@").getTime(), PROMO = @@PROMO@@, REGULAR = @@REGULAR@@;
  var after = Date.now() > END, VALUE = after ? REGULAR : PROMO;
  if (after) {
    document.documentElement.classList.add("after");
    document.querySelectorAll(".p-now").forEach(function (e) { e.textContent = String(REGULAR); });
  } else {
    var cl = document.querySelectorAll("[data-clock]");
    var tick = function () {
      var ms = Math.max(0, END - Date.now()), d = Math.floor(ms / 864e5), h = Math.floor(ms / 36e5) % 24, m = Math.floor(ms / 6e4) % 60, s = Math.floor(ms / 1e3) % 60;
      cl.forEach(function (c) {
        var v = { d: d, h: h, m: m, s: s };
        c.querySelectorAll("[data-u]").forEach(function (b) { var x = v[b.getAttribute("data-u")]; b.textContent = x < 10 ? "0" + x : String(x); });
      });
      if (ms === 0) location.reload();
    };
    tick(); setInterval(tick, 1000);
  }
  /* LVL perjungimas */
  var tabs = document.querySelectorAll("[data-lvl]");
  tabs.forEach(function (t) {
    t.addEventListener("click", function () {
      var v = t.getAttribute("data-lvl");
      tabs.forEach(function (x) { x.setAttribute("aria-pressed", String(x === t)); });
      document.querySelectorAll("[data-panel]").forEach(function (p) { p.hidden = p.getAttribute("data-panel") !== v; });
    });
  });
  /* Lipni juosta slepiama, kol matosi pirmo ekrano mygtukas */
  var stick = document.querySelector(".stick"), heroBtn = document.querySelector(".deal .btn");
  if (stick && heroBtn && "IntersectionObserver" in window) {
    new IntersectionObserver(function (es) { stick.classList.toggle("off", es[0].isIntersecting); }, { threshold: .4 }).observe(heroBtn);
  }
  /* Sniegas pirmame ekrane ir pabaigoje */
  var still = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  document.querySelectorAll("canvas.snow").forEach(function (cv) {
    if (still || !cv.getContext) return;
    var ctx = cv.getContext("2d"), flakes = [], W = 0, H = 0, on = false, raf = 0, dpr = Math.min(window.devicePixelRatio || 1, 2);
    function size() {
      W = cv.clientWidth; H = cv.clientHeight; cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      var n = Math.min(150, Math.round(W / 9)); flakes = [];
      for (var i = 0; i < n; i++) flakes.push({ x: Math.random() * W, y: Math.random() * H, r: .6 + Math.random() * 2.2, v: .25 + Math.random() * .9, a: Math.random() * 6.28, o: .35 + Math.random() * .55 });
    }
    function draw() {
      ctx.clearRect(0, 0, W, H);
      for (var i = 0; i < flakes.length; i++) {
        var f = flakes[i]; f.y += f.v; f.a += .01; f.x += Math.sin(f.a) * .35;
        if (f.y > H + 4) { f.y = -4; f.x = Math.random() * W; }
        ctx.globalAlpha = f.o; ctx.beginPath(); ctx.arc(f.x, f.y, f.r, 0, 6.2832); ctx.fillStyle = "#fff"; ctx.fill();
      }
      if (on) raf = requestAnimationFrame(draw);
    }
    size(); window.addEventListener("resize", size);
    if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (es) {
        var vis = es[0].isIntersecting;
        if (vis && !on) { on = true; raf = requestAnimationFrame(draw); } else if (!vis) { on = false; cancelAnimationFrame(raf); }
      }).observe(cv);
    } else { on = true; draw(); }
  });
  /* Video iš programėlės: kraunasi tik paspaudus (youtube-nocookie) */
  document.querySelectorAll(".yt").forEach(function (b) {
    b.addEventListener("click", function () {
      if (b.classList.contains("on")) return;
      var f = document.createElement("iframe");
      f.src = "https://www.youtube-nocookie.com/embed/" + b.getAttribute("data-yt") + "?autoplay=1&rel=0&playsinline=1";
      f.title = b.getAttribute("data-title") || "Video";
      f.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen";
      f.allowFullscreen = true;
      b.classList.add("on"); b.appendChild(f);
      try { window.dataLayer.push({ event: "plan_video_play", item: ITEM }); } catch (e) {}
    });
  });
  /* Sekimas: Google ir Meta gauna tik įvykio pavadinimą ir sumą, ir tik po „Sutinku“. */
  function consent() { try { return localStorage.getItem("ic-consent"); } catch (e) { return null; } }
  function view() {
    if (consent() !== "all") return;
    try {
      if (window.gtag) window.gtag("event", "view_item", { currency: "EUR", value: VALUE, items: [{ item_name: ITEM }] });
      if (window.fbq) window.fbq("track", "ViewContent", { content_name: ITEM, value: VALUE, currency: "EUR" });
    } catch (e) {}
  }
  view();
  var yes = document.getElementById("cc-yes");
  if (yes) yes.addEventListener("click", function () { setTimeout(view, 0); });
  document.querySelectorAll("[data-ev]").forEach(function (a) {
    a.addEventListener("click", function () {
      var pos = a.getAttribute("data-pos") || "";
      try { window.dataLayer.push({ event: "plan_buy_click", item: ITEM, position: pos }); } catch (e) {}
      if (consent() !== "all") return;
      try {
        if (window.gtag) window.gtag("event", "begin_checkout", { currency: "EUR", value: VALUE, items: [{ item_name: ITEM }] });
        if (window.fbq) window.fbq("track", "InitiateCheckout", { content_name: ITEM, value: VALUE, currency: "EUR" });
      } catch (e) {}
    });
  });
})();
""".strip()


def clock():
    units = (("d", "d."), ("h", "val."), ("m", "min."), ("s", "sek."))
    return '<div class="clock promo" data-clock aria-label="Iki akcijos pabaigos">' + "".join(
        '<div><b data-u="%s">00</b><span>%s</span></div>' % u for u in units) + "</div>"


def buy(pos, cls="btn-ice", label='<span>Įsigyti už <span class="p-now">@@PROMO@@</span>&nbsp;€</span>'):
    return '<a class="btn %s" href="@@BUY@@" data-ev="buy" data-pos="%s">%s <span class="arr" aria-hidden="true">→</span></a>' % (cls, pos, label)


def build():
    moves = "\n".join(
        '      <li class="move">%s<span class="lv mono">%s</span><span class="n">%02d</span><div><h3>%s</h3><p class="mono">%s</p></div></li>' % (
            pic(img, 720, 960, alt), lv, k + 1, name, spec) for k, (img, name, spec, lv, alt) in enumerate(MOVES))
    panels = ""
    for lv, blocks in LVL.items():
        items = ""
        for bi, (title, note, rows) in enumerate(blocks):
            if lv == "1" and bi < 2:
                li = "".join("<li><span>%s</span><span>%s</span></li>" % r for r in rows)
                items += '<li class="block"><div class="block-h"><div><h3>%s</h3><p>%s</p></div></div><ul>%s</ul></li>' % (title, note, li)
            else:
                li = "".join('<li><span>%s</span><span>%s</span></li>' % (FAKE[k % len(FAKE)], "3 × 12") for k in range(len(rows)))
                items += ('<li class="block locked"><div class="block-h"><div><h3>%s</h3><p>%s</p></div></div>'
                          '<ul aria-hidden="true">%s</ul><p class="lock-note">%sAtsirakins programėlėje po pirkimo</p></li>') % (
                    title, note, li, LOCK_SVG)
        panels += '    <ol class="blocks" data-panel="%s"%s>%s</ol>\n' % (lv, "" if lv == "1" else " hidden", items)
    weeks = ""
    for name, plan in SPLITS:
        cells = "".join('<li class="%s"><span class="d">%s</span><span class="w">%s</span></li>' % (
            "arm" if w == "ARM" else ("off" if w == "–" else ""), d, w) for d, w in zip(DAYS, plan))
        weeks += '<div class="week"><h3>%s</h3><ul class="days">%s</ul></div>' % (name, cells)
    faq = "\n".join('      <details><summary>%s</summary><p>%s</p></details>' % q for q in FAQ)
    vids_open = VIDEOS[:2]
    vids = "\n".join(
        '      <li class="vcard"><button class="yt" type="button" data-yt="%s" data-title="%s" aria-label="Žiūrėti vaizdo instrukciją: %s"><img src="https://i.ytimg.com/vi/%s/hqdefault.jpg" width="480" height="360" alt="" loading="lazy" decoding="async" referrerpolicy="no-referrer"><span class="lv mono">%s</span><span class="play" aria-hidden="true"></span></button><h3>%s</h3><p class="mono">%s</p></li>' % (
            y, n, n, y, lv, n, sp) for y, n, sp, lv in vids_open)
    vids += "\n" + "\n".join(
        '      <li class="vcard vlock" aria-hidden="true"><div class="yt"><img src="https://i.ytimg.com/vi/%s/hqdefault.jpg" width="480" height="360" alt="" loading="lazy" decoding="async" referrerpolicy="no-referrer"><span class="lk">%s</span></div><h3>%s</h3><p class="mono">%s</p></li>' % (
            y, LOCK_SVG, "Programėlėje" if k < 3 else "+24 programėlėje", lv) for k, (y, n, sp, lv) in enumerate(VIDEOS[2:6]))
    wall = "\n".join('      <figure>%s<figcaption><b>%s</b><span class="mono">Klientas</span></figcaption></figure>' % (pic(f, w, h, alt), cap) for f, w, h, cap, alt in CLIENTS)
    gal = "".join(pic(f, w, h, alt) for f, w, h, alt in GALLERY)
    tick = "".join("<span>%s</span>" % t for t in ("6 savaitės", "Max pump", "Heavy curls", "Supersetai", "2 lygiai", "Pilvo presas", "Insane mode"))

    html = _icons().expand(HTML)
    rep = {
        "@@FONTS@@": FONTS, "@@CSS@@": CSS, "@@PANELS@@": panels.rstrip(), "@@SETTYPES@@": "".join('<div class="st"><h3>%s</h3><p>%s</p></div>' % x for x in SET_TYPES), "@@WEEKS@@": weeks, "@@FAQ@@": faq,
        "@@TICK@@": tick, "@@VIDS@@": vids, "@@WALL@@": wall, "@@GAL@@": gal,
        "@@P_2012@@": pic("y2012", 450, 900, "Lukas 2012 metais, 60 kg"), "@@P_PROF@@": pic("pro", 720, 960, "Lukas scenoje su IFBB PRO korta 2026 metais"), "@@CLOCK@@": clock(), "@@MTN_HERO@@": mountains("mtn", ("#EEF3F7", "#C9D6E0", "#93A8BA"), "h"),
        "@@MTN_LAST@@": mountains("mtn", ("#F4F7FA", "#DCE5EC", "#AFC3D3"), "l"), "@@MTN_ABOUT@@": mountains("mtn", ("#AFC3D3", "#5A6F82", "#33465A"), "b"),
        "@@BUY_HERO@@": buy("hero"), "@@BUY_PRICE@@": buy("price"), "@@BUY_LAST@@": buy("last"),
        "@@BUY_STICK@@": '<a class="btn btn-ice" href="@@BUY@@" data-ev="buy" data-pos="stick">Įsigyti</a>',
                "@@CONSENT@@": _b.consent_script(), "@@SCRIPT@@": SCRIPT.replace("@@END@@", END).replace("@@PROMO@@", str(PROMO)).replace("@@REGULAR@@", str(REGULAR)),
    }
    for k, v in rep.items():
        assert k in html, k
        html = html.replace(k, v)
    for k, v in {"@@BUY@@": BUY, "@@SITE@@": SITE, "@@IOS@@": IOS, "@@ANDROID@@": ANDROID, "@@PROMO@@": str(PROMO), "@@REGULAR@@": str(REGULAR)}.items():
        assert k in html, k
        html = html.replace(k, v)
    left = re.findall(r"@@[A-Z0-9_]+@@", html)
    assert not left, left
    _b.write("arm-day/index.html", html)


def _icons():
    spec = importlib.util.spec_from_file_location("icons", os.path.join(os.path.dirname(os.path.abspath(__file__)), "icons.py"))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


HTML = r"""<!doctype html>
<html lang="lt">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>INSANE ARM DAY: 6 savaičių rankų programa | Insane Coaching</title>
<meta name="description" content="Luko Smagurausko 6 savaičių rankų programa: viena treniruotė per savaitę, kurią pridedi prie savo plano. 2 lygiai, vaizdo instrukcija prie kiekvieno pratimo. Kalėdinė kaina @@PROMO@@ € iki gruodžio 26 d.">
<link rel="canonical" href="@@SITE@@">
<meta property="og:url" content="@@SITE@@">
<meta property="og:type" content="product">
<meta property="og:title" content="INSANE ARM DAY: rankų treniruotė su Luku">
<meta property="og:description" content="6 savaičių bicepso ir tricepso programa. 2 lygiai, vaizdo instrukcija prie kiekvieno pratimo.">
<meta property="og:image" content="https://insanecoaching.com/img/arm/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#101922">
<link rel="icon" href="../favicon.svg" type="image/svg+xml">
<link rel="icon" href="../favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="../apple-touch-icon.png">
<link rel="preload" href="../fonts/barlow-condensed-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="../fonts/instrument-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="../img/arm/hero-poster.jpg" as="image" fetchpriority="high">
<script>window.dataLayer = window.dataLayer || [];</script>
<style>
@@FONTS@@
@@CSS@@
</style>
</head>
<body>
<p class="ribbon promo">Kalėdinė kaina: <b>@@PROMO@@ € vietoj @@REGULAR@@ €</b> iki gruodžio 26 d. imtinai</p>
<header class="bar">
  <div class="wrap">
    <a class="brand" href="../#lt" aria-label="Insane Coaching, pagrindinis puslapis"><b>INSANE</b><span>Coaching · Lukas Smagurauskas</span></a>
    <a class="lnk" href="../planai/">Visi planai</a>
  </div>
</header>
<main>
<section class="hero" aria-labelledby="h1">
  <canvas class="snow" aria-hidden="true"></canvas>
  <div class="grain" aria-hidden="true"></div>
  @@MTN_HERO@@
  <div class="wrap hero-grid">
    <div class="title">
      <p class="specs mono"><span>Drop 001 · Winter arc</span><span>Bicepsas × tricepsas</span><span>LVL 1 / LVL 2</span></p>
      <h1 id="h1"><span class="out">Insane</span><span class="sol">Arm day<sup>™</sup></span></h1>
      <p class="tag" aria-hidden="true">insane mode</p>
    </div>
    <figure class="vid">
      <video autoplay muted loop playsinline preload="metadata" poster="../img/arm/hero-poster.jpg" width="720" height="900" aria-label="Lukas daro bicepso lenkimus su trosu"><source src="../img/arm/hero.mp4" type="video/mp4"></video>
      <figcaption class="hud t mono"><span class="rec">Rec</span><span>Cable curl</span></figcaption>
      <div class="hud b mono" aria-hidden="true"><span>Set 3 / 3</span><span>21 reps</span></div>
    </figure>
    <div class="hero-copy">
      {{auth}}
      <p class="sub">6 savaičių bicepso ir tricepso programa. Viena rankų treniruotė per savaitę, kurią pridedi prie savo dabartinio plano.</p>
      <div class="deal">
        <div class="deal-top"><span class="now"><span class="p-now">@@PROMO@@</span> €</span><s class="promo"><span class="vh">vietoj </span>@@REGULAR@@ €</s><span class="when mono promo">Kalėdinė kaina iki gruodžio 26 d. imtinai</span></div>
        @@CLOCK@@
        @@BUY_HERO@@
        <small>Vienkartinis mokėjimas, 14 dienų pinigų grąžinimo garantija. Programa iškart atsiranda programėlėje.</small>
      </div>
    </div>
  </div>
</section>

<section class="sec appx" id="programele" aria-labelledby="appx-h">
  <div class="wrap">
    <h2 id="appx-h">Visa programa tavo telefone</h2>
    <p class="app-id"><img src="../img/app/icon.webp" width="56" height="56" alt=""><span><b>Insane Coaching PRO</b>iPhone ir Android</span></p>
        <p class="appx-sub">Nupirkus INSANE ARM DAY iškart atsiranda programėlėje „Insane Coaching PRO“. Atsidarai, spaudi „Pradėti treniruotę“ ir programėlė veda per kiekvieną pratimą.</p>
    <ul class="appx-why">
      <li><b>Žinai, ką daryti</b>Dienos treniruotė, pratimai, serijos ir kartojimai jau sudėlioti. Salėje nieko nereikia galvoti.</li>
      <li><b>Video prie kiekvieno pratimo</b>Lukas parodo ir paaiškina techniką. Nereikia ieškoti „YouTube“ ar spėlioti.</li>
      <li><b>Matai savo progresą</b>Programėlė įsimena svorius. Kitą kartą matai, kiek kėlei, ir bandai daugiau.</li>
      <li><b>Motyvacija neleidžia sustoti</b>Už treniruotes renki XP, kyli lygiais ir reitinge tarp narių.</li>
    </ul>
    <div class="appx-grid" role="region" aria-label="Programėlės ekranai" tabindex="0">
      <figure><video src="../img/app/demo.mp4" poster="../img/app/demo-poster.jpg" width="480" height="996" autoplay muted loop playsinline preload="metadata" aria-label="Programėlės įrašas: planas, treniruotė, pratimo video ir poilsio laikmatis"></video><figcaption><b>Taip atrodo treniruotė</b>Atsidarai planą, spaudi „Pradėti“, žiūri video, žymi serijas, laikmatis skaičiuoja poilsį.</figcaption></figure>
      <figure><img src="../img/app/planai.webp?v=2" width="620" height="1129" alt="Programėlė: INSANE ARM DAY planas su lygiais" decoding="async"><figcaption><b>Tavo planas</b>LVL 1, LVL 2, lengvesnė savaitė ir bonusai. Spaudi „Pradėti treniruotę“.</figcaption></figure>
      <figure><img src="../img/app/zymejimas.webp" width="620" height="740" alt="Programėlė: žymimi svoriai ir kartojimai" decoding="async"><figcaption><b>Žymi svorius ir kartojimus</b>Kitą kartą matai, kokį svorį naudojai, ir bandai daugiau.</figcaption></figure>
      <figure><img src="../img/app/dashboard.webp?v=2" width="620" height="999" alt="Programėlė: lygis, XP ir dienos aktyvumas" decoding="async"><figcaption><b>Lygiai ir XP</b>Už treniruotes renki XP: Bronze, Silver, Gold ir aukštesni lygiai, reitingas tarp narių.</figcaption></figure>
    </div>
    <p class="appx-note">Prieiga visam laikui. Susijungia su Apple Health ir Android Health Connect: treniruotės, sudegintos kalorijos ir žingsniai įsirašo patys.</p>
  </div>
</section>
<div class="ticker" aria-hidden="true"><p>@@TICK@@@@TICK@@</p></div>

<section class="sec" aria-labelledby="kas-h">
  <div class="wrap">
    <h2 id="kas-h">Treniruoji rankas, bet jos neauga?</h2>
    <p class="lead-in">Rankoms lieka kelios serijos treniruotės gale, o svoriai mėnesiais tie patys? Šioje 6 savaičių programoje visas dėmesys skirtas bicepsui ir tricepsui.</p>
    <div class="stats">
      <div><b>1×</b><span>per savaitę prie tavo plano</span></div>
      <div><b>~55</b><span>minutės su pilvo presu pradžioje</span></div>
      <div><b>6</b><span>savaitės: 2 lygiai ir lengvesnė savaitė</span></div>
      <div><b>29</b><span>pratimai su vaizdo instrukcija</span></div>
    </div>
  </div>
</section>

<section class="sec drop" aria-labelledby="drop-h">
  <div class="wrap">
    <div class="drop-head">
      <div>
        <h2 id="drop-h">Pažiūrėk 2 pratimus iš programos</h2>
        <p class="lead-in">Tos pačios vaizdo instrukcijos, kurias matysi programėlėje. Du pratimus gali pažiūrėti dabar, o kitus 27 atrakinsi iškart po pirkimo.</p>
      </div>
      <p class="mono">2 iš 29 · kiti programėlėje</p>
    </div>
    <ul class="vgrid">
@@VIDS@@
    </ul>
    <p class="vnote">Programėlėje prie kiekvieno pratimo yra vaizdo instrukcija, serijos, kartojimai, poilsis ir pastabos.</p>
  </div>
</section>

<section class="gal-sec" aria-label="Lukas sporto salėje">
  <div class="gal">@@GAL@@</div>
</section>

<section class="sec" aria-labelledby="plan-h">
  <div class="wrap">
    <p class="example-tag">Pavyzdys iš programos</p>
    <h2 id="plan-h">Kaip atrodo treniruotė</h2>
    <p class="lead-in">Čia matai LVL&nbsp;1 pradžią: pilvo presą apšilimui ir sunkius pratimus. Supersetus, dilbius ir visą LVL&nbsp;2 su „21“ finišu atrakinsi programėlėje iškart po pirkimo.</p>
    <div class="settypes">@@SETTYPES@@</div>
    <div class="plan-tabs" role="group" aria-label="Lygis">
      <button type="button" data-lvl="1" aria-pressed="true">LVL 1<small>1–3 sav.</small></button>
      <button type="button" data-lvl="2" aria-pressed="false">LVL 2<small>4–5 sav.</small></button>
    </div>
@@PANELS@@
  </div>
</section>

<section class="sec split" aria-labelledby="split-h">
  <div class="wrap">
    <h2 id="split-h">Kaip įtraukti į savaitės planą</h2>
    <p class="lead-in">Trys dažniausi planai ir vieta rankų dienai.</p>
    <div class="weeks">@@WEEKS@@</div>
    <p class="rule">Taisyklė paprasta: rankų dienos nedaryk dieną prieš krūtinės ar nugaros treniruotę. Jei rankas jau treniruoji su krūtine ar nugara, tą dieną palik po 1–2 pratimus rankoms.</p>
  </div>
</section>

<section class="sec" aria-labelledby="kelias-h">
  <div class="wrap">
    <h2 id="kelias-h">Iš 60 kg į IFBB PRO</h2>
    <div class="road">
      <figure class="yr">@@P_2012@@<span class="big" aria-hidden="true">2012</span><p class="mono">60 kg. Pradžia.</p></figure>
      <figure class="yr">@@P_PROF@@<span class="big" aria-hidden="true">2026</span><p class="mono">IFBB PRO korta, Marakešas.</p></figure>
      <div>
        <p class="quote">Viską pasiekiau nuosekliu darbu.</p>
        <ul class="timeline">
          <li><b>2012</b><span>Pradėjau sportuoti, svėriau 60 kg.</span></li>
          <li><b>Vankuveris, Kanada</b><span>Dveji metai sporto klube: vadovo asistentas ir treneris.</span></li>
          <li><b>11+ metų treneriu</b><span>3 000+ klientų transformacijų: 1:1 koučingas ir Insane Challenge.</span></li>
          <li><b>2026 m. lapkritis</b><span>Laimėjau Marakešo Pro Qualifier ir gavau IFBB PRO kortą.</span></li>
        </ul>
        <p class="lead-in">Šią rankų treniruotę sudariau iš to, ką pats darau ir ką duodu savo klientams.</p>
      </div>
    </div>
  </div>
</section>

<section class="sec about" aria-labelledby="res-h">
  @@MTN_ABOUT@@
  <div class="wrap" style="position:relative;z-index:1">
    <p class="giant" aria-hidden="true">Real <b>results</b></p>
    <h2 id="res-h" style="color:#fff;margin-top:1.6rem">Klientų pokyčiai</h2>
    <div class="res-stats"><div><b>3 000+</b><span>transformacijų</span></div><div><b>11+ m.</b><span>treneriu</span></div><div><b>IFBB PRO</b><span>nuo 2026 m.</span></div></div>
    <div class="wall">
@@WALL@@
    </div>
    <p class="disclaim">Tai mano 1:1 koučingo ir Insane Challenge klientų rezultatai, ne vien šios rankų programos. Kiekvieno rezultatas priklauso nuo pradžios taško, mitybos ir darbo.</p>
  </div>
</section>

<section class="sec" id="kaina" aria-labelledby="kaina-h">
  <div class="wrap">
    <h2 id="kaina-h">Ką gauni</h2>
    <div class="offer-grid">
      <ul class="incl">
        <li>{{ic:calendar}}<b>6 savaičių programa</b><span>LVL 1, LVL 2 ir lengvesnė 6-a savaitė</span></li>
        <li>{{ic:play}}<b>Vaizdo instrukcija prie kiekvieno pratimo</b><span>Luko technika, dažnos klaidos, kuo pakeisti aparatą</span></li>
        <li>{{ic:dumbbell}}<b>Supersetai, dropsetai ir „21“</b><span>Daugiau darbo per trumpesnį laiką</span></li>
        <li>{{ic:chart}}<b>Aiški progresija</b><span>Kada didinti svorį ir kartojimus</span></li>
        <li>{{ic:bolt}}<b>2 bonusai</b><span>INSANE ABS (12 min.) ir 10 min. pump finišas</span></li>
        <li>{{ic:gift}}<b>Dovana: „3 valgymų sistema“</b><span>PDF su tiksliais gramais ir 10 receptų</span></li>
        <li>{{ic:gift}}<b>Dovana: „6–12–25 metodas“</b><span>PDF, 4 savaičių planas</span></li>
        <li>{{ic:phone}}<b>Viskas programėlėje</b><span>Žymi svorius ir matai savo progresą</span></li>
      </ul>
      <div class="price">
        <div class="gifts"><figure><img src="../img/arm/bonus-3valgymai.jpg" width="600" height="751" alt="PDF gido „3 valgymų sistema“ viršelis" loading="lazy" decoding="async"><figcaption>3 valgymų sistema<span>PDF · dovana</span></figcaption></figure><figure><img src="../img/arm/bonus-61225.jpg" width="600" height="751" alt="PDF gido „6–12–25 metodas“ viršelis" loading="lazy" decoding="async"><figcaption>6–12–25 metodas<span>PDF · dovana</span></figcaption></figure></div>
        <p class="mono promo">Kalėdinė kaina iki gruodžio 26 d. imtinai</p>
        <div class="row"><span class="now"><span class="p-now">@@PROMO@@</span> €</span><s class="promo"><span class="vh">vietoj </span>@@REGULAR@@ €</s></div>
        <p class="per promo">Tai mažiau nei 3&nbsp;€ už treniruotę: 6 savaitės, 2 lygiai ir 2 bonusai.</p>
        @@CLOCK@@
        @@BUY_PRICE@@
        <small><b>Programa atsiras programėlėje iškart po apmokėjimo.</b> Vienkartinis mokėjimas kortele, prieiga visam laikui. Prieš apmokant susikursi paskyrą, ja prisijungsi programėlėje.</small>
        <div class="stores"><a href="@@IOS@@" target="_blank" rel="noopener">App Store</a><a href="@@ANDROID@@" target="_blank" rel="noopener">Google Play</a></div>
        <p class="guar"><b>14 dienų garantija.</b> Jei programa netiks, per 14 dienų parašyk ir grąžinsiu pinigus.</p>
        <p class="guar">Dovana kam nors? <a href="../dovanos/#arm">Dovanų kuponas</a> arba <a href="../dovanos/#stack">INSANE STACK</a> su papildais.</p>
      </div>
    </div>
  </div>
</section>

<section class="sec split" aria-labelledby="duk-h">
  <div class="wrap">
    <h2 id="duk-h">Dažni klausimai</h2>
    <div class="faq">
@@FAQ@@
    </div>
  </div>
</section>

<section class="last" aria-labelledby="last-h">
  <canvas class="snow" aria-hidden="true"></canvas>
  @@MTN_LAST@@
  <div class="wrap">
    <p class="mono">Insane mode · on</p>
    <h2 id="last-h">Rankos neauga savaime</h2>
    <p>Viena treniruotė per savaitę, 6 savaitės, du lygiai ir pilvo presas. Pradėk šią savaitę.</p>
    @@BUY_LAST@@
  </div>
</section>
</main>
<footer class="foot">
  <div class="wrap">
    <p><b>Insane Coaching, UAB</b><br>Įmonės kodas 305858689<br>Vilnius, Lietuva</p>
    <p class="links"><a href="../planai/">Visi planai</a><a href="../pradzia/">Jau nusipirkai? Pradėk čia</a><a href="../privatumas/#lt">Privatumas</a><button type="button" id="cc-again">Slapukai</button></p>
  </div>
</footer>
<div class="stick off" aria-hidden="false"><span><b><span class="p-now">@@PROMO@@</span> €<s class="promo">@@REGULAR@@ €</s></b></span>@@BUY_STICK@@</div>
<div class="cc" id="cc" role="region" aria-label="Slapukai" hidden>
  <div class="cc-in">
    <p><b>Slapukai.</b> Analitikos ir reklamos slapukus (Google, Meta) įjungiu tik tau sutikus. <a href="../privatumas/#lt">Privatumas</a></p>
    <div class="cc-btns"><button type="button" class="btn btn-ghost" id="cc-no">Tik būtini</button><button type="button" class="btn btn-night" id="cc-yes">Sutinku</button></div>
  </div>
</div>
<script>

@@CONSENT@@
@@SCRIPT@@
</script>
</body>
</html>
"""

if __name__ == "__main__":
    build()
