"""Spec 007: strata is MIT; files adopters copy from it belong to them (wording from spec 010)."""

import pytest

from conftest import LEVELS, REPO, level_files

GRILL_LICENSE = ".claude/skills/grill/LICENSE-mattpocock-skills.md"

MIT = """\
MIT License

Copyright (c) 2026 Roberto Andradas Izquierdo

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""


def read(path: str) -> str:
    return (REPO / path).read_text()


def flat(text: str) -> str:
    return " ".join(text.lower().split())


# AC1
def test_license_is_standard_mit():
    assert read("LICENSE") == MIT


# AC2
def test_statement_gives_generated_files_to_user():
    text = flat(read("LICENSE-GENERATED.md"))
    assert "are yours" in text
    assert "need not keep strata's copyright or license notice" in text


# AC3
def test_statement_keeps_third_party_notice():
    text = flat(read("LICENSE-GENERATED.md"))
    assert "keeps its own license and notice" in text
    assert "grill" in text and "license-mattpocock-skills.md" in text


# AC4 (spec 010: no package; the license files stay in place)
def test_license_files_exist():
    for path in ("LICENSE", "LICENSE-GENERATED.md", GRILL_LICENSE):
        assert (REPO / path).is_file(), path


# AC6
def test_readme_has_license_section():
    readme = read("README.md")
    assert "\n## License\n" in readme
    section = flat(readme.split("\n## License\n", 1)[1].split("\n## ", 1)[0])
    for needle in ("mit", "license-generated.md", "yours", "grill"):
        assert needle in section, needle


# AC7: adopters copy no strata license, only the grill skill's own
@pytest.mark.parametrize("level", LEVELS)
def test_levels_copy_no_strata_license(level):
    files = level_files(level)
    names = [d for d in files if d.rsplit("/", 1)[-1].upper().startswith(("LICENSE", "NOTICE"))]
    assert names == [GRILL_LICENSE]
