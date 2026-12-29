// node test.js
const assert = require('node:assert');
const P = require('./plan.js');

function plan(...lines) {
  const p = P.emptyPlan('t'), f = p.floors[0];
  for (const [x0, y0, x1, y1] of lines) f.walls.push({ id: P.uid(), a: P.addNode(f, { x: x0, y: y0 }), b: P.addNode(f, { x: x1, y: y1 }) });
  P.normalize(p, f);
  return [p, f];
}
const box = (x, y, w, h) => [[x, y, x + w, y], [x + w, y, x + w, y + h], [x + w, y + h, x, y + h], [x, y + h, x, y]];
const at = (f, x, y) => f.walls.find(w => P.project({ x, y }, ...P.ends(f, w)).d < 1);
const put = (f, w, o) => { const n = { id: P.uid(), wall: w.id, type: 'door', pos: 1000, ...P.DEFAULTS.door, flip: 0, ...o }; f.openings.push(n); return n; };

{ // one closed room, net area between wall faces
  const [p, f] = plan(...box(0, 0, 4000, 3000));
  const r = P.faces(f);
  assert.equal(r.rooms.length, 1); assert.equal(r.outlines.length, 1);
  assert.equal(P.netArea(r.rooms[0], p.thick).toFixed(4), (3.85 * 2.85).toFixed(4));
}
{ // crossing walls make four rooms; removing them heals the outer walls and keeps one name
  const [p, f] = plan(...box(0, 0, 4000, 4000), [2000, 0, 2000, 4000], [0, 2000, 4000, 2000]);
  assert.equal(P.faces(f).rooms.length, 4); assert.equal(f.walls.length, 12);
  f.rooms[0].name = 'Dapur';
  P.normalize(p, f); assert.equal(f.rooms[0].name, 'Dapur');
  f.walls = f.walls.filter(w => { const [a, b] = P.ends(f, w); return ![a, b].every(n => n.x === 2000) && ![a, b].every(n => n.y === 2000); });
  P.normalize(p, f);
  assert.equal(f.walls.length, 4); assert.equal(f.rooms.length, 1);
}
{ // an open end gives no room; a near miss is snapped shut
  const [, f] = plan([0, 0, 3000, 0], [3000, 0, 3000, 3000], [3000, 3000, 0, 3000], [0, 3000, 0, 50]);
  assert.equal(P.faces(f).rooms.length, 0);
  assert.equal(Object.keys(f.nodes).filter(id => P.degree(f, id) === 1).length, 2);
  const s = P.snap(f, { x: 30, y: 60 }, 200, { x: 0, y: 3000 });
  assert.equal(s.on, 'node');
}
{ // free-standing room inside a room is a hole
  const [, f] = plan(...box(0, 0, 9000, 9000), ...box(3000, 3000, 2000, 2000));
  const r = P.faces(f);
  assert.equal(r.rooms.length, 2); assert.equal(r.outlines.length, 1);
  assert.equal(r.rooms.find(x => x.holes.length).area, 81e6);
}
{ // typed length keeps the room square and the start corner still
  const [p, f] = plan(...box(0, 0, 4000, 3000));
  let w = at(f, 2000, 0); if (f.nodes[w.a].x !== 0) P.flipWall(f, w);
  P.setLength(f, w, 5250); P.normalize(p, f);
  assert.equal(P.faces(f).rooms[0].area, 5250 * 3000);
  assert.deepEqual({ ...f.nodes[w.a] }, { x: 0, y: 0 });
}
{ // dragging a partition carries its whole line; openings stay on their piece of a split wall
  const [p, f] = plan(...box(0, 0, 6000, 4000), [0, 2000, 6000, 2000]);
  const door = put(f, at(f, 1000, 0), { pos: 1000 });
  const w = f.walls.find(k => k.id === door.wall), x = f.nodes[w.a].x === 0 ? 1000 : 5000;
  f.walls.push({ id: P.uid(), a: P.addNode(f, { x: 3000, y: 0 }), b: P.addNode(f, { x: 3000, y: 2000 }) });
  assert.equal(P.normalize(p, f), 0);
  const o = f.openings[0], host = P.wallById(f, o.wall), [a] = P.ends(f, host), d = P.direction(f, host);
  assert.equal(a.x + d.x * o.pos, x);
  P.move(f, P.lineNodes(f, at(f, 1000, 2000)), 0, 500); P.normalize(p, f);
  assert.deepEqual(P.faces(f).rooms.map(r => r.area / 1e6).sort((a, b) => a - b), [7.5, 7.5, 9]);
}
{ // openings never overlap, and one that cannot fit is reported
  assert.equal(P.fitOpening(3000, [{ pos: 1500, w: 1000 }], 1500, 900), 550);
  assert.equal(P.fitOpening(1500, [{ pos: 750, w: 900 }], 700, 900), null);
  const [p, f] = plan(...box(0, 0, 4000, 3000)), w = at(f, 2000, 0);
  put(f, w, { pos: 1000 }); put(f, w, { pos: 3000 });
  if (f.nodes[w.a].x !== 0) P.flipWall(f, w);
  P.setLength(f, w, 1500);
  assert.equal(P.normalize(p, f), 1);
}
{ // turning a wall round twice changes nothing
  const [, f] = plan(...box(0, 0, 4000, 3000)), w = f.walls[0], o = put(f, w, { pos: 700, flip: 1 }), was = JSON.stringify(f);
  P.flipWall(f, w); assert.equal(o.flip, 2); P.flipWall(f, w); assert.equal(JSON.stringify(f), was);
}
{ // snapping: 90 and 45 degrees near the magnet, free grid otherwise
  const f = P.emptyPlan('t').floors[0], from = { x: 0, y: 0 };
  assert.deepEqual(P.snap(f, { x: 3020, y: 130 }, 100, from), { x: 3000, y: 0, on: 'angle', align: [] });
  assert.deepEqual(P.snap(f, { x: 2010, y: 1950 }, 100, from), { x: 2000, y: 2000, on: 'angle', align: [] });
  assert.deepEqual(P.snap(f, { x: 3000, y: 1200 }, 100, from), { x: 3000, y: 1200, on: 'grid', align: [] });
  // closing a room: the third stroke stops exactly under the first corner
  const [, g] = plan([130, 0, 4000, 0], [4000, 0, 4000, 3000]), end = P.snap(g, { x: 210, y: 3040 }, 200, { x: 4000, y: 3000 });
  assert.deepEqual([end.x, end.y], [130, 3000]);
}
{ // wall blocks: solid volume = wall minus opening, also when cut low
  const vol = H => P.wallBlocks(4000, [{ pos: 2000, w: 1200, h: 1200, sill: 900 }], H).reduce((s, b) => s + (b.x1 - b.x0) * (b.y1 - b.y0), 0);
  assert.equal(vol(3000), 4000 * 3000 - 1200 * 1200);
  assert.equal(vol(1000), 4000 * 1000 - 1200 * 100);
}
{ // stored or pasted data: round trip, and junk refused
  const s = P.sample(), again = P.clean(JSON.parse(JSON.stringify(s)));
  assert.equal(P.faces(s.floors[0]).rooms.length, 4);
  assert.equal(s.floors[0].openings.length, 11);
  assert.deepEqual(JSON.parse(JSON.stringify(again)), JSON.parse(JSON.stringify(s)));
  const bad = [null, {}, { v: 1 }, { ...s, height: 'x' }, { ...s, floors: [] }, { ...s, floors: [{ ...s.floors[0], walls: [{ id: 'q', a: 'no', b: 'no' }] }] },
    { ...s, floors: [{ ...s.floors[0], nodes: { '<img>': { x: 0, y: 0 } } }] }];
  for (const b of bad) assert.throws(() => P.clean(b));
}
{ // stays fast on a large plan
  const lines = [];
  for (let i = 0; i <= 12; i++) lines.push([i * 3000, 0, i * 3000, 36000], [0, i * 3000, 36000, i * 3000]);
  const t = process.hrtime.bigint(), [, f] = plan(...lines), ms = Number(process.hrtime.bigint() - t) / 1e6;
  assert.equal(P.faces(f).rooms.length, 144);
  assert.ok(ms < 1500, `normalize took ${ms} ms`);
  console.log(`144 rooms, ${f.walls.length} walls: ${ms.toFixed(0)} ms`);
}
console.log('ok');
