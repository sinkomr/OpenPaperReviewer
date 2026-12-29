# Phase 5: Methods deep-dive

## Topic 1: field-angle calorimetry and alignment

**What the paper does.** AC calorimetry in a vector magnet; θ to < 0.1°, φ to 2-3° (p. 2, p. 9).

**What standard practice requires.** Alignment good enough that misalignment cannot mimic the signal; a normal-state null [C-005, C-001].

**Assessment.** Sound for the six-fold term: tilt gives two-fold terms, and nulls exist at 4.2 T, 0.60 K and 2.7 K. The axis convention conflicts with [39] in the Hc2 ordering (A-03).

**Claims affected.** A-02, A-03, C-02.

**What would close it.** Laue identification of a for the mounted crystal; more than one normal-state angle sweep.

## Topic 2: extraction of A6

**What the paper does.** Fits ΔC/T to A6 cos 6φ + A2 cos 2φ + B2 sin 2φ; quotes asymptotic errors (Fig. 3); states ±0.02 reproducibility (Fig. 4).

**What standard practice requires.** Report all fit terms, the background removed, and an uncertainty reflecting repeats (core card C-UNCERTAINTY).

**Assessment.** Gap. A2, B2 and the removed constant are not reported; the six-fold phase is fixed; the two-fold term is large at 2 T and non-zero in the normal state; asymptotic errors are smaller than the reproducibility. The six-fold signal at low T is nevertheless robust (Fig. S3 repeats).

**Claims affected.** C-03, C-05.

**What would close it.** Table of all coefficients with repeat scatter; fit with a free six-fold phase.

## Topic 3: Hc2 anisotropy and the high-field map

**What the paper does.** Argues from non-linearity of A6(H) at 0.3 K (SM p. 12); plots points on the Hc2 curve in Fig. 4(a) without describing them.

**What standard practice requires.** Compute or subtract the Hc2 term and treat the transition region separately [C-003, C-005].

**Assessment.** Gap, and the largest one. The measured H6 [C-001] gives a term comparable to A6 at high field, and the strongest negative values lie where C(φ) measures Hc2(φ). The sign of the term depends on the a/a* ordering, on which Fig. 4(a) and [39] disagree.

**Claims affected.** C-06, D-02, D-06, D-08.

**What would close it.** Subtraction using measured H6(T) and dC/dH(H,T).

## Topic 4: zero-field and field-strength specific heat, subtractions

**What the paper does.** Fig. S1 line-node curve; Fig. S2 Schottky subtraction and √H fits.

**What standard practice requires.** Stated phonon/Schottky procedure and parameters; competing models.

**Assessment.** Entropy balance in Fig. S1 is good. Gap: how Ce was obtained is not stated; fit parameters absent; normal-state C/T in Fig. S2 (≈37.5 at 0.2 K) differs from γ in Fig. S1 (≈22.6) without explanation; only line node and isotropic BCS compared. The Schottky term is assumed angle-independent in ab, which is plausible but untested beyond the 4.2 T sweep.

**Claims affected.** B-02, B-03, B-04, B-05.

**What would close it.** Disclosure of subtractions and fits to nodeless multiband models.

## Topic 5: modelling of the sign map

**What the paper does.** Qualitative appeal to d-wave theory and ARPES.

**What standard practice requires.** A calculation of C(φ,T,H), or a temperature range reaching the quasiclassical limit [C-003, C-005, C-006].

**Assessment.** Gap. No model for this Fermi surface; lowest T is 0.3 K (0.11 Tc).

**Claims affected.** D-04, D-05, D-07, D-08.

**What would close it.** Lower-temperature sweeps and microscopic calculations with the ARPES gap.

## Topic 6: sample, replication, data availability

**What the paper does.** One crystal; no data or code statement.

**What standard practice requires.** State the unit of replication; make data available (core cards).

**Assessment.** Gap, common for this kind of study. Repeats on one crystal support reproducibility, not sample independence.

**Claims affected.** A-01, C-01.

**What would close it.** Deposit of C(φ) data; a second crystal.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability stated | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | Topics 2, 4 |
| P-3 | Realistic uncertainties | departs | C-05 |
| P-4 | Calibration described | complies | Topic 1 |
| P-5 | Null measurement | complies | C-02 |
| P-6 | Alternatives tested | departs | D-04 |
| P-7 | Robust to processing | not enough detail to tell | B-04 |
| P-8 | Conclusions match results | departs | D-05, E-01, E-02 |
| P-9 | Independent support | departs | E-01; Topic 6 |
| P-10 | Internal agreement | departs | A-03, C-03 |
| P-11 | Replication and scatter | complies | scatter is as expected for the noise; one crystal (Topic 6) |
| P-12 | Quasiclassical region located | departs | D-07, D-08 |
| P-13 | Hc2 term separated | departs | D-02, C-06 |
| P-14 | Fermi-velocity anisotropy | departs | D-03 |
| P-15 | Nodes versus finite minimum | departs | D-04, B-03 |
| P-16 | Subtractions angle-independent | not enough detail to tell | Topic 4 |

## Effect on verdicts

No verdict changed.
