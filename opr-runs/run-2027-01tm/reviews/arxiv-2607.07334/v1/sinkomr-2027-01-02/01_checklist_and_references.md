# 01 Checklist and reference triage

## Part A: Checklist

Core cards dropped: none of the cards; item "protection against expectation" (C-CONTROLS 2) is not applicable to a single-device transport study and is folded into P-9.

Techniques: (a) low-field linear-response Hall transport with ferromagnetic leads; (b) second-harmonic transverse transport; (c) powder XRD (routine, no ad hoc items).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Do the structural data support the stated phase and composition? | C-EVIDENCE | Fig. 1a |
| P-2 | Are contacts characterized (resistance, linearity)? | C-UNCERTAINTY | Sec. II |
| P-3 | Is there a control in which the effect is absent, and are heating and other alternatives measured? | C-CONTROLS | Figs. 2–4 |
| P-4 | Are lead assignments, polarity and geometry stated, and is a reciprocity or lead-exchange check made? Benchmark: Moya et al., arXiv:2512.19427 | ad hoc (a) | Sec. II, Fig. 2 |
| P-5 | Are sweep rate, averaging, symmetrization and loop reproducibility stated? Benchmark: same | ad hoc (a), C-PROCESSING | Figs. 2, 4b |
| P-6 | Is spin injection or surface transport shown independently (injector magnetization, length dependence, nonlocal signal)? Unverified judgement of standard practice | ad hoc (a) | Sec. IV |
| P-7 | For 2ω: current reversal, voltage-lead exchange, phase, frequency, rectification and thermoelectric checks? Benchmarks: Ma et al., arXiv:1809.09279; Ref. 27 | ad hoc (b) | Figs. 3, 4 |
| P-8 | Is the quadratic law shown by a fit over the measured range? Benchmark: Ma et al. | ad hoc (b) | Figs. 3, 4a |
| P-9 | Number of devices, how examples were chosen | C-STATISTICS | throughout |
| P-10 | Do cited works say what they are cited for? | C-EVIDENCE | Secs. I, IV |
| P-11 | Do the same data, samples and conditions agree wherever they appear? | C-CONSISTENCY | Fig. 2 |
| P-12 | Are data and analysis available? | C-AVAILABILITY | — |
| P-13 | Are uncertainties and calibration given for quoted numbers? | C-UNCERTAINTY | Sec. III |

## Part B: Reference triage

Record check by `verify_citations.py` on the references with a DOI or arXiv identifier (1–7, 18, 20, 25–27, 32, 39, 43–45, 48, 54–61). The script flagged six "year" mismatches: for the preprints 32, 45, 54, 58, 59 the reference list prints no year, and Ref. 48 is listed as 2025 while the DOI record says 2026. No correction or retraction notice was reported on any.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 20 | basis of the NLHE argument | Secs. I, IV | matches | high |
| 27 | method: contact layout and thermoelectric exclusion | Sec. II, III | matches | high |
| 43, 44 | support for surface states | Secs. I, IV | matches | high |
| 55, 56 | bow-tie attribution | Abstract, Secs. III, IV | matches | high |
| 57 | Néel-vector canting alternative | Sec. IV | matches | medium |
| 58 | support for bulk altermagnetic magnetization | Sec. IV | matches (no year printed) | high |
| 59 | alternative for 2ω | Sec. IV | matches (no year printed) | medium |
| 25 | NLHE benchmark | Secs. I, III | matches | medium |

Background, low priority: all others (none with a notice; Ref. 48's year as above).

- Incomplete or placeholder citations: none found. Ref. 16 and other references without identifiers were not checked.
- Relevant work not cited: Urata et al., arXiv:2403.19233, reports that bulk CrSb single crystals have a nonlinear, multi-carrier Hall resistivity and no symmetry-allowed spontaneous anomalous Hall effect; a reader would expect it in a Hall study of CrSb.
