"""Core module - Basic AutoCAD operations."""

from .raster import (
    attach_raster,
    get_raster_info,
    set_raster_display,
    detach_raster,
)
from .draw_order import set_draw_order
from .geometry import create_arc, create_ellipse, ellipse_from_axis_points

__all__ = [
    'attach_raster',
    'get_raster_info',
    'set_raster_display',
    'detach_raster',
    'set_draw_order',
    'create_arc',
    'create_ellipse',
    'ellipse_from_axis_points'
]
