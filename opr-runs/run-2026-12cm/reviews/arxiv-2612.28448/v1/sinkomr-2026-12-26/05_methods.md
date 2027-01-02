# Phase 5: Methods deep-dive

## Topic 1: Sample preparation and characterization

**What the paper does.** Solution synthesis of 12 samples; XRD on all, SEM and size statistics on the 1% samples (Secs. 2.1, 2.2, Figs. 2–4).

**What standard practice requires.** For concentration-dependent transfer, a measurement of the actual dopant content (ad hoc item P-22, unverified judgement).

**Assessment.** Sound for phase and morphology. Gap: no composition measurement; nominal values enter every fit, and the three "10%" samples need effective values of 6.4, 12.2 and 7.5% to be fitted.

**Claims affected.** D-08, E-01, C-07.

**What would close it.** ICP-OES or calibrated EDS on every sample.

## Topic 2: Decay measurement and normalisation

**What the paper does.** 10 K, ns dye-laser excitation of 4G5/2, PMT and oscilloscope; first 30 µs excluded for scatter; 5 µs averaging (Secs. 2.3, 3.2.3).

**What standard practice requires.** Stated baseline, normalisation and time zero, since a model without a free amplitude depends on them (P-9, P-21).

**Assessment.** Good: direct excitation of the emitting level, 10 K, long records, stated end times. Gap: normalisation and baseline are not described; eq. 5 fixes I(0) = 1, while the LiYF4 5% data are 1.03 at 32 µs (Fig. 9a).

**Claims affected.** F-01, C-04, D-08.

**What would close it.** Describe the normalisation; fit an amplitude and an offset per trace; release raw traces.

## Topic 3: Fitting, identifiability and uncertainty

**What the paper does.** Shared C_CR and W_R over 1–5%; s scanned; fit start varied; formal errors quoted (Sec. 3.2.3, Tables 2, 4).

**What standard practice requires.** Variation of analysis choices and weighted residuals [C-006 for identifiability; P-11, P-13, P-14].

**Assessment.** Good: the fit-start test, the continuum comparison and the statement that s is not definitive. Gap: unweighted residuals on a linear scale hide late-time factors of up to 1.6; the normalisation is never varied.

My synthetic test (calculation, not the paper's data): decays for LiYF4 and KY3F10 were generated from eq. 5 at s = 8 with the paper's parameters (1, 2.5, 5%; 20 µs sampling from 32.5 µs; end times as in the paper), multiplied by a common factor and refitted. Assumptions: noise-free, same factor on all traces, unweighted least squares.

| Factor on data | Best s, LiYF4 | Best s, KY3F10 |
|---|---|---|
| 0.9 | 9.0 | 9.0 |
| 1.0 | 8.0 | 8.0 |
| 1.1 | 7.0 | 7.0 |
| 1.2 | 6.0 | 6.5 |

C_CR at the best s changes by about a factor of 3 for a 10% scale error. At fixed s = 6, a 10% error changes C_CR by 20 to 30%. Assuming a concentration 36% above the true value lowers C_CR by 1.8 times (s = 6) and 2.2 times (s = 8). The test shows sensitivity; it does not show that the paper's traces are mis-scaled by any particular amount.

**Claims affected.** C-04, C-05, F-01, D-08.

**What would close it.** Refits with free amplitude and offset, and a table of s and C_CR across these choices.

## Topic 4: The configuration model

**What the paper does.** Exact independent-occupation average (eq. 5); sites to 50 Å; derived lifetimes and efficiencies (eqs. 9–13).

**What standard practice requires.** The model's assumptions stated and its numbers reproducible.

**Assessment.** Sound. The equations are consistent with each other. My independent implementation reproduces the LiYF4 yields (59.5, 12.7, 3.9%), lifetimes, near-site fractions and Fig. 8, and the KY3F10 values read from Fig. 10. Stated omissions: migration, anisotropy, lattice relaxation, clustering.

**Claims affected.** C-02, D-02, E-02, E-03.

**What would close it.** Name the Materials Project entries and release the code.

## Topic 5: Continuum comparison

**What the paper does.** IH and IH plus hopping with the same s scan (Table 4).

**What standard practice requires.** Comparison per host with residuals (P-19).

**Assessment.** Gap in the summary of the result: K2YF5 favours the configuration model clearly. The identical LiYF4 RMS in Tables 2 and 4 (0.007682) should be checked.

**Claims affected.** C-08, C-10.

**What would close it.** Residual plots for the IH fits; scan s beyond 10.

## Topic 6: Controls and availability

**What the paper does.** No undoped or very dilute reference for W_R; one sample per composition; no data or code released.

**What standard practice requires.** A dilute reference to fix the baseline rate (P-7, unverified judgement); shared data and code [checklist card C-AVAILABILITY].

**Assessment.** Gap.

**Claims affected.** F-01, D-08.

**What would close it.** A 0.1% sample per host; repeat syntheses; data and code deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and structures available | departs | Topic 6 |
| P-2 | analysis rewritable | departs (normalisation, weighting, structure ids) | Topic 2 |
| P-3 | same values everywhere | departs (Fig. 5b) | claim A-04 |
| P-4 | numbers recompute | complies where rebuilt | Topic 4 |
| P-5 | figures match text | departs (ranking at 1%) | claim B-03 |
| P-6 | separate panels separate data | complies | claim A-01 |
| P-7 | dilute or null reference | departs | Topic 6 |
| P-8 | alternatives measured | departs (stated as limitations) | claim F-03 |
| P-9 | processing described | departs | Topic 2 |
| P-10 | raw data shown | not enough detail to tell | Topic 2 |
| P-11 | robust to choices | departs for s, C_CR; tested for fit start | claims C-04, E-04 |
| P-12 | independent sample number | departs (one per composition implied) | Topic 6 |
| P-13 | residuals against noise | departs | claims C-03, F-01 |
| P-14 | realistic uncertainties | departs (stated) | claim C-05 |
| P-15 | propagated uncertainty | departs | claim D-09 |
| P-16 | calibration | not enough detail to tell | Topic 2 |
| P-17 | evidence in proportion | partly (Table 3 at s = 6 only) | claim D-08 |
| P-18 | more than one technique | departs (decays only, stated) | Topic 3 |
| P-19 | conclusions match results | departs | claims C-08, F-01 |
| P-20 | values beyond limits | complies (data above 1 is a normalisation matter) | claim F-01 |
| P-21 | time zero and normalisation | departs | Topic 2 |
| P-22 | composition measured | departs | Topic 1 |
| P-23 | s identifiable | complies (paper says it is not) | claim C-09 |
| P-24 | migration tested | not enough detail to tell | claim D-08 |

## Effect on verdicts

No verdict changed.
