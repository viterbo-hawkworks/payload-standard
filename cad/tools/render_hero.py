import sys
from pathlib import Path

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection

ROOT = Path(__file__).resolve().parents[1]  # cad/
sys.path.insert(0, str(ROOT / "src"))
from viterbo_payload_standard import (
    bottom_plate,
    avionics_plate,
    spacer_sleeve,
    standoff_simplified,
    press_fit_insert_simplified,
    DEFAULT_BOTTOM_PLATE as BP,
)

from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_FACE, TopAbs_REVERSED
from OCP.TopoDS import TopoDS
from OCP.BRep import BRep_Tool
from OCP.TopLoc import TopLoc_Location


def tessellate(shape, deflection=0.35, angular=0.35):
    if hasattr(shape, "wrapped"):
        shape = shape.wrapped
    BRepMesh_IncrementalMesh(shape, deflection, False, angular, True)
    tris = []
    ex = TopExp_Explorer(shape, TopAbs_FACE)
    while ex.More():
        face = TopoDS.Face_s(ex.Current())
        loc = TopLoc_Location()
        tri = BRep_Tool.Triangulation_s(face, loc)
        if tri is not None:
            trsf = loc.Transformation()
            pts = np.array(
                [
                    (tri.Node(i).Transformed(trsf).X(),
                     tri.Node(i).Transformed(trsf).Y(),
                     tri.Node(i).Transformed(trsf).Z())
                    for i in range(1, tri.NbNodes() + 1)
                ],
                dtype=float,
            )
            rev = face.Orientation() == TopAbs_REVERSED
            for k in range(1, tri.NbTriangles() + 1):
                a, b, c = tri.Triangle(k).Get()
                p0, p1, p2 = pts[a - 1], pts[b - 1], pts[c - 1]
                if rev:
                    p1, p2 = p2, p1
                tris.append((p0, p1, p2))
        ex.Next()
    return np.array(tris, dtype=float)


def translate(tris, dx=0.0, dy=0.0, dz=0.0):
    return tris + np.array([dx, dy, dz], dtype=float)


def build_layers():
    # back-to-front layer order
    layers = []

    bottom = translate(tessellate(bottom_plate().val(), 0.3, 0.3), 0, 0, 0)
    layers.append(("Bottom Plate", [(bottom, np.array([0.39, 0.45, 0.53]))]))

    middle = []
    ins = tessellate(press_fit_insert_simplified().val(), 0.12, 0.25)
    for p in BP.insert_points():
        middle.append((translate(ins, p.x, p.y, 0.0), np.array([1.0, 0.62, 0.20])))
    standoff = tessellate(standoff_simplified().val(), 0.12, 0.25)
    for p in BP.standoff_points():
        middle.append((translate(standoff, p[0], p[1], 0.0), np.array([0.86, 0.63, 0.32])))
    layers.append(("Inserts & standoffs", middle))

    sleeves = []
    sleeve = tessellate(spacer_sleeve().val(), 0.15, 0.25)
    for p in BP.standoff_points():
        sleeves.append((translate(sleeve, p[0], p[1], 18.0), np.array([0.72, 0.80, 0.89])))
    layers.append(("Sleeves", sleeves))

    avionics = translate(tessellate(avionics_plate().val(), 0.22, 0.28), 0, 0, 70.0)
    layers.append(("Avionics Plate", [(avionics, np.array([0.74, 0.83, 0.94]))]))
    return layers


CAM = np.array([1.15, -1.45, 1.15])
CAM = CAM / np.linalg.norm(CAM)
FORWARD = -CAM
WORLD_UP = np.array([0.0, 0.0, 1.0])
RIGHT = np.cross(FORWARD, WORLD_UP)
RIGHT /= np.linalg.norm(RIGHT)
UP = np.cross(RIGHT, FORWARD)
UP /= np.linalg.norm(UP)
LIGHT = np.array([-0.45, -0.8, 1.15])
LIGHT /= np.linalg.norm(LIGHT)
FILL = np.array([0.15, -0.4, 0.9])
FILL /= np.linalg.norm(FILL)


def project(points):
    return np.stack([points @ RIGHT, points @ UP], axis=-1)


def triangle_normals(tris):
    n = np.cross(tris[:, 1] - tris[:, 0], tris[:, 2] - tris[:, 0])
    ln = np.linalg.norm(n, axis=1, keepdims=True)
    ln[ln == 0] = 1.0
    return n / ln


def shade_colors(norms, base):
    lam = np.clip(norms @ LIGHT, 0.0, 1.0)
    fill = 0.5 + 0.5 * (norms @ FILL)
    shade = 0.34 + 0.58 * lam + 0.14 * fill
    return np.clip(base[None, :] * shade[:, None], 0.0, 1.0)


def collect_front_faces(layers):
    """Return list of (polys2d, colors, depth) for each layer, with backfaces culled."""
    out = []
    all_xy = []
    for name, parts in layers:
        polys = []
        cols = []
        deps = []
        for tris, base in parts:
            n = triangle_normals(tris)
            front = (n @ CAM) > 0.0  # outward normal towards camera
            t = tris[front]
            if len(t) == 0:
                continue
            c = shade_colors(n[front], base)
            scr = project(t.reshape(-1, 3)).reshape(-1, 3, 2)
            d = t.mean(axis=1) @ CAM
            order = np.argsort(d)
            polys.append(scr[order])
            cols.append(c[order])
            deps.append(d[order])
        if not polys:
            continue
        P = np.concatenate(polys, axis=0)
        C = np.concatenate(cols, axis=0)
        all_xy.append(P.reshape(-1, 2))
        out.append((name, P, C))
    bounds = np.concatenate(all_xy, axis=0)
    return out, bounds.min(axis=0), bounds.max(axis=0)


def main():
    layers = build_layers()
    draw_layers, mn, mx = collect_front_faces(layers)

    fig = plt.figure(figsize=(16, 9.6), dpi=150, facecolor="#08101c")
    # gradient background at figure pixel level
    H_px, W_px = int(fig.get_figheight() * fig.dpi), int(fig.get_figwidth() * fig.dpi)
    yy, xx = np.mgrid[0:H_px, 0:W_px]
    u = xx / W_px
    v = yy / H_px
    r = 0.030 + 0.035 * (1 - u) * (1 - v) + 0.02 * (1 - v)
    g = 0.050 + 0.06 * (1 - u) * (1 - v) + 0.035 * (1 - v)
    b = 0.085 + 0.10 * (1 - u) * (1 - v) + 0.055 * (1 - v)
    # soft glow behind scene
    glow = np.exp(-(((u - 0.42) / 0.34) ** 2 + ((v - 0.55) / 0.34) ** 2))
    r = np.clip(r + 0.025 * glow, 0, 1)
    g = np.clip(g + 0.045 * glow, 0, 1)
    b = np.clip(b + 0.075 * glow, 0, 1)
    bg = np.dstack([r, g, b, np.ones_like(r)])
    fig.figimage(bg, xo=0, yo=0, origin="upper", zorder=-10)

    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_facecolor("none")
    ax.set_axis_off()

    span = mx - mn
    xlim = (mn[0] - 0.05 * span[0], mx[0] + 0.80 * span[0])
    ylim = (mn[1] - 0.12 * span[1], mx[1] + 0.26 * span[1])
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)

    for name, P, C in draw_layers:
        ax.add_collection(
            PolyCollection(P, facecolors=C, edgecolors=C, linewidths=0.3, antialiased=True, zorder=2)
        )

    x0, x1 = ax.get_xlim()
    y0, y1 = ax.get_ylim()
    W, H = x1 - x0, y1 - y0

    def at(fx, fy):
        return (x0 + fx * W, y0 + fy * H)

    def P3(world):
        return project(np.array([world], dtype=float))[0]

    def callout(world, fx, fy, title, body, ha="left"):
        xa, ya = P3(world)
        xt, yt = at(fx, fy)
        ax.annotate(
            title,
            xy=(xa, ya),
            xytext=(xt, yt),
            textcoords="data",
            color="#f2f6fb",
            fontsize=13,
            weight="bold",
            ha=ha,
            va="top",
            zorder=20,
            bbox=dict(boxstyle="round,pad=0.45", facecolor="#0d1726", edgecolor="#33465f", linewidth=1.0, alpha=0.95),
            arrowprops=dict(arrowstyle="-", color="#859bb5", linewidth=1.1, shrinkA=2, shrinkB=3, alpha=0.9),
        )
        if body:
            ax.text(xt, yt - 0.035 * H, body, color="#9fb1c8", fontsize=10.5, ha=ha, va="top", linespacing=1.45, zorder=20)

    # Title block (figure coordinates)
    fig.text(0.045, 0.955, "HAWKWORKS", color="#f0a23a", fontsize=15, weight="bold", va="top")
    fig.text(0.045, 0.920, "Payload Standard", color="#f2f6fb", fontsize=34, weight="bold", va="top")
    fig.text(0.047, 0.868, "Viterbo University · HW-610 / HW-620 / HW-630", color="#9fb1c8", fontsize=12, va="top")
    fig.text(0.047, 0.840, "M3 X-grid on a 10 mm pitch · 14.142 mm diagonal · 11 mm stack", color="#9fb1c8", fontsize=12, va="top")

    # Callouts
    callout((40.0, 40.0, 84.0), 0.72, 0.80, "Avionics Plate",
            "Rounded diamond · any material you want\nSame wire cut-outs as the Bottom Plate")
    callout((0.0, 80.0, 84.0), 0.72, 0.58, "Wire cut-outs",
            "Oval toward +Y: general wiring\nRounded slot toward −Y: big servo plugs")
    callout((100.0, 0.0, 29.0), 0.72, 0.375, "Sleeves + press-fit standoffs",
            "Sleeve OD 10 / ID 5.5 × 11 mm · 93090A646\nSets the 11 mm gap above the Bottom Plate")
    callout((170.0, 220.0, 0.0), 0.72, 0.16, "Bottom Plate = airframe bottom plate",
            "Carbon-fibre sheet, 3 mm default · 380 × 480 mm\nM3 holes are just holes — no payload standoffs")
    callout((-50.0, -50.0, 1.0), 0.045, 0.155, "M3 X-grid",
            "10 mm pitch in X and Y → 14.142 mm diagonally\nAs many holes as fit the frame · positions locked")

    out = ROOT.parent / "docs" / "images" / "hero_exploded.png"
    fig.savefig(out, dpi=150, facecolor=fig.get_facecolor())
    print("saved", out)


if __name__ == "__main__":
    main()
