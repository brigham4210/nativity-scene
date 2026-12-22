# The Nativity

An interactive 3D nativity scene built with [three.js](https://threejs.org): a wooden stable at night under the Star of Bethlehem, with Mary, Joseph and the child in the manger, an ox and donkey, shepherds and their flock by a campfire, three magi with a camel, and an angel overhead.

**Live:** https://brigham4210.github.io/nativity-scene/

## Controls

- Drag to orbit, scroll or pinch to zoom
- Buttons (or keys 1–5) jump to Stable, Manger, Shepherds, Magi and Star views
- "Drift" toggles slow auto-rotation

The people, animals, stable, town, palms, rocks and sky are free CC0 models and photos; the star, lighting and poses are done in code.

## Credits

- Figures and animals: free models from [Mint.gg](https://mint.gg/free-3d-models), CC0 1.0. Files in `models/mint/`.
- Sky: "Dikhololo Night" by Greg Zaal, [Poly Haven](https://polyhaven.com/a/dikhololo_night), CC0 1.0.
- Rocks: "Namaqualand Boulder 02", [Poly Haven](https://polyhaven.com/a/namaqualand_boulder_02), CC0 1.0.
- Ground: "Dry Ground Rocks" by Rob Tuytel, [Poly Haven](https://polyhaven.com/a/dry_ground_rocks), CC0 1.0. Files in `models/ground/`.

## Running it locally

Double-click `index.html` to open it straight from the folder (an internet connection is still needed, since three.js loads from a CDN). Browsers block a local page from fetching the `.glb` files, so in that case the page reads packed copies from `models/packed/`. After adding or changing a model, shrink its textures and rebuild the packed copies:

```bash
python3 tools/shrink-textures.py
```


```bash
python3 tools/pack-offline.py
```

Served from a web address (like GitHub Pages), the page loads the `.glb` files directly. There's no build step.
