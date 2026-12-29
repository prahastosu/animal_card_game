// Saves plans on this device first, then to the viewer's private rows in the artifact database when there is one.
// Row: {name, body, at, stamp} plus, on this device only, base (cloud stamp it was edited from) and pending.
const Store = (() => {
  const KEY = 'denah:v1';
  let rows = {}, gone = [], col = null, ready = false, localOk = true, on = {}, timer;
  const mine = new Set(), busy = new Set();

  try { const d = JSON.parse(localStorage.getItem(KEY) || '{}'); rows = d.rows || {}; gone = d.gone || []; } catch { /* start empty */ }

  function keep() {
    try { localStorage.setItem(KEY, JSON.stringify({ rows, gone })); localOk = true; } catch { localOk = false; }
  }
  function status(error) {
    const waiting = Object.values(rows).some(r => r.pending);
    on.status?.(error ? (localOk ? 'device' : 'none') : ready ? (waiting ? 'saving' : 'cloud') : localOk ? 'device' : 'none');
  }

  async function push(id) {
    if (!ready || busy.has(id)) return;
    busy.add(id);
    let failed = false;
    try {
      while (rows[id]?.pending) {
        const { name, body, at, stamp } = rows[id];
        mine.add(stamp);
        await col.doc(id).set({ name, body, at, stamp });
        if (!rows[id]) { await col.doc(id).delete(); break; }
        rows[id].base = stamp;
        if (rows[id].stamp === stamp) rows[id].pending = false;
      }
    } catch { failed = true; clearTimeout(timer); timer = setTimeout(sync, 20000); }
    busy.delete(id);
    keep(); status(failed);
  }
  async function sync() {
    if (!ready) return;
    for (const id of [...gone]) {
      try { await col.doc(id).delete(); gone = gone.filter(g => g !== id); keep(); } catch { /* next sync */ }
    }
    for (const id in rows) if (rows[id].pending) push(id);
  }

  function receive(snap) {
    if (snap.metadata.fromCache) return;
    const seen = new Set();
    for (const doc of snap.docs) {
      const id = doc.id, d = doc.data(), r = rows[id];
      seen.add(id);
      if (doc.metadata.hasPendingWrites || gone.includes(id) || typeof d?.body !== 'string') continue;
      const fresh = { name: String(d.name), body: d.body, at: Number(d.at) || 0, stamp: d.stamp, base: d.stamp, pending: false };
      if (!r) rows[id] = fresh;
      else if (r.stamp === d.stamp) { r.pending = false; r.base = d.stamp; }
      else if (mine.has(d.stamp) || d.stamp === r.base) continue;
      else if (!r.pending) { rows[id] = fresh; on.changed?.(id); }
      else { // edited on two devices: keep both
        const copy = Plan.uid();
        rows[copy] = { ...r, base: null, stamp: Plan.uid() };
        rows[id] = fresh;
        on.forked?.(id, copy);
      }
    }
    for (const id in rows) if (!rows[id].pending && !seen.has(id) && !mine.has(rows[id].stamp)) { delete rows[id]; on.removed?.(id); }
    const first = !ready;
    ready = true;
    keep(); sync(); status();
    if (first) on.ready?.();
  }

  async function connect(handlers) {
    on = handlers;
    status();
    try {
      const [db, user] = await Promise.all([window.claude?.use('db'), window.claude?.use('user')]);
      const me = db && await user?.id();
      if (!me) return;
      col = db.collection('data/users/' + me);
      col.onSnapshot(receive, () => { ready = false; status(); });
      addEventListener('online', sync);
    } catch { status(true); }
  }

  return {
    connect,
    list: () => Object.entries(rows).map(([id, r]) => ({ id, name: r.name, at: r.at })).sort((a, b) => b.at - a.at),
    body: id => rows[id]?.body,
    put(id, plan) {
      const r = rows[id];
      rows[id] = { name: plan.name, body: JSON.stringify(plan), at: Date.now(), stamp: Plan.uid(), base: r?.base ?? null, pending: true };
      keep(); status(); push(id);
    },
    remove(id) { delete rows[id]; gone.push(id); keep(); sync(); },
  };
})();
