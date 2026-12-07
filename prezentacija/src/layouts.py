from pptx.util import Inches, Pt

from . import theme
from .helpers import add_footer, style_run


def add_header(slide, title: str) -> None:
    box = slide.shapes.add_textbox(Inches(0.8), Inches(0.5), Inches(11.7), Inches(0.8))
    tf = box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    run = p.add_run()
    style_run(run, 28, bold=True, color=theme.PRIMARY)
    run.text = title


def add_title_slide(prs, meta: dict) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[theme.BLANK_LAYOUT])

    tb = slide.shapes.add_textbox(Inches(0.9), Inches(1.2), Inches(11.5), Inches(5.2))
    tf = tb.text_frame
    tf.word_wrap = True

    lines = [
        (meta["institution"], 18, True, theme.SECONDARY, 0),
        (meta["title"], 40, True, theme.PRIMARY, 36),
        (meta["subtitle"], 22, False, theme.SECONDARY, 12),
        (f"Student: {meta['student']}", 18, False, theme.TEXT, 72),
        (f"Mentor: {meta['mentor']}", 18, False, theme.TEXT, 6),
        (meta["date"], 16, False, theme.MUTED, 18),
    ]

    for idx, (text, size, bold, color, space_before) in enumerate(lines):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        if space_before:
            p.space_before = Pt(space_before)
        run = p.add_run()
        style_run(run, size, bold=bold, color=color)
        run.text = text


def add_bullets_slide(prs, title: str, items: list, footer_prefix: str, page_num: int) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[theme.BLANK_LAYOUT])
    add_header(slide, title)

    body = slide.shapes.add_textbox(Inches(0.8), Inches(1.45), Inches(11.7), Inches(5.3))
    tf = body.text_frame
    tf.word_wrap = True

    for idx, item in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_before = Pt(0 if idx == 0 else 12)
        if isinstance(item, dict):
            r0 = p.add_run()
            style_run(r0, 20, bold=True, color=theme.TEXT)
            r0.text = f"• {item['lead']}: "
            r1 = p.add_run()
            style_run(r1, 20, bold=False, color=theme.TEXT)
            r1.text = item["text"]
        else:
            r0 = p.add_run()
            style_run(r0, 20, bold=False, color=theme.TEXT)
            r0.text = f"• {item}"

    add_footer(slide, footer_prefix, page_num)


def add_table_slide(
    prs, title: str, headers: list[str], rows: list[list[str]], footer_prefix: str, page_num: int
) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[theme.BLANK_LAYOUT])
    add_header(slide, title)

    shape = slide.shapes.add_table(
        len(rows) + 1, len(headers), Inches(0.8), Inches(1.5), Inches(11.7), Inches(4.9)
    )
    table = shape.table

    for col_idx, text in enumerate(headers):
        cell = table.cell(0, col_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = theme.PRIMARY
        run = cell.text_frame.paragraphs[0].add_run()
        style_run(run, 16, bold=True, color=theme.WHITE)
        run.text = text

    for row_idx, row in enumerate(rows, start=1):
        fill_color = theme.ROW_ALT if row_idx % 2 == 0 else theme.WHITE
        for col_idx, text in enumerate(row):
            cell = table.cell(row_idx, col_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = fill_color
            run = cell.text_frame.paragraphs[0].add_run()
            style_run(run, 15, bold=(col_idx == 0), color=theme.TEXT)
            run.text = text

    add_footer(slide, footer_prefix, page_num)
