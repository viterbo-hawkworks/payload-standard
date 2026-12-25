"""Export helpers shared by the CLI and examples."""

from __future__ import annotations

import warnings
from pathlib import Path

import cadquery as cq


def export_step(part, path: str | Path) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    cq.exporters.export(part, str(path), exportType="STEP")
    return path


def export_stl(part, path: str | Path, tolerance: float = 0.05, angular_tolerance: float = 0.1) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    cq.exporters.export(
        part,
        str(path),
        exportType="STL",
        tolerance=tolerance,
        angularTolerance=angular_tolerance,
    )
    return path


def export_assembly_step(assembly: cq.Assembly, path: str | Path) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", FutureWarning)
        if hasattr(assembly, "export"):
            assembly.export(str(path), exportType="STEP")
        else:  # CadQuery 2.x
            assembly.save(str(path), exportType="STEP")
    return path
