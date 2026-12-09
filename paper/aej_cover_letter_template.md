<#-- Cover letter for the AEJ submission. Rendered by code/python/14_submission.py.
     s = paper/submission_info.json (author details), pn = panel_numbers.json, m = manuscript facts. --#>
{{ s.letter_date }}

The Editors\
*Asian Economic Journal*

{{ s.editor_salutation }},

**Submission of the manuscript "{{ m.title }}"**

I am pleased to submit the manuscript "{{ m.title }}" for consideration as a research article in the *Asian Economic Journal*. The paper asks who bears the cost when fuel prices rise in a developing Asian economy: households with low incomes, or households in general. Governments across the region answer oil shocks with fuel tax relief, fuel subsidies and cash transfers, and each of these responses assumes an answer to that question. The oil shock of 2026 has made it pressing again.

The leading cross-country evidence, Kpodar and Liu (2022, *Energy Economics*), finds that fuel price increases are progressive: they raise the cost of living of richer households more. Their price indices for income groups, however, give every group the same price change within a spending category and let only spending shares differ. The Philippines allows a direct test, because the Philippine Statistics Authority publishes, every month and for each of 17 regions, a consumer price index for the poorest 30% of households that uses their own basket, item by item. I use these indices for 2001–2026 and estimate the pass-through of retail fuel prices with panel local projections, with region fixed effects and Driscoll–Kraay standard errors. To the best of my knowledge, this is the first study to estimate fuel price pass-through with an official price index for low-income households.

The paper has three main findings. First, pass-through is fast and lasting: a 1% rise in retail fuel prices raises the price level by {{ pn.p_all_c12 }}% after a year, about half of it within the first month. Second, the effect is regressive, the opposite of the cross-country result: six months after a shock, the price level of low-income households has risen about {{ pn.gap_rel_pct }}% more than that of all households. Their budget shares predict the opposite sign, so the difference arises within spending categories, mainly food. Third, the response differs significantly across regions, but the differences do not follow regional poverty rates or food shares. The results hold with the world crude oil price as the shock and when any single region is left out; the paper also reports openly that the gap is concentrated in 2001–2012 and weakens when world food prices are controlled for.

I believe the paper suits the readership of the *Asian Economic Journal*. It speaks to a policy choice that most Asian governments face after every oil shock, it qualifies a widely cited international result with official data from an Asian economy, and its design can be applied wherever statistical offices publish price indices for income groups. Its implications are concrete: broad relief on gasoline and diesel taxes is poorly targeted, and fuel-related support to low-income households is better sized with their own price index, region by region.

The manuscript is original, has not been published, and is not under consideration by any other journal. I am its sole author, and I have no competing interests to declare. All data are public, and a replication package with the data, a source log, and Python and Stata 17 code reproduces every number, table and figure. The main text has about {{ m.words }} words ({{ m.total }} including the abstract, references, tables and figure captions), within the journal's limit; the abstract has about {{ m.abstract_words }} words and is followed by keywords and JEL codes. The manuscript file is anonymised for review, and my details are on the separate title page.

Thank you for considering this submission. I look forward to hearing from you.

Sincerely,

{{ s.author }}\
{{ s.affiliation }}\
{{ s.address }}\
{{ s.email or "[e-mail: to be completed by the author]" }}{% if s.orcid %}\
ORCID: {{ s.orcid }}{% endif %}
