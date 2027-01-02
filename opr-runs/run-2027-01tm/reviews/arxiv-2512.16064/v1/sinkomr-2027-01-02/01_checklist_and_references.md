# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: MBE growth, XRD, AFM, PPMS magnetotransport, ARPES, FTIR transmission. Ad hoc items are written for magnetotransport, FTIR/figure of merit and ARPES. No core card is dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data, and enough analysis detail, available? | C-AVAILABILITY | all |
| P-2 | Do samples, values and figures agree throughout; can derived numbers be recomputed? | C-CONSISTENCY | all |
| P-3 | Are there controls, and are alternative explanations tested by measurement? | C-CONTROLS | E, G |
| P-4 | Is the evidence in proportion, with independent lines, and conclusions no stronger than results? | C-EVIDENCE | headline claims |
| P-5 | Are processing steps described and raw data shown? | C-PROCESSING | Figs. 2, 4 |
| P-6 | Is the number of independent samples stated, and are analysis choices disclosed? | C-STATISTICS | all |
| P-7 | Do quantities carry uncertainties, propagated, with calibration? | C-UNCERTAINTY | Figs. 2-4 |
| P-8 | Near compensation, are Hall n and µ from a two-carrier analysis or stated as effective values? Benchmark: Yao et al. 2021 treat a nonlinear Hall trace near CNP as ill-defined [C-003] | ad hoc | Figs. 2-3 |
| P-9 | Is a surface-state transport signature separated from bulk (angle dependence, thickness)? Benchmark: He et al. 2011 use tilted fields [C-006] | ad hoc | Fig. 2b |
| P-10 | Are optical figures of merit compared on the same definition, band, substrate treatment and correct literature values? Benchmark: Hu et al. 2023 [C-001] | ad hoc | Fig. 4, p. 10 |
| P-11 | Is the optical dielectric constant determined (ellipsometry or reflectance/transmission fit) when used to explain transmittance? Benchmark: Hu et al. obtain it by Drude-Lorentz fitting [C-001] | ad hoc | p. 9 |
| P-12 | Is a Dirac cone identified with dispersion analysis or comparison with known band structure? Benchmark: Zhang et al. 2011 [C-002] | ad hoc | Fig. 3c |

## Part B: Reference triage

All 35 references were looked up by bibliographic search and checked with `verify_citations.py` (refs. 8, 13, 15, 18 after a rate-limit retry). All resolved to a record with agreeing first author and year; no retraction or correction was reported. The DOI the search returned for ref. 25 is its supplementary-file record (doi:10.1021/acs.nanolett.9b01495.s001); the article DOI is 10.1021/acs.nanolett.9b01495. Ref. 24's journal is printed as "J. Phys. Appl. Phys." (the record: Journal of Physics D: Applied Physics).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 16 Hu 2023 | theoretical basis (εopt); source of all comparison numbers | pp. 3-4, 7, 9-11 | matches | high |
| 28 Zhang 2011 | agreement with prior transport; mobility trend | pp. 4, 6, 7 | matches | high |
| 24 Yao 2021 | agreement with prior transport; mobility trend | pp. 4, 6, 7 | matches (journal name misprinted) | high |
| 23 Butch 2010 | support for "surface states guarantee high mobility" | p. 4 | matches | medium |
| 35 Bi 2023 | comparison (InHfO transmittance) | p. 9 | matches | medium |
| 33 He 2011 | WAL as surface-state signature | p. 6 | matches | medium |
| 21 Xiong 2012 | surface mobility | p. 4 | matches | medium |

Background, low priority, records match: 1-15, 17-20, 22, 25-27, 29-32, 34.

**Placeholder citations:** none found.

**Relevant uncited work.** Deshko et al., arXiv:1601.05026 (compiles far-IR Drude-Lorentz fits with ε∞ = 85 for Bi2Te3 and 51 for Sb2Te3) [C-008], relevant to the εopt argument. Yan et al., arXiv:1905.00400 (carrier density of MnSb2Te4) [C-009], relevant to the closing proposal.
