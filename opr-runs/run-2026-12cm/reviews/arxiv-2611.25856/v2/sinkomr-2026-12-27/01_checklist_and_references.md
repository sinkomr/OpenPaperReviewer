# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: (a) lock-in measurement of induced-field magnitude and phase; (b) coil calibration and absolute field scale; (c) Drude eddy-current calculation above a plate. Ad hoc items were written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Does each quantity carry a complete uncertainty, including calibration? | C-UNCERTAINTY | Eqs. (7)-(9), Figs. 4-7 |
| P-3 | Is the calibration described and checked end to end? | C-UNCERTAINTY | Sec. III |
| P-4 | Is there a control where the claimed disagreement should vanish (another conductor, high frequency, direct field)? | C-CONTROLS | Sec. IV-VI |
| P-5 | Are ordinary explanations of the disagreement tested by measurement? | C-CONTROLS | Sec. VI |
| P-6 | Is every processing step described and applied as described? | C-PROCESSING | background subtraction, phase zeroing |
| P-7 | Is the evidence strong enough for a claim that classical electrodynamics of a good metal fails at 12-50 Hz? | C-EVIDENCE | abstract, Sec. VIII |
| P-8 | Do numbers in text match the figures? | C-CONSISTENCY | Secs. IV-VIII |
| P-9 | Do separate panels show separate data and are samples consistent across sections? | C-CONSISTENCY | Figs. 4-8 |
| P-10 | Is the sample size and unit of replication stated, and is scatter consistent with the errors? | C-STATISTICS | Sec. IV |
| P-11 | Is the lock-in phase convention matched to the theory's time dependence? Benchmark: the sine-input convention in Harvie and de Mello (C-006) | ad hoc | Eqs. (13)-(22) |
| P-12 | Does the reported reflected field satisfy passivity (Im R_s >= 0 for evanescent waves with exp(-i omega t))? Benchmark: Joulain et al. (C-005) | ad hoc | Fig. 7 |
| P-13 | Is the result compared with earlier induced-field measurements above conductors? Benchmark: Wickenbrock et al. (C-007) | ad hoc | Sec. I |
| P-14 | Is the absolute scale verified on a configuration with a known answer (direct field; high-frequency image limit)? | ad hoc, unverified judgement | Sec. III |

No core card was dropped. The image-duplication part of the consistency card has no images to apply to.

## Part B: Reference triage

Record checks were made by identifier where one is known. The paper's reference list gives identifiers for almost none of its entries.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [49] Klimchitskaya, Mostepanenko, Svetovoy, Universe 8, 574 (2022) | theoretical basis (reflected field) | Secs. I, II, VIII | matches (arXiv:2211.07276) | none found | high |
| [51] same authors, EPL 139, 66001 (2022) | theoretical basis, proposal of the experiment | Secs. I, II, VIII | matches (arXiv:2207.03810) | none found | high |
| [52] Dhital et al., EPL 151, 26002 (2025) | earlier magnitude data | Sec. I | matches (arXiv:2508.10534) | none found | high |
| [85] Gralak et al., JOSA A 32, 456 (2015) | sole support for no passivity constraint on evanescent waves | Sec. VIII | matches by title and authors on arXiv (1401.0461); title of the preprint differs slightly | none found | high |
| [44]-[50] | Casimir puzzle arises from s evanescent waves | Sec. I | not checked (no identifiers) | not checked | medium |
| [60] Ordal et al. (1985) | plasma frequency | Sec. VI | not checked | not checked | low (the low-frequency result depends on sigma, not omega_p) |
| [59] Zeleznyova et al. (2016) | point-dipole accuracy | Sec. VI | not checked | not checked | low |
| [84] Inacio et al., Nano Lett. (2026) | outlook | Sec. VIII | matches | none found | low |

Other references, [1]-[43], [53]-[58], [61]-[83]: background or method sources, low priority, not checked (no DOI or arXiv identifier in the list).

Incomplete or placeholder citations: none found.

Relevant work not cited: (i) A. O. Sushkov et al., Nature Physics 7, 230 (2011), doi:10.1038/nphys1909, which reports Casimir data that agree with the Drude model and exclude the plasma model; a reader would expect it next to the statement that precision measurements contradict Drude (the authors' Letter [52] does cite it). (ii) Magnetic-induction and eddy-current measurements above conductors, for example Wickenbrock et al., arXiv:1603.05067, which probe the same response.
