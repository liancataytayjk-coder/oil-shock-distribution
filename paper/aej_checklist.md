---
title: "Submission Checklist: Asian Economic Journal"
subtitle: "Who Pays for Oil Shocks? Evidence from Philippine Regional Price Indices"
---



# 1. Before you submit: items only the author can complete

1. Add your e-mail address (`email` in `paper/submission_info.json`).
2. Register an ORCID iD at orcid.org (free) and add it (`orcid`); most Wiley journals ask for one.
3. State the funding (`funding`), or write that the research received no specific grant.
4. Write the acknowledgements (`acknowledgements`): adviser, panel, data providers; or leave them out.
5. Confirm that you have no competing interests (`conflict_of_interest_confirmed`: true).
6. Confirm that the paper has not been published, posted or submitted elsewhere (the cover letter and declarations say so).
7. Add any statement the submission form asks for that is not in this package, in your own words.
8. Open the journal's author guidelines and the submission system in a browser and check Table 1 against them.
9. Make the replication repository public, or deposit the package in an archive such as Zenodo for a DOI, so that the data availability link works: <https://github.com/liancataytayjk-coder/oil-shock-distribution>. It shows your name, so it is given only on the title page.
10. Run the Stata do-files once (`do run_all.do`) to confirm that the replication package reproduces the results.
11. Ask your adviser to read the final manuscript, and settle the open question on measuring the gap in changes or levels.
12. Read `03_manuscript_blinded.pdf` once from start to finish. Check the date of the cover letter (December 2026).

After filling in `paper/submission_info.json`, rebuild the package so the title page, cover letter and declarations pick up your details: `cd code/python && ../../.venv/bin/python 14_submission.py`.

# 2. The journal's requirements and how the package meets them

The journal's author guidelines page (<https://onlinelibrary.wiley.com/page/journal/14678381/homepage/forauthors.html>) could not be opened automatically; the requirements below come from that page as summarised by a web search and from the journal's 2023–2024 issue notices. Open the page in a browser and in the submission system and confirm each one before uploading.

Table: Table 1. Requirements and the files that meet them

| Requirement | This package |
|------------------------------------|------------------------------------------------------|
| Abstract of about 100 words | 102 words |
| Keywords and JEL codes on the first page | Yes: E31, Q41, I32, D31 |
| At most 8,000 words, plus 20% for submissions | About 5,558 words in the whole file (4,564 of text) |
| Author–date references | Yes |
| Tables and figures on separate pages at the end | Yes, in `03_manuscript_blinded` |
| Anonymised manuscript, separate title page | Yes: `03_manuscript_blinded` has no author details (also none in the file properties); `02_title_page` has them |
| Figures as separate files | `04_figures/`: TIFF at 600 dpi (greyscale) and vector PDF |

One requirement may differ: the guidelines ask for footnotes at the end of the text. The manuscript has 4 short footnotes at the foot of the page; if the editorial office asks, they can be moved to the end before acceptance.

# 3. The files, in the order the system usually asks for them

Table: Table 2. Files to upload

| File | Upload as |
|------------------------------------|------------------------------------------------------|
| `01_cover_letter.docx` | Cover letter (or paste its text into the cover letter box) |
| `02_title_page.docx` | Title page (not for review) |
| `03_manuscript_blinded.docx` | Main document (anonymised) |
| `04_figures/Figure1.tif` … `Figure4.tif` | Figures 1–4, one file each |
| `05_declarations.docx` | Keep for the form fields below; upload only if asked |

Figure 1 is the trends of inflation; Figure 2 the pass-through; Figure 3 the gap; Figure 4 the regional responses. The tables are inside the main document.

# 4. Text for the form fields

**Title:** Who Pays for Oil Shocks? Evidence from Philippine Regional Price Indices

**Running head:** Who pays for oil shocks?

**Article type:** Research article (original article)

**Abstract:** We estimate how retail fuel prices pass through to the consumer prices of low-income households, the poorest 30% by income, and of all households in 17 Philippine regions, 2001–2026, using panel local projections. A 1% rise in fuel prices raises the price level by 0.102% after a year. The prices of low-income households rise about a quarter more, although their budget shares predict the opposite; the difference arises within spending categories, mainly food. The response varies across regions, but not with regional poverty or food shares. The results hold with world crude prices as the shock and without any single region.

**Keywords:** oil price shocks; inflation inequality; fuel prices; local projections; Philippines

**JEL classification:** E31, Q41, I32, D31

**Word count:** 4,564 (text); 5,558 (whole file); 4 tables; 4 figures.

**Conflict of interest, funding, data availability, ethics, author contribution:** copy from `05_declarations`.

# 5. Suggested reviewers

Many systems ask for two to four suggested reviewers. The candidates below are authors of studies the paper builds on; each has published on the question. Affiliations are those given in the cited studies and may have changed, so check each person's current affiliation and e-mail address on their institution's website before entering them, and leave out anyone with whom you have worked or studied. The editors may also invite them independently.

Table: Table 3. Candidate reviewers

| Name | Affiliation in the cited study | Expertise | Cited study |
|---------------------|----------------------------------|------------------------------|------------------------------|
| Kangni Kpodar | International Monetary Fund | Fuel price pass-through and its distributional effects | Kpodar and Liu (2022); Kpodar and Abdallah (2017) |
| Boya Liu | International Monetary Fund | Distributional effects of fuel prices on inflation | Kpodar and Liu (2022) |
| Xavier Jaravel | London School of Economics | Inflation inequality across income groups | Jaravel (2021) |
| Tomoki Fujii | Singapore Management University | Food prices and poverty in the Philippines | Fujii (2013) |
| Sangyup Choi | International Monetary Fund (2018) | Oil prices and inflation across countries | Choi et al. (2018) |

Kpodar and Liu wrote the study this paper qualifies. Suggesting them is common and signals confidence, but you may prefer to name only the others; that choice is yours. No reviewers need to be opposed.

# 6. After submission

Keep the submission number. If the paper is sent for revision, record every change in the decisions log and answer the referees point by point. If it is accepted, the journal will ask for the final files, the copyright or open access agreement, and possibly endnotes in place of footnotes.
