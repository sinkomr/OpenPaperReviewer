# Checklist and references

## Part A: Checklist

All seven core cards apply; "protection against expectation" (blinding) is dropped as not applicable to a gate-sweep measurement. Ad hoc items were written for antidot charge spectroscopy, mesoscopic/bulk transport and the phase-transition inference.

| Item | Source | Question | Where |
|---|---|---|---|
| P-1 | C-AVAILABILITY | Are the data for the main results available? | whole paper |
| P-2 | C-CONTROLS | Is there a control where the effect should be absent or unchanged (ν = 1 temperature series)? | Fig. 3e |
| P-3 | C-CONTROLS | Is each ordinary alternative tested by a measurement? | p. 5-6 |
| P-4 | C-CONSISTENCY | Do text, captions and figures give the same values? | whole paper |
| P-5 | C-STATISTICS | How many devices and repeats support each result? | p. 5, 7 |
| P-6 | C-STATISTICS | Are fabrication-yield or selection choices disclosed? | p. 2, 6 |
| P-7 | C-PROCESSING | Are Fourier window, background subtraction and symmetrization described? | Figs. 2c,d, 3c,e |
| P-8 | C-PROCESSING | Are raw data shown for processed results? | Fig. 3 |
| P-9 | C-UNCERTAINTY | Do periods, slopes and derived values carry uncertainties? | Figs. 2, 3; ED 5, 6 |
| P-10 | C-UNCERTAINTY | Is the electrostatic model's sensitivity given? | ED Fig. 7 |
| P-11 | C-EVIDENCE | Do tier-3 claims have more than one independent line of evidence? | C-06 to D-09 |
| P-12 | C-EVIDENCE | Do abstract statements match body results in scope? | abstract |
| P-13 | C-EVIDENCE | Is any value beyond established limits without comment? | Figs. 1, 3 |
| P-14 | C-CONSISTENCY | Do separate panels show separate data? | Figs. 1-4, ED |
| P-15 | ad hoc (transport) | Is I-V linearity or excitation dependence shown, given that the extended state breaks down with current? Benchmark C-003. | Fig. 4 |
| P-16 | ad hoc (antidot) | Is the lever arm fixed independently at each filling, or shown filling-independent? Benchmarks C-001, C-011. | p. 5 |
| P-17 | ad hoc (transport) | Is the electron temperature calibrated at base? Benchmark C-024. | all T |
| P-18 | ad hoc (antidot) | Is the constriction filling measured from R_D at each bulk filling studied? Benchmark C-001. | p. 3 |
| P-19 | ad hoc (phase transition) | Are gaps or activation energies measured where a gap change is claimed? No benchmark verified: unverified judgement. | p. 6 |
| P-20 | ad hoc (phase transition) | Is there a thermodynamic or symmetry-sensitive signature (hysteresis, compressibility, imaging)? No benchmark verified: unverified judgement. | p. 6 |

## Part B: Reference triage

Records were checked in one run of verify_citations.py over all 64 references: 63 match; [46] differs only in that the record prints the first author as "Levy Schreier". The one notice found is a correction on [64] (doi:10.1038/s41586-021-04181-z), a background reference. [59] carries a different title on arXiv now ("Topological electronic crystals in twisted bilayer-trilayer graphene").

| Ref | Role | Record | Priority |
|---|---|---|---|
| [6] | comparison | matches | medium |
| [8] | main outside support for the phenomenon | matches | high |
| [11] | support for an imported statement | matches | medium |
| [22] | support for an imported statement | matches | medium |
| [24] | theory of the transition | matches | medium |
| [25] | competing edge-driven theory | matches | medium |
| [26] | related reentrant effect | matches | low |
| [27] | edge non-equilibration | matches | medium |
| [28] | edge theory | matches | medium |
| [29] | edge theory | matches | medium |
| [34] | basis of NO2 method | matches | medium |
| [35] | basis of AFM method | matches | medium |
| [36] | lithography as used | matches | low |
| [37] | benchmark method and antidot quantization | matches | high |
| [40] | antidot precedent | matches | low |
| [41] | Coulomb-dominated relation | matches | medium |
| [44] | basis for bulk-sensitivity | matches | high |
| [46] | Coulomb-dominated relation | mismatch (first-author form) | medium |
| [47] | Coulomb-dominated relation | matches | medium |
| [48] | charge from gate period | matches | medium |
| [50] | basis of R_bulk geometry | matches | medium |
| [51] | basis of R_bulk geometry | matches | medium |
| [52] | basis of R_bulk geometry | matches | medium |

Background, low priority (records match unless named above): [1], [2], [3], [4], [5], [7], [9], [10], [12], [13], [14], [15], [16], [17], [18], [19], [20], [21], [23], [30], [31], [32], [33], [38], [39], [42], [43], [45], [49], [53], [54], [55], [56], [57], [58], [59], [60], [61], [62], [63], [64].

Incomplete citations: none found. Relevant work not cited: a phase-coexistence analysis of rhombohedral pentalayer transport (arXiv:2609.09422, C-024) appeared after v2, so its absence is expected. The 2e/3 antidot results at ν = 2/3 (Refs. 37, 39) are cited, but their charge values are not compared with the measurement.
