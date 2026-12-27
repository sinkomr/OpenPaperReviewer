# Phase 5: Methods deep-dive

## Topic 1: Knight-shift extraction and normal-state subtraction

**What the paper does.** Two-Gaussian fits, correction for nu_Q and theta (p. 6), then Eq. (1) with a normal-state slope (p. 8).

**What standard practice requires.** The subtraction, its fit range and its uncertainty stated, because a superconducting shift of a few hundredths of a percent is compared with a normal-state trend of the same order. Reviewer judgement; theory targets from [C-001].

**Assessment.** Gap in reporting. Slopes and ranges are not given. At 8 T the raw K(0.06 K) - K(0.6 K) is -0.015%, but the shift is flat below TSC (Fig. 2F) and fitted slopes give Delta K near zero or slightly positive (C-03). At 1.2 and 4.5 T the reduction is larger than the correction.

**Claims affected.** C-03, C-04, C-07.

**What would close it.** A table of slopes, ranges and Delta K with propagated errors; K(T) above 0.8 K at 8 and 10 T.

## Topic 2: Two setups and misalignment

**What the paper does.** Setup 1 (theta 1.6 deg) below 7 T, setup 2 (theta 7.3 deg) above (p. S3).

**What standard practice requires.** A change of apparatus should not coincide with the effect, or a same-field overlap should show it does not matter (P-3).

**Assessment.** Gap. Every nonzero Delta K is from setup 1 and every zero from setup 2; no field is measured in both. Delta K is a same-setup difference, so a constant offset cancels, and ac susceptibility shows superconductivity at 8 T, which limits the concern; it is not removed. The normal-state K(As1) also differs between setups (about 2.04% against 1.9%), which the paper assigns to theta estimation (p. 6).

**Claims affected.** C-03, C-04, C-06, B-04, D-05, D-13.

**What would close it.** Measure 6 T (or 8 T) in both setups.

## Topic 3: Magnetic contributions

**What the paper does.** Argues the AFM field cancels or shifts upward at As(1) and that onsets differ (p. 9-10).

**What standard practice requires.** Separating magnetic and superconducting changes of susceptibility when both set in together (P-12; [C-003]).

**Assessment.** The line-position argument is sound (C-09). The onset argument is not (C-10), since TN is about TSC [C-003]. The earlier crystal's reduction without static AFM at 4.5 T [C-002] is the better evidence that AFM is not required, and it also weakens the AFM-coexistence link (D-08).

**Claims affected.** C-10, D-03, D-07, D-08.

**What would close it.** K(T) where TN and TSC differ.

## Topic 4: Fits of split and overlapping lines

**What the paper does.** Three Gaussians at 4.5 T and 1.2 T for the split As(2) plus As(1) (Fig. 2A-B).

**What standard practice requires.** A stated model with constraints, and internal consistency of the centroids with hyperfine couplings (reviewer judgement, P-13).

**Assessment.** Gap, not resolved by the paper. Read from Fig. 2B, the split As(2) peaks at 0.09 and 0.275 MHz have a centroid near 0.18 MHz, about 0.07 MHz (0.2% of 32.8 MHz) below the normal As(2) line at about 0.255 MHz. Scaling the As(1) reduction by the hyperfine ratio 0.27/1.55 would give only about 0.004 MHz. A similar, smaller offset appears at 1.2 T (about 0.01 MHz at 8.7 MHz). The cause may be misassigned intensity, an unmodelled lineshape or a real effect; it bears on the As(1) peak position at 4.5 T, which overlaps.

**Claims affected.** C-02 (confidence), B-04, D-07.

**What would close it.** Show the fit parameters and residuals; fit with the As(2) centre tied to its expected value.

## Topic 5: RF heating

**What the paper does.** Phase-detection tests at 1.2, 4.5, 8.0 T (Fig. S3).

**What standard practice requires.** Verification at each field used (P-11; method as in [C-002]).

**Assessment.** Largely sound and a strength. Gaps: 6 and 10 T untested; electronic temperature at 4.5 T may exceed 0.06 K.

**Claims affected.** C-04, C-11.

**What would close it.** Tests at 6 and 10 T with a temperature calibration.

## Topic 6: Sample, statistics and availability

**What the paper does.** One crystal; error bars without a stated definition; data to be released on publication.

**What standard practice requires.** Stated uncertainty origin and accessible data (P-1, P-2).

**Assessment.** Single-crystal NMR is normal for the field. Uncertainty definitions are not given; data are not yet available. The diamagnetic estimate (C-08) and field calibration with Cu resonances are sound.

**Claims affected.** C-03, C-06, D-02.

**What would close it.** Deposit spectra and fit tables.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis available | departs | Topic 6 |
| P-2 | Uncertainties stated and propagated | departs | C-03, D-02; Topic 6 |
| P-3 | Same-setup control | departs | Topic 2 |
| P-4 | Processing steps described | not enough detail to tell | Topics 1, 4 |
| P-5 | Robust to other subtractions | complies (slopes unstated) | C-03; Topic 1 |
| P-6 | Evidence matches claim size | departs | D-05, D-07, D-13 |
| P-7 | Conclusions no stronger than results | departs | D-13, E-02 |
| P-8 | Consistency across reports | departs | D-09, D-10 |
| P-9 | Differences against uncertainty | departs | C-06, B-09 |
| P-10 | Comparison with parity theory | complies | D-01, D-06, D-11 |
| P-11 | Temperature under RF verified | departs | C-11; Topic 5 |
| P-12 | Magnetic contribution separated | departs | C-10; Topic 3 |
| P-13 | Line decomposition consistent | not enough detail to tell | Topic 4 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changed C-03, D-09 and D-11 and the severity of C-10 (see the verification log).
