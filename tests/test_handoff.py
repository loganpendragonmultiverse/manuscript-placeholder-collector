from pathlib import Path

from manuscript_placeholders.handoff import compare


def test_marker_delta(tmp_path: Path) -> None:
    a, b = tmp_path / "a.md", tmp_path / "b.md"
    a.write_text("# One\n[NAME THIS TAVERN]\n", encoding="utf-8")
    b.write_text("# One\nThe inn.\n", encoding="utf-8")
    assert compare(a, b) == [
        {
            "section": "One",
            "category": "Missing names",
            "before": 1,
            "after": 0,
            "delta": -1,
        }
    ]
