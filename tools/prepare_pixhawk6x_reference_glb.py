#!/usr/bin/env python3
"""Prepare the Pixhawk 6X reference GLB for the Payload Standard viewer.

Source: ../pixhawk-6x-reference/models/pixhawk6x_basev2a.glb (converted there from
Holybro's official pixhawk6x-REV8-basev2-A-rc08.stp). See
https://github.com/viterbo-hawkworks/pixhawk-6x-reference for provenance and rights notes.

Changes baked into models/pixhawk6x_reference.glb:
  * rotate -90 deg about Y, mapping source (x, y, z) to (-z, y + 19.8 mm, x - 3 mm), so the
    baseboard's long axis runs along the Payload Standard Z axis with its front panel facing
    +Z, and the 6X module's four mounting holes line up with the Avionics Plate Ø6 access holes;
  * the +19.8 mm Y shift puts the baseboard bottom just above the Avionics Plate top face
    (Y = 14 mm) and the -3 mm Z shift centres the module PCB on the plate;
  * detach the long side bracket (baseboard_ports__base_bracket) so it does not hang through
    the plate.

Coordinates: glTF metres, Y up. Run with pygltflib + numpy.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pygltflib

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SRC = ROOT.parent / "pixhawk-6x-reference" / "models" / "pixhawk6x_basev2a.glb"
DEFAULT_OUT = ROOT / "models" / "pixhawk6x_reference.glb"

Y_OFFSET_M = 0.0198
Z_OFFSET_M = 0.0030
BRACKET_NODE = "baseboard_ports__base_bracket"


def transform_positions(arr: np.ndarray) -> np.ndarray:
    out = np.empty_like(arr)
    out[:, 0] = -arr[:, 2] + 0.0
    out[:, 1] = arr[:, 1] + Y_OFFSET_M
    out[:, 2] = arr[:, 0] - Z_OFFSET_M
    return out


def transform_normals(arr: np.ndarray) -> np.ndarray:
    out = np.empty_like(arr)
    out[:, 0] = -arr[:, 2]
    out[:, 1] = arr[:, 1]
    out[:, 2] = arr[:, 0]
    return out


def accessor_bytes(g, acc):
    bv = g.bufferViews[acc.bufferView]
    base = (bv.byteOffset or 0) + (acc.byteOffset or 0)
    ncomp = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}[acc.type]
    dtype = {5126: np.float32, 5125: np.uint32, 5123: np.uint16}[acc.componentType]
    return base, acc.count * ncomp, dtype


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", type=Path, default=DEFAULT_SRC)
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = ap.parse_args()

    g = pygltflib.GLTF2().load(args.src)
    blob = bytearray(g.binary_blob())

    # 1) Remove the side bracket from the scene graph (leave its data orphaned; simpler and safe).
    bracket_idx = next((i for i, n in enumerate(g.nodes) if n.name == BRACKET_NODE), None)
    if bracket_idx is not None:
        for n in g.nodes:
            if n.children and bracket_idx in n.children:
                n.children = [c for c in n.children if c != bracket_idx]
        print(f"detached {BRACKET_NODE} (node {bracket_idx})")

    # 2) Bake rotation + translation into all POSITION / NORMAL accessors.
    done_pos, done_nrm = set(), set()
    for mesh in g.meshes:
        for prim in mesh.primitives:
            pos_i = prim.attributes.POSITION
            nrm_i = prim.attributes.NORMAL
            if pos_i is not None and pos_i not in done_pos:
                done_pos.add(pos_i)
                acc = g.accessors[pos_i]
                off, count, dtype = accessor_bytes(g, acc)
                arr = np.frombuffer(blob, dtype=dtype, count=count, offset=off).reshape(-1, 3).astype(np.float64)
                arr = transform_positions(arr).astype(np.float32)
                blob[off:off + arr.nbytes] = arr.tobytes()
                acc.min = [float(v) for v in arr.min(axis=0)]
                acc.max = [float(v) for v in arr.max(axis=0)]
            if nrm_i is not None and nrm_i not in done_nrm:
                done_nrm.add(nrm_i)
                acc = g.accessors[nrm_i]
                off, count, dtype = accessor_bytes(g, acc)
                arr = np.frombuffer(blob, dtype=dtype, count=count, offset=off).reshape(-1, 3).astype(np.float64)
                arr = transform_normals(arr).astype(np.float32)
                blob[off:off + arr.nbytes] = arr.tobytes()

    g.set_binary_blob(bytes(blob))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    g.save_binary(str(args.out))
    print(f"wrote {args.out} ({len(blob) / 1e6:.2f} MB)")


if __name__ == "__main__":
    main()
