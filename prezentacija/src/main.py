from .helpers import create_presentation, load_content, project_root
from .layouts import add_bullets_slide, add_table_slide, add_title_slide


def main() -> None:
    data = load_content()
    prs = create_presentation()
    add_title_slide(prs, data["meta"])

    footer_prefix = data["footer_prefix"]
    for page_num, spec in enumerate(data["slides"], start=2):
        slide_type = spec["type"]
        if slide_type == "bullets":
            add_bullets_slide(prs, spec["title"], spec["items"], footer_prefix, page_num)
        elif slide_type == "table":
            add_table_slide(
                prs, spec["title"], spec["headers"], spec["rows"], footer_prefix, page_num
            )
        else:
            raise ValueError(f"Unsupported slide type: {slide_type}")

    out_path = project_root() / data["output"]
    prs.save(out_path)


if __name__ == "__main__":
    main()
