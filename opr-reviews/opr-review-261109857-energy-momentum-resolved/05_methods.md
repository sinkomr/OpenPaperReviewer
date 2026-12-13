# Phase 5: Methods deep-dive

## Topic 1: Coincidence detection and accidental background

**What the paper does.** Two ARTOF analyzers with delay-line detectors, events tagged by laser-pulse index (Methods; SI III A). Same-pulse histogram M0; accidentals from the mean of offsets ±1 (Eqs. 3–5). The time-of-flight window fits inside one period (Supp. Fig. S5a); dead time ≈ 150 ns; offsets l = 1–10 are consistent with a constant mean, χ²red = 0.891 (Supp. Fig. S5b, rechecked in A-08); a six-offset background map is featureless (Supp. Fig. S3). A count-rate model (Eqs. S14–S20) motivates the choice of repetition rate.

**What standard practice requires.** For pair-emission experiments with pulsed sources and ToF analyzers, the delayed-coincidence method is the established way to estimate random coincidences, and the ratio of true to random coincidences is the figure of merit that must be known; true coincidences are demonstrated by their linear, versus quadratic, dependence on primary flux [C-008].

**Assessment.** Sound in its design and in the pulse-independence test, which is clearly described. Gap: the true-to-random ratio, M0, the number of excess coincidences and the acquisition times are not reported for any dataset, and no flux-dependence test is shown. The offset estimate also assumes constant flux per pulse; HHG flux fluctuations would add same-pulse excess proportional to the product of single spectra, which the l ≠ 0 test cannot detect (A-07).

**Claims affected.** A-07, B-01, B-05.

**What would close it.** Report M0, I_acc and their difference in the peak region and in a control region for each dataset; show the excess scaling linearly with flux.

## Topic 2: Energy reference and resolution

**What the paper does.** EF from the nodal Fermi edge in conventional ARPES (p. 3, SI II C); E1, E2 defined relative to it for 2e-ARPES at the same geometry. Resolution "better than 15-meV" (p. 2).

**What standard practice requires.** EF and resolution measured at the analyzer settings used for the data, with uncertainties (T-ARPES item 1, P-24).

**Assessment.** Gap. Single ARPES (kinetic energy ≈ 18 eV) and 2e-ARPES (≈ 7 eV per electron) use different energy ranges; the transfer of the zero and its uncertainty are not given; neither the analyzer resolution at 7 eV nor the photon bandwidth (which broadens E+ but not E−) is given (A-03, A-04).

**Claims affected.** A-03, A-04, B-02, D-03, E-01.

**What would close it.** A Fermi-edge measurement at the 2e settings, the photon bandwidth, and the resulting resolution along E+ and E−.

## Topic 3: The correlation measure P(2) and its processing

**What the paper does.** All 2e-ARPES figures show P(2) = (I(2) − I_acc)²/(I(2) + I_acc + ε) (Eq. 2), normalized; maps are displayed smoothed or interpolated; bins appear to be about 15 meV; ε, bin sizes and smoothing are not stated. The Methods state the analysed features correspond to a positive excess.

**What standard practice requires.** Every processing step described (P-14), unprocessed data shown (P-15), robustness to processing choices (P-16). The theory it is compared with ([33], [C-002]) predicts the pair counting rate, not a squared excess.

**Assessment.** Gap. P(2) is a signal-to-noise-like quantity, close to the square of the excess rate. Consequences: (i) noise produces a positive floor (about 1 against a peak of about 7.5 in Fig. 3c), and bootstrap distributions of a squared quantity are biased upward; (ii) widths of P(2) are narrower than those of the excess rate (×0.64 for a Lorentzian, ×0.71 for a Gaussian), so the Fig. 4 widths are not directly linewidths of pair emission (D-03); (iii) weak features predicted by [33], such as the pair-breaking continuum with onset ≈ 2Δ and the normal-state onset at Δω = 0, are suppressed quadratically relative to the peak, which may explain why neither is seen, but the paper does not discuss them (B-05); (iv) a negative excess would also give positive P(2); the signed excess is not shown. The positive-excess statement is reasonable but should be shown.

**Claims affected.** B-01, B-05, D-01, D-03, C-01.

**What would close it.** Show the signed excess I(2) − I_acc with Poisson errors for Figs. 3c, 3d and 4d,e; state ε, bins and smoothing; repeat the width analysis on the excess.

## Topic 4: Choice of how much data to include

**What the paper does.** Supp. Fig. S4 caption: "For each pixel, the acquisition time t is chosen such that it maximizes P(2), which is our procedure after a measurement." SI III B models a correlated signal decaying with time constant τ.

**What standard practice requires.** Analysis choices that affect the result fixed in advance or fully disclosed (P-8, P-19).

**Assessment.** Gap. If the amount of data included in each dataset was chosen after the fact to maximize P(2), the choice is data-dependent: it favours fluctuations that raise P(2), and if applied separately to 8.5 K and 200 K data (or to each temperature in Fig. 4) it can make comparisons between datasets unequal. The main text does not say whether this was done for the data shown, what t was for each dataset, or whether the maximization was over the whole map or the peak region.

**Claims affected.** B-01, B-03, B-04, D-01.

**What would close it.** State the acquisition time and stopping rule for each dataset; show that the peak and width results hold for the full datasets.

## Topic 5: Temperature series, sample and surface history

**What the paper does.** 2e-ARPES at 8.5, 30, 70 and 200 K; samples cleaved in UHV; a uniform region selected (SI II A). Number of samples, cleaves, measurement order, surface age and pressure are not stated.

**What standard practice requires.** Controls close to the regime of interest (P-7); measurement order, ageing and reproducibility across samples stated (P-40, P-42–P-44).

**Assessment.** Gap. The only above-Tc control is at 200 K, more than twice Tc and above the pseudogap regime; no data between 70 and 200 K; peak amplitudes versus temperature are hidden by normalization (Fig. 4). The SI's own model of signal decay (Eq. S16) makes surface age a relevant variable for both the disappearance at 200 K and the width change. No replication is shown.

**Claims affected.** B-04, B-05, B-06, D-01, F-01, F-03.

**What would close it.** A temperature series through Tc on one cleave, including re-cooling, with un-normalized amplitudes; a repeat on a second crystal.

## Topic 6: Momentum acceptance and the K map

**What the paper does.** Regions 4 and 5 computed from kinematics (Fig. 2a, Supp. Table 1); K map from events within ≈ 75 × 75 meV of the origin (Fig. 3d).

**What standard practice requires.** Intensity-based conclusions checked against geometric and matrix-element effects (T-ARPES item 4, P-26), with uncertainties (P-18).

**Assessment.** Sound kinematics; gap in the analysis. The windows are symmetric about Γ, so the accessible K distribution is centred at K = 0 by construction, and no acceptance normalization, control map or uncertainty is shown (C-02).

**Claims affected.** C-01, C-02, C-03, B-05.

**What would close it.** Acceptance-normalized K distribution and the K map of a control window processed identically.

## Topic 7: Linewidth fits

**What the paper does.** Lorentzian fits to diagonal and anti-diagonal cuts (Fig. 4d,e); FWHM with fit-covariance errors (Fig. 4f).

**What standard practice requires.** Lineshape and background justified; errors matching counting noise; residuals; resolution convolution when widths approach the resolution (T-MODEL-FITTING items 1, 3, 4, 8).

**Assessment.** Gap. No background term although P(2) has a positive floor; no resolution convolution although the 70 K width is at the bin spacing and about at the resolution; fit errors rather than the bootstrap used elsewhere; no residuals; diagonal widths not quoted; the SI V model predicts a squared-Lorentzian profile, not the Lorentzian fitted.

**Claims affected.** D-01, D-02, D-03, E-03.

**What would close it.** Fits with background and resolution convolution on the signed excess, bootstrap errors, residuals, and a table of diagonal and anti-diagonal widths.

## Topic 8: Availability

**What the paper does.** "The data in this manuscript are available from the corresponding author upon reasonable request." SI III D refers to "Supplementary Information Source Data files", which were not supplied with the arXiv version and are not ancillary files. No code statement.

**What standard practice requires.** Data for the main results in an archive with an identifier, and code or a description sufficient to reimplement (C-AVAILABILITY).

**Assessment.** Gap. The coincidence algorithm is described well enough to reimplement except for ε, bins, smoothing and the stopping rule (Topic 4); the data are not public.

**Claims affected.** none directly; limits checks of B-01, D-01.

**What would close it.** Deposit the event lists or the M_l histograms for each dataset and the analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Code or reimplementable analysis | departs | Topic 8; Topic 3 |
| P-3 | One value per quantity | departs | D-03 (12 vs 13.5 meV; 30 K plotted near 33 K) |
| P-4 | Recomputable derived numbers | complies | A-08; A-09 (caption wording) |
| P-5 | Figures show what text says | complies | A-09 caption ambiguous; otherwise figures match |
| P-6 | Separate panels, separate data | complies | Figs. 3a/b, 4a–c visibly different |
| P-7 | Control where effect absent | departs | B-04; Topic 5 (only 200 K) |
| P-8 | Protection against expectation | departs | Topic 4 |
| P-9 | Alternatives tested by measurement | departs | B-04, B-06, C-02, E-02, E-04 |
| P-10 | Evidence matches claim size | departs | B-05, F-01 |
| P-11 | Independent lines of evidence | departs | B-05 (single technique, one dataset series) |
| P-12 | Conclusions no stronger than results | departs | E-02, E-04, F-03, A-05 |
| P-13 | Values beyond established limits | complies | D-03 (70 K width consistent with resolution once squaring is accounted for) |
| P-14 | Every processing step described | departs | Topic 3 |
| P-15 | Unprocessed data shown | departs | Topic 3 |
| P-16 | Robustness to processing | not enough detail to tell | Topic 3; C-02 |
| P-17 | Number of samples stated | departs | Topic 5 |
| P-18 | Effect sizes with uncertainties | departs | B-01 (no counts); C-01 (no K-map errors) |
| P-19 | Analysis choices disclosed | departs | Topic 4 |
| P-20 | Scatter consistent with errors | complies | A-08; Fig. 3c bands |
| P-21 | Uncertainty stated | departs | A-03, A-04, D-02 |
| P-22 | Uncertainty propagated | departs | A-03, B-02 |
| P-23 | Calibration described | departs | Topic 2 |
| P-24 | EF and resolution vs features | departs | Topic 2 |
| P-25 | Surface representative of bulk | complies | A-02 (cleaved Bi-2212, standard) |
| P-26 | Matrix-element/geometry checks | departs | Topic 6 |
| P-27 | Flux independence of peaks | not enough detail to tell | Topic 1 (no flux series shown) |
| P-28 | Smoothed images with raw data | departs | Topic 3 (Figs. 3a,b, S3 smoothed, method not stated) |
| P-29 | Gap-extraction procedure | complies | A-11 (leading-edge fit stated) |
| P-30 | Background measured and subtracted | complies | Topic 1; A-07 |
| P-31 | Correlated false counts | not enough detail to tell | A-07 (flux fluctuations untested) |
| P-32 | Resolution and detector artefacts | departs | A-04; Topic 2 |
| P-33 | Stability over measurement | not enough detail to tell | Topic 5 |
| P-34 | Lineshape model justified | departs | Topic 7 |
| P-35 | Weights match noise | not enough detail to tell | Topic 7 |
| P-36 | Residuals shown | departs | Topic 7 |
| P-37 | Resolution convolution | departs | Topic 7; D-03 |
| P-38 | True-to-random ratio reported | departs | Topic 1 |
| P-39 | Background validated in null region | complies | A-10, Supp. Fig. S3 (qualitative) |
| P-40 | Surface age per dataset | departs | Topic 5 |
| P-41 | Beam-induced surface change | not enough detail to tell | Topic 5 |
| P-42 | Samples measured / showing effect | departs | Topic 5 |
| P-43 | Independent replicates | departs | Topic 5 |
| P-44 | Measurement order and history | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
