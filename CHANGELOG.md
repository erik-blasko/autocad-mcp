# Changelog

Changes of the published builds of AutoCAD MCP. The version number is the
version of the server; numbers missing here were not published.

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
