"""Power needed to ride at the 2025 DRCC lead-group speed, per section, for a given system mass.

Two independent estimates:
  k-model : P = (M*g*(G+Crr)*v + k*v^3) / 0.97, k fitted on the athlete's own climbs
            (2026-10-19 analysis: group k 0.164 from 5/23 Pingwang race chunks,
             solo k 0.297 from 3/22 Qianniugang; Crr 0.004).
  eta     : P = M*g*G*v / eta, personal climbing-efficiency table
            (4-6% 0.70, <4% 0.65 solo; race draft adds +0.05..0.10 on <6%).
Usage: python required_power_lead_group.py <efforts.json> <system_mass_kg> [<mass2> ...]
"""
import json
import sys

G0 = 9.81
CRR = 0.004
DRIVE = 0.97
K_GROUP = 0.164   # sitting in a bunch (athlete's own 5/23 race fit)
K_SMALL = 0.22    # small lead group / taking turns: what the 2025 winner's data implies
K_SOLO = 0.297    # alone (athlete's own 3/22 solo climb fit)

# sections >= 3 km ridden by the lead group (rider A = overall winner), in race order;
# shorter Strava segments have unreliable grades and are left out.
SECTIONS = [
    ("Divider section 3km", 3.06, 5.1),
    ("AFTER DIVIDER", 13.19, 2.6),
    ("The Climb to 1st Bridge section", 3.65, 2.3),
    ("A181 Climb", 3.06, 3.7),
    ("1st Long Bridge to 2nd Long Bridge", 10.45, 3.0),
    ("A181 Climb", 3.96, 3.9),
    ("A181 Climb", 4.90, 4.3),
    ("KOM 10KM", 10.19, 1.5),
]


def secs(t):
    s = 0
    for p in t.split(":"):
        s = s * 60 + int(p)
    return s


def find(eff, name, km, grade=None):
    for group in ("section_segments", "long_segments"):
        for r in eff[group]:
            if not r["name"].startswith(name.split(" (")[0]) or abs(r["km"] - km) >= 0.005:
                continue
            if grade is not None and abs(r["grade_pct"] - grade) >= 0.05:
                continue
            return r
    raise KeyError(f"{name} {km} {grade}")


def k_model(mass, grade, v, k):
    return (mass * G0 * (grade + CRR) * v + k * v ** 3) / DRIVE


def eta_model(mass, grade, v, draft):
    base = 0.70 if grade >= 0.04 else 0.65
    eta = base + (draft if grade < 0.06 else 0.0)
    return mass * G0 * grade * v / eta


def report(eff, mass):
    print(f"\n== system mass {mass:.1f} kg")
    print(f"{'section':40s} {'%':>4s} {'time':>7s} {'km/h':>5s} | {'bunch':>5s} {'small':>5s} {'solo':>5s} {'eta+.05':>7s} {'eta+.10':>7s} | winner W")
    for name, km, gr in SECTIONS:
        r = find(eff, name, km, gr)
        t = secs(r["A"][0])
        v = km * 1000 / t
        g = gr / 100
        pb, pm, ps = (k_model(mass, g, v, k) for k in (K_GROUP, K_SMALL, K_SOLO))
        e1 = eta_model(mass, g, v, 0.05) if g >= 0.02 else float("nan")
        e2 = eta_model(mass, g, v, 0.10) if g >= 0.02 else float("nan")
        label = f"{name[:32]} {km:.2f}km"
        print(f"{label:40s} {gr:4.1f} {r['A'][0]:>7s} {v*3.6:5.1f} | {pb:5.0f} {pm:5.0f} {ps:5.0f} {e1:7.0f} {e2:7.0f} | {r['A'][1]}")
    climb = find(eff, "Cameron Highlands Climb From Simpang Pulai.", 42.02)
    t = secs(climb["A"][0])
    v = 42.02 * 1000 / t
    pb, pm, ps = (k_model(mass, 0.031, v, k) for k in (K_GROUP, K_SMALL, K_SOLO))
    print(f"main climb 42.02 km 3.1% {climb['A'][0]} @ {v*3.6:.1f} km/h: bunch {pb:.0f} / small {pm:.0f} / solo {ps:.0f} W (average speed only)")
    # what the winner's own numbers imply about his effective drag at a few plausible masses
    for m_w in (66, 70, 74):
        k_imp = (DRIVE * climb["A"][1] - m_w * G0 * (0.031 + CRR) * v) / v ** 3
        print(f"  winner implied k on main climb if his system mass were {m_w} kg: {k_imp:.3f}")


def main():
    eff = json.load(open(sys.argv[1], encoding="utf-8"))
    for m in sys.argv[2:]:
        report(eff, float(m))


if __name__ == "__main__":
    main()
