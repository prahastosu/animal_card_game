# Denah rumah 3D

Draw a house plan with a finger in 2D, then turn it around in 3D. Made for phone and tablet, interface in Indonesian.

    node test.js                 # geometry tests
    python3 -m http.server 8000  # then open http://localhost:8000

- `plan.js`: the plan model and all geometry (snapping, splitting walls, finding rooms, floors, placing furniture, checking pasted data). No DOM.
- `items.js`: the furniture catalogue. One list of simple parts per item feeds the 2D symbol, the picture in the list and the 3D model. Add an item here and it appears everywhere.
- `app.js`: the 2D editor, panels, undo and the plans dialog.
- `view3d.js`: the 3D model, its three looks and dragging furniture. Three.js 0.160.0 comes from jsDelivr, only when 3D is first opened. All textures are drawn in code.
- `store.js`: saves on the device first, then to the viewer's private rows in the artifact database if there is one. One plan may be 256 KB; ten furnished floors take about 40 KB.

This repo is public: never commit a real home's plan. Only the made-up examples in `plan.js` belong here.

## Stages

1. Walls, doors, windows, rooms, 3D model look, saving, undo. **Built.**
2. Floors without a limit, stairs that open the floor above, furniture that can be arranged in 2D and 3D, wall paint and floor finishes. **Built.**
3. Looks as a switch: cartoon with inked outlines (the default, the owner chose this style), plain model, realistic. **Built.**

Later, once the owner has approved the app:

- Android APK. Needs Three.js and the font bundled, so it works offline; `store.js` already works without the database.
- Walking inside the house at eye level, perhaps with a person walking about. Remind the owner of this.
- Pitched roof.
