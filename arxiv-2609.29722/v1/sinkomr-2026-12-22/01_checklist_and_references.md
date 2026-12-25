# Phase 1: Checklist and reference triage

## Checklist

Techniques: FEM eigenfrequency analysis of phononic structures; overlap-integral/scaling analysis; SAW excitation with QD optomechanical read-out. Ad hoc items are written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY | Secs. II, App. C, E |
| P-3 | Do measured and derived quantities carry uncertainties? | C-UNCERTAINTY | 398 MHz, Q, 2g, fits |
| P-4 | Are uncertainties carried into comparisons? | C-UNCERTAINTY | 398 vs 395 MHz; correlations |
| P-5 | Is there a control where the claimed coupling should be absent? | C-CONTROLS | Sec. IV |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Sec. IV |
| P-7 | Is each processing step from raw data to number described? | C-PROCESSING | Fig. 8(d), Fig. 3, Table II |
| P-8 | Do headline features survive other processing choices and exclusions? | C-PROCESSING | Figs. 4, 6, 8 |
| P-9 | Do conclusions match results in scope? | C-EVIDENCE | abstract, Sec. V |
| P-10 | Is there an independent second line of evidence? | C-EVIDENCE | experiment |
| P-11 | Do any values exceed established limits? | C-EVIDENCE | whole paper |
| P-12 | Do values, counts and captions agree everywhere? | C-CONSISTENCY | whole paper |
| P-13 | Can quoted numbers be recomputed? | C-CONSISTENCY | Tables I–III, Sec. III |
| P-14 | Do figures show what the text says? | C-CONSISTENCY | Figs. 5, 6, 12 |
| P-15 | Number of independent devices, QDs, runs? | C-STATISTICS | Sec. IV |
| P-16 | Are exclusion rules fixed and disclosed? | C-STATISTICS | ASA exclusion; "selected modes" |
| P-17 | Is FEM mesh/discretization convergence shown, especially for the smallest splittings? | ad hoc; benchmark Roache 1997 [C-006] (verification and error estimation in simulation) | Table I, Fig. 6 |
| P-18 | Are splittings from a finite supercell converted into (or stated as) supercell-independent coupling? | ad hoc; unverified judgement (follows from mode normalization) | Eq. (1) |
| P-19 | Is the QD line fitted with a time-modulated Lorentzian, so that ΔE is a modulation amplitude? | ad hoc; [C-003], [C-004] | Fig. 8(d) |
| P-20 | Is cavity–waveguide coupling shown by a dependence on separation or by a loaded linewidth or transmission? | ad hoc; [C-002] | Sec. IV |
| P-21 | Is the line width free of the drive-pulse bandwidth? | ad hoc; unverified judgement (Fourier limit) | Q = 620 |

No core card was dropped.

## Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [43] | source of geometry and W1m waveguide; symmetry/QD coupling basis | Secs. I, II, IV | matches | none found | high |
| [56] | comparison for Q = 620 | Sec. IV | matches | none found | high |
| [54] | method: ΔE extraction, IDT | Sec. IV, App. E | matches | none found | medium |
| [51] | method: fabrication, ΔE | Sec. IV, App. E | matches | none found | medium |
| [55] | basis of SAW mode selectivity | Sec. IV | matches | none found | medium |
| [50] | method: QD read-out | Sec. IV | matches | none found | low |
| [44], [45] | definition of m_eff | Sec. II.C, App. B | [44] matches; [45] record year 2014, cited 2013 | none found | low |
| [46]–[49] | slow-wave background | Sec. II.C | match | none found | low |
| [37], [42] | architecture motivation | Sec. I | match | none found | low |

Background, low priority: all other references ([1]–[36], [38]–[41], [52], [53], [57]) were looked up by DOI with `verify_citations.py`; two lookups failed (rate limit), among them [40]; no mismatch or notice was reported for the rest.

Incomplete or placeholder citations: none found.

Relevant uncited work: none named. The separation-dependent loaded-Q control that a reader would expect appears in [56], which the paper cites only for Q.
