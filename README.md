# The Nativity

An interactive 3D nativity scene built with [three.js](https://threejs.org): a wooden stable at night under the Star of Bethlehem, with Mary, Joseph and the child in the manger, an ox and donkey, shepherds and their flock by a campfire, three magi with a camel, and an angel overhead.

**Live:** https://brigham4210.github.io/nativity-scene/

## Controls

- Drag to orbit, scroll or pinch to zoom
- Buttons (or keys 1–5) jump to Stable, Manger, Shepherds, Magi and Star views
- "Drift" toggles slow auto-rotation

The people and animals are free CC0 models; the stable, manger, sky, star and lighting are built in code.

## Credits

- Figures and animals: free models from [Mint.gg](https://mint.gg/free-3d-models), CC0 1.0. Files in `models/mint/`.
- Ground: "Dry Ground Rocks" by Rob Tuytel, [Poly Haven](https://polyhaven.com/a/dry_ground_rocks), CC0 1.0. Files in `models/ground/`.

It's one `index.html` (plus the `models/` folder) with no build step; three.js loads from a CDN. Open it through any web server to run it locally.
