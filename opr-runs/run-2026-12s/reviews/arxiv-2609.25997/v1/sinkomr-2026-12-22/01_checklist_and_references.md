# 01 Checklist and reference triage

## Part A: Checklist

Techniques: cyclic voltammetry, XRD, Raman, SEM/EDS. Ad hoc items are written for the first four as listed. No core card is dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | Data statement |
| P-2 | Do headline values carry uncertainties and calibration? | C-UNCERTAINTY | Table 4, Fig. 1, Tables 2–3 |
| P-3 | Are there controls (bare substrate, replicate films, fixed measurement temperature)? | C-CONTROLS | Figs. 1, 5, 6 |
| P-4 | Are processing steps (baseline, peak fitting, offsets, normalisation) stated? | C-PROCESSING | Figs. 5, 6 |
| P-5 | Is each headline claim backed by independent evidence, no stronger than the result? | C-EVIDENCE | Abstract, Sec. 4 |
| P-6 | Do text, tables and figures agree; do separate measurements show separate data? | C-CONSISTENCY | all |
| P-7 | Is the number of independent films stated for each result? | C-STATISTICS | all |
| P-8 | Is the current compared at a defined redox peak, normalised to active mass or charge, with sign convention? | ad hoc (CV); unverified judgement | Sec. 3.1 |
| P-9 | Are kinetic statements supported by scan-rate dependence, peak separation or impedance? | ad hoc (CV); unverified judgement | Sec. 3.1 |
| P-10 | Do indexing and reference sticks follow d = a/sqrt(h²+k²+l²)? | ad hoc (XRD); unverified judgement (textbook geometry, checked by arithmetic) | Fig. 5 |
| P-11 | Are overlapping reflections fitted and both components accounted for? | ad hoc (XRD); unverified judgement | Table 4 |
| P-12 | Are ν(CN) linewidths measured and alternative assignments (A1g/Eg symmetry modes, Fe oxidation state) considered? | ad hoc (Raman); benchmark C-003 | Sec. 3.4 |
| P-13 | Is EDS quantification of light elements given with standards and uncertainty? | ad hoc (EDS); benchmark C-006 | Tables 2–3 |

## Part B: Reference triage

Record check by `verify_citations.py` (Crossref), 2026-12-22, on the 51 entries with DOIs: 44 matched, 4 did not, 3 were rate-limited and then confirmed by direct Crossref lookup. No correction or retraction notice was reported.

**Records that do not match (the printed DOI resolves to an unrelated work):**

| Ref | Printed DOI | It resolves to | Record found for the cited work |
|---|---|---|---|
| [7] Buser 1977 | 10.1021/ic50177a016 | an iron(II) coordination-complex paper | 10.1021/ic50177a008 |
| [14] Itaya 1982 | 10.1021/ja00383a001 | an NMR study of guanosine 5'-monophosphate | 10.1021/ja00382a006 |
| [31] Neff 1978 | 10.1149/1.2131540 | an anodic tantalum oxide paper | 10.1149/1.2131575 |
| [49] "Wessells 2011, electrochemical intercalation of sodium into prussian blue analogues, Nat. Commun. 2, 550" | 10.1038/ncomms1553 | a bacterial RNase T2 paper | 10.1038/ncomms1563, titled "Copper hexacyanoferrate battery electrodes with long cycle life and high power" (title differs from the cited one) |

**Deep-dive references**

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [12] Garcia 2025, Materials 18, 5547 | basis of method; CV window; XPS validation | pp. 2–3, 5, 8 | matches | high |
| [23] Kettle 2011 | sole support for Raman doublet assignment | p. 7 | matches | high |
| [49] Wessells 2011 | support for "Co, Ni not redox active" | p. 4 | mismatch | high |
| [41] Steeger 2025 | bears on novelty | p. 2 | matches | medium |
| [19] Jeerage 2002, [42] Steen 2002 | support for disorder and Table 1 | pp. 3–4 | match | medium |
| [24] Kumar 2014, [35] Pillai 2024, [44] Tharuman 2025 | Table 1 numbers | p. 4 | match | medium (abstract or less reachable) |

Background, low priority, record checked: [1–6, 8, 10, 11, 13, 15–18, 20–22, 25–29, 32–34, 36–40, 43, 45, 48, 51–55, 57] match. No identifier, not checked: [9, 30, 46, 47, 50, 56].

**Citation problems in the text**

- [46] (B. E. Warren, *X-Ray Diffraction*, 1969, a textbook) is cited with [50] for behaviour "commonly reported for electrodeposited PBA thin films"; a general diffraction textbook is not a report of that (judgement; book not opened).
- No incomplete placeholders.

**Uncited work:** none added. The authors' own [12] is cited but its CV potentials, film thicknesses and XRD indexing are not carried over, although they bear directly on this paper (see 04_references/ref_12.md).
