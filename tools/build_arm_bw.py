#!/usr/bin/env python3
"""Surenka arm-day-bw/index.html: INSANE ARM DAY bandomoji versija nr. 3 (juoda balta, eskizo / plakato stilius).

Paleidimas iš repozitorijos šaknies:  python3 tools/build_arm_bw.py
Duomenys (pratimai, treniruotė, DUK, kaina) imami iš tools/build_arm.py, kad abi versijos sakytų tą patį.
Puslapis paslėptas nuo paieškos (noindex), kol Lukas nepasirinks galutinio dizaino.
"""
import os, re, random, importlib.util

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location("arm", os.path.join(ROOT, "tools", "build_arm.py"))
A = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(A)

BUY = A.BUY.replace("utm_medium=landing", "utm_medium=landing_bw")


def pic(name, w, h, alt, lazy=True, cls=""):
    extra = ' loading="lazy" decoding="async"' if lazy else ' decoding="async" fetchpriority="high"'
    return ('<picture%s><source type="image/webp" srcset="../img/bw/%s.webp">'
            '<img src="../img/bw/%s.jpg" width="%d" height="%d" alt="%s"%s></picture>') % (
        (' class="%s"' % cls) if cls else "", name, name, w, h, alt, extra)


def torn(seed, n=26, amp=1.6):
    """Atsitiktinai nuplėštas kraštas viršuje ir apačioje (clip-path polygon)."""
    r = random.Random(seed)
    top = ["%.1f%% %.2f%%" % (i * 100 / n, r.uniform(0, amp)) for i in range(n + 1)]
    bot = ["%.1f%% %.2f%%" % (100 - i * 100 / n, 100 - r.uniform(0, amp)) for i in range(n + 1)]
    return "polygon(%s)" % ", ".join(top + bot)


def barcode(seed, bars=46):
    r = random.Random(seed)
    x, rects = 0, []
    for _ in range(bars):
        w = r.choice((1, 1, 2, 3))
        rects.append('<rect x="%d" y="0" width="%d" height="30"/>' % (x, w))
        x += w + r.choice((1, 2, 2, 3))
    return '<svg class="bc" viewBox="0 0 %d 30" aria-hidden="true" focusable="false">%s</svg>' % (x, "".join(rects))


# (failas, plotis, aukštis, užrašas, alt)
CLIENTS = [
    ("c-47", 720, 719, "−47 kg", "Klientas prieš ir po: numetė 47 kg"),
    ("c-12", 720, 700, "Prieš / po", "Klientas prieš ir po, iš priekio, raumenys aiškiai didesni"),
    ("c-15", 720, 700, "101,6 → 86,4 kg", "Klientas prieš, 101,6 kg, ir po, 86,4 kg"),
    ("c-recomp", 720, 720, "Rekompozicija", "Klientas prieš ir po: mažiau riebalų, daugiau raumenų"),
    ("c-abs", 720, 719, "Prieš / po", "Klientas prieš ir po: liesesnis, matosi pilvo raumenys, įtempia ranką"),
    ("c-4m", 720, 956, "4 mėnesiai", "Klientas prieš ir po keturių mėnesių"),
    ("c-12-4", 720, 308, "88 → 75,6 kg", "Klientas prieš, 88 kg, ir po, 75,6 kg"),
    ("c-medal", 720, 700, "Prieš / po", "Kliento nuotraukos prieš ir po riebalų deginimo"),
    ("c-9", 720, 403, "12 savaičių", "Klientas prieš ir po 12 savaičių"),
]

CSS = r"""
:root { --paper: #ECEAE4; --paper2: #E2DFD8; --ink: #0B0B0B; --grey: #6B6862; --line: #0B0B0B;
  --cond: "Barlow Condensed", "Arial Narrow", Impact, sans-serif; --mono: "IBM Plex Mono", ui-monospace, Menlo, monospace; --sans: "Instrument Sans", "Helvetica Neue", Arial, sans-serif; --hand: "Permanent Marker", "Comic Sans MS", cursive;
  --gut-l: max(18px, env(safe-area-inset-left, 0px)); --gut-r: max(18px, env(safe-area-inset-right, 0px)); }
* { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; scroll-behavior: smooth; overflow-x: clip; }
body { overflow-x: clip; }
[hidden] { display: none !important; }
body { margin: 0; background: var(--paper); color: var(--ink); font: 400 1.04rem/1.58 var(--sans); padding-bottom: 4.4rem; position: relative; }
body::before { content: ""; position: fixed; inset: 0; pointer-events: none; z-index: 50; opacity: .22; mix-blend-mode: multiply;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='220'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.75' numOctaves='3' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .55 0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E"); }
img, video { max-width: 100%; display: block; }
picture { display: block; }
h1, h2, h3, p, ul, ol, figure, dl, dd { margin: 0; }
a { color: inherit; text-underline-offset: 3px; }
a:focus-visible, button:focus-visible, summary:focus-visible { outline: 3px solid var(--ink); outline-offset: 3px; }
.vh { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
.wrap { width: 100%; max-width: 78rem; margin-inline: auto; padding-left: var(--gut-l); padding-right: var(--gut-r); }
.mono { font: 500 .7rem/1.4 var(--mono); letter-spacing: .05em; text-transform: uppercase; }
.hand { font: 400 1.5rem/1.05 var(--hand); }
.bc { height: 1.6rem; width: auto; fill: var(--ink); display: block; }
h2 { font: 800 clamp(3rem, 12vw, 7rem)/.82 var(--cond); text-transform: uppercase; letter-spacing: -.015em; transform: scaleY(1.08); transform-origin: left bottom; }
h3 { font: 800 1.5rem/1 var(--cond); text-transform: uppercase; }
.sec { padding-block: clamp(3.5rem, 9vw, 6.5rem); border-top: 2px solid var(--ink); position: relative; }
.kick { display: flex; justify-content: space-between; gap: 1rem; flex-wrap: wrap; border-bottom: 1px solid var(--ink); padding-bottom: .55rem; margin-bottom: 1.6rem; }
.lead-in { margin-top: 1.2rem; max-width: 36rem; }
.btn { display: inline-flex; align-items: center; justify-content: center; gap: .8rem; min-height: 3.6rem; padding: .8rem 1.7rem; font: 800 1.25rem/1 var(--cond); letter-spacing: .07em; text-transform: uppercase; text-decoration: none; border: 2px solid var(--ink); cursor: pointer; background: var(--ink); color: var(--paper); box-shadow: 5px 5px 0 var(--ink); transition: transform .1s ease, box-shadow .1s ease; }
.btn:hover { transform: translate(-2px, -2px); box-shadow: 7px 7px 0 var(--ink); }
.btn:active { transform: translate(3px, 3px); box-shadow: 2px 2px 0 var(--ink); }
.btn-light { background: var(--paper); color: var(--ink); }
.btn .arr { font: 700 1.1rem/1 var(--sans); }
/* viršus */
.ribbon { background: var(--ink); color: var(--paper); text-align: center; padding: calc(.5rem + env(safe-area-inset-top, 0px)) var(--gut-r) .5rem var(--gut-l); }
.top { border-bottom: 2px solid var(--ink); }
.top .wrap { display: grid; grid-template-columns: 1fr auto; align-items: center; gap: 1rem; min-height: 3.8rem; }
.brand { text-decoration: none; display: flex; align-items: center; gap: .7rem; }
.brand b { font: 800 1.55rem/1 var(--cond); letter-spacing: .06em; }
.brand span { border-left: 1px solid var(--ink); padding-left: .7rem; }
.top nav { display: flex; gap: 1.2rem; align-items: center; }
.top nav a { text-decoration: none; }
.top .bc { display: none; }
@media (min-width: 48rem) { .top .wrap { grid-template-columns: 1fr auto auto; } .top .bc { display: block; } }
/* hero */
.hero { padding-block: 1.4rem 3.5rem; overflow: hidden; }
.virtues { display: grid; grid-template-columns: 1fr auto 1fr; align-items: end; gap: .6rem; border-bottom: 1px solid var(--ink); padding-bottom: .5rem; }
.virtues p:last-child { text-align: right; }
.virtues .eye { width: 3.2rem; height: auto; }
.giant { font: 800 clamp(6.2rem, 31vw, 19rem)/.72 var(--cond); text-transform: uppercase; letter-spacing: -.035em; transform: scaleY(1.22); transform-origin: top; margin: .9rem 0 .3em; white-space: nowrap; text-align: center; }
.giant .o { color: transparent; -webkit-text-stroke: 2px var(--ink); }
.hero-grid { display: grid; gap: 1.6rem; }
.shot { position: relative; justify-self: center; width: 100%; max-width: 30rem; }
.shot .frame { position: relative; border: 3px solid var(--ink); background: #111; box-shadow: 10px 10px 0 var(--ink); aspect-ratio: 4 / 5; overflow: hidden; }
.shot video, .shot img { width: 100%; height: 100%; object-fit: cover; filter: contrast(1.05); }
.shot .dots { position: absolute; inset: 0; pointer-events: none; background-image: radial-gradient(rgba(0, 0, 0, .55) 1px, transparent 1.4px); background-size: 4px 4px; mix-blend-mode: multiply; opacity: .45; -webkit-mask-image: linear-gradient(200deg, transparent 55%, #000 100%); mask-image: linear-gradient(200deg, transparent 55%, #000 100%); }
.shot .lab { position: absolute; left: -.6rem; top: 1.2rem; background: var(--paper); border: 2px solid var(--ink); padding: .35rem .55rem; transform: rotate(-3deg); }
.shot .note { position: absolute; right: -.4rem; bottom: -2.4rem; transform: rotate(-6deg); background: var(--paper); padding: .2rem .5rem; font-size: 1.55rem; }
.shot .vert { position: absolute; right: -2.2rem; top: 0; writing-mode: vertical-rl; transform: rotate(180deg); display: none; }
@media (min-width: 64rem) { .shot .vert { display: block; } }
.copy { display: grid; gap: 1.3rem; align-content: start; }
.copy .sub { font-size: clamp(1.08rem, 2.6vw, 1.25rem); line-height: 1.45; max-width: 31rem; }
.stamp { display: inline-grid; place-items: center; width: 7.4rem; height: 7.4rem; border: 3px solid var(--ink); border-radius: 50%; transform: rotate(-12deg); text-align: center; padding: .6rem; }
.stamp b { display: block; font: 800 2.7rem/.85 var(--cond); }
.deal { border: 2px solid var(--ink); background: var(--paper); display: grid; }
.deal-row { display: flex; align-items: flex-end; flex-wrap: wrap; gap: .4rem 1rem; padding: 1rem 1.1rem .8rem; border-bottom: 1px solid var(--ink); }
.deal .now { font: 800 4.6rem/.8 var(--cond); }
.deal s { font: 800 1.9rem/1 var(--cond); color: var(--grey); text-decoration-thickness: 3px; }
.deal .tag { margin-left: auto; align-self: center; background: var(--ink); color: var(--paper); padding: .35rem .55rem; }
.clock { display: grid; grid-template-columns: repeat(4, 1fr); border-bottom: 1px solid var(--ink); }
.clock div { padding: .55rem 0 .45rem; text-align: center; border-right: 1px solid var(--ink); }
.clock div:last-child { border-right: 0; }
.clock b { display: block; font: 800 2rem/1 var(--cond); font-variant-numeric: tabular-nums; }
.clock span { font: 500 .6rem/1.2 var(--mono); letter-spacing: .06em; text-transform: uppercase; color: var(--grey); }
.deal .btn { margin: 1rem 1.1rem .3rem; box-shadow: none; }
.deal .btn:hover { transform: none; box-shadow: none; background: #2A2A2A; }
.deal small { padding: .5rem 1.1rem 1rem; font-size: .84rem; color: #3D3B37; }
@media (min-width: 60rem) {
  .hero-grid { grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 3.5rem; align-items: start; }
  .shot { order: 2; margin-top: -9rem; }
}
/* bėganti juosta */
.ticker { background: var(--ink); color: var(--paper); overflow: hidden; padding: .7rem 0; transform: rotate(-1.2deg); margin: 0 -1rem; position: relative; z-index: 2; }
.ticker p { display: flex; width: max-content; font: 800 clamp(1.6rem, 4.6vw, 2.5rem)/1 var(--cond); text-transform: uppercase; letter-spacing: .02em; animation: slide 34s linear infinite; }
.ticker span { padding-right: 1.8rem; }
.ticker span::after { content: "✶"; margin-left: 1.8rem; font-size: .7em; vertical-align: .2em; }
@keyframes slide { to { transform: translateX(-50%); } }
/* manifestas */
.mani { display: grid; gap: 0; margin-top: 2rem; border: 2px solid var(--ink); }
.mani div { padding: 1.1rem 1.1rem 1.3rem; border-bottom: 1px solid var(--ink); display: grid; gap: .45rem; }
.mani div:last-child { border-bottom: 0; }
.mani b { font: 800 clamp(2.4rem, 8vw, 3.6rem)/.85 var(--cond); text-transform: uppercase; }
@media (min-width: 52rem) { .mani { grid-template-columns: repeat(3, 1fr); } .mani div { border-bottom: 0; border-right: 1px solid var(--ink); } .mani div:last-child { border-right: 0; } }
/* istorija */
.origin { display: grid; gap: 1.6rem; margin-top: 2.2rem; align-items: start; }
.yr { position: relative; }
.yr picture { border: 3px solid var(--ink); overflow: hidden; aspect-ratio: 3 / 4; }
.yr img { width: 100%; height: 100%; object-fit: cover; object-position: 50% 30%; }
.yr .big { position: absolute; left: .5rem; bottom: 2.1rem; font: 800 clamp(3.4rem, 14vw, 6.4rem)/.8 var(--cond); color: var(--paper); -webkit-text-stroke: 2px var(--ink); paint-order: stroke fill; }
.yr p.mono { margin-top: .6rem; }
.arrow { font: 800 4rem/1 var(--cond); text-align: center; align-self: center; }
.story { display: grid; gap: 1rem; align-content: start; }
.story .hand { font-size: 1.9rem; transform: rotate(-2deg); }
@media (min-width: 60rem) { .origin { grid-template-columns: .8fr auto .8fr 1.2fr; gap: 1.4rem; } .yr:nth-child(3) { margin-top: 3rem; } }
/* pratimai */
.grid6 { margin-top: 2.2rem; display: grid; grid-template-columns: repeat(2, 1fr); gap: 1rem .8rem; list-style: none; padding: 0; counter-reset: m; }
@media (min-width: 56rem) { .grid6 { grid-template-columns: repeat(3, 1fr); gap: 2.2rem 1.6rem; } }
.move { counter-increment: m; display: grid; gap: .5rem; }
.move picture { border: 2px solid var(--ink); aspect-ratio: 3 / 4; overflow: hidden; position: relative; }
.move:nth-child(odd) picture { transform: rotate(-.6deg); } .move:nth-child(even) picture { transform: rotate(.7deg); }
.move img { width: 100%; height: 100%; object-fit: cover; }
.move .hd { display: flex; justify-content: space-between; align-items: baseline; border-bottom: 1px solid var(--ink); padding-bottom: .3rem; }
.move .hd::before { content: counter(m, decimal-leading-zero) " / 06"; font: 500 .68rem/1 var(--mono); }
.move h3 { font-size: clamp(1.2rem, 3.8vw, 1.7rem); }
.move .mono { color: #3D3B37; font-size: .64rem; }
/* treniruotė */
.plan-tabs { margin-top: 2rem; display: inline-flex; border: 2px solid var(--ink); }
.plan-tabs button { font: 800 1.2rem/1 var(--cond); letter-spacing: .06em; text-transform: uppercase; border: 0; background: transparent; color: var(--ink); padding: .9rem 1.3rem; cursor: pointer; }
.plan-tabs button + button { border-left: 2px solid var(--ink); }
.plan-tabs button[aria-pressed="true"] { background: var(--ink); color: var(--paper); }
.plan-tabs small { font: 500 .62rem/1 var(--mono); letter-spacing: .05em; margin-left: .4rem; opacity: .75; }
.blocks { margin-top: 1.6rem; list-style: none; padding: 0; display: grid; gap: 0; counter-reset: b; border-top: 2px solid var(--ink); }
@media (min-width: 56rem) { .blocks { grid-template-columns: 1fr 1fr; column-gap: 2.4rem; } }
.block { counter-increment: b; padding: 1.1rem 0 .6rem; border-bottom: 1px solid var(--ink); }
.block-h { display: flex; gap: .9rem; align-items: baseline; }
.block-h::before { content: "0" counter(b); font: 800 2.6rem/.8 var(--cond); color: transparent; -webkit-text-stroke: 1.5px var(--ink); }
.block-h p { color: #3D3B37; font-size: .9rem; margin-top: .25rem; }
.block ul { list-style: none; padding: 0; margin-top: .7rem; }
.block li { display: flex; justify-content: space-between; gap: 1rem; padding: .6rem 0; border-top: 1px dashed #8E8A82; font-size: .98rem; line-height: 1.35; }
.block li span:last-child { font: 800 1.2rem/1.2 var(--cond); white-space: nowrap; }
/* klientai */
.dark { background: var(--ink); color: var(--paper); border-top: 0; }
.dark .kick { border-color: var(--paper); }
.dark h2 { color: var(--paper); }
.dark .lead-in { color: #C9C6BF; }
.wall { margin-top: 2.2rem; columns: 2 10rem; column-gap: .8rem; }
@media (min-width: 56rem) { .wall { columns: 3 16rem; column-gap: 1.2rem; } }
.wall figure { break-inside: avoid; margin-bottom: 1rem; background: var(--paper); color: var(--ink); padding: .4rem .4rem .55rem; }
.wall figure:nth-child(3n+1) { transform: rotate(-.8deg); } .wall figure:nth-child(3n+2) { transform: rotate(.6deg); }
.wall img { width: 100%; height: auto; }
.wall figcaption { display: flex; justify-content: space-between; gap: .5rem; padding-top: .45rem; }
.wall figcaption b { font: 800 1.35rem/1 var(--cond); text-transform: uppercase; }
.disclaim { margin-top: 1.2rem; color: #A7A39B; max-width: 44rem; font-size: .88rem; }
/* savaitė */
.weeks { margin-top: 2rem; display: grid; gap: 1.2rem; }
@media (min-width: 56rem) { .weeks { grid-template-columns: repeat(3, 1fr); } }
.week { border: 2px solid var(--ink); padding: .9rem .8rem 1rem; display: grid; gap: .8rem; }
.days { display: grid; grid-template-columns: repeat(7, 1fr); gap: 0; list-style: none; padding: 0; border: 1px solid var(--ink); }
.days li { display: grid; text-align: center; border-right: 1px solid var(--ink); }
.days li:last-child { border-right: 0; }
.days .d { font: 500 .6rem/1 var(--mono); padding: .35rem 0; border-bottom: 1px solid var(--ink); }
.days .w { font: 800 .82rem/1 var(--cond); text-transform: uppercase; padding: .6rem 0; overflow: hidden; }
.days .arm { background: var(--ink); color: var(--paper); }
.days .arm .d { border-color: var(--paper); }
.days .off .w { color: #9A968E; }
.rule { margin-top: 1.4rem; max-width: 46rem; }
/* apie */
.about-grid { margin-top: 2.2rem; display: grid; gap: 2rem; }
@media (min-width: 60rem) { .about-grid { grid-template-columns: 1.1fr .9fr; gap: 3rem; align-items: start; } }
.collage { display: grid; grid-template-columns: repeat(6, 1fr); grid-auto-rows: 4.2rem; gap: .5rem; }
.collage > span { display: block; min-height: 0; } .collage picture { border: 2px solid var(--ink); overflow: hidden; height: 100%; }
.collage img { width: 100%; height: 100%; object-fit: cover; }
.collage .a { grid-column: 1 / 4; grid-row: 1 / 6; } .collage .b { grid-column: 4 / 7; grid-row: 1 / 4; } .collage .c { grid-column: 4 / 7; grid-row: 4 / 8; }
.collage .d { grid-column: 1 / 4; grid-row: 6 / 8; } .collage .d img { object-position: 50% 30%; }
@media (min-width: 40rem) { .collage { grid-auto-rows: 5.6rem; } }
.facts { list-style: none; padding: 0; border-top: 2px solid var(--ink); margin-top: 1.2rem; }
.facts li { display: grid; grid-template-columns: 7rem 1fr; gap: 1rem; padding: .8rem 0; border-bottom: 1px solid var(--ink); align-items: baseline; }
.facts b { font: 800 2rem/1 var(--cond); }
.about h3 { font-size: 2.4rem; }
/* pasiūlymas */
.offer-grid { margin-top: 2.2rem; display: grid; gap: 1.6rem; align-items: start; }
@media (min-width: 56rem) { .offer-grid { grid-template-columns: 1.1fr .9fr; gap: 2.4rem; } }
.incl { list-style: none; padding: 0; border-top: 2px solid var(--ink); counter-reset: i; }
.incl li { counter-increment: i; display: grid; grid-template-columns: 2.6rem 1fr; padding: .85rem 0; border-bottom: 1px solid var(--ink); }
.incl li::before { content: counter(i, decimal-leading-zero); font: 800 1.4rem/1.1 var(--cond); }
.price { border: 3px solid var(--ink); box-shadow: 10px 10px 0 var(--ink); background: var(--paper); }
@media (min-width: 56rem) { .price { position: sticky; top: 1rem; } }
.price .head { background: var(--ink); color: var(--paper); padding: .6rem 1.1rem; display: flex; justify-content: space-between; gap: .5rem; }
.price .row { display: flex; align-items: flex-end; gap: 1rem; flex-wrap: wrap; padding: 1.1rem 1.1rem .9rem; border-bottom: 1px solid var(--ink); }
.price .now { font: 800 6.4rem/.78 var(--cond); }
.price s { font: 800 2.1rem/1 var(--cond); color: var(--grey); text-decoration-thickness: 3px; }
.price .btn { margin: 1.1rem; display: flex; box-shadow: none; }
.price .btn:hover { transform: none; box-shadow: none; background: #2A2A2A; }
.price small { display: block; padding: 0 1.1rem 1rem; font-size: .84rem; color: #3D3B37; }
.stores { display: flex; gap: .5rem; flex-wrap: wrap; padding: 0 1.1rem 1.2rem; }
.stores a { text-decoration: none; border: 1.5px solid var(--ink); padding: .5rem .7rem; }
/* DUK */
.faq { margin-top: 2rem; max-width: 52rem; border-top: 2px solid var(--ink); }
.faq details { border-bottom: 1px solid var(--ink); }
.faq summary { cursor: pointer; list-style: none; padding: 1rem 2.6rem 1rem 0; position: relative; font: 800 1.45rem/1.1 var(--cond); text-transform: uppercase; }
.faq summary::-webkit-details-marker { display: none; }
.faq summary::after { content: "+"; position: absolute; right: .2rem; top: .75rem; font: 400 1.9rem/1 var(--sans); }
.faq details[open] summary::after { content: "–"; }
.faq p { padding-bottom: 1.1rem; max-width: 44rem; }
/* pabaiga */
.last { background: var(--ink); color: var(--paper); border-top: 0; overflow: hidden; padding-block: clamp(3.5rem, 9vw, 6rem); }
.last-grid { display: grid; gap: 2rem; align-items: center; }
@media (min-width: 56rem) { .last-grid { grid-template-columns: .9fr 1.1fr; gap: 3rem; } }
.last picture { border: 3px solid var(--paper); max-width: 26rem; transform: rotate(-1.5deg); }
.last h2 { color: var(--paper); font-size: clamp(3.6rem, 16vw, 9rem); }
.last .hand { color: var(--paper); font-size: 1.8rem; transform: rotate(-3deg); }
.last p { color: #C9C6BF; max-width: 30rem; }
.last .btn { background: var(--paper); color: var(--ink); border-color: var(--paper); box-shadow: 5px 5px 0 #6B6862; }
.last .copy { gap: 1.3rem; }
.foot { background: var(--ink); color: #A7A39B; border-top: 1px solid #3D3B37; padding-block: 1.8rem calc(1.8rem + env(safe-area-inset-bottom, 0px)); font-size: .85rem; }
.foot .wrap { display: grid; gap: .7rem; }
.foot b { color: var(--paper); }
.foot .links { display: flex; flex-wrap: wrap; gap: .4rem 1.3rem; }
.foot .links a, .foot .links button { background: none; border: 0; padding: 0; font: inherit; color: inherit; text-decoration: underline; cursor: pointer; }
body.cc-on .foot { padding-bottom: 12rem; }
.stick { position: fixed; left: 0; right: 0; bottom: 0; z-index: 40; display: flex; align-items: center; justify-content: space-between; gap: .8rem; padding: .5rem max(14px, env(safe-area-inset-right, 0px)) calc(.5rem + env(safe-area-inset-bottom, 0px)) max(14px, env(safe-area-inset-left, 0px)); background: var(--paper); border-top: 3px solid var(--ink); transition: transform .25s ease; }
.stick.off { transform: translateY(115%); }
.stick b { display: block; font: 800 1.9rem/1 var(--cond); }
.stick b s { font-size: 1.1rem; color: var(--grey); margin-left: .4rem; }
.stick .btn { min-height: 2.9rem; padding: .5rem 1.2rem; font-size: 1.05rem; box-shadow: 3px 3px 0 var(--ink); }
body.cc-on .stick { display: none; }
.cc { position: fixed; left: 0; right: 0; bottom: 0; z-index: 60; background: var(--paper); color: var(--ink); border-top: 3px solid var(--ink); padding: 1rem max(16px, env(safe-area-inset-right, 0px)) calc(1rem + env(safe-area-inset-bottom, 0px)) max(16px, env(safe-area-inset-left, 0px)); }
.cc-in { max-width: 36rem; margin-inline: auto; display: grid; gap: .7rem; }
.cc p { font-size: .875rem; line-height: 1.45; }
.cc-btns { display: grid; grid-template-columns: 1fr 1fr; gap: .6rem; }
.cc .btn { min-height: 2.8rem; padding: .5rem 1rem; font-size: 1rem; box-shadow: none; }
.cc .btn-ghost { background: transparent; color: var(--ink); }
.after .promo { display: none !important; }
@media (min-width: 56rem) { body { padding-bottom: 0; } .stick { display: none; } }
@media (prefers-reduced-motion: reduce) { html { scroll-behavior: auto; } *, *::before, *::after { animation: none !important; transition: none !important; } }
""".strip()

EYE = ('<svg class="eye" viewBox="0 0 60 24" aria-hidden="true" focusable="false"><path d="M2 12 C14 1 46 1 58 12 C46 23 14 23 2 12Z" fill="none" stroke="#0B0B0B" stroke-width="2"/>'
       '<circle cx="30" cy="12" r="6.5" fill="#0B0B0B"/><circle cx="32" cy="10" r="1.8" fill="#ECEAE4"/></svg>')


def build():
    clock = A.clock()
    moves = "\n".join(
        '      <li class="move"><div class="hd"><span class="mono">%s</span></div>%s<h3>%s</h3><p class="mono">%s</p></li>' % (
            lv, pic(img, 720, 960, alt), name, spec) for img, name, spec, lv, alt in A.MOVES)
    panels = ""
    for lv, blocks in A.LVL.items():
        items = ""
        for title, note, rows in blocks:
            li = "".join("<li><span>%s</span><span>%s</span></li>" % r for r in rows)
            items += '<li class="block"><div class="block-h"><div><h3>%s</h3><p>%s</p></div></div><ul>%s</ul></li>' % (title, note, li)
        panels += '    <ol class="blocks" data-panel="%s"%s>%s</ol>\n' % (lv, "" if lv == "1" else " hidden", items)
    weeks = ""
    for name, plan in A.SPLITS:
        cells = "".join('<li class="%s"><span class="d">%s</span><span class="w">%s</span></li>' % (
            "arm" if w == "ARM" else ("off" if w == "–" else ""), d, w) for d, w in zip(A.DAYS, plan))
        weeks += '<div class="week"><h3>%s</h3><ul class="days">%s</ul></div>' % (name, cells)
    wall = "\n".join(
        '      <figure>%s<figcaption><b>%s</b><span class="mono">Klientas</span></figcaption></figure>' % (pic(f, w, h, alt), cap, ) for f, w, h, cap, alt in CLIENTS)
    faq = "\n".join('      <details><summary>%s</summary><p>%s</p></details>' % q for q in A.FAQ)
    tick = "".join("<span>%s</span>" % t for t in ("No days off", "Heavy curls", "Max pump", "Supersetai", "Insane mode", "Arm day"))
    buy = lambda pos, label="Gauti INSANE ARM DAY", cls="": '<a class="btn%s" href="@@BUY@@" data-ev="buy" data-pos="%s">%s <span class="arr" aria-hidden="true">→</span></a>' % (cls, pos, label)

    rep = {
        "@@FONTS@@": A.FONTS, "@@CSS@@": CSS, "@@MOVES@@": moves, "@@PANELS@@": panels.rstrip(), "@@WEEKS@@": weeks, "@@WALL@@": wall, "@@FAQ@@": faq,
        "@@TICK@@": tick, "@@CLOCK@@": clock, "@@EYE@@": EYE, "@@BC1@@": barcode(3), "@@BC2@@": barcode(11), "@@BC3@@": barcode(21),
        "@@BUY_HERO@@": buy("hero"), "@@BUY_PRICE@@": buy("price"), "@@BUY_LAST@@": buy("last"),
        "@@BUY_STICK@@": '<a class="btn" href="@@BUY@@" data-ev="buy" data-pos="stick">Gauti</a>',
        "@@P_2012@@": pic("y2012", 450, 900, "Lukas 2012 metais, 60 kg, paauglys su marškinėliais"),
        "@@P_PRO@@": pic("pro", 720, 960, "Lukas scenoje su IFBB Pro kortele 2026 metais"),
        "@@P_GYM@@": pic("gym", 720, 900, "Lukas sporto salėje rodo nugaros ir rankų raumenis"),
        "@@P_COACH@@": pic("coach", 519, 649, "Lukas taiso kliento pozą"),
        "@@P_G63@@": pic("g63", 720, 900, "Lukas sėdi su hanteliais prie automobilio"),
        "@@P_HANG@@": pic("hang", 720, 960, "Lukas kabo ant skersinio"),
        "@@P_YELL@@": pic("yell", 720, 960, "Lukas po serijos šaukia iš jėgos"),
        "@@CONSENT@@": A._b.consent_script(),
        "@@SCRIPT@@": A.SCRIPT.replace("@@END@@", A.END).replace("@@PROMO@@", str(A.PROMO)).replace("@@REGULAR@@", str(A.REGULAR)),
    }
    html = HTML
    for k, v in rep.items():
        assert k in html, k
        html = html.replace(k, v)
    for k, v in {"@@BUY@@": BUY, "@@PROMO@@": str(A.PROMO), "@@REGULAR@@": str(A.REGULAR), "@@IOS@@": A.IOS, "@@ANDROID@@": A.ANDROID}.items():
        assert k in html, k
        html = html.replace(k, v)
    left = re.findall(r"@@[A-Z0-9_]+@@", html)
    assert not left, left
    A._b.write("arm-day-bw/index.html", html)


HTML = r"""<!doctype html>
<html lang="lt">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>INSANE ARM DAY: Luko rankų treniruotė | Insane Coaching</title>
<meta name="robots" content="noindex, nofollow">
<meta name="description" content="Luko Smagurausko rankų treniruotė, kurią pridedi prie savo savaitės plano. Kalėdinė kaina @@PROMO@@ € iki gruodžio 23 d.">
<meta property="og:title" content="INSANE ARM DAY: rankų treniruotė su Luku">
<meta property="og:image" content="https://insanecoaching.com/img/arm/og.jpg">
<meta name="theme-color" content="#ECEAE4">
<link rel="icon" href="../favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="../apple-touch-icon.png">
<link rel="preload" href="../fonts/barlow-condensed-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="../img/bw/hero-poster.jpg" as="image" fetchpriority="high">
<script>window.dataLayer = window.dataLayer || [];</script>
<style>
@@FONTS@@
@@CSS@@
</style>
</head>
<body>
<p class="ribbon mono promo">Kalėdinė kaina @@PROMO@@ € vietoj @@REGULAR@@ € · iki gruodžio 23 d.</p>
<header class="top">
  <div class="wrap">
    <a class="brand" href="../#lt" aria-label="Insane Coaching, pagrindinis puslapis"><b>INSANE®</b><span class="mono">Coaching<br>Lukas Smagurauskas</span></a>
    @@BC1@@
    <nav class="mono"><a href="../planai/">Visi planai</a></nav>
  </div>
</header>
<main>
<section class="hero" aria-labelledby="h1">
  <div class="wrap">
    <div class="virtues mono"><p>Pride<br>Discipline<br>Pump</p>@@EYE@@<p>Drop 001<br>Arm day<br>LVL 1 / LVL 2</p></div>
    <h1 id="h1" class="giant"><span class="vh">INSANE ARM DAY</span><span aria-hidden="true">Ins<span class="o">a</span>ne</span></h1>
    <div class="hero-grid">
      <figure class="shot">
        <div class="frame">
          <video autoplay muted loop playsinline preload="metadata" poster="../img/bw/hero-poster.jpg" width="720" height="900" aria-label="Lukas daro bicepso lenkimus su trosu"><source src="../img/bw/hero.mp4" type="video/mp4"></video>
          <span class="dots" aria-hidden="true"></span>
        </div>
        <figcaption class="lab mono">Arm day · 21 reps</figcaption>
        <p class="note hand" aria-hidden="true">jausk raumenį.</p>
        <p class="vert mono" aria-hidden="true">Bicepsas × tricepsas — Lukas Smagurauskas — IFBB Pro</p>
      </figure>
      <div class="copy">
        <p class="mono">Rankų treniruotė · 8 savaitės · 2 lygiai</p>
        <h2 style="font-size:clamp(3.2rem,13vw,6rem)">Arm day</h2>
        <p class="sub">Viena treniruotė per savaitę prie tavo plano. Sunkūs lenkimai jėgai, bicepso ir tricepso supersetai pumpui, presas pradžioje.</p>
        <div class="deal">
          <div class="deal-row"><span class="now"><span class="p-now">@@PROMO@@</span> €</span><s class="promo"><span class="vh">vietoj </span>@@REGULAR@@ €</s><span class="tag mono promo">Iki 12-23</span></div>
          @@CLOCK@@
          @@BUY_HERO@@
          <small>Vienkartinis mokėjimas, prieiga visam laikui. Programa iškart atsiranda programėlėje.</small>
        </div>
      </div>
    </div>
  </div>
</section>
<div class="ticker" aria-hidden="true"><p>@@TICK@@@@TICK@@</p></div>

<section class="sec" aria-labelledby="kas-h">
  <div class="wrap">
    <div class="kick mono"><span>001 — Kas tai</span><span>Insane mode</span></div>
    <h2 id="kas-h">Ką reiškia insane mode?</h2>
    <div class="mani">
      <div><b>Sunku</b><p>Du sunkūs pratimai be supersetų: 4 serijos po 6–8, 1 kartojimas atsargoje.</p></div>
      <div><b>Pump</b><p>Bicepso ir tricepso supersetai be poilsio tarp pratimų, finišas iki „nebetelpa į rankoves“.</p></div>
      <div><b>Kas savaitę</b><p>+2,5 kg arba +1 kartojimas. 8 savaitės, du lygiai, viena diena per savaitę.</p></div>
    </div>
  </div>
</section>

<section class="sec" aria-labelledby="ist-h">
  <div class="wrap">
    <div class="kick mono"><span>002 — Istorija</span><span>2012 → 2026</span></div>
    <h2 id="ist-h">Iš 60 kg į IFBB Pro</h2>
    <div class="origin">
      <figure class="yr">@@P_2012@@<span class="big" aria-hidden="true">2012</span><p class="mono">60 kg. Paauglys su svajone.</p></figure>
      <p class="arrow" aria-hidden="true">→</p>
      <figure class="yr">@@P_PRO@@<span class="big" aria-hidden="true">2026</span><p class="mono">IFBB Pro kortelė, Marakešas.</p></figure>
      <div class="story">
        <p class="hand">Niekas nebuvo duota.</p>
        <p>Pradėjau nuo 60 kg. Po 14 metų salėje ir beveik 12 metų darbo treneriu laimėjau IFBB Pro kortelę. Rankų treniruotę sudariau iš to, ką pats darau ir ką duodu savo klientams.</p>
        @@BC2@@
      </div>
    </div>
  </div>
</section>

<section class="sec" aria-labelledby="drop-h">
  <div class="wrap">
    <div class="kick mono"><span>003 — Salėje</span><span>6 iš 21 pratimo</span></div>
    <h2 id="drop-h">Kas laukia salėje</h2>
    <p class="lead-in">Prie kiekvieno pratimo yra video, kuriame rodau techniką, ir paaiškinimas, kur turi jausti.</p>
    <ul class="grid6">
@@MOVES@@
    </ul>
  </div>
</section>

<section class="sec dark" aria-labelledby="res-h">
  <div class="wrap">
    <div class="kick mono"><span>004 — Rezultatai</span><span>3 000+</span></div>
    <h2 id="res-h">3 000+ pokyčių</h2>
    <p class="lead-in">Mano klientų nuotraukos prieš ir po. Su visais dirbau asmeniškai: treniruotės, mityba, savaitinė priežiūra.</p>
    <div class="wall">
@@WALL@@
    </div>
    <p class="disclaim mono">Tai 1:1 koučingo ir iššūkio klientų rezultatai, ne vien šios rankų programos. Kiekvieno rezultatas priklauso nuo pradžios taško, mitybos ir darbo.</p>
  </div>
</section>

<section class="sec" aria-labelledby="plan-h">
  <div class="wrap">
    <div class="kick mono"><span>005 — Treniruotė</span><span>~55 min.</span></div>
    <h2 id="plan-h">Visa treniruotė</h2>
    <p class="lead-in">Daroma iš eilės, nuo preso iki finišo.</p>
    <div class="plan-tabs" role="group" aria-label="Lygis">
      <button type="button" data-lvl="1" aria-pressed="true">LVL 1<small>1–4 sav.</small></button>
      <button type="button" data-lvl="2" aria-pressed="false">LVL 2<small>5–8 sav.</small></button>
    </div>
@@PANELS@@
  </div>
</section>

<section class="sec" aria-labelledby="split-h">
  <div class="wrap">
    <div class="kick mono"><span>006 — Savaitė</span><span>1× per savaitę</span></div>
    <h2 id="split-h">Kur įsidėti savaitėje</h2>
    <div class="weeks">@@WEEKS@@</div>
    <p class="rule">Rankų dienos nedaryk dieną prieš krūtinės ar nugaros treniruotę. Jei rankas jau treniruoji su krūtine ar nugara, tą dieną palik po 1–2 pratimus rankoms.</p>
  </div>
</section>

<section class="sec about" aria-labelledby="about-h">
  <div class="wrap">
    <div class="kick mono"><span>007 — Treneris</span><span>Vilnius · Vancouver</span></div>
    <div class="about-grid">
      <div class="collage"><span class="a">@@P_GYM@@</span><span class="b">@@P_COACH@@</span><span class="c">@@P_HANG@@</span><span class="d">@@P_G63@@</span></div>
      <div>
        <h3 id="about-h">Lukas Smagurauskas</h3>
        <ul class="facts">
          <li><b>IFBB Pro</b><span>profesionalo kortelė, 2026 m. lapkritis</span></li>
          <li><b>11 m.</b><span>dirbu treneriu</span></li>
          <li><b>3 000+</b><span>klientų transformacijų</span></li>
          <li><b>2 m.</b><span>Vankuveryje, Kanadoje: sporto klubo asistentas vadovas ir treneris</span></li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="sec" id="kaina" aria-labelledby="kaina-h">
  <div class="wrap">
    <div class="kick mono"><span>008 — Pasiūlymas</span>@@BC3@@</div>
    <h2 id="kaina-h">Ką gauni</h2>
    <div class="offer-grid">
      <ul class="incl">
        <li><span><b>2 lygiai:</b> LVL 1 (1–4 sav.) ir LVL 2 (5–8 sav.)</span></li>
        <li><span><b>Video prie kiekvieno pratimo</b> su mano technika</span></li>
        <li><span><b>Prie sunkių pratimų:</b> apšilimo serijos, technika, dažnos klaidos ir kuo pakeisti aparatą</span></li>
        <li><span><b>Presas apšilimui</b> kiekvienos treniruotės pradžioje</span></li>
        <li><span><b>Progresija:</b> kada didinti svorį ir kartojimus</span></li>
        <li><span><b>Viskas programėlėje</b> „Insane Coaching PRO“: žymi svorius ir kartojimus</span></li>
      </ul>
      <div class="price">
        <p class="head mono"><span>Insane arm day</span><span class="promo">Kalėdinė kaina</span></p>
        <div class="row"><span class="now"><span class="p-now">@@PROMO@@</span> €</span><s class="promo"><span class="vh">vietoj </span>@@REGULAR@@ €</s></div>
        @@CLOCK@@
        @@BUY_PRICE@@
        <small>Vienkartinis mokėjimas kortele, prieiga visam laikui. Prieš apmokant susikursi paskyrą, ja prisijungsi programėlėje.</small>
        <div class="stores"><a class="mono" href="@@IOS@@" target="_blank" rel="noopener">App Store</a><a class="mono" href="@@ANDROID@@" target="_blank" rel="noopener">Google Play</a></div>
      </div>
    </div>
  </div>
</section>

<section class="sec" aria-labelledby="duk-h">
  <div class="wrap">
    <div class="kick mono"><span>009 — Klausimai</span><span>DUK</span></div>
    <h2 id="duk-h">Dažni klausimai</h2>
    <div class="faq">
@@FAQ@@
    </div>
  </div>
</section>

<section class="sec last" aria-labelledby="last-h">
  <div class="wrap last-grid">
    @@P_YELL@@
    <div class="copy">
      <p class="hand">be calm. lift heavy.</p>
      <h2 id="last-h">No excuses</h2>
      <p>Viena treniruotė per savaitę, 8 savaitės, du lygiai. Pradėk šią savaitę.</p>
      @@BUY_LAST@@
    </div>
  </div>
</section>
</main>
<footer class="foot">
  <div class="wrap">
    <p><b>Insane Coaching, UAB</b><br>Įmonės kodas 305858689<br>Vilnius, Lietuva</p>
    <p class="links"><a href="../planai/">Visi planai</a><a href="../privatumas/#lt">Privatumas</a><button type="button" id="cc-again">Slapukai</button></p>
  </div>
</footer>
<div class="stick off"><span><b><span class="p-now">@@PROMO@@</span> €<s class="promo">@@REGULAR@@ €</s></b></span>@@BUY_STICK@@</div>
<div class="cc" id="cc" role="region" aria-label="Slapukai" hidden>
  <div class="cc-in">
    <p><b>Slapukai.</b> Analitikos ir reklamos slapukus (Google, Meta) įjungiu tik tau sutikus. <a href="../privatumas/#lt">Privatumas</a></p>
    <div class="cc-btns"><button type="button" class="btn btn-ghost" id="cc-no">Tik būtini</button><button type="button" class="btn" id="cc-yes">Sutinku</button></div>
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
