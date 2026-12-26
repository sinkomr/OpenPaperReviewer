# Phase 5: Methods

## Topic 1: Widefield NV field imaging

**What the paper does.** 24-line ODMR fit per pixel, 110 nm pixels, about 400 nm resolution, 220 nm blur, bias subtracted (supp. 2.2). Magnetic maps and brightfield images are shown separately.

**What standard practice requires.** Stand-off and position of the sample relative to the sensor shape the measured map [C-006].

**Assessment.** Sound for detecting fields; gap in registration. No outline of a particle appears on any map and the stand-off is not measured. Particle 1's footprint is about 5 × 6 µm (Fig. 1 inset) while the structure in Figs. 2b and S4a spans about 10 µm. How the bias field is estimated is not stated.

**Claims affected.** C-05, A-10, D-04.

**What would close it.** Registered overlays and the bias-removal procedure.

## Topic 2: Thermometry and particle temperature

**What the paper does.** Diamond temperature from zero-field splitting [C-004]; laser-power test (Fig. S2).

**What standard practice requires.** Coefficient applied in its measured range, with a stated reference; the sample temperature established separately from the sensor's.

**Assessment.** The relative thermometry is sound and the heating problem is measured and stated. The reference temperature is assumed, and the particle offset (about 3 K or more) is not corrected, so onsets cannot be compared with ensemble TN.

**Claims affected.** A-05, B-05, B-07, E-04.

**What would close it.** Power series per particle, extrapolated to zero power; a thermally anchored mount.

## Topic 3: Scalar proxies, baseline and axis selection

**What the paper does.** <|B|> over a region, lowest value subtracted, then normalized; one NV axis per particle.

**What standard practice requires.** A noise-floor reference per frame, and one stated selection rule.

**Assessment.** Gap. <|B|> is positive under noise alone, so frame-to-frame noise moves the baseline; this dominates the P3 curve (its maps still show the transition, claim B-02). Fig. 2d picks the axis of "highest SNR" and Fig. S10 the axis of "greatest change"; the legends differ for P1, P2 and P5, so S10 is not the unnormalized version of Fig. 2d that the Fig. 2 caption refers to. Off-particle background subtraction is used in supp. 3 but not for the transition curves.

**Claims affected.** B-02, B-05, B-06.

**What would close it.** Off-particle subtraction per frame, all four axes, and the full vector magnitude.

## Topic 4: Repeated-cooldown analysis

**What the paper does.** 40 maps of P1, PCA (supp. 4).

**What standard practice requires.** Comparison with a null of unrelated patterns; a per-feature sign count (unverified judgement).

**Assessment.** Data are strong; analysis is incomplete. No null and no sign count are given. My recovery of the maps supplies both and favours recurrence and random sign, with a weak static component. PCA weights are centred and cannot show sign randomness.

**Claims affected.** C-02, C-03, C-04.

**What would close it.** Mean map, null comparison and sign table from the raw maps.

## Topic 5: Ensemble characterization and impurity controls

**What the paper does.** SQUID, XRD, Yb photoluminescence on the same synthesis (supp. 5).

**What standard practice requires.** For a ferromagnetic impurity, isothermal M(H) above TN, and a sensor-only control for contamination.

**Assessment.** The same-batch ensemble data are good practice. No M(H), no elemental analysis and no bare-diamond control.

**Claims affected.** D-04, D-05, D-06.

**What would close it.** M(H) at 300–350 K; elemental mapping; a survey of bare diamond.

## Topic 6: Sampling and availability

**What the paper does.** Eighteen particles; classification 4 / 9 / 5; no data or code statement.

**What standard practice requires.** Selection rule, classification criterion, data deposit.

**Assessment.** Gap. No selection rule or threshold is stated; full sweeps cover five of the nine static particles; data for the four silent particles are not shown.

**Claims affected.** B-02, D-01.

**What would close it.** A table of all eighteen particles with size, temperatures and class, and deposited maps.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Code and analysis detail | not enough detail to tell | Topics 1, 4 |
| P-3 | Same values and labels | departs | claims A-03, C-08; Topic 3 |
| P-4 | Recomputed numbers | departs | claim A-07 (others reproduce) |
| P-5 | Figures match text | departs | claim C-06 |
| P-6 | Separate data differ | complies | no repeated map found; max correlation 0.65 among the 40 |
| P-7 | Controls present | complies | claims B-01, B-08; gap in D-04 |
| P-8 | Blinding or pre-set analysis | not enough detail to tell | Topic 6 |
| P-9 | Alternatives measured | departs | claim C-05 |
| P-10 | Exceptional claims | not applicable | none is tier 3 |
| P-11 | Independent evidence | departs | claims B-04, E-03 |
| P-12 | Conclusions match results | departs | claims B-08, E-04 |
| P-13 | Established limits | complies | fields are well below µ0M |
| P-14 | Processing described | not enough detail to tell | Topics 1, 3 |
| P-15 | Unprocessed data | departs | one ODMR spectrum only |
| P-16 | Robust to processing | departs | Topic 3 |
| P-17 | Independent units stated | complies | gaps in B-08, D-01 |
| P-18 | Uncertainties on effects | departs | claim B-05 |
| P-19 | Selection disclosed | departs | Topic 3, 6 |
| P-20 | Scatter fits noise | complies | P3 scatter is noise-sized, claim B-02 |
| P-21 | Uncertainty stated | departs | claims A-02, B-05 |
| P-22 | Uncertainty propagated | departs | claim B-05 |
| P-23 | Calibration described | complies | gap in A-05 |
| P-24 | Registration and stand-off | departs | Topic 1 |
| P-25 | ZFS coefficient conditions | complies | claim A-05 |
| P-26 | Sample temperature | departs | Topic 2 |
| P-27 | Null for recurrence | departs | claim C-03 |
| P-28 | Sign tally | departs | claim C-04 |

## Effect on verdicts

No verdict changed in Phase 5.
