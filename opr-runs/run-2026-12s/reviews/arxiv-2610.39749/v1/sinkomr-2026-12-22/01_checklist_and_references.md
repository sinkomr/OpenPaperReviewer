# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: (1) lineshape ST-FMR, (2) angular longitudinal and Hall-geometry ST-FMR with artifact correction, (3) DC-current linewidth modulation. Ad hoc items were written for all three.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, code and supplementary items available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline efficiencies carry uncertainties, propagated through the correction? | C-UNCERTAINTY | Figs. 1b, 3a, 4c |
| P-3 | Are the calibration inputs (Ms, Meff, current density, device size) stated? | C-UNCERTAINTY | Eqs. 2, 7, 8 |
| P-4 | Is there a control in which the artifact should be absent? | C-CONTROLS | Py/Pt series |
| P-5 | Are ordinary alternatives (self-torque, spin pumping, thermal voltages, field-like torque) tested by measurement? | C-CONTROLS | Secs. III.A-C |
| P-6 | Are processing and fitting steps described well enough to repeat? | C-PROCESSING | Eqs. 3-7 |
| P-7 | Do independent methods support each headline claim? | C-EVIDENCE | Figs. 3a, 4c |
| P-8 | Are conclusions stated no more strongly than the results? | C-EVIDENCE | Abstract, Sec. IV |
| P-9 | Is each quantity the same wherever it appears, and do the numbers recompute from the paper's own inputs? | C-CONSISTENCY | Figs. 1b, 2, 3 |
| P-10 | How many devices per thickness, and what do error bars mean? | C-STATISTICS | Figs. 1, 3, 4 |
| P-11 | Is the field-like (non-Oersted) torque small enough for S/A to measure the damping-like efficiency? Benchmark: Liu et al. [22]. | ad hoc (lineshape) | Eq. 2 |
| P-12 | Do the non-torque voltages enter the longitudinal and Hall equations with the device geometry factors (length, width)? Benchmark: Karimeddiny et al. [41]. | ad hoc (Hall ST-FMR) | Eq. 7 |
| P-13 | Do the AHE/AMR and AHE/PHE solutions agree, and is the choice of quadratic root stated? Benchmark: Karimeddiny et al. [41]. | ad hoc (Hall ST-FMR) | Eq. 7, Fig. 3a |
| P-14 | Are linewidth-modulation results checked against background resonances and heating that bias them? Benchmark: Karimeddiny and Ralph [37]. | ad hoc (linewidth) | Fig. 4 |

No core card was dropped. The randomization and blinding part of C-CONTROLS does not apply.

## Part B: Reference triage

The paper gives no DOIs. Identifiers were found in this run and checked with `verify_citations.py`. No correction or retraction notice was returned for any record checked.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [41] Karimeddiny et al. 2020 | basis of the correction method (Eqs. 3-7) | pp. 5, 10 | matches | high |
| [42] Cham et al. 2021 | basis of the correction method | pp. 5, 10 | matches | high |
| [37] Karimeddiny and Ralph 2021 | basis of Eq. 8; spread of Pt values | pp. 3, 6 | matches | high |
| [22] Liu et al. 2011 | basis of Eqs. 1, 2, 8 | pp. 4, 6 | matches | medium |
| [39] Mosendz et al. 2010 | spin-pumping angular dependence | p. 5 | matches | medium |
| [40] Avci et al. 2014 | thermoelectric angular dependence | p. 5 | matches | medium |
| [45] Isasa et al. 2015 | source of the spin diffusion length | p. 7 | matches | medium |
| [34] Liu, Buhrman, Ralph 2011 | spread of Pt values | p. 3 | matches | medium |
| [31] Q. Liu et al. 2021 | spin pumping in ST-FMR | p. 3 | matches (DOI 10.1063/5.0038567 found by title) | low |
| [38] Horaguchi et al. 2020 | angular dependence of S_XX | p. 5 | matches | low |

Records of [23], [30], [43], [44] match and they are background, low priority. [24]: lookup failed (HTTP 429), not checked. References [1]-[21], [25]-[29], [32], [33], [35], [36] are background and were not checked (the paper gives no identifiers).

Incomplete or placeholder citations: none seen. Relevant uncited work: none named.
