# Review of "Voltage-Controlled Dielectric Cavity Magnonics in Epitaxial Fe Films on SrTiO3 Single Crystal Substrates"

| | |
|---|---|
| Paper | arXiv:2611.27837, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a 30 nm epitaxial Fe film on a 0.5 mm SrTiO3 (STO) substrate whose dielectric resonances couple to the Fe ferromagnetic resonance, with coherent or dissipative character depending on which face sits on the waveguide, and tunable by a gate voltage. The core experimental results hold: anticrossings of order 1 GHz are plain in STO-side excitation, Fe-side resonance slopes dip at the cavity frequencies, and a bias of up to 40 V visibly moves the cavity modes and the hybrid spectrum. The quantitative layer on top is weaker. The dissipative rate of 0.2 GHz comes from an interval marked by eye, with no fit or uncertainty; the model's mode spacing disagrees with the gated data; and no change of coupling strength with voltage is measured. No finding is Critical; several headline statements need narrowing.

**In plain language.** A thin iron film on a special insulating crystal lets microwaves trapped in the crystal interact with the magnetic motion of the iron, and a voltage across the crystal shifts the trapped waves. Those effects are visible in the data. Some of the numbers and the claimed agreement with a simple model are not yet established. The voltage is shown to move the frequencies where the interaction happens, not to change how strong it is.

## 2. What the paper establishes

- An oriented epitaxial Fe film with a cubic anisotropy near 32 kJ/m3 and a zero-field resonance in the GHz range (A-01, A-02, A-03).
- Thickness-mode resonances in bare STO, evenly spaced as expected (B-01).
- Coupling of order 0.1-1 GHz (C-01), with clear anticrossings in STO-side excitation (C-06) and g near 0.8 GHz (D-03).
- Fe-side slope minima that line up with independently measured cavity dips (C-04).
- Stronger lines with a Nb overlayer already above its transition (C-09).
- Gate control of the spectrum (E-01, E-02). This review's digitization of Fig. 6e shows the mode spacing growing from about 1.50 GHz at 0 V to 1.85 GHz at ±40 V, symmetrically. That implies a permittivity ratio near 0.66, against 0.69 from the paper's permittivity parameters, which is good support for the stated field-effect origin (E-06).
- Measuring cavity modes at 250 mT, away from resonance, is a useful control of the bare cavity under bias (E-06).
- The hedged outlook on tunability is consistent with the data (F-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The dissipative rate is not determined (D-02)

γ = 0.2 GHz is half of a 0.4 GHz interval marked by eye on one mode (Fig. 5c). The recipe is not derived: with the paper's unequal widths the model's two mode frequencies coincide only at zero detuning, so there is no coalescence interval to halve. At the same mode, Fig. 3d shows the slope suppressed by about 30% over about 1.1-1.3 GHz. The simulation with 0.2 GHz (Fig. 5a, digitized by this review) does show a suppression, deeper and only about 0.5 GHz wide. Its depth depends on the S21 expression, which is not given; the eigenfrequencies alone give about 7% (review calculation). A dissipative rate of order 0.1-1 GHz is plausible; 0.2 GHz is not established as a measured value. Resolution: the input-output expression or code, and fits with uncertainties.

#### I-2: Predominance of dissipative coupling is indicated, not shown (C-05)

The slope is suppressed and the two branches' intensities peak on opposite sides of each cavity mode, which favours a dissipative component. But no coalescence is seen, no complex line shape is fitted, and phase mixing with the cavity background (the paper notes multiple reflections and asymmetric lines) could move the apparent resonance. Fits that include a line-shape phase would separate these.

#### I-3: The model does not reproduce the measured mode frequencies (D-05, E-04, E-05)

At 50 K the STO-side model matches well. At lower temperature the spacings differ: Fe side, about 1.1 against 1.35 GHz at 5 K and 3.2 against 2.7 GHz at 30 K (Fig. S18). In the gated sample the measured spacing at 0 V is 1.50 GHz, while the half-wave model with the bare-STO permittivity gives 2.2 GHz. The black and red lines in Fig. 6e join the nearest dip at each voltage and so jump from one mode to another; their similarity does not show that the model follows the data. What the model does capture is the direction of the shift and the fractional growth of the spacing with bias. Resolution: a permittivity or geometry model for each configuration, compared mode by mode.

#### I-4: Gate control of the coupling strength is not measured (E-07)

The gate moves the cavity frequencies, and with them the places where hybridization occurs. No g or γ is extracted against voltage, the model keeps them constant, and only the Fe-side configuration was gated. The established statement is electrical control of the mode and hybrid-mode frequencies.

## 4. Minor and cosmetic points

- **The coupled-mode equations are misprinted (D-01).** Eq. 3 has g + iγ and g − iγ off the diagonal, whose product is real and gives only level repulsion; Eq. 4 needs g − iγ on both, as in [C-002], and has (κm + κp)/4 inside the root where (κm − κp)/4 belongs. Fig. 5a shows a slope suppression, so the simulation evidently used the dissipative form and the conclusions do not rest on the printed equations.
- **The linewidth excess is not isolated as cavity radiative damping (C-03).** The reference film is on a different substrate, has no structural data, and its 10.4 GHz zero-field resonance implies an anisotropy field of 57-63 mT against 37-40 mT for the main film. The excess is in the zero-frequency intercept, which [C-001] writes as inhomogeneous broadening, separate from the radiative term. No conclusion in the abstract or sec. 6 rests on the attribution.
- **Fig. S21a has wrong traces (E-08).** The "−20 V" and "−30 V" curves are the same data, noise included, and the "−40 V" curve matches the −30 V column of Fig. 6e. The heatmaps hold distinct data, so the conclusions do not rest on this panel.

![Two identical traces labelled with different voltages](figures/s21_minus20_minus30.png)

*The traces labelled −20 V and −30 V are identical, noise included. From Fig. S21a of Reniers et al., arXiv:2611.27837v1; cropped and enlarged.*

- "Nearly 100 MHz/V" (E-03) is the right order (about 80 MHz/V on average by this review's tracking), but 10 V steps do not securely follow a mode.
- Eq. 9 as printed has no temperature variable (B-02).
- Quarter-wave boundaries alone do not halve the mode spacing (B-03).
- The reference film is not shown to be equivalent (B-04), and the 4 mT it is credited with is its 300 K linewidth; at 5-50 K it is 8-9 mT (C-02).
- α = 1.8 × 10⁻³ has no data, fit or uncertainty (B-05); κp and κm are not backed by shown fits (D-04).
- The text says the linewidth decreases on cooling; Fig. 2e shows it increases, and the stated cause is not shown (B-06).
- Low-temperature fading is not by itself evidence of cavity-mediated excitation (C-08); "coupling and damping rates exceed the spacing" holds for damping only (C-07).
- No sheet resistance is measured to support the Nb explanation (C-10).
- The nanoscale-integration benefit is an outlook (F-01).
- Cosmetic: the VSM volume unit is cm³, not m³, and its uncertainty is slightly small (A-04).

## 6. References

The three sources read support their background use. Wang and Hu [C-002] support the coupled-mode formalism but not the form printed in Eq. 3. Yao et al. [C-001] support the existence of cavity-induced radiative damping, not its assignment to an intercept excess. Harder et al. [C-003] define the level-attraction signature, which the paper's data do not reach. The Vendik-Zubko source [C-004] could not be opened, nor were [C-005] and [C-006]; no Major finding rests on them.

## 7. Methods

Growth, magnetometry and bare-cavity characterization are sound. The reference film is weakly characterized. The coupled-mode analysis has no fits or uncertainties. The gate effect is clear, with an off-resonance control, but uses coarse steps and reports no repeat sweep. There is no data or code statement, and the supplement's numbering (S7-S21) does not match the text's (S1-S15).

## 8. What would settle the open questions

1. Corrected Eqs. 3, 4 and 9, with the simulation code.
2. Fits of complex S21 for several modes and both configurations, giving J, Γ and widths with uncertainties.
3. Measured and model mode frequencies, with mode numbers, for each configuration and voltage.
4. Gate sweeps in fine steps with return to zero; g and γ against voltage.
5. Linewidth against frequency and temperature for both films, with XRD and VSM of the reference.
6. A corrected Fig. S21 and deposited data.

Items 1-4 cover the Major findings; item 5 addresses the linewidth point (C-03).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: coupling of order 0.1-1 GHz | established |
| C-05: predominantly dissipative interaction, Fe side | established in part |
| C-06: anticrossings, STO side | established |
| D-02: γ ≈ 0.2 GHz | established in part |
| D-03: substantial coherent coupling, g ≈ 0.8 GHz | established |
| E-01: voltage control of the hybrid spectrum | established |
| E-05: model captures the voltage control | established in part |
| E-06: origin in the STO permittivity | established |
| E-07: electrical control of the coupling | established in part |
| F-02: tunable material of possible use | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Epitaxial quality | 1 | Supported | none | Medium |
| A-02 | Kc from loops | 1 | Supported | none | Medium |
| A-03 | Zero-field FMR | 1 | Supported | none | High |
| A-04 | Sample volume | 1 | Contradicted | Cosmetic | High |
| B-01 | STO thickness modes | 1 | Supported | none | High |
| B-02 | Vendik-Zubko parameters | 1 | Partially Supported | Minor | High |
| B-03 | Quarter-wave modes | 1 | Unsupported | Minor | Medium |
| B-04 | Reference equivalence | 2 | Unsupported | Minor | Medium |
| B-05 | Damping constant | 1 | Unsupported | Minor | High |
| B-06 | Cause of temperature trends | 1 | Contradicted | Minor | High |
| C-01 | 0.1-1 GHz coupling | 2 | Supported | none | High |
| C-02 | Linewidth excess | 2 | Partially Supported | Minor | High |
| C-03 | Radiative damping | 2 | Unsupported | Minor | Medium |
| C-04 | Slope minima at modes | 2 | Supported | none | High |
| C-05 | Dissipative predominance | 2 | Partially Supported | Major | Medium |
| C-06 | Anticrossings | 2 | Supported | none | High |
| C-07 | Rates exceed spacing | 1 | Partially Supported | Minor | Medium |
| C-08 | Fading as evidence | 2 | Unsupported | Minor | Medium |
| C-09 | Nb sharpening above Tc | 1 | Supported | none | Medium |
| C-10 | Sheet resistance cause | 1 | Unsupported | Minor | Medium |
| D-01 | Eq. 4 from Eq. 3 | 1 | Contradicted | Minor | High |
| D-02 | γ ≈ 0.2 GHz | 2 | Partially Supported | Major | Medium |
| D-03 | g ≈ 0.8 GHz | 2 | Supported | none | Medium |
| D-04 | κp, κm | 1 | Unsupported | Minor | High |
| D-05 | Model reproduces features | 2 | Partially Supported | Major | Medium |
| E-01 | Voltage control | 2 | Supported | none | High |
| E-02 | Fixed-frequency response | 2 | Supported | none | Medium |
| E-03 | 100 MHz/V | 2 | Partially Supported | Minor | Medium |
| E-04 | Model reproduces gate trend | 2 | Partially Supported | Major | High |
| E-05 | Model captures control | 2 | Partially Supported | Major | High |
| E-06 | STO permittivity origin | 1 | Supported | none | High |
| E-07 | Control of coupling | 2 | Partially Supported | Major | High |
| E-08 | Fig. S21 traces | 1 | Contradicted | Minor | High |
| F-01 | Nanoscale benefit | 2 | Unsupported | Minor | Medium |
| F-02 | Application outlook | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yao et al., Commun. Phys. 2, 161 (2019), read as arXiv:1902.06795v2 | full_text | confirmed |
| C-002 | Wang and Hu, J. Appl. Phys. 127, 130901 (2020), read as arXiv:2001.00978v2 | full_text | confirmed |
| C-003 | Harder et al., Phys. Rev. Lett. 121, 137203 (2018), read as arXiv:1809.01233v1 | full_text | confirmed |
| C-004 | Vendik and Zubko, Tech. Phys. 42, 278 (1997) | none | unverified |
| C-005 | Kuanr et al., IEEE Trans. Magn. 45, 4015 (2009) | none | unverified |
| C-006 | Cullity and Graham, Introduction to Magnetic Materials (2008) | none | unverified |

## Appendix C: Limits of this review

- [61], [62], [67] were not opened; the intended form of Eq. 9 and the tetragonal/twinned state of STO below about 105 K are recalled, not verified.
- The three sources were read as preprints.
- Values from figures were read or digitized by this review from the PDF's images; uncertainties are reading estimates. The mode spacings and trace comparisons come from that digitization, not from the authors' data.
- The eigenvalue estimate assumes the symmetric matrix, full widths κ as in Eq. 3, and a slope read from the eigenfrequency; the paper's S21 expression is not given, so its simulation was not reproduced.
- Phase 7 checked the three opened sources' records and quotations; no other source was added.
- No raw data or code is available.
