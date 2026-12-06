# Changelog

Changes of the published builds of AutoCAD MCP. The version number is the
version of the server; numbers missing here were not published.

## [1.0.2] - 2026-12-06

Fixes of problems seen while recording the README demos.

- New and changed entities show at once. AutoCAD did not draw what a tool
  had just created (texts, tables, even a circle) until the next command,
  and the result of `undo` showed late too; you had to regenerate the
  drawing to see it. The server now refreshes AutoCAD's window after every
  change, without a regen.
- `create_table` without a title shows every header cell. The first row
  stayed merged across all columns, so a header "Item | Qty" showed only
  "Item".
- `create_table` sizes its columns by the real width of the text, so short
  cells no longer wrap ("Qty" was split into "Qt / y").
- `create_mtext` describes bold and italic correctly: `{\fArial|b1;...}`
  and `{\fArial|i1;...}` (TrueType fonts). The earlier hint `{\b1;...}` is
  not an MText code and printed "1;..." as text.
- Claude Desktop extension: `autocad-mcp-1.0.2.mcpb` is an asset of the
  release; the MCP Registry entry (`server.json`) points to it.

## [1.0.0] - 2026-12-02

First public release. The server is the same as 0.86.2.

- Claude Desktop extension: `autocad-mcp-1.0.0.mcpb` (MCP Bundle) is an
  asset of the release - open it to install; tested on Claude Desktop. The
  server is listed in the MCP Registry as `io.github.erik-blasko/autocad-mcp`
  (`server.json`).
- Installing needs no GitHub account: the Claude Code plugin install
  (`claude plugin marketplace add` + `install`) and the ZIP download were
  tested on a fresh Windows without a GitHub login.

## [0.86.2] - 2026-11-30

Findings of a second clean install, in Claude Code, Claude Desktop's Code
tab and Claude Desktop's Chat.

- Opening the plugin folder (for example the unpacked ZIP) in Claude Code
  no longer adds a second `autocad` server that fails to start. The
  plugin's server settings moved from `.mcp.json` into `plugin.json`.
- README, other clients: the ZIP from GitHub unpacks into
  `autocad-mcp-main` - the paths in the configuration point to the folder
  that contains `plugins`. Claude Desktop is described by its configuration
  file `claude_desktop_config.json` instead of a menu path, because the menu
  and the file's location differ between versions.

## [0.86.1] - 2026-11-30

Findings of a clean install in Windows Sandbox (fresh Windows, AutoCAD 2025,
Claude Code, the plugin from the marketplace).

- The server no longer starts AutoCAD. When AutoCAD was not running, most
  tools started it and worked in a new empty drawing; now they answer
  "AutoCAD is not running" and you start it yourself.
- `set_layer_properties` accepts color names (red, blue, ...) like
  `create_layer`, as its description says. Before, only numbers worked.
- Logs: every tool call gets a result line, a failed call is logged as a
  warning with the reason, `errors.log` lists errors with their details,
  and log files that would stay empty are no longer created.
- README: Git is needed when the repository is cloned (also by the Claude
  Code plugin install), uv without winget, downloading Python before the
  first start, the trusted location the server adds in AutoCAD and how to
  remove it after uninstalling.

## [0.86.0] - 2026-11-28

- `select_entities` makes a real selection: the objects get grips and the
  next command you start (MOVE, ERASE, ...) takes them without asking.
  Before, they were only highlighted - the command asked "Select objects"
  again and the highlight stayed after ESC. Handles that do not exist are
  reported as a warning.
- `pick_entities` sees a selection made by `select_entities`.
- Replies say "1 entity" instead of "1 entities".

## [0.85.0] - 2026-11-28

- Every tool that draws something answers the same way: `[OK] <tool>`, the
  handle of the new entity, then its details (a line's length, a
  rectangle's area and perimeter, an arc's angles, ...). A refusal says
  why - for example corners on one line, a negative width or too few
  points for a spline - instead of a bare "Failed to create ...".
- `get_all_layers` shows each layer's transparency.
- `delete_layer` that deletes nothing says so ("nothing deleted").
- `set_hatch_properties` with `dry_run` lists the values it would set.

## [0.84.0] - 2026-11-28

Fixes from testing the tools on a fresh AutoCAD 2025:

- `lengthen_entity` works again - it failed in every published build
  ("must be real number, not NoneType") because of how the build was
  compiled.
- `create_boundary` and `create_hatch` with `internal_point` find the area
  also when it is not on screen; your view is kept.
- `import_pdf` works on a fresh AutoCAD (it failed for every page), and a
  PDF plotted by AutoCAD comes in at the right size: `scale` is always
  drawing units per PDF inch, and the reply names the scale such a PDF was
  plotted with (scale 25.4 = real size of a 1:1 plot in mm).
- `export_pdf` of a landscape layout makes a landscape page (the content
  was cut off on a portrait one), and `create_viewport` centres a new
  viewport on the landscape sheet.
- `recover_drawing` of a file that is in use stops at once and says who
  holds it, instead of leaving AutoCAD waiting at a question.
- `create_rectangle` makes a 2D polyline when the corners have no Z (as
  `create_polyline`), and `corners_oriented` no longer draws a crossed
  shape of half the area.

## [0.83.0] - 2026-11-28

- Text tools warn when the text has characters the font of its style
  cannot draw - they are stored right but drawn and plotted as `?`. The
  Standard style of a new drawing uses `txt.shx`, which has no `ľ`, `ĺ`,
  `ŕ`, en dash `–` or quotes `„ “`. The warning names the characters, the
  style and the font, and advises a style with a TrueType font such as
  Arial. Checked by `create_text`, `create_mtext`, `create_leader`,
  `create_table`, `create_dimension`, `insert_block`, `edit_text` and
  `set_block_attributes`.

## [0.82.0] - 2026-11-28

- `create_polyline` keeps the heights you give. Points `[x, y]` without Z
  give a 2D polyline; points `[x, y, z]` give a 3D polyline, also when
  they all lie at one height, so it is ready for work in space without
  converting it later. Mixing points with and without Z is refused unless
  you set `mode`.
- **Change:** points with the same Z gave a 2D polyline in 0.81.0; they
  now give a 3D one. Use `mode: "2d"` for a 2D polyline at a height.

## [0.81.0] - 2026-11-26

- `create_polyline` makes the usual 2D polyline. Points can be `[x, y]` or
  `[x, y, z]`; when they all lie at one height, the result is a 2D polyline
  at that height, which you can offset, fillet and filter as `polyline`.
  Points at different heights still give a 3D polyline, and the new `mode`
  parameter (`auto`, `2d`, `3d`) chooses the kind yourself.
- **Change:** points with the same Z used to give a 3D polyline; they now
  give a 2D one. Use `mode: "3d"` for the old result.

## [0.80.3] - 2026-11-26

- A drawing just made or opened that does not take the code of the
  AutoLISP tools no longer needs a click from you: the tool notices it
  within about a second and hands the code to AutoCAD another way, and
  later calls in that drawing go that way at once. Every piece of code
  still runs once only.

## [0.80.2] - 2026-11-26

- The tools that run AutoLISP no longer wait their whole timeout (up to
  5 minutes) and then report AutoCAD as busy when AutoCAD does not take
  the code. This happened now and then in a drawing just made from MCP,
  until you clicked into it. The tool now stops within a few seconds and
  asks you to click into that drawing; nothing runs in the meantime, and
  the code does not run later on its own.

## [0.80.1] - 2026-11-26

Fix for a fresh AutoCAD installation:

- `get_drawing_info`, `run_lisp`, `run_command` and the other tools that run
  AutoLISP no longer open "Security - Unsigned Executable File" on every
  call. AutoCAD's default security setting (SECURELOAD 1) asked about each
  file the server loaded, and nothing ran until you answered.
- The server now keeps those files in one folder,
  `%LOCALAPPDATA%\autocad-mcp\lisp`, and adds only that folder to AutoCAD's
  trusted locations (TRUSTEDPATHS). Your own trusted locations and the
  SECURELOAD setting are not changed. If the folder cannot be added, the
  tool says which folder to add under Options - Files - Trusted Locations.

## [0.79.1] - 2026-11-26

Fix in `run_lisp`, `run_command`, `manage_ucs`, `manage_view` and the other
tools that run AutoLISP in AutoCAD:

- When you have a command waiting for input in AutoCAD (for example LINE at
  "Specify first point"), the tool now fails within a few seconds and names
  that command. Before, it waited up to two minutes and then pressed ESC,
  which cancelled your command.
- No ESC is sent for code that never started, and that code is not run
  later when AutoCAD becomes free. ESC is still used to cancel code that
  started and was left waiting for input itself.

Plugin launcher: the server always loads from the plugin folder. Before, a
folder named `autocad_mcp` in the directory Claude Code was started from
was loaded instead.

## [0.76.2] - 2026-11-26

Faster work in drawings with many layers, blocks or styles:

- Layers, text and dimension styles, linetypes, blocks and groups given by
  name are found with one call to AutoCAD instead of going through the whole
  list. In a drawing with 126 layers finding a layer took 0.5 s on every call
  of a creation tool; now it takes about 20 ms.
- Tools that move, copy, rotate, edit or change objects check only the layers
  of those objects for a lock, instead of every layer of the drawing (about
  0.5 s less per call in the same drawing).
- Behaviour is unchanged: names are still matched regardless of upper and
  lower case, a missing layer or style is reported as before, and objects on
  locked layers are still skipped and reported.

## [0.75.1] - 2026-11-20

Fixes in `export_pdf`:

- A paper layout is plotted from what is drawn on it, at 1:1, on the paper of
  that size (for example a 630 x 297 mm frame on 3X1A4). The printer and plot
  area stored in the layout's page setup no longer lead to an empty or wrongly
  sized page; the page setup is left as it was.
- A model space window is plotted correctly also when a paper layout is the
  active tab and in drawings with large coordinates.
- Layer and object transparency is plotted (new parameter `plot_transparency`,
  on by default).

## [0.75.0] - 2026-11-18

Pre-release build for testing the installation; the first public version will be 1.0.0.

- 110 tools: drawing management, geometry creation and editing, annotation,
  layers, blocks, entity queries and properties, measurement, layouts and PDF
  output, raster images, external references, PDF import, drawing cleanup,
  AutoLISP and command line access. See [docs/TOOLS.md](docs/TOOLS.md).
- Distributed as a Claude Code plugin; built for Python 3.14 on 64-bit Windows.
