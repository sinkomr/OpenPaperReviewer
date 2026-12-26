# Phase 5: Methods

Numbers marked "refit" come from data points digitised from the images embedded in the paper's PDF (see 00_extraction.md) and least-squares fits made for this review, with one nominal error bar per data set.

## Topic 1: Transverse-field muSR and the Gaussian analysis

**What the paper does.** Fits each spectrum with one Gaussian envelope and one frequency, sigma^2 = sigma_s^2 + sigma_n^2 (Eqs. 1-4).

**What standard practice requires.** A statement of signal fractions (sample, holder, non-superconducting part) and fit quality (unverified judgement, P-25).

**Assessment.** Sound for extracting an effective width in a long-lambda powder; lambda follows from Table I by arithmetic. Gap: no volume fraction, holder fraction or chi-squared.

**Claims affected.** B-02, B-04, A-03, C-06.

**What would close it.** Asymmetry budget and superconducting volume fraction for each sample.

## Topic 2: Temperature dependence and its model

**What the paper does.** Fits sigma(T) with a two-fluid T^4 law averaged over a Gaussian spread of Tc (Eqs. 5-7).

**What standard practice requires.** Comparison with microscopic gap forms; the T^4 law has no microscopic basis [C-010].

**Assessment.** Gap. Refit for x = 0.3 (23 points): T^4 with one Tc 41.9/20; BCS dirty s-wave with one Tc 31.2/20 (Tc = 2.93 +/- 0.06 K); T^4 with Tc spread 27.9/19; (1-t^2) 34.9/20; (1-t) 120/20. For x = 0.4 every form gives chi-squared near or below the number of points (20 mT: 5.4 to 7.6 for 10 degrees of freedom). Eq. (7) as printed diverges; the plotted curves match an rms average over Tc.

**Claims affected.** C-02, C-03, C-04, C-05, E-01, E-02.

**What would close it.** Microscopic fits, the corrected equation, and lower noise at x = 0.4.

## Topic 3: Field dependence

**What the paper does.** Subtracts the 4 K width in quadrature (Eq. 8) and compares with Brandt's 1988 interpolation (Eqs. 9-10) at x = 0.3.

**What standard practice requires.** An interpolation valid over the range of b used; Brandt's 2003 results give ranges of validity [C-009].

**Assessment.** The qualitative result (slower fall than vortex overlap with Bc2 = 5.41 T) holds with either form. Gaps: chi-squared about 85/6 with the plotted errors; curve (b) is a linear sum, not Eq. (10); the stated 3 T deviation is too small; fitted Bc2 depends on the formula (about 10 T or about 27 T).

**Claims affected.** D-01 to D-05.

**What would close it.** Stated weights, corrected Eq. (10), repeat points at 2.5 and 3 T, a scan at x = 0.4.

## Topic 4: Samples and characterisation

**What the paper does.** Refers to susceptibility, specific heat and XRD; shows susceptibility only.

**What standard practice requires.** Phase fractions and transport for the batches measured (unverified judgement).

**Assessment.** Gap. The cited structural study reports coexisting cubic and low-symmetry phases for x below about 0.4 [C-002].

**Claims affected.** A-03, B-01, C-03, E-03.

**What would close it.** Low-temperature XRD and resistivity of both batches.

## Topic 5: Disorder estimates

**What the paper does.** Takes resistivity from the literature and converts to a mean free path with an assumed vF (p.4).

**What standard practice requires.** A check of intrinsic resistivity against an independent quantity; for a dirty s-wave superconductor lambda(0) gives one [C-011].

**Assessment.** Gap. lambda^-2 = pi mu0 Delta0 / (hbar rho), Delta0 = 1.764 kB Tc:

| rho (Ohm cm) | lambda (um), Tc = 2.9 K | sigma_s (MHz) |
|---|---|---|
| 1e-4 | 0.62 | 0.28 |
| 3.1e-4 | 1.09 | 0.090 |
| 1e-3 | 1.95 | 0.028 |
| 3e-3 | 3.4 | 0.0093 |
| 1e-2 | 6.2 | 0.0028 |

lambda scales as (rho/Tc)^0.5. The model assumes dirty-limit s-wave pairing with a weak-coupling gap and a superconducting fraction of one, and neglects localisation. The free-electron mean free path from the paper's inputs is 0.16 to 0.66 nm at 1e-3 Ohm cm.

**Claims affected.** E-03, E-06, E-07.

**What would close it.** Intragrain resistivity (optics, or crystals) and Hall density.

## Topic 6: High-pressure comparison

**What the paper does.** Infers a disorder framework from raw resistance curves in one cited study.

**What standard practice requires.** The same quantity, resistivity, in the systems compared (logic).

**Assessment.** Gap. Cell resistances from different runs are not resistivities, and the source's Tc values do not follow the cleanliness ordering proposed at the highest pressures [C-001].

**Claims affected.** F-03, F-05 to F-10.

**What would close it.** Tc, resistivity and structure measured together.

## Topic 7: Availability and uncertainty

**What the paper does.** No data or code statement. Parameter errors are given without a description of how they were obtained.

**What standard practice requires.** Data and analysis detail sufficient to repeat the fits.

**Assessment.** Gap; the two equation discrepancies could only be found by digitising the figures.

**Claims affected.** C-04, D-02, D-03.

**What would close it.** Deposit sigma(T), sigma_s(B) and the fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | claims C-04, D-03 |
| P-3 | Same samples everywhere | departs | claim D-07 |
| P-4 | Numbers recompute | departs | claims D-04, E-06 |
| P-5 | Figures match text | departs | claims D-03, D-04, F-07 |
| P-6 | Separate data differ | complies | Figs. 1-3 show distinct points |
| P-7 | Null comparison | complies | normal-state points, Fig. 2 |
| P-8 | Alternatives tested | departs | claims C-03, E-04 |
| P-9 | Evidence proportional | departs | claims F-09, F-10 |
| P-10 | Independent evidence | departs | claim F-08 |
| P-11 | Conclusions match results | departs | claims E-02, F-09 |
| P-12 | Established limits | not enough detail to tell | claim E-07 |
| P-13 | Processing described | departs | Topics 2, 3 |
| P-14 | Raw data shown | complies | Fig. 1, two temperatures only |
| P-15 | Robust to choices | departs | Topic 2 |
| P-16 | Sample number stated | not enough detail to tell | Topic 4 |
| P-17 | Uncertainties used | complies | Table I |
| P-18 | Choices disclosed | not enough detail to tell | Topic 3 |
| P-19 | Scatter matches errors | departs | claim D-02 |
| P-20 | Uncertainty stated | departs | claim E-06 |
| P-21 | Uncertainty propagated | departs | claim C-06 |
| P-22 | Calibration described | not enough detail to tell | Topic 1 |
| P-23 | Microscopic gap models | departs | Topic 2 |
| P-24 | Field formula valid | departs | Topic 3 |
| P-25 | Volume fraction | departs | Topic 1 |
| P-26 | Mean free path cross-check | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
