# Phase 5: Methods deep-dive

## Topic 1: noise measurement chain

**What the paper does.** Voltage-divider circuit, preamplifier and signal analyser; conversion with the differential resistance; geometric mean over 4–25 Hz (p. 23).

**What standard practice requires.** The same kind of chain is used and described in ref. 55 [C-002]. A stated system noise floor and load resistance.

**Assessment.** Sound in outline: the conversion to short-circuit current noise is the right one for a small-signal divider, and using the differential resistance is correct for a non-linear device. Gap: noise floor, load resistance, averaging time and two- or four-terminal configuration are not given; the 10 Hz check is not shown.

**Claims affected.** A-08, B-03.

**What would close it.** Floor spectra and RL for each material; the 10 Hz exponents.

## Topic 2: self-heating and contacts

**What the paper does.** Mentions heating only for NbSe3 (pp. 12–13); says contact resistance was separated (pp. 6, 23).

**What standard practice requires.** A power and temperature-rise bound, or thermometry, at the highest bias; overlapping authors did both earlier [C-001].

**Assessment.** Gap. No current, resistance or power is given for any device, so no reader can bound either effect. The conditional estimate in B-08 (which extrapolates Fig. 5a from about 132 K to 120 K) indicates that the K0.3MoO3 channel could have warmed by tens of kelvin under stated assumptions.

**Claims affected.** A-03, B-08, B-02, D-09.

**What would close it.** Absolute I–V with R(T), pulsed I–V, contact fractions, four-terminal noise.

## Topic 3: transport analysis and normal-current extrapolation

**What the paper does.** IN = GNV extrapolated from low bias; VT from the logarithmic slope (p. 8). The paper states that the extrapolation is approximate.

**What standard practice requires.** The same two-fluid extrapolation is customary; its failure should be bounded where a conclusion depends on it.

**Assessment.** VT is defined by an explicit, repeatable criterion, which is sound, and ET recomputes. The extrapolation fails for the NbSe3 analysis (D-08).

**Claims affected.** A-04, D-08, D-09.

**What would close it.** Independent normal-carrier determination (Hall, narrow-band-noise frequency).

## Topic 4: noise model and fitting

**What the paper does.** Gives Eqs. (1)–(6); no parameter values or fitted curves.

**What standard practice requires.** A model invoked to explain data is fitted to them with parameters reported; ref. 30 fitted Eq. (2) to its I–V data [C-001].

**Assessment.** Gap. The bound ℱ ≤ (I/IN)² is a clean, testable result and the paper reports that NbSe3 violates it. The exponent arguments do not survive the fit done in this review (Group D table).

**Claims affected.** D-02 to D-06, D-09, D-10.

**What would close it.** Report a, ΓC and fluctuation amplitudes; overlay Eq. (3) on Figs. 2d–5d.

## Topic 5: replication, uncertainty and controls

**What the paper does.** One device per material shown; uncertainties on m only; no control without a CDW current.

**What standard practice requires.** Stated number of devices; uncertainties on derived ratios and crossings; a null measurement.

**Assessment.** Gap. The full bias sweeps are shown point by point, which is good practice and allows the checks made here. Ref. 30 showed more than one device [C-001].

**Claims affected.** B-02, C-01, C-03, C-04, E-01.

**What would close it.** Several devices per material; above-TP noise against bias to the same power.

## Topic 6: data and materials disclosure

**What the paper does.** Data on request (p. 22); supporting information cited but not supplied; per-device thickness not given.

**What standard practice requires.** Deposited data and the referenced supplement.

**Assessment.** Gap.

**Claims affected.** A-01, A-08.

**What would close it.** Deposit the I–V and spectra; post the supplement with the preprint.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data in a repository | departs | Topic 6 |
| P-2 | Fits repeatable | departs | C-02, C-03 |
| P-3 | Same values everywhere | departs | A-06, C-04 |
| P-4 | Derived numbers recompute | complies | A-04, C-02, C-04 |
| P-5 | Figures match text | departs | B-03, B-07 |
| P-6 | Separate panels, separate data | complies | panels inspected; spectra and sweeps differ |
| P-7 | Control without the effect | departs | Topic 5 |
| P-8 | Blinding or fixed plan | not enough detail to tell | Topic 5 |
| P-9 | Alternatives tested | departs | Topic 2; D-09 |
| P-10 | Evidence for tier-3 claims | departs | D-10, E-01 |
| P-11 | Independent lines | departs | D-10 |
| P-12 | Conclusions matched | departs | B-03, E-05 |
| P-13 | Values beyond limits | complies (NbSe3 excess is stated) | D-08 |
| P-14 | Processing described | complies | Topic 1 |
| P-15 | Raw data shown | complies (example spectra) | B-05 |
| P-16 | Robust to processing | not enough detail to tell | A-08 |
| P-17 | Number of devices | departs | Topic 5 |
| P-18 | Effect sizes with uncertainty | departs | C-01, C-04 |
| P-19 | Analysis choices disclosed | not enough detail to tell | C-04 |
| P-20 | Scatter fits measurement | complies | B-03 |
| P-21 | Uncertainty on quantities | departs | C-01 |
| P-22 | Uncertainty propagated | departs | C-03 |
| P-23 | Calibration and floor | departs | Topic 1 |
| P-24 | Self-heating bounded | departs | B-08 |
| P-25 | Contact noise excluded | departs | A-03 |
| P-26 | Quadratic scaling without CDW current | not enough detail to tell (low-bias points only) | B-02 |
| P-27 | Normal current measured | departs | D-08 |
| P-28 | Model fitted to data | departs | D-03 to D-06 |

## Effect on verdicts

No verdict changed in this phase. (Phase 7 later changed D-02; see 07_verification.md.)
