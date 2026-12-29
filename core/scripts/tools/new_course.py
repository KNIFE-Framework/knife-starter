#!/usr/bin/env python3
"""Založí kurz z core/templates/content/courses/body. Volá ho new_item_instance.py.

Frontmatter z FM-Core (vrátane GUID) dostane len index.md. Lekcie sú obyčajné stránky,
takže ďalšiu lekciu stačí pridať ako súbor a zapísať do module.yml.
"""
from typing import Any, Dict

from base_fm import (_build_placeholder_mapping_from_fm, _replace_placeholders, _set_or_replace_fm_key,
                     _yaml_quote, build_fm_lines_for_file, load_text, render_fm_block)
from pathlib import Path


def generate(ctx: Dict[str, Any]) -> None:
    ident, name = ctx["explicit_id"], ctx["instance_name"]
    source = Path(ctx["config"]["template_root"])
    courses = ctx["content_dir"]
    target = courses / f"{ident}_{name}"
    if (target / "index.md").exists():
        if ctx.get("exists_mode") == "skip":
            print(f"Kurz už existuje: {target}")
            return
        raise SystemExit(f"Kurz už existuje: {target} (existujúci kurz sa neprepisuje)")
    if ctx.get("dry_run"):
        return

    title = f"{ident} – {ctx['cli_title']}"
    fm = build_fm_lines_for_file(ctx["fm_core_lines"], ctx["config"], name, Path("index.md"),
                                 explicit_id=ident, cli_title=title)
    _set_or_replace_fm_key(fm, "title", _yaml_quote(title))
    mapping = _build_placeholder_mapping_from_fm(fm)

    target.mkdir(parents=True, exist_ok=True)
    for path in sorted(source.iterdir()):
        lines = load_text(path).splitlines()
        _replace_placeholders(lines, mapping)
        head = render_fm_block(fm) if path.name == "index.md" else ""
        (target / path.name).write_text(head + "\n".join(lines) + "\n", encoding="utf-8")

    overview = courses / "index.md"
    if overview.is_file():
        with overview.open("a", encoding="utf-8") as page:
            page.write(f"- [{title}](./{target.name}/index.md)\n")
    print(f"Kurz založený: {target}")
