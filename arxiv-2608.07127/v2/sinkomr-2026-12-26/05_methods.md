# Methods deep-dive

## Topic 1: Film preparation and characterization

**What the paper does.** Reactive sputtering recipe (p. 2); XRR on a companion chip (S1); Tc taken from Ref. 51.

**What standard practice requires.** The recipe and Tc of the film actually used; an XRR model that describes the data [C-002].

**Assessment.** Gap. The recipe disagrees with the one Ref. 51 gives for the film said to be the same batch; the XRR simulation overstates the fringe contrast.

**Claims affected.** A-02, A-03.

**What would close it.** One verified recipe, this film's own Tc, and a refined XRR model.

## Topic 2: String frequencies to stress

**What the paper does.** High-stress form of Eq. (2) applied to mean f1 against 1/l (Fig. 2b), repeated per temperature; per-length values only in S2.

**What standard practice requires.** A fit that has the model's functional form; per-length stress when stress depends on length [C-004].

**Assessment.** Gap, the main one. The fit carries an undisclosed free intercept; its slope exceeds the stress of every length. The full-model cross-check (0.55 GPa) shares the offset, so it is not independent. Fig. 2b and Fig. S2a also use different 70 and 90 µm fundamental frequencies (1.5466/1.1766 against 1.5574/1.1201 MHz), with no statement of which strings entered each.

**Claims affected.** B-01, B-02, B-04, B-07, C-03, D-05.

**What would close it.** σ(l, T) from each length's frequencies, measured effective lengths, and a statement of the strings used.

## Topic 3: Young's modulus from mode pairs

**What the paper does.** Eq. (3) on all pairs, averaged for Δ ≥ 5.

**What standard practice requires.** The same, with geometric uncertainties propagated [C-005].

**Assessment.** Sound. It cancels the stress, so it is untouched by Topic 2; it reproduces from the archived data and agrees between strings. Length, thickness and density errors are not listed. Lengths are nominal.

**Claims affected.** C-01, C-02 (both stand).

**What would close it.** Add the geometric terms.

## Topic 4: Quality factor and dilution analysis

**What the paper does.** Lorentzian fits; means per length; unweighted one-parameter fit of Eq. (5) per temperature.

**What standard practice requires.** Showing that Q(l) follows the dilution form before an intrinsic Q is quoted [C-006].

**Assessment.** Gap, limited. At 13, 80 and 220 K the means agree with Eq. (5) within their spreads, and at 140 K apart from the 20 µm point; at 293 K the data are far flatter than Eq. (5); the fit curve is not shown; the error bar omits the misfit. Numbers of strings per point, drive power and laser power are not given.

**Claims affected.** D-03, D-05, D-09, D-10.

**What would close it.** Fit curves with residuals, an added-loss term or mode-resolved data, and string counts.

## Topic 5: Temperature control and state

**What the paper does.** Cryostat temperature from 293 to about 13 K; light heating stops it going lower.

**What standard practice requires.** An estimate or measurement of sample heating by the probe.

**Assessment.** Gap. String temperature and state are unverified at the low end.

**Claims affected.** A-05.

**What would close it.** A laser-power series.

## Topic 6: Data and code availability

**What the paper does.** Figure data on Zenodo [C-014]; raw data on request; no code.

**What standard practice requires.** Deposited data, and analysis described well enough to repeat.

**Assessment.** Sound for data, which made most of this review's checks possible. The fit intercept is visible only in the archive, not in the text.

**Claims affected.** E-10.

**What would close it.** Raw spectra and the fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and analysis availability | complies | E-10; Topic 6 |
| P-2 | same samples and values | departs | A-03; Topic 2 |
| P-3 | numbers recompute | departs | B-01, D-04 |
| P-4 | figures match text | departs | B-07, D-03 |
| P-5 | cross-check per extraction | departs | Topic 2 |
| P-6 | alternatives tested | departs | A-05, D-09, D-10 |
| P-7 | proportionate, independent evidence | departs | B-04 |
| P-8 | conclusions match results | departs | E-09, C-03 |
| P-9 | processing steps described | departs | B-01 |
| P-10 | robustness to processing | departs | B-04, C-03, D-05 |
| P-11 | number of samples stated | departs | Topic 4 |
| P-12 | scatter fits uncertainties | departs | D-03 |
| P-13 | complete uncertainties | departs | B-04, D-05 |
| P-14 | calibration of T and lengths | not enough detail to tell | A-05, B-01 |
| P-15 | length-resolved stress | departs | B-01 to B-04 |
| P-16 | geometric terms in E error | departs | C-01 |
| P-17 | Q(l) follows dilution | departs | D-03 |
| P-18 | XRR model adequacy | departs | A-02 |

## Effect on verdicts

No verdict changed.
