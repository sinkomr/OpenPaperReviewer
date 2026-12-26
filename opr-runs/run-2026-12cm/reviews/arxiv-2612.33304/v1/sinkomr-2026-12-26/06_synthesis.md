# Review of "Enhanced Magnetoelastic Response in the Canted Magnetic State of the Itinerant Magnet Cr2.76Te4"

| | |
|---|---|
| Paper | arXiv:2612.33304v1 |
| Notices on the paper | none found (arXiv abstract page, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Values "read from a figure" carry the reading uncertainty given.

## 1. Summary

The paper reports pump-probe reflectivity on Cr2.76Te4 from 7 to 350 K: three fitted relaxation times, and an oscillatory residual that is read as two acoustic modes shifting in opposite directions. The data show real temperature and fluence effects. The main oscillation slows from about 19 GHz at 7 K to about 11 GHz near 35 K, it redshifts strongly with fluence at 7 K, and the slow time peaks at the Curie temperature. The interpretation goes further than the data. The second, "hardening" mode shifts by one FFT bin and may be background residue; the 12 GHz value at 50 K is not what the paper's own 50 K spectrum shows; the proportionality of the two shorter relaxation times holds only above 80 K, where the fit model also changes; and two data series at 294 K disagree, including in the sign of the pulse extrema. The most important single reason is that the two-mode picture on which the magnetoelastic model rests is not established.

**In plain language.** Short laser pulses were used to shake a magnetic crystal and watch how it settles. The crystal clearly behaves differently when cold. The explanation offered, that two different sound-like vibrations respond to two kinds of magnetism, is not yet shown by these measurements.

## 2. What the paper establishes

- The transition temperatures used are those reported for this composition (A-01).
- A third exponential is needed at 90 K and above but adds nothing at 7 or 80 K (A-02); the three fitted times fall in the stated ranges (B-01), and τ2 turns upward around 65-80 K (B-03).
- The dominant low-temperature oscillation slows with rising fluence at 7 K, seen in both time traces and spectra (D-01), and keeps its shape with fluence at 294 K (D-02).
- The same oscillation slows on warming up to about 35 K (the part of C-02 that stands).
- The slow fitted time has a two-sided maximum at T_C (B-05), and the initial amplitude has features near both transitions (B-07).
- A pulse-extrema measure has a minimum near 55 K (C-07); the spectral ratios 4.5 and 0.75 are reproduced from the plots (C-04); high-frequency weight fades above 80 K while a low-frequency feature persists to 310 K (C-05).
- At 7 K the fitted times grow with fluence in a way the measured temperature dependence does not reproduce (B-10); at 294 K they do not depend on fluence (B-09).
- Methods done well: balanced detection with a stated instrument response and spot sizes, repeated runs, fit error bars, fluence series at two temperatures, and an overlay of both fit models.

## 3. Main problems

### 3.1 Critical

None. Every headline claim stands, as written or in a narrower form.

### 3.2 Major

#### I-1: τ1 and τ2 are not shown to be proportional below 80 K (B-04)

The abstract states nearly proportional temperature dependences without a range. τ2/τ1 is about 10 at 7 K, 16 at 40 K, 15 at 80 K and 10 from 90 K (Fig. 3b). The quoted r = 0.98 falls to about 0.71 for T ≤ 80 K when recomputed from values read off Fig. 3a. Two exponentials are fitted up to 80 K and three from 90 K, and both times step between those points, which raises the overall r. The model choice itself is supported by Fig. S5. A fixed-order refit across 60-130 K would show how much of the step is physical.

#### I-2: The 50 K spectrum has no maximum at the 12 GHz assigned to it (C-02)

Page 12 gives 12 GHz at 50 K. The 50 K spectrum has its high-frequency maximum near 18 ± 2 GHz; its value at 12 GHz lies on the falling flank of the 4 GHz peak. In the time traces the oscillation slows from about 19 GHz at 7 K to about 11-12 GHz at 30-35 K, so the abstract's softening stands up to there. The frequency ratio 0.33 quoted at 50 K depends on the 12 GHz value.

![7 K and 50 K FFT spectra](figures/figS8b_50K_spectrum.png)

*The 50 K (orange) high-frequency maximum sits near 18 GHz; 12 GHz is on the flank of the 4 GHz peak. From Fig. S8(b) of Sahu et al., arXiv:2612.33304v1; cropped.*

#### I-3: The hardening low-frequency mode and the velocity ratio are not established (C-03, C-06)

The shift from 2 to 4 GHz is one FFT bin, at one to two periods per record, in a residual left after subtracting a two-exponential fit. The low-frequency weight is largest at 65-70 K, above T_N. The oscillation softening out of the high-frequency band (I-2) is another source of the same weight. Read as Brillouin modes with the paper's constants, 2 and 4 GHz mean sound velocities of 0.39 and 0.78 km/s against the paper's 3.65 km/s estimate. A longer record and time-domain fits would decide it.

#### I-4: The exchange-striction model does not account for the observations (C-08)

The model (Eqs. S3-S9) has no amplitudes, so it cannot explain a transfer of spectral weight. It assigns modes to magnetic channels without derivation, and reproducing the shifts would need elastic-stiffness changes of a factor 2.8 to 4. If ferromagnetic correlations set the low-frequency value that strongly, it should move on approaching T_C; the peak stays at 4 GHz from 45 to 310 K. A related neutron study attributes opposite-sign magnetostriction to separate phases [C-008].

#### I-5: The sign contrast between 7 and 294 K is not reproduced by the paper's own data (D-03)

At 294 K and 155 µJ/cm², the temperature series gives a pulse-extrema sum of −0.17×10⁻⁶ and the fluence series +0.55×10⁻⁶. At 7 K the two agree. The same two series give τ1 = 1.6 against 0.8 ps and τ2 = 16 against 9 ps at 294 K (A-05, Minor: all lie within the stated ranges). The conditions that differed should be stated.

![Pulse extrema at 294 K in the two series](figures/figS9b_S10b_294K.png)

*Top: temperature series, negative at 294 K. Bottom: fluence series, positive at 155 µJ/cm². From Figs. S9(b) and S10(b) of Sahu et al., arXiv:2612.33304v1; cropped and stacked.*

#### I-6: Attribution to the magnetic state is stronger than the comparisons allow (D-05, E-01, E-02)

7 K and 294 K differ in far more than magnetic state; the single-pulse rise alone is 14 K against 0.4 K, average heating is not estimated, and no field or non-magnetic control is used. No magnetoelastic magnitude is extracted. The pulse-extrema sum is larger at 35-50 K than higher in the FM state, but it and the low-frequency weight are largest at 55-70 K, above the canted regime named in the title. A coupling between magnetism and lattice is plausible; "significant" and "enhanced in the canted state" are not shown.

## 4. Minor and cosmetic points

- B-06: −dM²/dT is negative from about 20 to 70 K, so it is not a heat capacity there, and τ2 shows no matching feature at T_C. The τ3 peak at T_C is unaffected.
- A-03: state the optical constants behind Table TS2 and estimate average heating.
- A-04: the velocity "consistency check" borrows B from CrTe and ν from Cr2Ge2Te6.
- A-06: the source for n ≈ 2.1 appears from its title to be a magneto-optics paper [C-009, unverified]; give n, k and their derivation.
- B-02: the magnetic origin of the τ1 minimum is untested.
- B-08: the assignment of τ2 and τ3 is a hypothesis.
- C-01: above 50 K periodicity is lost, but the residual amplitude is not suppressed.
- D-04: a ΔR/R sign does not fix a strain sign.
- p. 10 says τ2/τ1 falls to 10 "around 10 K" and mirrors τ1 and τ2; Fig. 3b does not show the latter.
- Fig. S10a is not monotonic although the text says "increasingly negative".
- Fig. 5 caption refers to blue dotted lines; they are black.
- τ1 drops from about 1.6 to 1.0 ps between 295 and 300 K, where the heating method changes; the text does not mention it.

## 6. References

Nine cited works read as arXiv copies support their use in full or in part (C-001 to C-008 and C-012), with three caveats: Ref. 37 assigns the two magnetostriction signs to separate phases, Ref. 6's sign statement concerns CrSiTe3, and Ref. 30 (under the name Cr1.38Te2) finds that one lattice constant contracts on cooling while the other two vary non-monotonically. Ref. 49 (refractive index), Ref. 51 (bulk modulus) and the Lobad formula source were not read.

## 7. Methods

Fitting (model order changes mid-series, no goodness measure); residual FFT (window unstated, resolution equal to the low-frequency shift); heating (single pulse only); cross-series consistency (good at 7 K, not at 294 K); controls (none that separates magnetic from thermal causes); availability (no statement). The pump-probe set-up is well described.

## 8. What would settle the open questions

1. Time-domain fits of damped, chirped sinusoids to residuals, with a delay range of 1-2 ns, under both two- and three-exponential backgrounds. **(smallest set, with 2 and 3)**
2. Fixed-order refits from 60 to 130 K with residuals.
3. An account of the 294 K disagreement and a repeat.
4. Fluence series at several temperatures between 7 and 80 K, or pump-probe in a magnetic field.
5. Measured elastic constants or ultrasound velocity across T_N and T_C, and strain-dependent exchange from first principles.
6. Measured specific heat and n, k of the crystal.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: three relaxation times with stated ranges | established |
| B-03: τ2 upturn around 80 K | established |
| B-04: τ1 and τ2 nearly proportional | established in part |
| B-05: slow component enhanced near T_C | established |
| C-02: HFC softens 20 to 12 GHz | established in part |
| C-03: LFC hardens 2 to 4 GHz and gains intensity | established in part |
| C-05: HFC weak above 80 K, LFC persists | established |
| D-01: redshift with fluence at 7 K | established |
| D-02: fluence-independent at 294 K | established |
| E-01: sensitivity to magnetism, significant magnetoelastic coupling | established in part |
| E-02: enhanced response in the canted state (title) | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Magnetic transitions from earlier work | 1 | Supported | none | High |
| A-02 | Two exponentials up to 80 K, three above | 1 | Supported | none | Medium |
| A-03 | Single-pulse temperature rise and negligible heating at 294 K | 1 | Partially Supported | Minor | Medium |
| A-04 | Two velocity estimates agree | 2 | Partially Supported | Minor | High |
| A-05 | Reproducibility of the measurements | 1 | Partially Supported | Minor | High |
| A-06 | Refractive index from reflectivity data | 1 | Cannot Evaluate | Minor | Low |
| B-01 | Three relaxation times and their ranges | 1 | Supported | none | Medium |
| B-02 | τ1 sensitive to the magnetic state | 2 | Partially Supported | Minor | Medium |
| B-03 | Upturn of τ2 around 80 K | 2 | Supported | none | Medium |
| B-04 | τ1 and τ2 nearly proportional | 2 | Partially Supported | Major | Medium |
| B-05 | Slow component resolvable above 80 K and enhanced near T_C | 2 | Supported | none | Medium |
| B-06 | Comparison with −dM²/dT | 2 | Partially Supported | Minor | Medium |
| B-07 | Initial amplitude anomalies | 1 | Supported | none | Medium |
| B-08 | τ2 spin-lattice, τ3 magnetic recovery | 2 | Unsupported | Minor | Medium |
| B-09 | Times independent of fluence at 294 K | 1 | Supported | none | High |
| B-10 | Fluence dependence at 7 K not purely thermal | 2 | Supported | none | Medium |
| C-01 | Oscillations damp above 50 K | 1 | Partially Supported | Minor | High |
| C-02 | High-frequency component softens from 20 to 12 GHz | 2 | Partially Supported | Major | Medium |
| C-03 | Low-frequency component hardens 2 to 4 GHz and grows | 2 | Partially Supported | Major | High |
| C-04 | Spectral intensity ratios | 2 | Supported | none | High |
| C-05 | HFC weak above 80 K, LFC persists | 2 | Supported | none | Medium |
| C-06 | Frequency ratio shows mode-dependent acoustic response | 2 | Unsupported | Major | High |
| C-07 | Pulse extrema minimum near T_N | 2 | Supported | none | Medium |
| C-08 | Exchange-striction model explains the contrasting modes and weight transfer | 2 | Unsupported | Major | High |
| D-01 | Fluence-induced redshift at 7 K | 2 | Supported | none | High |
| D-02 | No fluence dependence of frequency at 294 K | 2 | Supported | none | Medium |
| D-03 | Positive pulse extrema at 294 K, opposite to 7 K | 2 | Contradicted | Major | Medium |
| D-04 | Negative magnetostrictive strain observed at 7 K | 2 | Unsupported | Minor | Medium |
| D-05 | Fluence contrast demonstrates control by the magnetic state | 2 | Partially Supported | Major | Medium |
| E-01 | Sensitivity to magnetic correlations and significant magnetoelastic coupling | 2 | Partially Supported | Major | Medium |
| E-02 | Title: enhanced magnetoelastic response in the canted state | 2 | Partially Supported | Major | Medium |
| E-03 | First ultrafast study of this compound | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Purwar et al., Phys. Rev. Mater. 7, 094204 (2023); read as arXiv:2309.08898v1 | full_text | confirmed |
| C-002 | Purwar et al., Appl. Mater. Today 39, 102328 (2024); read as arXiv:2302.05145v3 | full_text | confirmed |
| C-003 | Anjan Kumar et al., Phys. Rev. B 111, L140414 (2025); read as arXiv:2402.01256v1 | full_text | confirmed |
| C-004 | Fujisawa et al., Phys. Rev. Mater. 4, 114001 (2020); read as arXiv:2008.00381v1 | full_text | confirmed |
| C-005 | Šiškins et al., npj 2D Mater. Appl. 6, 41 (2022); read as arXiv:2104.09614v2 | full_text | confirmed |
| C-006 | Lovinger et al., Phys. Rev. B 102, 085138 (2020); read as arXiv:2009.10222v1 | full_text | confirmed |
| C-007 | Marques et al., Nat. Phys. 21, 1243 (2025); read as arXiv:2505.09611v2 | full_text | confirmed |
| C-008 | Bhartiya et al., Phys. Rev. B 113, 184406 (2026); read as arXiv:2512.06262v2 | full_text | confirmed |
| C-009 | Sato, Aman and Hirai, J. Phys. Colloques 49, C8-213 (1988) | metadata | unverified |
| C-010 | Gusev and Ruello, Appl. Phys. Rev. 5, 031101 (2018); read as arXiv:1806.03452v1 | full_text | confirmed |
| C-011 | Eto et al., J. Alloys Compd. 315, 16 (2001) | metadata | unverified |
| C-012 | Purwar et al., Phys. Scr. 99, 085949 (2024); read as arXiv:2406.16831v1 | full_text | confirmed |
| C-013 | Lobad, Averitt and Taylor, Phys. Rev. B 63, 060410(R) (2001) | metadata | unverified |

## Appendix C: Limits of this review

- Raw data and code are not available; all values from plots were read by eye from 300-350 dpi renders.
- Published versions of the cited works were not opened; arXiv copies were read.
- Refs. 49, 51 and the Lobad paper were not read (hosts refused by the network policy, or no open copy found). Other background references were not opened.
- Ad hoc checklist thresholds other than the Brillouin relation are this review's judgement, without a verified benchmark.
- The heating estimate by this review assumes a thermal conductivity that is not known for this crystal.
