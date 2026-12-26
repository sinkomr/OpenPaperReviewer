# Review of "Terahertz-driven Nonequilibrium Dynamics of Ferromagnetism in the Magnetic Weyl Semimetal Co3Sn2S2"

| | |
|---|---|
| Paper | arXiv:2612.36053v1 (with Supplemental Material) |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper pumps Co3Sn2S2 with intense THz pulses and follows the Kerr rotation. It reports a sub-picosecond component that is largest at low temperature and a slow component that peaks and slows down at the Curie temperature, and it describes the slow one with a time-dependent Ginzburg-Landau model. The two components and the slowing near Tc are established by the data. The reading of the fast signal as demagnetization is only partly established: no magnetization reversal is shown, and one rotation/ellipticity overlay at 5.8 K does not exclude a non-magnetic signal of second order in the field. The stated quadratic field scaling is not shown: low-field points lie well above the curve and there are no error bars. The model reproduces the peaks qualitatively, but its second test uses a rate constant 1.9 times the first, and two figures give 172 K amplitudes that differ 2.5 times.

**In plain language.** A very short, strong terahertz pulse disturbs a magnet, and a laser watches the response. The slow response behaves as expected for a magnet near the temperature where it loses its magnetism. Whether the very fast response is really a change of magnetism has not been fully shown. The computer model matches the general shape, not all the numbers.

## 2. What the paper establishes

- The transient Kerr signal has two parts with different timescales and temperature trends (B-01), and the fast-window signal falls strongly from 5.8 K to Tc (B-06).
- The slow signal peaks sharply at the independently measured Tc (A-01, C-01), and its rise slows toward Tc, visibly in the raw traces (C-02). At 172 K the fitted time is longer at high field (C-03).
- A relaxational model with a constant rate gives slowing of the right order near Tc (D-04), and the static magnetization is well parametrized (D-05). The reviewer reproduced the model curves of Figs. 4(b) and S7 from the stated parameters and the temperature rise of Fig. S5.
- Fluence and pump/probe depths are consistent with expectations (A-02, A-03). No earlier THz-pump Kerr study was found in one search (E-06).
- Done well: dense temperature sampling around Tc, raw traces shown with fits, both rotation and ellipticity measured, and a model specified completely enough to rerun.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The fast signal is not isolated as magnetic (B-03, E-01)

Fig. S1 compares normalized rotation and ellipticity at 5.8 K only. No trace with the field reversed and no pump-polarization dependence is shown. The geometry (pump at 0 degrees, probe at 45 degrees) is the one in which a field-squared optical anisotropy is largest in an isotropic medium; such effects exist under intense THz pulses [C-002, liquids]. The paper's Ref. [27] separated signals by reversing the magnetization before comparing rotation and ellipticity, and found the two can differ even then [C-001]. The persistent plateau after the pulse is probably not an instantaneous field effect, so a magnetic part is plausible; its share of the fast window is unknown. The abstract's further step, to efficient relaxation near the Fermi level despite half-metallicity (E-01), inherits this, gives no demagnetized fraction, and does not probe where the states lie. Full half-metallicity is itself doubtful: the preprint of Ref. [38] reports about 50% polarization [C-004]. Resolution: magnetization-odd signals at +-0.1 T at several temperatures, their pump-polarization dependence, and the static Kerr angle.

#### I-2: The quadratic scaling is not shown, and with it the support for Joule heating (B-04, B-05)

At 77 K the points of Fig. S2(b) lie 3.9, 2.0, 1.9 and 1.5 times above the paper's quadratic curve at E/E0 = 0.14, 0.25, 0.33 and 0.50. Free power-law fits give exponents of 1.3-1.5. A constant offset of about 0.004 mrad would reconcile the points with a square law; none is reported, but the same window average stays at 0.002-0.005 mrad above Tc (Fig. 2(b)), so such a floor is possible. Without error bars the data do not decide. A square law would also not distinguish heating from any other second-order response. Resolution: error bars, baseline, free-exponent fit, and the signal against absorbed energy.

![Field dependence against a quadratic law, and the rise time at 172 K against the model](figures/scaling_and_gamma.png)

*What to look at. Left: low-field points sit above the square-law lines (log axes). Right: the model with the rate constant used for Fig. 4 (dashed) misses the data; the value used for Fig. S7 (solid) follows them. Redrawn by the reviewer from the marker positions of Figs. S2(b), S2(d) and S7 of K. Moncrieffe et al., arXiv:2612.36053v1; the model curves are the reviewer's recalculation.*

#### I-3: The model comparison is weaker than stated (D-01, D-02, D-03)

The main text says the rate constant was treated as temperature-independent. That holds within each calculation, but the supplement uses 4.2e-4 K^-1 ps^-1 for Fig. 4 and 8.1e-4 for the field dependence at 172 K. With the first value the model gives 247-299 ps where 118-175 ps were measured; so Fig. S7 is a refit and not an independent confirmation. In Fig. 4 itself the model gives 299 ps against 184 at 172 K and 141 against 243 at 180 K, and normalized amplitudes above Tc are 3 to 7 times below the data (0.04 against 0.28 at 180 K). Near Tc a 1 K error in base temperature changes the model time by up to a factor of about 1.6, and the paper does not state the local temperature. The qualitative result, peaks in both quantities near Tc from a mean-field-type relaxation, survives. Resolution: one rate constant, a stated temperature offset, sensitivity ranges.

#### I-4: An advantage of THz pumping is asserted, not compared (E-07)

The study shows THz pumping can follow the slow critical dynamics. Its introduction, discussion and conclusion go further and claim an advantage over interband pumping. It contains no near-infrared measurement on the same crystal at matched absorbed energy. For iron, optical and THz pumps gave almost identical magnetization dynamics [C-001]. The clearer critical behaviour may come from the small temperature rise (about 1 K) more than from the photon energy. Resolution: matched-energy NIR and THz runs.

## 4. Minor and cosmetic points

- Fig. 3(b) gives 0.108 mrad and Fig. S2(d) 0.043 mrad for the 400-600 ps average at 172 K and full field, with no reason given (C-04). The rise times agree and no conclusion uses the absolute values, but repeats and an explanation are needed. A local temperature about 2 K different, a different alignment or a plotting slip could each produce it.
- Γ takes two values, both stated in the supplement (D-01).
- The 0.3 ps recovery is partial (about 40% of the peak), unfitted and comparable to the pump duration (B-02).
- Spin-orbit mixing as the channel is a suggestion without a test (E-02).
- The missing magnetization enhancement does not show that photon energy matters: the estimated absorbed THz fluence (about 0.02-0.1 mJ/cm2, using the 510 nm depth) is below the 800 nm fluences where Ref. [16] saw enhancement (E-03) [C-003].
- "Not apparent in previous NIR pump studies" sits uneasily with p. 3, which says slowing was reported under 800 nm (E-04). Ref. [40] was not opened [C-006].
- The 140 K amplitude peak attributed to Ref. [16] could not be checked (E-05); its attribution to half-metallicity is confirmed.
- No rise-time uncertainties; fit start times of 2, 10 and 50 ps by temperature; range end points overlap.
- No data or code statement; number of crystals and laser repetition rate not given.

## 6. References

Ref. [27] supports its uses [C-001]. Ref. [16] supports the attribution and the enhancement; the 140 K value was not checked [C-003]. The preprint of Ref. [38] supports spin-orbit depolarization at about 50%; the quoted 20% lower end is not in the preprint [C-004]. Ref. [23] shows coercive fields far below 0.1 T near 130 K; 5.8 K was not checked [C-005]. Refs. [40] and [41] were confirmed as records only [C-006, C-007].

## 7. Methods

- Magnetic/optical separation: both rotation and ellipticity measured; no field reversal (gap).
- Amplitudes and scaling: raw traces shown; no error bars, an unexplained 172 K difference, no static Kerr reference (gaps).
- Rise-time fitting: fits shown; no uncertainties or start-time test.
- TDGL: fully specified and reproducible; two rate constants, no sensitivity analysis, no magnetic specific heat.
- Local temperature: neglect of diffusion is reasonable; average heating not discussed.
- Availability: growth described; no data or code statement.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Signals at +-0.1 T, odd and even parts, at several temperatures, for both time ranges (I-1).
2. Pump-polarization dependence of the fast signal (I-1).
3. Field dependence with error bars, a measured baseline and a free exponent (I-2).
4. Model with one rate constant, temperature-offset range and residuals (I-3).
5. Matched-energy NIR pumping of the same crystal (I-4).
6. Explanation of the two 172 K amplitudes, with repeats (C-04).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: two components with distinct timescales and temperature trends | established |
| B-03: the fast signal is demagnetization | established in part |
| B-06: fast component largest at low T, vanishing near Tc | established |
| C-01: slow amplitude enhanced at Tc | established |
| C-02: critical slowing down | established |
| D-02: model reproduces amplitude and slowing | established in part |
| E-01: efficient channels near the Fermi level despite half-metallicity | established in part |
| E-07: THz pump-probe as a powerful approach | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Tc = 173 K | 1 | Supported | none | High |
| A-02 | fluence 0.95 mJ/cm2 | 1 | Supported | none | Medium |
| A-03 | penetration depths | 1 | Supported | none | Low |
| B-01 | two components | 2 | Supported | none | High |
| B-02 | 0.3 ps recovery | 2 | Partially Supported | Minor | High |
| B-03 | fast signal is demagnetization | 2 | Partially Supported | Major | Medium |
| B-04 | quadratic scaling | 2 | Unsupported | Major | Medium |
| B-05 | Joule heating | 2 | Unsupported | Major | Medium |
| B-06 | fast component falls with T | 2 | Supported | none | High |
| C-01 | slow amplitude peak | 2 | Supported | none | High |
| C-02 | slowing toward Tc | 2 | Supported | none | Medium |
| C-03 | field dependence of relaxation time | 1 | Supported | none | Medium |
| C-04 | slow-signal amplitudes | 2 | Partially Supported | Minor | High |
| D-01 | one rate constant | 1 | Partially Supported | Minor | High |
| D-02 | model reproduces both | 2 | Partially Supported | Major | High |
| D-03 | model captures field dependence | 2 | Partially Supported | Major | High |
| D-04 | curvature explains slowing | 2 | Supported | none | Medium |
| D-05 | static fit | 1 | Supported | none | High |
| E-01 | efficient channels near E_F | 2 | Partially Supported | Major | Medium |
| E-02 | spin-orbit channel | 2 | Unsupported | Minor | High |
| E-03 | photon energy and enhancement | 2 | Unsupported | Minor | Medium |
| E-04 | not apparent under NIR | 2 | Partially Supported | Minor | Medium |
| E-05 | report of Ref. [16] | 1 | Cannot Evaluate | Minor | Medium |
| E-06 | unexplored under THz | 2 | Supported | none | Low |
| E-07 | powerful approach | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chekhov et al., PRX 11, 041055 | full_text (arXiv v1) | confirmed |
| C-002 | Hoffmann et al., APL 95, 231105 | full_text (arXiv v2) | confirmed |
| C-003 | Lu et al., Nat. Commun. 15, 2410 | full_text (main article; no figures or supplement) | confirmed |
| C-004 | Howlader et al., PRB 102, 104434 | full_text (arXiv v1) | confirmed |
| C-005 | Shen et al., JPCM 35, 045802 | full_text (arXiv v3) | confirmed |
| C-006 | Sun et al., PRB 104, L100301 | metadata | unverified |
| C-007 | Hohenberg and Halperin, RMP 49, 435 | metadata | unverified |

## Appendix C: Limits of this review

- Values from Figs. S2 and S7 and the temperature rise of Fig. S5 were digitized from the PDF graphics; other figure values were read by eye. No raw data exist publicly.
- The main text of Ref. [16] was read, without its figures or supplement (the image host was blocked). Refs. [31], [36], [39] and [40] could not be opened: publisher and repository hosts refused or were blocked. Refs. [52], [53] were not opened, so the literature exponent values were not checked.
- Preprint versions were read for Refs. [23], [27], [38] and Hoffmann et al.
- Record checks of the paper's references used DOIs constructed by the reviewer; four were not checked. Ref. [8] carries a registry correction notice and Ref. [10] a correction, neither read.
- The optical constants behind the penetration depth and temperature rise were not recomputed.
- The symmetry argument about the 45 degree geometry is the reviewer's and was not checked for the trigonal surface.
