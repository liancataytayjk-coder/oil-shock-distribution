---
title: "{{ m.title }}"
---

<#-- Title page for the AEJ submission (not anonymised). Rendered by code/python/14_submission.py. --#>

**Running head:** {{ m.running_head }}

**Author:** {{ s.author }}, {{ s.affiliation }}, {{ s.address }}.{% if s.orcid %} ORCID: {{ s.orcid }}.{% endif %}

**Corresponding author:** {{ s.author }}, {{ s.affiliation }}, {{ s.address }}. E-mail: {{ s.email or "[to be completed by the author]" }}.{% if s.phone %} Telephone: {{ s.phone }}.{% endif %}

**Word count:** about {{ m.words }} words of text; about {{ m.total }} words in the whole submission file, including the abstract, references, tables and figure captions. Abstract: about {{ m.abstract_words }} words. There is no supplementary appendix.

**Keywords:** {{ m.keywords }}

**JEL classification:** {{ m.jel }}

**Acknowledgements:** {{ s.acknowledgements or "[To be completed by the author.]" }}

**Funding:** {{ s.funding or "[To be completed by the author.]" }}

**Conflict of interest:** The author declares no competing interests.{% if not s.conflict_of_interest_confirmed %} [To be confirmed by the author.]{% endif %}

**Data availability:** All data are public and come from the Philippine Statistics Authority, the World Bank, the Bangko Sentral ng Pilipinas, the Bank for International Settlements and the Food and Agriculture Organization. The replication package (raw data with a source log, cleaned data, Python and Stata 17 code, codebook) reproduces every number, table and figure: <{{ m.repo }}>.
