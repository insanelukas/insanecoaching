"""Bendros linijinės ikonos visiems puslapiams (24×24, stroke = currentColor)."""

_P = {
    "medal": '<path d="M8 3l2.4 5.2M16 3l-2.4 5.2"/><circle cx="12" cy="14.5" r="6"/><path d="M12 11.3l1 2 2.2.3-1.6 1.6.4 2.2-2-1.1-2 1.1.4-2.2-1.6-1.6 2.2-.3z"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.2 2"/>',
    "people": '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><circle cx="17.2" cy="9" r="2.4"/><path d="M16.2 14.2c2.7.3 4.8 2.7 4.8 5.8"/>',
    "phone": '<rect x="7" y="2.5" width="10" height="19" rx="2.6"/><path d="M11 18.3h2"/>',
    "play": '<circle cx="12" cy="12" r="9"/><path d="M10.2 8.4l5.4 3.6-5.4 3.6z"/>',
    "chart": '<path d="M4 4.5V19.5H20"/><path d="M7.5 15l3.5-4 3 2.4L19 8"/>',
    "check": '<rect x="4" y="4" width="16" height="16" rx="3.5"/><path d="M8.4 12.2l2.5 2.5 4.8-5.2"/>',
    "trophy": '<path d="M8 4h8v5a4 4 0 01-8 0z"/><path d="M8 6H5a3 3 0 003 4M16 6h3a3 3 0 01-3 4M12 13v4M8.5 20h7M10 17h4"/>',
    "heart": '<path d="M12 20s-7.5-4.6-7.5-10.2A4.2 4.2 0 0112 7.3a4.2 4.2 0 017.5 2.5C19.500 15.4 12 20 12 20z"/><path d="M7.5 12.2h2.2l1.3-2.3 2 4.4 1.2-2.1h2.3"/>',
    "fork": '<path d="M7 3v18M4.8 3v4.2a2.2 2.2 0 004.4 0V3M16.5 3c-1.9 1.2-3 3.400-3 6.300V12h3zM16.5 12v9"/>',
    "chat": '<path d="M5 5h14a2 2 0 012 2v8a2 2 0 01-2 2h-7l-5 4v-4H5a2 2 0 01-2-2V7a2 2 0 012-2z"/><path d="M8 10.500h8M8 13.500h5"/>',
    "calendar": '<rect x="3.5" y="5" width="17" height="15.500" rx="2.6"/><path d="M8 3v4M16 3v4M3.500 10h17"/>',
    "dumbbell": '<path d="M3 10v4M6 7v10M18 7v10M21 10v4M6 12h12"/>',
    "steps": '<path d="M4 19h4.500v-4.500H13V10h4.500V5.500H21"/>',
    "gift": '<rect x="4" y="9.500" width="16" height="10.500" rx="1.800"/><path d="M3 9.500h18M12 9.500V20M12 9.500C10.500 5.500 6 5.300 6.800 8c.400 1.200 3.200 1.500 5.200 1.500zm0 0C13.500 5.500 18 5.300 17.200 8c-.400 1.200-3.200 1.500-5.200 1.500z"/>',
    "bolt": '<path d="M13 3L5 13.500h6L10 21l8.500-11h-6z"/>',
    "home": '<path d="M4 11l8-6.500 8 6.500V20h-5v-5.500h-6V20H4z"/>',
    "infinity": '<path d="M12 12c-1.800-2.600-3.300-4-5.200-4a4 4 0 000 8c1.900 0 3.400-1.400 5.200-4zm0 0c1.800 2.600 3.300 4 5.200 4a4 4 0 000-8c-1.900 0-3.400 1.400-5.200 4z"/>',
}


def ic(name, cls="ic"):
    """Grąžina dekoratyvią SVG ikoną."""
    return ('<svg class="%s" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" '
            'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % (cls, _P[name]))


AUTH = (
    ("medal", "IFBB PRO", "Lukas Smagurauskas"),
    ("clock", "11+ metų", "trenerio patirties"),
    ("people", "3&nbsp;000+", "transformacijų"),
)


def auth_html(cls="auth", label="Kas sudarė programą"):
    """Autoriteto juosta: IFBB PRO, 11+ metų, 3 000+."""
    items = "".join('<li>%s<b>%s</b><span>%s</span></li>' % (ic(i), b, s) for i, b, s in AUTH)
    return '<ul class="%s" aria-label="%s">%s</ul>' % (cls, label, items)


def expand(html):
    """Šablone pakeičia {{ic:pavadinimas}} ir {{auth}}."""
    import re
    html = re.sub(r"\{\{ic:([a-z]+)\}\}", lambda m: ic(m.group(1)), html)
    return html.replace("{{auth}}", auth_html())
