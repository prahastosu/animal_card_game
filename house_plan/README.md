# Denah rumah 3D

Draw a house plan with a finger in 2D, then turn it around in 3D. Made for phone and tablet, interface in Indonesian.

    node test.js                 # geometry tests
    python3 -m http.server 8000  # then open http://localhost:8000

- `plan.js`: the plan model and all geometry (snapping, splitting walls, finding rooms, checking pasted data). No DOM.
- `app.js`: the 2D editor, panels, undo and the plans dialog.
- `view3d.js`: the 3D model. Three.js 0.160.0 comes from jsDelivr, only when 3D is first opened.
- `store.js`: saves on the device first, then to the viewer's private rows in the artifact database if there is one.

This repo is public: never commit a real home's plan. Only the made-up sample in `plan.js` belongs here.

## Stages

1. Walls, doors, windows, rooms, 3D model look, saving, undo. **Built.**
2. Any number of floors, stairs, about 15 pieces of furniture. A new floor starts as a copy of the outer walls below. Plans already hold a `floors` list; the app uses the first. Test with 10 floors.
3. Realistic look as a switch: wood and tile floors, paint, glass, sunlight, all textures made in code.

Later, once the owner has approved the app:

- Android APK. Needs Three.js and the font bundled, so it works offline; `store.js` already works without the database.
- Walking inside the house at eye level. **Remind the owner after stage 3.**
- Pitched roof.
