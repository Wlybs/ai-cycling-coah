// Project CTL/ATL/TSB from 11/29 end-of-day values through race morning (12/13) for plan variants.
// Intervals.icu-style exponential: X += (TSS - X) * (1 - exp(-1/tau)), tau 42 / 7.
const start = { date: '2026-11-29', ctl: 91.7, atl: 111.3 };
const days = ['11-30', '12-01', '12-02', '12-03', '12-04', '12-05', '12-06', '12-07', '12-08', '12-09', '12-10', '12-11', '12-12'];
const base = { '11-30': 0, '12-01': 125, '12-02': 180, '12-03': 140, '12-04': 0, '12-05': 150, '12-06': 135, '12-07': 0, '12-08': 110, '12-09': 85, '12-10': 95, '12-11': 55, '12-12': 0 };
const variants = {
  'V1 recommended (Wed 12/9 ride, Fri ride)': { ...base },
  'V2 Wed 12/9 rest, Fri ride': { ...base, '12-09': 0 },
  'V3 Wed 12/9 rest, Fri rest': { ...base, '12-09': 0, '12-11': 0 },
  'V4 Wed ride, Fri rest': { ...base, '12-11': 0 },
  'V5 slightly fuller race week': { ...base, '12-08': 125, '12-09': 100, '12-10': 110, '12-11': 60 },
};
const kc = 1 - Math.exp(-1 / 42), ka = 1 - Math.exp(-1 / 7);
for (const [name, tss] of Object.entries(variants)) {
  let ctl = start.ctl, atl = start.atl;
  const w1 = days.slice(0, 7).reduce((s, d) => s + tss[d], 0);
  const w2 = days.slice(7).reduce((s, d) => s + tss[d], 0);
  let trace = [];
  for (const d of days) {
    ctl += (tss[d] - ctl) * kc;
    atl += (tss[d] - atl) * ka;
    trace.push(`${d}: CTL ${ctl.toFixed(1)} ATL ${atl.toFixed(1)} TSB ${(ctl - atl).toFixed(1)}`);
  }
  console.log(`\n== ${name}: week 11/30-12/6 load ${w1}, 12/7-12/12 load ${w2}`);
  console.log(trace.filter((_, i) => [6, 9, 12].includes(i)).join('\n'));
  console.log(`race morning (end of 12/12): CTL ${ctl.toFixed(1)}, ATL ${atl.toFixed(1)}, TSB ${(ctl - atl).toFixed(1)}`);
}
