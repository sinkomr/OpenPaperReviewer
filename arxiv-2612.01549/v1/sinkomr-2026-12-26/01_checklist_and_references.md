# Phase 1: Checklist and reference triage

## A. Checklist

Techniques with ad hoc items: steady-state PL of carbon dots; Raman deconvolution; germination bioassay. TEM, FTIR and UV-Vis are covered by the core cards.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, code and supplementary material available? | C-AVAILABILITY | whole paper |
| P-2 | Do derived quantities carry uncertainties and calibration? | C-UNCERTAINTY | sizes, PL, fits, Table 1, Table 2 |
| P-3 | Are controls and nulls present (blank, precursor-only, acid-only)? | C-CONTROLS | PL, FTIR, germination |
| P-4 | Are processing steps (baseline, normalisation, fitting) stated and shown? | C-PROCESSING | Figs. 3, 5, 6 |
| P-5 | Is the evidence in proportion to each claim? | C-EVIDENCE | mechanism claims |
| P-6 | Do text, figures and tables agree? | C-CONSISTENCY | whole paper |
| P-7 | Are sample sizes and statistical comparisons adequate? | C-STATISTICS | TEM, germination |
| P-8 | Are PL intensities compared at matched absorbance or as quantum yield? Benchmark: Dimitriev 2024 (quantum-yield methodology for carbon dots). | ad hoc | Fig. 2 |
| P-9 | Were molecular by-products removed (dialysis or ultrafiltration)? Benchmark: Essner 2018. | ad hoc | Sec. 2.2 |
| P-10 | Can the Raman component areas support the ranking (fit uniqueness, repeats)? Benchmark: unverified judgement. | ad hoc | Fig. 6 |
| P-11 | Is the germination index reported with replicate spread, a stated criterion and consistent seed numbers? Benchmark: unverified judgement. | ad hoc | Sec. 3.3 |

No core card was dropped.

## B. Reference triage

Records of the 39 references were checked with verify_citations.py: 38 match; [26] differs only in year (cited 2021, record 2020, consistent with online-first publication). No notices were reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [27] Cailotto 2018 | sole support: citric vs ascorbic acid as precursors | Introduction | matches | high |
| [28] Prasannan 2013 | basis of synthesis method; UV-Vis assignment | Sec. 2.2, 3.1 | matches | high |
| [29] Gao 2017 | UV-Vis assignment; FTIR band assignments | Sec. 3.1, 3.2 | matches | high |
| [13] Zhang 2021, [17] Qin 2025 | support for germination responses | Sec. 3.3 | matches | high |
| [1] Dimitriev 2024, [2] Sekioka 2025, [4] Siddique 2021, [5] Zhang 2024 | comparison: typical AD/AG | Sec. 3.2 | matches | medium |
| [23] Olmos-Moya 2022 | method basis; orange composition | Introduction, Sec. 2.2 | matches | medium |
| [37] Lee 2021, [38] Pinheiro 2025 | D-band assignments | Sec. 3.2 | matches | medium |
| [39] Minitha 2013 | basis of AD/AG method | Sec. 3.2 | matches | medium |
| [24] Jiang 2026 | background on citrus CDs in agriculture | Introduction | matches | low |

Background, low priority (records match): [3], [6]-[12], [14]-[16], [18]-[22], [25], [26] (year), [30]-[36].

Incomplete citations: the UV-Vis sentence in Sec. 3.1 uses author-year form ("Gao et al., 2017; Prasannan and Imae, 2013") in a numbered paper. The germination-index classification (Sec. 3.3) has no citation. [32] gives the journal as "Mater."; the record is Next Materials.

Relevant work not cited: Essner et al., Chem. Mater. 30, 1878 (2018), doi:10.1021/acs.chemmater.7b04446, on fluorescent by-products in bottom-up carbon-dot syntheses with citric acid.
