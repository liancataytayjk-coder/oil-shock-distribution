"""The core ("budget") package: working paper, deck and the final zip, all with the manuscript's scope (D16-D17).

    python 13_core_package.py        paper/working_paper_core.*, paper/deck_core.pptx (+ .pdf), and the compact
                                     capstone submission in submissions/ (SA3_Capstone_Paper, SA3_Presentation,
                                     SA3_Replication_Files.zip)
    python 13_core_package.py zip    also handoff/zip/Who_Pays_for_Oil_Shocks_core.zip (run last, after 12_stata_data.py)

Scope: (1) pass-through, all vs low-income households; (2) who pays more and by how much (gap; budget-share
calculation, descriptive); (3) geography; (4) robustness: world crude price, one region left out.
Numbers: output/tables/panel_numbers.json and paper_numbers.json; tables from 11_manuscript.py.
"""

import importlib.util
import json
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

import data_io  # noqa: E402
from config import TAB  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
PAPER, FIG = ROOT / "paper", ROOT / "output" / "figures"
STYLE = ROOT / "tools" / "lian_style"


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(file))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


M11 = load("manuscript", "11_manuscript.py")
P7 = M11.P7
f, md = P7.f, P7.md
TITLE = "Who Pays for Oil Shocks?"
SUBTITLE = "Fuel Price Pass-Through to the Prices of Low-Income Households across Philippine Regions"


# ---------------------------------------------------------------- figure: conceptual framework
def framework_figure():
    plt.rcParams.update({"font.family": "serif", "font.serif": ["Times New Roman", "DejaVu Serif"], "font.size": 11})
    fig, ax = plt.subplots(figsize=(9, 4.2))
    ax.set_xlim(0, 10), ax.set_ylim(0, 5), ax.axis("off")

    def box(x, y, w, h, text, grey=False, bold=False):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05", fc="0.88" if grey else "white",
                                    ec="black", lw=1.2))
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontweight="bold" if bold else "normal")

    def arrow(x0, y0, x1, y1, label=None, dy=0.15):
        ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=14, lw=1.1, color="black"))
        if label:
            ax.text((x0 + x1) / 2, (y0 + y1) / 2 + dy, label, ha="center", va="bottom", style="italic", fontsize=10)

    box(0.1, 1.9, 2.0, 1.2, "Retail fuel price\nshock\n$f_{r,t}$", grey=True)
    box(3.0, 3.3, 2.6, 1.1, "Direct channel\nfuel for own vehicles\n(budget share of fuel)")
    box(3.0, 0.6, 2.6, 1.3, "Indirect channel\nfares, food, utilities, meals\n(fuel cost share $\\phi_k$\n× budget share $w_k$)")
    box(6.5, 3.0, 1.6, 1.2, "Price level,\nall households\n$P^A$")
    box(6.5, 0.8, 1.6, 1.2, "Price level,\nlow-income\nhouseholds $P^L$")
    box(8.5, 1.8, 1.4, 1.4, "Inflation gap\n$\\Delta D = \\pi^A - \\pi^L$", bold=False)
    arrow(2.1, 2.7, 3.0, 3.8)
    arrow(2.1, 2.3, 3.0, 1.3)
    for y0 in (3.85, 1.25):
        arrow(5.6, y0, 6.5, 3.6)
        arrow(5.6, y0, 6.5, 1.4)
    arrow(8.1, 3.6, 8.5, 2.8)
    arrow(8.1, 1.4, 8.5, 2.2)
    ax.text(5.0, 0.05, "Region: the size of each channel can differ across the 17 regions (geography)",
            ha="center", va="bottom", fontsize=10, style="italic")
    fig.tight_layout()
    for ext in ("png", "pdf"):
        fig.savefig(FIG / f"figW1_framework.{ext}", dpi=300)
    plt.close(fig)


# ---------------------------------------------------------------- numbers for the working paper
def summary_stats():
    reg = pd.read_csv(ROOT / "data" / "clean" / "regional_panel.csv")
    reg["date"] = pd.to_datetime(reg["date"])
    s = reg[(reg.date >= "2001-01-01") & (reg.date <= "2026-08-01")]
    early, late = s[s.date.dt.year <= 2012], s[s.date.dt.year >= 2013]
    labels = [("d_fuel", "Fuel shock, $f_{r,t}$"), ("d_cpi_all", "Headline inflation, $\\pi^A_{r,t}$"),
              ("d_cpi_b30", "Low-income inflation, $\\pi^L_{r,t}$"), ("d_ratio", "Inflation gap, $\\Delta D_{r,t}$")]
    rows = [[lab, f(s[v].mean(), 3), f(s[v].std(), 3), f(s[v].min(), 2), f(s[v].max(), 2), f(early[v].mean(), 3),
             f(late[v].mean(), 3)] for v, lab in labels]
    table = md(["Variable", "Mean", "Std. dev.", "Min.", "Max.", "Mean 2001–2012", "Mean 2013–2026"], rows,
               [3.6, 1.2, 1.3, 1.1, 1.1, 1.7, 1.7])
    w = {"summary": table, "n_obs": f"{len(s):,}", "sd_fuel": f(s.d_fuel.std(), 2), "sd_all": f(s.d_cpi_all.std(), 2),
         "mean_all": f(s.d_cpi_all.mean(), 3), "mean_b30": f(s.d_cpi_b30.mean(), 3), "mean_gap": f(s.d_ratio.mean(), 3)}
    return w


PROGRAMME = "Master of Arts in Economics (Applied Economics)"


def working_paper(n, pn, x, t, w, out="working_paper_core", subtitle="Working Paper", affiliation=None):
    ctx = dict(M11.META, pn=pn, x=x, w=w, subtitle=subtitle)
    if affiliation:
        ctx["affiliation"] = affiliation
    P7.render("working_paper_core_template.md", out, n, t, ctx, csl=PAPER / "asian-economic-journal.csl")


# ---------------------------------------------------------------- the deck
def deck(n, pn, out="deck_core", byline="**Lian Cataytay**",
         date="Graduate School of Applied Economics, University of Southeastern Philippines | November 2026"):
    sys.path.insert(0, str(STYLE / "scripts"))
    from lian_deck import Deck
    est = pd.read_csv(TAB / "panel_estimates.csv")
    g = lambda spec, y, h: est[(est.spec == spec) & (est.outcome == y) & (est.h == h)].iloc[0]  # noqa: E731
    c = lambda r, d=3: f"{f(r.beta, d)}{P7.stars(r.beta, r.se)} ({f(r.se, d)})"  # noqa: E731

    d = Deck(short_title="Who pays for oil shocks? | Lian Cataytay")
    s = d.title_slide(TITLE, [SUBTITLE], byline=byline, date=date)

    s = d.slide("Why this question matters", "Every response to an oil shock assumes an answer to: who pays more?")
    left, right = d.columns(2)
    d.text(s, left, [f"April 2026: retail fuel prices **{n['yoy_fuel_apr']}%** above a year earlier",
                     f"Inflation: **{n['yoy_b30_apr']}%** for low-income households vs **{n['yoy_all_apr']}%** for all",
                     "Fuel reaches households at the pump, in fares, and in food that is grown, milled and trucked"],
           heading="The shock")
    d.text(s, right, ["Fuel tax relief, fuel subsidies and cash transfers",
                      "If the rich pay more: broad fuel tax relief helps them most",
                      "If the poor pay more: relief should target them, and the goods they buy"],
           heading="The policy choice")
    d.notes(s, "The 2026 shock made the question pressing. Each policy instrument assumes who bears the cost.")

    s = d.slide("What we know, and the gap", "Cross-country evidence says progressive, but it only sees spending shares.")
    body, bottom = d.split(d.body(), 1.1)
    left, right = d.columns(2, body)
    d.text(s, left, ["Kpodar and Liu (2022): 122 countries, local projections",
                     "Fuel shocks raise prices; effect **progressive** (the rich pay more)",
                     "But every income group gets the **same price change** within a category"],
           heading="Cross-country evidence")
    d.text(s, right, ["The PSA publishes a CPI for the **bottom 30%** by income, for every region, monthly",
                      "It uses their own basket, item by item",
                      "So we can test directly, and region by region"],
           heading="The Philippine opportunity")
    d.callout(s, bottom, "Gap:", "No study has estimated fuel pass-through with an official low-income price index.")

    s = d.slide("Research questions", "Three questions, one method, one dataset.")
    d.text(s, d.body(), ["**Pass-through.** How much, and how fast, do retail fuel prices raise the price level of "
                         "all households and of low-income households?",
                         "**Who pays more, and by how much?** Does the low-income price level rise more? Can spending "
                         "shares explain the difference?",
                         "**Geography.** Do the 17 regions respond differently? Do differences follow poverty or food "
                         "spending?"], numbered=True, size=22)

    s = d.slide("Data", f"17 regions, monthly, January 2001 to August 2026: {pn['obs_h0']} region-months.")
    rows = [["Variable", "Measure", "Source"],
            ["Fuel shock", "CPI 07.2.2, fuels for personal transport (pump prices)", "PSA"],
            ["All households", "Headline CPI, 2018 = 100", "PSA"],
            ["Low-income households", "CPI of the bottom 30% by income per person", "PSA"],
            ["Inflation gap", "Headline inflation − low-income inflation", "Computed"],
            ["Robustness shock", "Dubai crude oil price in pesos", "World Bank, BSP"],
            ["Budget shares", "2018 CPI weights, 13 categories, both groups", "PSA"]]
    body, bottom = d.split(d.body(), 0.9)
    d.table(s, body, rows, col_widths=[2.2, 4.8, 1.6])
    d.text(s, bottom, ["All variables: 100 × monthly change in ln (≈ % change). Gap < 0: low-income prices rose more."],
           bullets=False, size=16)

    s = d.slide("Method: panel local projections", "Kpodar and Liu (2022), estimated on the regional panel.")
    body, bottom = d.split(d.body(), 1.3)
    d.text(s, body, ["For each horizon *h* = 0, …, 12, one regression:",
                     (1, "cumulative inflation from *t* to *t+h* = region effect + **B_{h}** × fuel shock_{t} "
                         "+ 12 lags of inflation and fuel + fuel shocks between *t* and *t+h* + trend"),
                     "**B_{h}**: % change in the price level *h* months after a 1% rise in fuel prices",
                     "Region fixed effects; Driscoll–Kraay standard errors (correlation over time and across regions)",
                     "Same regression for each group and for the gap"], size=18)
    d.callout(s, bottom, "Read it:", "B_{12} = 0.10 means a 10% rise in pump prices leaves prices 1% higher a year later.")

    s = d.slide("The two groups' inflation, 2001–2026",
                f"Low-income inflation was higher in {n['d_years_b30_higher']} of {n['d_years_total']} years; most in 2008.")
    d.image(s, d.body(), FIG / "fig03_trends.png")

    s = d.slide("1. Pass-through is fast and lasting",
                f"A 10% rise in pump prices leaves prices about {pn['p_all_c12_10pct']}% higher a year later.")
    left, right = d.columns(2, widths=[1.35, 1])
    d.image(s, left, FIG / "figP1_passthrough.png")
    rows = [["Months", "All", "Low-income"]] + [[str(h), c(g("baseline", "d_cpi_all", h)), c(g("baseline", "d_cpi_b30", h))]
                                                for h in (0, 3, 6, 12)]
    tb, tx = d.rows(2, right, heights=[1.2, 1])
    d.table(s, tb, rows, col_widths=[1, 1.8, 1.8], size=13)
    d.text(s, tx, ["About half of the one-year effect arrives in the first month",
                   "Low-income response pulls ahead from month 3"], size=16)

    s = d.slide("2. Low-income households pay more",
                f"After six months their price level rises {pn['gap_c6'].replace('−', '')} pp more: about {pn['gap_rel_pct']}% more.")
    left, right = d.columns(2, widths=[1.35, 1])
    d.image(s, left, FIG / "figP2_gap.png")
    d.text(s, right, [f"Gap: **{pn['gap_c6']}** ({pn['gap_c6_se']}) at 6 months; {pn['gap_c12']} ({pn['gap_c12_se']}) at 12",
                      f"Significant from month {pn['gap_sig_from']} to {pn['gap_sig_to']}",
                      f"10% pump price rise: all households +{pn['all6_10pct']}%, low-income about {pn['gap6_10pct']} pp more",
                      "**Opposite of the cross-country result**"], size=17)

    dec = pd.read_csv(TAB / "rq2_weights_decomposition.csv", dtype={"coicop": str}).set_index("coicop")
    s = d.slide("2. By how much, and why: budget shares point the other way",
                "The gap comes from price rises within categories, mainly food.")
    body, bottom = d.split(d.body(), 1.1)
    rows = [["Category", "Share, all (%)", "Share, low-income (%)", "Contribution"]]
    for k, lab in [("01", "Food"), ("04", "Housing and utilities"), ("07", "Transport")]:
        rows.append([lab, f(dec.loc[k, "w_all"], 1), f(dec.loc[k, "w_b30"], 1), f(dec.loc[k, "contrib_gap"], 4, sign=True)])
    rows += [["Gap from budget shares alone", "", "", f"**{n['gap_weights_only']}** (progressive)"],
             ["Estimated gap, 12 months", "", "", f"**{pn['gap_c12']}** (regressive)"],
             ["Within-category part", "", "", f"**{n['within12_pan']}**"]]
    d.table(s, body, rows, col_widths=[3.2, 1.6, 2, 2.6], size=14)
    d.callout(s, bottom, "Read it:", "On shares alone the rich should lose more; the official low-income index says the opposite.")

    s = d.slide("3. Geography matters, but not along poverty lines",
                f"Regions differ significantly (gap: W = {pn['geo_gap_c6_wald']}, p = {pn['geo_gap_c6_p']}); poverty does not explain it.")
    body, bottom = d.split(d.body(), 0.8)
    d.image(s, body, FIG / "figP5_regions.png")
    d.text(s, bottom, [f"Gap from {pn['geo_gap_c6_min']} ({pn['geo_gap_c6_min_name']}) to {pn['geo_gap_c6_max']} "
                       f"({pn['geo_gap_c6_max_name']}); correlation with poverty {pn['geo_gap_c6_corr_pov']}, "
                       f"food share {pn['geo_gap_c6_corr_food']}"], bullets=False, size=15)

    s = d.slide("4. Robustness", "The gap stays negative with world crude prices and without any single region.")
    body, bottom = d.split(d.body(), 1.4)
    rows = [["Specification", "All, 12 m", "Low-income, 12 m", "Gap, 6 m"],
            ["Baseline: retail fuel price", c(g("baseline", "d_cpi_all", 12)), c(g("baseline", "d_cpi_b30", 12)),
             c(g("baseline", "d_ratio", 6), 4)],
            ["World crude price in pesos", c(g("crude in pesos", "d_cpi_all", 12)), c(g("crude in pesos", "d_cpi_b30", 12)),
             c(g("crude in pesos", "d_ratio", 6), 4)],
            ["One region left out (range)", "", "", f"{pn['loo_min']} to {pn['loo_max']}"]]
    d.table(s, body, rows, col_widths=[3.4, 2, 2.2, 2.2], size=14)
    d.text(s, bottom, [f"Limits: the gap is concentrated in 2001–2012 ({pn['rob_p1_c6']} vs {pn['rob_p2_c6']} after 2013) and "
                       f"falls to {pn['rob_food_c6']} when world food prices are controlled: food channel or common "
                       "commodity cycle, which the data cannot separate"], bullets=False, size=15)

    s = d.takeaway("Fuel price shocks are regressive in the Philippines",
                   [f"Pass-through: 10% pump price rise → prices about {pn['p_all_c12_10pct']}% higher after a year",
                    f"Low-income households pay about {pn['gap_rel_pct']}% more, through food, not through fuel itself",
                    "Regions differ, but regional poverty is not the guide"], kicker="Conclusion")

    s = d.slide("Policy implications", "Aim relief at the channels that reach low-income households.")
    d.text(s, d.body(), [f"**Fuel tax relief is poorly targeted:** motor fuel is {n['w_fuel_b30']}% of the low-income "
                         f"budget vs {n['w_fuel_all']}% for all households",
                         "**Food and fares** are the channels: food supply and fare measures reach them more directly",
                         "**Cash transfers:** size fuel top-ups with the low-income price index, region by region, "
                         "not with headline inflation or regional poverty rates",
                         "**Next step:** finer income groups and an external measure of oil supply shocks"], size=19)

    d.closing()
    path = PAPER / f"{out}.pptx"
    d.save(path)
    if shutil.which("soffice"):
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(PAPER), str(path)], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f"wrote paper/{out}.pdf")


# ---------------------------------------------------------------- coursework (capstone) submission
def coursework(n, pn, x, t, w):
    """The compact capstone submission: submissions/SA3_Capstone_Paper.*, SA3_Presentation.*, replication files."""
    working_paper(n, pn, x, t, w, out="capstone_paper", subtitle="Capstone Paper",
                  affiliation=f"{PROGRAMME}, Graduate School of Applied Economics, University of Southeastern "
                              "Philippines, Davao City")
    deck(n, pn, out="capstone_presentation", byline=f"**Lian Cataytay** | {PROGRAMME}",
         date="Capstone Paper | Graduate School of Applied Economics, University of Southeastern Philippines | "
              "November 2026")
    sub = ROOT / "submissions"
    sub.mkdir(exist_ok=True)
    for src, dst in [("capstone_paper", "SA3_Capstone_Paper"), ("capstone_presentation", "SA3_Presentation")]:
        for ext in ("docx", "pdf", "pptx"):
            if (PAPER / f"{src}.{ext}").exists():
                shutil.copyfile(PAPER / f"{src}.{ext}", sub / f"{dst}.{ext}")
    teach = ROOT / "code" / "stata" / "teaching"
    with zipfile.ZipFile(sub / "SA3_Replication_Files.zip", "w", zipfile.ZIP_DEFLATED) as z:
        top = "SA3_Replication_Files"
        for p in sorted((teach / "data").iterdir()):
            z.write(p, f"{top}/4_data/{p.name}")
        for p in sorted(teach.glob("*.do")) + sorted(teach.glob("expected_*.csv")):
            if "2026" not in p.name:
                z.write(p, f"{top}/5_stata/{p.name}")
        z.writestr(f"{top}/5_stata/run_all.do", RUN_ALL_DO)
        z.write(ROOT / "study_kit" / "stata_tutorial.pdf", f"{top}/5_stata/stata_tutorial.pdf")
        z.writestr(f"{top}/README.txt", COURSEWORK_README)
    print("wrote submissions/: SA3_Capstone_Paper (.docx, .pdf), SA3_Presentation (.pptx, .pdf), SA3_Replication_Files.zip")


# ---------------------------------------------------------------- the final zip
GUIDE = """# Who Pays for Oil Shocks? Core package

Lian Cataytay, Graduate School of Applied Economics, University of Southeastern Philippines. November 2026.

This folder holds the core version of the study: one dataset (the 17-region monthly panel, 2001-2026), one method
(panel local projections), and four results.

## The core findings

1. **Pass-through.** A 1% rise in retail fuel prices raises the price level of all households by {p_all_c0}% within the
   month and by {p_all_c12}% after a year (low-income households: {p_b30_c12}%). A 10% rise in pump prices leaves
   prices about {p_all_c12_10pct}% higher a year later.
2. **Who pays more, and by how much.** Low-income households (the poorest 30% by income per person) pay more: after
   six months their price level has risen {gap_c6_abs} percentage points more (s.e. {gap_c6_se}), about {gap_rel_pct}% more.
   Budget shares alone predict the opposite ({gap_weights_only}), so the gap comes from within categories, mainly food.
3. **Geography.** Regions respond differently (gap: W = {geo_gap_c6_wald}, p = {geo_gap_c6_p}), from {geo_gap_c6_min}
   to {geo_gap_c6_max}, but not along regional poverty or food shares.
4. **Robustness.** With the world crude price in pesos the six-month gap is {rob_crude_c6} ({rob_crude_c6_se});
   leaving out one region at a time it stays between {loo_min} and {loo_max}.

## What is inside

| Folder | Files | What it is |
|---|---|---|
| `1_journal_article/` | `manuscript.pdf/.docx` | The paper for the *Asian Economic Journal* (reading version) |
| | `manuscript_submission.pdf/.docx`, `manuscript_title_page.pdf/.docx` | Blinded submission file and separate title page |
| `2_working_paper/` | `working_paper.pdf/.docx` | The same study in chapter form (Chapters 1-5, Appendix A on Stata) |
| `3_deck/` | `deck.pptx`, `deck.pdf` | 15 slides for the defense |
| `4_data/` | `regional_panel.csv`, `national_monthly.csv`, `weights_2018.csv`, `region_info.csv`, `rq2_weights_decomposition.csv` | The data Stata reads |
| | `stata_data.xlsx` | The same tables in Excel, with a dictionary of every variable |
| `5_stata/` | `00_setup.do` ... `09_figures.do`, `run_all.do` | The analysis in Stata 17, step by step |
| | `expected_*.csv`, `stata_tutorial.pdf` | Python's results for the check in step 8; the tutorial |
| `6_figures/` | `figure1` ... `figure5` (PNG) | The figures of the papers |

## How to run the Stata analysis

1. Open Stata 17.
2. `cd` to the `5_stata` folder of this package, for example
   `cd "C:/Users/yourname/Documents/Who_Pays_for_Oil_Shocks_core/5_stata"`.
3. `do run_all.do` (or run `00_setup.do`, `01_data.do`, ... one at a time to follow the tutorial).

The do-files find the data in `../4_data` automatically. Results go to `5_stata/output/`. The first run needs internet
to install `xtscc`. Steps 6 and 7 take a few minutes each. Step 8 compares every estimate with Python's.

Do not re-save the CSV files in Excel (it changes dates and drops leading zeros); look at the data in `stata_data.xlsx`.
"""

RUN_ALL_DO = """* Run the whole teaching sequence in one go: start Stata in this folder, then  do run_all.do
* (or run each step on its own, in this order, to follow the tutorial)
do 00_setup.do
do 01_data.do
do 02_one_horizon.do
do 03_pass_through.do
do 04_gap.do
do 05_why.do
do 06_geography.do
do 07_robustness.do
do 08_check.do
do 09_figures.do
"""


COURSEWORK_README = """Replication files for the capstone paper "Who Pays for Oil Shocks?" (Lian Cataytay, November 2026).

4_data/   the data: regional_panel.csv (17 regions x 392 months), national_monthly.csv, weights_2018.csv,
          region_info.csv; stata_data.xlsx holds the same tables with a dictionary of every variable.
5_stata/  the analysis in Stata 17. Start Stata in this folder and type:  do run_all.do
          Every table and figure of the paper is rebuilt; step 8 compares each estimate with the Python
          results (expected_*.csv). Results go to 5_stata/output/. stata_tutorial.pdf explains each step.
"""


def package(pn, n):
    top = "Who_Pays_for_Oil_Shocks_core"
    out_dir = ROOT / "handoff" / "zip"
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / f"{top}.zip"
    teach = ROOT / "code" / "stata" / "teaching"
    files = {}
    for stem in ["manuscript", "manuscript_submission", "manuscript_title_page"]:
        for ext in ("pdf", "docx"):
            files[f"1_journal_article/{stem}.{ext}"] = PAPER / f"{stem}.{ext}"
    for ext in ("pdf", "docx"):
        files[f"2_working_paper/working_paper.{ext}"] = PAPER / f"working_paper_core.{ext}"
    files["3_deck/deck.pptx"] = PAPER / "deck_core.pptx"
    files["3_deck/deck.pdf"] = PAPER / "deck_core.pdf"
    for p in sorted((teach / "data").iterdir()):
        files[f"4_data/{p.name}"] = p
    core = [p for p in sorted(teach.glob("*.do")) + sorted(teach.glob("expected_*.csv")) if "2026" not in p.name]
    for p in core + [teach / "README.md"]:
        files[f"5_stata/{p.name}"] = p
    files["5_stata/stata_tutorial.pdf"] = ROOT / "study_kit" / "stata_tutorial.pdf"
    for i, stem in enumerate(["figW1_framework", "fig03_trends", "figP1_passthrough", "figP2_gap", "figP5_regions"], 1):
        files[f"6_figures/figure{i}_{stem.split('_', 1)[1]}.png"] = FIG / f"{stem}.png"
    missing = [str(v) for v in files.values() if not v.exists()]
    assert not missing, f"missing: {missing}"
    keys = ["p_all_c0", "p_all_c12", "p_b30_c12", "p_all_c12_10pct", "gap_c6_se", "gap_rel_pct", "geo_gap_c6_wald",
            "geo_gap_c6_p", "geo_gap_c6_min", "geo_gap_c6_max", "rob_crude_c6", "rob_crude_c6_se", "loo_min", "loo_max"]
    guide = GUIDE.format(**{k: pn[k] for k in keys}, gap_c6_abs=pn["gap_c6"].replace("−", ""),
                         gap_weights_only=n["gap_weights_only"])
    (out_dir / "README.md").write_text(guide)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(f"{top}/README.md", guide)
        z.writestr(f"{top}/5_stata/run_all.do", RUN_ALL_DO)
        for arc, src in files.items():
            z.write(src, f"{top}/{arc}")
    print(f"wrote {out.relative_to(ROOT)} ({len(files) + 2} files, {out.stat().st_size / 1e6:.1f} MB)")


def main():
    pn = json.loads((TAB / "panel_numbers.json").read_text())
    n = json.loads((TAB / "paper_numbers.json").read_text())
    if "zip" in sys.argv[1:]:
        package(pn, n)
        return
    x = M11.extra_numbers(pn, n)
    t = M11.tables(pn)
    framework_figure()
    w = summary_stats()
    working_paper(n, pn, x, t, w)
    deck(n, pn)
    coursework(n, pn, x, t, w)


if __name__ == "__main__":
    main()
