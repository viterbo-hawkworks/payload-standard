"""Parametric Python CAD for the recovered Viterbo HawkWorks Payload Standard.

See README.md and AGENTS.md in this package directory, and ../.. /standard.md
for the recovered specification.
"""

from .dims import (
    AvionicsPlateSpec,
    BottomPlateSpec,
    StackSpec,
    StandardPoint,
    DEFAULT_AVIONICS_PLATE,
    DEFAULT_BOTTOM_PLATE,
    DEFAULT_STACK,
)
from .parts import (
    avionics_plate,
    bottom_plate,
    build_assembly,
    press_fit_insert_simplified,
    spacer_sleeve,
    standoff_simplified,
)
from .mounts import mount_plate, standard_points
from .export import export_assembly_step, export_step, export_stl

__version__ = "0.1.0"

__all__ = [
    "AvionicsPlateSpec",
    "BottomPlateSpec",
    "StackSpec",
    "StandardPoint",
    "DEFAULT_AVIONICS_PLATE",
    "DEFAULT_BOTTOM_PLATE",
    "DEFAULT_STACK",
    "avionics_plate",
    "bottom_plate",
    "build_assembly",
    "press_fit_insert_simplified",
    "spacer_sleeve",
    "standoff_simplified",
    "mount_plate",
    "standard_points",
    "export_assembly_step",
    "export_step",
    "export_stl",
]
