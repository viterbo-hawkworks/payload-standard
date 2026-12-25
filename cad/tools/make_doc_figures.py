"""Generate documentation schematic figures for the recovered standard.

Run from cad/ (needs matplotlib and shapely, which ship with many CadQuery installs):

    python tools/make_doc_figures.py

Outputs PNGs into ../docs/images/ (relative to cad/).
"""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, FancyBboxPatch, Polygon, Rectangle
from shapely.geometry import Polygon as ShapelyPolygon

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from viterbo_payload_standard.dims import (  # noqa: E402
    DEFAULT_AVIONICS_PLATE as AP,
    DEFAULT_BOTTOM_PLATE as BP,
    DEFAULT_STACK as ST,
)

OUT = ROOT.parent / "docs" / "images"
OUT.mkdir(parents=True, exist_ok=True)

BG = "#eef1f5"
DARK = "#2d3138"
PLATE = "#8fa7bf"
ACCENT = "#c9692d"
GREY = "#6c757d"


def setup_axes(ax, title: str, subtitle: str = ""):
    ax.set_aspect("equal")
    ax.set_facecolor(BG)
    ax.set_xticks([])
    ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_visible(False)
    if subtitle:
        ax.set_title(title + "\n" + subtitle, fontsize=13, pad=12, linespacing=1.5)


def draw_bottom_holes(ax, *, alpha=1.0, ring_alpha=1.0):
    # outer plain holes (k=6..10)
    for p in BP.outer_points():
        ax.add_patch(Circle((p.x, p.y), BP.outer_hole_dia / 2, facecolor="white", edgecolor="black", lw=0.6, alpha=alpha, zorder=5))
    # inner press-fit seats: outer counterbore dia 4.2 + inner dia 3.0
    for p in BP.insert_points():
        ax.add_patch(Circle((p.x, p.y), BP.insert_hole_dia / 2, facecolor="white", edgecolor="black", lw=0.6, alpha=alpha, zorder=5))
        ax.add_patch(Circle((p.x, p.y), BP.insert_clear_dia / 2, facecolor=ACCENT, edgecolor="none", alpha=0.9 * alpha, zorder=6))
    # 4 standoff holes
    for x, y in BP.standoff_points():
        ax.add_patch(Circle((x, y), BP.standoff_hole_dia / 2, facecolor="white", edgecolor="#1f5fa8", lw=1.2, alpha=alpha, zorder=5))
    # 4 centre pattern holes
    for x, y in BP.center_pattern_points:
        ax.add_patch(Circle((x, y), BP.center_pattern_hole_dia / 2, facecolor="white", edgecolor="black", lw=0.6, alpha=alpha, zorder=5))


def draw_bottom_cutouts(ax):
    ex, ey = BP.connector_ellipse_center
    ew, eh = BP.connector_ellipse_size
    ax.add_patch(Ellipse((ex, ey), ew, eh, facecolor="white", edgecolor="black", lw=0.7, zorder=5))
    sx, sy = BP.connector_slot_center
    sw, sh = BP.connector_slot_size
    ax.add_patch(FancyBboxPatch((sx - sw / 2 + BP.connector_slot_corner_radius, sy - sh / 2 + BP.connector_slot_corner_radius), sw - 2 * BP.connector_slot_corner_radius, sh - 2 * BP.connector_slot_corner_radius, boxstyle=f"round,pad={BP.connector_slot_corner_radius},rounding_size={BP.connector_slot_corner_radius}", facecolor="white", edgecolor="black", lw=0.7, zorder=5))


def draw_avionics_outline(ax, **kwargs):
    r = AP.corner_center_radius
    poly = ShapelyPolygon([(r, 0), (0, r), (-r, 0), (0, -r)]).buffer(AP.corner_radius, join_style=1, quad_segs=16)
    ax.add_patch(Polygon(list(poly.exterior.coords), closed=True, **kwargs))


def draw_avionics_features(ax, z=6):
    ex, ey = AP.ellipse_center
    ew, eh = AP.ellipse_size
    ax.add_patch(Ellipse((ex, ey), ew, eh, facecolor="white", edgecolor="black", lw=0.7, zorder=z))
    sx, sy = AP.slot_center
    sw, sh = AP.slot_size
    rc = AP.slot_corner_radius
    ax.add_patch(FancyBboxPatch((sx - sw / 2 + rc, sy - sh / 2 + rc), sw - 2 * rc, sh - 2 * rc, boxstyle=f"round,pad={rc},rounding_size={rc}", facecolor="white", edgecolor="black", lw=0.7, zorder=z))
    for x, y in AP.mount_points():
        ax.add_patch(Circle((x, y), AP.mount_hole_dia / 2, facecolor="white", edgecolor="black", lw=0.6, zorder=z))
    for x, y in AP.pattern6_points:
        ax.add_patch(Circle((x, y), AP.pattern6_hole_dia / 2, facecolor="white", edgecolor="black", lw=0.6, zorder=z))
    for x, y in AP.pattern2_points:
        ax.add_patch(Circle((x, y), AP.pattern2_hole_dia / 2, facecolor="white", edgecolor="black", lw=0.6, zorder=z))


def fig_bottom():
    fig, ax = plt.subplots(figsize=(11, 13), dpi=130)
    ax.add_patch(Rectangle((-BP.width_x / 2, -BP.depth_y / 2), BP.width_x, BP.depth_y, facecolor=DARK, edgecolor="black", lw=1.0))
    draw_bottom_holes(ax)
    draw_bottom_cutouts(ax)
    setup_axes(ax, "Bottom Plate — 380 × 480 × 3 mm (top view, z = 0)", "Origin at centre; +X right, +Y up. All dimensions in mm.")
    ax.set_xlim(-230, 280)
    ax.set_ylim(-275, 295)
    # dimension lines
    ax.annotate("", xy=(-190, 262), xytext=(190, 262), arrowprops=dict(arrowstyle="<->", lw=1.0))
    ax.text(0, 268, "380", ha="center", fontsize=10)
    ax.annotate("", xy=(222, -240), xytext=(222, 240), arrowprops=dict(arrowstyle="<->", lw=1.0))
    ax.text(230, 0, "480", va="center", rotation=90, fontsize=10)
    notes = [
        "41 diagonal-grid points at 10 mm pitch along both axes (X-pattern)",
        "  orange: 21 inner M3 press-fit nut seats (k=0..5): Ø4.2 × 1.5 deep from top + Ø3.0 through",
        "  white: 20 outer Ø3.0 through holes (k=6..10), exposed around the Avionics Plate",
        "blue rings: 4 × Ø5.4 standoff holes at (±100, 0), (0, ±100)",
        "white near centre: 4 × Ø6 holes at (±12.2, ±15.7)",
        "connector cut-outs (both plates): ellipse 35 × 15 at (0, +80); rounded slot 50 × 20 R5 at (0, -55)",
    ]
    fig.text(0.03, 0.035, "\n".join(notes), fontsize=9.5, va="bottom", family="monospace")
    fig.subplots_adjust(bottom=0.22)
    fig.savefig(OUT / "bottom_plate_top.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig_avionics():
    fig, ax = plt.subplots(figsize=(11, 11), dpi=130)
    draw_avionics_outline(ax, facecolor=PLATE, edgecolor="black", lw=1.0)
    draw_avionics_features(ax)
    setup_axes(ax, "Avionics Plate — rounded diamond, 210 tip-to-tip × 3 mm thick (top view, z = 11..14)", "45° square with R5 tips centred at (±100,0),(0,±100); bounding box 210 × 210 mm.")
    ax.set_xlim(-190, 220)
    ax.set_ylim(-180, 190)
    ax.annotate("", xy=(-105, 138), xytext=(105, 138), arrowprops=dict(arrowstyle="<->", lw=1.0))
    ax.text(0, 144, "210 (tip to tip)", ha="center", fontsize=10)
    notes = [
        "4 × Ø3.0 mounting holes at (±100, 0), (0, ±100) — bolt to standoffs/sleeves",
        "2 connector cut-outs: ellipse 35 × 15 at (0, +80); rounded slot 50 × 20 R5 at (0, -55)",
        "4 × Ø6.0 holes at (±12.2, ±15.7)",
        "4 × Ø2.0 holes at (±21.5, -26) and (±21.5, +32)  [43 × 58 mm pattern]",
        "Thickness 3 mm; bottom face z = 11, top face z = 14",
    ]
    fig.text(0.03, 0.035, "\n".join(notes), fontsize=9.5, va="bottom", family="monospace")
    fig.subplots_adjust(bottom=0.2)
    fig.savefig(OUT / "avionics_plate_top.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig_assembly_top():
    fig, ax = plt.subplots(figsize=(11, 13), dpi=130)
    ax.add_patch(Rectangle((-BP.width_x / 2, -BP.depth_y / 2), BP.width_x, BP.depth_y, facecolor=DARK, edgecolor="black", lw=1.0, zorder=1))
    draw_bottom_holes(ax)
    draw_bottom_cutouts(ax)
    draw_avionics_outline(ax, facecolor=PLATE, edgecolor="black", lw=1.0, alpha=0.82, zorder=8)
    # avionics features drawn on top
    # hide bottom cutouts showing through avionics plate? keep visible below as white; draw avionics features on top
    draw_avionics_features(ax, z=21)
    for p in AP.pattern6_points:
        pass
    # draw standoffs / sleeves on top at cardinal points
    for x, y in BP.standoff_points():
        ax.add_patch(Circle((x, y), ST.sleeve_od / 2, facecolor="none", edgecolor="#1f5fa8", lw=2.0, zorder=20))
        ax.add_patch(Circle((x, y), ST.sleeve_id / 2, facecolor="none", edgecolor="#1f5fa8", lw=0.8, ls="--", zorder=20))
    setup_axes(ax, "Recovered assembly — top view (Avionics Plate shown semi-transparent)", "Exploded in Z for clarity: Bottom Plate at z = -3..0, sleeves 0..11, Avionics Plate 11..14.")
    ax.set_xlim(-230, 280)
    ax.set_ylim(-275, 295)
    notes = [
        "Bottom Plate (380 × 480 × 3, dark) at z = -3..0",
        "Avionics Plate (rounded diamond, 210 × 210 × 3, light blue) at z = 11..14",
        "At each blue ring (±100, 0), (0, ±100): sleeve OD10 / ID5.5 × 11 mm + McMaster 93090A646 standoff from below + M3 screw from above",
        "21 inner grid points carry McMaster 95117A499 M3 press-fit nuts (orange, hidden under the Avionics Plate in plan)",
        "Connector cut-outs align through both plates: ellipse at (0, +80), rounded slot at (0, -55)",
    ]
    fig.text(0.03, 0.035, "\n".join(notes), fontsize=9.5, va="bottom", family="monospace")
    fig.subplots_adjust(bottom=0.22)
    fig.savefig(OUT / "assembly_top.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig_elevation():
    fig, ax = plt.subplots(figsize=(12, 6.2), dpi=130)
    ax.set_facecolor(BG)
    # Bottom plate section
    ax.add_patch(Rectangle((-190, -3), 380, 3, facecolor=DARK, edgecolor="black", lw=0.8))
    # Cut the standoff holes visually by drawing background rectangles
    for x in (-100, 100):
        ax.add_patch(Rectangle((x - 2.7, -3.05), 5.4, 3.1, facecolor=BG, edgecolor="none", zorder=5))
    # Sleeves
    for x in (-100, 100):
        ax.add_patch(Rectangle((x - 5, 0), 10, 11, facecolor="#c9cede", edgecolor="black", lw=0.8, alpha=0.95, zorder=2))
        ax.add_patch(Rectangle((x - 2.75, 0), 5.5, 11, facecolor=BG, edgecolor="none", zorder=3))
    # Avionics plate section with mounting holes clearance
    ax.add_patch(Rectangle((-105, 11), 210, 3, facecolor=PLATE, edgecolor="black", lw=0.8, zorder=4))
    for x in (-100, 100):
        ax.add_patch(Rectangle((x - 1.5, 10.95), 3.0, 3.1, facecolor=BG, edgecolor="none", zorder=5))
    # Press-fit standoffs (flange + body, simplified) at ±100
    for x in (-100, 100):
        # body
        ax.add_patch(Rectangle((x - 2.7, -3), 5.4, 13.55, facecolor="#d5d8dd", edgecolor="black", lw=0.8, zorder=6))
        ax.add_patch(Rectangle((x - 1.5, -3), 3.0, 13.55, facecolor=BG, edgecolor="none", zorder=7))
        # hex flange
        ax.add_patch(Rectangle((x - 3.2, -3.64), 6.4, 0.64, facecolor="#b9bdc4", edgecolor="black", lw=0.8, zorder=8))
        # implied screw (not in original export)
        ax.add_patch(Rectangle((x - 1.5, 10.0), 3.0, 6.8, facecolor="#e9b44c", edgecolor="black", lw=0.5, zorder=9))
        ax.add_patch(Rectangle((x - 3.0, 14.0), 6.0, 2.8, facecolor="#e9b44c", edgecolor="black", lw=0.5, zorder=9))
    ax.set_xlim(-215, 215)
    ax.set_ylim(-15, 31)
    ax.set_aspect("auto")
    ax.set_yticks([])
    ax.set_xticks([-190, -100, 0, 100, 190])
    ax.tick_params(labelsize=8)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.set_title("Stack-up section through Y = 0 (schematic; not to scale)", fontsize=13, pad=12)
    # dimension annotations
    ax.annotate("Bottom Plate 3 mm (z = -3..0)", xy=(0, -1.5), xytext=(0, -10), ha="center", fontsize=9, arrowprops=dict(arrowstyle="->", lw=0.8))
    ax.annotate("sleeve Ø10 / Ø5.5 × 11 (z = 0..11)", xy=(0, 5.5), xytext=(-70, 23), ha="center", fontsize=9, arrowprops=dict(arrowstyle="->", lw=0.8))
    ax.annotate("Avionics Plate 3 mm (z = 11..14)", xy=(45, 12.5), xytext=(50, 26), ha="center", fontsize=9, arrowprops=dict(arrowstyle="->", lw=0.8))
    ax.annotate("93090A646 press-fit standoff\n(hex flange under plate)", xy=(100, -3.3), xytext=(155, -7), ha="center", fontsize=9, arrowprops=dict(arrowstyle="->", lw=0.8))
    ax.annotate("implied M3 screw\n(shown orange; not in export)", xy=(100, 15), xytext=(155, 13), ha="center", fontsize=9, arrowprops=dict(arrowstyle="->", lw=0.8))
    fig.tight_layout()
    fig.savefig(OUT / "assembly_elevation.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    fig_bottom()
    fig_avionics()
    fig_assembly_top()
    fig_elevation()
    print("Wrote figures to", OUT)
