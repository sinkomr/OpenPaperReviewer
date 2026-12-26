# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that carry the headline: resistive Tc determination, two-coil mutual inductance, critical-field and angular magnetotransport, Hall effect, XRD/STEM, ozone-assisted film growth (oxygen state). Ad hoc items were written for all of these except XRD/STEM.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis details available to repeat the results? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties and a stated criterion? | C-UNCERTAINTY | Tc, Hc2, RH, d, ξ |
| P-3 | Are uncertainties carried into extrapolated and model quantities? | C-UNCERTAINTY | Hc2(0), d, ξ, n |
| P-4 | Is there a control in which the claimed strain effect is absent, and are other variables held fixed? | C-CONTROLS | substrate series |
| P-5 | Are ordinary alternatives for the headline interpretations tested by measurement? | C-CONTROLS | Hall sign, strain, correlations |
| P-6 | Are processing steps (fits, antisymmetrisation, normalisation, extrapolation) described and robust? | C-PROCESSING | Hc2, MIR, mutual inductance |
| P-7 | Is the evidence proportional for tier-3 claims? | C-EVIDENCE | electron-like; correlation driver |
| P-8 | Do abstract and conclusion statements each trace to a result of the same strength? | C-EVIDENCE | abstract, discussion |
| P-9 | Does any value lie beyond an established limit without comment? | C-EVIDENCE | Hc2∥ |
| P-10 | Are samples, values and labels consistent throughout, and do figures show what the text says? | C-CONSISTENCY | Fig. 1, 2a, 3c |
| P-11 | Is the number of samples and their selection stated? | C-STATISTICS | Tc, RH, n |
| P-12 | Is Hc2 extrapolated only from a field range that constrains it, and compared with the Pauli limit and high-field data? Benchmarks: Hsu et al. (arXiv:2505.19011); K. Wang et al. (arXiv:2603.10717) | ad hoc | Fig. 3c, p. 6 |
| P-13 | Does the oxygen state, known to set Tc and the Hall sign in these films, get measured or matched across substrates? Benchmark: Liu et al. (arXiv:2603.12196) | ad hoc | growth, Fig. 3e, 4c |
| P-14 | Does the diamagnetic measurement quantify screening before "bulk" is claimed? Benchmark: unverified judgement | ad hoc | Fig. 1f |
| P-15 | Is the Tc,onset criterion stated, and compared with fixed-fraction criteria? Benchmark: G. Zhou et al. (arXiv:2512.04708), which reports several Tc definitions | ad hoc | Fig. 1d, 4d |

C-STATISTICS questions on significance tests and C-CONTROLS blinding were dropped: they do not apply to this kind of measurement.

## Part B: Reference triage

The list gives no DOIs. Records were found through Crossref and checked with `verify_citations.py` (DOIs that were entered by hand were checked the same way). All 64 resolve and match; reference 50 differs only in year (cited 2026, arXiv record 2025; a journal version dated 2026 exists).

Notices: reference 15 carries a correction (doi:10.1038/s41586-026-10335-8); reference 18 carries an author correction (doi:10.1038/s41563-025-02394-5; it reverses the sign of the published La2PrNi2O7 Hall coefficient, and the present paper's Fig. 3e shows the corrected negative sign); reference 57 carries an erratum notice.

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| 45 | theoretical basis for Hall sign and Jahn–Teller statements | p. 7, 8, 9 | high |
| 52 | support for the Jahn–Teller statement | p. 9 | high |
| 37 | previous Hc2 and dimensionality | p. 4, 6, 9 | high |
| 42 | previous Hc2 and dimensionality | p. 6 | high |
| 18, 19 | comparison films: Tc, RH, transport | p. 2–10 | high |
| 20, 46 | bulk Hall sign | p. 7 | high |
| 12, 11, 51 | SDW suppression | p. 2, 9 | high |
| 17 | LaAlO3 films; strain dependence | p. 3, 4, 7 | high |
| 8 | Pr substitution; bulk data | p. 3, 8 | medium |
| 50, 54 | interlayer coupling | p. 9 | medium |
| 16, 24, 41 | comparison films | p. 3–8 | medium |
| 55 | normal-state behaviour | p. 9 | medium |
| 5, 48 | bulk structure and Tc data | p. 2, 8 | medium |
| 47 | bulk RH in Fig. 4c | p. 7 | medium |

Background, low priority (records match): 1–4, 6, 7, 9, 10, 13–15 (15 corrected), 21–23, 25–36, 38–40, 43, 44, 49, 53, 56–64 (57 erratum).

Incomplete or placeholder citations: none found.

Relevant work not cited: Liu et al.'s half-dome study is cited (55) but its main result on the Hall sign as a function of oxygen content is not discussed; no further omission is asserted.
