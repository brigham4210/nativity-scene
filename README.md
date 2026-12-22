# The Nativity

An interactive 3D nativity scene built with [three.js](https://threejs.org): a wooden stable at night under the Star of Bethlehem, with Mary, Joseph and the child in the manger, an ox and donkey, shepherds and their flock by a campfire, three magi with a camel, and an angel overhead.

**Live:** https://brigham4210.github.io/nativity-scene/

## Controls

- Drag to orbit, scroll or pinch to zoom
- Buttons (or keys 1–5) jump to Stable, Manger, Shepherds, Magi and Star views
- "Drift" toggles slow auto-rotation

Figures are sculpted procedurally in code (faces, hands, draped robes); no model files are needed.

It's a single `index.html` with no build step; three.js loads from a CDN. Open it through any web server to run it locally.
