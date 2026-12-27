# Checklist and reference triage

## Part A: Checklist

Techniques: (i) two-pulse THz photocurrent correlation, (ii) Fourier spectroscopy of the correlation, (iii) dual-gate electrostatics of BLG, (iv) two-band semiconductor Bloch simulation. Ad hoc items written for all four.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do quantities carry propagated uncertainties? | C-UNCERTAINTY | Figs. 1, 3 |
| P-3 | Is the THz field at the device calibrated? | C-UNCERTAINTY | Figs. 1–4 |
| P-4 | Is there a control where the effect should be absent? | C-CONTROLS | §2 |
| P-5 | Are alternatives (heating, circuit, reflections) tested? | C-CONTROLS | §§2–4 |
| P-6 | Is each processing step described and robust? | C-PROCESSING | Figs. 2, 3c |
| P-7 | Is evidence proportionate to tier-3 claims? | C-EVIDENCE | H2–H5 |
| P-8 | Are there independent lines of evidence? | C-EVIDENCE | headlines |
| P-9 | Do values agree across text and figures? | C-CONSISTENCY | Fig. 3, §4 |
| P-10 | Do figures show what the text says? | C-CONSISTENCY | all |
| P-11 | Is the number of devices and repeats stated? | C-STATISTICS | all |
| P-12 | Are normalized ratios well conditioned (denominator above noise)? | ad hoc; unverified judgement (error propagation) | Figs. 1e, 3d,e |
| P-13 | Is nonlinearity in the two-pulse current separated from saturating hot-carrier response? | ad hoc; Sun et al. [C-004], Tielrooij et al. [C-005] | §2 |
| P-14 | Is the adiabaticity parameter evaluated with numbers? | ad hoc; Heide et al. [C-002] | Fig. 1e |
| P-15 | Are spectral peaks compared with a measured noise floor? | ad hoc; unverified judgement | Fig. 2f |
| P-16 | Are gate-derived n, D, Δ consistent and calibrated? | ad hoc; unverified judgement | Fig. 3 |
| P-17 | Are simulation parameters stated and compared quantitatively? | ad hoc; unverified judgement | Fig. 4 |

Core items dropped: C-CONTROLS blinding (not applicable to this kind of measurement).

## Part B: Reference triage

Record checks by `verify_citations.py` with identifiers the reviewer supplied (the paper prints none).

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [39] Higuchi 2017 | comparison for current reversal | §2 | matches | none | high |
| [40] Heide 2021 | basis of γ | §2 | matches | none | high |
| [13] Huang 2026 | basis of multi-quantum reading | §3 | matches (found via Crossref title search: doi:10.1038/s42254-025-00917-2) | none found | medium |
| [41] McGouran 2017 | basis of model | §5 | matches | none | medium |
| [17] Sun 2012 | background gate-photocurrent | §1 | matches | none | medium |
| [18] Ju 2017 | BLG prior work; method lineage | §§1, 4 | matches | none | low |

Background, low priority: [1]–[3], [7], [8], [14], [22], [24], [26], [27], [30], [31], [42] match; [9] has a correction (doi:10.1038/s41567-024-02576-z) and [22] has a correction (doi:10.1038/s41563-025-02227-5); neither is leaned on by any claim judged here (notices recorded as [C-008] and [C-009], record only). Refs [4]–[6], [10]–[12], [15], [16], [19]–[21], [23], [25], [28], [29], [32]–[38]: not checked (no identifier printed; background).

- Placeholder text: affiliations read "Street, Ames" (p. 1). No "[ref]" citations.
- Relevant work not cited: Kovalev et al., gate control of THz nonlinearity in graphene [C-003]; Tielrooij et al., two-pulse photocurrent correlation in graphene [C-005].
