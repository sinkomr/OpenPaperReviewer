# Phase 5: Methods deep-dive

## Topic 1: ToF-ERDA profiling

**What the paper does.** 45 MeV iodine, 40.6° scattering angle, 20.3° incidence and exit (p. 4), on a beam area of about 5 mm2 (p. 7). It profiles nine elements in the pristine state (Fig. 2) and Li at four bias steps (Fig. 3).

**What standard practice requires.** Depth resolution at the depth of interest, ion fluence, and a check for beam effects. Ref. [13] singles out ToF-ERDA for beam damage in batteries [C-001].

**Assessment.** The choice of method is sound: it sees Li and all the heavier elements in one measurement. Gap: no resolution, fluence or software is given, and the layer edges in Fig. 2 are spread over about 100 nm.

**Claims affected.** A-03, C-02, D-02.

**What would close it.** The Li resolution at the LCO/LAGP depth, the fluence per run, and two successive unbiased runs on one spot.

## Topic 2: NDP and the absolute scale

**What the paper does.** One NDP measurement of the pristine structure, calibrated with NIST SRM 2137, giving 2.21 ± 0.08 × 10^16 at/cm2 (p. 4).

**What standard practice requires.** A stated isotope correction, and agreement on the total with any second method used beside it (unverified judgement; it follows from the paper's own use of the number).

**Assessment.** Calibrating with a certified standard is sound. Gap: the ERDA integrals are 16 times (Fig. 2) and 23 times (Fig. 3) larger, and the paper does not mention it.

**Claims affected.** B-01, B-02, B-03, B-06.

**What would close it.** The NDP spectrum, the isotope correction, and both totals for the same sample.

## Topic 3: Biasing and electrical control

**What the paper does.** 0 V, +1 V "to the anode", 0 V, −1 V, in one sequence (pp. 4-6).

**What standard practice requires.** The reference of the voltage, hold time, and current or charge recorded with the profile, as in an earlier optical study of bias-driven layers, which also found the integrated current ambiguous because of leakage [C-003].

**Assessment.** Returning to 0 V between the two polarities is a good design choice, since it shows that the profile recovers without reverse bias. Gap: no electrical data at all, and the stated sign is opposite to simple field-driven drift.

**Claims affected.** C-05, D-01, D-03, D-04, E-02, E-05.

**What would close it.** Current against time at each step, the open-circuit voltage, and impedance.

## Topic 4: Data processing and uncertainty

**What the paper does.** It quotes 9.3% and "within experimental uncertainty" (p. 5) without a definition or a value.

**What standard practice requires.** A stated formula, an uncertainty, and a test on runs that should agree.

**Assessment.** Gap. The number can be reproduced from Fig. 3, which speaks for it, but the same calculation on two 0 V runs gives about 4 to 5%.

**Claims affected.** B-04, B-05, C-05.

**What would close it.** The formula, raw counts, and a table of integrals with uncertainties.

## Topic 5: Consistency between the two figures

**What the paper does.** Figs. 2 and 3 both show a pristine Li profile.

**What standard practice requires.** The same sample should give the same profile, or the difference should be explained.

**Assessment.** Gap. Li peaks near 1900 × 10^15 at/cm2 in Fig. 2 and near 2500 in Fig. 3, and the integrals are about 3.5 and 5.1 × 10^17 at/cm2. They may be different samples; the text does not say.

**Claims affected.** B-01, C-02.

**What would close it.** Sample identifiers, and all elements plotted for every run of Fig. 3.

## Topic 6: Samples and replication

**What the paper does.** One architecture; no number of samples, spots or cycles.

**What standard practice requires.** The number of independent samples behind each result.

**Assessment.** Gap: the data shown are one cycle.

**Claims affected.** C-01, C-04, C-05, D-06.

**What would close it.** Repeats on further samples and cycles.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs (no statement) | Topic 4 |
| P-2 | Analysis described well enough | departs | B-04; Topic 4 |
| P-3 | Uncertainty on headline numbers | departs, except the NDP value | B-04, B-05, C-05 |
| P-4 | Uncertainty carried through | departs | B-02 |
| P-5 | Calibration described | complies for NDP; not enough detail to tell for ERDA | Topics 1, 2 |
| P-6 | Control without the effect | not enough detail to tell (0 V runs only) | D-02, D-06 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 6 |
| P-8 | Alternatives tested | departs | D-02, D-03, D-04 |
| P-9 | Processing described | departs | Topic 4 |
| P-10 | Raw data and robustness | departs | B-04; Topic 4 |
| P-11 | Strong evidence for tier-3 claims | departs | D-01, D-03, D-06, E-01 |
| P-12 | Independent second line | departs (NDP before bias only) | B-06, D-01 |
| P-13 | Conclusions match results | departs | C-03, C-05, E-02 |
| P-14 | Values beyond known limits | departs (charge against 1 V) | D-03 |
| P-15 | Same samples and values | departs | B-01; Topic 5 |
| P-16 | Derived numbers recompute | complies in arithmetic; departs against Fig. 3 | A-02, B-02, B-03 |
| P-17 | Figures show what text says | departs in part | A-05, A-06, C-02, C-03 |
| P-18 | Separate data in separate runs | complies | C-01 |
| P-19 | Number of samples | departs | Topic 6 |
| P-20 | Effect size and choices | departs | B-04 |
| P-21 | Scatter fits measurement | complies as far as the plot allows | B-04, C-01 |
| P-22 | Li resolution at the interface | departs | A-03, C-02 |
| P-23 | Beam damage | departs | D-02 |
| P-24 | Heavy elements fixed under bias | departs (not shown) | C-02 |
| P-25 | ERDA total agrees with NDP | departs | B-01 |
| P-26 | Current or charge measured | departs | B-03, D-03, E-05 |

## Effect on verdicts

No verdict changed.
