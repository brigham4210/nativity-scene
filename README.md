# The Nativity

An interactive 3D nativity scene built with [three.js](https://threejs.org): a wooden stable at night under the Star of Bethlehem, with Mary, Joseph and the child in the manger, an ox and donkey, shepherds and their flock by a campfire, three magi with a camel, and an angel overhead.

**Live:** https://brigham4210.github.io/nativity-scene/

## Controls

- Drag to orbit, scroll or pinch to zoom
- Buttons (or keys 1–5) jump to Stable, Manger, Shepherds, Magi and Star views
- "Drift" toggles slow auto-rotation

Figures are sculpted in code (bodies, hands, draped robes). The men's faces use a photo-scanned head.

## Credits

- Head scan: "Infinite, 3D Head Scan" by Lee Perry-Smith, licensed under [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). Files in `models/head/`, obtained from the [three.js repository](https://github.com/mrdoob/three.js/tree/r160/examples/models/gltf/LeePerrySmith). Fitted to the figures (shoulders trimmed, tinted per skin tone).

It's a single `index.html` with no build step; three.js loads from a CDN. Open it through any web server to run it locally.
