import json
from pathlib import Path

from pptx import Presentation
from pptx.util import Inches, Pt

from . import theme


def project_root() -> Path:
    return Path(__file__).resolve().parent.parent


def load_content(path: Path | None = None) -> dict:
    target = path or (project_root() / "content" / "slides.json")
    with target.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def create_presentation() -> Presentation:
    prs = Presentation()
    prs.slide_width = theme.SLIDE_WIDTH
    prs.slide_height = theme.SLIDE_HEIGHT
    return prs


def style_run(run, size_pt: int, bold: bool = False, color=theme.TEXT) -> None:
    run.font.name = theme.FONT_NAME
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.color.rgb = color


def add_footer(slide, prefix: str, page_num: int) -> None:
    box = slide.shapes.add_textbox(Inches(0.8), Inches(6.9), Inches(11.7), Inches(0.35))
    p = box.text_frame.paragraphs[0]
    run = p.add_run()
    run.font.name = theme.FONT_NAME
    run.font.size = theme.SIZE_FOOTER
    run.font.color.rgb = theme.MUTED
    run.text = f"{prefix}  |  {page_num}"
