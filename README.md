# leadership-portfolio-deck

A Claude Code skill for generating the weekly portfolio review PPTX from a
single source spreadsheet.

## Status

**Scaffold.** The skill structure, design spec, and starter code are in
place. The implementation (Jinja templates and the Python entry point) is
still a TODO.

## How to finish this skill in Claude Code

1. Open this folder in Visual Studio with the Claude extension active.

2. In the Claude pane, paste this prompt:

   > Read `SKILL.md` and `DESIGN.md`. Then look at the reference HTML files
   > in `examples/` and the stub at `scripts/build_deck.py`.
   >
   > Your job:
   > 1. Convert `examples/timeline_reference.html` and
   >    `examples/project_detail_reference.html` into Jinja2 templates in
   >    `templates/timeline.html.j2` and `templates/project_detail.html.j2`.
   >    Identify which substrings are data and replace them with `{{ var }}`
   >    placeholders. Preserve everything else exactly — visual styling,
   >    layout, colors, and structure are locked.
   > 2. Fill in the TODO functions in `scripts/build_deck.py`.
   > 3. Run a test build using `examples/portfolio.xlsx` and the
   >    `--today 2026-05-04` flag (so the output matches the reference
   >    renderings).
   >
   > Before writing any code, ask any clarifying questions you have on
   > the schema, derived content, or visual constraints documented in
   > `DESIGN.md`.

3. Iterate. Claude Code can re-run the pipeline and you'll see actual
   PNGs / PPTXs to evaluate.

## Files

```
SKILL.md                      ← Skill spec (Claude reads this first)
DESIGN.md                     ← Authoritative schema + design decisions
README.md                     ← This file
templates/                    ← Jinja2 templates (to be created)
examples/
  portfolio.xlsx              ← Demo workbook (v5)
  timeline_reference.html     ← Hardcoded reference rendering
  project_detail_reference.html
scripts/
  build_deck.py               ← Skill entry point (stubbed)
```

## Critical reminders

- This is NOT MS Project. No critical paths, no auto-target generation.
- Visual templates are locked. Don't redesign — surface visual issues.
- Active=FALSE projects are skipped (soft delete preserves history).
- Always render every active project regardless of weekly activity.

## Running

Once Claude Code finishes the implementation:

```bash
python scripts/build_deck.py path/to/portfolio.xlsx
```

Or with overrides:

```bash
python scripts/build_deck.py portfolio.xlsx \
  --output deck.pptx \
  --today 2026-05-04
```
