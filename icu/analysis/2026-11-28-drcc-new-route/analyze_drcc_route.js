// Analyze the new DRCC route profile (Garmin course 381143142) and compare with the
// 2026-10-19 digitized organiser profile.
// Usage: node analyze_drcc_route.js <new_profile.json> <old_profile.json>
const fs = require('fs');
const [, , newPath, oldPath] = process.argv;
const nw = JSON.parse(fs.readFileSync(newPath, 'utf8'));
const old = JSON.parse(fs.readFileSync(oldPath, 'utf8'));

const step = nw.step_km;
const E = nw.elev;
const kmMax = (E.length - 1) * step;

function elevAt(arr, k) { // arr = 0.1km array
  const i = k / step;
  const a = Math.floor(i), b = Math.min(arr.length - 1, a + 1);
  const t = i - a;
  return arr[a] + t * (arr[b] - arr[a]);
}
function oldAt(k) {
  const p = old.profile_km_m;
  if (k <= p[0][0]) return p[0][1];
  for (let i = 1; i < p.length; i++) {
    if (k <= p[i][0]) {
      const [ka, ea] = p[i - 1], [kb, eb] = p[i];
      return ea + (k - ka) / (kb - ka) * (eb - ea);
    }
  }
  return p[p.length - 1][1];
}
const f1 = x => x.toFixed(1);

// 1. validation against course points
console.log('== validation vs Garmin course points');
for (const c of nw.checkpoints) {
  console.log(`km ${c.km}: course ${c.elev} m, chart ${f1(elevAt(E, c.km))} m`);
}

// 2. gain/loss with small-noise threshold (hysteresis 3 m)
function gainLoss(arr, thr) {
  let g = 0, l = 0, ref = arr[0];
  for (const e of arr) {
    if (e - ref >= thr) { g += e - ref; ref = e; }
    else if (ref - e >= thr) { l += ref - e; ref = e; }
  }
  return [Math.round(g), Math.round(l)];
}
console.log('\n== gain/loss (hysteresis 0/3/5 m):', gainLoss(E, 0.01), gainLoss(E, 3), gainLoss(E, 5));

// 3. per-km table new vs old
console.log('\n== per km: new elev, new grade over that km | old elev, old grade');
for (let k = 0; k < Math.floor(kmMax); k++) {
  const e0 = elevAt(E, k), e1 = elevAt(E, Math.min(kmMax, k + 1));
  const o0 = oldAt(k), o1 = oldAt(k + 1);
  console.log(`${String(k).padStart(2)}-${String(k + 1).padStart(2)} km  new ${f1(e0).padStart(6)}→${f1(e1).padStart(6)} ${f1((e1 - e0) / 10).padStart(5)}% | old ${f1(o0).padStart(6)}→${f1(o1).padStart(6)} ${f1((o1 - o0) / 10).padStart(5)}%`);
}

// 4. descents and dips: local max to next local min drop >= 8 m
console.log('\n== drops >= 8 m (peak km/elev -> trough km/elev)');
{
  let peakI = 0, troughI = 0, inDrop = false;
  for (let i = 1; i < E.length; i++) {
    if (!inDrop) {
      if (E[i] > E[peakI]) peakI = i;
      else if (E[peakI] - E[i] >= 8) { inDrop = true; troughI = i; }
    } else {
      if (E[i] < E[troughI]) troughI = i;
      else if (E[i] - E[troughI] >= 8) {
        console.log(`peak ${f1(peakI * step)} km ${f1(E[peakI])} m -> trough ${f1(troughI * step)} km ${f1(E[troughI])} m : -${f1(E[peakI] - E[troughI])} m over ${f1((troughI - peakI) * step)} km`);
        inDrop = false; peakI = i;
      }
    }
  }
  if (inDrop) console.log(`(open) peak ${f1(peakI * step)} km ${f1(E[peakI])} -> trough ${f1(troughI * step)} km ${f1(E[troughI])}`);
}

// 5. steepest windows
function steepest(winKm) {
  const w = Math.round(winKm / step);
  let best = -1e9, bi = 0;
  for (let i = 0; i + w < E.length; i++) {
    const g = (E[i + w] - E[i]) / (winKm * 1000) * 100;
    if (g > best) { best = g; bi = i; }
  }
  return `${winKm} km window: ${f1(best)}% from ${f1(bi * step)} to ${f1(bi * step + winKm)} km`;
}
console.log('\n== steepest windows');
[0.3, 0.5, 1, 2, 3, 5].forEach(w => console.log(steepest(w)));

// 6. key blocks (new)
function block(a, b) {
  const ea = elevAt(E, a), eb = elevAt(E, b);
  // gain within block
  let g = 0, l = 0;
  for (let i = Math.round(a / step) + 1; i <= Math.round(b / step); i++) {
    const d = E[i] - E[i - 1]; if (d > 0) g += d; else l -= d;
  }
  return `${f1(a)}-${f1(b)} km (${f1(b - a)} km): ${f1(ea)}→${f1(eb)} m, net ${f1(eb - ea)} m, avg ${f1((eb - ea) / ((b - a) * 10))}%, gain ${Math.round(g)} / loss ${Math.round(l)}`;
}
console.log('\n== blocks (new route)');
const blocks = (process.env.BLOCKS || '0,9.0;9.0,14.0;14.0,16.5;16.5,52.3;52.3,57.9;57.9,' + kmMax.toFixed(1))
  .split(';').map(s => s.split(',').map(Number));
blocks.forEach(([a, b]) => console.log(block(a, b)));

// 7. old route same-elevation alignment: where does the old route reach given elevations vs new
console.log('\n== km at which each route first reaches elevation X');
function firstReach(fn, maxK, x) { for (let k = 0; k <= maxK; k += 0.05) if (fn(k) >= x) return k; return NaN; }
[100, 200, 300, 400, 500, 700, 900, 1100, 1300, 1400].forEach(x => {
  const kn = firstReach(k => elevAt(E, k), kmMax, x);
  const ko = firstReach(oldAt, 61.51, x);
  console.log(`${x} m: new ${f1(kn)} km | old ${f1(ko)} km | diff ${f1(kn - ko)} km`);
});
