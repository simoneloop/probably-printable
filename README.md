# Probably Printable

*Measure twice. Slice once. Probably.*

A [single checklist](skills/probably-printable/SKILL.md) for designing filament prints with SolidCraft via MCP, checking toolpaths and updating one named 3MF across multiple plates. It uses your printer and filament profile.

## Install in Codex

    $skill-installer Install https://github.com/simoneloop/probably-printable/tree/main/skills/probably-printable

Start a fresh session with SolidCraft MCP connected and your slicer available. Try this in English or Italian.

    $probably-printable Tighten the sleeve on plate 4. Keep the printed arms and slider.
    Check clearance and support placement, then tell me what to reprint.

For compatible plugin clients, use [plugin.json](plugin.json).

## Optional checks

The [Python tools](skills/probably-printable/scripts/) use the standard library. Run each with `--help`. The fit calculator is generic. The plate settings, slicing and toolpath checks target supported Bambu formats. Use your slicer’s preview for other formats.

Compare the preview or sent G-code with a test slice of the same plate. The tool reports differences in grams, metres and global settings. Check object overrides and toolpaths separately.

    python skills/probably-printable/scripts/check_consumption.py preview.gcode test.3mf --plate 1

See the [test results](VALIDATION.md) or run the tests locally.

    python -m unittest discover -s tests
