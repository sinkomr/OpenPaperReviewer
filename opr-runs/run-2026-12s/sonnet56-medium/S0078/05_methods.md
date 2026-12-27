# Phase 5: Methods deep-dive

## Topic 1: Dataset, clustering and class definition
**What the paper does.** More than 50,000 I-V curves, |V|<0.1 V removed, log current, per-curve min-max normalization, SOM with 1156 neurons, seven classes "guided by feature engineering" (Sec. V B; Fig. 4).
**What standard practice requires.** Stated aggregation rules and a stability or validity check (unverified judgement).
**Assessment.** Sound in part: preprocessing and hyperparameters are listed (Table I) and other methods are named. Gap: aggregation rules; no stability test; normalization discards current level, so "capacitive", "leakage" and "resistive" are shape labels, and noise is stretched to full scale.
**Claims affected.** A-02 to A-05, A-07.
**What would close it.** Release labels and features; repeat with another seed and size.

## Topic 2: KDE yields and wafer re-centering
**What the paper does.** Class/total KDE ratios in eight variables (Table II); off-center wafers shifted so that class maps are azimuthally most uniform (SI S1.2).
**What standard practice requires.** Counts per condition and intervals; a centre fixed from process geometry (unverified judgement).
**Assessment.** Sound idea for uneven sampling, with cross-validated bandwidths. Gap: no counts or intervals; class priors in the ratio are not written out; fitting the centre from the class maps favors radial structure (offsets are not listed). The radial trend is large and visible in single wafers (Fig. S2c), so it is unlikely to be only an artefact.
**Claims affected.** B-03, B-04, E-02.
**What would close it.** Counts per bin; results with and without re-centering.

## Topic 3: Device-level inversion
**What the paper does.** Takes one parameter set per class from [32] [C-001]; plots n_Cu against n_VO; averages them with class yields (Fig. 6, S3).
**What standard practice requires.** Identifiable parameters, uncertainties, and independence from the data later explained (unverified judgement).
**Assessment.** Gap. Values are chosen to reproduce shapes; Cu is fixed by assumption; several parameters vary together; [32] in turn cites this paper's radial trend for the vacancy ranges; the average is geometric, not the expectation stated.
**Claims affected.** C-01 to C-06, C-08, E-03.
**What would close it.** A documented fit with uncertainties and an independent defect or Cu measurement.

## Topic 4: Plasma and MD forward model
**What the paper does.** One PIC-MCC condition (Figs. 7, S4); MD impacts at 35 eV over x=1-2 (Fig. 8, S6, S7); thermal estimate (Fig. S5).
**What standard practice requires.** Runs at the conditions explained and comparison with measured composition, rate and density (unverified judgement).
**Assessment.** Sound in part: the radial stoichiometry and flux profiles are explicit and the underprediction of deposition rate by about ten is disclosed; SI reports equilibration checks (structural deviations small except V_O, 19 %; stress large). Gap: no power or O2 variation, no measured composition, 35 eV above the plasma energies, no Si flux profile.
**Claims affected.** D-03, D-04, D-06, D-09, D-10, E-03, E-04.
**What would close it.** Runs at 125/200 W and several O2 fractions; XPS or ellipsometry across a wafer.

## Topic 5: Cross-scale consistency
**What the paper does.** Compares ranges of vacancy density (II C).
**Assessment.** Gap: compared point by point, MD changes at most 1.25 times center to edge while Fig. 6b changes about five to eight times at 50 s.
**Claims affected.** D-06, E-01, E-03.
**What would close it.** Overlay along the simulated radial path.

## Topic 6: Availability and uncertainty
**What the paper does.** Data on request; no code statement; no uncertainties on yields or densities.
**Assessment.** Gap: the yields and inversion cannot be checked from what is given.
**Claims affected.** B-04, C-06.
**What would close it.** A repository with curves, labels, process metadata and analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data in repository | departs | Topic 6 |
| P-2 | Code and analysis detail | departs | Topics 1, 3 |
| P-3 | Uncertainties stated | departs | Topics 2, 6 |
| P-4 | Instrument calibration | not enough detail to tell | Topic 1 |
| P-5 | Control comparison | departs | E-02 |
| P-6 | Alternatives tested | departs | E-02, E-05 |
| P-7 | Processing described | departs | Topics 1, 2 |
| P-8 | Conclusions matched | departs | E-01, E-05, E-08 |
| P-9 | Independent evidence | departs | C-04, C-05 |
| P-10 | Values within limits | not enough detail to tell | D-07 |
| P-11 | Internal consistency | departs | D-04, D-05, D-09 |
| P-12 | Recomputable numbers | departs | C-02, C-06 |
| P-13 | Units and counts | departs | Topic 2 |
| P-14 | Analysis choices | departs | Topic 1 |
| P-15 | Cluster stability | departs | Topic 1 |
| P-16 | Identifiability | departs | Topic 3 |
| P-17 | Independence of inputs | departs | Topic 3 |
| P-18 | Simulated conditions cover claims | departs | Topic 4 |
| P-19 | Quantitative validation | departs | Topics 4, 5 |

## Effect on verdicts

No verdict changed.
