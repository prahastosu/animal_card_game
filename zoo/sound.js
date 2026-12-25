'use strict';
/* Background sound, all made in code. Ambience works on a live or an offline audio context, so a test can listen to it. */
const AIR = { // per terrain: wind, insects, seconds between birds, and the birds: [lowest and highest pitch, notes, seconds a note, bend]
  grass: { wind: .3, bugs: .05, gap: 2.4, birds: [[3200, 4300, 5, .07, 1.25], [2400, 2900, 2, .2, .82], [4200, 5200, 9, .045, 1.1]] },
  desert: { wind: .55, bugs: .3, gap: 8, birds: [[1900, 2300, 3, .16, .85]] },
  jungle: { wind: .16, bugs: .45, gap: 1.8, birds: [[900, 1300, 4, .17, 1.45], [1700, 2300, 3, .24, .7], [3000, 3900, 8, .06, 1.3]] },
  snow: { wind: .9, bugs: 0, gap: 12, birds: [[2500, 3000, 2, .22, .9]] },
};
const RATE = 22050, LOOPS = {};
/** Make the endless loops. Takes a moment, so the page does it while loading and not at the first touch. */
function prepare() {
  if (LOOPS.noise) return; const make = (seconds, fill) => { const b = new AudioBuffer({ length: seconds * RATE, sampleRate: RATE }); fill(b.getChannelData(0)); return b; };
  LOOPS.noise = make(6, d => { for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; });
  LOOPS.bugs = make(3, d => { for (let i = 0; i < d.length; i++) { const t = i / RATE; if (t % 1.5 < .85) d[i] = Math.sin(2 * Math.PI * 4400 * t) * Math.max(0, Math.sin(2 * Math.PI * 14 * t)) * .5; } });
  // many people talking at once: each voice is a buzz through two mouth resonances, in syllables
  LOOPS.crowd = make(7, d => {
    const N = d.length, R = Math.exp(-Math.PI * 110 / RATE);
    for (let v = 0; v < 12; v++) {
      const pitch = (v % 2 ? 105 : 190) * (.9 + Math.random() * .3), start = Math.random() * N | 0; let ph = 0, a1 = 0, a2 = 0, b1 = 0, b2 = 0, left = 0, len = 1, loud = 0, bend = 1, c1 = 0, c2 = 0;
      for (let i = 0; i < N; i++) {
        if (left-- <= 0) { len = left = RATE * (.11 + Math.random() * .16) | 0; loud = Math.random() < .3 || i + len >= N ? 0 : .5 + Math.random() * .5; bend = .9 + Math.random() * .25; const mouth = f => 2 * R * Math.cos(2 * Math.PI * f / RATE); c1 = mouth(300 + Math.random() * 450); c2 = mouth(900 + Math.random() * 1100); }
        ph += pitch * bend / RATE; if (ph > 1) ph -= 1; const x = (ph * 2 - 1) * loud * Math.sin(Math.PI * Math.max(0, left) / len), a = x + c1 * a1 - R * R * a2, b = x + c2 * b1 - R * R * b2; a2 = a1; a1 = a; b2 = b1; b1 = b; d[(start + i) % N] += a + b * .8;
      }
    }
    let sum = 0; for (const v of d) sum += v * v; const k = .1 / Math.sqrt(sum / N); for (let i = 0; i < N; i++) d[i] *= k; // always the same loudness
  });
}
class Ambience {
  constructor(ctx) {
    this.ctx = ctx; this.until = 0; this.bird = 1; const out = this.out = ctx.createGain(); out.gain.value = .55; out.connect(ctx.destination);
    prepare(); const noise = this.loop(LOOPS.noise);
    const bed = (source, type, freq, q) => { const f = ctx.createBiquadFilter(), g = ctx.createGain(); f.type = type; f.frequency.value = freq; f.Q.value = q; g.gain.value = 0; source.connect(f).connect(g).connect(out); return { f, g }; };
    const sway = (param, hz, much) => { const o = ctx.createOscillator(), g = ctx.createGain(); o.frequency.value = hz; g.gain.value = much; o.connect(g).connect(param); o.start(); };
    this.wind = bed(noise, 'lowpass', 340, .8); sway(this.wind.f.frequency, .07, 150); sway(this.wind.f.frequency, .19, 60);
    this.water = bed(noise, 'bandpass', 850, .7); sway(this.water.f.frequency, .31, 260); sway(this.water.f.frequency, 1.7, 120);
    this.bugs = bed(this.loop(LOOPS.bugs), 'lowpass', 6000, .5);
    this.crowd = bed(this.loop(LOOPS.crowd), 'lowpass', 1500, .4);
  }
  loop(buffer) { const s = this.ctx.createBufferSource(); s.buffer = buffer; s.loop = true; s.start(); return s; }
  note(at, from, to, long, loud, side) {
    const { ctx } = this, o = ctx.createOscillator(), g = ctx.createGain(), p = ctx.createStereoPanner(); o.frequency.setValueAtTime(from, at); o.frequency.exponentialRampToValueAtTime(to, at + long); p.pan.value = side;
    g.gain.setValueAtTime(0, at); g.gain.linearRampToValueAtTime(loud, at + long * .25); g.gain.linearRampToValueAtTime(0, at + long); o.connect(g).connect(p).connect(this.out); o.start(at); o.stop(at + long + .02); o.onended = () => p.disconnect();
  }
  /** Set the mix and plan the birds and drips of the next moments. `crowd` and `water` go from 0 to 1. Call it about once a second. */
  update({ terrain, crowd, water }, ahead = 2.5) {
    const now = this.ctx.currentTime, air = AIR[terrain], to = (bed, v) => bed.g.gain.setTargetAtTime(v, now, .8), r = (a, b) => a + Math.random() * (b - a); to(this.wind, air.wind * .5); to(this.bugs, air.bugs * .06); to(this.water, water * .17); to(this.crowd, crowd * .55);
    const start = Math.max(this.until, now), end = this.until = now + ahead; this.bird = Math.max(this.bird, start);
    for (; this.bird < end; this.bird += r(.4, 1.6) * air.gap) { const [lo, hi, n, long, bend] = air.birds[Math.random() * air.birds.length | 0], f = r(lo, hi), side = r(-.8, .8), loud = r(.012, .05), count = Math.max(1, Math.round(n * r(.6, 1.2))); for (let i = 0; i < count; i++) this.note(this.bird + i * long * 1.7, f * r(.96, 1.04), f * bend, long, loud, side); }
    for (let t = start + r(0, .3); t < end; t += r(.15, .7)) if (Math.random() < water) { const f = r(500, 1100); this.note(t, f, f * 1.7, .06, .035 * water, r(-.5, .5)); }
  }
}
