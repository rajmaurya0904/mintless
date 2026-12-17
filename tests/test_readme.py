"""Test that README.md contains a Limitations section with at least 4 bullets."""

from pathlib import Path


def test_readme_has_limitations_section() -> None:
    readme = Path(__file__).resolve().parent.parent / "README.md"
    text = readme.read_text(encoding="utf-8")

    assert "## Limitations" in text, "README.md must have a '## Limitations' heading"

    # Extract the limitations section (from heading to next '## ' or EOF)
    start = text.index("## Limitations")
    rest = text[start + len("## Limitations") :]
    next_heading = rest.find("\n## ")
    section = rest[:next_heading] if next_heading != -1 else rest

    bullets = [
        line
        for line in section.splitlines()
        if line.strip().startswith("- ")
    ]
    assert len(bullets) >= 4, (
        f"Limitations section must have at least 4 bullet points, found {len(bullets)}"
    )