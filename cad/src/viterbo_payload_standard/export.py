"""Export helpers shared by the CLI and examples (build123d)."""

from __future__ import annotations

from pathlib import Path

from build123d import export_step as _bd_export_step
from build123d import export_stl as _bd_export_stl


def export_step(part, path: str | Path) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    _bd_export_step(part, str(path))
    return path


def export_stl(
    part,
    path: str | Path,
    tolerance: float = 0.05,
    angular_tolerance: float = 0.1,
) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    _bd_export_stl(part, str(path), tolerance=tolerance, angular_tolerance=angular_tolerance)
    return path


def export_assembly_step(assembly, path: str | Path) -> Path:
    """Export a build123d Compound/Part assembly to STEP."""
    return export_step(assembly, path)
