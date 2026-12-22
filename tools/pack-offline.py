#!/usr/bin/env python3
"""Pack the models and ground textures into .js files under models/packed/.

Browsers refuse to let a page opened from a file (double-clicked index.html)
fetch other files, but they do let it run <script> files. index.html loads
these packed copies only when opened that way. Run this again after adding
or changing a model:  python3 tools/pack-offline.py
"""
import base64, json, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
out = root / 'models' / 'packed'
jobs = [(p, 'mint/' + p.stem, None) for p in sorted((root / 'models' / 'mint').glob('*.glb'))]
jobs += [(p, 'ground/' + p.name, 'image/jpeg') for p in sorted((root / 'models' / 'ground').glob('*.jpg'))]
for src, key, mime in jobs:
    data = base64.b64encode(src.read_bytes()).decode()
    if mime:
        data = f'data:{mime};base64,' + data
    dest = out / (key + '.js')
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(f'(window.PACKED ||= {{}})[{json.dumps(key)}] = {json.dumps(data)};\n')
    print(f'{key}: {dest.stat().st_size / 1048576:.1f} MB')
