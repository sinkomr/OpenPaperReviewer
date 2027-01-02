# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards: all seven apply. Dropped: C-CONTROLS question 2 as a separate item (randomization and blinding do not apply to device transport); C-STATISTICS question 2 (no significance thresholds are used); C-CONSISTENCY question 4 is kept.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code behind the main results available? | C-AVAILABILITY | data statement |
| P-2 | Do quantities carry uncertainties, carried into derived values? | C-UNCERTAINTY | twist angle, gaps, Tc, Bc, ξ |
| P-3 | Are calibrations described? | C-UNCERTAINTY | gate capacitances, thermometry |
| P-4 | Is there a case where each effect should be absent, and is it? | C-CONTROLS | SC, QAH |
| P-5 | Are ordinary alternatives to headline interpretations tested? | C-CONTROLS | ACFL, SBCI, SC |
| P-6 | Are processing steps (symmetrization, fits, boundaries) described? | C-PROCESSING | Figs. 2, 3f, 3i, 4f |
| P-7 | Does each conclusion match a shown result? | C-EVIDENCE | abstract, discussion |
| P-8 | Is there more than one independent line of evidence? | C-EVIDENCE | headline states |
| P-9 | Do values and samples agree everywhere? | C-CONSISTENCY | text, captions, table |
| P-10 | Can quoted numbers be recomputed? | C-CONSISTENCY | aM, n, ξ, ℓ, gaps |
| P-11 | Do figures show what the text says, and distinct data where distinct? | C-CONSISTENCY | all figures |
| P-12 | How many devices stand behind each result? | C-STATISTICS | phase boundaries |
| P-13 | Are selection choices disclosed and is scatter plausible? | C-STATISTICS | device series, line cuts |
| P-14 | Is a Chern state shown quantized at B = 0, with hysteresis and small ρxx? | ad hoc (QAH), benchmark C-014 | Figs. 2, ED 3–4 |
| P-15 | Is the Chern number checked by the Středa slope? | ad hoc (QAH), benchmark C-001 | ED Fig. 5 |
| P-16 | Is a compressible half-filling state distinguished by ρxy near 2h/e² without ρxx minimum? | ad hoc (QAH), benchmark C-008 | Fig. 2a |
| P-17 | Are zero resistance, critical current and field suppression shown? | ad hoc (superconductivity), benchmark C-003 | Fig. 4, ED 9 |
| P-18 | Is the Tc / Bc criterion stated and used consistently? | ad hoc (superconductivity), benchmark C-003 | Fig. 4f |
| P-19 | Is twist angle and its inhomogeneity determined per device? | ad hoc (moiré transport), benchmark C-001 | ED Table 1 |

Techniques with ad hoc items: Hall transport identification of anomalous Hall/Chern states (P-14 to P-16), transport identification of superconductivity (P-17, P-18), moiré twist calibration (P-19).

## Part B: Reference triage

The Crossref record of the published version lists the same 75 references. 71 identifiers matched on the first pass of `verify_citations.py` on 75 entries; two differ in year only (ref. 3: online 2025, issue 2026; ref. 41: preprint 2023, cited 2024). For refs. 45 and 48 the DOIs tried, formed from the printed volume and page, have no record; a Crossref title search finds both works (doi:10.1103/259w-bpxx, doi:10.1103/gfzx-rrcr).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 16 | main support: small-angle SC, RIQAH | intro, Methods | matches | none | high |
| 21–24 | comparison: tWSe2 phase diagrams | abstract, results, discussion | match | none | high |
| 35 | theory: QAH crystal at ν = 1/2 | p. 5 | matches | none | high |
| 59 | source of all model parameters | Methods | matches | none | high |
| 55, 56 | source of effective masses | p. 7 | match | none | high |
| 46 | support: no QAH in 2.7° tWSe2 | p. 7 | matches | correction reported by the script | medium |
| 53 | criterion for ACFL | p. 4 | matches | none found | medium |
| 18 | optical support for ACFL | p. 4 | matches | none | medium |
| 9 | previous maps and Curie temperature | p. 3, p. 5 | matches | none | medium |
| 40 | theory phase diagram at ν = 1 | p. 5 | matches | none | medium |
| 74, 75 | related states at ν ≈ 0.53 | ED Fig. 5 | match | none | medium |

Background, low priority, records checked: refs 1–8, 10–15, 17, 19, 20, 25–34, 36–39, 41–45, 47–52, 54, 57, 58, 60–73. Notices reported by the script on background entries: ref. 19 (correction, doi:10.1038/s41586-026-10717-y) and ref. 47 (correction record); no claim leans on either beyond background.

**Incomplete citations:** none in arXiv v2 (ref. 75 has no author list in the manuscript; the DOI resolves to Wu et al.).

**Uncited relevant work:** none identified. Two web searches found no earlier transport study spanning this angle range; ref. 75 is a contemporaneous single-angle study and is cited.
