"""The submission package for the Asian Economic Journal: paper/aej_submission/ (+ paper/aej_submission.zip).

    01_cover_letter        .docx/.pdf   paper/aej_cover_letter_template.md
    02_title_page          .docx/.pdf   paper/aej_title_page_template.md (author details, not anonymised)
    03_manuscript_blinded  .docx/.pdf   copy of paper/manuscript_submission.* (11_manuscript.py)
    04_figures/Figure1-4   .tiff (600 dpi, greyscale) and .pdf (vector)
    05_declarations        .docx/.pdf   paper/aej_declarations_template.md
    00_checklist           .docx/.pdf   paper/aej_checklist_template.md (to-do list, form text, suggested reviewers)

Author details come from paper/submission_info.json (edit it, then rerun). Run after 11_manuscript.py.
"""

import importlib.util
import json
import re
import shutil
import subprocess
import zipfile
from pathlib import Path

from docx import Document
from docx.shared import Pt

from config import TAB

ROOT = Path(__file__).resolve().parents[2]
PAPER, FIG = ROOT / "paper", ROOT / "output" / "figures"
OUT = PAPER / "aej_submission"
REPO = "https://github.com/liancataytayjk-coder/oil-shock-distribution"
# manuscript figure k -> source figure (order of appearance in paper/manuscript_template.md)
FIGURES = ["fig03_trends", "figP1_passthrough", "figP2_gap", "figP5_regions"]

spec = importlib.util.spec_from_file_location("papers", Path(__file__).with_name("07_papers.py"))
P7 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(P7)


def manuscript_facts():
    sub = (PAPER / "manuscript_submission.md").read_text()
    head = sub.split("\n---\n", 1)[0]
    title = re.search(r'^title: "(.*)"', head, re.M).group(1)
    abstract_block = head.split("abstract: |", 1)[1]
    abstract = abstract_block.split("**Keywords:**")[0].strip()
    keywords = re.search(r"\*\*Keywords:\*\* (.*)", abstract_block).group(1).strip()
    jel = re.search(r"\*\*JEL classification:\*\* (.*)", abstract_block).group(1).strip()
    words = P7.word_count((PAPER / "manuscript.md").read_text().split("# References", 1)[0])
    doc = Document(PAPER / "manuscript_submission.docx")
    total = sum(len(p.text.split()) for p in doc.paragraphs) + sum(
        len(c.text.split()) for tb in doc.tables for row in tb.rows for c in row.cells)
    for name in ("Cataytay", "Southeastern", "github"):        # the blinded file must not identify the author
        assert name.lower() not in sub.lower(), f"blinded manuscript mentions {name}"
    props = doc.core_properties
    assert not props.author and not props.last_modified_by, "blinded .docx has an author in its properties"
    return dict(title=title, running_head="Who pays for oil shocks?", abstract=abstract, keywords=keywords, jel=jel,
                abstract_words=P7.word_count(abstract), words=f"{words:,}", total=f"{total:,}", repo=REPO,
                n_footnotes=len(re.findall(r"^\[\^", sub, re.M)), n_tables=len(re.findall(r"^Table: Table", sub, re.M)),
                n_figures=len(re.findall(r"^!\[Figure", sub, re.M)))


def todo_list(s):
    t = []
    if not s["email"]:
        t.append("Add your e-mail address (`email` in `paper/submission_info.json`).")
    if not s["orcid"]:
        t.append("Register an ORCID iD at orcid.org (free) and add it (`orcid`); most Wiley journals ask for one.")
    if not s["funding"]:
        t.append("State the funding (`funding`), or write that the research received no specific grant.")
    if not s["acknowledgements"]:
        t.append("Write the acknowledgements (`acknowledgements`): adviser, panel, data providers; or leave them out.")
    if not s["conflict_of_interest_confirmed"]:
        t.append("Confirm that you have no competing interests (`conflict_of_interest_confirmed`: true).")
    t += [
        "Confirm that the paper has not been published, posted or submitted elsewhere (the cover letter and "
        "declarations say so).",
        "Add any statement the submission form asks for that is not in this package, in your own words.",
        "Open the journal's author guidelines and the submission system in a browser and check Table 1 against them.",
        f"Make the replication repository public, or deposit the package in an archive such as Zenodo for a DOI, so "
        f"that the data availability link works: <{REPO}>. It shows your name, so it is given only on the title page.",
        "Run the Stata do-files once (`do run_all.do`) to confirm that the replication package reproduces the results.",
        "Ask your adviser to read the final manuscript, and settle the open question on measuring the gap in "
        "changes or levels.",
        f"Read `03_manuscript_blinded.pdf` once from start to finish. Check the date of the cover letter "
        f"({s['letter_date']}).",
    ]
    return t


def block_style(name):
    """Letter and form layout: no first-line indent, a space between paragraphs; then render the PDF again."""
    path = PAPER / f"{name}.docx"
    doc = Document(path)
    for p in doc.paragraphs:
        if p.style is not None and p.style.name.startswith(("Heading", "Title", "Subtitle")):
            continue
        p.paragraph_format.first_line_indent = Pt(0)
        if p.text.strip():
            p.paragraph_format.space_after = Pt(8)
    doc.save(path)
    if shutil.which("soffice"):
        subprocess.run([P7.sys.executable, str(ROOT / "tools" / "lian_style" / "scripts" / "render.py"), str(path),
                        "--outdir", str(PAPER)], check=True, stdout=subprocess.DEVNULL)


def figures():
    d = OUT / "04_figures"
    d.mkdir(parents=True, exist_ok=True)
    for k, stem in enumerate(FIGURES, 1):
        src = FIG / f"{stem}.pdf"
        shutil.copyfile(src, d / f"Figure{k}.pdf")
        subprocess.run(["pdftoppm", "-r", "600", "-gray", "-tiff", "-tiffcompression", "lzw", "-singlefile", str(src),
                        str(d / f"Figure{k}")], check=True)


def main():
    s = json.loads((PAPER / "submission_info.json").read_text())
    pn = json.loads((TAB / "panel_numbers.json").read_text())
    n = json.loads((TAB / "paper_numbers.json").read_text())
    m = manuscript_facts()
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    ctx = dict(s=s, m=m, pn=pn, todo=todo_list(s))
    jobs = [("aej_cover_letter_template.md", "aej_cover_letter", "01_cover_letter", "single"),
            ("aej_title_page_template.md", "aej_title_page", "02_title_page", "double"),
            ("aej_declarations_template.md", "aej_declarations", "05_declarations", "onehalf"),
            ("aej_checklist_template.md", "aej_checklist", "00_checklist", "onehalf")]
    for template, name, target, spacing in jobs:
        P7.render(template, name, n, {}, ctx, spacing=spacing)
        block_style(name)
        for ext in ("docx", "pdf"):
            if (PAPER / f"{name}.{ext}").exists():
                shutil.copyfile(PAPER / f"{name}.{ext}", OUT / f"{target}.{ext}")
    for ext in ("docx", "pdf"):
        shutil.copyfile(PAPER / f"manuscript_submission.{ext}", OUT / f"03_manuscript_blinded.{ext}")
    figures()
    z = PAPER / "aej_submission.zip"
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for p in sorted(OUT.rglob("*")):
            if p.is_file():
                zf.write(p, f"aej_submission/{p.relative_to(OUT)}")
    print(f"wrote paper/aej_submission/ and paper/aej_submission.zip ({z.stat().st_size / 1e6:.1f} MB); "
          f"abstract {m['abstract_words']} words, text {m['words']}, file {m['total']}")


if __name__ == "__main__":
    main()
