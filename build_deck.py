"""
build_deck.py — leadership-portfolio-deck skill entry point

Reads portfolio.xlsx, renders timeline + per-project slides, assembles PPTX,
appends snapshot rows.

Read SKILL.md and DESIGN.md before modifying this file. The schema, derived
content rules, and visual constraints are documented there. The functions
below are stubs with TODO markers — fill them in based on those documents.

Run: python build_deck.py path/to/portfolio.xlsx [--output path/to/deck.pptx]
"""

import argparse
import datetime
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional


# ============================================================ DATA MODEL

@dataclass
class Stakeholder:
    name: str
    role: str
    group: str          # 'Leadership' | 'Marketing' | 'IT' | etc.
    engagement: str     # 'responsible' | 'accountable' | 'consulted' | 'informed'


@dataclass
class Milestone:
    name: str
    owner_dept: str
    target: Optional[datetime.date]
    forecast: Optional[datetime.date]
    actual: Optional[datetime.date]
    status: str         # 'complete' | 'on-track' | 'at-risk' | 'blocked' | 'upcoming'


@dataclass
class Blocker:
    description: str
    owner_dept: str
    expected_resolution: datetime.date
    created: Optional[datetime.date] = None


@dataclass
class Project:
    project_id: str
    name: str
    phase: str          # 'idea' | 'poc' | 'production' | 'scale'
    property: str       # 'FLG' | 'PORT'
    active: bool
    updated: datetime.date

    # Dates
    start: Optional[datetime.date]
    original_target: Optional[datetime.date]
    target: Optional[datetime.date]
    forecast: Optional[datetime.date]

    # RAG dimensions (manager-set)
    rag_scope: str
    rag_schedule: str
    rag_resources: str
    rag_budget: str
    rag_overall: str    # read from the formula cell

    # Counters and narrative
    rebaselines: int
    days_in_idea: Optional[int]
    objective: str
    narrative_type: str
    narrative_text: str
    narrative_dept: str
    dependencies: str   # comma-separated, raw from workbook

    # Tables
    blockers: list[Blocker] = field(default_factory=list)
    stakeholders: list[Stakeholder] = field(default_factory=list)
    milestones: list[Milestone] = field(default_factory=list)
    notes: str = ''


# ============================================================ READ WORKBOOK

def read_workbook(workbook_path: Path) -> list[Project]:
    """Parse all project sheets and return Project objects.

    Skip: README, _TEMPLATE, Snapshots, anything starting with '_'.
    Skip Active=FALSE projects.

    Use openpyxl with data_only=True so the RAG Overall formula resolves
    to its computed value (red/amber/green/gray).

    Row positions are documented in DESIGN.md "Per-project sheet — fixed row
    positions" table. Read by absolute row index.

    Validate as you go. On any validation failure, raise with a clear message
    that names the project and the field.
    """
    # TODO: implement
    raise NotImplementedError


# ============================================================ DERIVED CONTENT

def beneficiary(project: Project) -> str:
    """Stakeholder where engagement=accountable AND group=Leadership.
    Typically one SVP. Return comma-separated names, or '—' if none."""
    # TODO
    raise NotImplementedError


def project_leadership(project: Project) -> str:
    """All stakeholders where group=Leadership. Format: 'Name (Role), ...'."""
    # TODO
    raise NotImplementedError


def project_stakeholders(project: Project) -> str:
    """All stakeholders where group != Leadership. Format: 'Name (Role), ...'."""
    # TODO
    raise NotImplementedError


def accomplishments_this_period(project: Project, today: datetime.date) -> list[str]:
    """Milestones where status=complete AND actual ∈ [today-7, today].
    Format each per DESIGN.md "Milestone formatting" rules."""
    # TODO
    raise NotImplementedError


def activities_next_period(project: Project, today: datetime.date) -> list[str]:
    """Milestones where status != complete AND forecast ∈ [today, today+14].
    Format each per DESIGN.md."""
    # TODO
    raise NotImplementedError


def key_milestones(project: Project, today: datetime.date) -> list[str]:
    """Milestones where status != complete AND forecast ∈ [today, today+90],
    sorted by forecast asc. Format each per DESIGN.md."""
    # TODO
    raise NotImplementedError


def dependency_pills(project: Project) -> list[tuple[str, str]]:
    """Returns [(dept_code, rag_color), ...] for the DEPENDENCIES row.

    Source departments: union of (depts in DEPENDENCIES list) AND
    (depts owning any milestone) AND (depts owning any blocker).

    Per-dept RAG rules:
      red:   any milestone OR active blocker for this dept is blocked
      amber: any non-complete milestone for this dept is at-risk
      green: dept has milestones, all on-track or complete
      gray:  dept appears in dependencies list but has no milestones
    """
    # TODO
    raise NotImplementedError


def format_milestone_with_strikethrough(m: Milestone, completed: bool = False) -> str:
    """If date slipped, render as '(DEPT — <s>target</s> → forecast/actual) name'.
    Otherwise '(DEPT — date) name'.
    Append <BLOCKED> or <AT RISK> tag based on status.
    Returns HTML string — strikethrough uses <s> tag."""
    # TODO
    raise NotImplementedError


# ============================================================ MINI-GANTT

def mini_gantt_geometry(project: Project, today: datetime.date,
                        chart_width_px: int = 720) -> dict:
    """Compute pixel positions for the per-project mini-Gantt.

    Returns dict with:
      bar_x, bar_solid_w, bar_hash_w, bar_total_w  (the bar geometry)
      today_x  (yellow line position)
      tick_xs  (list of x positions for rebaseline ticks within hash zone)
      markers  (list of {label, x, kind} for date markers below bar)

    Range: project.start - 20 days to project.forecast + 20 days.
    Same logic as the timeline view, but per-project zoom.
    """
    # TODO
    raise NotImplementedError


# ============================================================ RENDERING

def render_timeline_html(projects: list[Project], today: datetime.date,
                          template_path: Path) -> str:
    """Render timeline.html.j2 with all active projects."""
    # TODO: load Jinja template, populate, return HTML string
    raise NotImplementedError


def render_project_detail_html(project: Project, today: datetime.date,
                                week_ending: datetime.date,
                                template_path: Path) -> str:
    """Render project_detail.html.j2 for a single project."""
    # TODO
    raise NotImplementedError


def screenshot_html(html: str, output_png: Path):
    """Write HTML to a temp file, render with headless Chromium at 2x DPR,
    screenshot the .page div to output_png.

    Use Playwright. Set viewport to 1080x850 (slightly larger than 1000x750
    to allow padding). Wait for networkidle (Google Fonts must load)."""
    # TODO
    raise NotImplementedError


# ============================================================ PPTX

def assemble_pptx(timeline_png: Path, project_pngs: list[Path],
                   output_path: Path):
    """Build PPTX with one slide per PNG, full-bleed images, 16:9 layout."""
    # TODO: use python-pptx
    raise NotImplementedError


# ============================================================ SNAPSHOTS

def append_snapshots(workbook_path: Path, projects: list[Project],
                     snapshot_date: datetime.date):
    """Append one row per active project to the Snapshots sheet.

    Schema documented in DESIGN.md "Snapshots schema" section.
    Open with openpyxl (not data_only), append rows, save.
    """
    # TODO
    raise NotImplementedError


# ============================================================ MAIN

def main():
    parser = argparse.ArgumentParser(description='Build leadership portfolio review deck.')
    parser.add_argument('workbook', type=Path, help='Path to portfolio.xlsx')
    parser.add_argument('--output', type=Path, default=None,
                        help='Output PPTX path (default: portfolio_review_<date>.pptx)')
    parser.add_argument('--today', type=str, default=None,
                        help='Override today\'s date (ISO format, for testing)')
    parser.add_argument('--no-snapshot', action='store_true',
                        help='Skip writing snapshot rows (for testing)')
    args = parser.parse_args()

    today = datetime.date.fromisoformat(args.today) if args.today else datetime.date.today()
    output = args.output or Path(f'portfolio_review_{today.isoformat()}.pptx')

    print(f'Reading {args.workbook}...')
    projects = read_workbook(args.workbook)
    active = [p for p in projects if p.active]
    print(f'  {len(active)} active projects ({len(projects) - len(active)} inactive)')

    skill_dir = Path(__file__).parent.parent
    timeline_template = skill_dir / 'templates' / 'timeline.html.j2'
    detail_template = skill_dir / 'templates' / 'project_detail.html.j2'

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)

        print('Rendering timeline...')
        timeline_html = render_timeline_html(active, today, timeline_template)
        timeline_png = tmp_path / 'timeline.png'
        screenshot_html(timeline_html, timeline_png)

        project_pngs = []
        for p in active:
            print(f'Rendering {p.name}...')
            html = render_project_detail_html(p, today, today, detail_template)
            png = tmp_path / f'project_{p.project_id}.png'
            screenshot_html(html, png)
            project_pngs.append(png)

        print(f'Assembling PPTX → {output}')
        assemble_pptx(timeline_png, project_pngs, output)

    if not args.no_snapshot:
        print('Appending snapshot rows...')
        append_snapshots(args.workbook, active, today)

    print(f'Done. {output}')


if __name__ == '__main__':
    main()
