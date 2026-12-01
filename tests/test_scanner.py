from pathlib import Path
from reduced_motion_audit.scanner import scan_css


def test_flags_only_motion_outside_reduce_block(tmp_path: Path):
    css = tmp_path / "site.css"
    css.write_text(".card { transition: all 1s; }\n@media (prefers-reduced-motion: reduce) {\n.card { transition: none; }\n}\n", encoding="utf-8")
    result = scan_css(css)
    assert len(result) == 1
    assert result[0]["property"] == "transition"
