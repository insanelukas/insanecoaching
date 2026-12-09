#!/usr/bin/env python3
"""Paulinos sėdmenų programos landingo nuotraukos.

Parsiunčia Luko nurodytas nuotraukas iš jo Google Drive aplanko „paulinos foto“ (vieša nuoroda),
apkarpo, sumažina ir įrašo į img/sedmenys/. Taip pat parsiunčia programos pratimų video miniatiūras.
Paleidžia tik .github/workflows/sedmenys-photos.yml šioje darbinėje šakoje.
"""
import io, json, os, sys, urllib.request
from PIL import Image, ImageDraw, ImageFilter, ImageOps

OUT = "img/sedmenys"
UA = {"User-Agent": "Mozilla/5.0 (insanecoaching site build)"}

# pavadinimas: (Drive failo ID, apkarpymas santykinėmis koordinatėmis l,t,r,b arba None, plotis px)
PHOTOS = {
    "hero":    ("1UfsjwrLE_WnleJLR7c-BV_e6RfuVvjnq", (0.16, 0.145, 1.0, 0.985), 1200),
    "g-back":  ("1-OBMXiLUmcQnssmpUg_XK4mDeZGssfdV", (0.15, 0.14, 1.0, 0.99), 800),
    "g-wall":  ("1WF0u9rJ6KE58siBNkLS21c0BTtwfFzPu", (0.25, 0.29, 0.95, 0.99), 800),
    "g-front": ("1Si2nSBPRCi94iam6EVw0XMgJIdhCODhG", (0.14, 0.20, 0.94, 1.0), 800),
    "g-blue":  ("1jCBT1CK-dpjWgckwXHz8h-Ue6lYbEi8G", None, 800),
    "g-flex":  ("1vR7ohaapRpFwFNTnr2BtFQco8CHnvbQW", None, 800),
    "g-pose":  ("1-jO_dFIewNHZB6-eBhb8g360kDI4gkZv", (0.06, 0.33, 0.72, 0.99), 800),
    "duo":     ("1a-l1CDzv0Dmq5GNtE9bXPHQbgHPU2y9Z", (0.0, 0.32, 1.0, 0.8825), 1200),
    "paulina": ("1BOB4cpU4Sn6z1P1rZ9OVxKLCFU6mE6Lb", (0.25, 0.08, 1.0, 0.783), 900),
    "stage":   ("1UVXjg4R4RUGg6qcMvF8XUNcBACRwQ8aV", (0.08, 0.32, 0.72, 0.92), 800),
    "action":  ("1-fE2NdXvaLqmMtLqoSxsULdARM8jESnw", (0.0, 0.42, 1.0, 0.9825), 1200),
    "face":    ("1W1U1RhYynG3W23TDBVL_K8XvOpHoeTib", None, 800),
    "og":      ("1UfsjwrLE_WnleJLR7c-BV_e6RfuVvjnq", (0.0, 0.20, 1.0, 0.594), 1200),
}

# Fone matomų pašalinių žmonių sritys (šaltinio koordinatėmis): švelniai suliejamos, kad jų nebūtų galima atpažinti.
BLUR = {
    "hero": (0.60, 0.16, 1.0, 0.40),
    "og": (0.60, 0.16, 1.0, 0.40),
    "paulina": (0.26, 0.27, 0.415, 0.46),
}


def blur_region(im, box, radius=14, feather=40):
    w, h = im.size
    l, t, r, b = (round(w * box[0]), round(h * box[1]), round(w * box[2]), round(h * box[3]))
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).rectangle([l, t, r, b], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(feather))
    return Image.composite(im.filter(ImageFilter.GaussianBlur(radius)), im, mask)


VIDEOS = """BE--wBCccJo 2P5t_bWBuTE FbbnnSdOWf4 YoBKzaocIqI ch58oacNtpM nxQm3vT4RAY jqOJmu2ROJk fUpzLUyobps
CdPgAENxDEM pvs0Sze2lxU tEVNNfVQ-ZQ pHrEbw4m-KI o5fpALBhpqg VinYpnumNW4 T7DE3jkxkM0
MGEyXCRpSnc dMNsm77Ir5g hifSbCwth7w 6z5at9CL3R4 NlHBRwjuKho 4Hn4rmSBE78
KXhISnNeYXE XmSj59xBW3o xBVtQwd_6gI LZ35RBQ8CZU""".split()


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.status, r.read()


def save(im, base, quality=82):
    im = im.convert("RGB")
    im.save(base + ".jpg", "JPEG", quality=quality, optimize=True, progressive=True)
    im.save(base + ".webp", "WEBP", quality=78, method=6)
    return os.path.getsize(base + ".jpg"), os.path.getsize(base + ".webp")


def main():
    os.makedirs(OUT + "/v", exist_ok=True)
    report, failed = {}, []
    for name, (fid, box, width) in PHOTOS.items():
        try:
            _, data = get("https://lh3.googleusercontent.com/d/%s=w2400" % fid)
            im = ImageOps.exif_transpose(Image.open(io.BytesIO(data)))
            src = im.size
            if name in BLUR:
                im = blur_region(im.convert("RGB"), BLUR[name])
            if box:
                w, h = im.size
                im = im.crop((round(w * box[0]), round(h * box[1]), round(w * box[2]), round(h * box[3])))
            if im.width > width:
                im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
            j, wp = save(im, "%s/%s" % (OUT, name))
            report[name] = {"src": src, "out": im.size, "jpg": j, "webp": wp}
        except Exception as e:  # noqa
            failed.append(name)
            report[name] = {"error": str(e)[:200]}
    for vid in VIDEOS:
        ok = False
        for variant in ("maxresdefault", "hq720", "sddefault", "hqdefault"):
            try:
                _, data = get("https://i.ytimg.com/vi/%s/%s.jpg" % (vid, variant))
                im = Image.open(io.BytesIO(data))
                if im.width < 320:
                    continue
                w, h = im.size
                if abs(w / h - 16 / 9) > 0.02:  # 4:3 su juodomis juostomis -> 16:9
                    nh = round(w * 9 / 16)
                    im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
                im = im.resize((480, 270), Image.LANCZOS)
                j, wp = save(im, "%s/v/%s" % (OUT, vid), quality=78)
                entry = {"variant": variant, "jpg": j, "webp": wp}
                ok = True
                break
            except Exception as e:  # noqa
                entry = {"error": str(e)[:120]}
        try:
            st, _ = get("https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v=" + vid)
            entry["embed"] = st
        except Exception as e:  # noqa
            entry["embed"] = str(e)[:60]
        report["v/" + vid] = entry
        if not ok:
            failed.append("v/" + vid)
    with open(OUT + "/_report.json", "w") as f:
        json.dump(report, f, indent=1, sort_keys=True)
    print(json.dumps(report, indent=1, sort_keys=True))
    if failed:
        print("FAILED:", failed)
        sys.exit(1)


if __name__ == "__main__":
    main()
