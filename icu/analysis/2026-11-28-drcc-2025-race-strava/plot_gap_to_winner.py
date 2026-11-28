"""DRCC 2025: gap to the overall winner vs distance, for the Men Open A 1st and 2nd.

Usage: python plot_gap_to_winner.py <efforts.json> <route_profile_0p1km.json> <out.png>
"""
import json
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

SURFACE = "#fcfcfb"
TEXT_1 = "#0b0b0b"
TEXT_2 = "#52514e"
GRID = "#e4e3df"
BAND = "#efeeea"
ELEV = "#c9c8c2"
B_C = "#2a78d6"   # categorical slot 1: Open A 1st
C_C = "#eb6834"   # categorical slot 2: Open A 2nd

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False


def secs(t):
    parts = [int(p) for p in t.split(":")]
    s = 0
    for p in parts:
        s = s * 60 + p
    return s


def gaps(efforts):
    rows = efforts["from_start_segments"]
    km = [0.0] + [r["km"] for r in rows]
    gb = [0] + [secs(r["B"][0]) - secs(r["A"][0]) for r in rows]
    gc = [0] + [secs(r["C"][0]) - secs(r["A"][0]) for r in rows]
    return km, gb, gc


def style(ax):
    ax.set_facecolor(SURFACE)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(GRID)
    ax.tick_params(colors=TEXT_2, labelsize=9)
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def main(eff_path, prof_path, out_png):
    with open(eff_path, encoding="utf-8") as f:
        eff = json.load(f)
    with open(prof_path, encoding="utf-8") as f:
        prof = json.load(f)
    pk = [i * prof["step_km"] for i in range(len(prof["elev"]))]
    km, gb, gc = gaps(eff)

    fig, (ax, axg) = plt.subplots(2, 1, figsize=(11.5, 6.8), dpi=150, sharex=True,
                                  gridspec_kw={"height_ratios": [1.5, 2.2], "hspace": 0.08})
    fig.patch.set_facecolor(SURFACE)
    for a in (ax, axg):
        style(a)
        for lo, hi in [(13.5, 16.6), (29.5, 36.1), (40.8, 43.2)]:
            a.axvspan(lo, hi, color=BAND, zorder=0)

    ax.fill_between(pk, prof["elev"], color=ELEV, linewidth=0)
    ax.set_ylabel("海拔 (m)", color=TEXT_2, fontsize=9)
    ax.set_ylim(0, 1650)
    for x, y, s in [(15.0, 520, "divider\n约3 km 5%"), (32.8, 1050, "30–36 km\nOpen A 亚军掉队"),
                    (42.0, 1400, "41–43 km 起\n精英组反复进攻")]:
        ax.text(x, y, s, fontsize=8.5, color=TEXT_2, ha="center", va="center", linespacing=1.3)

    axg.plot(km, gb, color=B_C, linewidth=2, marker="o", markersize=5, zorder=3,
             label="Men Open A 冠军（全场第 3）")
    axg.plot(km, gc, color=C_C, linewidth=2, marker="o", markersize=5, zorder=3,
             label="Men Open A 亚军")
    axg.axhline(0, color=TEXT_2, linewidth=0.8)
    axg.text(0.4, 12, "全场冠军 = 0", fontsize=8, color=TEXT_2)
    axg.set_ylim(-40, 380)
    axg.set_xlim(0, 63.5)
    axg.set_ylabel("落后全场冠军 (秒)", color=TEXT_2, fontsize=9)
    axg.set_xlabel("距离 (km，从怡保起点算)", color=TEXT_2, fontsize=10)
    leg = axg.legend(loc="upper left", frameon=False, fontsize=9)
    for t in leg.get_texts():
        t.set_color(TEXT_1)
    axg.text(km[-1] + 0.5, gb[-1], f"终点 +{gb[-1]} s", fontsize=8.5, color=TEXT_1, ha="left", va="center")
    axg.text(km[-1] + 0.5, gc[-1], f"终点 +{gc[-1] // 60}:{gc[-1] % 60:02d}", fontsize=8.5, color=TEXT_1,
             ha="left", va="center")

    fig.suptitle("DRCC 2025：Open A 前两名落后全场冠军的时间（Strava 从起点算的分段）", x=0.08, ha="left",
                 fontsize=12.5, color=TEXT_1, y=0.975)
    fig.text(0.08, 0.012,
             "来源：三人 2025-12-07 的 Strava 公开活动，取 8 个都从起点出发、长度不同的分段，用时之差即到该点的落后时间；"
             "各分段起点不完全一致，误差约 ±30 s。\n海拔为 2026 Garmin 官方路线（与 2025 同为怡保→Blue Valley）。",
             fontsize=7.2, color=TEXT_2, ha="left")
    fig.subplots_adjust(left=0.08, right=0.985, top=0.92, bottom=0.12)
    fig.savefig(out_png, facecolor=SURFACE)
    print("saved", out_png)


if __name__ == "__main__":
    main(*sys.argv[1:4])
