#!/usr/bin/env python3
"""Shrink the textures embedded in models/mint/*.glb, in place.

Each downloaded model carries three 2048 px textures (colour, roughness/metal,
normal). Twenty of them need about 1.3 GB of graphics memory, which crashes
phones and smaller computers. This re-encodes each texture at the size the
model needs on screen, and rewrites the .glb with the new images.

  python3 tools/shrink-textures.py      (then: python3 tools/pack-offline.py)

Sizes are the longest side in pixels; COLOUR applies to the base-colour map,
OTHER to the rest. A model not listed uses DEFAULT. Never enlarges.
"""
import io, json, pathlib, struct
from PIL import Image

DEFAULT = (1024, 1024)
SIZES = {
    # seen up close in the Manger view
    'palestinian-woman-in-embroidered-dress': (2048, 1024),
    'shepherd-character': (2048, 1024),
    'realistic-newborn-baby': (2048, 1024),
    # far off: the town and the palms
    'desert-adobe-house': (512, 512),
    'traditional-arabic-house': (512, 512),
    'egyptian-village-house': (512, 512),
    'date-palm-tree': (1024, 512),
    'palm-tree-cluster': (1024, 512),
}

root = pathlib.Path(__file__).resolve().parent.parent


def pad4(b, fill=b'\0'):
    return b + fill * (-len(b) % 4)


def shrink(path):
    data = path.read_bytes()
    json_len = struct.unpack_from('<I', data, 12)[0]
    doc = json.loads(data[20:20 + json_len])
    bin_start = 20 + json_len + 8
    blob = data[bin_start:bin_start + struct.unpack_from('<I', data, 20 + json_len)[0]]

    colour = set()
    for mat in doc.get('materials', []):
        tex = mat.get('pbrMetallicRoughness', {}).get('baseColorTexture')
        if tex is not None:
            colour.add(doc['textures'][tex['index']]['source'])
    col_px, other_px = SIZES.get(path.stem, DEFAULT)
    new_views = {}
    for i, img in enumerate(doc.get('images', [])):
        if 'bufferView' not in img:
            continue
        bv = doc['bufferViews'][img['bufferView']]
        raw = blob[bv.get('byteOffset', 0):bv.get('byteOffset', 0) + bv['byteLength']]
        im = Image.open(io.BytesIO(raw))
        limit = col_px if i in colour else other_px
        if max(im.size) <= limit:
            continue
        k = limit / max(im.size)
        im = im.convert('RGB').resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
        out = io.BytesIO()
        im.save(out, 'JPEG', quality=88)
        img['mimeType'] = 'image/jpeg'
        new_views[img['bufferView']] = out.getvalue()
    if not new_views:
        return 0
    # rebuild the binary chunk with every buffer view laid out again
    parts, offset = [], 0
    for idx, bv in enumerate(doc['bufferViews']):
        chunk = new_views.get(idx) or blob[bv.get('byteOffset', 0):bv.get('byteOffset', 0) + bv['byteLength']]
        bv['byteOffset'], bv['byteLength'] = offset, len(chunk)
        chunk = pad4(chunk)
        parts.append(chunk)
        offset += len(chunk)
    new_bin = b''.join(parts)
    doc['buffers'][0]['byteLength'] = len(new_bin)
    js = pad4(json.dumps(doc, separators=(',', ':')).encode(), b' ')
    body = struct.pack('<II', len(js), 0x4E4F534A) + js + struct.pack('<II', len(new_bin), 0x004E4942) + new_bin
    path.write_bytes(struct.pack('<III', 0x46546C67, 2, 12 + len(body)) + body)
    return len(data) - path.stat().st_size


for glb in sorted((root / 'models' / 'mint').glob('*.glb')):
    saved = shrink(glb)
    print(f'{glb.stem}: {glb.stat().st_size / 1048576:.1f} MB' + (f' (saved {saved / 1048576:.1f} MB)' if saved else ' (unchanged)'))
