"""Plot DRCC 2026 route: new Garmin course (381143142) vs 2026-10-19 digitized organiser image.

Usage: python plot_route_profiles.py <new_profile.json> <old_profile.json> <out.png>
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
NEW_C = "#2a78d6"   # categorical slot 1
OLD_C = "#eb6834"   # categorical slot 2
NEG_C = "#a9a8a3"   # neutral for descending km

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False


def load(new_path, old_path):
    with open(new_path, encoding="utf-8") as f:
        new = json.load(f)
    with open(old_path, encoding="utf-8") as f:
        old = json.load(f)
    step = new["step_km"]
    nk = [i * step for i in range(len(new["elev"]))]
    ok = [p[0] for p in old["profile_km_m"]]
    oe = [p[1] for p in old["profile_km_m"]]
    return nk, new["elev"], ok, oe, step


def per_km_grades(elev, step):
    per = int(round(1 / step))
    out = []
    for k in range(int((len(elev) - 1) * step)):
        a, b = elev[k * per], elev[min(len(elev) - 1, (k + 1) * per)]
        out.append((k + 0.5, (b - a) / 10.0))
    return out


def style(ax):
    ax.set_facecolor(SURFACE)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(GRID)
    ax.tick_params(colors=TEXT_2, labelsize=9)
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def draw_profiles(ax, nk, ne, ok, oe):
    ax.plot(ok, oe, color=OLD_C, linewidth=1.8, linestyle=(0, (5, 3)), zorder=2,
            label="旧版：10/19 主办方剖面图读图（61.5 km）")
    ax.plot(nk, ne, color=NEW_C, linewidth=2.0, zorder=3,
            label="新版：Garmin 官方路线 381143142（10/02 建，59.9 km）")
    ax.set_ylabel("海拔 (m)", color=TEXT_2, fontsize=10)
    ax.set_ylim(0, 1650)
    ax.set_xlim(0, 62)
    leg = ax.legend(loc="upper left", frameon=False, fontsize=9)
    for t in leg.get_texts():
        t.set_color(TEXT_1)
    ax.annotate("新版终点 约1470 m\n(Blue Valley)", xy=(nk[-1], ne[-1]), xytext=(nk[-1] - 6.4, 1555),
                fontsize=8.5, color=TEXT_1, arrowprops=dict(arrowstyle="-", color=NEW_C, lw=1))
    ax.annotate("旧版终点 1508 m", xy=(ok[-1], oe[-1]), xytext=(57.0, 1235),
                fontsize=8.5, color=TEXT_1, arrowprops=dict(arrowstyle="-", color=OLD_C, lw=1))
    notes = [
        (6.8, 230, "0–14 km\n平路（中立区 4–6 km）"),
        (15.3, 430, "约14–16.5 km 陡墙（divider）\nStrava 3.06 km 5.1%\n核心 2.6 km 6.2%"),
        (25.5, 990, "16.5–51 km 台阶式长坡：35 km 均3.1%\n多段 1–2 km 的5–6%陡段与平段/小下坡交替"),
        (43.6, 1395, "46–51 km 最难一段\nGarmin 4.8% / Strava 4.3%"),
        (54.6, 1080, "51–58 km 起伏段\n两次约40 m下坡\n再爬回"),
    ]
    for x, y, s in notes:
        ax.text(x, y, s, fontsize=8.5, color=TEXT_2, ha="center", va="center", linespacing=1.35)


def draw_grades(axg, ne, step):
    g = per_km_grades(ne, step)
    xs = [x for x, _ in g]
    ys = [y for _, y in g]
    cols = [NEW_C if y >= 0 else NEG_C for y in ys]
    axg.bar(xs, ys, width=0.8, color=cols, zorder=2)
    axg.axhline(5, color=TEXT_2, linewidth=0.8, linestyle=(0, (2, 2)), zorder=1)
    axg.text(0.3, 5.4, "5%", fontsize=8, color=TEXT_2)
    axg.axhline(0, color=GRID, linewidth=1)
    axg.set_ylim(-4.5, 10.5)
    axg.set_ylabel("新版每公里\n平均坡度 (%)", color=TEXT_2, fontsize=9)
    axg.set_xlabel("距离 (km)", color=TEXT_2, fontsize=10)
    for x, y in g:
        if y >= 7.5:
            axg.text(x, y + 0.4, f"{y:.1f}", fontsize=7.5, color=TEXT_1, ha="center")


def main(new_path, old_path, out_png):
    nk, ne, ok, oe, step = load(new_path, old_path)
    fig, (ax, axg) = plt.subplots(
        2, 1, figsize=(11.5, 7.2), dpi=150, sharex=True,
        gridspec_kw={"height_ratios": [3.2, 1.4], "hspace": 0.08},
    )
    fig.patch.set_facecolor(SURFACE)
    for a in (ax, axg):
        style(a)
        for lo, hi in [(14.0, 16.5), (46.1, 51.1)]:
            a.axvspan(lo, hi, color=BAND, zorder=0)
    draw_profiles(ax, nk, ne, ok, oe)
    draw_grades(axg, ne, step)
    fig.suptitle("DRCC 2026 路线：新版 Garmin 官方路线 vs 10/19 旧剖面读图", x=0.08, ha="left",
                 fontsize=13, color=TEXT_1, y=0.975)
    fig.text(0.08, 0.012,
             "来源：新版＝Garmin Connect 公开路线 381143142 海拔图逐点读取（与该路线 4 个路点海拔误差 ≤0.2 m，"
             "合计爬升 1637 m vs 官方 1626 m）；旧版＝10/19 主办方 Route Map 图片读图（±10 m）。\n"
             "新版海拔是 Garmin 按地形模型推算的（derivedElevation），不是实测骑行数据；旧版图的海拔来源未知。"
             "短陡段和山腰路段的局部坡度可能有偏差，需实地或真实骑行记录核对。",
             fontsize=7.2, color=TEXT_2, ha="left")
    fig.subplots_adjust(left=0.08, right=0.985, top=0.93, bottom=0.115)
    fig.savefig(out_png, facecolor=SURFACE)
    print("saved", out_png)


if __name__ == "__main__":
    main(*sys.argv[1:4])
