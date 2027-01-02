# Phase 5: Methods deep-dive

## Topic 1: RIXS with circular polarization on three devices

**What the paper does.** Three wires on one film are measured in one exposure with a line-shaped beam, RCP and LCP incidence, outgoing polarization not analysed, 10.7 meV resolution (pp. 3, 8; ED Fig. 4).

**What standard practice requires.** Exclusion of non-chiral dichroism by symmetry or control [C-010]; comparison with spin-operator selection rules [C-014].

**Assessment.** Sound in design: simultaneous measurement, opposite poling, an unpoled wire and reversal with q_c form a strong control set. Gaps: temperature of the Fig. 3 data, counting statistics, polarization-handedness convention and degree of circular polarization are not stated.

**Claims affected.** B-01, B-05, B-08, C-10.

**What would close it.** State those four items.

## Topic 2: Chirality poling and its verification

**What the paper does.** Current with a 3 T → 0 T sweep; second-harmonic resistivity at 240 K (ED Fig. 3).

**What standard practice requires.** Verification on the measured device, with the sign set by the poling configuration [C-009].

**Assessment.** Sound. The poling current used before the RIXS run and any check on that cool-down are not stated.

**Claims affected.** A-04.

**What would close it.** Report the RIXS-run poling parameters; optionally swap the poling of the two wires.

## Topic 3: Spectral analysis of the dichroism

**What the paper does.** Plots RCP, LCP and their difference; compares by eye with calculated curves offset and scaled in arbitrary units (Fig. 3).

**What standard practice requires.** Where a splitting below or near the line width is quoted, a line-shape fit with uncertainty, as done for CrSb neutron data [C-004].

**Assessment.** Gap. No peak positions, amplitudes or splitting are fitted. For this review the plotted points were extracted from the PDF vector graphics (not the authors' raw data) and checked for self-consistency (CD against RCP − LCP, r ≥ 0.99). Sign-opposite Gaussian fits to the chirality-odd CD are degenerate in shape for splittings from 2 to about 20 meV; intensity gives floors between about 4 and 12 meV depending on how much of the model is assumed (D-03).

**Claims affected.** D-03, C-05, C-06, C-07, B-03.

**What would close it.** A joint fit of both polarizations per θ, with elastic line, resolution and uncertainties.

## Topic 4: Spin-wave model

**What the paper does.** Commensurate Nm = 7 linear spin-wave theory with literature exchange constants and Γ = 10 meV (p. 9; SI III).

**What standard practice requires.** A stated comparison of model and data energies; ordering vector consistent with the sample [C-008].

**Assessment.** The algebra checks out: the plotted curves were reproduced from the SI formulae with the listed constants (for example summed maxima 32.2 and 39.9 meV at θ = 8.8 and 31.7°), and the polarization factors were reproduced numerically. The agreement with data is partial (I-1 in the synthesis). The listed constants minimise the classical energy at about 47° per layer against the imposed 51°.

**Claims affected.** C-01, C-04 to C-07, D-05.

**What would close it.** Fit J1–J3 to the measured energies, or show what renormalisation accounts for the low-θ shift.

## Topic 5: Self-absorption and normalisation

**What the paper does.** Multiplies by 1 + sin θ / sin(150° − θ) with equal absorption coefficients (p. 8).

**What standard practice requires.** A stated correction applied equally or with polarization-dependent coefficients.

**Assessment.** Adequate: a common factor cannot create dichroism. How RCP and LCP spectra were normalised to each other is not stated; the near-zero dichroism of the unpoled wire limits any error from it.

**Claims affected.** A-08.

**What would close it.** State the normalisation.

## Topic 6: Availability

**What the paper does.** States that data and code are on Zenodo, without identifiers (p. 9); the Extended Data link is a placeholder.

**What standard practice requires.** A repository identifier.

**Assessment.** Gap.

**Claims affected.** E-06.

**What would close it.** Publish the DOIs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data locator | departs | E-06 |
| P-2 | Code and analysis detail | not enough detail to tell | E-06; Topic 3 |
| P-3 | Uncertainty on headline quantities | departs | D-03 |
| P-4 | Propagation into derived values | departs | D-03 |
| P-5 | Energy and polarization calibration | not enough detail to tell | C-10; Topic 1 |
| P-6 | Control with effect absent | complies | B-05; B-03, B-06 partial |
| P-7 | Blinding or fixed analysis | not enough detail to tell | Topic 3 |
| P-8 | Alternatives tested | complies | B-08 |
| P-9 | Processing steps described | not enough detail to tell | Topic 5 |
| P-10 | Unprocessed data shown | complies | A-05 |
| P-11 | Robust to processing | complies (difference spectra visible directly) | B-01 |
| P-12 | Evidence against claim size | complies | D-01 |
| P-13 | Independent lines | complies | A-04, B-08 |
| P-14 | Conclusions match results | departs | C-07, E-04 |
| P-15 | Values beyond limits | complies (splitting within model range) | D-03, D-04 |
| P-16 | Same samples and values | complies | 00_extraction §4 |
| P-17 | Recomputable numbers | complies (q and L recomputed) | C-01 |
| P-18 | Figures show what text says | departs | C-05, C-06, B-06 |
| P-19 | Separate measurements, separate data | complies (no repeated traces noticed) | B-01 |
| P-20 | Independent units | departs: one device per chirality, no repeat | B-01 |
| P-21 | Effect sizes with uncertainty | departs | B-03 |
| P-22 | Selection disclosed | not enough detail to tell | Topic 1 |
| P-23 | Scatter against error bars | not enough detail to tell (error-bar method unstated) | Topic 1 |
| P-24 | Line-shape extraction of splitting | departs | D-03 |
| P-25 | Non-chiral dichroism excluded | complies | B-08 |
| P-26 | Selection rules and polarization factors | complies | C-02, C-03 |
| P-27 | Poling verified | complies | A-04 |
| P-28 | Model ordering vector at measurement temperature | departs | C-01 |

## Effect on verdicts

No verdict changed.
