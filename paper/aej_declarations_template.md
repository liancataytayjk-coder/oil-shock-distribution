---
title: "Declarations"
subtitle: "{{ m.title }}"
---

<#-- Statements for the AEJ submission form. Rendered by code/python/14_submission.py. Paste each into the
     matching field of the submission system; keep this file for your records. --#>

**Conflict of interest.** The author declares no competing interests: no financial or personal relationship with any person or organisation could inappropriately influence this work.{% if not s.conflict_of_interest_confirmed %} [To be confirmed by the author.]{% endif %}

**Funding.** {{ s.funding or "[To be completed by the author. If the work received no specific funding: \"This research received no specific grant from any funding agency in the public, commercial or not-for-profit sectors.\"]" }}

**Data availability.** All data used in this study are publicly available. Consumer price indices for all households and for the bottom 30% of households by income per person, the CPI weights and poverty statistics are from the Philippine Statistics Authority (OpenSTAT). The Dubai crude oil price is from the World Bank Commodity Price Data (Pink Sheet); the peso–dollar exchange rate from the Bangko Sentral ng Pilipinas; the policy rate from the Bank for International Settlements; and the Food Price Index from the Food and Agriculture Organization. The replication package, with the raw data, a source log, the cleaned data, Python and Stata 17 code and a codebook, reproduces every number, table and figure: <{{ m.repo }}>.

**Ethics.** The study uses published aggregate statistics only. It involves no human participants, no personal data and no experiments, and did not require ethical approval.

**Author contribution.** {{ s.author }} is the sole author and carried out all parts of the work: conceptualisation, data curation, formal analysis, methodology, software, visualisation, and writing of the original draft and its revisions.

**Previous presentation and preprints.** The manuscript has not been published, posted as a preprint or presented elsewhere, and is not under consideration by any other journal. [To be confirmed by the author.]

**Acknowledgements.** {{ s.acknowledgements or "[To be completed by the author, or delete.]" }}

**ORCID.** {{ s.orcid or "[To be completed by the author: register free at orcid.org.]" }}
