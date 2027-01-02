# Review of "Large Photoelasticity in Topological Antiferromagnet Mn3Sn Studied by Coherent Acoustic Phonon"

| | |
|---|---|
| Paper | arXiv:2602.20686v2 (the PDF title reads "Revealed by" where the listing reads "Studied by") |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports pump-probe transmission oscillations in polycrystalline Mn3Sn films, 15–40 nm thick, assigns them to heat-driven coherent acoustic phonons, and extracts a photoelastic coefficient of 23.9(±1.2) − 8.4(±1.4)i at 1030 nm. The observation holds: the oscillations are large, scale with thickness and grow roughly linearly with fluence. The coefficient holds only as an order-of-magnitude, model-dependent value. The main reason is that its error bar comes from restarting a linear fit, while larger effects are left out: an expansion coefficient that does not match its label, a missing geometric term in the optical formula and almost twofold spread between films of equal thickness. The calculated frequencies also behave as if 3 nm had been added to each film thickness, which the text does not say. The attribution of the low-temperature amplitude step to a helical transition, and the suggestion that the strain is large enough to act on the magnetic state, are not established.

**In plain language.** A laser pulse heats a very thin metal-like magnetic film, which then rings like a drumhead, and the ringing changes how much light gets through. That is clearly seen. How strongly the material's optical properties respond to being squeezed is less certain than the quoted number suggests. Some statements about what this means for magnetism go beyond the measurements.

## 2. What the paper establishes

- Damped oscillations in ΔT/T whose frequency falls as the film thickens, with one film above 1% and 20 nm films near 1% (B-01, B-06, B-07).
- Approximately linear growth with fluence up to 3 mJ/cm² in seven films (B-03).
- A thickness-mode picture with loss into the substrate that explains the trends (C-03, C-08, C-06).
- A thermoelastic model with electron-lattice equilibration fast enough to justify a lattice-only treatment (A-03), a viscosity sensitivity test (C-05), and a strain of a few times 10⁻³ (D-01).
- The amplitude is too large for a purely geometric thickness change, for plausible optical constants (D-02).
- The amplitude falls to about 70% on cooling from 300 to 200 K (E-01).
- Supporting statements: sample description (A-01), 1D treatment (A-02), the cited Faraday-rotation result (F-03), and usefulness as a probe of post-pump dynamics (F-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The model agreement rests on an unstated thickness (C-02, C-09)

*Calculation.* With v = 4.41 nm/ps and the stated f = v/2d, the fundamental is 147, 110, 88, 73 and 55 GHz for 15–40 nm. The measured values (Fig. 2d) are 116, 92, 70, 58 and 51 GHz, up to 21% lower. The plotted curve reads 123, 95, 78, 67 and 51 GHz, which is v/[2(d + 3 nm)]. The interface in Fig. 3c,d is near 28 nm for the "25 nm" film. 3 nm is the AlOx cap thickness (S1), but the text never says it was added, and AlOx would not be acoustically equivalent to Mn3Sn. The calculated damping rates are still up to 21% below the measured ones. What would resolve it: state the thicknesses and layers used, with measured film thicknesses, and recompute.

#### I-2: The photoelastic coefficient is less certain than quoted (C-04, D-03, D-04, D-06)

- *Expansion coefficient (C-04).* Eq. (3) needs the volumetric coefficient. β = 3.8×10⁻⁵ K⁻¹ is called linear. Mn3Sn crystals give a linear value of about 1.3–1.6×10⁻⁵ K⁻¹ and volumetric of about 4.2–4.7×10⁻⁵ K⁻¹ [C-002, preprint; read from a figure]. With the latter, strain rises and the coefficient falls by about 1.1–1.25. The cited source [C-008] could not be opened.
- *Optical formula (D-03).* The film phase k0·ñ·d changes by k0(Δñ·d + ñ·Δd). Eq. (4) keeps only the first. The size of the omission, relative to the third term, is |ñ1|/|∂ñ/∂η|, about 4–25% for an assumed |ñ1| of 1–6; ñ1 is not stated.
- *Choice of films (D-04).* The two 25 nm films give 1.33% and 0.72%. The fit uses only the second, with no stated reason.
- *Error bar (D-06).* The fit is linear in Re and Im of the coefficient. Spread over 1000 random starting guesses reflects the optimiser, not the measurement.

What survives: an effective coefficient of order 10–30 in magnitude for these films. What would resolve it: corrected formula and inputs, a direct linear fit per film, propagated uncertainties.

#### I-3: "Several times" and "sensitivity" need narrowing (D-07, D-08, F-04)

The text (p. 10) says several times conventional metals, which the plot bears out for Cr and Ni; the abstract says conventional materials. From Fig. 4b, |∂ñ/∂η| is 25 for Mn3Sn, 19 for GaAs, 7 for Cr, 4 for black phosphorus and 2 for Ni. The ratio to GaAs is about 1.35, not several, and the probe wavelengths differ (410–830 nm against 1030 nm). The comparison values could not be checked against their sources [C-010, C-011, C-012]; [52] has an erratum that was not opened. A large response relative to Cr and Ni is indicated. Its electronic origin is not isolated, and the "quantitative framework" holds at order-of-magnitude level until inputs and code are given. What would resolve it: wavelength-matched comparison and a probe-wavelength dependence.

## 4. Minor and cosmetic points

- E-02 (unsupported): the step near 270 K is not shown to be a helical transition. Fig. 4c uses the 15 nm Mn3.1Sn0.9 film, with no magnetic data. Epitaxial Mn3.10Sn0.90 films transform near 150 K [C-003, preprint], a polycrystalline Mn3.05Sn0.95 film at 260 K [C-004, preprint], and the transition depends strongly on composition [C-007]. The summary conclusions do not rest on it. M(T) or Hall data on that film would settle it.
- F-02 (unsupported): that the strain is large enough to influence the magnetic state is not shown. The ~0.1% comparison is a static in-plane strain with a field, and the same source finds out-of-plane strain negligible [C-001, preprint]. Random grains give some in-plane component, not estimated; no magnetic quantity was measured. The paper hedges and notes that the film is above T_N.
- B-02: only a 25 nm film exceeds 1%, not a "thinner" one.
- B-04: linearity is called unusual and the promised discussion is absent.
- B-05: polarization data not shown.
- C-07: the sinusoidal shape of ΔT/T need not imply frequency-dependent damping, since ΔT/T is not Δd/d.
- C-10, C-11: strain and temperature depend on an unstated absorptance; S3 gives about 500 K, the text 468 K.
- D-05: the 30 nm fit departs after about 20 ps.
- E-03: amplitude above T_N is not the coefficient above T_N.
- E-04: a class property of kagome materials cannot follow from one compound.
- F-01: the strain switching cited also needs a field.
- C-01: the source of E and ν could not be checked.
- A-04 (cosmetic): C_e units should read J m⁻³ K⁻².
- Also: the "solid curve" in Fig. 2d is dashed; Fig. S3 spans 0.1–10 mPa s, wider than the text states.

## 5. Concerns raised at intake

None (standard review).

## 6. References

- Supports: [41].
- Supports in part: [24] (in-plane strain with field), [43] (preparation), [54] (bulk crystals).
- Could not access: [44] (values not in the preprint), [45], [50], [51], [52], [53].

## 7. Methods

The pump-probe measurement and the thickness series are sound, and the viscosity test is a useful check. Gaps are in model inputs (expansion coefficient, thickness, absorptance, optical constants), the optical formula, the uncertainty estimate, magnetic characterization of the films, and availability of code.

## 8. What would settle the open questions

1. Deposit traces, strain calculation and fit code with all inputs, including thicknesses and ñ1 (smallest set for I-1 to I-3, with items 2 and 3).
2. Refit with the displacement term and measured volumetric expansion, film by film, with propagated uncertainties.
3. Explain or remeasure the 25 nm No. 4 film.
4. Probe-wavelength dependence and wavelength-matched comparison values.
5. M(T) or Hall data for sample No. 1.
6. Time-resolved magnetic measurement below T_N.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: oscillations exceed 1% | established |
| B-03: linear in fluence | established |
| C-09: model reproduces frequency and damping | established in part |
| D-06: coefficient 23.9 − 8.4i with ±1.2, ±1.4 | established in part |
| D-07: several times conventional materials | established in part |
| D-08: remarkable sensitivity to lattice distortion | established in part |
| F-04: quantitative framework | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Film samples | 1 | Supported |  | High |
| A-02 | One-dimensional modelling | 1 | Supported |  | High |
| A-03 | Electron-lattice equilibration | 1 | Supported |  | High |
| A-04 | Electron heat capacity | 1 | Partially Supported | Cosmetic | High |
| B-01 | Oscillation above 1% | 1 | Supported |  | High |
| B-02 | Which film exceeds 1% | 1 | Partially Supported | Minor | High |
| B-03 | Linear fluence dependence | 1 | Supported |  | Medium |
| B-04 | Linearity called unusual | 2 | Unsupported | Minor | High |
| B-05 | No probe-polarization dependence | 1 | Cannot Evaluate | Minor | High |
| B-06 | Frequency rises as films thin | 1 | Supported |  | High |
| B-07 | Inverse-thickness scaling | 1 | Supported |  | High |
| C-01 | Sound velocity | 1 | Cannot Evaluate | Minor | Medium |
| C-02 | Standing-wave agreement | 2 | Partially Supported | Major | High |
| C-03 | Quasi-free-free standing wave | 1 | Supported |  | Medium |
| C-04 | Expansion coefficient used | 2 | Contradicted | Major | Medium |
| C-05 | Insensitivity to viscosity | 1 | Supported |  | High |
| C-06 | Odd higher modes | 1 | Supported |  | High |
| C-07 | Cause of the sinusoidal shape | 2 | Unsupported | Minor | Medium |
| C-08 | Damping mainly into substrate | 2 | Supported |  | Medium |
| C-09 | Model reproduces data | 2 | Partially Supported | Major | High |
| C-10 | Peak strain 0.3% | 2 | Partially Supported | Minor | Medium |
| C-11 | Peak temperature above T_N | 2 | Partially Supported | Minor | Medium |
| D-01 | Thickness change of order 1e-3 | 1 | Supported |  | Medium |
| D-02 | Not thickness modulation alone | 2 | Supported |  | Medium |
| D-03 | Detection formula | 2 | Partially Supported | Major | Medium |
| D-04 | One common coefficient | 2 | Partially Supported | Major | High |
| D-05 | Fit quality | 1 | Partially Supported | Minor | High |
| D-06 | Photoelastic coefficient | 2 | Partially Supported | Major | Medium |
| D-07 | Several times conventional materials | 2 | Partially Supported | Major | Medium |
| D-08 | Sensitivity of electronic states | 2 | Partially Supported | Major | Medium |
| E-01 | Amplitude drop on cooling | 1 | Supported |  | High |
| E-02 | Attribution to helical transition | 2 | Unsupported | Minor | Medium |
| E-03 | Not specific to the AFM phase | 2 | Partially Supported | Minor | Medium |
| E-04 | General to kagome materials | 3 | Unsupported | Minor | High |
| F-01 | Static strain switching | 1 | Partially Supported | Minor | High |
| F-02 | Strain large enough for control | 3 | Unsupported | Minor | Medium |
| F-03 | Faraday-rotation precedent | 1 | Supported |  | High |
| F-04 | Quantitative framework | 2 | Partially Supported | Major | Medium |
| F-05 | Probe of post-pump dynamics | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Ikhlas, S. Dasgupta, F. Theuss, T. Higo, S. Kittaka, B. J. Ramshaw, O. Tchernyshyov, C. W. Hicks, S. Nakatsuji, Piezomagnetic switching of the anomalous Hall effect in an antiferromagnet at room temperature, Nature Physics 18, 1086 (2022) | full_text | confirmed |
| C-002 | Q. Meng et al., Magnetostriction, piezomagnetism and domain nucleation in a Kagome antiferromagnet, Nature Communications 15, 6921 (2024) | full_text | confirmed |
| C-003 | K. Gas et al., Magnetic phase diagram of Mn3+xSn1-x epitaxial thin films: Extending the anomalous Hall effect to low temperatures via intrinsic alloying, APL Materials 13, 041105 (2025) | full_text | confirmed |
| C-004 | T. Higo, D. Qu, Y. Li, C. L. Chien, Y. Otani, S. Nakatsuji, Anomalous Hall effect in thin films of the Weyl antiferromagnet Mn3Sn, Applied Physics Letters 113, 202402 (2018) | full_text | confirmed |
| C-005 | T. F. Duan, W. J. Ren, W. L. Liu, S. J. Li, W. Liu, Z. D. Zhang, Magnetic anisotropy of single-crystalline Mn3Sn in triangular and helix-phase states, Applied Physics Letters 107, 082403 (2015) | abstract | confirmed |
| C-006 | T. Matsuda et al., Ultrafast Dynamics of Intrinsic Anomalous Hall Effect in the Topological Antiferromagnet Mn3Sn, Physical Review Letters 130, 126302 (2023) | full_text | confirmed |
| C-007 | M. Ikhlas, K. R. Shirer, P.-Y. Yang, A. P. Mackenzie, S. Nakatsuji, C. W. Hicks, A tunable stress dilatometer and measurement of the thermal expansion under uniaxial stress of Mn3Sn, Applied Physics Letters 117, 233502 (2020) | full_text | confirmed |
| C-008 | Y. Song et al., Opposite Thermal Expansion in Isostructural Noncollinear Antiferromagnetic Compounds of Mn3A (A = Ge and Sn), Chemistry of Materials 30, 6236 (2018) | metadata | unverified |
| C-009 | C. Thomsen, H. T. Grahn, H. J. Maris, J. Tauc, Surface generation and detection of phonons by picosecond light pulses, Physical Review B 34, 4129 (1986) | abstract | corrected |
| C-010 | S. Wu et al., Dichroic Photoelasticity in Black Phosphorus Revealed by Ultrafast Coherent Phonon Dynamics, Journal of Physical Chemistry Letters 12, 5871 (2021) | abstract | confirmed |
| C-011 | T. Saito, O. Matsuda, O. B. Wright, Picosecond acoustic phonon pulse generation in nickel and chromium, Physical Review B 67, 205421 (2003) | abstract | confirmed |
| C-012 | O. Matsuda, T. Tachizaki, T. Fukui, J. J. Baumberg, O. B. Wright, Acoustic phonon generation and detection in GaAs/Al0.3Ga0.7As quantum wells with picosecond laser pulses, Physical Review B 71, 115330 (2005) | abstract | confirmed |
| C-013 | T. Saito, O. Matsuda, O. B. Wright, Erratum: Picosecond acoustic phonon pulse generation in nickel and chromium, Physical Review B 69, 239902 (2004) | metadata | unverified |

## Appendix C: Limits of this review

- The cited source of β [45] was not opened; the check uses later data that replot it, read from a preprint figure.
- Several sources were read only as preprints, and [50]–[54] only as abstracts. Some hosts with open copies were blocked by the session's network policy.
- The published supplement of [44] was not available.
- Raw data and code are not available, so the fit and the strain calculation were not rerun. Plot values carry reading uncertainty.
- The optical-formula finding is this review's derivation; its size depends on optical constants the paper does not give.
- Fused-silica acoustic constants used in C-03 are recalled, not looked up.
- No person has checked this review.
