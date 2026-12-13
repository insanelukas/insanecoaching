"""Luko „Instagram story“ peržiūra: nuotraukos ir video keičiasi pačios (2026-12-13).

Naudoja build_planai.py ir build_gifts.py. Failai: img/story/*.mp4 ir *.jpg, img/*.jpg.
Kelias į img perduodamas parametru `up` ("../" arba "../../").
"""

# (tipas, failas nuo img/, užrašas, kiek sekundžių rodyti nuotrauką)
ITEMS = [
    ("img", "reel-1.jpg", "Lapkričio 1&nbsp;d., Marakešas: laimėjau ir gavau IFBB Pro kortelę", 5),
    ("vid", "story/s2.mp4", "Greita bicepso treniruotė: 2 pratimai po 3 ratus", 0),
    ("img", "start-2012.jpg", "2012 metai, 60&nbsp;kg. Nuo čia pradėjau", 4.5),
    ("vid", "story/s1.mp4", "Jei galėčiau rinktis tik vieną pratimą bicepsui", 0),
    ("img", "train-together.jpg", "Su Paulina treniruojamės kartu", 4.5),
    ("vid", "story/s3.mp4", "Krūtinė: lynų suvedimas iš viršaus žemyn", 0),
    ("img", "about-coaching.jpg", "Klientus ruošiu ir varžyboms", 4.5),
    ("img", "lukas-gym.jpg", "11 metų treneriu, 3&nbsp;000+ klientų pokyčių", 4.5),
]

CSS = r"""
.story { position: relative; width: min(100%, 22.5rem); aspect-ratio: 9 / 16; margin-inline: auto; border-radius: 26px; overflow: hidden; background: #000; color: #fff;
  box-shadow: 0 40px 90px rgba(0, 0, 0, .45), 0 0 0 1px rgba(191, 230, 255, .25); user-select: none; -webkit-user-select: none; touch-action: manipulation; }
.story .frm { position: absolute; inset: 0; opacity: 0; transition: opacity .35s ease; }
.story .frm.on { opacity: 1; }
.story .frm img, .story .frm video { width: 100%; height: 100%; object-fit: cover; display: block; }
.story::after { content: ""; position: absolute; inset: 0; pointer-events: none; background: linear-gradient(180deg, rgba(0, 0, 0, .45), transparent 22%, transparent 62%, rgba(0, 0, 0, .7)); }
.story .bars { position: absolute; z-index: 3; top: .7rem; left: .7rem; right: .7rem; display: flex; gap: 4px; }
.story .bars i { flex: 1; height: 3px; border-radius: 3px; background: rgba(255, 255, 255, .35); overflow: hidden; }
.story .bars b { display: block; height: 100%; width: 0; background: #fff; }
.story .who { position: absolute; z-index: 3; top: 1.35rem; left: .8rem; right: 3.2rem; display: flex; align-items: center; gap: .55rem; font-size: .85rem; font-weight: 600; }
.story .who img { width: 2rem; height: 2rem; border-radius: 50%; object-fit: cover; box-shadow: 0 0 0 2px #fff; }
.story .who span { font-weight: 400; opacity: .8; }
.story .cap { position: absolute; z-index: 3; left: 1rem; right: 1rem; bottom: 4.6rem; margin: 0; font-weight: 600; font-size: 1.05rem; line-height: 1.3; text-shadow: 0 1px 8px rgba(0, 0, 0, .6); }
.story .go { position: absolute; z-index: 4; left: 1rem; right: 1rem; bottom: 1rem; display: flex; justify-content: center; align-items: center; min-height: 3rem; border-radius: 999px;
  background: rgba(255, 255, 255, .95); color: #071019; font-weight: 700; text-decoration: none; }
.story .tap { position: absolute; z-index: 2; top: 0; bottom: 5.5rem; width: 40%; border: 0; padding: 0; background: transparent; cursor: pointer; }
.story .tap.prev { left: 0; } .story .tap.next { right: 0; width: 60%; }
.story .tap:focus-visible { outline: 3px solid #BFE6FF; outline-offset: -6px; }
.story .pp { position: absolute; z-index: 4; top: 1.2rem; right: .6rem; width: 2.4rem; height: 2.4rem; border: 0; border-radius: 50%; background: transparent; color: #fff; cursor: pointer; display: grid; place-items: center; }
.story .pp:focus-visible { outline: 3px solid #BFE6FF; }
.story .pp svg { width: 1.1rem; height: 1.1rem; }
"""

PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4.5v15l12-7.5z" fill="currentColor"/></svg>'
PAUSE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.5 4.5h4v15h-4zM13.5 4.5h4v15h-4z" fill="currentColor"/></svg>'


def html(up, cta_href, cta_label, ev_item):
    frames, bars = [], []
    for i, (kind, f, cap, secs) in enumerate(ITEMS):
        if kind == "img":
            media = '<img src="%simg/%s" alt="" loading="lazy" decoding="async">' % (up, f)
        else:
            poster = f.replace(".mp4", ".jpg")
            media = '<video muted playsinline preload="none" poster="%simg/%s"><source src="%simg/%s" type="video/mp4"></video>' % (up, poster, up, f)
        frames.append('<div class="frm%s" data-cap="%s" data-s="%s">%s</div>' % (" on" if i == 0 else "", cap.replace('"', "&quot;"), secs, media))
        bars.append("<i><b></b></i>")
    return ('<div class="story" id="story" role="region" aria-roledescription="istorijos" aria-label="Luko istorijos">'
            + "".join(frames)
            + '<div class="bars" aria-hidden="true">%s</div>' % "".join(bars)
            + '<p class="who"><img src="%simg/avatar.jpg" alt="">insane_lukas <span>IFBB Pro</span></p>' % up
            + '<button class="pp" type="button" aria-label="Sustabdyti">%s</button>' % PAUSE
            + '<button class="tap prev" type="button" aria-label="Ankstesnė"></button><button class="tap next" type="button" aria-label="Kita"></button>'
            + '<p class="cap" aria-live="polite">%s</p>' % ITEMS[0][2]
            + '<a class="go" href="%s" data-ev="program" data-item="%s">%s</a></div>' % (cta_href, ev_item, cta_label))


SCRIPT = r"""(function () {
  /* Istorijos: keičiasi pačios, kai matosi ekrane. Paspaudimas kairėje grįžta, dešinėje eina toliau. */
  var root = document.getElementById("story");
  if (!root) return;
  var fr = [].slice.call(root.querySelectorAll(".frm")), bars = [].slice.call(root.querySelectorAll(".bars b")),
      cap = root.querySelector(".cap"), pp = root.querySelector(".pp"), i = 0, t0 = 0, dur = 4500, raf = 0,
      visible = false, paused = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches, elapsed = 0;
  var PLAY = '@@PLAY@@', PAUSE = '@@PAUSE@@';
  function setPP() { pp.innerHTML = paused ? PLAY : PAUSE; pp.setAttribute("aria-label", paused ? "Leisti" : "Sustabdyti"); }
  function vid() { return fr[i].querySelector("video"); }
  function show(n) {
    var v = vid(); if (v) { v.pause(); }
    i = (n + fr.length) % fr.length; elapsed = 0;
    fr.forEach(function (f, k) { f.classList.toggle("on", k === i); });
    bars.forEach(function (b, k) { b.style.width = k < i ? "100%" : "0"; });
    cap.innerHTML = fr[i].getAttribute("data-cap");
    v = vid();
    dur = (parseFloat(fr[i].getAttribute("data-s")) || 8) * 1000;
    if (v) {
      if (v.preload === "none") { v.preload = "auto"; v.load(); }
      v.currentTime = 0;
      v.onloadedmetadata = function () { if (v.duration) dur = Math.min(v.duration, 9) * 1000; };
      if (v.duration) dur = Math.min(v.duration, 9) * 1000;
      if (!paused && visible) { var p = v.play(); if (p && p.catch) p.catch(function () {}); }
    }
    t0 = performance.now();
    var nx = fr[(i + 1) % fr.length].querySelector("video"); if (nx && nx.preload === "none") { nx.preload = "auto"; nx.load(); }
  }
  function loop(now) {
    raf = requestAnimationFrame(loop);
    if (paused || !visible) { t0 = now - elapsed; return; }
    elapsed = now - t0;
    bars[i].style.width = Math.min(100, elapsed / dur * 100) + "%";
    if (elapsed >= dur) show(i + 1);
  }
  function play(on) {
    var v = vid();
    if (v) { if (on) { var p = v.play(); if (p && p.catch) p.catch(function () {}); } else v.pause(); }
  }
  root.querySelector(".next").addEventListener("click", function () { show(i + 1); });
  root.querySelector(".prev").addEventListener("click", function () { show(i - 1); });
  pp.addEventListener("click", function () { paused = !paused; setPP(); play(!paused && visible); });
  var hold = null, swallow = false;
  root.addEventListener("pointerdown", function (e) { if (e.target.closest(".go, .pp")) return; hold = setTimeout(function () { hold = "held"; paused = true; play(false); }, 280); });
  function release() { if (hold === "held") { paused = false; play(visible); swallow = true; } else clearTimeout(hold); hold = null; }
  root.addEventListener("pointerup", release); root.addEventListener("pointercancel", release);
  root.addEventListener("click", function (e) { if (swallow) { swallow = false; e.stopPropagation(); } }, true);
  if ("IntersectionObserver" in window) {
    new IntersectionObserver(function (es) { visible = es[0].isIntersecting; play(visible && !paused); }, { threshold: .35 }).observe(root);
  } else visible = true;
  document.addEventListener("visibilitychange", function () { if (document.hidden) play(false); else play(visible && !paused); });
  setPP(); show(0); raf = requestAnimationFrame(loop);
})();"""


def script():
    return SCRIPT.replace("@@PLAY@@", PLAY).replace("@@PAUSE@@", PAUSE)
