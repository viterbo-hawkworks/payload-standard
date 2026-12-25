#!/usr/bin/env python3
"""Build models/payload_standard.glb for the shared FortneyMFG hardware-viewer.

Source geometry: the HAWK WORKS Payload Standard CadQuery-independent build123d model in
`cad/`. No external CAD download is needed; the original Fusion 360 export is archived in
`source/fusion-export-2026-12-25/`.

Coordinate conversion: build123d/STEP frame is Z up (mm); glTF is Y up (metres):
    gltf = (x, z, -y) / 1000

Nodes in the GLB (viewer.json references these names):
  plates/   bottom_plate, avionics_plate
  hardware/ standoffs, sleeves, m3_inserts

Requirements: build123d >= 0.15 and pygltflib (already in a clean build123d env).
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "cad" / "src"))

from pygltflib import (  # noqa: E402
    Accessor,
    Asset,
    Attributes,
    Buffer,
    BufferView,
    GLTF2,
    Material,
    Mesh,
    Node,
    PbrMetallicRoughness,
    Primitive,
    Scene,
)

from viterbo_payload_standard import (  # noqa: E402
    DEFAULT_BOTTOM_PLATE as BP,
    avionics_plate,
    bottom_plate,
    press_fit_insert_simplified,
    spacer_sleeve,
    standoff_simplified,
)

OUT = ROOT / "models" / "payload_standard.glb"

# Linear RGB, metallic, roughness — HAWK WORKS colours for the reference assembly.
MATERIALS = {
    "bottom_plate": ((0.105, 0.130, 0.165), 0.20, 0.58),
    "avionics_plate": ((0.520, 0.620, 0.740), 0.35, 0.40),
    "standoffs": ((0.680, 0.450, 0.180), 0.85, 0.30),
    "sleeves": ((0.560, 0.600, 0.660), 0.80, 0.32),
    "m3_inserts": ((0.840, 0.430, 0.140), 0.78, 0.33),
}

TESSELLATE_TOL = 0.25
TESSELLATE_ANG = 0.35


def tessellate_shape(shape):
    """Return (T,3,3) triangles in mm from a build123d shape."""
    verts, tris = shape.tessellate(TESSELLATE_TOL, TESSELLATE_ANG)
    pts = np.array([(v.X, v.Y, v.Z) for v in verts], dtype=np.float64)
    out = []
    for a, b, c in tris:
        p0, p1, p2 = pts[a], pts[b], pts[c]
        # drop degenerate triangles
        if np.linalg.norm(np.cross(p1 - p0, p2 - p0)) > 1e-12:
            out.append((p0, p1, p2))
    return np.asarray(out, dtype=np.float64)


def node_triangles(name):
    """Return triangles for a viewer node in mm, Z-up."""
    if name == "bottom_plate":
        return [tessellate_shape(bottom_plate())]
    if name == "avionics_plate":
        return [tessellate_shape(avionics_plate())]
    if name == "sleeves":
        return [
            tessellate_shape(spacer_sleeve(x=x, y=y))
            for x, y in BP.standoff_points()
        ]
    if name == "standoffs":
        return [
            tessellate_shape(standoff_simplified(x=x, y=y))
            for x, y in BP.standoff_points()
        ]
    if name == "m3_inserts":
        return [
            tessellate_shape(press_fit_insert_simplified(x=p.x, y=p.y))
            for p in BP.insert_points()
        ]
    raise ValueError(name)


def to_gltf_y_up(tris_mm):
    """Convert (T,3,3) mm Z-up triangles to glTF Y-up metres."""
    p = tris_mm.reshape(-1, 3) / 1000.0
    return np.stack([p[:, 0], p[:, 2], -p[:, 1]], axis=-1).reshape(-1, 3, 3)


class GLB:
    def __init__(self) -> None:
        self.groups: dict[str, list[str]] = {
            "plates": ["bottom_plate", "avionics_plate"],
            "hardware": ["standoffs", "sleeves", "m3_inserts"],
        }
        self.materials: dict[str, int] = {}
        self.gltf = GLTF2(
            asset=Asset(version="2.0", generator="HAWK WORKS payload-standard tools/generate_viewer_model.py (build123d)"),
            scene=0,
            scenes=[],
            nodes=[],
            meshes=[],
            materials=[],
            accessors=[],
            bufferViews=[],
            buffers=[],
        )
        self.blob = bytearray()
        self.triangles = 0

    def _add_view(self, data: bytes, target: int) -> int:
        while len(self.blob) % 4:
            self.blob.append(0)
        off = len(self.blob)
        self.blob.extend(data)
        self.gltf.bufferViews.append(
            BufferView(buffer=0, byteOffset=off, byteLength=len(data), target=target)
        )
        return len(self.gltf.bufferViews) - 1

    def _material(self, name: str) -> int:
        if name not in self.materials:
            rgb, metal, rough = MATERIALS[name]
            self.gltf.materials.append(
                Material(
                    name=name,
                    pbrMetallicRoughness=PbrMetallicRoughness(
                        baseColorFactor=[rgb[0], rgb[1], rgb[2], 1.0],
                        metallicFactor=metal,
                        roughnessFactor=rough,
                    ),
                    doubleSided=True,
                )
            )
            self.materials[name] = len(self.gltf.materials) - 1
        return self.materials[name]

    def add_node_mesh(self, node_name: str):
        chunks = node_triangles(node_name)
        tris = np.concatenate(chunks, axis=0)
        # Drop degenerate triangles.
        e1 = tris[:, 1] - tris[:, 0]
        e2 = tris[:, 2] - tris[:, 0]
        n = np.cross(e1, e2)
        ln = np.linalg.norm(n, axis=1)
        ok = ln > 1e-12
        tris = tris[ok]
        n = n[ok] / ln[ok, None]
        tris_m = to_gltf_y_up(tris)
        # normals: same Z-up -> Y-up rotation
        normals = np.stack([n[:, 0], n[:, 2], -n[:, 1]], axis=-1)
        verts = tris_m.reshape(-1, 3)
        vnorms = np.repeat(normals, 3, axis=0)
        # Weld identical (position, normal) pairs.
        pkey = np.round(verts * 1e6).astype(np.int64)
        nkey = np.round(vnorms * 1000).astype(np.int64)
        keys = np.hstack([pkey, nkey])
        _, first, inv = np.unique(keys, axis=0, return_index=True, return_inverse=True)
        vpos = verts[first].astype(np.float32)
        vnrm = vnorms[first].astype(np.float32)
        vnrm = (vnrm / np.maximum(np.linalg.norm(vnrm, axis=1, keepdims=True), 1e-12)).astype(np.float32)
        idx = inv.astype(np.uint32)

        pv = self._add_view(vpos.tobytes(), 34962)
        nv = self._add_view(vnrm.tobytes(), 34962)
        iv = self._add_view(idx.tobytes(), 34963)
        self.gltf.accessors.append(
            Accessor(
                bufferView=pv,
                componentType=5126,
                count=len(vpos),
                type="VEC3",
                min=[float(v) for v in vpos.min(axis=0)],
                max=[float(v) for v in vpos.max(axis=0)],
            )
        )
        self.gltf.accessors.append(
            Accessor(bufferView=nv, componentType=5126, count=len(vnrm), type="VEC3")
        )
        self.gltf.accessors.append(
            Accessor(bufferView=iv, componentType=5125, count=len(idx), type="SCALAR")
        )
        self.gltf.meshes.append(
            Mesh(
                name=node_name,
                primitives=[
                    Primitive(
                        attributes=Attributes(
                            POSITION=len(self.gltf.accessors) - 3,
                            NORMAL=len(self.gltf.accessors) - 2,
                        ),
                        indices=len(self.gltf.accessors) - 1,
                        material=self._material(node_name),
                        mode=4,
                    )
                ],
            )
        )
        self.triangles += len(idx) // 3
        return len(self.gltf.meshes) - 1

    def write(self, path: Path) -> None:
        root_children = []
        for group_name, node_names in self.groups.items():
            group_children = []
            for node_name in node_names:
                mesh_idx = self.add_node_mesh(node_name)
                self.gltf.nodes.append(Node(name=node_name, mesh=mesh_idx))
                group_children.append(len(self.gltf.nodes) - 1)
            self.gltf.nodes.append(Node(name=group_name, children=group_children))
            root_children.append(len(self.gltf.nodes) - 1)
        self.gltf.nodes.append(Node(name="payload_standard", children=root_children))
        self.gltf.scenes.append(Scene(name="HAWK WORKS Payload Standard", nodes=[len(self.gltf.nodes) - 1]))
        self.gltf.buffers = [Buffer(byteLength=len(self.blob))]
        self.gltf.set_binary_blob(bytes(self.blob))
        path.parent.mkdir(parents=True, exist_ok=True)
        self.gltf.save_binary(str(path))
        print(
            f"wrote {path.relative_to(ROOT)} ({len(self.blob)/1e6:.2f} MB, "
            f"{self.triangles} triangles, {len(self.gltf.nodes)} nodes)"
        )


def main() -> None:
    glb = GLB()
    glb.write(OUT)


if __name__ == "__main__":
    main()
