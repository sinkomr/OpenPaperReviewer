# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply; C-CONSISTENCY item 4 and C-CONTROLS item 2 applied only as far as noted).

- P-1 [C-AVAILABILITY] Are data and analysis code available? Whole paper.
- P-2 [C-UNCERTAINTY] Do headline numbers carry uncertainties, propagated including calibration and model assumptions? T, T_eff, Q, a, g.
- P-3 [C-UNCERTAINTY] Is the calibration of each detector described and valid at the conditions where used? Sec. IV, App. B.
- P-4 [C-CONTROLS] Is there a comparison where the effect is absent (zero gain), and are alternatives tested by measurement? Secs. IV-V. (No zero-gain spectrum at low pressure.)
- P-5 [C-PROCESSING] Are PSD estimation and fitting described well enough to repeat, and robust to choices? Sec. IV.
- P-6 [C-EVIDENCE] Do conclusions match results; is each headline claim backed by an independent line? Secs. V, VII.
- P-7 [C-EVIDENCE] Does any value exceed an established limit? Sec. VI.B.
- P-8 [C-CONSISTENCY] Do values agree across abstract, text, captions and figures, and can derived numbers be recomputed?
- P-9 [C-STATISTICS] Are repeats and sample size stated; does scatter fit the error bars?

Ad hoc, technique: feedback cooling with noise thermometry.

- P-10 Is the effective temperature checked with an out-of-loop detector, not only inferred from the in-loop model? Benchmark: Tebbenjohanns et al., PRL 122, 223601 (2019) [C-011]. Applies Sec. V.
- P-11 Is the detector calibration obtained or verified at the pressure where temperature is quoted, or is its transfer demonstrated? Benchmark: Hebestreit et al., Rev. Sci. Instrum. 89, 033111 (2018) [C-012]. Applies App. B.
- P-12 Is the feedback gain consistent with independent scalings (1/Γ0, linear in G, detector coupling)? Benchmark: Poggio et al., PRL 99, 017201 (2007) [C-007], gain extracted and compared across settings. Applies Figs. 5, 7.

Ad hoc, technique: SQUID magnetomechanical readout.

- P-13 Is feedback-coil to pickup-coil cross-talk measured, and is it negligible in the loop? Unverified judgement (no benchmark). Applies App. A.
- P-14 Is the spectral-density convention (one- or two-sided) stated so that calibration factors are unambiguous? Unverified judgement.

## Part B: Reference triage

Records were checked with verify_citations.py (64 references with identifiers; references 1, 4, 49, 59 have no identifier used here and were not checked; 61 was not checked because no identifier was available to the reviewer).

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 46 | comparison (320 mK; mass range) | I | matches | none | medium |
| 47 | comparison (300 mK; mass range; previous implementation) | I, VI.A | matches | none | high |
| 48 | comparison (6 mK; strongest cooling) | I, VI.A | matches (arXiv) | none | high |
| 27 | damping values, symmetry breaking | II, VI.C | matches | none | medium |
| 68 | damping record 4.7e-7 Hz | VI.C | matches | none | medium |
| 56 | on-chip coil feasibility | VI.A, VI.C | mismatch: year printed 2003, record 2023 | correction on record | medium |
| 53 | cold damping, squashing | III, App. C | matches | none | medium |
| 2 | feedback minimum; Eq. (C9) | V, App. C | matches | none | low |
| 54, 55 | equipartition | V, App. C | matches | none | low |
| 57 | SQUID quantum limit | VI.B | title printed "dc SQUID: Noise and optimization"; record at the DOI is "Quantum-Noise Theory for the Resistively Shunted Josephson Junction" | none | low |
| 58, 62, 63 | SQUID noise, inductance | VI.B | matches | none | low |

Other references checked, background, low priority: 3, 5-26, 28-45, 50-52, 60, 64-67 match except 35 (printed year 2021, record year 2023).

Incomplete or placeholder citations: none seen.

Relevant work not cited: none that the claims depend on; Ref. 26 (magnetic feedback on a levitated superconductor) is cited, though not in the comparison of feedback schemes.
