# Probably Printable

*Measure twice. Slice once. Probably.*

A Codex skill for designing parts with SolidCraft MCP and checking what actually gets printed. It follows the load through a joint, checks fit and print orientation, and keeps one named 3MF per product across revisions.

## Install in Codex

Paste this into Codex:

    $skill-installer Install https://github.com/simoneloop/probably-printable/tree/main/skills/probably-printable

Then start a fresh session and try:

    $probably-printable Design a 160 x 90 x 40 mm box with a removable lid.
    Use my current printer profile. Check the fit and put each part on its own plate.

Or use the [portable plugin manifest](plugin.json) with a compatible plugin client. Choose one installation method. The skill instructions are in Italian. You can ask in English or Italian.

## What you need

- SolidCraft connected via MCP for CAD work. The package does not install or launch an MCP server for you.
- A compatible slicer and a real printer profile for toolpath checks. Multi-plate features depend on the slicer.
- Python 3.10+ for the optional read-only project comparison. No third-party Python packages required for that script.

## Updating an existing part

    $probably-printable Update only the extension on plate 2. Keep the printed mating
    parts compatible, compare the critical sections and check the sliced paths.

For object settings in Bambu-style projects, run from the repository root:

    python skills/probably-printable/scripts/check_plate.py original.3mf candidate.3mf 2

The last argument is the internal plater_id. Review the reported changes. The script conservatively rejects shared objects, unrelated archive changes and unsupported edits. Regenerated thumbnails can also trigger a rejection. It does not validate geometry or load capacity.

## Checks and limits

Development exercises included a ribbed bookend, a reconstruction of a modular extension and a two-plate box with a lid. These were CAD and slicing checks. Check filament temperatures, clearances and load-bearing parts on your own hardware. Custom support fins remain experimental.

Run the archive comparison tests with:

    python -m unittest discover -s tests
