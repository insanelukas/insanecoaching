#!/usr/bin/env python3
"""Surenka du puslapius: sedmenys/index.html (Paulinos sėdmenų programa) ir planai/index.html (visi planai).

Paleidimas iš repozitorijos šaknies:  python3 tools/build.py
Puslapių HTML ranka neredaguok: pakeisk tekstą ar duomenis čia ir paleisk iš naujo.

Ką dažniausiai reikės keisti:
- /planai/ puslapį (programas, narystės kainas TIERS, akcijų terminus PROMOS): tools/build_planai.py;
- akcijos pabaigą ir kainas: konstantos END, PROMO, REGULAR skripte TRACK ir tekstai šablone.
Slapukų sutikimo skriptas imamas iš dovana/index.html, kad visuose puslapiuose būtų tas pats.
"""
import os, re, importlib.util

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP = "https://www.insanecoaching.app"
BUY = APP + "/workout-plans/a346293e-ef63-425a-ac56-b0a642819772?utm_source=insanecoaching.com&amp;utm_medium=landing&amp;utm_campaign=sedmenys"
PPL = APP + "/workout-plans/c1358a05-73d2-4a2a-938d-0b9000c14aaa?utm_source=insanecoaching.com&amp;utm_medium=planai&amp;utm_campaign=ppl"
SITE = "https://insanecoaching.com/sedmenys/"
IOS = "https://apps.apple.com/app/id6756788962"
ANDROID = "https://play.google.com/store/apps/details?id=com.insanepersona.coachpro"


def consent_script():
    src = open(os.path.join(ROOT, "dovana", "index.html"), encoding="utf-8").read()
    tail = src[src.rfind("<script>") + 8: src.rfind("</script>")]
    c = tail[: tail.find("(function () {\n  /* Mygtukų")].strip()
    assert c.startswith("(function () {") and "G-WPXGFQC5H6" in c
    return c


# Nuotraukos, kurių turinys keitėsi tuo pačiu failo vardu: versija nuorodoje, kad naršyklė nerodytų senos.
IMG_V = {"k-selfie": "3", "g-back": "3", "g-flex": "3", "g-duo": "3"}


def pic(name, w, h, alt, lazy=True):
    extra = ' loading="lazy" decoding="async"' if lazy else ' decoding="async"'
    v = ("?v=" + IMG_V[name]) if name in IMG_V else ""
    return ('<picture><source type="image/webp" srcset="../img/sedmenys/%s.webp%s">'
            '<img src="../img/sedmenys/%s.jpg%s" width="%d" height="%d" alt="%s"%s></picture>') % (name, v, name, v, w, h, alt, extra)


MAIN_SRCSET = "../img/sedmenys/k-selfie-600.webp?v=3 600w, ../img/sedmenys/k-selfie.webp?v=3 1000w"
MAIN_SIZES = "(min-width: 64rem) 16rem, 40vw"


def pic_main(alt, sizes, lazy=True):
    """Pagrindinė Paulinos programos nuotrauka: 600 px telefonui, 1000 px didesniam ekranui."""
    extra = ' loading="lazy" decoding="async"' if lazy else ' decoding="async"'
    return ('<picture><source type="image/webp" srcset="%s" sizes="%s">'
            '<img src="../img/sedmenys/k-selfie.jpg?v=3" width="1000" height="1500" alt="%s"%s></picture>') % (MAIN_SRCSET, sizes, alt, extra)


def img(name, w, h, alt, lazy=True):
    return '<img src="../img/%s" width="%d" height="%d" alt="%s"%s>' % (name, w, h, alt, ' loading="lazy" decoding="async"' if lazy else ' decoding="async"')


def uri(svg):
    return 'url("data:image/svg+xml,' + svg.replace('"', "'").replace("#", "%23").replace("<", "%3C").replace(">", "%3E") + '")'


CHECK = uri("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'><path d='M6.5 12.5l3.5 3.5 7.5-8' fill='none' stroke='#fff' stroke-width='2.6' stroke-linecap='round' stroke-linejoin='round'/></svg>")
PLAY = uri("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'><path d='M9.5 7v10l8.5-5z' fill='#2B1B3D'/></svg>")

# ---------- bendra: šriftai ir stiliai ----------
FONTS = r"""@font-face { font-family: "Instrument Serif"; font-style: normal; font-display: swap; font-weight: 400; src: url("../fonts/instrument-serif-latin-ext-400-normal.woff2") format("woff2"); unicode-range: U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF; }
@font-face { font-family: "Instrument Serif"; font-style: normal; font-display: swap; font-weight: 400; src: url("../fonts/instrument-serif-latin-400-normal.woff2") format("woff2"); unicode-range: U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD; }
@font-face { font-family: "Instrument Serif"; font-style: italic; font-display: swap; font-weight: 400; src: url("../fonts/instrument-serif-latin-ext-400-italic.woff2") format("woff2"); unicode-range: U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF; }
@font-face { font-family: "Instrument Serif"; font-style: italic; font-display: swap; font-weight: 400; src: url("../fonts/instrument-serif-latin-400-italic.woff2") format("woff2"); unicode-range: U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD; }
@font-face { font-family: "Instrument Sans"; font-style: normal; font-weight: 400 700; font-display: swap; src: url(../fonts/instrument-sans-latin-ext-wght-normal.woff2) format("woff2"); unicode-range: U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF; }
@font-face { font-family: "Instrument Sans"; font-style: normal; font-weight: 400 700; font-display: swap; src: url(../fonts/instrument-sans-latin-wght-normal.woff2) format("woff2"); unicode-range: U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD; }"""
CSS = r""":root { --lilac: #D9C9F6; --mist: #F4EEFC; --paper: #FFFBFE; --pink: #F9C9DE; --blush: #FDEBF3; --hot: #D1356F; --hot-d: #B3215A; --violet: #6D45C4; --ink: #2B1B3D; --mute: #65557A; --line: #E3D7F5;
  --gut-l: max(20px, env(safe-area-inset-left, 0px)); --gut-r: max(20px, env(safe-area-inset-right, 0px));
  --serif: "Instrument Serif", "Playfair Display", Georgia, "Times New Roman", serif; --sans: "Instrument Sans", "Helvetica Neue", Helvetica, Arial, sans-serif;
  --shadow: 0 18px 40px rgba(43, 27, 61, .16); }
* { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; scroll-behavior: smooth; }
[hidden] { display: none !important; }
body { margin: 0; background: var(--paper); color: var(--ink); font: 400 1.0625rem/1.6 var(--sans); padding-bottom: 4.9rem; }
img { max-width: 100%; height: auto; display: block; }
picture { display: block; }
h1, h2, h3, p, figure, ul, ol, dl, dd { margin: 0; }
a { color: inherit; text-underline-offset: 3px; }
a:focus-visible, button:focus-visible, summary:focus-visible { outline: 2px solid var(--ink); outline-offset: 3px; border-radius: 6px; }
.vh { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
.wrap { width: 100%; max-width: 70rem; margin-inline: auto; padding-left: var(--gut-l); padding-right: var(--gut-r); }
h1, h2 { font-family: var(--serif); font-weight: 400; letter-spacing: -.012em; text-wrap: balance; }
h1 { font-size: clamp(2.6rem, 11.6vw, 5.4rem); line-height: .96; }
h2 { font-size: clamp(2.05rem, 8vw, 3.4rem); line-height: 1.02; max-width: 15em; }
h1 i, h2 i { font-style: italic; }
.up { text-transform: uppercase; font-size: .84em; letter-spacing: .012em; }
h3 { font: 600 1.1rem/1.3 var(--sans); }
.kicker { font: 600 .76rem/1.35 var(--sans); letter-spacing: .15em; text-transform: uppercase; }
.sub { margin-top: .95rem; max-width: 36rem; color: var(--mute); }
.sec { padding-block: clamp(3rem, 8vw, 5.5rem); scroll-margin-top: 1rem; }
.sec.appx { background: #2B1B3D; color: #E8EEF3; }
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
.appx-grid img { display: block; width: 100%; height: auto; border-radius: 1.5rem; box-shadow: 0 0 0 5px #3D2A55, 0 20px 50px rgba(0, 0, 0, .5); }
.appx-grid figcaption { margin-top: .9rem; font-size: .88rem; line-height: 1.4; color: #C3CEDA; }
.appx-grid figcaption b { display: block; color: #fff; font-size: 1rem; margin-bottom: .2rem; }
.appx-note { margin: 1.6rem 0 0; font-size: .92rem; color: #C3CEDA; max-width: 40rem; }
@media (max-width: 52rem) { .appx-grid { grid-template-columns: none; grid-auto-flow: column; grid-auto-columns: min(60%, 15rem); gap: 1rem; overflow-x: auto; scroll-snap-type: x mandatory; padding: 6px 6px 1rem; margin-inline: -6px; } }

.cream { background: var(--mist); }
.ribbon { background: var(--ink); color: #EFE6FB; text-align: center; font-size: .84rem; font-weight: 500; line-height: 1.3; padding: calc(.55rem + env(safe-area-inset-top, 0px)) var(--gut-r) .55rem var(--gut-l); }
.ribbon b { color: var(--pink); font-weight: 600; }
.bar { background: var(--lilac); }
.bar .wrap { display: flex; align-items: center; gap: 1rem; min-height: 3.6rem; }
.brand { display: grid; line-height: 1.1; text-decoration: none; margin-right: auto; }
.brand b { font: 700 clamp(.82rem, 3.5vw, .95rem)/1.1 var(--sans); letter-spacing: .14em; white-space: nowrap; }
.brand span { font-size: .76rem; color: #4A3A5E; }
.bar-link { font: 600 .72rem/1 var(--sans); letter-spacing: .12em; text-transform: uppercase; text-decoration: none; white-space: nowrap; padding: .7rem 1rem; border-radius: 99px; border: 1.5px solid var(--ink); }
@media (max-width: 21.9rem) { .bar .wrap { gap: .6rem; } .bar-link { padding: .65rem .7rem; font-size: .66rem; letter-spacing: .06em; } .brand b { letter-spacing: .1em; } }
.btn { display: inline-flex; align-items: center; justify-content: center; min-height: 3.5rem; padding: .8rem 1.9rem; font: 600 .86rem/1.25 var(--sans); letter-spacing: .12em; text-transform: uppercase; border-radius: 99px; border: 1.5px solid transparent; cursor: pointer; text-decoration: none; text-align: center; transition: background-color .15s ease; }
.btn-main, .btn-hot { background: var(--hot); color: #fff; }
.btn-main:hover, .btn-hot:hover { background: var(--hot-d); }
.btn-ghost { background: transparent; color: var(--ink); border-color: var(--ink); }
.hero { background: var(--lilac); padding-bottom: clamp(2.6rem, 7vw, 4.75rem); overflow: hidden; }
.hero-grid { display: grid; gap: 2.3rem; }
.trip { position: relative; display: grid; grid-template-columns: 1fr 1.22fr 1fr; gap: .5rem; align-items: center; margin: 1.5rem calc(var(--gut-r) * -1 + 10px) 0 calc(var(--gut-l) * -1 + 10px); }
.card { border-radius: 20px; overflow: hidden; background: var(--mist); box-shadow: var(--shadow); animation: rise .7s cubic-bezier(.2, .8, .3, 1) var(--t, 0s) backwards; }
.card img { width: 100%; aspect-ratio: 2 / 3; object-fit: cover; }
.c1 { transform: translateY(1.1rem); --t: .05s; }
.c2 { --t: .15s; }
.c3 { transform: translateY(-1rem); --t: .25s; }
@keyframes rise { from { opacity: 0; transform: translateY(2rem); } }
.badge { position: absolute; z-index: 3; right: 2.5%; bottom: -2.3rem; width: 6.5rem; aspect-ratio: 1; border-radius: 50%; background: var(--hot); color: #fff; display: grid; place-content: center; justify-items: center; text-align: center; box-shadow: 0 10px 24px rgba(209, 53, 111, .38); transform: rotate(8deg); animation: pop .5s cubic-bezier(.3, 1.5, .5, 1) .55s backwards; }
@keyframes pop { from { opacity: 0; transform: rotate(25deg) scale(.5); } }
.badge span { display: block; }
.badge .lbl { font: 600 .56rem/1.2 var(--sans); letter-spacing: .1em; text-transform: uppercase; }
.badge .now { font: 400 2.25rem/1 var(--serif); margin-top: .1rem; }
.badge .was { font: 500 .9rem/1.1 var(--sans); text-decoration: line-through; opacity: .9; }
.hero-copy { display: grid; gap: 1rem; justify-items: start; min-width: 0; }
.lead { font-size: clamp(1.05rem, 2.6vw, 1.2rem); line-height: 1.5; max-width: 31rem; }
.buy { display: grid; gap: .8rem; justify-items: start; width: 100%; margin-top: .2rem; }
.buy .btn { width: 100%; max-width: 24rem; }
.buy small { font-size: .88rem; line-height: 1.5; color: #4A3A5E; max-width: 26rem; }
.left:empty { display: none; }
.ticker { background: var(--ink); color: #EFE6FB; overflow: hidden; padding: .8rem 0; }
.ticker p { display: flex; width: max-content; white-space: nowrap; font: italic 400 1.3rem/1 var(--serif); animation: slide 40s linear infinite; }
.ticker span { padding-right: 1.6rem; }
.ticker span::after { content: "✦"; font-style: normal; font-size: .7em; margin-left: 1.6rem; color: var(--pink); vertical-align: .12em; }
@keyframes slide { to { transform: translateX(-50%); } }
.proof { list-style: none; padding: 0; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 1.4rem 1.1rem; color: var(--mute); font-size: .9rem; line-height: 1.4; }
.proof li { border-top: 1px solid var(--ink); padding-top: .85rem; }
.proof .ic { display: block; width: 1.7rem; height: 1.7rem; color: var(--hot); margin-bottom: .55rem; }
.proof b { display: block; color: var(--ink); font: 400 clamp(1.7rem, 7.4vw, 2.3rem)/1.05 var(--serif); margin-bottom: .25rem; white-space: nowrap; }
@media (min-width: 46rem) { .proof { grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 1.75rem; font-size: .95rem; } }
.proof + h2 { margin-top: clamp(2.75rem, 7vw, 4.5rem); }
.pains { list-style: none; margin: 1.6rem 0 0; padding: 0; max-width: 44rem; border-top: 1px solid var(--line); }
.pains li { padding: .95rem 0 .95rem 2.4rem; border-bottom: 1px solid var(--line); font-size: 1.08rem; line-height: 1.45; position: relative; }
.pains li::before { content: ""; position: absolute; left: 0; top: 1.72rem; width: 1.5rem; height: 1.5px; background: var(--hot); }
.turn { margin-top: 1.9rem; max-width: 38rem; font: italic 400 clamp(1.45rem, 4.6vw, 1.85rem)/1.22 var(--serif); }
.board { display: grid; gap: 1rem; margin-top: 2.1rem; max-width: 52rem; }
@media (min-width: 44rem) { .board { grid-template-columns: 1fr 1fr; gap: 1.25rem; } }
.lvl { background: #fff; border: 1px solid var(--line); border-radius: 24px; padding: 1.2rem 1.1rem 1.35rem; }
.lvl-name { font: 400 2rem/1 var(--serif); display: flex; align-items: baseline; flex-wrap: wrap; gap: .3rem .7rem; }
.lvl-name span { font: 500 .88rem/1.2 var(--sans); color: var(--mute); }
.grid16 { margin-top: 1rem; display: grid; grid-template-columns: auto repeat(4, 1fr); gap: .55rem .3rem; align-items: center; }
.grid16 .wk { font-size: .74rem; font-weight: 500; color: var(--mute); text-align: center; }
.grid16 .rl { font-size: .84rem; font-weight: 600; padding-right: .4rem; }
.cell { width: 100%; max-width: 3.3rem; aspect-ratio: 1; border-radius: 50%; justify-self: center; display: grid; place-items: center; font: 400 1.4rem/1 var(--serif); }
.lvl1 .cell { background: var(--lilac); }
.lvl2 .cell { background: var(--hot); color: #fff; }
.peachline { margin-top: 1.3rem; font: italic 400 1.35rem/1.25 var(--serif); }
.days { margin-top: 2.4rem; display: grid; gap: 1.5rem; }
@media (min-width: 48rem) { .days { grid-template-columns: repeat(3, 1fr); gap: 2rem; } }
.days > div { border-top: 1px solid var(--ink); padding-top: .9rem; }
.days p { color: var(--mute); margin-top: .35rem; }
.coach { margin-top: 2.1rem; display: grid; gap: 1.5rem; align-items: start; }
@media (min-width: 56rem) { .coach { grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 2.5rem; } }
.yt { position: relative; display: block; width: 100%; padding: 0; border: 0; background: #000; cursor: pointer; border-radius: 22px; overflow: hidden; aspect-ratio: 16 / 9; box-shadow: var(--shadow); }
.yt picture { height: 100%; }
.yt img { width: 100%; height: 100%; object-fit: cover; opacity: .9; }
.yt::after { content: ""; position: absolute; left: 50%; top: 50%; width: 4.2rem; height: 4.2rem; margin: -2.1rem 0 0 -2.1rem; border-radius: 50%; background: #fff @@PLAY@@ center / 58% no-repeat; box-shadow: 0 8px 22px rgba(0, 0, 0, .3); }
.yt iframe { position: absolute; inset: 0; width: 100%; height: 100%; border: 0; }
.yt.on::after { display: none; }
.cap { margin-top: .7rem; font-size: .86rem; color: var(--mute); }
.note { background: #fff; border: 1px solid var(--line); border-radius: 24px; padding: 1.3rem 1.25rem 1.4rem; }
.note h3 { font: 400 1.75rem/1.1 var(--serif); }
.note dl { margin: 1rem 0 0; display: grid; gap: .85rem; }
.note dt { font: 600 .72rem/1.3 var(--sans); letter-spacing: .1em; text-transform: uppercase; color: var(--violet); }
.note dd { margin: .2rem 0 0; font-size: .97rem; line-height: 1.5; }
.vids-h { margin-top: 3rem; font: 400 1.75rem/1.1 var(--serif); }
.vids { list-style: none; margin: 1.2rem 0 0; padding: 0; display: grid; grid-template-columns: repeat(2, 1fr); gap: 1rem .7rem; }
@media (min-width: 40rem) { .vids { grid-template-columns: repeat(3, 1fr); } }
@media (min-width: 64rem) { .vids { grid-template-columns: repeat(5, 1fr); } }
.vids img { width: 100%; aspect-ratio: 16 / 9; object-fit: cover; border-radius: 14px; background: var(--line); }
.vids span { display: block; margin-top: .45rem; font-size: .9rem; font-weight: 500; line-height: 1.3; }
.plan { margin-top: 2.1rem; display: grid; gap: 1rem; max-width: 56rem; }
@media (min-width: 48rem) { .plan { grid-template-columns: 1fr 1fr; gap: 1.25rem; } }
.day { background: #fff; border: 1px solid var(--line); border-radius: 24px; padding: 1.25rem 1.25rem .6rem; }
.day h3 { font: 400 1.75rem/1.1 var(--serif); }
.day ol { list-style: none; margin: .9rem 0 0; padding: 0; }
.day li { display: flex; justify-content: space-between; gap: 1rem; padding: .62rem 0; border-top: 1px solid var(--line); font-size: .98rem; }
.day li span:last-child { color: var(--violet); font-weight: 600; white-space: nowrap; font-variant-numeric: tabular-nums; }
.yt-s { border-radius: 14px; box-shadow: none; }
.yt-s::after { width: 2.6rem; height: 2.6rem; margin: -1.3rem 0 0 -1.3rem; }
.vids .yt-s img { border-radius: 0; }
.vlock .lkimg { position: relative; border-radius: 14px; overflow: hidden; }
.vlock .lkimg img { filter: brightness(.72) saturate(.85); }
.vlock .lkimg b { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%); width: 2.6rem; height: 2.6rem; border-radius: 50%; background: rgba(255, 255, 255, .92); display: grid; place-items: center; }
.vlock span { color: var(--mute); }
.vlock .lkimg::after { content: "Programėlėje"; position: absolute; left: .45rem; top: .45rem; background: rgba(255, 255, 255, .92); color: #2A1F3D; font-size: .66rem; font-weight: 700; border-radius: 999px; padding: .25rem .55rem; }
.day li.lk { filter: blur(5px); user-select: none; }
.day li.lock-note { display: flex; justify-content: flex-start; align-items: center; gap: .5rem; font-weight: 600; color: var(--violet); }
.lvl2-note { margin-top: 1.5rem; max-width: 44rem; color: var(--mute); }
.band { background: var(--lilac); }
.offer { margin-top: 2rem; display: grid; gap: 1.5rem; align-items: start; }
@media (min-width: 56rem) { .offer { grid-template-columns: minmax(0, 1.15fr) minmax(0, .85fr); gap: 2.5rem; } }
.incl { list-style: none; padding: .4rem 1.25rem; background: #fff; border-radius: 26px; }
.incl li { padding: 1rem 0 1rem 2.3rem; border-bottom: 1px solid var(--line); position: relative; display: grid; gap: .15rem; align-content: start; }
.incl li:last-child { border-bottom: 0; }
.incl li::before { content: ""; position: absolute; left: 0; top: 1.15rem; width: 1.4rem; height: 1.4rem; border-radius: 50%; background: var(--ink) @@CHECK@@ center / 64% no-repeat; }
.incl b { font-weight: 600; font-size: 1.06rem; line-height: 1.35; }
.incl span { color: var(--mute); font-size: .95rem; }
.incl.ico li { padding: .95rem 0; grid-template-columns: 2.7rem minmax(0, 1fr); column-gap: .95rem; row-gap: .1rem; align-items: center; }
.incl.ico li::before { content: none; }
.incl.ico .ic { grid-row: span 2; box-sizing: border-box; width: 2.7rem; height: 2.7rem; padding: .62rem; border-radius: 50%; background: var(--blush); color: var(--hot); }
.incl.ico b { align-self: end; }
.incl.ico span { grid-column: 2; align-self: start; font-size: .92rem; line-height: 1.35; }
.tag { display: inline-block; font: 600 .64rem/1 var(--sans); font-style: normal; letter-spacing: .1em; text-transform: uppercase; background: var(--pink); color: var(--ink); padding: .34rem .6rem; border-radius: 99px; margin-right: .55rem; vertical-align: 2px; }
.pricebox { background: var(--pink); border-radius: 28px; padding: 1.6rem 1.4rem 1.7rem; display: grid; gap: .8rem; }
@media (min-width: 56rem) { .pricebox { position: sticky; top: 1rem; } }
.pricebox .label { font: 600 .76rem/1.4 var(--sans); letter-spacing: .12em; text-transform: uppercase; display: flex; flex-wrap: wrap; gap: .5rem .7rem; align-items: center; }
.left { background: var(--ink); color: #fff; border-radius: 99px; padding: .32rem .7rem; font: 600 .68rem/1 var(--sans); letter-spacing: .08em; white-space: nowrap; }
.price { font: 400 5.4rem/.9 var(--serif); display: flex; align-items: baseline; flex-wrap: wrap; gap: .2rem 1.1rem; }
.price s { font: 500 1.6rem/1 var(--sans); color: #6B3A55; text-decoration-thickness: 2px; text-decoration-color: var(--hot); }
.save { font-weight: 600; }
.pricebox .btn { width: 100%; margin-top: .4rem; }
.pricebox small { font-size: .88rem; line-height: 1.5; color: #4A2A40; }
.pricebox small a { color: inherit; font-weight: 700; }
.market { margin-top: 1.9rem; font-size: .97rem; max-width: 40rem; }
.strip { list-style: none; margin: 1.9rem calc(var(--gut-r) * -1) 0 calc(var(--gut-l) * -1); padding: 0 var(--gut-r) .5rem var(--gut-l); display: grid; grid-auto-flow: column; grid-auto-columns: min(58vw, 14.5rem); gap: .7rem; overflow-x: auto; scroll-snap-type: x mandatory; scrollbar-width: none; }
.strip::-webkit-scrollbar { display: none; }
.strip li { scroll-snap-align: center; border-radius: 20px; overflow: hidden; background: var(--mist); }
.strip li:nth-child(even) { transform: translateY(1.2rem); }
.strip img { width: 100%; aspect-ratio: 3 / 4; object-fit: cover; }
.strip { padding-bottom: 1.7rem; }
@media (min-width: 64rem) { .strip { grid-auto-flow: row; grid-template-columns: repeat(5, 1fr); gap: 1rem; overflow: visible; margin-inline: 0; padding-inline: 0; } }
.blush { background: var(--blush); }
.about { margin-top: 2.2rem; display: grid; gap: 2.2rem; align-items: center; }
@media (min-width: 56rem) { .about { grid-template-columns: minmax(0, 1.05fr) minmax(0, .95fr); gap: 3.5rem; } }
.pair { display: grid; grid-template-columns: 1.1fr 1fr; gap: .7rem; align-items: start; }
.ph { border-radius: 22px; overflow: hidden; background: var(--mist); box-shadow: var(--shadow); }
.ph img { width: 100%; aspect-ratio: 3 / 4; object-fit: cover; }
.p-b { margin-top: 2.2rem; }
.bios { display: grid; gap: 1.6rem; }
.bios > div { border-top: 1px solid var(--ink); padding-top: .9rem; }
.bios h3 { font: 400 1.8rem/1.1 var(--serif); }
.bios p { color: var(--mute); margin-top: .4rem; max-width: 34rem; }
.bios .dm { color: var(--ink); margin-top: .7rem; }
.bios a, .faq p a { color: var(--ink); font-weight: 600; text-decoration: underline; text-decoration-color: var(--hot); text-decoration-thickness: 2px; text-underline-offset: .18em; }
.bios a:hover, .faq p a:hover { color: var(--hot-d); }
.steps { list-style: none; counter-reset: s; margin: 2.2rem 0 0; padding: 0; display: grid; gap: 1.8rem; }
@media (min-width: 48rem) { .steps { grid-template-columns: repeat(3, 1fr); gap: 2rem; } }
.steps li { counter-increment: s; display: grid; gap: .4rem; align-content: start; justify-items: start; border-top: 1px solid var(--ink); padding-top: .8rem; }
.steps li::before { content: counter(s); font: italic 400 2.6rem/1 var(--serif); color: var(--hot); }
.steps p { color: var(--mute); }
.stores { display: flex; flex-wrap: wrap; gap: .5rem; margin-top: .4rem; }
.stores a { font: 600 .7rem/1 var(--sans); letter-spacing: .1em; text-transform: uppercase; text-decoration: none; padding: .7rem 1rem; border-radius: 99px; border: 1.5px solid var(--ink); color: var(--ink); }
.faq { margin-top: 1.9rem; max-width: 46rem; border-top: 1px solid var(--ink); }
.faq details { border-bottom: 1px solid var(--line); }
.faq summary { cursor: pointer; padding: 1.1rem 2.4rem 1.1rem 0; font-weight: 600; font-size: 1.05rem; line-height: 1.35; list-style: none; position: relative; }
.faq summary::-webkit-details-marker { display: none; }
.faq summary::after { content: "+"; position: absolute; right: .1rem; top: .8rem; font: 300 1.7rem/1 var(--sans); color: var(--hot); }
.faq details[open] summary::after { content: "–"; }
.faq p { padding: 0 0 1.2rem; max-width: 40rem; color: var(--mute); }
.last { background: var(--ink); color: #E6DAF6; }
.last .wrap { display: grid; gap: 1.2rem; justify-items: start; }
.last h2 { color: #fff; }
.last p { max-width: 36rem; }
.minis { display: grid; grid-template-columns: repeat(8, 1.05rem); gap: .4rem; }
.minis i { aspect-ratio: 1; border-radius: 50%; background: var(--lilac); }
.minis i:nth-child(n+9) { background: var(--hot); }
.last .more { margin-top: .5rem; font-size: .95rem; color: #CDBDE6; }
.last a:not(.btn) { color: #fff; }
.last a:focus-visible { outline-color: #fff; }
.foot { background: #1F1230; color: #CDBDE6; padding-block: 1.75rem calc(1.75rem + env(safe-area-inset-bottom, 0px)); font-size: .85rem; line-height: 1.5; }
.foot .wrap { display: grid; gap: .7rem; }
.foot b { color: #fff; font-weight: 600; }
.foot .links { display: flex; flex-wrap: wrap; gap: .4rem 1.25rem; }
.foot .links a, .foot .links button { background: none; border: 0; padding: 0; font: inherit; color: inherit; text-decoration: underline; text-underline-offset: 3px; cursor: pointer; }
.foot a:focus-visible, .foot button:focus-visible { outline-color: #fff; }
body.cc-on .foot { padding-bottom: 12rem; }
.stick { position: fixed; left: 0; right: 0; bottom: 0; z-index: 4; display: flex; align-items: center; justify-content: space-between; gap: .8rem; background: #fff; border-top: 1px solid var(--line); box-shadow: 0 -8px 24px rgba(43, 27, 61, .1); padding: .6rem max(16px, env(safe-area-inset-right, 0px)) calc(.6rem + env(safe-area-inset-bottom, 0px)) max(16px, env(safe-area-inset-left, 0px)); transition: transform .25s ease; }
.stick.off { transform: translateY(115%); }
.stick > span { font-size: .8rem; color: var(--mute); line-height: 1.25; }
.stick b { display: block; color: var(--ink); font: 400 1.8rem/1 var(--serif); }
.stick b s { font: 500 .9rem/1 var(--sans); color: var(--mute); margin-left: .45rem; text-decoration-color: var(--hot); }
.stick .btn { min-height: 2.9rem; padding: .5rem 1.2rem; font-size: .76rem; }
body.cc-on .stick { display: none; }
.cc { position: fixed; left: 0; right: 0; bottom: 0; z-index: 5; background: #fff; color: var(--ink); border-top: 1px solid var(--line); border-radius: 22px 22px 0 0; box-shadow: 0 -10px 30px rgba(43, 27, 61, .22); padding: 1rem max(16px, env(safe-area-inset-right, 0px)) calc(1rem + env(safe-area-inset-bottom, 0px)) max(16px, env(safe-area-inset-left, 0px)); }
.cc-in { max-width: 36rem; margin-inline: auto; display: grid; gap: .7rem; }
.cc p { font-size: .875rem; line-height: 1.45; color: var(--mute); }
.cc p b { color: var(--ink); font-weight: 600; }
.cc-btns { display: grid; grid-template-columns: 1fr 1fr; gap: .5rem; }
.cc .btn { min-height: 2.75rem; padding: .5rem 1rem; font-size: .74rem; }
@media (min-width: 36rem) and (max-width: 55.99rem) { .trip { max-width: 33rem; margin-left: 0; margin-right: auto; gap: .8rem; } .badge { width: 8rem; right: -1.2rem; } .badge .lbl { font-size: .64rem; } .badge .now { font-size: 2.8rem; } .badge .was { font-size: 1.05rem; } }
.regular { display: none; }
.after .promo { display: none !important; }
.after .regular { display: inline; }
@media (min-width: 56rem) {
  body { padding-bottom: 0; }
  .stick { display: none; }
  .hero-grid { grid-template-columns: minmax(0, .88fr) minmax(0, 1.12fr); gap: 3.5rem; align-items: center; padding-top: 1.5rem; padding-bottom: 1.5rem; }
  .trip { order: 2; margin: 0; gap: .9rem; }
  .card { border-radius: 26px; }
  .c1 { transform: translateY(2.2rem); }
  .c3 { transform: translateY(-2rem); }
  .badge { width: 9rem; right: -1.6rem; bottom: -3rem; }
  .badge .lbl { font-size: .7rem; }
  .badge .now { font-size: 3.2rem; }
  .badge .was { font-size: 1.15rem; }
  .hero-copy { gap: 1.25rem; }
}
@media (prefers-reduced-motion: reduce) { html { scroll-behavior: auto; } *, *::before, *::after { animation: none !important; transition: none !important; } }"""

# ---------- /sedmenys/ ----------
VIDS = [('BE--wBCccJo', 'Dubens kėlimas (hip thrust)'),
 ('2P5t_bWBuTE', 'Pritūpimai „Smith“ aparate'),
 ('FbbnnSdOWf4', 'Rumuniška trauka (RDL)'),
 ('YoBKzaocIqI', 'Bulgariški pritūpimai'),
 ('tEVNNfVQ-ZQ', 'Įtūpstai atgal'),
 ('pvs0Sze2lxU', 'Užlipimai ant dėžės'),
 ('CdPgAENxDEM', 'Užlipimai „Smith“ aparate'),
 ('fUpzLUyobps', 'Kojų spaudimas sėdmenims (leg press)'),
 ('T7DE3jkxkM0', 'Dubens kėlimas viena koja'),
 ('pHrEbw4m-KI', 'Kojų lenkimai sėdint'),
 ('VinYpnumNW4', 'Kojų lenkimai pasilenkus'),
 ('o5fpALBhpqg', 'Kojų lenkimai gulint'),
 ('jqOJmu2ROJk', 'Sėdmenų išvedimai'),
 ('nxQm3vT4RAY', 'Spyriai su trosu atgal'),
 ('ch58oacNtpM', 'Spyris į šoną')]
DAY1 = [('Spyris į šoną, aktyvacija', '2 × 15'),
 ('Pritūpimai „Smith“ aparate', '4 × 10–12'),
 ('Bulgariški pritūpimai', '3 × 10'),
 ('Įtūpstai atgal', '3 × 10–12'),
 ('Užlipimai ant dėžės', '3 × 10'),
 ('Kojų lenkimai sėdint', '3 × 12–15'),
 ('Sėdmenų išvedimai', '3 × 15–20')]
DAY2 = [('Spyriai su trosu, aktyvacija', '2 × 15'),
 ('Dubens kėlimas (hip thrust)', '4 × 10–12'),
 ('Rumuniška trauka (RDL)', '4 × 10–12'),
 ('Užlipimai „Smith“ aparate', '3 × 10'),
 ('Kojų spaudimas sėdmenims (leg press)', '3 × 12–15'),
 ('Kojų lenkimai gulint', '3 × 12'),
 ('Sėdmenų išvedimai', '3 × 20')]
TICK_SEDMENYS = ('8 savaitės', '16 treniruočių', 'Vaizdo instrukcija prie kiekvieno pratimo', '3 bonusai', 'Viskas tavo telefone')
TRACK = r"""(function () {
  /* Paspaudimai ir video: Google ir Meta gauna tik įvykio pavadinimą ir tik po „Sutinku“. */
  /* Kalėdinė kaina galioja iki 2026-12-26 23:59 Lietuvos laiku. Po to puslapis pats rodo įprastą kainą. */
  var ITEM = "sedmenu_programa", END = new Date("2026-12-26T23:59:59+02:00").getTime(), PROMO = 45, REGULAR = 95;
  var after = Date.now() > END, VALUE = after ? REGULAR : PROMO;
  if (after) {
    document.documentElement.classList.add("after");
    document.querySelectorAll(".p-now").forEach(function (e) { e.textContent = String(REGULAR); });
  } else {
    var days = Math.floor((END - Date.now()) / 864e5), txt = days >= 1 ? "Liko " + days + " d." : "Paskutinė diena.";
    document.querySelectorAll(".js-left").forEach(function (e) { e.textContent = txt; });
  }
  var stick = document.querySelector(".stick"), heroBtn = document.querySelector(".buy .btn");
  if (stick && heroBtn && "IntersectionObserver" in window) {
    new IntersectionObserver(function (es) { stick.classList.toggle("off", es[0].isIntersecting); }, { threshold: .5 }).observe(heroBtn);
  }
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
  document.querySelectorAll(".yt").forEach(function (b) {
    b.addEventListener("click", function () {
      if (b.classList.contains("on")) return;
      var f = document.createElement("iframe");
      f.src = "https://www.youtube-nocookie.com/embed/" + b.getAttribute("data-yt") + "?autoplay=1&rel=0&playsinline=1";
      f.title = b.getAttribute("data-title") || "Vaizdo įrašas";
      f.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen";
      f.allowFullscreen = true;
      b.classList.add("on"); b.appendChild(f);
      try { window.dataLayer.push({ event: "plan_video_play", item: ITEM }); } catch (e) {}
    });
  });
})();"""
SEDMENYS_HTML = r"""<!doctype html>
<html lang="lt">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">

<title>Paulinos sėdmenų programa: 8 savaitės | Insane Coaching</title>
<meta name="description" content="8 savaičių sėdmenų programa sporto salei: dvi treniruotės per savaitę, vaizdo instrukcija prie kiekvieno pratimo ir trys bonusai. Paulina parodo, Lukas paaiškina.">
<link rel="canonical" href="@@SITE@@">
<meta property="og:url" content="@@SITE@@">
<meta property="og:type" content="website">
<meta property="og:title" content="Paulinos sėdmenų programa: 8 savaitės, 16 treniruočių">
<meta property="og:description" content="Dvi treniruotės per savaitę sporto salėje. Paulina rodo, Lukas paaiškina kiekvieną pratimą. Viskas programėlėje.">
<meta property="og:image" content="https://insanecoaching.com/img/sedmenys/og-v4.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#D9C9F6">
<link rel="icon" href="../favicon.svg" type="image/svg+xml">
<link rel="icon" href="../favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="../apple-touch-icon.png">
<link rel="preload" href="../fonts/instrument-serif-latin-400-italic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="../fonts/instrument-serif-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="../fonts/instrument-serif-latin-ext-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="../fonts/instrument-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" as="image" type="image/webp" imagesrcset="@@MAIN_SRCSET@@" imagesizes="@@MAIN_SIZES@@" fetchpriority="high">
<script>window.dataLayer = window.dataLayer || [];</script>
<style>
@@FONTS@@
@@CSS@@
</style>
</head>
<body>
<p class="ribbon promo">Kalėdinė kaina: <b>45&nbsp;€</b> vietoj <s>95&nbsp;€</s> iki gruodžio 26&nbsp;d. imtinai</p>
<header class="bar">
  <div class="wrap">
    <a class="brand" href="../#lt" aria-label="Insane Coaching, pagrindinis puslapis"><b>INSANE COACHING</b><span>Lukas Smagurauskas</span></a>
    <a class="bar-link" href="#kaina">Įsigyti programą</a>
  </div>
</header>

<main>
<section class="hero">
  <div class="wrap hero-grid">
    <div class="trip">
      <figure class="card c1">@@C1@@</figure>
      <figure class="card c2">@@C2@@</figure>
      <figure class="card c3">@@C3@@</figure>
      <p class="badge promo"><span class="lbl">Kalėdų kaina</span><span class="now">45&nbsp;€</span><span class="was"><span class="vh">vietoj </span>95&nbsp;€</span></p>
    </div>
    <div class="hero-copy">
      <p class="kicker">8 savaičių programa sporto salei</p>
      <h1><i>Paulinos</i> <span class="up">sėdmenų</span> <i>programa</i></h1>
      <p class="lead">Dvi treniruotės per savaitę ir vaizdo instrukcija prie kiekvieno pratimo: Paulina parodo, jos treneris IFBB PRO Lukas Smagurauskas paaiškina.</p>
      <div class="buy">
        <a class="btn btn-main" href="@@BUY@@" data-ev="buy" data-pos="hero"><span>Įsigyti programą už <span class="p-now">45</span>&nbsp;€</span></a>
        <small><span class="promo">Kalėdinė kaina iki gruodžio 26&nbsp;d. imtinai, vėliau 95&nbsp;€. <span class="js-left"></span> </span>Vienkartinis mokėjimas, 14 dienų pinigų grąžinimo garantija.</small>
      </div>
    </div>
  </div>
</section>

<section class="sec appx" id="programele" aria-labelledby="appx-h">
  <div class="wrap">
    <h2 id="appx-h"><i>Visa programa</i> <span class="up">tavo telefone</span></h2>
    <p class="app-id"><img src="../img/app/icon.webp" width="56" height="56" alt=""><span><b>Insane Coaching PRO</b>iPhone ir Android</span></p>
        <p class="appx-sub">Nupirkus programa iškart atsiranda programėlėje „Insane Coaching PRO“. Atsidarai, spaudi „Pradėti treniruotę“ ir programėlė veda per kiekvieną pratimą.</p>
    <ul class="appx-why">
      <li><b>Žinai, ką daryti</b>Dienos treniruotė, pratimai, serijos ir kartojimai jau sudėlioti. Salėje nieko nereikia galvoti.</li>
      <li><b>Video prie kiekvieno pratimo</b>Paulina parodo kiekvieną pratimą, Lukas paaiškina techniką. Nereikia spėlioti, ar darai teisingai.</li>
      <li><b>Matai savo progresą</b>Programėlė įsimena svorius. Kitą kartą matai, kiek kėlei, ir bandai daugiau.</li>
      <li><b>Motyvacija neleidžia sustoti</b>Už treniruotes renki XP, kyli lygiais ir reitinge tarp narių.</li>
    </ul>
    <div class="appx-grid" role="region" aria-label="Programėlės ekranai" tabindex="0">
      <figure><img src="../img/app/pasiekimai.webp" width="620" height="805" alt="Programėlė: pasiekimai ir greiti veiksmai" decoding="async"><figcaption><b>Pasiekimai</b>Ženkliukai už pirmą treniruotę, savaitės ir mėnesio serijas.</figcaption></figure>
      <figure><img src="../img/app/video.webp" width="620" height="1129" alt="Programėlė: pratimas su vaizdo instrukcija" decoding="async"><figcaption><b>Vaizdo instrukcija prie kiekvieno pratimo</b>Atsidarai pratimą ir matai, kaip jį atlikti.</figcaption></figure>
      <figure><img src="../img/app/serijos.webp" width="620" height="1129" alt="Programėlė: žymimi svoriai ir kartojimai" decoding="async"><figcaption><b>Žymi svorius ir kartojimus</b>Kitą kartą matai, kokį svorį naudojai, ir bandai daugiau.</figcaption></figure>
      <figure><img src="../img/app/dashboard.webp?v=2" width="620" height="999" alt="Programėlė: lygis, XP ir dienos aktyvumas" decoding="async"><figcaption><b>Lygiai ir XP</b>Už treniruotes renki XP: Bronze, Silver, Gold ir aukštesni lygiai, reitingas tarp narių.</figcaption></figure>
    </div>
    <p class="appx-note">Prieiga visam laikui. Susijungia su Apple Health ir Android Health Connect: treniruotės, sudegintos kalorijos ir žingsniai įsirašo patys.</p>
  </div>
</section>
<div class="ticker" aria-hidden="true"><p>@@TICK@@@@TICK@@</p></div>

<section class="sec cream" aria-labelledby="kodel-h">
  <div class="wrap">
    <ul class="proof">
      <li>{{ic:medal}}<b>IFBB PRO</b>Lukas Smagurauskas, Paulinos treneris</li>
      <li>{{ic:clock}}<b>11+ metų</b>trenerio patirties</li>
      <li>{{ic:people}}<b>3&nbsp;000+</b>transformacijų</li>
      <li>{{ic:phone}}<b>120+</b>iššūkio dalyvių šiemet gavo Luko sėdmenų planus šioje programėlėje</li>
    </ul>
    <h2 id="kodel-h"><i>Jei sportuoji,</i> <span class="up">bet sėdmenys</span> <i>nesikeičia</i></h2>
    <ul class="pains">
      <li>Darai pritūpimus ir įtūpstus, bet auga šlaunys, o ne sėdmenys.</li>
      <li>Salėje nežinai, kokį svorį imti ir kiek serijų daryti.</li>
      <li>Pratimus renkiesi iš „Instagram“, kas savaitę vis kitus.</li>
      <li>Po treniruotės jauti nugarą ar kelius, bet ne sėdmenis.</li>
      <li>Penkioms treniruotėms per savaitę neturi laiko.</li>
    </ul>
    <p class="turn">Dažniausiai trūksta ne pastangų, o sistemos: tinkamų pratimų, aiškios progresijos ir technikos, kuri apkrauna sėdmenis.</p>
  </div>
</section>

<section class="sec" aria-labelledby="sistema-h">
  <div class="wrap">
    <h2 id="sistema-h"><span class="up">16 treniruočių.</span> <i>8 savaitės.</i> <span class="up">Du lygiai.</span></h2>
    <p class="sub">Kiekvieną savaitę darai dvi treniruotes: vieną kojų ir vieną sėdmenų. Keturias savaites LVL&nbsp;1, tada keturias LVL&nbsp;2. Programėlėje matysi 4 treniruotes, kiekvieną kartoji 4 savaites: iš viso 16 treniruočių.</p>
    <div class="board" role="img" aria-label="16 treniruočių per 8 savaites. 1–4 savaitę LVL 1, 5–8 savaitę LVL 2. Kiekvieną savaitę viena kojų ir viena sėdmenų treniruotė.">
      <div class="lvl lvl1"><p class="lvl-name">LVL 1 <span>pagrindas ir technika</span></p>@@G1@@</div>
      <div class="lvl lvl2"><p class="lvl-name">LVL 2 <span>sunkiau ir intensyviau</span></p>@@G2@@</div>
    </div>
    <p class="peachline">16 treniruočių. Pažymėk kiekvieną.</p>
    <div class="days">
      <div><h3>Kojų diena</h3><p>Pritūpimai, bulgariški pritūpimai, įtūpstai, užlipimai ant dėžės. Sėdmenys dirba ištempti, o tai stiprus signalas jiems augti.</p></div>
      <div><h3>Sėdmenų diena</h3><p>Dubens kėlimas (hip thrust), rumuniška trauka (RDL), kojų spaudimas sėdmenims. Sunkūs svoriai ir stiprus susitraukimas viršuje.</p></div>
      <div><h3>Tarp jų 2–3 dienos</h3><p>Raumenys auga ilsėdamiesi, ne salėje. Todėl treniruotės tik dvi, bet kiekviena turi tikslą.</p></div>
    </div>
  </div>
</section>

<section class="sec cream" aria-labelledby="video-h">
  <div class="wrap">
    <h2 id="video-h"><span class="up">Kiekvienas pratimas,</span> <i>lyg treneris stovėtų šalia</i></h2>
    <p class="sub">Prie kiekvieno pratimo yra vaizdo instrukcija: Paulina parodo judesį, Lukas paaiškina techniką. Čia tikras pavyzdys iš programos.</p>
    <div class="coach">
      <div>
        <button class="yt" type="button" data-yt="BE--wBCccJo" data-title="Dubens kėlimas (hip thrust): Paulina atlieka, Lukas paaiškina" aria-label="Paleisti vaizdo įrašą: dubens kėlimas (hip thrust)">
          <picture><source type="image/webp" srcset="../img/sedmenys/v/BE--wBCccJo.webp"><img src="../img/sedmenys/v/BE--wBCccJo.jpg" width="480" height="270" alt="Paulina atlieka hip thrust, šalia stovi Lukas" loading="lazy" decoding="async"></picture>
        </button>
        <p class="cap">Vienas iš programos vaizdo įrašų. Paspaudus jis įkeliamas iš „YouTube“.</p>
      </div>
      <div class="note">
        <h3>Dubens kėlimas (hip thrust), LVL 1</h3>
        <dl>
          <div><dt>Apšilimo serijos</dt><dd>~50 % darbinio svorio × 10–12, tada ~70 % × 5–6. Į darbines serijas jos neįskaičiuojamos.</dd></div>
          <div><dt>Darbinės serijos: 4 × 10–12</dt><dd>Svorį rinkis taip, kad serijos gale dar galėtum padaryti 2 kartojimus su gera technika.</dd></div>
          <div><dt>Kur turėtum jausti krūvį</dt><dd>Sėdmenyse. Jei labiau jauti užpakalinę šlaunies dalį, statyk pėdas arčiau. Jei priekinę – toliau.</dd></div>
          <div><dt>Dažnos klaidos</dt><dd>Išlenktas juosmuo viršuje; pėdos per toli arba per arti; kilimas iš nugaros, ne iš sėdmenų.</dd></div>
          <div><dt>Jei aparatas užimtas</dt><dd>Dubens kėlimas su štanga prie suolo arba „Smith“ aparate.</dd></div>
          <div><dt>Kada didinti svorį</dt><dd>Kai visose 4 serijose padarai 12 kartojimų su gera technika, kitą kartą pridėk 2,5–5 kg.</dd></div>
        </dl>
      </div>
    </div>
    <h3 class="vids-h">15 kojų ir sėdmenų pratimų su vaizdo instrukcija. Du gali pažiūrėti dabar, kiti atsirakins programėlėje.</h3>
    <ul class="vids">
@@VIDS@@
    </ul>
  </div>
</section>

<section class="sec" aria-labelledby="planas-h">
  <div class="wrap">
    <h2 id="planas-h"><i>Pirmųjų</i> <span class="up">4 savaičių</span> <i>treniruotės</i></h2>
    <p class="sub">Pirmi LVL&nbsp;1 pratimai. Visą programą atrakinsi programėlėje iškart po pirkimo.</p>
    <div class="plan">
      <div class="day">
        <h3>Kojų diena</h3>
        <ol>
@@DAY1@@
        </ol>
      </div>
      <div class="day">
        <h3>Sėdmenų diena</h3>
        <ol>
@@DAY2@@
        </ol>
      </div>
    </div>
    <p class="lvl2-note">LVL&nbsp;2 (5–8 sav.) – sunkesnė versija su dropsetais ir supersetu. Ji irgi laukia programėlėje.</p>
  </div>
</section>

<section class="sec band" id="kaina" aria-labelledby="kaina-h">
  <div class="wrap">
    <h2 id="kaina-h"><span class="up">Viskas,</span> <i>ką gauni</i></h2>
    <div class="offer">
      <ul class="incl ico">
        <li>{{ic:calendar}}<b>8 savaičių sėdmenų programa</b><span>LVL 1 ir LVL 2, iš viso 16 treniruočių</span></li>
        <li>{{ic:play}}<b>Vaizdo instrukcija prie kiekvieno pratimo</b><span>Paulina parodo, Lukas paaiškina techniką</span></li>
        <li>{{ic:check}}<b>Instrukcija prie kiekvieno pratimo</b><span>Serijos, svoris, kur turėtum jausti krūvį, dažnos klaidos</span></li>
        <li>{{ic:steps}}<b>Programos pradžios vadovas</b><span>Savaitės planas, baltymai ir kas po 8 savaičių</span></li>
        <li>{{ic:dumbbell}}<b><i class="tag">Bonusas</i>Viršaus treniruotė</b><span>Nugara ir pečiai, trečia diena, jei nori</span></li>
        <li>{{ic:home}}<b><i class="tag">Bonusas</i>Namų sėdmenų treniruotė</b><span>Su guma, hanteliu arba vandens buteliais</span></li>
        <li>{{ic:fork}}<b><i class="tag">Bonusas</i>PDF „3 valgymų sistema“</b><span>Kaip maitintis: tikslūs gramai ir 10 receptų</span></li>
        <li>{{ic:phone}}<b>Programėlė „Insane Coaching PRO“</b><span>Žymi svorius ir matai progresą, prieiga visam laikui</span></li>
      </ul>
      <div class="pricebox">
        <p class="label"><span class="promo">Kalėdinė kaina iki gruodžio 26&nbsp;d. imtinai</span><b class="left promo js-left"></b><span class="regular">Programos kaina</span></p>
        <p class="price"><span><span class="p-now">45</span>&nbsp;€</span> <s class="promo"><span class="vh">vietoj </span>95&nbsp;€</s></p>
        <p class="save promo">Sutaupai 50&nbsp;€. Tai mažiau nei 3&nbsp;€ už treniruotę.</p>
        <p class="save regular">Tai mažiau nei 6&nbsp;€ už treniruotę.</p>
        <a class="btn btn-hot" href="@@BUY@@" data-ev="buy" data-pos="kaina"><span>Įsigyti už <span class="p-now">45</span>&nbsp;€</span></a>
        <small><b>Programa atsiras programėlėje iškart po apmokėjimo.</b> Vienkartinis mokėjimas kortele, „Apple Pay“ arba „Google Pay“, jokios prenumeratos. Prieiga visam laikui.</small>
        <small><b>14 dienų garantija:</b> jei programa netiks, per 14 dienų parašyk ir grąžinsime pinigus.</small>
        <small>Nori padovanoti? <a href="../dovanos/#sedmenys">Dovanų kuponas</a></small>
      </div>
    </div>
    <p class="market">Palyginimui: Lietuvoje sėdmenų planai PDF formatu kainuoja nuo 45 iki 100&nbsp;€. Čia gauni programėlę, vaizdo instrukcijas su paaiškinimais ir tris bonusus.</p>
  </div>
</section>

<section class="sec cream" aria-labelledby="fit-h">
  <div class="wrap">
    <h2 id="fit-h"><span class="up">Gera forma</span> <i>visus metus,</i> <span class="up">ne tik</span> <i>prieš vasarą</i></h2>
    <p class="sub">Paulina formą išlaiko ištisus metus ir skaniai valgo. Šioje programoje ji rodo kiekvieną sėdmenų ir kojų pratimą.</p>
    <ul class="strip" aria-label="Paulinos nuotraukos">
      <li>@@S1@@</li>
      <li>@@S2@@</li>
      <li>@@S3@@</li>
      <li>@@S4@@</li>
      <li>@@S5@@</li>
    </ul>
  </div>
</section>

<section class="sec blush" aria-labelledby="kas-h">
  <div class="wrap">
    <h2 id="kas-h"><i>Kas sukūrė</i> <span class="up">šią programą</span></h2>
    <p class="sub">Dirbam kaip komanda: Paulina rodo, Lukas prižiūri ir paaiškina.</p>
    <div class="about">
      <div class="pair"><figure class="ph p-a">@@K1@@</figure><figure class="ph p-b">@@K2@@</figure></div>
      <div class="bios">
        <div>
          <h3>Paulina Smagurauskė</h3>
          <p>Visus programos pratimus vaizdo įrašuose atlieka ji. Savo paskyroje @paulina.smag dalijasi, kaip išlaikyti formą ir mėgautis gyvenimu.</p>
          <p class="dm">Nori individualaus mitybos plano? Parašyk Paulinai „Instagram“ žinute: <a href="https://www.instagram.com/paulina.smag/" target="_blank" rel="noopener">@paulina.smag</a>.</p>
        </div>
        <div>
          <h3>Lukas Smagurauskas</h3>
          <p>IFBB PRO atletas, treneris 11+ metų, 3&nbsp;000+ klientų transformacijų. Jis yra Paulinos treneris: sudaro jos treniruotes ir prižiūri progresą. Kiekviename vaizdo įraše paaiškina, kaip atlikti pratimą ir kur turėtum jausti krūvį.</p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="sec cream" aria-labelledby="kaip-h">
  <div class="wrap">
    <h2 id="kaip-h"><i>Kaip tai</i> <span class="up">veikia</span></h2>
    <ol class="steps">
      <li><h3>Paspaudi „Įsigyti programą“</h3><p>Atsidaro programos puslapis. Ten paspaudi „Įsigyti planą“, susikuri paskyrą ir apmoki kortele. Užtrunka porą minučių.</p></li>
      <li><h3>Atsisiunti programėlę</h3><p>„Insane Coaching PRO“ yra nemokama. Prisijungi tuo pačiu el. paštu, kuriuo pirkai.</p><p class="stores"><a href="@@IOS@@" target="_blank" rel="noopener">App Store</a><a href="@@ANDROID@@" target="_blank" rel="noopener">Google Play</a></p></li>
      <li><h3>Atidarai planą ir pradedi</h3><p>Pirmoji treniruotė – „LVL 1 · Kojos“. Viskas, ko reikia, parašyta po kiekvienu pratimu.</p></li>
    </ol>
  </div>
</section>

<section class="sec" aria-labelledby="duk-h">
  <div class="wrap">
    <h2 id="duk-h"><span class="up">Dažni</span> <i>klausimai</i></h2>
    <div class="faq">
      <details><summary>Ar programa tinka pradedančiajai?</summary><p>Taip. LVL 1 prasideda nuo saugių svorių, o prie kiekvieno pratimo yra vaizdo instrukcija ir apšilimo serijos. Jei salėje esi pirmą kartą, pirmas dvi savaites svorius rinkis labai atsargiai.</p></details>
      <details><summary>Kiek trunka viena treniruotė?</summary><p>Apie 60 minučių: 7–8 pratimai su poilsiu tarp serijų.</p></details>
      <details><summary>Ar reikia sporto salės?</summary><p>Taip, programa sudaryta sporto salei su treniruokliais. Dienoms, kai į salę nepateksi, yra bonusinė namų sėdmenų treniruotė: jai užtenka gumos, hantelio arba vandens butelių.</p></details>
      <details><summary>Ką daryti, jei mano salėje nėra kurio nors aparato?</summary><p>Prie kiekvieno pratimo parašyta, kuo jį pakeisti.</p></details>
      <details><summary>Ar galiu derinti su savo dabartinėmis treniruotėmis?</summary><p>Taip. Šios dvi dienos pakeičia tavo kojų treniruotes. Kitomis dienomis gali treniruoti viršų, lankyti pilates ar daryti kardio, tik ne iškart po kojų ar sėdmenų dienos.</p></details>
      <details><summary>Ar reikės laikytis dietos?</summary><p>Ne. Griežtų dietų čia nėra. Dovanų gausi PDF „3 valgymų sistema“ su tiksliais gramais ir 10 receptų. Paulina pati valgo skaniai ir išlaiko formą visus metus.</p></details>
      <details><summary>Ar gausiu mitybos planą?</summary><p>Asmeninio ne. Gausi PDF „3 valgymų sistema“: kaip susidėti dienos valgymus, tikslūs gramai ir 10 receptų. Nori individualaus mitybos plano? Parašyk Paulinai „Instagram“ žinute: <a href="https://www.instagram.com/paulina.smag/" target="_blank" rel="noopener">@paulina.smag</a>. Jei nori ir asmeninio sporto plano su savaitine priežiūra, tam yra 1:1 koučingas su Luku.</p></details>
      <details><summary>Kada pamatysiu rezultatą?</summary><p>Jėga pradeda augti jau pirmomis savaitėmis. Matomam pokyčiui reikia laiko, pakankamai baltymų ir visų 16 treniruočių. Stebuklų per savaitę nežadam.</p></details>
      <details><summary>Kiek laiko galioja prieiga?</summary><p>Visam laikui. Programą gali kartoti, kiek nori.</p></details>
      <details><summary>Kaip atsiskaityti?</summary><p>Kortele, „Apple Pay“ arba „Google Pay“ per „Stripe“. Mokėjimas vienkartinis, jokios prenumeratos.</p></details>
    </div>
  </div>
</section>

<section class="sec last" aria-labelledby="pabaiga-h">
  <div class="wrap">
    <div class="minis" aria-hidden="true">@@MINIS@@</div>
    <h2 id="pabaiga-h"><i>Pirmoji treniruotė</i> <span class="up">gali būti</span> <i>jau šią savaitę</i></h2>
    <p>16 treniruočių per 8 savaites. Pradėk nuo pirmos.<span class="promo"> Kalėdinė kaina galioja iki gruodžio 26&nbsp;d. imtinai.</span></p>
    <a class="btn btn-main" href="@@BUY@@" data-ev="buy" data-pos="pabaiga"><span>Įsigyti programą už <span class="p-now">45</span>&nbsp;€</span></a>
    <p class="more">Nori asmeninio plano ir tiesioginio darbo su Luku? <a href="https://insanecoaching.app/planai/#naryste">1:1 koučingas su Luku</a></p>
  </div>
</section>
</main>

<footer class="foot">
  <div class="wrap">
    <p><b>Insane Coaching, UAB</b><br>Įmonės kodas 305858689<br>Vilnius, Lietuva</p>
    <p class="links"><a href="https://insanecoaching.app/planai/">Visi planai</a><a href="../pradzia/">Jau nusipirkai? Pradėk čia</a><a href="../privatumas/#lt">Privatumas</a><button type="button" id="cc-again">Slapukai</button><a href="https://www.instagram.com/paulina.smag/" target="_blank" rel="noopener">@paulina.smag</a><a href="https://www.instagram.com/insane_lukas/" target="_blank" rel="noopener">@insane_lukas</a></p>
  </div>
</footer>
<div class="stick"><span><b><span><span class="p-now">45</span>&nbsp;€</span><s class="promo"><span class="vh"> vietoj </span>95&nbsp;€</s></b><span class="promo">iki gruodžio 26&nbsp;d.</span><span class="regular">vienkartinis mokėjimas</span></span><a class="btn btn-main" href="@@BUY@@" data-ev="buy" data-pos="juosta">Įsigyti programą</a></div>
<div class="cc" id="cc" role="region" aria-label="Slapukai" hidden>
  <div class="cc-in">
    <p><b>Slapukai.</b> Analitikos ir reklamos slapukus (Google, Meta) įjungiu tik tau sutikus. <a href="../privatumas/#lt">Privatumas</a></p>
    <div class="cc-btns"><button type="button" class="btn btn-ghost" id="cc-no">Tik būtini</button><button type="button" class="btn btn-main" id="cc-yes">Sutinku</button></div>
  </div>
</div>

<script>

@@CONSENT@@
@@TRACK@@
</script>
</body>
</html>
"""

def fill(tpl, rep):
    out = tpl
    for k, val in rep.items():
        assert k in out, k
        out = out.replace(k, val)
    left = re.findall(r"@@[A-Z0-9]+@@", out)
    assert not left, left
    return out


def write(rel, text):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(rel, len(text.encode("utf-8")), "baitų")


LOCK = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="10.5" width="16" height="10" rx="2.5"/><path d="M8 10.5V7.5a4 4 0 0 1 8 0v3"/></svg>'
FAKE = ["Pratimas su vaizdo instrukcija", "Sėdmenų pratimas", "Pratimas programėlėje", "Video ir technikos paaiškinimas"]


def rows(d, show=3):
    vis = "\n".join("          <li><span>%s</span><span>%s</span></li>" % r for r in d[:show])
    hid = "\n".join('          <li class="lk" aria-hidden="true"><span>%s</span><span>3 × 12</span></li>' % FAKE[k % len(FAKE)] for k in range(len(d) - show))
    note = '          <li class="lock-note">%s+%d pratimai atsirakins programėlėje</li>' % (LOCK, len(d) - show)
    return "\n".join(x for x in (vis, hid, note) if x)


def cells(start):
    k = "".join('<span class="cell">%d</span>' % n for n in range(start, start + 8, 2))
    s = "".join('<span class="cell">%d</span>' % n for n in range(start + 1, start + 8, 2))
    w0 = (start - 1) // 2 + 1
    wk = "".join('<span class="wk">%d sav.</span>' % n for n in range(w0, w0 + 4))
    return '<div class="grid16"><span></span>%s<span class="rl">Kojos</span>%s<span class="rl">Sėdmenys</span>%s</div>' % (wk, k, s)


def build_sedmenys(consent):
    css = CSS.strip().replace("@@PLAY@@", PLAY).replace("@@CHECK@@", CHECK)
    vids = "\n".join(
        '      <li><button class="yt yt-s" type="button" data-yt="%s" data-title="%s" aria-label="Paleisti vaizdo įrašą: %s"><picture><source type="image/webp" srcset="../img/sedmenys/v/%s.webp"><img src="../img/sedmenys/v/%s.jpg" width="480" height="270" alt="" loading="lazy" decoding="async"></picture></button><span>%s</span></li>' % (y, n, n, y, y, n)
        for y, n in VIDS[:2])
    vids += "\n" + "\n".join(
        '      <li class="vlock" aria-hidden="true"><div class="lkimg"><picture><source type="image/webp" srcset="../img/sedmenys/v/%s.webp"><img src="../img/sedmenys/v/%s.jpg" width="480" height="270" alt="" loading="lazy" decoding="async"></picture><b>%s</b></div><span>%s</span></li>' % (y, y, LOCK, n)
        for y, n in VIDS[2:])
    rep = {
        "@@SITE@@": SITE, "@@BUY@@": BUY, "@@IOS@@": IOS, "@@ANDROID@@": ANDROID, "@@FONTS@@": FONTS.strip(), "@@CSS@@": css,
        "@@TICK@@": "".join("<span>%s</span>" % t for t in TICK_SEDMENYS),
        "@@C1@@": pic("c-hero", 600, 800, "Paulina sporto salėje, vaizdas iš nugaros", lazy=False),
        "@@C2@@": pic_main("Paulina ir Lukas sporto salėje prie veidrodžio", MAIN_SIZES, lazy=False),
        "@@MAIN_SRCSET@@": MAIN_SRCSET, "@@MAIN_SIZES@@": MAIN_SIZES,
        "@@C3@@": pic("c-face", 600, 800, "Paulina šypsosi sporto salėje", lazy=False),
        "@@G1@@": cells(1), "@@G2@@": cells(9),
        "@@VIDS@@": vids, "@@DAY1@@": rows(DAY1), "@@DAY2@@": rows(DAY2),
        "@@S1@@": pic("c-blue", 600, 800, "Paulina mėlynu sportiniu komplektu balkone"),
        "@@S2@@": pic("g-back", 900, 1200, "Paulina sporto salėje alyvinėmis tamprėmis, vaizdas iš nugaros"),
        "@@S3@@": pic("g-duo", 900, 1200, "Paulina ir Lukas sporto salėje"),
        "@@S4@@": pic("g-flex", 900, 1200, "Paulina sporto salėje prie veidrodžio"),
        "@@S5@@": pic("c-paulina", 600, 800, "Paulina sporto salėje tarp serijų"),
        "@@K1@@": pic("k-bar", 675, 900, "Lukas ir Paulina kabo ant skersinio sporto salėje"),
        "@@K2@@": pic("k-carry", 675, 900, "Lukas neša Pauliną ant peties sporto salėje"),
        "@@MINIS@@": "<i></i>" * 16,
        "@@CONSENT@@": consent, "@@TRACK@@": TRACK.strip(),
    }
    _ispec = importlib.util.spec_from_file_location("icons", os.path.join(os.path.dirname(os.path.abspath(__file__)), "icons.py"))
    _icons = importlib.util.module_from_spec(_ispec); _ispec.loader.exec_module(_icons)
    # nuo 2026-12-27 /sedmenys/ veda į insanecoaching.app/sedmenys (kainos ir akcijos ten)
    write("sedmenys/index.html", PLANAI_REDIRECT.replace("planai/", "sedmenys").replace("INSANE planai", "Paulinos sėdmenų programa").replace("Planai persikėlė", "Puslapis persikėlė"))


PLANAI_REDIRECT = """<!doctype html>
<html lang="lt">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>INSANE planai | Insane Coaching</title>
<link rel="canonical" href="https://insanecoaching.app/planai/">
<meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url=https://insanecoaching.app/planai/">
<script>location.replace("https://insanecoaching.app/planai/" + location.search + location.hash);</script>
</head>
<body>
<p>Planai persikėlė: <a href="https://insanecoaching.app/planai/">insanecoaching.app/planai</a></p>
</body>
</html>
"""


if __name__ == "__main__":
    c = consent_script()
    build_sedmenys(c)
    # /planai/ nuo 2026-12-21 veda į insanecoaching.app/planai/ (tools/build_planai.py nebenaudojamas)
    with open(os.path.join(ROOT, "planai", "index.html"), "w", encoding="utf-8") as fh:
        fh.write(PLANAI_REDIRECT)
    # /dovanos/ ir /dovanos/kuponas/ surenka tools/build_gifts.py
    _spec = importlib.util.spec_from_file_location("gifts_build", os.path.join(ROOT, "tools", "build_gifts.py"))
    _g = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(_g)
    _g.build()
    # /app/ ir /pradzia/ surenka tools/build_start.py
    _spec = importlib.util.spec_from_file_location("start_build", os.path.join(ROOT, "tools", "build_start.py"))
    _st = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(_st)
    _st.build()
    # /aciu/ (padėka po apmokėjimo) surenka tools/build_thanks.py
    _spec = importlib.util.spec_from_file_location("thanks_build", os.path.join(ROOT, "tools", "build_thanks.py"))
    _th = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(_th)
    _th.build()
