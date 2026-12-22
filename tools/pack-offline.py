#!/usr/bin/env python3
"""Pack the models, textures and sky into .js files under models/packed/.

Browsers refuse to let a page opened from a file (double-clicked index.html)
fetch other files, but they do let it run <script> files. index.html loads
these packed copies only when opened that way. Run this again after adding
or changing a model:  python3 tools/pack-offline.py

Keys match how index.html asks for each file (paths relative to models/):
  mint/<name>.glb     -> key "mint/<name>"            raw base64 bytes
  <dir>/<file>.jpg    -> key "<dir>/<file>.jpg"       data: URL
  <dir>/<file>.hdr    -> key "<dir>/<file>.hdr"       raw base64 bytes
  <dir>/<file>.gltf   -> key "<dir>/<file>.gltf"      base64 of the glTF JSON, with its
                         buffers and images embedded as data: URIs
Files a .gltf uses (its .bin and textures) are folded into it, not packed alone.
"""
import base64, json, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
models = root / 'models'
out = models / 'packed'
b64 = lambda data: base64.b64encode(data).decode()
MIME = {'.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png'}


def embedded_gltf(path):
    doc = json.loads(path.read_text())
    used = set()
    for buf in doc.get('buffers', []):
        src = path.parent / buf['uri']
        used.add(src.resolve())
        buf['uri'] = 'data:application/octet-stream;base64,' + b64(src.read_bytes())
    for img in doc.get('images', []):
        if 'uri' in img and not img['uri'].startswith('data:'):
            src = path.parent / img['uri']
            used.add(src.resolve())
            img['uri'] = f"data:{MIME.get(src.suffix.lower(), 'application/octet-stream')};base64," + b64(src.read_bytes())
    return json.dumps(doc, separators=(',', ':')), used


files = sorted(p for p in models.rglob('*') if p.is_file() and out not in p.parents and p.suffix.lower() != '.md')
folded = set()
jobs = []
for p in files:
    if p.suffix.lower() == '.gltf':
        text, used = embedded_gltf(p)
        folded |= used
        jobs.append((p.relative_to(models).as_posix(), b64(text.encode())))
for p in files:
    rel, ext = p.relative_to(models).as_posix(), p.suffix.lower()
    if p.resolve() in folded or ext in ('.gltf', '.bin'):
        continue
    if ext == '.glb':
        jobs.append((rel[:-4], b64(p.read_bytes())))
    elif ext in MIME:
        jobs.append((rel, f'data:{MIME[ext]};base64,' + b64(p.read_bytes())))
    elif ext == '.hdr':
        jobs.append((rel, b64(p.read_bytes())))

for key, data in jobs:
    dest = out / (key + '.js')
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(f'(window.PACKED ||= {{}})[{json.dumps(key)}] = {json.dumps(data)};\n')
    print(f'{key}: {dest.stat().st_size / 1048576:.1f} MB')
