# Tool reference

**AutoCAD MCP v1.0.2** - 110 tools

> Generated from the tool registry of the server - the same names, texts and
> parameters Claude receives.
>
> [README](../README.md) | [CHANGELOG](../CHANGELOG.md)


---

## Table of Contents

### Connection & Info (3 tools)
- [get_drawing_info](#get_drawing_info)
- [get_server_status](#get_server_status)
- [cancel_active_command](#cancel_active_command)

### Drawing Management (10 tools)
- [list_open_drawings](#list_open_drawings)
- [switch_active_drawing](#switch_active_drawing)
- [recover_drawing](#recover_drawing)
- [open_drawing](#open_drawing)
- [new_drawing](#new_drawing)
- [save_drawing](#save_drawing)
- [save_drawing_as](#save_drawing_as)
- [close_drawing](#close_drawing)
- [undo](#undo)
- [redo](#redo)

### Geometry Creation (9 tools)
- [create_line](#create_line)
- [create_circle](#create_circle)
- [create_polyline](#create_polyline)
- [create_rectangle](#create_rectangle)
- [create_text](#create_text)
- [create_3dface](#create_3dface)
- [create_arc](#create_arc)
- [create_ellipse](#create_ellipse)
- [create_spline](#create_spline)

### Modify Operations (7 tools)
- [move_entities](#move_entities)
- [copy_entities](#copy_entities)
- [rotate_entities](#rotate_entities)
- [scale_entities](#scale_entities)
- [mirror_entities](#mirror_entities)
- [rectangular_array](#rectangular_array)
- [polar_array](#polar_array)

### Annotation & Compound Creation (22 tools)
- [create_point](#create_point)
- [get_variable](#get_variable)
- [set_variable](#set_variable)
- [match_properties](#match_properties)
- [align_entities](#align_entities)
- [manage_ucs](#manage_ucs)
- [manage_view](#manage_view)
- [manage_group](#manage_group)
- [create_boundary](#create_boundary)
- [create_region](#create_region)
- [load_linetype](#load_linetype)
- [create_text_style](#create_text_style)
- [create_dim_style](#create_dim_style)
- [manage_xref](#manage_xref)
- [export_to_drawing](#export_to_drawing)
- [place_along_curve](#place_along_curve)
- [create_mtext](#create_mtext)
- [create_hatch](#create_hatch)
- [create_dimension](#create_dimension)
- [create_leader](#create_leader)
- [create_table](#create_table)
- [create_block_definition](#create_block_definition)

### View & Output (9 tools)
- [zoom_view](#zoom_view)
- [regen_drawing](#regen_drawing)
- [list_layouts](#list_layouts)
- [set_active_layout](#set_active_layout)
- [create_layout](#create_layout)
- [rename_layout](#rename_layout)
- [delete_layout](#delete_layout)
- [create_viewport](#create_viewport)
- [export_pdf](#export_pdf)

### Command Line & AutoLISP (2 tools)
- [run_command](#run_command)
- [run_lisp](#run_lisp)

### Geometry Edits (11 tools)
- [offset_entities](#offset_entities)
- [explode_entities](#explode_entities)
- [join_entities](#join_entities)
- [break_entity](#break_entity)
- [trim_entity](#trim_entity)
- [lengthen_entity](#lengthen_entity)
- [edit_polyline](#edit_polyline)
- [stretch_entities](#stretch_entities)
- [extend_entity](#extend_entity)
- [fillet_entities](#fillet_entities)
- [chamfer_entities](#chamfer_entities)

### Entity Properties (5 tools)
- [set_entity_properties](#set_entity_properties)
- [edit_text](#edit_text)
- [set_block_attributes](#set_block_attributes)
- [set_draw_order](#set_draw_order)
- [set_hatch_properties](#set_hatch_properties)

### Measurement Operations (4 tools)
- [measure_distance](#measure_distance)
- [measure_entity_length](#measure_entity_length)
- [measure_entity_area](#measure_entity_area)
- [measure_angle](#measure_angle)

### Layer Management (9 tools)
- [create_layer](#create_layer)
- [get_all_layers](#get_all_layers)
- [set_current_layer](#set_current_layer)
- [set_layer_state](#set_layer_state)
- [set_layer_properties](#set_layer_properties)
- [rename_layer](#rename_layer)
- [delete_layer](#delete_layer)
- [purge_drawing](#purge_drawing)
- [audit_drawing](#audit_drawing)

### Entity Queries (7 tools)
- [query_entities](#query_entities)
- [remove_duplicates](#remove_duplicates)
- [delete_entities](#delete_entities)
- [select_entities](#select_entities)
- [pick_entities](#pick_entities)
- [find_crossings](#find_crossings)
- [get_entity](#get_entity)

### Block Operations (3 tools)
- [insert_block](#insert_block)
- [get_block_definitions](#get_block_definitions)
- [get_block_references](#get_block_references)

### Drawing Cleanup (2 tools)
- [flatten_to_zero](#flatten_to_zero)
- [clip_to_boundary](#clip_to_boundary)

### Raster Images (4 tools)
- [attach_raster](#attach_raster)
- [get_raster_info](#get_raster_info)
- [set_raster_display](#set_raster_display)
- [detach_raster](#detach_raster)

### External References (2 tools)
- [attach_xref](#attach_xref)
- [repair_reference_paths](#repair_reference_paths)

### PDF Import (1 tool)
- [import_pdf](#import_pdf)

---

## Connection & Info

### get_drawing_info

What is IN the active drawing: units, UCS and drawing scale, extents of model space incl. the Z range, entity counts by space, type and layer, layers (off / frozen / locked / empty / current), block definitions with insert counts, xrefs and raster images (with missing files), layouts. Read-only; one AutoLISP pass over all entities. For the server / AutoCAD state use get_server_status.

**Parameters:**

- `extents` (boolean, optional, default: True): Compute the model-space extents from every entity's bounding box (default true; false is faster on huge drawings)

### get_server_status

State of the MCP server and AutoCAD - not of the drawing content: server version and uptime, the tool modules loaded with their tool counts (core, plus every optional module present in this build), AutoCAD running (and how many acad.exe), whether it answers or is busy, a modal dialog waiting for the user, a command waiting at the command line, open drawings, the active drawing and the drawing MCP works on. Never waits for AutoCAD and never sends ESC, so it answers while AutoCAD is blocked. Use it at the start of a session and whenever tools report AutoCAD busy. For the drawing content use get_drawing_info.

**Parameters:** none

### cancel_active_command

Send ESC to AutoCAD to cancel a command waiting for input, or text typed but not entered in the command line - both block every other tool. Works while COM is blocked: then ESC is typed into AutoCAD's command line only, after verifying AutoCAD has the focus (it briefly comes to the front). Refused while a modal dialog is open - that is the user's to answer.

**Parameters:** none

---

## Drawing Management

### list_open_drawings

List every drawing open in the connected AutoCAD instance: index, name, full path (empty for a never-saved drawing), modified, read-only and which one is active. Works with no drawing open. Only drawings of THIS AutoCAD instance are visible - a drawing open in a second AutoCAD window is not listed.

**Parameters:** none

### switch_active_drawing

Make an open drawing the active one. Every later tool works on the active drawing. Reference it by index (from list_open_drawings), full path, or name (extension optional). With some add-ons loaded, AutoCAD works for up to a minute or more after a switch; the tool waits for that (up to wait_seconds) without interrupting it.

**Parameters:**

- `drawing` (string, required): Index, full path or name of an open drawing
- `wait_seconds` (number, optional, default: 180): How long to wait for AutoCAD to finish the switch

### recover_drawing

Open a DAMAGED drawing through AutoCAD's RECOVER - for a file that open_drawing refuses ('not valid', 'needs recovery', decryption error). AutoCAD salvages what it can and audits it; the recovered drawing opens under the file's name, NOT saved - the file on disk stays damaged until save_drawing / save_drawing_as (keep the damaged original: save under a new name). Returns errors found / fixed and AutoCAD's report. The user must answer the dialogs AutoCAD and its add-ons show (like open_drawing); the tool waits up to wait_seconds. Needs any drawing open to start from. For a drawing that opens but misbehaves use audit_drawing instead.

**Parameters:**

- `path` (string, required): Full path to the damaged .dwg/.dxf file
- `wait_seconds` (number, optional, default: 180): How long to wait (incl. user dialogs) before returning

### open_drawing

Open a DWG/DXF file and make it active (activates it instead if it is already open). When AutoCAD or an add-on shows a modal dialog for the opened drawing (some add-ons do for every drawing), the USER must answer it; this tool never answers it. It waits up to wait_seconds and reports the dialog title; if the time runs out the open continues in the background - ask the user to confirm the dialog, then call list_open_drawings.

**Parameters:**

- `path` (string, required): Full path to the .dwg/.dxf file
- `read_only` (boolean, optional, default: False): Open read-only
- `wait_seconds` (number, optional, default: 180): How long to wait for the open (incl. user dialogs) before returning

### new_drawing

Create a new drawing (optionally from a .dwt template) and make it active. Like open_drawing: a dialog shown by AutoCAD or an add-on must be answered by the user; the tool waits up to wait_seconds. The new drawing has no file until save_drawing_as.

**Parameters:**

- `template` (string, optional): Full path to a .dwt template (optional; AutoCAD default otherwise)
- `wait_seconds` (number, optional, default: 180): How long to wait (incl. user dialogs) before returning

### save_drawing

Save a drawing to its current file (like Ctrl+S). Fails for a never-saved or read-only drawing - use save_drawing_as for those. Defaults to the active drawing.

**Parameters:**

- `drawing` (string, optional): Index, full path or name (default: active drawing)

### save_drawing_as

Save a drawing under a new path as DWG or DXF in a chosen version. AutoCAD SaveAs semantics: afterwards the open drawing IS the new file (further save_drawing calls write the new file). An existing file is only replaced with overwrite=true. The written file's version stamp is verified.

**Parameters:**

- `path` (string, required): Target file path (.dwg or .dxf; extension added from file_format if missing)
- `drawing` (string, optional): Index, full path or name (default: active drawing)
- `file_format` (string, optional): Default: from the path extension, else dwg
  - one of: `dwg`, `dxf`
- `overwrite` (boolean, optional, default: False): Replace an existing file
- `version` (string, optional, default: '2018'): File format version (R12 is DXF only)
  - one of: `2018`, `2013`, `2010`, `2007`, `2004`, `2000`, `R12`

### close_drawing

Close a drawing. A drawing with unsaved changes is only closed when you say what happens to them: save=true saves first, discard_changes=true drops them; otherwise the call is refused and nothing is lost. Never discard changes without the user's consent.

**Parameters:**

- `discard_changes` (boolean, optional, default: False): Close and DROP unsaved changes
- `drawing` (string, optional): Index, full path or name (default: active drawing)
- `save` (boolean, optional, default: False): Save unsaved changes before closing
- `wait_seconds` (number, optional, default: 180): How long to wait for AutoCAD to settle on the next drawing

### undo

Take back the last N MCP tool calls that changed the active drawing (each writing call places an UNDO mark; this runs UNDO Back to it). Anything done after that call goes with it, including commands the user ran by hand. Refused beyond the steps this server made in this drawing - it never reaches into work from before. Reports model-space entity count before/after.

**Parameters:**

- `force` (boolean, optional, default: False): Undo even when a call to be undone FAILED (it changed nothing, so only later work would be taken back)
- `steps` (integer, optional, default: 1): Number of steps to undo
  - minimum: 1

### redo

Reverse the last undo (AutoCAD REDO) - brings back one tool call. Only directly after a ONE-step undo in the same drawing; after undo(steps>1) AutoCAD restores nothing, so it is refused.

**Parameters:** none

---

## Geometry Creation

### create_line

Create a line from start to end ([x, y] or [x, y, z]). Returns the handle.

**Parameters:**

- `end` (array of number, required): End point
- `start` (array of number, required): Start point
- `color` (integer, optional): ACI color 1-255 (optional)
- `layer` (string, optional): Layer (optional)

### create_circle

Create a circle from its centre and radius. Returns the handle.

**Parameters:**

- `center` (array of number, required): Centre [x, y] or [x, y, z]
- `radius` (number, required): Radius > 0
- `color` (integer, optional): ACI color 1-255 (optional)
- `layer` (string, optional): Layer (optional)

### create_polyline

Create a polyline from points [x, y] or [x, y, z]. mode auto (default): points without Z give a 2D polyline (LWPOLYLINE, elevation 0) - it can be offset, filleted and has bulges; points with Z give a 3D polyline, also when all share one Z (a 3D polyline at one height). Mixing [x, y] and [x, y, z] is refused in auto. mode 2d forces a 2D polyline (all points at one Z, used as its elevation); mode 3d forces a 3D polyline (missing Z = 0). Returns the handle and the kind.

**Parameters:**

- `points` (array of array, required): At least 2 points, each [x, y] or [x, y, z]
- `closed` (boolean, optional, default: False): Close the polyline
- `color` (integer, optional): ACI color index (optional)
- `layer` (string, optional): Layer name (optional)
- `mode` (string, optional, default: 'auto'): auto: 2D when no point has Z, 3D when the points have Z
  - one of: `auto`, `2d`, `3d`

### create_rectangle

Create a rectangle (closed polyline). Methods: corners (corner1 + corner2, axis-aligned), corners_oriented (corner1 + corner2 + reference = a point giving the direction of the first side), center_size (center + width + height + rotation with angle_unit, counter-clockwise from WCS X). Points without Z give a 2D polyline (LWPOLYLINE, elevation 0); points with Z a 3D polyline, as create_polyline. Returns the handle and the kind.

**Parameters:**

- `angle_unit` (string, optional): Unit of the angle(s) - required whenever an angle is given, no default
  - one of: `gon`, `deg`, `rad`
- `center` (array of number, optional): center_size: centre
- `color` (integer, optional): ACI color 1-255 (optional)
- `corner1` (array of number, optional): corners: first corner
- `corner2` (array of number, optional): corners: opposite corner
- `height` (number, optional): center_size: height
- `layer` (string, optional): Layer (optional)
- `method` (string, optional, default: 'corners')
  - one of: `corners`, `corners_oriented`, `center_size`
- `reference` (array of number, optional): corners_oriented: direction point of the first side
- `rotation` (number, optional): center_size: rotation, counter-clockwise, in angle_unit
- `width` (number, optional): center_size: width

### create_text

Create a single-line TEXT (DTEXT). position is the justification point (left = start of the baseline; middle_center = the middle of the text, ...); justify 'aligned' / 'fit' run from position to end_point (aligned: AutoCAD sets the height, fit: the width). rotation counter-clockwise from WCS X with angle_unit; style, width_factor and oblique (max +-85 deg) optional. Placed in WCS whatever the UCS; every value read back. Several lines: create_mtext. [WARN] names characters the style's font lacks (they plot as '?', e.g. l-caron in txt.shx of Standard).

**Parameters:**

- `position` (array of number, required): Justification point [x, y] or [x, y, z]
- `text` (string, required): One line of text (Unicode / diacritics kept)
- `angle_unit` (string, optional): Unit of rotation / oblique - required with a non-zero angle
  - one of: `gon`, `deg`, `rad`
- `color` (any, optional): ACI 1-255, 'ByLayer' or 'ByBlock' (default ByLayer)
- `end_point` (array of number, optional): aligned / fit: where the text ends
- `height` (number, optional, default: 2.5): Text height (default 2.5)
- `justify` (string, optional, default: 'left')
  - one of: `left`, `center`, `right`, `aligned`, `middle`, `fit`, `top_left`, `top_center`, `top_right`, `middle_left`, `middle_center`, `middle_right`, `bottom_left`, `bottom_center`, `bottom_right`
- `layer` (string, optional): Existing layer (default: current layer)
- `oblique` (number, optional, default: 0): Slant of the characters (in angle_unit), within +-85 deg
- `rotation` (number, optional, default: 0): Rotation counter-clockwise (in angle_unit); not with aligned / fit
- `style` (string, optional): Existing text style (default: current)
- `width_factor` (number, optional): Character width factor (1 = normal)

### create_3dface

Create a 3D face from 3 or 4 corner points ([x, y, z]; [x, y] = Z 0). Returns the handle.

**Parameters:**

- `points` (array of array, required): 3 or 4 corners in order
- `color` (integer, optional): ACI color 1-255 (optional)
- `layer` (string, optional): Layer (optional)

### create_arc

Create an arc (WCS). Methods: center_radius_angles (center, radius, start_angle, end_angle - counter-clockwise), 3point (p1, p2, p3), start_end_radius (p1 start, p3 end, radius, clockwise), start_center_end (p1 start, center, p3 end), start_end_angle (p1 start, p3 end, included_angle). Angles need angle_unit. Returns the handle.

**Parameters:**

- `angle_unit` (string, optional): Unit of the angle(s) - required whenever an angle is given, no default
  - one of: `gon`, `deg`, `rad`
- `center` (array of number, optional): Centre
- `clockwise` (boolean, optional, default: False): start_end_radius: clockwise arc
- `color` (integer, optional): ACI color 1-255 (optional)
- `end_angle` (number, optional): center_radius_angles: end angle in angle_unit
- `included_angle` (number, optional): start_end_angle: included angle in angle_unit
- `layer` (string, optional): Layer (optional)
- `method` (string, optional, default: 'center_radius_angles')
  - one of: `center_radius_angles`, `3point`, `start_end_radius`, `start_center_end`, `start_end_angle`
- `p1` (array of number, optional): Start point / first point
- `p2` (array of number, optional): 3point: second point
- `p3` (array of number, optional): End point / third point
- `radius` (number, optional): Radius
- `start_angle` (number, optional): center_radius_angles: start angle in angle_unit

### create_ellipse

Create an ellipse or an elliptical arc (WCS; angles with angle_unit gon / deg / rad, required with an angle). Methods: center_axes (center, major_axis_length, minor_axis_length, rotation), center_endpoint (center, major_endpoint, ratio), center_vector (center, major_vector = centre -> end of the major axis, ratio), axis_points (axis_point_1 + axis_point_2 span one axis, point_on_other_axis fixes the other). start_angle + end_angle make an arc: angles from the major axis, counter-clockwise. dry_run returns the computed centre, axes, ratio and rotation without drawing.

**Parameters:**

- `angle_unit` (string, optional): Unit of the angle(s) - required whenever an angle is given, no default
  - one of: `gon`, `deg`, `rad`
- `axis_point_1` (array of number, optional): axis_points: one end of an axis
- `axis_point_2` (array of number, optional): axis_points: the other end of that axis
- `center` (array of number, optional): [x, y] or [x, y, z]
- `color` (integer, optional): ACI color
- `dry_run` (boolean, optional, default: False): Only compute and report the ellipse
- `end_angle` (number, optional): arc: end angle (in angle_unit)
- `layer` (string, optional): Layer (created if missing)
- `major_axis_length` (number, optional): center_axes: full major axis length
- `major_endpoint` (array of number, optional): center_endpoint: end point of the major axis
- `major_vector` (array of number, optional): center_vector: vector centre -> end of the major axis
- `method` (string, optional, default: 'center_axes')
  - one of: `center_axes`, `center_endpoint`, `center_vector`, `axis_points`
- `minor_axis_length` (number, optional): center_axes: full minor axis length
- `point_on_other_axis` (array of number, optional): axis_points: its distance from the first axis is the other semi-axis
- `ratio` (number, optional): minor / major, 0 < ratio <= 1 (center_endpoint, center_vector)
- `rotation` (number, optional, default: 0.0): center_axes: direction of the major axis (default 0) (in angle_unit)
- `start_angle` (number, optional): arc: start angle from the major axis, counter-clockwise (in angle_unit)

### create_spline

Create a spline in AutoCAD using fit points or control points

**Parameters:**

- `points` (array of array, required): Points, each [x, y] or [x, y, z]
- `closed` (boolean, optional, default: False): Create closed spline
- `color` (integer, optional): ACI color index (optional)
- `degree` (integer, optional, default: 3): Degree of spline 2-10 (for control_points)
- `directions` (array of array, optional): Array of direction vectors for two_points_directions method, each [dx, dy, dz]
- `end_tangent` (array of number, optional): Tangent direction at the end
- `layer` (string, optional): Layer name (optional)
- `method` (string, optional, default: 'fit_points'): Spline definition method
  - one of: `fit_points`, `control_points`, `two_points_directions`
- `refinement_level` (integer, optional, default: 0): Refinement iterations 0-5 (for two_points_directions)
- `start_tangent` (array of number, optional): Tangent direction at the start [x, y] or [x, y, z]

---

## Modify Operations

### move_entities

Move entities picked by handles or filters by a displacement vector. Entities on locked layers are skipped and reported. One undo step.

**Parameters:**

- `displacement` (array of number, required): [dx, dy] or [dx, dy, dz]
- `filters` (object, optional): Select targets with the filters of query_entities (entity_types, layers, color, text_contains, bounding_box, block_name, ...). At least one filter. Give handles OR filters.
- `handles` (array of string, optional): Exact entities (hex handles). Give handles OR filters.

### copy_entities

Copy entities picked by handles or filters by a displacement vector; count > 1 makes that many copies, each one displacement further. Returns the new handles. One undo step.

**Parameters:**

- `displacement` (array of number, required): [dx, dy] or [dx, dy, dz]
- `count` (integer, optional, default: 1): Number of copies (default 1)
- `filters` (object, optional): Select targets with the filters of query_entities (entity_types, layers, color, text_contains, bounding_box, block_name, ...). At least one filter. Give handles OR filters.
- `handles` (array of string, optional): Exact entities (hex handles). Give handles OR filters.

### rotate_entities

Rotate entities picked by handles or filters about a base point. angle is counter-clockwise from WCS X; angle_unit (gon / deg / rad) is required - there is no default. One undo step.

**Parameters:**

- `angle` (number, required): Counter-clockwise angle in angle_unit
- `angle_unit` (string, required): Unit of angle - required with it, no default
  - one of: `gon`, `deg`, `rad`
- `base_point` (array of number, required): Rotation centre [x, y] or [x, y, z]
- `filters` (object, optional): Select targets with the filters of query_entities (entity_types, layers, color, text_contains, bounding_box, block_name, ...). At least one filter. Give handles OR filters.
- `handles` (array of string, optional): Exact entities (hex handles). Give handles OR filters.

### scale_entities

Scale entities picked by handles or filters about a base point (factor 2 = double, 0.5 = half). One undo step.

**Parameters:**

- `base_point` (array of number, required): Scale origin [x, y] or [x, y, z]
- `factor` (number, required): Scale factor > 0
- `filters` (object, optional): Select targets with the filters of query_entities (entity_types, layers, color, text_contains, bounding_box, block_name, ...). At least one filter. Give handles OR filters.
- `handles` (array of string, optional): Exact entities (hex handles). Give handles OR filters.

### mirror_entities

Mirror entities picked by handles or filters across the line through two points; erase_source removes the originals. Returns the new handles. One undo step.

**Parameters:**

- `line_point_1` (array of number, required): First point of the mirror line
- `line_point_2` (array of number, required): Second point of the mirror line
- `erase_source` (boolean, optional, default: False): Delete the originals (default false)
- `filters` (object, optional): Select targets with the filters of query_entities (entity_types, layers, color, text_contains, bounding_box, block_name, ...). At least one filter. Give handles OR filters.
- `handles` (array of string, optional): Exact entities (hex handles). Give handles OR filters.

### rectangular_array

Rectangular array of entities picked by handles or filters: rows x cols copies (the original is item [0, 0]), spacing along WCS Y (rows) and X (cols), negative = the other way. Returns the new handles. One undo step.

**Parameters:**

- `cols` (integer, required): Columns >= 1
- `rows` (integer, required): Rows >= 1
- `col_spacing` (number, optional): Distance between columns (WCS X)
- `filters` (object, optional): Select targets with the filters of query_entities (entity_types, layers, color, text_contains, bounding_box, block_name, ...). At least one filter. Give handles OR filters.
- `handles` (array of string, optional): Exact entities (hex handles). Give handles OR filters.
- `row_spacing` (number, optional): Distance between rows (WCS Y)

### polar_array

Polar array of entities picked by handles or filters around a centre: count items incl. the original, rotated copies. Without angle_to_fill a full circle (360 / count apart); with it (counter-clockwise, angle_unit required) the first and last item sit at the ends of that angle. Returns the new handles. One undo step.

**Parameters:**

- `center` (array of number, required): Array centre [x, y] or [x, y, z]
- `count` (integer, required): Items incl. the original (2-10000)
- `angle_to_fill` (number, optional): Counter-clockwise angle to fill in angle_unit (omit = full circle)
- `angle_unit` (string, optional): Unit of angle_to_fill - required with it, no default
  - one of: `gon`, `deg`, `rad`
- `filters` (object, optional): Select targets with the filters of query_entities (entity_types, layers, color, text_contains, bounding_box, block_name, ...). At least one filter. Give handles OR filters.
- `handles` (array of string, optional): Exact entities (hex handles). Give handles OR filters.

---

## Annotation & Compound Creation

### create_point

Create POINT entities, one per [x, y] or [x, y, z]. Returns the handles. With PDMODE = 0 they show as dots (reported). One undo step.

**Parameters:**

- `points` (array of array, required): Points [x, y] or [x, y, z]
- `color` (any, optional): ACI 1-255, 'ByLayer' or 'ByBlock' (default ByLayer)
- `layer` (string, optional): Existing layer (default: current layer)

### get_variable

Read AutoCAD system variables by name (LTSCALE, MSLTSCALE, PDMODE, DIMSCALE, INSUNITS, USERR1, ...). Points come back as [x, y, z]. Names this AutoCAD does not know are listed. get_drawing_info already reports units, UCS and scale.

**Parameters:**

- `names` (array of string, required): Variable names

### set_variable

Set AutoCAD system variables: variables = {"NAME": value, ...}, e.g. {"MSLTSCALE": 0, "LTSCALE": 0.5, "PDMODE": 35}. The value is passed in the variable's own type (whole number, number, text, point) and read back; read-only variables and values AutoCAD refuses are reported. Reports old -> new. Variables that have a dedicated tool (current layer, UCS, active layout) are better set there.

**Parameters:**

- `variables` (object, required): {"NAME": value}

### match_properties

Give entities the properties of a source entity (MATCHPROP): layer, color, linetype, lineweight, linetype_scale, transparency - all of them, or only those in properties. Targets by handles OR filters; entities on locked layers are reported; dry_run counts what would change.

**Parameters:**

- `source` (string, required): Entity to copy the properties from (hex handle)
- `dry_run` (boolean, optional, default: False)
- `filters` (object, optional): Target entities by filters. Give handles OR filters.
- `handles` (array of string, optional): Target entities. Give handles OR filters.
- `properties` (array of string, optional): Which properties (default all six)

### align_entities

Move, rotate and optionally scale entities so that source points land on target points (ALIGN). One pair (source1 -> target1) only moves; a second pair (source2 -> target2) also rotates about target1 so the direction source1-source2 matches target1-target2; scale = true also scales by the ratio of the two distances (source2 then lands exactly on target2). Points in WCS; rotation and scale are measured on the plan, heights move by the Z difference of the first pair. Entities by handles OR filters. For many identical points use fit_local_transformation.

**Parameters:**

- `source1` (array of number, required)
  - minimum items: 2
- `target1` (array of number, required)
  - minimum items: 2
- `filters` (object, optional): Entity filters, combined with AND. Give handles OR filters.
- `handles` (array of string, optional): Exact entities (hex handles). Give handles OR filters.
- `scale` (boolean, optional, default: False): Also scale (needs the second pair)
- `source2` (array of number, optional)
  - minimum items: 2
- `target2` (array of number, optional)
  - minimum items: 2

### manage_ucs

User coordinate systems (UCS): action list (saved ones + the current); world (back to the World UCS); restore name; save name (the current UCS under a name); define (a new UCS given in WORLD coordinates: origin, and either x_axis_point [+ y_axis_point] or rotation about Z with angle_unit, counter-clockwise from World X; a name saves it too); delete name. The MCP tools themselves always work in WCS - the UCS only matters for what the user sees and types in AutoCAD.

**Parameters:**

- `action` (string, required)
  - one of: `list`, `world`, `restore`, `save`, `define`, `delete`
- `angle_unit` (string, optional): Unit of rotation - required with it
  - one of: `gon`, `deg`, `rad`
- `name` (string, optional): UCS name (restore / save / delete; optional for define)
- `origin` (array of number, optional): define: origin in WCS
  - minimum items: 2
- `rotation` (number, optional): define: rotation about Z in angle_unit
- `x_axis_point` (array of number, optional): define: a point on the new X axis (WCS)
  - minimum items: 2
- `y_axis_point` (array of number, optional): define: a point on the new XY plane, Y side (WCS)
  - minimum items: 2

### manage_view

Named views (VIEW): action list; save name (the current view of the active space under a name, replacing one of the same name); restore name; delete name. For zooming to a window, entities or extents use zoom_view.

**Parameters:**

- `action` (string, required)
  - one of: `list`, `save`, `restore`, `delete`
- `name` (string, optional): View name (save / restore / delete)

### manage_group

Named groups of entities (GROUP): action list (every group with its size); members name (the handles - pass them to select_entities or any handles tool); create name with entities; add entities to name; remove entities from name; delete name (the group goes, its entities stay). Entities by handles OR filters. Clicking one member in AutoCAD selects the whole group.

**Parameters:**

- `action` (string, required)
  - one of: `list`, `members`, `create`, `add`, `remove`, `delete`
- `filters` (object, optional): Entities for create / add / remove by filters. Give handles OR filters.
- `handles` (array of string, optional): Entities for create / add / remove. Give handles OR filters.
- `name` (string, optional): Group name (all actions but list)

### create_boundary

The closed outline around an internal point (AutoCAD BOUNDARY): give a point inside an area enclosed by lines, arcs, polylines, ... - they need not be joined or end at the corners, crossing is enough - and get the outline as a closed polyline (or region) plus the islands inside it, with the area: outer, islands and net. Works whatever the view or UCS (point in WCS). The edges are taken from every curve of the active space, or only from handles / filters, or from curves within search_radius of the point. islands=false keeps only the outer loop. dry_run only measures the area. For the area of an existing closed entity use measure_entity_area; to fill it use create_hatch with internal_point.

**Parameters:**

- `point` (array of number, required): [x, y] inside the area (WCS)
  - minimum items: 2
- `color` (any, optional): ACI 1-255, 'ByLayer' or 'ByBlock' (default ByLayer)
- `dry_run` (boolean, optional, default: False): Only report the area, create nothing
- `filters` (object, optional): Only entities matching these filters may form the outline
- `handles` (array of string, optional): Only these entities may form the outline
- `ignore_z` (boolean, optional, default: True): Find the outline on the plan when edges lie at different heights (3D survey lines) - it is then created at elevation 0. false = AutoCAD's own rule: only edges in one plane
- `islands` (boolean, optional, default: True): Also return the loops inside the outline
- `layer` (string, optional): Existing layer (default: current layer)
- `object_type` (string, optional, default: 'polyline')
  - one of: `polyline`, `region`
- `search_radius` (number, optional): Only curves within this distance of the point (instead of handles / filters)

### create_region

Make regions (REGION) from closed curves, or from curves that meet exactly end to end into closed loops, given by handles OR filters. Returns each region's area and perimeter. The source curves stay unless delete_source. Curves that only cross each other form no region - create_boundary with object_type region finds that loop.

**Parameters:**

- `color` (any, optional): ACI 1-255, 'ByLayer' or 'ByBlock' (default ByLayer)
- `delete_source` (boolean, optional, default: False): Delete the source curves
- `filters` (object, optional): Entity filters, combined with AND. Give handles OR filters.
- `handles` (array of string, optional): Exact entities (hex handles). Give handles OR filters.
- `layer` (string, optional): Existing layer (default: current layer)

### load_linetype

Load linetypes from a .lin file into the drawing (set_layer_properties and set_entity_properties can only use loaded linetypes). names: exact names or wildcards, '*' = the whole file; WITHOUT names the tool only lists what the file offers. file: default acadiso.lin (metric drawing) or acad.lin, found on AutoCAD's support path - or a full path to a company .lin. A localized AutoCAD has localized names in its file (a Czech one has no DASHED) - list first when a name is not found.

**Parameters:**

- `file` (string, optional): .lin file name on the support path or a full path (default acadiso.lin / acad.lin)
- `names` (array of string, optional): Linetype names or wildcards ('*' = all); omit to list the file

### create_text_style

Create a text style (STYLE). font: an SHX / TTF file name ('romans.shx') or a TrueType typeface ('Arial', with bold / italic). height 0 (default) = every text gives its own height; width_factor; oblique with angle_unit (max 85 deg). set_current makes it the current style. An existing style is only changed with update = true (texts using it change with it).

**Parameters:**

- `font` (string, required): Font file ('romans.shx', 'isocp.shx') or TrueType typeface ('Arial')
- `name` (string, required): Style name
- `angle_unit` (string, optional): Unit of oblique - required when it is not 0
  - one of: `gon`, `deg`, `rad`
- `big_font` (string, optional): Big font file for SHX styles (optional)
- `bold` (boolean, optional, default: False)
- `height` (number, optional, default: 0): Fixed text height; 0 = not fixed
- `italic` (boolean, optional, default: False)
- `oblique` (number, optional, default: 0): Slant angle in angle_unit
- `set_current` (boolean, optional, default: False)
- `update` (boolean, optional, default: False): Change the style if it exists
- `width_factor` (number, optional, default: 1.0)

### create_dim_style

Create a dimension style (DIMSTYLE): the values of based_on (default: the drawing's current dimension settings) changed by settings - text_height, arrow_size, scale (overall DIMSCALE), linear_factor, decimals, angular_decimals, text_style, text_gap, extension_beyond, extension_offset, suffix, text_above (true / false), text_aligned (true = text along the dimension line), and variables {"DIMxxx": value} for any other dimension variable. set_current makes it current; otherwise the drawing's dimension settings are put back. update = true changes an existing style.

**Parameters:**

- `name` (string, required): Style name
- `based_on` (string, optional): Existing dimension style to start from
- `set_current` (boolean, optional, default: False)
- `settings` (object, optional): e.g. {"text_height": 2.5, "arrow_size": 2, "scale": 0.5, "decimals": 2, "text_style": "ROMANS"}
- `update` (boolean, optional, default: False): Change the style if it exists

### manage_xref

Detach, reload, unload or bind external references (XREF) by name - wildcards, '*' = all (get_drawing_info lists them). detach removes the reference and its insertions; unload keeps it but hides the content; reload reads the file again; bind makes it a normal block of this drawing - bind_type 'bind' keeps its layers apart as NAME$0$LAYER, 'insert' merges them into the drawing's own layers. An xref whose file is missing cannot be bound or reloaded (reported). Attaching is attach_xref; broken paths are fixed by repair_reference_paths.

**Parameters:**

- `action` (string, required)
  - one of: `detach`, `reload`, `unload`, `bind`
- `names` (array of string, required): Xref names or wildcards ('*' = all)
- `bind_type` (string, optional, default: 'bind'): For action bind
  - one of: `bind`, `insert`

### export_to_drawing

Write chosen entities into a new DWG file (WBLOCK): handles OR filters (e.g. everything on some layers). The entities keep their coordinates (nothing is shifted) and bring the layers, linetypes, styles and block definitions they use; they stay in this drawing too. The file is written in the current DWG format; an existing file needs overwrite = true; a file open in AutoCAD is refused. One space at a time.

**Parameters:**

- `path` (string, required): Full path of the new .dwg
- `filters` (object, optional): Entity filters, combined with AND. Give handles OR filters.
- `handles` (array of string, optional): Exact entities (hex handles). Give handles OR filters.
- `overwrite` (boolean, optional, default: False): Replace an existing file

### place_along_curve

Put points or blocks along a curve (AutoCAD DIVIDE / MEASURE, plus explicit stations). Give exactly one of: count (the curve in N equal parts), distance (a mark every so far from the start), stations (marks at these distances from the start). include_ends adds the start and end of an open curve. length_basis '3d' (default) measures the true length like AutoCAD; '2d' measures on the plan - survey stationing along a 3D polyline, each mark at the curve's height there. Marks are POINTs, or references of block_name aligned with the curve (align=false keeps rotation 0). The curve is a line, arc, circle, polyline, ellipse or spline. Returns the table station / X / Y / Z and the new handles; dry_run only returns the table (e.g. to read coordinates at stations).

**Parameters:**

- `handle` (string, required): The curve (hex handle)
- `align` (boolean, optional, default: True): Rotate the blocks to the curve's direction
- `block_name` (string, optional): Insert this block at each mark instead of a point
- `block_scale` (number, optional, default: 1.0): Uniform scale of the blocks
- `color` (any, optional): ACI 1-255, 'ByLayer' or 'ByBlock' (default ByLayer)
- `count` (integer, optional): Number of equal parts (>= 2): N-1 marks on an open curve, N on a closed one
- `distance` (number, optional): Spacing of the marks from the start (> 0)
- `dry_run` (boolean, optional, default: False): Only compute the table, create nothing
- `include_ends` (boolean, optional, default: False): Also mark the start and end of an open curve (count / distance)
- `layer` (string, optional): Existing layer (default: current layer)
- `length_basis` (string, optional, default: '3d'): 3d = true length (AutoCAD), 2d = plan length (stationing)
  - one of: `3d`, `2d`
- `stations` (array of number, optional): Distances from the start (0 .. length)

### create_mtext

Create multiline text (MText). Line breaks in text become paragraphs; MText codes work: \P paragraph, {\L...} underline, {\C1;...} colour, {\H1.5x;...} height. Bold / italic only with a TrueType font, by naming it: {\fArial|b1;...} bold, {\fArial|i1;...} italic (MText has no \b code - '\b1;' is printed as text). Unicode (diacritics) is kept. attachment says which point of the text box sits at the position. width 0 = no wrapping. [WARN] names characters the style's font lacks (they plot as '?').

**Parameters:**

- `position` (array of number, required): Insertion point [x, y] or [x, y, z]
  - minimum items: 2
- `text` (string, required): Text (line breaks allowed)
- `angle_unit` (string, optional): Unit of the angle(s) - required whenever an angle is given, no default
  - one of: `gon`, `deg`, `rad`
- `attachment` (string, optional, default: 'top_left')
  - one of: `top_left`, `top_center`, `top_right`, `middle_left`, `middle_center`, `middle_right`, `bottom_left`, `bottom_center`, `bottom_right`
- `color` (any, optional): ACI 1-255, 'ByLayer' or 'ByBlock' (default ByLayer)
- `height` (number, optional, default: 2.5): Text height
- `layer` (string, optional): Existing layer (default: current layer)
- `rotation` (number, optional, default: 0): Rotation, CCW (in angle_unit)
- `style` (string, optional): Existing text style (default: current)
- `width` (number, optional, default: 0): Wrapping width (0 = none)

### create_hatch

Create a hatch inside closed boundaries - boundary_handles (closed polylines, circles, ellipses, closed splines, regions; each one loop; associative by default; a flat 3D polyline - e.g. from create_rectangle - is used through a temporary outline, not associative) OR boundary_points (a polygon; not associative). island_handles stay empty. OR internal_point: a point inside the area, like picking a point in HATCH - the outline is found from the entities around it, whatever the view or UCS. A pattern (default SOLID) or a gradient fill (LINEAR, CYLINDER, SPHERICAL, ...; two colours ACI or RGB, angle, centred). Open or self-crossing boundaries and unknown patterns are refused. Reports the hatched area.

**Parameters:**

- `angle` (number, optional, default: 0): Pattern angle (in angle_unit)
- `angle_unit` (string, optional): Unit of the angle(s) - required whenever an angle is given, no default
  - one of: `gon`, `deg`, `rad`
- `associative` (boolean, optional): Follow boundary changes (handles only; default true)
- `boundary_handles` (array of string, optional): Closed curves, each an outer loop
- `boundary_points` (array of array, optional): Polygon vertices (instead of boundary_handles)
- `boundary_set` (array of string, optional): internal_point: only these entities may form the outline (default: every curve of the active space)
- `color` (any, optional): ACI 1-255, 'ByLayer' or 'ByBlock' (default ByLayer)
- `gradient` (string, optional): Gradient fill instead of a pattern
  - one of: `LINEAR`, `CYLINDER`, `INVCYLINDER`, `SPHERICAL`, `INVSPHERICAL`, `HEMISPHERICAL`, `INVHEMISPHERICAL`, `CURVED`, `INVCURVED`
- `gradient_angle` (number, optional, default: 0): gradient: angle (in angle_unit)
- `gradient_centered` (boolean, optional, default: True): gradient: symmetric (true, default) or shifted
- `gradient_colors` (array, optional): gradient: two colours [c1, c2], each an ACI index 1-255, a colour name or [r, g, b] (default AutoCAD's)
- `ignore_z` (boolean, optional, default: True): internal_point: find the outline on the plan when edges lie at different heights (hatch at elevation 0)
- `internal_point` (array of number, optional): Instead of boundary_handles / boundary_points: a point INSIDE the area to fill - the enclosing outline is found from the surrounding entities, islands inside it stay empty
  - minimum items: 2
- `island_handles` (array of string, optional): Closed curves left empty inside
- `keep_boundary` (boolean, optional, default: False): internal_point: keep the outline polylines (the hatch is then associative to them)
- `layer` (string, optional): Existing layer (default: current layer)
- `pattern` (string, optional): SOLID, ANSI31, AR-CONC, GRAVEL, ... (acadiso.pat); default SOLID. Give pattern OR gradient.
- `scale` (number, optional, default: 1.0): Pattern scale
- `search_radius` (number, optional): internal_point: only curves within this distance of the point may form the outline

### create_dimension

Create a dimension. dim_type and the points it needs: aligned / linear - point1, point2, dim_line_point (linear: + rotation, 0 = horizontal, 90 deg / 100 gon = vertical, in angle_unit); angular - center (vertex), point1, point2, dim_line_point (on the arc); radius / diameter - handle of a circle / arc, or center + point1 on the circle, optional dim_line_point (text side / place); arc_length - handle of an arc, optional dim_line_point; ordinate - point1 (feature), dim_line_point (leader end), axis x / y. Uses the current dimension style unless dimstyle is given. Reports the measured value.

**Parameters:**

- `dim_type` (string, required)
  - one of: `aligned`, `linear`, `angular`, `radius`, `diameter`, `arc_length`, `ordinate`
- `angle_unit` (string, optional): Unit of the angle(s) - required whenever an angle is given, no default
  - one of: `gon`, `deg`, `rad`
- `arrow_size` (number, optional): Override of the style's arrow size
- `axis` (string, optional, default: 'x'): ordinate: which coordinate
  - one of: `x`, `y`
- `center` (array of number, optional): Center / vertex
  - minimum items: 2
- `color` (any, optional): ACI 1-255, 'ByLayer' or 'ByBlock' (default ByLayer)
- `dim_line_point` (array of number, optional): Where the dimension line / arc / text goes
  - minimum items: 2
- `dimstyle` (string, optional): Existing dimension style
- `handle` (string, optional): Circle / arc (radius, diameter, arc_length)
- `layer` (string, optional): Existing layer (default: current layer)
- `point1` (array of number, optional): First point
  - minimum items: 2
- `point2` (array of number, optional): Second point
  - minimum items: 2
- `rotation` (number, optional, default: 0): linear: dimension line angle (in angle_unit)
- `text_height` (number, optional): Override of the style's text height
- `text_override` (string, optional): Text instead of the value; <> stands for the measured value

### create_leader

Create a multileader: arrow at the first point, text at the last. Line breaks in text become paragraphs. Without mleader_style the text is 2.5 high (the drawing's Standard style is often 0.18) and the arrow as big as the text.

**Parameters:**

- `points` (array of array, required): Arrow tip first, text end last (>= 2 points)
- `text` (string, required): Leader text
- `arrow_size` (number, optional): Arrow size (default = text height)
- `color` (any, optional): ACI 1-255, 'ByLayer' or 'ByBlock' (default ByLayer)
- `layer` (string, optional): Existing layer (default: current layer)
- `mleader_style` (string, optional): Existing multileader style
- `text_height` (number, optional): Text height (default 2.5, or the style's)
- `text_width` (number, optional, default: 0): Wrapping width (0 = none)

### create_table

Create a table with its top-left corner at position. data is a list of rows (cells: text or numbers; short rows are padded). With header (default) the first row is the header; title adds a merged title row above. Numbers are right-aligned, text left, header/title centred. Column widths fit the longest cell unless given. Every cell is read back.

**Parameters:**

- `data` (array of array, required): Rows of cells
- `position` (array of number, required): Top-left corner [x, y] or [x, y, z]
  - minimum items: 2
- `color` (any, optional): ACI 1-255, 'ByLayer' or 'ByBlock' (default ByLayer)
- `column_widths` (any, optional): One width for all columns, or a list per column (default: fit the text)
- `header` (boolean, optional, default: True): First data row is the header
- `layer` (string, optional): Existing layer (default: current layer)
- `row_height` (number, optional): Row height (default: 2 x text height; grows to fit)
- `table_style` (string, optional): Existing table style
- `text_height` (number, optional, default: 2.5): Text height
- `title` (string, optional): Optional title row

### create_block_definition

Define a new block from entities (copied; base_point becomes the block origin) and/or attribute definitions. source_action: keep (default), delete, or replace the entities by a reference of the new block at base_point. An existing block name is refused (no redefinition). Insert it with insert_block.

**Parameters:**

- `base_point` (array of number, required): Base point (insertion point of the block)
  - minimum items: 2
- `name` (string, required): New block name
- `attributes` (array of object, optional): Attribute definitions
- `description` (string, optional): Block description
- `filters` (object, optional): Select them with the filters of query_entities (entity_types, layers, color, bounding_box, block_name, ...).
- `handles` (array of string, optional): Entities to put in the block. Give handles OR filters (or neither, for an attributes-only block).
- `layer` (string, optional): replace: layer of the new reference (default: current)
- `source_action` (string, optional, default: 'keep')
  - one of: `keep`, `delete`, `replace`

---

## View & Output

### zoom_view

Zoom the current view of the active space (model or the active layout): extents, all, window (corner1 + corner2), center (center + view height in drawing units), scale (factor: 2 = in, 0.5 = out), previous. Window and center also work in orbited 3D views: the points are projected into the view; give [x, y, z] there, otherwise Z = middle of the drawing's Z extents. Reports the new view centre and height. mode 'entities' fits entities given by handles OR filters (the filters of query_entities), margin; never closer than 10 mm of paper at the drawing scale, also in orbited 3D views) - selecting entities does not move the view.

**Parameters:**

- `center` (array of number, optional): center: [x, y] or [x, y, z]
- `corner1` (array of number, optional): window: [x, y] or [x, y, z]
- `corner2` (array of number, optional): window: [x, y] or [x, y, z]
- `factor` (number, optional): scale: relative zoom factor
- `filters` (object, optional): entities: the filters of query_entities (or handles)
- `handles` (array of string, optional): entities: handles to fit in the view (or filters)
- `height` (number, optional): center: view height in drawing units
- `margin` (number, optional): entities: padding around their bounding box (default 0.2 = 20 %)
- `mode` (string, optional, default: 'extents')
  - one of: `extents`, `all`, `window`, `center`, `scale`, `previous`, `entities`
- `scale` (number, optional): entities: drawing scale denominator for the smallest view (omit = detect)

### regen_drawing

Regenerate the drawing (REGENALL by default, or only the current viewport).

**Parameters:**

- `all_viewports` (boolean, optional, default: True)

### list_layouts

List Model and the paper layouts in tab order: active one, plot device, paper (name and mm), plot style, rotation, entity count, and every model viewport with paper position/size, scale (1:N from the drawing units), locked state and the model point it is centred on.

**Parameters:**

- `viewport_centers` (boolean, optional, default: True): Read each viewport's model centre (one AutoLISP read per viewport)

### set_active_layout

Switch to a layout tab ('Model' or a paper layout name).

**Parameters:**

- `name` (string, required): Layout name, or 'Model'

### create_layout

Create a paper layout; copy_from copies another layout's page setup (device, paper, plot style, ...). Existing names and characters AutoCAD refuses are refused first. Add views with create_viewport.

**Parameters:**

- `name` (string, required)
- `copy_from` (string, optional): Layout whose page setup to copy

### rename_layout

Rename a paper layout (Model cannot be renamed; an existing name is refused).

**Parameters:**

- `name` (string, required)
- `new_name` (string, required)

### delete_layout

Delete a paper layout with everything on it (reports how many entities and viewports went; undo brings it back). Model cannot be deleted.

**Parameters:**

- `name` (string, required)

### create_viewport

Create a rectangular model viewport on a paper layout (plan view). What it shows: model_window [[x1,y1],[x2,y2]] or model_center. Size: paper_size [w, h] in mm, or model_window x scale. Scale '1:500' (drawing units from INSUNITS, or drawing_unit), or - with model_window and paper_size but no scale - the scale that fits. paper_center defaults to the middle of the sheet. Locked by default. The centre and scale are read back.

**Parameters:**

- `layout` (string, required): Paper layout name
- `drawing_unit` (string, optional): Overrides INSUNITS (needed when it is 0)
  - one of: `mm`, `cm`, `dm`, `m`, `in`, `ft`
- `layer` (string, optional): Existing layer for the viewport frame
- `locked` (boolean, optional, default: True): Lock the view (zooming inside cannot change the scale)
- `model_center` (array of number, optional): [x, y] model point at the viewport centre
- `model_window` (array of array, optional): [[x1, y1], [x2, y2]] in model space
- `paper_center` (array of number, optional): [x, y] on the sheet in mm (default: sheet centre)
- `paper_size` (array of number, optional): [width, height] in mm
- `scale` (string, optional): '1:500', '1:1000', ... (omit to fit model_window into paper_size)

### export_pdf

Export to PDF (DWG To PDF.pc3). layouts: those paper layouts, one page each in the given order, each with its own viewports, plotted 1:1 from what is DRAWN on them (the stored plot area / printer is ignored): paper defaults to the media the size of the drawn content (a 630 x 297 frame -> 3X1A4), else the layout's own paper. Without layouts: model space - window [[x1,y1],[x2,y2]] (WCS) or the extents, scale '1:500' or fit (default), paper A4 unless given. paper 'A0'-'A4' plus orientation or a media name, plot_style e.g. 'monochrome.ctb'. Transparency (layers, entities) is plotted unless plot_transparency = false. The page setups are restored afterwards and the previous layout made active again; the PDF's pages are checked. Several layouts are merged into one file.

**Parameters:**

- `output_path` (string, required): Path of the .pdf to write
- `drawing_unit` (string, optional): Overrides INSUNITS for the scale
  - one of: `mm`, `cm`, `dm`, `m`, `in`, `ft`
- `layouts` (array of string, optional): Paper layouts to export (omit for model space)
- `orientation` (string, optional): With paper (default landscape)
  - one of: `landscape`, `portrait`
- `overwrite` (boolean, optional, default: False)
- `paper` (string, optional): 'A4', 'A3', ... or a DWG To PDF media name
- `plot_style` (string, optional): Plot style table, e.g. 'monochrome.ctb' (default: the page setup's)
- `plot_transparency` (boolean, optional, default: True): Plot layer / entity transparency (default true; false = everything opaque)
- `scale` (string, optional): Model space: '1:500', ... or 'fit' (default)
- `window` (array of array, optional): Model space: [[x1, y1], [x2, y2]] (default: extents)

---

## Command Line & AutoLISP

### run_command

Escape hatch: run ONE AutoCAD command with its answers, as if typed at the command line (AutoLISP (command ...)). Use it only when no dedicated tool does the job. command: global or local name ('LINE', '-LAYER', 'USECKA'); it always runs as the global '_.NAME', so give English option keywords ('_C', '_Y'). inputs: one item per prompt - a string (typed answer, '' = Enter), a number, a point [x, y(, z)] (current UCS, object snaps off), or {"handles": [...]} to select objects (follow it with '' to end the selection). Command-line versions are used (dialogs stay closed). Unknown commands and AutoLISP (C:) commands are refused before anything runs; UNDO/OPEN/SAVE/CLOSE... are refused in favour of their tools. A command still waiting for input after the last answer is cancelled and the call FAILS and is rolled back, with the prompt it stopped at. Reports new entities (handle, type) and the entity count before/after. One undo step.

**Parameters:**

- `command` (string, required): Command name, e.g. 'LINE', '-LAYER', '_.CIRCLE'
- `inputs` (array, optional): Answers in prompt order: string ('' = Enter), number, [x, y(, z)], or {"handles": [...]}
- `timeout` (number, optional, default: 30): Seconds (1-600). On timeout ESC is sent to AutoCAD and the call fails.

### run_lisp

Escape hatch: evaluate AutoLISP code in the active drawing (vl-load-com is available) and return the value of its last expression. Use it only when no dedicated tool does the job. The code may span lines and use (command ...); (mcp-out x) adds a line to the reply. A LISP error (also a syntax error) is returned as the message, and the call FAILS and is rolled back, like a command left waiting for input (cancelled). Object snaps are off while the code runs. Points given to (command ...) and to (ssget) window / crossing / fence selections are in the CURRENT UCS, which is often not World (get_drawing_info shows it) - pass WCS points through (trans p 0 1); those selections also see only what is on screen. Code that waits for the user (getpoint, entsel, pause, (ssget) with a pick, alert, dialogs) is refused unless interactive = true - then the user answers in AutoCAD within the timeout. The user's current selection is gone inside the code ((ssgetfirst) is nil) - read it first with pick_entities. Reports new entities and the entity count before/after. One undo step.

**Parameters:**

- `code` (string, required): AutoLISP expressions
- `interactive` (boolean, optional, default: False): Allow code that waits for the user in AutoCAD
- `timeout` (number, optional, default: 30): Seconds (1-600). On timeout ESC is sent to AutoCAD and the call fails.

---

## Geometry Edits

### offset_entities

Offset curves (lines, arcs, circles, polylines, ellipses, splines) by a distance towards side_point, or to both sides (AutoCAD Offset - the copies keep the source's properties). The side is decided by which copy lies nearer to side_point. Optional layer for the copies. One undo step.

**Parameters:**

- `distance` (number, required): Offset distance (> 0)
- `both_sides` (boolean, optional, default: False): Offset to both sides instead of side_point
- `filters` (object, optional): Select them with the filters of query_entities (entity_types, layers, color, bounding_box, block_name, ...). At least one filter; an empty filter is refused. Give handles OR filters.
- `handles` (array of string, optional): Curves to offset (hex handles). Give handles OR filters.
- `layer` (string, optional): Put the copies on this existing layer
- `side_point` (array of number, optional): [x, y] on the side to offset to
  - minimum items: 2

### explode_entities

Explode block references, polylines, regions and meshes one level (EXPLODE); the source is deleted. AutoCAD's explode turns block attributes into their definitions (tag shown, value lost) - with attributes_to_text (default) every visible attribute becomes a TEXT with its value instead, like BURST. Blocks AutoCAD cannot explode (non-uniform scale) are reported and left. dry_run lists what would be exploded.

**Parameters:**

- `attributes_to_text` (boolean, optional, default: True): Keep attribute VALUES as TEXT (default) instead of AutoCAD's tag-showing definitions
- `dry_run` (boolean, optional, default: False): Only report
- `filters` (object, optional): Select them with the filters of query_entities (entity_types, layers, color, bounding_box, block_name, ...). At least one filter; an empty filter is refused. Give handles OR filters.
- `handles` (array of string, optional): Entities to explode (hex handles). Give handles OR filters.

### join_entities

Join lines, arcs and open lightweight polylines that meet end to end into lightweight polylines - one per chain, closed when the chain closes. Works in plan; a chain must lie at one height. Gaps up to tolerance are closed. The polyline takes the properties of the chain's first entity; the joined ones are deleted. Entities touching nothing are left and listed.

**Parameters:**

- `dry_run` (boolean, optional, default: False): Only report the chains
- `filters` (object, optional): Select them with the filters of query_entities (entity_types, layers, color, bounding_box, block_name, ...). At least one filter; an empty filter is refused. Give handles OR filters.
- `handles` (array of string, optional): Entities to join (hex handles). Give handles OR filters.
- `tolerance` (number, optional, default: 1e-06): Largest end-to-end gap that still joins (drawing units)

### break_entity

Break a line, arc, circle or lightweight polyline: remove the part between point1 and point2, or - with point1 only - split it there with no gap. Points are projected onto the entity (the distances are reported). On a circle / closed polyline the part from point1 forward to point2 (counter-clockwise on a circle) is removed; a circle becomes an arc (new handle). Computed in plan, Z follows the line.

**Parameters:**

- `handle` (string, required): Entity to break
- `point1` (array of number, required): [x, y] first break point
  - minimum items: 2
- `point2` (array of number, optional): [x, y] second break point (omit: split at point1)
  - minimum items: 2

### trim_entity

Trim a line, arc, circle or lightweight polyline at cutting edges: the part between the crossings that contains pick_point is removed (as picked in TRIM). A middle part leaves two pieces; a closed curve opens (a circle becomes an arc). Crossings are found in PLAN, so lines at different heights that cross on the plan do trim (AutoCAD's 3D intersection would miss them). Edges: lines, arcs, circles, polylines, ellipses, splines.

**Parameters:**

- `cutting_edges` (array of string, required): Handles of the cutting edges
- `handle` (string, required): Entity to trim
- `pick_point` (array of number, required): [x, y] on the part to remove
  - minimum items: 2
- `extend_edges` (boolean, optional, default: False): Treat edge lines as infinite and edge arcs as full circles (EDGEMODE=1)

### lengthen_entity

Change the length of an open line, arc or lightweight polyline by moving one end along the curve (AutoCAD LENGTHEN): give exactly one of delta (+ longer / - shorter), total (the new length) or percent (100 = unchanged). end = end (default) or start. A longer polyline grows along its last segment (an arc segment along its circle); a shorter one is cut back through as many segments as needed. length_basis: 3d (default, true length of a sloped line) or 2d (plan length). The entity keeps its handle.

**Parameters:**

- `handle` (string, required): Line, arc or lightweight polyline (hex handle)
- `delta` (number, optional): Length to add (negative: remove)
- `end` (string, optional, default: 'end'): Which end moves
  - one of: `end`, `start`
- `length_basis` (string, optional, default: '3d'): How a sloped line is measured
  - one of: `3d`, `2d`
- `percent` (number, optional): New length in percent of the current one
- `total` (number, optional): New total length

### edit_polyline

One PEDIT-style change of a lightweight or 3D polyline. operation: reverse (direction); close / open; width (constant width, lightweight only); add_vertex (point, and either index = position of the new vertex, or no index = on the nearest segment - a point lying on an arc segment splits the arc into two arcs); remove_vertex (index); move_vertex (index, point). Vertices count from 0 (get_entity lists them). On a 3D polyline a point without z takes the height interpolated on its segment (add) or keeps the vertex height (move). The entity keeps its handle and properties. Joining is join_entities, rounding corners fillet_entities.

**Parameters:**

- `handle` (string, required): Lightweight or 3D polyline (hex handle)
- `operation` (string, required)
  - one of: `reverse`, `close`, `open`, `width`, `add_vertex`, `remove_vertex`, `move_vertex`
- `index` (integer, optional): Vertex index, from 0 (add_vertex: position of the new vertex; vertex count = append)
- `point` (array of number, optional): [x, y] or [x, y, z] for add_vertex / move_vertex
  - minimum items: 2
- `width` (number, optional): Constant width for operation width (0 = none)

### stretch_entities

Move what lies inside a window by a displacement while the rest stays attached (AutoCAD STRETCH): ends of lines and vertices of polylines inside the window move; an entity wholly inside - or a text, block, point or circle whose insertion point / centre is inside - moves as a whole. window = [[x1, y1], [x2, y2]] and displacement = [dx, dy] or [dx, dy, dz] in WCS, whatever the view or UCS. Without handles / filters every entity of the active space touching the window takes part. Arcs, splines, dimensions and hatches that only cross the window are left as they are and listed. dry_run lists what would move / stretch.

**Parameters:**

- `displacement` (array of number, required): [dx, dy] or [dx, dy, dz]
  - minimum items: 2
- `window` (array of array, required): [[x1, y1], [x2, y2]] in WCS
  - minimum items: 2
- `dry_run` (boolean, optional, default: False): Only report what would change
- `filters` (object, optional): Only entities matching these filters
- `handles` (array of string, optional): Only these entities (hex handles)

### extend_entity

Extend an open line, arc or lightweight polyline to the nearest boundary edge ahead of its end: end = start | end | both, or the end nearer to pick_point. Lines continue straight (keeping their Z slope), arcs along their circle. Computed in plan. Edges: lines, arcs, circles, polylines, ellipses, splines.

**Parameters:**

- `boundary_edges` (array of string, required): Handles of the boundary edges
- `handle` (string, required): Entity to extend
- `end` (string, optional): Which end (or give pick_point)
  - one of: `start`, `end`, `both`
- `extend_edges` (boolean, optional, default: False): Treat edge lines as infinite and edge arcs as full circles
- `pick_point` (array of number, optional): [x, y] near the end to extend
  - minimum items: 2

### fillet_entities

Fillet two lines with an arc of radius (0 = meet at a sharp corner): both are trimmed or extended to the tangent points. The kept side of each line is where its pick point lies, by default the longer part from the corner. With ONE lightweight polyline handle, every corner between two straight segments is rounded (corners too short are listed). The arc takes the first line's properties.

**Parameters:**

- `handles` (array of string, required): Two line handles, or one polyline handle
- `radius` (number, required): Fillet radius (>= 0)
- `pick_points` (array of array, optional): Optional [[x, y], [x, y]]: a point on the part of each line to keep

### chamfer_entities

Chamfer two lines: cut the corner distance1 along the first and distance2 (default = distance1) along the second line, measured from their corner, and join the cut points with a line (a copy of the first line). Kept sides as in fillet_entities. With ONE lightweight polyline handle, every corner between two straight segments is chamfered.

**Parameters:**

- `distance1` (number, required): Distance along the first line (>= 0)
- `handles` (array of string, required): Two line handles, or one polyline handle
- `distance2` (number, optional): Distance along the second line (default distance1)
- `pick_points` (array of array, optional): Optional [[x, y], [x, y]]: a point on the part of each line to keep

---

## Entity Properties

### set_entity_properties

Change layer, color, linetype, lineweight, linetype scale and/or transparency of existing entities, picked by handles or by the query_entities filters. Every change is read back; entities on locked layers or changes AutoCAD did not keep are reported per handle. A missing layer or an unloaded linetype is refused up front (nothing changed). One undo step.

**Parameters:**

- `color` (integer | string, optional): ACI 1-255, 'ByLayer' or 'ByBlock'
- `dry_run` (boolean, optional, default: False): Only report what would change
- `filters` (object, optional): Select targets with the filters of query_entities (entity_types, layers, color, color_range, linetype, lineweight, transparency, text_contains, bounding_box, text_style, block_name, z_min, z_max, ...). At least one filter; an empty filter is refused. Give handles OR filters.
- `handles` (array of string, optional): Exact entities to change (hex handles). Give handles OR filters.
- `layer` (string, optional): Target layer (must exist - see create_layer)
- `linetype` (string, optional): Loaded linetype name, 'ByLayer' or 'ByBlock'
- `linetype_scale` (number, optional): Linetype scale (> 0)
- `lineweight` (integer | string, optional): Hundredths of a mm (0,5,9,13,15,18,20,25,30,35,40,50,53,60,70,80,90,100,106,120,140,158,200,211), 'ByLayer', 'ByBlock' or 'Default'
- `transparency` (integer | string, optional): 0-90, 'ByLayer' or 'ByBlock'

### edit_text

Edit TEXT/MTEXT entities picked by handles or filters: set the whole content (text) OR replace a substring (find -> replace), and/or set height, rotation (with angle_unit) or text style. MTEXT is edited as its raw string, which can contain formatting codes (\P = new paragraph). Reports a few old -> new samples. One undo step.

**Parameters:**

- `angle_unit` (string, optional): Unit of rotation - required with it, no default
  - one of: `gon`, `deg`, `rad`
- `dry_run` (boolean, optional, default: False): Only report what would change
- `filters` (object, optional): Select targets with the filters of query_entities (entity_types, layers, color, color_range, linetype, lineweight, transparency, text_contains, bounding_box, text_style, block_name, z_min, z_max, ...). At least one filter; an empty filter is refused. Give handles OR filters.
- `find` (string, optional): Substring to replace (needs replace)
- `handles` (array of string, optional): Exact entities to change (hex handles). Give handles OR filters.
- `height` (number, optional): New text height
- `match_case` (boolean, optional, default: True): Case-sensitive find
- `replace` (string, optional): Replacement for find ("" deletes)
- `rotation` (number, optional): New rotation in angle_unit
- `style` (string, optional): Existing text style name
- `text` (string, optional): New whole content

### set_block_attributes

Set attribute values on block references picked by handles or filters (e.g. filters={"block_name": "9"}): values={"TAG": "value"}, tags case-insensitive. A tag a block does not have, or a constant attribute, is reported per block - nothing is invented. One undo step.

**Parameters:**

- `values` (object, required): {"TAG": "value", ...}
- `dry_run` (boolean, optional, default: False): Only report what would change
- `filters` (object, optional): Select targets with the filters of query_entities (entity_types, layers, color, color_range, linetype, lineweight, transparency, text_contains, bounding_box, text_style, block_name, z_min, z_max, ...). At least one filter; an empty filter is refused. Give handles OR filters.
- `handles` (array of string, optional): Exact entities to change (hex handles). Give handles OR filters.

### set_draw_order

Draw order of any entities - rasters, hatches, lines, blocks, ...: 'back' (below everything, e.g. an orthophoto under the drawing), 'front', or 'above' / 'below' a reference entity. Entities keep their order among themselves; every move is read back from the space's draw order.

**Parameters:**

- `order` (string, required)
  - one of: `back`, `front`, `above`, `below`
- `filters` (object, optional): Select them with the filters of query_entities (entity_types, layers, color, block_name, bounding_box, ...). Give handles OR filters.
- `handles` (array of string, optional): Entities to move (hex handles). Give handles OR filters.
- `reference` (string, optional): above / below: handle of the entity to go above or below (same space)

### set_hatch_properties

Change existing hatches picked by handles or filters (the filters of query_entities; only hatches are taken): pattern, scale, angle - or a gradient (name, two colours ACI or RGB, angle, centred). A pattern hatch becomes a gradient when gradient is given, and back with pattern. Layer, colour etc. are set_entity_properties. Every value read back; dry_run.

**Parameters:**

- `angle` (number, optional): Pattern angle (in angle_unit)
- `angle_unit` (string, optional): Unit of angle / gradient_angle - required with them
  - one of: `gon`, `deg`, `rad`
- `dry_run` (boolean, optional, default: False): Only report what would change
- `filters` (object, optional): The filters of query_entities, e.g. {"layers": ["SRAFY"]}
- `gradient` (string, optional): New gradient fill; turns a pattern hatch into a gradient
  - one of: `LINEAR`, `CYLINDER`, `INVCYLINDER`, `SPHERICAL`, `INVSPHERICAL`, `HEMISPHERICAL`, `INVHEMISPHERICAL`, `CURVED`, `INVCURVED`
- `gradient_angle` (number, optional): Gradient angle (in angle_unit)
- `gradient_centered` (boolean, optional): Gradient symmetric (true) or shifted
- `gradient_colors` (array, optional): Two colours [c1, c2]: ACI 1-255, colour name or [r, g, b]
- `handles` (array of string, optional): Hatches (hex handles). Give handles OR filters.
- `pattern` (string, optional): New pattern (SOLID, ANSI31, ...); turns a gradient into a pattern hatch
- `scale` (number, optional): Pattern scale

---

## Measurement Operations

### measure_distance

Distance between two points: 3D, horizontal (2D, Z ignored) and the height difference dZ.

**Parameters:**

- `point1` (array of number, required): [x, y] or [x, y, z]
- `point2` (array of number, required): [x, y] or [x, y, z]

### measure_entity_length

Length / perimeter of entities picked by handles or filters, each with its basis, plus the total (e.g. all pipes on a layer). mode: 2d = horizontal length, Z ignored; 3d = true length with Z; auto (default) = 3D for lines and 3D polylines, otherwise the length in the entity's own plane. Entities that have no length are listed with the reason.

**Parameters:**

- `filters` (object, optional): Select them with the filters of query_entities (entity_types, layers, color, block_name, bounding_box, ...). Give handles OR filters.
- `handles` (array of string, optional): Exact entities (hex handles). Give handles OR filters.
- `mode` (string, optional, default: 'auto'): Length basis (default auto)
  - one of: `auto`, `2d`, `3d`

### measure_entity_area

Area of closed entities picked by handles or filters, each, plus the total, in square drawing units. A polyline counts as closed by its flag or when its first and last vertex coincide in plan; a 3D polyline gives its horizontal area. Entities that are not closed are listed with the reason.

**Parameters:**

- `filters` (object, optional): Select them with the filters of query_entities (entity_types, layers, color, block_name, bounding_box, ...). Give handles OR filters.
- `handles` (array of string, optional): Exact entities (hex handles). Give handles OR filters.

### measure_angle

Angle at vertex between the rays to point1 and point2 (0-180 degrees), reported in gon, degrees and radians.

**Parameters:**

- `point1` (array of number, required): First point
- `point2` (array of number, required): Second point
- `vertex` (array of number, required): Vertex

---

## Layer Management

### create_layer

Create a new layer with color and description. An EXISTING layer is left unchanged and reported (use set_layer_properties to change it).

**Parameters:**

- `name` (string, required): Layer name
- `color` (integer | string, optional): ACI 1-255 or red/yellow/green/cyan/blue/magenta/white/gray/light_gray (default white). An existing layer is left unchanged.
- `description` (string, optional): Layer description

### get_all_layers

List every layer with color, linetype, lineweight, state (current, off, frozen, locked, no-plot) and description.

**Parameters:** none

### set_current_layer

Set the active/current layer in AutoCAD

**Parameters:**

- `name` (string, required): Layer name to set as current

### set_layer_state

Turn layers on/off, freeze/thaw, lock/unlock and set plottable - for names or wildcards. Each change is read back. Freezing the current layer is refused with the reason (AutoCAD only says 'invalid layer'). Xref layers (e.g. "KN|*") are included - their state is this drawing's override, kept while VISRETAIN = 1. Regenerates once when visibility changed.

**Parameters:**

- `layers` (array of string, required): Layer names or wildcards, e.g. ["KN_*", "POPIS"]; ["*"] = all layers
- `frozen` (boolean, optional): true = freeze, false = thaw
- `locked` (boolean, optional): true = lock, false = unlock
- `on` (boolean, optional): true = on, false = off
- `plottable` (boolean, optional): true = plot, false = do not plot

### set_layer_properties

Set color (ACI 1-255 or name), linetype (loaded), lineweight (AutoCAD value or 'Default'), description and/or transparency (0 = opaque ... 90) of layers by names or wildcards (["*"] = all). Each change is read back; transparency through the AutoLISP property system (COM has none), the view is regenerated so it shows.

**Parameters:**

- `layers` (array of string, required): Layer names or wildcards, e.g. ["KN_*", "POPIS"]; ["*"] = all layers
- `color` (integer | string, optional): ACI 1-255 or red/yellow/green/cyan/blue/magenta/white/gray/light_gray
- `description` (string, optional): Layer description
- `linetype` (string, optional): Loaded linetype name
- `lineweight` (integer | string, optional): Hundredths of a mm (e.g. 25 = 0.25 mm) or 'Default'
- `transparency` (integer, optional): Display transparency percent: 0 = opaque, 90 = most transparent
  - range: 0 to 90

### rename_layer

Rename a layer; its entities stay on it. Refused for 0 / Defpoints / xref layers, an existing target name (use delete_layer with merge_into to combine layers) and characters AutoCAD does not allow.

**Parameters:**

- `name` (string, required): Current layer name
- `new_name` (string, required): New layer name

### delete_layer

Delete layers by names or wildcards (layers, e.g. ["KN_*"]; an existing layer name is taken literally). A layer holding entities (model/paper space or inside block definitions) is refused with the counts, unless merge_into names the layer to move them to first (like LAYMRG). 0, Defpoints, the current layer and xref layers are never deleted - they are listed with the reason. dry_run shows what would happen without changing anything.

**Parameters:**

- `layers` (array of string, required): Layer names or wildcards to delete
- `dry_run` (boolean, optional, default: False): Only report
- `merge_into` (string, optional): Move their entities to this layer first (never deleted itself)

### purge_drawing

Remove unused layers, linetypes, text styles, dimension styles and blocks (AutoCAD PurgeAll, repeated until nothing more goes). dry_run (default) runs the same purge and takes it back with UNDO, listing exactly what a real purge would remove, and checks the drawing is unchanged. The list includes unused styles and linetypes that came with the drawing template - show it to the user before a real purge. extras adds passes the plain purge does not make: regapps (unused registered applications), zero_length (zero-length lines / arcs / polylines), empty_texts (texts that are empty or only spaces), orphaned_data (DGN linetype leftovers), scale_list (reset the annotation scale list to AutoCAD's default - the cure for drawings bloated with hundreds of scales), render_leftovers (inserts of the old RENDER blocks AVE_RENDER / AVE_GLOBAL; the blocks and the layer ASHADE then go with the purge), or all for these. constraints (geometric and dimensional constraints in model and paper space, AutoCAD DELCONSTRAINT; the geometry stays, block definitions keep theirs) is not part of all - a drawing may hold constraints on purpose, so name it.

**Parameters:**

- `dry_run` (boolean, optional, default: True): Only list what would be removed
- `extras` (array of string, optional): Extra purge passes (default none); all = every pass except constraints

### audit_drawing

Check the drawing's database for errors (AutoCAD AUDIT). dry_run (default) only reports: errors found and AutoCAD's report; dry_run = false lets AutoCAD fix what it can and reports errors found, fixed and objects erased (one undo step). Use it on a drawing that behaves strangely, before purge_drawing. The report text is in AutoCAD's language.

**Parameters:**

- `dry_run` (boolean, optional, default: True): true (default) = check only; false = fix the errors

---

## Entity Queries

### query_entities

Find entities by filters (all optional, combined with AND; no filters = every entity), model and paper space. Lists handle, type, layer and text (max_results, default 200) or, with count_only, the exact number. The same filters object is taken by every tool that acts on entities.

**Parameters:**

- `count_only` (boolean, optional, default: False): Only the exact number of matches (no list, no cap)
- `filters` (object, optional): Entity filters, combined with AND
- `max_results` (integer, optional, default: 200): Maximum results to list (default 200)

### remove_duplicates

Delete duplicate entities among those given by handles OR filters (AutoCAD OVERKILL): lines (also drawn the other way round), arcs, circles, polylines, texts, points and block references lying exactly on each other with the same properties; one of each stays. tolerance widens 'exactly' (e.g. 0.001); ignore lets one property differ (layer, color, ...) or all. Entities at different heights are never duplicates. The three options that CHANGE geometry are off by default: combine_overlapping (collinear lines that partly overlap become one), combine_end_to_end (collinear lines meeting at their ends become one), optimize_polylines (needless collinear vertices go). dry_run (default) runs it, lists what would be removed / changed and takes it back. Works in the active space; entities on locked layers are left out.

**Parameters:**

- `combine_end_to_end` (boolean, optional, default: False): Merge collinear lines that meet end to end
- `combine_overlapping` (boolean, optional, default: False): Merge collinear lines that partly overlap
- `dry_run` (boolean, optional, default: True): true (default) = only report; false = delete
- `filters` (object, optional): Entity filters, combined with AND (e.g. {"layers": ["*"]} for everything). Give handles OR filters.
- `handles` (array of string, optional): Exact entities (hex handles). Give handles OR filters.
- `ignore` (string, optional, default: 'none'): A property that may differ between duplicates (AutoCAD takes one, or all)
  - one of: `none`, `all`, `color`, `layer`, `linetype`, `linetype_scale`, `lineweight`, `thickness`, `transparency`, `plot_style`, `material`
- `optimize_polylines` (boolean, optional, default: False): Remove needless vertices inside polylines
- `tolerance` (number, optional, default: 1e-06): Distance within which geometry counts as equal (default 0.000001)

### delete_entities

Delete entities given by handles OR filters (the filters of query_entities). An empty target is refused; no result limit. All matches go, in all layouts and on frozen / off layers too. Entities on locked layers are skipped and reported; entities inside block definitions are refused. dry_run only reports what would go.

**Parameters:**

- `dry_run` (boolean, optional, default: False): Only report what would be deleted
- `filters` (object, optional): Entity filters, combined with AND. Give handles OR filters.
- `handles` (array of string, optional): Exact entities (hex handles). Give handles OR filters.

### select_entities

Highlight entities in AutoCAD as the active (pickfirst) selection - by handles OR filters (the filters of query_entities) - so the user can act on them with any command. The other direction (what the user selected) is pick_entities.

**Parameters:**

- `filters` (object, optional): Entity filters, combined with AND. Give handles OR filters.
- `handles` (array of string, optional): Exact entities (hex handles). Give handles OR filters.

### pick_entities

Which entities the USER points at in AutoCAD. mode 'current': what is selected in the drawing right now (the user's highlighted selection). mode 'pick': a prompt appears at AutoCAD's command line, the user selects objects (click, window, ...) and presses Enter - single=true takes one click; waits up to timeout seconds, ESC cancels. Returns handle, type, layer, block name and attribute values (texts: content); the picked objects stay selected. Use get_entity for full details.

**Parameters:**

- `mode` (string, optional, default: 'current')
  - one of: `current`, `pick`
- `prompt` (string, optional): pick: text shown at the command line
- `single` (boolean, optional, default: False): pick: one click instead of a selection ended by Enter
- `timeout` (number, optional, default: 120): pick: seconds to wait for the user (default 120, max 600)

### find_crossings

Where other entities cross one line, as stations along it (e.g. where slope edges, pipes or parcel borders cross a sewer line). The line is a line, arc, circle, polyline (also 3D), ellipse or spline given by handle - or the one curve the user has selected in AutoCAD. Crossings are computed on the plan (Z ignored, unlike AutoCAD's own intersection), whatever the current view or UCS; the reply is a table sorted by station (plan distance from the line's start) with X Y in WCS, the height of the line and of the other entity at each crossing and their difference, handle, type and layer. By default every curve in the line's space is checked; narrow it with layers or give handles. Nothing is changed.

**Parameters:**

- `handle` (string, optional): The line (hex handle). Omit to use the single curve selected in AutoCAD.
- `handles` (array of string, optional): Cross with exactly these entities instead of scanning the drawing
- `include_points` (boolean, optional, default: False): Also list blocks / points whose insertion point lies on the line (within tolerance, at least 1e-6) with their station
- `layers` (array of string, optional): Only entities on these layers (names or wildcards; an existing layer name is taken literally). Give layers OR handles.
- `tolerance` (number, optional, default: 0): Plan distance within which an end drawn short of the other curve still counts (reported as a near end). Default 0 = true crossings only

### get_entity

Everything about entities picked by handle (up to 50 per call): type, space (Model / layout / block), layer, color, linetype, lineweight, transparency, type data (text, height, length, radius, area, block name, attribute values, ...), the full geometry (vertices with Z, arc segments, fit/control points, insertion, scale, rotation) and the bounding box with its size. Angles are in radians as AutoCAD stores them.

**Parameters:**

- `handles` (array of string, required): Entity handles (hex), 1-50
- `max_vertices` (integer, optional, default: 500): At most this many vertices / points per entity (default 500)

---

## Block Operations

### insert_block

Insert a block at a position with optional attribute values, rotation (counter-clockwise, with angle_unit) and uniform scale. Returns the handle.

**Parameters:**

- `block_name` (string, required): Block name (must exist in the drawing)
- `insertion_point` (array of number, required): Insertion point [x, y] or [x, y, z]
- `angle_unit` (string, optional): Unit of the angle(s) - required whenever an angle is given, no default
  - one of: `gon`, `deg`, `rad`
- `attributes` (object, optional): {tag: value}
- `layer` (string, optional): Layer (optional)
- `rotation` (number, optional): Rotation in angle_unit (default 0)
- `scale` (number, optional, default: 1.0): Uniform scale (default 1)

### get_block_definitions

Block definitions of the drawing. Without block_name: every named definition (no layouts, anonymous blocks or xrefs) with its entity count, how many times it is inserted, and its attribute tags - sorted by inserts. With block_name: the full content of that one definition - every entity with geometry, layer and color, attribute definitions with tag, prompt, default, height, alignment, style and flags (enough to rebuild the block).

**Parameters:**

- `block_name` (string, optional): One definition to show in detail (exact name)
- `max_entities` (integer, optional, default: 200): Detail: at most this many entities (default 200)

### get_block_references

Block references (inserts) with handle, block name, layer, insertion point, rotation, scale and the VALUES of their attributes - model and paper space. filters = the filters of query_entities (block_name, layers, bounding_box, ...; the type is always block), and attributes = {tag: pattern} with * and ? wildcards, case-insensitive (e.g. {"C": "G27*"} finds survey points by number). For the exact number of inserts use query_entities with count_only.

**Parameters:**

- `attributes` (object, optional): {tag: pattern}; every given tag must match (wildcards * ?)
- `filters` (object, optional): The filters of query_entities, e.g. {"block_name": "620", "layers": ["KN_*"]}
- `max_results` (integer, optional, default: 100): At most this many inserts (default 100)

---

## Drawing Cleanup

### flatten_to_zero

Flatten the whole drawing to the world Z=0 plane so a 2D-only format converter accepts it. Walks ALL containers (model space, every paper-space layout, every block definition) plus block-insert attributes. Detects Z via each entity's WORLD bounding box (not the Elevation property), so it catches the case where a near-axis normal amplified by huge survey coordinates produces a real mm-scale Z offset that Elevation reads as ~0. Zeroes geometry Z and Thickness; planar polylines get Normal=(0,0,1) + Elevation=0 (no XY drift). Genuinely 3D entities (non-zero bbox depth, unknown type) are left untouched and counted as skipped. dry_run previews counts. DESTRUCTIVE when dry_run=false (UNDO available in AutoCAD).

**Parameters:**

- `dry_run` (boolean, optional, default: True): If true (default), only preview; do not modify

### clip_to_boundary

Keep model space inside (or outside) any closed boundary: a closed polyline with arcs, a circle, a frame block (its largest closed outline, rotated/scaled), a polygon of points or a window; or the one frame block on frame_layer (e.g. 'A4LIST'). Lines, arcs, circles, polylines (bulges, widths) and 3D polylines (Z interpolated) are cut exactly at the boundary - also on its arcs - and keep their layer, colour, linetype, lineweight and transparency; ellipses stay ellipses; splines become polylines (reported). Hatches (also non-associative) are cut exactly with their islands and rebuilt with the same pattern. Texts, blocks and points stay or go by their insertion point; xrefs, images, dimensions crossing the boundary are kept whole (listed). The boundary entity itself and layouts are never touched; entities on locked layers are refused before any change. dry_run (default true) reports what would happen.

**Parameters:**

- `boundary_handle` (string, optional): Closed polyline, circle or frame block reference (hex handle) - e.g. from pick_entities
- `dry_run` (boolean, optional, default: True): Only report (default true)
- `frame_layer` (string, optional): Layer holding exactly one frame block, e.g. 'A4LIST'
- `keep` (string, optional, default: 'inside'): inside = clip the drawing to the boundary; outside = cut a hole
  - one of: `inside`, `outside`
- `points` (array of array, optional): Polygon [[x, y], ...] (WCS), at least 3 points
- `window` (array of array, optional): Two opposite corners [[x1, y1], [x2, y2]]

---

## Raster Images

### attach_raster

Attach an image (TIF, JPG, PNG, ECW, ...; WEBP etc. converted to PNG next to it) as a reference and place it. georef 'auto': from its world file (.tfw/.jgw/.pgw/.wld, values taken as they are = WCS, e.g. negative national-grid coordinates) or GeoTIFF tags, else from insertion_point; 'world_file': must have one; 'manual': insertion_point (lower-left corner, WCS) + width or pixel_size + rotation. A world file with non-square pixels or skew that AutoCAD cannot show within max_deviation is refused with the error. The path is stored relative to the drawing when possible. Placement is independent of the active UCS. resample = true writes a north-up copy instead of refusing.

**Parameters:**

- `path` (string, required): Image file (absolute, or relative to the drawing)
- `angle_unit` (string, optional): Unit of rotation (required for a non-zero rotation)
  - one of: `gon`, `deg`, `rad`
- `georef` (string, optional, default: 'auto')
  - one of: `auto`, `world_file`, `manual`
- `insertion_point` (array of number, optional): manual: lower-left corner [x, y] or [x, y, z], WCS
- `layer` (string, optional): Existing layer for the image (default: current layer)
- `max_deviation` (number, optional): Largest allowed corner error when a world file is not a plain scale + rotation (default half a pixel)
- `name` (string, optional): Image name (default: file name; a taken name gets _2, _3, ...)
- `output_path` (string, optional): resample: output .tif / .png (default <name>_georef.tif next to the image)
- `overwrite` (boolean, optional, default: False): resample: replace an existing output file
- `path_type` (string, optional, default: 'relative'): Store the path relative to the drawing (needs a saved drawing on the same drive) or full
  - one of: `relative`, `full`
- `pixel_size` (number, optional): manual: drawing units per pixel (instead of width)
- `resample` (boolean, optional, default: False): When the world file is beyond max_deviation: write a north-up copy (<name>_georef.tif + world file, transparent outside) NEXT TO the image and attach that instead of refusing
- `rotation` (number, optional, default: 0): manual: rotation counter-clockwise from WCS X (in angle_unit)
- `send_to_back` (boolean, optional, default: False): Put the image below everything in its space
- `width` (number, optional): manual: image width in drawing units
- `world_file` (string, optional): World file to use instead of the one next to the image

### get_raster_info

Raster images (all, or by handles / filters): name, layer, stored and resolved file path (relative = to the drawing) and whether the file exists, pixels and pixel size, size, rotation in gon and degrees, the 4 corners (WCS), brightness / contrast / fade / transparency / visibility, and whether the image sits where its world file says. Also lists image definitions no image shows.

**Parameters:**

- `filters` (object, optional): Select them with the filters of query_entities (entity_types, layers, color, block_name, bounding_box, ...). Give handles OR filters.
- `handles` (array of string, optional): Raster images (hex handles). Default: all rasters.

### set_raster_display

Brightness, contrast, fade (each 0-100), transparency and visibility of raster images by handles or filters; every value is read back (bitonal images ignore brightness / contrast / fade).

**Parameters:**

- `brightness` (integer, optional): 0-100 (AutoCAD default 50)
- `contrast` (integer, optional): 0-100 (AutoCAD default 50)
- `fade` (integer, optional): 0-100 (0 = none)
- `filters` (object, optional): Select them with the filters of query_entities (entity_types, layers, color, block_name, bounding_box, ...). Give handles OR filters.
- `handles` (array of string, optional): Raster images (hex handles). Give handles OR filters.
- `transparency` (boolean, optional): Transparent background pixels (bitonal / alpha images)
- `visible` (boolean, optional): Show or hide the image

### detach_raster

Detach images like the External References palette: remove the image definition AND every image showing it (delete_entities only erases the images and leaves the definition attached). Pick by names (image names or file names / paths, wildcards), by handles of raster images, or every definition no image shows (unreferenced).

**Parameters:**

- `dry_run` (boolean, optional, default: False): Only list what would go
- `handles` (array of string, optional): Raster images whose definitions go
- `names` (array of string, optional): Image names or file names / paths, wildcards allowed, e.g. ["ZILINA_*"]
- `unreferenced` (boolean, optional, default: False): Also every definition that no image shows

---

## External References

### attach_xref

Attach a DWG as an external reference (overlay by default, so it is not carried into drawings that reference this one), placed in WCS independent of the active UCS (AutoCAD's own attach call works in the UCS - under a UCS rotated by 180 deg it turned maps upside down). Default insertion 0,0,0, scale 1, rotation 0 = a map in the same coordinates lands in place. The path is stored relative to the drawing when possible; reports whether it resolved, its extent and how many XREF|* layers came with it (set_layer_state works on them). The same file attached again adds another insert of the existing xref.

**Parameters:**

- `path` (string, required): .dwg file (absolute, or relative to the drawing)
- `angle_unit` (string, optional): Unit of rotation (required for a non-zero rotation)
  - one of: `gon`, `deg`, `rad`
- `insertion_point` (array of number, optional): [x, y] or [x, y, z] WCS (default 0,0,0)
- `layer` (string, optional): Existing layer for the insert (default: current layer)
- `name` (string, optional): Xref name (default: file name)
- `overlay` (boolean, optional, default: True): true = overlay, false = attachment (nests into drawings that reference this one)
- `path_type` (string, optional, default: 'relative')
  - one of: `relative`, `full`
- `rotation` (number, optional, default: 0): Counter-clockwise from WCS X (in angle_unit)
- `scale` (number, optional, default: 1.0): Uniform scale

### repair_reference_paths

Repair the file paths of every external reference in the active drawing -- attached raster images (AcDbRasterImage) and XREF drawings -- by rewriting them to paths RELATIVE to the host DWG, so the drawing stays portable and the references keep resolving when the project tree moves or opens on another machine (the classic 'image inserted with a colleague's absolute OneDrive path that no longer exists' case). For each reference whose stored path no longer resolves, the file is located by name under search_root (default: the DWG's parent/project folder) and the reference is relinked with a relative path. With convert_all=true it ALSO rewrites references whose absolute path still resolves into relative form (full portability rebuild). Requires the drawing to be saved to disk. Use dry_run=true (default) first to preview every old->new path change. Reapplies live for rasters; XREFs may need a reload/reopen.

**Parameters:**

- `convert_all` (boolean, optional, default: False): Also convert already-resolving ABSOLUTE paths to relative (portability rebuild). Default false = only fix broken ones.
- `dry_run` (boolean, optional, default: True): If true (default), only preview; do not modify
- `include_rasters` (boolean, optional, default: True): Process raster images (default true)
- `include_xrefs` (boolean, optional, default: True): Process attached XREF drawings (default true)
- `search_root` (string, optional): Folder tree to search for missing files. Default: the DWG's parent (project root).

---

## PDF Import

### import_pdf

Import pages of a PDF as editable geometry (lines, polylines, text, hatches) with AutoCAD PDFIMPORT; the content becomes the drawing's own entities (not a reference). Each page's lower-left corner goes to insertion_point (WCS), the next page `spacing` further along WCS X. Scale 1 = 1 drawing unit per PDF inch (A4 = 8.27 x 11.69); a 1:500 plan in a metre drawing needs scale 0.0254 * 500 = 12.7. Rotation in degrees counter-clockwise about the insertion point, independent of the UCS and angle settings. With `layer` everything goes to that layer, otherwise to the layers PDFIMPORT creates (PDF_Geometrie, PDF_Text, ...).

**Parameters:**

- `path` (string, required): Full path to the PDF file
- `angle_unit` (string, optional): Unit of rotation - required with it, no default
  - one of: `gon`, `deg`, `rad`
- `insertion_point` (array of number, optional): [x, y] or [x, y, z] in WCS for the first page's lower-left corner (default [0, 0, 0])
- `layer` (string, optional): Put all imported entities on this layer (created if needed)
- `pages` (string, optional, default: '1'): Pages: '1' (default), '1,3,5', '1-5', '1-3,5,7' or 'all'
- `rotation` (number, optional, default: 0.0): Counter-clockwise about the insertion point, in angle_unit (default 0)
- `scale` (number, optional, default: 1.0): Drawing units per PDF inch (default 1.0)
- `spacing` (number, optional, default: 1000.0): WCS X offset between pages (default 1000)
