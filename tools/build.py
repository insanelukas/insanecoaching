#!/usr/bin/env python3
"""Surenka du puslapius: sedmenys/index.html (Paulinos sėdmenų programa) ir planai/index.html (visi planai).

Paleidimas iš repozitorijos šaknies:  python3 tools/build.py
Puslapių HTML ranka neredaguok: pakeisk tekstą ar duomenis čia ir paleisk iš naujo.

Ką dažniausiai reikės keisti:
- naują paruoštą programą /planai/ puslapyje: įrašas PLANAI_HTML skyriuje <div class="shop">;
- narystės kainas: sąrašas TIERS (mėnesio kaina × mėnesiai privalo sutapti su suma);
- akcijos pabaigą ir kainas: konstantos END, PROMO, REGULAR skripte TRACK ir tekstai šablone.
Slapukų sutikimo skriptas imamas iš dovana/index.html, kad visuose puslapiuose būtų tas pats.
"""
import os, re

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


def pic(name, w, h, alt, lazy=True):
    extra = ' loading="lazy" decoding="async"' if lazy else ' decoding="async"'
    return ('<picture><source type="image/webp" srcset="../img/sedmenys/%s.webp">'
            '<img src="../img/sedmenys/%s.jpg" width="%d" height="%d" alt="%s"%s></picture>') % (name, name, w, h, alt, extra)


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
.proof { list-style: none; padding: 0; display: grid; gap: 1.2rem; color: var(--mute); font-size: .95rem; line-height: 1.45; }
.proof li { border-top: 1px solid var(--ink); padding-top: .8rem; }
.proof b { display: block; color: var(--ink); font: 400 2.3rem/1.05 var(--serif); margin-bottom: .25rem; }
@media (min-width: 36rem) { .proof { grid-template-columns: repeat(3, 1fr); gap: 1.75rem; } }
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
.market { margin-top: 1.9rem; font-size: .97rem; max-width: 40rem; }
.strip { list-style: none; margin: 1.9rem calc(var(--gut-r) * -1) 0 calc(var(--gut-l) * -1); padding: 0 var(--gut-r) .5rem var(--gut-l); display: grid; grid-auto-flow: column; grid-auto-columns: min(58vw, 14.5rem); gap: .7rem; overflow-x: auto; scroll-snap-type: x mandatory; scrollbar-width: none; }
.strip::-webkit-scrollbar { display: none; }
.strip li { scroll-snap-align: center; border-radius: 20px; overflow: hidden; background: var(--mist); }
.strip li:nth-child(even) { transform: translateY(1.2rem); }
.strip img { width: 100%; aspect-ratio: 3 / 4; object-fit: cover; }
.strip { padding-bottom: 1.7rem; }
@media (min-width: 64rem) { .strip { grid-auto-flow: row; grid-template-columns: repeat(6, 1fr); overflow: visible; margin-inline: 0; padding-inline: 0; } }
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
VIDS = [('BE--wBCccJo', 'Hip thrust'),
 ('2P5t_bWBuTE', 'Pritūpimai „Smith“ aparate'),
 ('FbbnnSdOWf4', 'RDL nuslenkimai'),
 ('YoBKzaocIqI', 'Bulgariški pritūpimai'),
 ('tEVNNfVQ-ZQ', 'Įtūpstai atgal'),
 ('pvs0Sze2lxU', 'Užlipimai ant dėžės'),
 ('CdPgAENxDEM', 'Užlipimai „Smith“ aparate'),
 ('fUpzLUyobps', '„Leg press“ sėdmenims'),
 ('T7DE3jkxkM0', 'Hip thrust viena koja'),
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
 ('Hip thrust', '4 × 10–12'),
 ('RDL nuslenkimai', '4 × 10–12'),
 ('Užlipimai „Smith“ aparate', '3 × 10'),
 ('„Leg press“ sėdmenims', '3 × 12–15'),
 ('Kojų lenkimai gulint', '3 × 12'),
 ('Sėdmenų išvedimai', '3 × 20')]
TICK_SEDMENYS = ('8 savaitės', '16 treniruočių', 'Video prie kiekvieno pratimo', '3 bonusai', 'Viskas tavo telefone')
TRACK = r"""(function () {
  /* Paspaudimai ir video: Google ir Meta gauna tik įvykio pavadinimą ir tik po „Sutinku“. */
  /* Kalėdinė kaina galioja iki 2026-12-20 23:59 Lietuvos laiku. Po to puslapis pats rodo įprastą kainą. */
  var ITEM = "sedmenu_programa", END = new Date("2026-12-20T23:59:59+02:00").getTime(), PROMO = 45, REGULAR = 95;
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
      f.title = b.getAttribute("data-title") || "Video";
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
<meta name="description" content="8 savaičių sėdmenų programa sporto salei: dvi treniruotės per savaitę, video prie kiekvieno pratimo ir trys bonusai. Paulina rodo, Lukas paaiškina.">
<link rel="canonical" href="@@SITE@@">
<meta property="og:url" content="@@SITE@@">
<meta property="og:type" content="website">
<meta property="og:title" content="Paulinos sėdmenų programa: 8 savaitės, 16 treniruočių">
<meta property="og:description" content="Dvi treniruotės per savaitę sporto salėje. Paulina rodo, Lukas paaiškina kiekvieną pratimą. Viskas programėlėje.">
<meta property="og:image" content="https://insanecoaching.com/img/sedmenys/og-v3.jpg">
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
<link rel="preload" href="../img/sedmenys/k-selfie.webp" as="image" type="image/webp" fetchpriority="high">
<script>window.dataLayer = window.dataLayer || [];</script>
<style>
@@FONTS@@
@@CSS@@
</style>
</head>
<body>
<p class="ribbon promo">Kalėdinė kaina: <b>45&nbsp;€</b> vietoj <s>95&nbsp;€</s> iki gruodžio 20&nbsp;d.</p>
<header class="bar">
  <div class="wrap">
    <a class="brand" href="../#lt" aria-label="Insane Coaching, pagrindinis puslapis"><b>INSANE COACHING</b><span>Lukas Smagurauskas</span></a>
    <a class="bar-link" href="#kaina">Gauti programą</a>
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
      <p class="lead">Dvi treniruotės per savaitę ir video prie kiekvieno pratimo: Paulina rodo, jos treneris Lukas paaiškina.</p>
      <div class="buy">
        <a class="btn btn-main" href="@@BUY@@" data-ev="buy" data-pos="hero"><span>Gauti programą už <span class="p-now">45</span>&nbsp;€</span></a>
        <small><span class="promo">Kalėdinė kaina iki gruodžio 20&nbsp;d., vėliau 95&nbsp;€. <span class="js-left"></span> </span>Vienkartinis mokėjimas, prieiga visam laikui.</small>
      </div>
    </div>
  </div>
</section>
<div class="ticker" aria-hidden="true"><p>@@TICK@@@@TICK@@</p></div>

<section class="sec cream" aria-labelledby="kodel-h">
  <div class="wrap">
    <ul class="proof">
      <li><b>Beveik 12 metų</b>Lukas dirba treneriu. IFBB Pro atletas.</li>
      <li><b>3&nbsp;000+</b>klientų transformacijų.</li>
      <li><b>120+</b>iššūkio dalyvių šiemet gavo Luko sėdmenų planus šioje programėlėje.</li>
    </ul>
    <h2 id="kodel-h"><i>Jei sportuoji,</i> <span class="up">bet sėdmenys</span> <i>nesikeičia</i></h2>
    <ul class="pains">
      <li>Darai pritūpimus ir įtūpstus, bet auga šlaunys, o ne sėdmenys.</li>
      <li>Salėje nežinai, kokį svorį imti ir kiek serijų daryti.</li>
      <li>Pratimus renkiesi iš „Instagram“, kas savaitę vis kitus.</li>
      <li>Po treniruotės jauti nugarą ar kelius, bet ne sėdmenis.</li>
      <li>Penkioms treniruotėms per savaitę neturi laiko.</li>
    </ul>
    <p class="turn">Tai ne genetika ir ne pastangų trūkumas. Trūksta sistemos: tinkamų pratimų, aiškios progresijos ir technikos, kuri apkrauna sėdmenis, o ne viską aplink.</p>
  </div>
</section>

<section class="sec" aria-labelledby="sistema-h">
  <div class="wrap">
    <h2 id="sistema-h"><span class="up">16 treniruočių.</span> <i>8 savaitės.</i> <span class="up">Du lygiai.</span></h2>
    <p class="sub">Kiekvieną savaitę darai dvi treniruotes: vieną kojų ir vieną sėdmenų. Keturias savaites LVL&nbsp;1, tada keturias LVL&nbsp;2.</p>
    <div class="board" role="img" aria-label="16 treniruočių per 8 savaites. 1–4 savaitę LVL 1, 5–8 savaitę LVL 2. Kiekvieną savaitę viena kojų ir viena sėdmenų treniruotė.">
      <div class="lvl lvl1"><p class="lvl-name">LVL 1 <span>pagrindas ir technika</span></p>@@G1@@</div>
      <div class="lvl lvl2"><p class="lvl-name">LVL 2 <span>sunkiau ir intensyviau</span></p>@@G2@@</div>
    </div>
    <p class="peachline">16 treniruočių. Pažymėk kiekvieną.</p>
    <div class="days">
      <div><h3>Kojų diena</h3><p>Pritūpimai, bulgariški, įtūpstai, užlipimai. Sėdmenys dirba ištempti, o tai vienas stipriausių signalų jiems augti.</p></div>
      <div><h3>Sėdmenų diena</h3><p>Hip thrust, RDL, „leg press“ sėdmenims. Sunkūs svoriai ir stiprus susitraukimas viršuje.</p></div>
      <div><h3>Tarp jų 2–3 dienos</h3><p>Raumenys auga ilsėdamiesi, ne salėje. Todėl treniruotės tik dvi, bet kiekviena turi tikslą.</p></div>
    </div>
  </div>
</section>

<section class="sec cream" aria-labelledby="video-h">
  <div class="wrap">
    <h2 id="video-h"><span class="up">Kiekvienas pratimas,</span> <i>lyg treneris stovėtų šalia</i></h2>
    <p class="sub">Prie kiekvieno pratimo yra video ir instrukcija. Čia tikras pavyzdys iš programos.</p>
    <div class="coach">
      <div>
        <button class="yt" type="button" data-yt="BE--wBCccJo" data-title="Hip thrust: Paulina atlieka, Lukas paaiškina" aria-label="Paleisti video: hip thrust">
          <picture><source type="image/webp" srcset="../img/sedmenys/v/BE--wBCccJo.webp"><img src="../img/sedmenys/v/BE--wBCccJo.jpg" width="480" height="270" alt="Paulina atlieka hip thrust, šalia stovi Lukas" loading="lazy" decoding="async"></picture>
        </button>
        <p class="cap">Vienas iš programos video. Paspaudus jis įkeliamas iš „YouTube“.</p>
      </div>
      <div class="note">
        <h3>Hip thrust, LVL 1</h3>
        <dl>
          <div><dt>Apšilimo serijos</dt><dd>~50 % darbinio svorio × 10–12, tada ~70 % × 5–6. Į darbines serijas jos neįskaičiuojamos.</dd></div>
          <div><dt>Darbinės serijos: 4 × 10–12</dt><dd>Svorį rinkis taip, kad serijos gale dar galėtum padaryti 2 kartojimus su gera technika.</dd></div>
          <div><dt>Kur turi jausti</dt><dd>Sėdmenys. Jauti šlaunies galą – statyk pėdas arčiau. Jauti priekinę šlaunį – statyk toliau.</dd></div>
          <div><dt>Dažnos klaidos</dt><dd>Išlenktas juosmuo viršuje; pėdos per toli arba per arti; kilimas iš nugaros, ne iš sėdmenų.</dd></div>
          <div><dt>Jei aparatas užimtas</dt><dd>Hip thrust su štanga prie suolo arba „Smith“ aparate.</dd></div>
          <div><dt>Progresija</dt><dd>Kas savaitę +2,5–5 kg arba +1 kartojimas kiekvienoje serijoje.</dd></div>
        </dl>
      </div>
    </div>
    <h3 class="vids-h">15 kojų ir sėdmenų pratimų, kiekvienas su video</h3>
    <ul class="vids">
@@VIDS@@
    </ul>
  </div>
</section>

<section class="sec" aria-labelledby="planas-h">
  <div class="wrap">
    <h2 id="planas-h"><i>Ką darysi</i> <span class="up">pirmas keturias</span> <i>savaites</i></h2>
    <p class="sub">Visa LVL&nbsp;1 programa, be paslapčių.</p>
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
    <p class="lvl2-note">LVL&nbsp;2 – tie patys judesiai, tik sunkiau: hip thrust 5 serijos po 6–10 kartojimų, lėtas nusileidimas su pauze apačioje, lašelinės serijos ir superserija.</p>
  </div>
</section>

<section class="sec band" id="kaina" aria-labelledby="kaina-h">
  <div class="wrap">
    <h2 id="kaina-h"><span class="up">Viskas,</span> <i>ką gauni</i></h2>
    <div class="offer">
      <ul class="incl">
        <li><b>8 savaičių sėdmenų programa</b><span>LVL 1 ir LVL 2, iš viso 16 treniruočių.</span></li>
        <li><b>Video prie kiekvieno pratimo</b><span>Paulina atlieka, Lukas paaiškina techniką.</span></li>
        <li><b>Instrukcija prie kiekvieno pratimo</b><span>Apšilimo ir darbinės serijos, svorio parinkimas, kur turi jausti, dažnos klaidos, kuo pakeisti aparatą ir progresija.</span></li>
        <li><b>Starto gidas</b><span>Kaip susidėlioti savaitę, kiek baltymų valgyti ir ką daryti po 8 savaičių.</span></li>
        <li><b><i class="tag">Bonusas</i>Viršaus treniruotė: nugara ir pečiai</b><span>Trečia savaitės diena, jei nori. Su Paulinos ir Luko video.</span></li>
        <li><b><i class="tag">Bonusas</i>Namų ir kelionių treniruotė</b><span>Kai negali nueiti į salę.</span></li>
        <li><b><i class="tag">Bonusas</i>Preso finišeris</b><span>10 minučių, 2–3 kartus per savaitę.</span></li>
        <li><b>Programėlė „Insane Coaching PRO“</b><span>Žymi svorius ir matai progresą. Prieiga visam laikui.</span></li>
      </ul>
      <div class="pricebox">
        <p class="label"><span class="promo">Kalėdinė kaina iki gruodžio 20&nbsp;d.</span><b class="left promo js-left"></b><span class="regular">Programos kaina</span></p>
        <p class="price"><span><span class="p-now">45</span>&nbsp;€</span> <s class="promo"><span class="vh">vietoj </span>95&nbsp;€</s></p>
        <p class="save promo">50&nbsp;€ pigiau nei nuo gruodžio 21&nbsp;d.</p>
        <a class="btn btn-hot" href="@@BUY@@" data-ev="buy" data-pos="kaina"><span>Gauti programą už <span class="p-now">45</span>&nbsp;€</span></a>
        <small>Vienkartinis mokėjimas kortele, jokios prenumeratos. Prieiga visam laikui.</small>
      </div>
    </div>
    <p class="market">Palyginimui: Lietuvoje sėdmenų planai PDF formatu kainuoja nuo 45 iki 100&nbsp;€. Čia gauni programėlę, video su paaiškinimais ir tris bonusus.</p>
  </div>
</section>

<section class="sec cream" aria-labelledby="fit-h">
  <div class="wrap">
    <h2 id="fit-h"><span class="up">Fit</span> <i>visus metus,</i> <span class="up">ne tik</span> <i>prieš vasarą</i></h2>
    <p class="sub">Paulina formą išlaiko ištisus metus ir skaniai valgo. Šioje programoje ji rodo kiekvieną sėdmenų ir kojų pratimą.</p>
    <ul class="strip" aria-label="Paulinos nuotraukos">
      <li>@@S1@@</li>
      <li>@@S2@@</li>
      <li>@@S3@@</li>
      <li>@@S4@@</li>
      <li>@@S5@@</li>
      <li>@@S6@@</li>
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
          <p>Visus programos pratimus video atlieka ji. Savo paskyroje @paulina.smag moko gyvenimo būdo: kaip išlikti fit ir mėgautis gyvenimu.</p>
        </div>
        <div>
          <h3>Lukas Smagurauskas</h3>
          <p>IFBB Pro atletas, treneris beveik 12 metų, 3&nbsp;000+ klientų transformacijų. Jis yra Paulinos treneris: sudaro jos treniruotes ir prižiūri progresą. Kiekviename video paaiškina, kaip atlikti pratimą ir kur jį turi jausti.</p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="sec cream" aria-labelledby="kaip-h">
  <div class="wrap">
    <h2 id="kaip-h"><i>Kaip tai</i> <span class="up">veikia</span></h2>
    <ol class="steps">
      <li><h3>Paspaudi „Gauti programą“</h3><p>Atsidaro programos puslapis. Ten paspaudi „Įsigyti planą“, susikuri paskyrą ir apmoki kortele. Užtrunka porą minučių.</p></li>
      <li><h3>Atsisiunti programėlę</h3><p>„Insane Coaching PRO“ yra nemokama. Prisijungi tuo pačiu el. paštu, kuriuo pirkai.</p><p class="stores"><a href="@@IOS@@" target="_blank" rel="noopener">App Store</a><a href="@@ANDROID@@" target="_blank" rel="noopener">Google Play</a></p></li>
      <li><h3>Atidarai planą ir pradedi</h3><p>Pirmoji treniruotė – „LVL 1 · Kojos“. Viskas, ko reikia, parašyta po kiekvienu pratimu.</p></li>
    </ol>
  </div>
</section>

<section class="sec" aria-labelledby="duk-h">
  <div class="wrap">
    <h2 id="duk-h"><span class="up">Dažni</span> <i>klausimai</i></h2>
    <div class="faq">
      <details><summary>Ar programa tinka pradedančiajai?</summary><p>Taip. LVL 1 prasideda nuo saugių svorių, o prie kiekvieno pratimo yra video ir apšilimo serijos. Jei salėje esi pirmą kartą, pirmas dvi savaites svorius rinkis labai atsargiai.</p></details>
      <details><summary>Kiek trunka viena treniruotė?</summary><p>Apie 60 minučių: 7–8 pratimai su poilsiu tarp serijų.</p></details>
      <details><summary>Ar reikia sporto salės?</summary><p>Taip, programa sudaryta sporto salei su treniruokliais. Namų treniruotė yra bonusas dienoms, kai nueiti į salę negali.</p></details>
      <details><summary>Ką daryti, jei mano salėje nėra kurio nors aparato?</summary><p>Prie kiekvieno pratimo parašyta, kuo jį pakeisti.</p></details>
      <details><summary>Ar galiu derinti su savo dabartinėmis treniruotėmis?</summary><p>Taip. Šios dvi dienos pakeičia tavo kojų treniruotes. Kitomis dienomis gali treniruoti viršų, lankyti pilates ar daryti kardio, tik ne iškart po kojų ar sėdmenų dienos.</p></details>
      <details><summary>Ar reikės laikytis dietos?</summary><p>Ne. Griežtų dietų čia nėra. Gausi paprastas gaires, kiek baltymų valgyti ir iš ko. Paulina pati valgo skaniai ir išlieka fit visus metus.</p></details>
      <details><summary>Ar gausiu mitybos planą?</summary><p>Ne. Gausi aiškias gaires: kiek baltymų valgyti ir iš ko. Mitybos planas ir asmeninė priežiūra yra 1:1 koučingo dalis.</p></details>
      <details><summary>Kada pamatysiu rezultatą?</summary><p>Jėga pradeda augti jau pirmomis savaitėmis. Matomam pokyčiui reikia laiko, pakankamai baltymų ir visų 16 treniruočių. Stebuklų per savaitę nežadam.</p></details>
      <details><summary>Kiek laiko galioja prieiga?</summary><p>Visam laikui. Programą gali kartoti, kiek nori.</p></details>
      <details><summary>Kaip atsiskaityti?</summary><p>Kortele per „Stripe“. Mokėjimas vienkartinis, jokios prenumeratos.</p></details>
    </div>
  </div>
</section>

<section class="sec last" aria-labelledby="pabaiga-h">
  <div class="wrap">
    <div class="minis" aria-hidden="true">@@MINIS@@</div>
    <h2 id="pabaiga-h"><i>Pirmoji treniruotė</i> <span class="up">gali būti</span> <i>jau šią savaitę</i></h2>
    <p>16 treniruočių per 8 savaites. Pradėk nuo pirmos.<span class="promo"> Kalėdinė kaina galioja iki gruodžio 20&nbsp;d.</span></p>
    <a class="btn btn-main" href="@@BUY@@" data-ev="buy" data-pos="pabaiga"><span>Gauti programą už <span class="p-now">45</span>&nbsp;€</span></a>
    <p class="more">Nori asmeninio plano ir tiesioginio darbo su Luku? <a href="../planai/#naryste">Narystė su Luku</a></p>
  </div>
</section>
</main>

<footer class="foot">
  <div class="wrap">
    <p><b>Insane Coaching, UAB</b><br>Įmonės kodas 305858689<br>Vilnius, Lietuva</p>
    <p class="links"><a href="../planai/">Visi planai</a><a href="../privatumas/#lt">Privatumas</a><button type="button" id="cc-again">Slapukai</button><a href="https://www.instagram.com/paulina.smag/" target="_blank" rel="noopener">@paulina.smag</a><a href="https://www.instagram.com/insane_lukas/" target="_blank" rel="noopener">@insane_lukas</a></p>
  </div>
</footer>
<div class="stick"><span><b><span><span class="p-now">45</span>&nbsp;€</span><s class="promo"><span class="vh"> vietoj </span>95&nbsp;€</s></b><span class="promo">iki gruodžio 20&nbsp;d.</span><span class="regular">vienkartinis mokėjimas</span></span><a class="btn btn-main" href="@@BUY@@" data-ev="buy" data-pos="juosta">Gauti programą</a></div>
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

# ---------- /planai/ ----------
# (pavadinimas, kaina per mėnesį, tekstas po pavadinimu, plano id programėlėje, ar rekomenduojamas, visa suma)
TIERS = [('9 mėnesiai', '160', '1&nbsp;440&nbsp;€ už 9 mėnesius', '9-m-n-naryst', False, 1440),
 ('6 mėnesiai', '190', '1&nbsp;140&nbsp;€ už 6 mėnesius', '6-men', False, 1140),
 ('3 mėnesiai', '250', '750&nbsp;€ už 3 mėnesius', 'pro', True, 750),
 ('1 mėnuo', '300', '300&nbsp;€ už mėnesį', 'lite', False, 300)]
FEATS = ['Individualus sporto planas',
 'Video paaiškinimai kiekvienam pratimui',
 'Mitybos planas su kalorijomis ir makroelementais',
 'Rekomendacijos prieš ir po treniruotės',
 "Savaitiniai progreso check-in'ai",
 'Grįžtamasis ryšys ir rekomendacijos',
 'Nuolatinis bendravimas su Luku',
 'Kas mėnesį atnaujinamas planas']
TICK_PLANAI = ('Beveik 12 metų patirties', '3 000+ klientų transformacijų', 'IFBB Pro treneris', 'Video prie kiekvieno pratimo', 'Viskas programėlėje')
PLANAI_CSS = r""".c1 img { object-position: 50% 0; }
.buy.two { grid-template-columns: 1fr; }
@media (min-width: 30rem) { .buy.two { display: flex; flex-wrap: wrap; gap: .7rem; } .buy.two .btn { width: auto; max-width: none; white-space: nowrap; padding-inline: 1.6rem; } }
@media (min-width: 56rem) { .hero-grid { grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); } }
.shop { margin-top: 2.2rem; display: grid; gap: 1.25rem; }
@media (min-width: 52rem) { .shop { grid-template-columns: repeat(3, 1fr); } }
.prod { background: #fff; border: 1px solid var(--line); border-radius: 26px; overflow: hidden; display: grid; grid-template-rows: auto 1fr; }
.prod-img { display: block; }
.prod-img img { width: 100%; aspect-ratio: 4 / 3; object-fit: cover; object-position: 50% var(--y, 22%); }
.prod-body { padding: 1.2rem 1.25rem 1.45rem; display: grid; gap: .65rem; align-content: start; justify-items: start; }
.prod h3 { font: 400 1.8rem/1.06 var(--serif); }
.prod p { color: var(--mute); font-size: .97rem; }
.prod .pr { font: 400 2.5rem/1 var(--serif); color: var(--ink); display: flex; flex-wrap: wrap; align-items: baseline; gap: .2rem .7rem; }
.pr s { font: 500 1.05rem/1 var(--sans); color: var(--mute); text-decoration-color: var(--hot); }
.pr small { font: 500 .8rem/1.35 var(--sans); color: var(--mute); flex-basis: 100%; }
.prod .btn { margin-top: .3rem; min-height: 3rem; }
.soon { background: var(--mist); border-style: dashed; border-color: #C9B8EA; grid-template-rows: 1fr; }
.soon .prod-body { align-content: center; padding-block: 2.2rem; }
.tiers { display: grid; gap: .7rem; }
.tier { background: #fff; border-radius: 22px; padding: 1.05rem 1.15rem 1.1rem; display: grid; grid-template-columns: 1fr auto; gap: .15rem 1rem; align-items: center; }
.tier h3 { font: 400 1.65rem/1.05 var(--serif); }
.tier .per { font: 400 1.65rem/1 var(--serif); text-align: right; white-space: nowrap; }
.tier .tot { font-size: .86rem; color: var(--mute); }
.tier .btn { justify-self: end; min-height: 2.7rem; padding: .5rem 1.15rem; font-size: .72rem; margin-top: .35rem; }
.tier .rec { grid-column: 1 / -1; justify-self: start; margin: 0 0 .35rem; }
.best { box-shadow: inset 0 0 0 2px var(--hot); }
.vs { margin-top: 2.1rem; display: grid; gap: 1.6rem; }
@media (min-width: 48rem) { .vs { grid-template-columns: 1fr 1fr; gap: 2.75rem; } }
.vs > div { border-top: 1px solid var(--ink); padding-top: .9rem; }
.vs h3 { font: 400 1.8rem/1.08 var(--serif); }
.vs ul { margin: .7rem 0 1.1rem; padding-left: 1.15rem; color: var(--mute); display: grid; gap: .4rem; }
.vs a { font-weight: 600; }
body { padding-bottom: 0; }
@font-face { font-family: "Barlow Condensed"; font-style: normal; font-weight: 800; font-display: swap; src: url(../fonts/barlow-condensed-latin-ext-800-normal.woff2) format("woff2"); unicode-range: U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF; }
@font-face { font-family: "Barlow Condensed"; font-style: normal; font-weight: 800; font-display: swap; src: url(../fonts/barlow-condensed-latin-800-normal.woff2) format("woff2"); unicode-range: U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD; }
@font-face { font-family: "IBM Plex Mono"; font-style: normal; font-weight: 500; font-display: swap; src: url(../fonts/ibm-plex-mono-latin-ext-500-normal.woff2) format("woff2"); unicode-range: U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF; }
@font-face { font-family: "IBM Plex Mono"; font-style: normal; font-weight: 500; font-display: swap; src: url(../fonts/ibm-plex-mono-latin-500-normal.woff2) format("woff2"); unicode-range: U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD; }
/* Ledo tema: balta, ledo mėlyna, plieno pilka, naktinė */
:root { --paper: #EEF3F7; --mist: #E3EAF0; --lilac: #101922; --blush: #E3EAF0; --pink: #fff; --ink: #0E1620; --mute: #55657A; --line: #D3DDE5; --hot: #101922; --hot-d: #33465A; --violet: #33465A; --serif: "Barlow Condensed", "Arial Narrow", Impact, sans-serif; --mono: "IBM Plex Mono", ui-monospace, Menlo, monospace; --shadow: 0 24px 60px rgba(16, 25, 34, .32); }
body { background: var(--paper); }
h1, h2 { font-family: var(--serif); font-weight: 800; text-transform: uppercase; letter-spacing: -.005em; }
h1 { font-size: clamp(3.4rem, 13vw, 6.6rem); line-height: .86; }
h2 { font-size: clamp(2.5rem, 8vw, 4.4rem); line-height: .9; }
h1 i, h2 i { font-style: normal; } .up { text-transform: uppercase; font-size: 1em; letter-spacing: inherit; }
h1 .o { display: block; color: transparent; -webkit-text-stroke: 2px #fff; }
.kicker, .note-soon, .ribbon, .stats span, .tag, .bar-link { font-family: var(--mono); letter-spacing: .05em; }
.btn { border-radius: 999px; font: 800 1.1rem/1 var(--serif); letter-spacing: .07em; text-transform: uppercase; min-height: 3.4rem; padding: .8rem 1.6rem; }
.btn-main, .btn-hot { background: var(--ink); color: #fff; } .btn-main:hover { background: var(--hot-d); }
.btn-ghost { background: transparent; color: var(--ink); border: 1.5px solid var(--ink); }
.ribbon { background: #0E1620; color: #E4ECF2; font-size: .72rem; text-transform: uppercase; } .ribbon span + span::before { content: " · "; color: #BFE6FF; } .ribbon span[hidden] + span::before { content: ""; }
.bar { background: transparent; position: absolute; left: 0; right: 0; z-index: 5; color: #fff; border: 0; }
.bar .wrap { min-height: 4rem; } .brand b { font: 800 1.2rem/1 var(--serif); letter-spacing: .14em; } .brand span { color: #DCE6EE; font-family: var(--mono); font-size: .62rem; text-transform: uppercase; letter-spacing: .06em; }
.bar-link { background: rgba(255, 255, 255, .14); color: #fff; border: 1px solid rgba(255, 255, 255, .4); border-radius: 999px; font-size: .68rem; text-transform: uppercase; padding: .7rem 1rem; backdrop-filter: blur(8px); }
.hero { position: relative; overflow: hidden; color: #fff; background: linear-gradient(180deg, #3E5367 0%, #5C7387 40%, #8399AC 70%, #B9C9D6 100%); padding-top: 5rem; padding-bottom: clamp(5rem, 12vw, 8rem); isolation: isolate; }
.hero::before { content: ""; position: absolute; inset: 0; z-index: -1; background: radial-gradient(60% 45% at 78% 18%, rgba(191, 230, 255, .35), transparent 70%); }
.hero .mtn { position: absolute; left: 0; right: 0; bottom: -1px; width: 100%; height: clamp(8rem, 22vw, 18rem); z-index: -1; }
.hero .lead { color: #F1F6FA; } .hero .kicker { color: #BFE6FF; }
.hero .btn-main { background: #fff; color: var(--ink); box-shadow: 0 10px 30px rgba(10, 20, 30, .3); } .hero .btn-main:hover { background: #BFE6FF; }
.hero .btn-ghost { color: #fff; border-color: rgba(255, 255, 255, .7); }
.card { border-radius: 24px; } .card::after { content: ""; position: absolute; inset: .55rem; border: 1px solid rgba(255, 255, 255, .28); border-radius: 18px; pointer-events: none; } .card { position: relative; }
.stats { list-style: none; padding: 1.2rem 0 0; margin: .4rem 0 0; border-top: 1px solid rgba(255, 255, 255, .3); display: flex; flex-wrap: wrap; gap: 1rem 2.2rem; width: 100%; }
.stats b { display: block; font: 800 1.9rem/1 var(--serif); color: #fff; } .stats span { font-size: .64rem; text-transform: uppercase; color: #DCE6EE; }
.sec h2 + .sub { color: var(--mute); }
.prod, .tier, .incl { background: #fff; border: 1px solid var(--line); border-radius: 22px; box-shadow: 0 14px 40px rgba(16, 25, 34, .07); }
.prod { overflow: hidden; } .prod h3 { font: 800 1.55rem/1 var(--serif); text-transform: uppercase; } .prod .pr { font: 800 2.4rem/1 var(--serif); }
.prod-img img, .prod-img video { display: block; width: 100%; height: auto; aspect-ratio: 1 / 1; object-fit: cover; object-position: 50% var(--y, 22%); background: #1A2633; }
.prod-img { position: relative; } .prod-img::after { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, transparent 55%, rgba(16, 25, 34, .35)); pointer-events: none; }
.prod .btn { width: 100%; }
.soon { background: transparent; border-style: dashed; border-color: #AFC3D3; box-shadow: none; }
.wait { display: grid; gap: .5rem; width: 100%; } .wait label { font-weight: 600; font-size: .92rem; }
.wait-row { display: grid; gap: .5rem; } .wait input[type=email] { width: 100%; min-height: 3rem; padding: .6rem .9rem; font: inherit; border: 1.5px solid #AFC3D3; border-radius: 14px; background: #F6F9FB; color: var(--ink); }
.wait input[type=email]:focus-visible { outline: 2px solid var(--ink); outline-offset: 2px; }
.wait .err { color: #B3261E; font-size: .88rem; } .wait small { color: var(--mute); font-size: .8rem; line-height: 1.4; } .hp { position: absolute; left: -9999px; }
.wait-done { font-weight: 600; background: #E4F0F7; border-radius: 14px; padding: .8rem .9rem; }
.note-soon { font-size: .68rem; text-transform: uppercase; color: var(--mute); }
.band { background: linear-gradient(180deg, #33465A, #5A6F82); color: #fff; } .band h2 { color: #fff; } .band .sub { color: #DCE6EE !important; }
.band .incl { background: rgba(255, 255, 255, .96); }
.band .incl, .band .tier { color: var(--ink); } .band .tier .tot { color: var(--mute); }
.band .market a, .band .cta-talk a.btn { color: var(--ink); }
.tier { grid-template-columns: 1fr auto; padding: 1rem 1.15rem; } .tier h3, .tier .per { font: 800 1.5rem/1.05 var(--serif); text-transform: uppercase; }
.best { box-shadow: inset 0 0 0 2px #BFE6FF, 0 14px 40px rgba(16, 25, 34, .2); } .tag { background: #0E1620; color: #fff; border-radius: 999px; font-size: .62rem; }
.cta-talk { margin-top: 1.4rem; display: grid; gap: .6rem; } .cta-talk small { color: #DCE6EE; font-size: .86rem; }
.band .btn-main { background: #fff; color: var(--ink); }
.vs > div { border-top: 2px solid var(--ink); } .vs h3 { font: 800 1.7rem/1.05 var(--serif); text-transform: uppercase; }
.last { background: #0E1620; color: #C7D3DD; } .last h2 { color: #fff; } .foot { background: #0A1016; color: #8C99A6; }
.cc .btn { font-size: 1rem; }
@media (min-width: 52rem) { .shop { grid-template-columns: repeat(2, 1fr); } }
@media (min-width: 72rem) { .shop { grid-template-columns: repeat(4, 1fr); } }
@media (min-width: 56rem) { .hero-grid { grid-template-columns: minmax(0, 1.05fr) minmax(0, 1fr); } }
"""
PLANAI_SCRIPT = r"""(function () {
  /* Kalėdinės kainos: sėdmenų programa iki 2026-12-20, INSANE ARM DAY iki 2026-12-23 (23:59 Lietuvos laiku). */
  var END = { s: "2026-12-20T23:59:59+02:00", a: "2026-12-23T23:59:59+02:00" }, now = Date.now();
  function over(k) { return now > new Date(END[k]).getTime(); }
  document.querySelectorAll("[data-promo]").forEach(function (e) { if (over(e.getAttribute("data-promo"))) e.hidden = true; });
  document.querySelectorAll("[data-price]").forEach(function (e) { if (over(e.getAttribute("data-price"))) e.textContent = e.getAttribute("data-after"); });
  function consent() { try { return localStorage.getItem("ic-consent"); } catch (e) { return null; } }
  /* Paspaudimai: Google gauna tik įvykio pavadinimą, ir tik po „Sutinku“. */
  document.querySelectorAll("[data-ev]").forEach(function (a) {
    a.addEventListener("click", function () {
      var kind = a.getAttribute("data-ev"), item = a.getAttribute("data-item") || "";
      try { window.dataLayer.push({ event: kind === "talk" ? "talk_click" : "program_click", item: item }); } catch (e) {}
      if (consent() !== "all") return;
      try { if (window.gtag) window.gtag("event", "select_item", { items: [{ item_name: item }] }); } catch (e) {}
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
PLANAI_HTML = r"""<!DOCTYPE html>
<html lang="lt">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Visi planai: programos ir narystė su Luku | Insane Coaching</title>
<meta name="description" content="Paruoštos treniruočių programos programėlėje ir asmeninė 1:1 narystė su Luku Smagurausku: sporto ir mitybos planas, savaitiniai check-in'ai.">
<link rel="canonical" href="https://insanecoaching.com/planai/">
<meta property="og:url" content="https://insanecoaching.com/planai/">
<meta property="og:type" content="website">
<meta property="og:title" content="Visi planai: programos ir narystė su Luku">
<meta property="og:description" content="Paruoštos programos programėlėje arba asmeninis darbas su Luku.">
<meta property="og:image" content="https://insanecoaching.com/img/og-planai.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#3E5367">
<link rel="icon" href="../favicon.svg" type="image/svg+xml">
<link rel="icon" href="../favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="../apple-touch-icon.png">
<link rel="preload" href="../fonts/barlow-condensed-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="../fonts/instrument-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<script>window.dataLayer = window.dataLayer || [];</script>
<style>
@@FONTS@@
@@CSS@@
@@EXTRA@@
</style>
</head>
<body>
<p class="ribbon" data-promo="a">Kalėdinės kainos: <span data-promo="s">sėdmenų programa 45&nbsp;€ iki gruodžio 20&nbsp;d.</span><span>INSANE ARM DAY 15&nbsp;€ iki gruodžio 23&nbsp;d.</span></p>
<header class="bar">
  <div class="wrap">
    <a class="brand" href="../#lt" aria-label="Insane Coaching, pagrindinis puslapis"><b>INSANE COACHING</b><span>Lukas Smagurauskas</span></a>
    <a class="bar-link" href="../#lt">Narystė su Luku</a>
  </div>
</header>
<main>
<section class="hero">
  @@MTN@@
  <div class="wrap hero-grid">
    <div class="trip">
      <figure class="card c1">@@H1@@</figure>
      <figure class="card c2">@@H2@@</figure>
      <figure class="card c3">@@H3@@</figure>
    </div>
    <div class="hero-copy">
      <p class="kicker">Programos ir koučingas</p>
      <h1><span class="o">Pasirink</span>savo planą</h1>
      <p class="lead">Paruošta programa programėlėje arba asmeninis darbas su Luku: tavo planas, mityba ir savaitinė priežiūra.</p>
      <div class="buy two">
        <a class="btn btn-main" href="#programos">Paruoštos programos</a>
        <a class="btn btn-ghost" href="../#lt" data-ev="talk" data-item="hero">Narystė su Luku</a>
      </div>
      <ul class="stats"><li><b>11</b><span>metų treneriu</span></li><li><b>3 000+</b><span>klientų</span></li><li><b>IFBB Pro</b><span>nuo 2026 m.</span></li></ul>
    </div>
  </div>
</section>


<section class="sec" id="programos" aria-labelledby="programos-h">
  <div class="wrap">
    <h2 id="programos-h"><span class="up">Paruoštos</span> <i>programos</i></h2>
    <p class="sub">Vienkartinis mokėjimas, prieiga visam laikui. Programa atsiranda programėlėje „Insane Coaching PRO“.</p>
    <div class="shop">
      <article class="prod">
        <a class="prod-img" href="../sedmenys/" tabindex="-1" aria-hidden="true">@@P1@@</a>
        <div class="prod-body">
          <h3>Paulinos sėdmenų programa</h3>
          <p>8 savaitės, 2 treniruotės per savaitę sporto salėje. Video prie kiekvieno pratimo ir trys bonusai.</p>
          <p class="pr"><span><span data-price="s" data-after="95">45</span>&nbsp;€</span> <s data-promo="s"><span class="vh">vietoj </span>95&nbsp;€</s><small data-promo="s">Kalėdinė kaina iki gruodžio 20&nbsp;d.</small></p>
          <a class="btn btn-main" href="../sedmenys/" data-ev="program" data-item="sedmenu_programa">Žiūrėti programą</a>
        </div>
      </article>
      <article class="prod">
        <a class="prod-img" href="@@ARM@@" tabindex="-1" aria-hidden="true"><video autoplay muted loop playsinline preload="metadata" poster="../img/arm/hero-poster.jpg" width="720" height="900" style="--y: 30%"><source src="../img/arm/hero.mp4" type="video/mp4"></video></a>
        <div class="prod-body">
          <h3>INSANE ARM DAY</h3>
          <p>Luko rankų treniruotė, kurią pridedi prie savo savaitės plano. Sunkūs lenkimai, bicepso ir tricepso supersetai, 2 lygiai, presas apšilimui.</p>
          <p class="pr"><span><span data-price="a" data-after="55">15</span>&nbsp;€</span> <s data-promo="a"><span class="vh">vėliau </span>55&nbsp;€</s><small data-promo="a">Kalėdinė kaina iki gruodžio 23&nbsp;d.</small></p>
          <a class="btn btn-main" href="@@ARM@@" data-ev="program" data-item="insane_arm_day">Žiūrėti programą</a>
        </div>
      </article>
      <article class="prod">
        <div class="prod-img" style="--y: 4%">@@P2@@</div>
        <div class="prod-body">
          <p class="note-soon">Jau greitai</p>
          <h3>INSANE Push / Pull / Legs / Full Body</h3>
          <p>4 savaitės, 4 treniruotės per savaitę sporto salėje: push, pull, kojos ir viso kūno diena.</p>
          <form class="wait" id="wl" novalidate>
            <label for="wl-email">Sužinok pirmas, kada galėsi įsigyti</label>
            <div class="wait-row"><input type="email" id="wl-email" name="email" autocomplete="email" inputmode="email" placeholder="tavo@pastas.lt" required aria-describedby="wl-msg"><button class="btn btn-ghost" type="submit" id="wl-btn">Pranešk man</button></div>
            <input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
            <p class="err" id="wl-msg" role="alert" hidden></p>
            <small>Parašysiu vieną laišką, kai programa bus paruošta. <a href="../privatumas/#lt">Privatumas</a></small>
          </form>
          <p class="wait-done" id="wl-done" tabindex="-1" hidden>Įrašyta. Patvirtink adresą laiške, kurį ką tik išsiunčiau.</p>
        </div>
      </article>
      <article class="prod soon">
        <div class="prod-body">
          <h3>Daugiau Luko programų</h3>
          <p>Ruošiamos. Čia atsiras artimiausiu metu.</p>
        </div>
      </article>
    </div>
  </div>
</section>

<section class="sec band" id="naryste" aria-labelledby="naryste-h">
  <div class="wrap">
    <h2 id="naryste-h"><span class="up">Narystė</span> <i>su Luku</i></h2>
    <p class="sub">Asmeninis 1:1 koučingas: Lukas pats sudaro tavo planus ir kas savaitę peržiūri progresą.</p>
    <div class="offer">
      <ul class="incl">
@@FEATS@@
      </ul>
      <div class="tiers">
@@TIERS@@
      </div>
    </div>
    <div class="cta-talk"><a class="btn btn-main" href="../#lt" data-ev="talk" data-item="naryste" style="justify-self:start">Registruokis nemokamam pokalbiui</a><small>Kuo ilgesnė narystė, tuo mažesnė mėnesio kaina. Paketą išsirinksim po pokalbio.</small></div>
  </div>
</section>

<section class="sec cream" aria-labelledby="kuris-h">
  <div class="wrap">
    <h2 id="kuris-h"><i>Kuris variantas</i> <span class="up">tau?</span></h2>
    <div class="vs">
      <div>
        <h3>Paruošta programa</h3>
        <ul>
          <li>Nori aiškaus plano ir treniruotis savarankiškai.</li>
          <li>Turi konkretų tikslą, pavyzdžiui, sėdmenis.</li>
          <li>Nori pradėti iškart ir mokėti vieną kartą.</li>
        </ul>
        <a href="#programos">Žiūrėti programas</a>
      </div>
      <div>
        <h3>Narystė su Luku</h3>
        <ul>
          <li>Nori plano, sudaryto pagal tavo kūną, tikslą ir grafiką.</li>
          <li>Nori mitybos plano ir savaitinės priežiūros.</li>
          <li>Nori, kad Lukas pats atsakytų į tavo klausimus.</li>
        </ul>
        <a href="../#lt">Registruotis pokalbiui</a>
      </div>
    </div>
  </div>
</section>

<section class="sec last" aria-labelledby="klaus-h">
  <div class="wrap">
    <h2 id="klaus-h"><i>Turi</i> <span class="up">klausimų?</span></h2>
    <p>Parašyk „Instagram“ žinute: <a href="https://www.instagram.com/insane_lukas/" target="_blank" rel="noopener">@insane_lukas</a> arba <a href="https://www.instagram.com/paulina.smag/" target="_blank" rel="noopener">@paulina.smag</a>.</p>
  </div>
</section>
</main>
<footer class="foot">
  <div class="wrap">
    <p><b>Insane Coaching, UAB</b><br>Įmonės kodas 305858689<br>Vilnius, Lietuva</p>
    <p class="links"><a href="../sedmenys/">Paulinos sėdmenų programa</a><a href="../privatumas/#lt">Privatumas</a><button type="button" id="cc-again">Slapukai</button></p>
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


def rows(d):
    return "\n".join("          <li><span>%s</span><span>%s</span></li>" % r for r in d)


def cells(start):
    k = "".join('<span class="cell">%d</span>' % n for n in range(start, start + 8, 2))
    s = "".join('<span class="cell">%d</span>' % n for n in range(start + 1, start + 8, 2))
    w0 = (start - 1) // 2 + 1
    wk = "".join('<span class="wk">%d sav.</span>' % n for n in range(w0, w0 + 4))
    return '<div class="grid16"><span></span>%s<span class="rl">Kojos</span>%s<span class="rl">Sėdmenys</span>%s</div>' % (wk, k, s)


def build_sedmenys(consent):
    css = CSS.strip().replace("@@PLAY@@", PLAY).replace("@@CHECK@@", CHECK)
    vids = "\n".join(
        '      <li><picture><source type="image/webp" srcset="../img/sedmenys/v/%s.webp"><img src="../img/sedmenys/v/%s.jpg" width="480" height="270" alt="" loading="lazy" decoding="async"></picture><span>%s</span></li>' % (y, y, n)
        for y, n in VIDS)
    rep = {
        "@@SITE@@": SITE, "@@BUY@@": BUY, "@@IOS@@": IOS, "@@ANDROID@@": ANDROID, "@@FONTS@@": FONTS.strip(), "@@CSS@@": css,
        "@@TICK@@": "".join("<span>%s</span>" % t for t in TICK_SEDMENYS),
        "@@C1@@": pic("c-face", 600, 800, "Paulina šypsosi sporto salėje", lazy=False),
        "@@C2@@": pic("k-selfie", 600, 900, "Paulina ir Lukas sporto salėje prie veidrodžio", lazy=False),
        "@@C3@@": pic("c-hero", 600, 800, "Paulina sporto salėje, vaizdas iš nugaros", lazy=False),
        "@@G1@@": cells(1), "@@G2@@": cells(9),
        "@@VIDS@@": vids, "@@DAY1@@": rows(DAY1), "@@DAY2@@": rows(DAY2),
        "@@S1@@": pic("c-blue", 600, 800, "Paulina mėlynu sportiniu komplektu balkone"),
        "@@S2@@": pic("g-back", 800, 1067, "Paulina sporto salėje, vaizdas iš nugaros"),
        "@@S3@@": pic("g-pose", 800, 1067, "Paulina sporto salėje"),
        "@@S4@@": pic("g-flex", 800, 1067, "Paulina sporto salėje prie veidrodžio"),
        "@@S5@@": pic("g-action", 675, 900, "Paulina daro spyrius su trosu"),
        "@@S6@@": pic("c-paulina", 600, 800, "Paulina sporto salėje tarp serijų"),
        "@@K1@@": pic("k-bar", 675, 900, "Lukas ir Paulina kabo ant skersinio sporto salėje"),
        "@@K2@@": pic("k-carry", 675, 900, "Lukas neša Pauliną ant peties sporto salėje"),
        "@@MINIS@@": "<i></i>" * 16,
        "@@CONSENT@@": consent, "@@TRACK@@": TRACK.strip(),
    }
    write("sedmenys/index.html", fill(SEDMENYS_HTML, rep))


MTN = ('<svg class="mtn" viewBox="0 0 1440 360" preserveAspectRatio="none" aria-hidden="true" focusable="false"><defs><linearGradient id="pm1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#EEF3F7"/><stop offset="1" stop-color="#C9D6E0"/></linearGradient></defs>'
       '<path fill="#93A8BA" opacity=".55" d="M0 210 L120 150 L210 190 L330 92 L420 160 L520 120 L610 175 L735 70 L850 150 L960 110 L1070 170 L1190 96 L1300 150 L1440 118 L1440 360 L0 360Z"/>'
       '<path fill="url(#pm1)" d="M0 260 L90 230 L190 250 L300 170 L370 205 L470 150 L560 215 L650 190 L760 120 L835 168 L905 140 L1010 215 L1120 180 L1230 222 L1330 168 L1440 205 L1440 360 L0 360Z"/>'
       '<path fill="#EEF3F7" d="M0 300 L140 272 L260 296 L400 250 L520 288 L640 262 L780 300 L930 268 L1060 296 L1200 270 L1330 294 L1440 280 L1440 360 L0 360Z"/></svg>')


def build_planai(consent):
    months = {"9-m-n-naryst": 9, "6-men": 6, "pro": 3, "lite": 1}
    for n, per, t, pid, best, total in TIERS:
        assert int(per) * months[pid] == total, (pid, per, total)
    tiers = "\n".join(
        '        <div class="tier%s">%s<h3>%s</h3><p class="per">%s&nbsp;€<span class="vh"> per mėnesį</span><span aria-hidden="true">/mėn.</span></p><p class="tot">%s</p></div>'
        % (" best" if b else "", '<p class="tag rec">Rekomenduojama pradžiai</p>' if b else "", n, per, t) for n, per, t, pid, b, total in TIERS)
    css = CSS.strip().replace("@@CHECK@@", CHECK).replace("@@PLAY@@", "none")
    rep = {
        "@@FONTS@@": FONTS.strip(), "@@CSS@@": css, "@@EXTRA@@": PLANAI_CSS.strip(),
                "@@FEATS@@": "\n".join("        <li><b>%s</b></li>" % f for f in FEATS), "@@TIERS@@": tiers,
        "@@CONSENT@@": consent, "@@SCRIPT@@": PLANAI_SCRIPT.strip(), "@@ARM@@": "../arm-day/",
        "@@H1@@": img("arm/pro-full.jpg", 720, 1280, "Lukas scenoje su IFBB Pro kortele", lazy=False), "@@MTN@@": MTN,
        "@@H2@@": img("arm/kbar.jpg", 675, 900, "Lukas ir Paulina kabo ant skersinio sporto salėje", lazy=False),
        "@@H3@@": img("arm/coach2.jpg", 540, 675, "Lukas taiso kliento pozą prieš varžybas", lazy=False),
        "@@P1@@": pic("k-selfie", 600, 900, ""), "@@P2@@": img("arm/gym.jpg", 720, 900, ""),
    }
    write("planai/index.html", fill(PLANAI_HTML, rep))


if __name__ == "__main__":
    c = consent_script()
    build_sedmenys(c)
    build_planai(c)
