# leadership-portfolio-deck

Generate a weekly portfolio review PPTX from a single source spreadsheet.

## Triggers

Use this skill when Matt asks for any of:
- "Build the portfolio deck"
- "Generate this week's portfolio review"
- "Update the portfolio slides"
- "Run the portfolio report"
- Anything referring to the leadership portfolio review or weekly project status deck

## What it produces

A single PPTX file at the user's chosen output path containing:

1. **Slide 1 — Phase Timeline.** Gantt-style bars grouped by phase (idea → POC → production → scale). Every active project gets one bar.
2. **Slides 2+ — Per-project detail.** One slide per active project, in the same order as the timeline view (by phase, then by start date within phase).

No lifecycle board. (Earlier versions had one; it was removed because its unique value — per-department health — is now on the per-project detail slide.)

## Inputs

The skill reads `portfolio.xlsx`. The location is provided by the user; default to looking in the current working directory.

The workbook schema is documented in `DESIGN.md` (in this skill folder). Read that file before doing anything else if you're unfamiliar with the schema.

## Outputs

A PPTX written to the user's chosen output path. Default name: `portfolio_review_<YYYY-MM-DD>.pptx`.

The skill also appends one row per active project to the `Snapshots` sheet in the workbook. This is required, not optional — future "diff since last week" features depend on it.

## Implementation pipeline

1. **Validate.** Read every project sheet (skip README, _TEMPLATE, Snapshots, anything starting with `_`). Verify required fields. Surface validation errors clearly; don't silently skip bad data.

2. **Build in-memory project list.** One Python object per project with all fields parsed and derived content computed (see "Derived content" section in `DESIGN.md`).

3. **Render the timeline.** One HTML page from `templates/timeline.html.j2`. Populate with all active projects.

4. **Render per-project detail slides.** One HTML page per active project from `templates/project_detail.html.j2`.

5. **Screenshot.** Use Playwright (headless Chromium) to screenshot each `.page` div at 2× device pixel ratio. Save PNGs to a temp directory.

6. **Assemble PPTX.** Use `python-pptx`. Each slide is a 16:9 layout with one full-bleed image. Order: timeline first, then per-project slides in timeline order.

7. **Snapshot.** Append one row per active project to the Snapshots sheet with current state.

## Templates

The two HTML files in `templates/` are derived from reference renderings with hardcoded demo data. They use Jinja2 syntax (`{{ variable }}`, `{% for %}`, etc.).

Do not change visual styling, layout, colors, typography, or structural decisions. These were designed deliberately. If something visual needs to change, surface it to the user — don't decide.

## Reference files

- `examples/portfolio.xlsx` — the canonical v5 workbook with demo data. Use this for testing.
- `examples/timeline_reference.html` — the original hardcoded reference rendering for the timeline. Useful for visual comparison after you build the templated version.
- `examples/project_detail_reference.html` — the original hardcoded reference rendering for per-project detail. Same purpose.
- `DESIGN.md` — full schema, derived-content rules, and design decisions. Authoritative.

## Critical constraints

These are non-negotiable design decisions made during the system design. Do not relitigate.

- **This is NOT MS Project.** Do not compute critical paths. Do not auto-derive project targets from milestone dependencies. Do not add dependency graphs. The whole point of this system is that it is intentionally lighter than MS Project.

- **No new fields.** The schema is complete. If a feature seems to need a new field, surface that to the user as a design question — don't add it.

- **Visual templates are locked.** Do not "improve" the visual design. If you find what looks like a bug, ask before fixing.

- **Active=FALSE projects are skipped.** Don't render them. Their history stays in Snapshots.

- **Always render every active project.** Don't skip projects with no weekly activity. Empty time-window lists show italic placeholder text ("No completed milestones in the last 7 days").

## First-time setup

When this skill runs for the first time on a fresh workbook (Snapshots sheet is empty), the "diff since last week" features are not yet possible. That's fine. Just append the first batch of snapshot rows. Future runs will be able to diff against them.

## When to ask the user

Ask before proceeding if any of these are true:
- The workbook has validation errors you can't resolve from the data
- A required field is missing from a project sheet
- A milestone has malformed dates
- The output path is ambiguous or already exists
- You think a visual change is needed

Do NOT ask about:
- Anything documented in `DESIGN.md`
- The order of slides
- Whether to render quiet projects (always yes)
- The format of the strikethrough date notation
- Color choices
