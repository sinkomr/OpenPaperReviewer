# Phase 5: methods

## Topic 1: fabrication and surface treatment

**What the paper does.** SC1 thinning, ion milling, HF release, SC1 clean, stencil deposition of 50 nm Al (pp. 3, 13–15).
**What standard practice requires.** Recipe parameters and, for a surface-damage claim, microscopy of treated surfaces [C-003].
**Assessment.** Sound for the stencil description, which is detailed and has CAD files offered. Gap: no SC1 concentration, temperature, time or removed depth; no microscopy.
**Claims affected.** A-03, C-02, D-07.
**What would close it.** Recipe table and cross-section TEM of witness pieces.

## Topic 2: κe from reflection spectroscopy

**What the paper does.** Fits a complex single-mode line with an asymmetry phase; argues dephasing does not bias κe for fast noise; checks by simulation (p. 9).
**What standard practice requires.** A robust fit that handles background and asymmetry [C-008], shown for the data that matter.
**Assessment.** Sound idea and a useful simulation; gap for 4760 nm, where the dip is about 1.5×10^-3 and no trace is shown, and for slow TLS noise [C-005].
**Claims affected.** B-02, B-04, B-05, B-06, B-08.
**What would close it.** Spectrum, residuals, sweep-to-sweep scatter and a telegraph-noise simulation.

## Topic 3: loss subtraction and uncertainty

**What the paper does.** κi = 1/T1 − κe; T1 with 95 % intervals; κe uncertainty of unstated kind (Table II).
**What standard practice requires.** Stated coverage for both inputs and for bounds (unverified judgement, P-26).
**Assessment.** Arithmetic reproduces (κi 7.5 Hz, 21 ms; 19.9 kHz, 8.0 µs). Gap: at 4760 nm κi is 23 % of κ, so a 20 % κe error changes T1,in between 13 and 64 ms; the 2800 nm bound is κi plus its quoted uncertainty, at no stated confidence level (the Fig. 1 caption gives 95 % for lifetime uncertainties only).
**Claims affected.** B-04, B-05, B-06.
**What would close it.** An uncertainty budget and per-device κi.

## Topic 4: ringdown, phonon number and TLS saturation

**What the paper does.** Ringdowns at 5×10^2 to 2×10^5 phonons; two single-phonon points (Fig. 1c).
**What standard practice requires.** Loss against phonon number and temperature, since resonant TLS loss saturates [C-004].
**Assessment.** The ringdowns shown are sound and near-exponential. Gap: no single-phonon traces, no power sweep, no line-loss calibration.
**Claims affected.** B-03, B-10, B-11, E-02, E-07.
**What would close it.** T1 against n over five decades with traces.

## Topic 5: controls in the process comparison

**What the paper does.** Eight variants, n = 1 to 16 (Table IV), compared by T1/Te.
**What standard practice requires.** One change per comparison.
**Assessment.** Valuable disclosure of unfavourable variants. Gap: substrate, gap, lift-off and SC1 change together between some variants; T1/Te depends on Te.
**Claims affected.** C-01, C-02, D-07.
**What would close it.** Matched-substrate, matched-gap controls; compare κi.

## Topic 6: literature compilation

**What the paper does.** Tables III, App. E estimate k2eff and M for 18 earlier works.
**What standard practice requires.** Inclusion rule and like-for-like quantities.
**Assessment.** Qi values are consistent with 2π f T1,in for the rows recomputed (refs. 5, 16, 22, 23, 26, 27, 28). Gap: ref. 1 omitted; derived factors in text and captions disagree with the table.
**Claims affected.** D-03, E-02 to E-06.
**What would close it.** Add ref. 1 (marked as optically read), state the selection rule, correct the factors.

## Topic 7: availability

**What the paper does.** Offers CAD files of fixtures in a repository (not opened). No data or code statement.
**Assessment.** Gap: ringdowns, spectra and per-device values are not available.
**Claims affected.** B-02, B-04, C-04.
**What would close it.** Deposit traces and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7; C-04 |
| P-2 | Analysis reproducible | not enough detail to tell | Topics 2, 7 |
| P-3 | Uncertainties stated | departs | B-04; Topic 3 |
| P-4 | Uncertainties propagated | departs | B-05, B-06, E-01 |
| P-5 | Calibration described | departs | B-03 |
| P-6 | Control for effect | departs | C-02, A-06 |
| P-7 | Protection against expectation | not enough detail to tell | C-03 |
| P-8 | Alternatives measured | departs | B-08, B-09 |
| P-9 | Processing described | not enough detail to tell | Topic 2 |
| P-10 | Raw data shown | departs | B-10; Fig. 1b complies |
| P-11 | Robust to choices | departs | B-02 |
| P-12 | Evidence for tier 3 | departs | B-04, D-06; D-01 complies |
| P-13 | Independent lines | departs | B-04, B-06 |
| P-14 | Conclusions matched | departs | D-03, D-04, D-06 |
| P-15 | Beyond limits acknowledged | departs | B-06 |
| P-16 | Consistency | departs | A-06, A-08, E-05 |
| P-17 | Recomputable numbers | departs | A-07, E-03; Table II complies |
| P-18 | Figures match text | complies | B-01; B-10 |
| P-19 | Separate data | complies | Figs. 1b and 11 show distinct data; shared points are the same devices replotted |
| P-20 | Sample numbers | complies | Table IV; chips not stated (C-03) |
| P-21 | Effect sizes | departs | B-07 |
| P-22 | Selection rules | departs | C-03, E-06 |
| P-23 | Scatter fits noise | complies | ringdown scatter grows as signal falls, as error bars indicate |
| P-24 | Power dependence | departs | B-10, B-11; Topic 4 |
| P-25 | Weak-coupling fit shown | departs | B-02 |
| P-26 | Confidence of difference | departs | B-04, B-05 |
| P-27 | Surface treatment verified | departs | A-03, C-02 |
| P-28 | Coherence reported | departs | E-08, D-07 |

## Effect on verdicts

No verdict changed.
