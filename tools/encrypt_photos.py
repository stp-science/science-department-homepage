"""Encrypt enrichment photos for the Enrichment page carousel.

The site is public on GitHub Pages, so student photos are never published as plain images.
Each photo is resized (longest side 1600 px), stripped of EXIF/GPS data, and encrypted with
AES-256-GCM. Only signed-in staff can read the key (Firestore settings/photoKey), so only they
can decrypt and see the photos.

Usage:
  PHOTO_KEY=<base64url key> python3 tools/encrypt_photos.py <photo dir> <meta.json>

<photo dir> holds <driveFileId>.jpg files. <meta.json> is a list of
  {"id": driveFileId, "album": "Science Fair 2026", "sub": "Prizegiving", "taken": "2026-09-10T18:44+12:00"}
Writes photos/<name>.bin (12-byte IV + ciphertext) and drive-photos.json, and deletes .bin files
for photos no longer listed. File names are an HMAC of the Drive id, so they reveal nothing and
stay the same from week to week.
"""
import base64, datetime as dt, hashlib, hmac, io, json, os, secrets, sys
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from PIL import Image, ImageOps

FOLDER = "1dbzY7Mi8x-kotG2uhIC1nXDKZwGB-fVD"


def main(src, meta_path):
    raw = os.environ["PHOTO_KEY"].strip()
    key = base64.urlsafe_b64decode(raw + "=" * (-len(raw) % 4))
    assert len(key) == 32, "PHOTO_KEY must be 32 bytes"
    meta = json.load(open(meta_path))
    os.makedirs("photos", exist_ok=True)
    items, keep = [], set()
    for m in meta:
        name = hmac.new(key, m["id"].encode(), hashlib.sha256).hexdigest()[:20]
        out = f"photos/{name}.bin"
        keep.add(out)
        if not os.path.exists(out):
            im = ImageOps.exif_transpose(Image.open(os.path.join(src, m["id"] + ".jpg"))).convert("RGB")
            im.thumbnail((1600, 1600))
            buf = io.BytesIO()
            im.save(buf, "JPEG", quality=78, optimize=True, progressive=True)  # no exif= : metadata dropped
            iv = secrets.token_bytes(12)
            open(out, "wb").write(iv + AESGCM(key).encrypt(iv, buf.getvalue(), None))
        items.append({"file": out, "album": m.get("album", ""), "sub": m.get("sub", ""), "date": m["taken"][:10], "taken": m["taken"]})
    for f in os.listdir("photos"):
        p = f"photos/{f}"
        if p.endswith(".bin") and p not in keep:
            os.remove(p)
    items.sort(key=lambda x: x["taken"], reverse=True)
    json.dump({"updated": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "folder": FOLDER, "items": items},
              open("drive-photos.json", "w"), indent=1)
    print(f"ok: {len(items)} photos")


if __name__ == "__main__":
    main(*sys.argv[1:3])
