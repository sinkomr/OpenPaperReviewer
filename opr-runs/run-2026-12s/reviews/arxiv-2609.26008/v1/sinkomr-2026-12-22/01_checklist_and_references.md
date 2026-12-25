# 01 Checklist and reference triage

## Part A: Checklist

Techniques: XRD, Raman, SEM/EDS, CV with scan-rate (b-value) analysis, EIS with equivalent-circuit fitting. Ad hoc items are written for XRD, Raman, EDS, b-value and EIS.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis (Raman fits, EIS fits, peak currents) described well enough to repeat? | C-AVAILABILITY | §2, §3 |
| P-3 | Do lattice parameters, FWHM, b and circuit parameters carry uncertainties? | C-UNCERTAINTY | Tables 1, 2, 4–6, Fig. 7 |
| P-4 | Are instrument resolution and calibration described and carried into small differences? | C-UNCERTAINTY | XRD, Raman |
| P-5 | Is there a comparison that isolates the electrolyte effect on transport? | C-CONTROLS | §3.4–3.6 |
| P-6 | Are film amount, thickness and morphology excluded as causes of the transport differences? | C-CONTROLS | §3.4–3.6 |
| P-7 | Were order, blinding or prior analysis plan stated? | C-CONTROLS | whole paper |
| P-8 | Is each processing step (baseline, fit, peak pick) described and robust? | C-PROCESSING | Fig. 7, Tables 2, 6 |
| P-9 | Do exceptional or general claims have independent lines of evidence? | C-EVIDENCE | abstract, §4 |
| P-10 | Do abstract and conclusion go no further than the results? | C-EVIDENCE | abstract, §4 |
| P-11 | Are values within physical limits (FWHM, EDS stoichiometry)? | C-EVIDENCE | Tables 2, 4 |
| P-12 | Do samples, values and windows agree across text, tables and figures? | C-CONSISTENCY | whole paper |
| P-13 | Can derived numbers (b, Z′, model curves) be recomputed from the given inputs? | C-CONSISTENCY | Figs. 6–8, Tables 5, 6 |
| P-14 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–8 |
| P-15 | Do separately labelled panels show different data? | C-CONSISTENCY | Figs. 1–6 |
| P-16 | How many independent films per condition? | C-STATISTICS | whole paper |
| P-17 | Are correlations supported by enough independent points? | C-STATISTICS | n vs FWHM |
| P-18 | Is the scatter in Fig. 7 compatible with a power law? | C-STATISTICS | Fig. 7 |
| P-19 | EIS: are data checked for validity and do the fitted curves and parameters reproduce the spectra, with parameter errors? | ad hoc (Lazanas and Prodromidis 2023, doi:10.1021/acsmeasuresciau.2c00070; full text, checked in Phase 7) | §3.5 |
| P-20 | b-value: is it taken from a resolved redox peak current? | ad hoc (Wang et al. 2007, doi:10.1021/jp074464w; abstract only) | §3.4.1 |
| P-21 | XRD: are peak widths and positions measured, with instrumental and height errors, before claims of microstrain? | ad hoc (unverified judgement) | §3.1 |
| P-22 | Raman: are lineshape, baseline and component number stated? | ad hoc (unverified judgement) | §3.2 |
| P-23 | EDS: is quantification of rough, cracked films on a substrate justified by standards or totals? | ad hoc (Newbury and Ritchie 2015, doi:10.1007/s10853-014-8685-2) | Table 4 |

No core card was dropped.

## Part B: Reference triage

The paper prints no identifiers. Records were looked up in Crossref (bibliographic query, then title or DOI queries for doubtful ones) and, for volume and page, OpenAlex.

| Ref | Role | Cited | Record check | Priority |
|---|---|---|---|---|
| 41 | prior work: XRD agreement, NiHCF stress, EDS–XPS correlation, deposition protocol | §2.1, 3.1, 3.3 | mismatch: DOI 10.3390/ma18245547 has this volume and article number but a different title and author list | high |
| 43 | prior work: KCl lattice parameters, protocol | §2.1, 3.1 | matches (doi:10.1016/j.micrna.2026.208714, vol. 216) | high |
| 61 | CPE interpretation | §3.2, 3.5 | matches | high |
| 62 | CPE interpretation | §3.2, 3.5 | matches | high |
| 77 | basis of b-value reading | §3.4.1 | matches | high |
| 76 | b-value reading | §3.4.1 | matches (Science 334, 928) | medium |
| 19 | NaCl disorder, defects | §3.2, 3.4 | matches | medium |
| 38 | intro: zeolitic water | §1 | not found (title and volume/page searches) | medium |
| 39 | intro: Li insertion barrier and vacancies | §1 | not found | medium |
| 42 | intro: electrolyte affects synthesis | §1 | mismatch: Materials 15, 7491 is "Study of Growth and Properties of Electrodeposited Sodium Iron Hexacyanoferrate Films" (doi:10.3390/ma15217491) | medium |
| 53 | weak high-order reflections, fluorescence | §3.1 | matches | medium |
| 78 | equivalent circuit | §3.5 | matches | medium |
| 57 | NaCl disorder | §3.2 | mismatch: the title belongs to Cattermull, Pasta and Goodwin, Mater. Horiz. 8, 3178 (2021), which is ref. 18; nothing found at 9, 1104 | medium |
| 60 | NH4+ hydrogen bonding, splitting | §3.2 | mismatch: Joule 2, 1950 is Hurlbutt et al. (ref. 32) | medium |

Other records that did not match or were not found (background or one of several supports): [7] title is at Nano-Micro Lett. 13, 166 with a different first author (Xu), not 155; [20] not found (the cited volume and article number belong to an unrelated Zn-battery paper); [25] not found; [28] not found; [31] not found; [33] not found; [34] not found; [47] title differs from the record found (partial); [48] title differs (nearest: APEX 6, 025802 by the same authors, "Cobalt Hexacyanoferrate as Cathode Material for Na+ Secondary Battery"); [73] authors, volume and pages differ (Phadke et al., J. Energy Chem. 40, 31, 2020); [74] repeats [7] with another author. Minor title or year differences: [3], [6], [21] (the record at the cited pages has a different title), [59], [80]. "Not found" means not located by these searches.

All other references: background, record matches, no notice seen.

Incomplete citations: [20] and [44] use "et al." with no full list; [39] and [73]–[75] give initials and "et al." only. No placeholder was found.

Notices: a check of 66 references with a DOI (verify_citations.py; 3 lookups failed) found a correction on [7]/[74] (doi:10.1007/s40820-021-00715-2) and on [83] (doi:10.1149/1945-7111/acf346). Neither reference carries a claim in this review. No retraction or expression of concern was reported.

Published version: Crossref lists an article of the same title and authors, Electrochimica Acta 578, 149852 (2026), doi:10.1016/j.electacta.2026.149852. Its full text was not reachable; this review covers arXiv v1 only, and findings may not apply to the published version.
