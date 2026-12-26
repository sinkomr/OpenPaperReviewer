# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: PUND P–V/I–V against temperature, GIXRD, XPS, TLM, series-capacitor modelling. Ad hoc items were written for PUND, XPS, TLM and cryogenic measurement. No core item was dropped.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Data for main results available? | C-AVAILABILITY | p. 26 data statement |
| P-2 | Analysis described well enough to repeat? | C-AVAILABILITY | Vc, XPS fit, TLM, model |
| P-3 | Uncertainty on each headline quantity? | C-UNCERTAINTY | 2Pr, Vc, Rs, fractions, d |
| P-4 | Uncertainty carried into derived values? | C-UNCERTAINTY | E_c−E_f, d |
| P-5 | Instruments calibrated? | C-UNCERTAINTY | XPS energy, temperature, C |
| P-6 | Control where the effect should be absent? | C-CONTROLS | Pt/HZO/Pt; as-deposited films |
| P-7 | Blinding or randomization stated? | C-CONTROLS | all |
| P-8 | Ordinary alternatives tested by measurement? | C-CONTROLS | mechanism claims |
| P-9 | Every processing step described? | C-PROCESSING | PUND integration, XPS background |
| P-10 | Unprocessed data shown for headline results? | C-PROCESSING | I–V, R–L |
| P-11 | Robust to processing choices? | C-PROCESSING | peak fit, Vc extraction |
| P-12 | Evidence proportionate to claim? | C-EVIDENCE | H1, H5, H6 |
| P-13 | Independent lines of evidence? | C-EVIDENCE | H4–H6 |
| P-14 | Conclusions no stronger than results? | C-EVIDENCE | abstract, Sec. 3.6 |
| P-15 | Values beyond established limits? | C-EVIDENCE | Fig. 4 |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY | onset temperature, XPS calibration |
| P-17 | Derived numbers recomputable? | C-CONSISTENCY | E_c−E_f, d |
| P-18 | Figures show what text says? | C-CONSISTENCY | Figs. 1b, 2, 4 |
| P-19 | Separate measurements show separate data? | C-CONSISTENCY | Figs. 1b, 2 |
| P-20 | Number of independent samples stated? | C-STATISTICS | all |
| P-21 | Effect sizes with uncertainties? | C-STATISTICS | 2Pr comparison, Vc |
| P-22 | Selection of shown data disclosed? | C-STATISTICS | representative devices |
| P-23 | Scatter consistent with the method? | C-STATISTICS | Fig. 2c |
| P-24 | PUND timing, amplitude and device area stated? Benchmark: the reporting in Hur et al. [C-002] | ad hoc | Sec. 2 |
| P-25 | Cryogenic P–V compared at stated temperature, voltage and cycling state? Benchmark: C-002 | ad hoc | Fig. 2 |
| P-26 | XPS: charge referencing, fit constraints and residuals reported? Benchmark: Major et al. [C-018] (abstract read) | ad hoc | Fig. 3c |
| P-27 | TLM: R–L data, fits, contact resistance and temperature shown? Benchmark: Reeves and Harrison [C-019]; record only, so this is unverified judgement | ad hoc | Fig. 4 |
| P-28 | Is the conducting cross-section (film thickness) behind each Rs stated? Unverified judgement | ad hoc | Fig. 4 |

## Part B: Reference triage

Records were looked up with `verify_citations.py` (52 entries with a DOI): 49 match; [31] and [38] differ only in how the first author's name is written; [34] was reported not found, which follows from a DOI broken over a line in the PDF. [17] carries a publisher correction (doi:10.1038/s41578-022-00443-y). [10], [12], [40], [41], [46], [51], [55] were not all given to the script or have no DOI and are not all checked. [12] and [13] are not cited in the text.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [29] Hur 2021 | support for Pr trend; the nearest cryogenic TiN benchmark | Secs. 1, 3.2 | matches | high |
| [35]–[38] | support for Pr trend | Sec. 3.2 | match | medium |
| [53] Lee 2012 | bound E_c−E_f < 0.7 eV | Sec. 3.4 | matches | high |
| [48], [49] | TiOxNy is an n-type semiconductor | Sec. 3.4 | match | high |
| [52] Mucha 2020 | E_f at vacancy level | Sec. 3.4 | matches | medium |
| [54]–[56] | ε ≈ 5 | Sec. 3.5 | match | high |
| [57]–[59] | interlayer thickness range | Sec. 3.5 | match | medium |
| [14] | perovskite scaling limits | Sec. 1 | matches | medium |
| [31]–[34] | TiN polarization, work functions | Sec. 3.1 | as above | medium |
| [42]–[45] | interfacial oxidation | Sec. 3.3 | match | medium |
| [46], [47] | interlayers cause variation | Sec. 3.3 | match | low |
| [39]–[41] | XPS fitting | Sec. 3.3 | [39] matches | low |
| [50], [51] | TLM method | Sec. 3.4 | [50] matches | low |

Background, low priority: [1]–[13], [15]–[28], [30] (record mismatches: none; [17] has a correction).

**Placeholders:** none. **Uncited list entries:** [12], [13]. **Relevant work not cited:** Adkins et al., Appl. Phys. Lett. 117, 142902 (2020) [C-014], on the growth of coercive bias in epitaxial HZO at low temperature; it appears in the reference list of [29].
