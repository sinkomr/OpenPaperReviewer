# Phase 5: Methods deep-dive

## Topic 1: Growth and structural characterization of IrMn₃

**What the paper does.** Magnetron sputtering at 570 °C on MgO, Ti/Py/Pt at room temperature (p. 3); θ–2θ XRD from 2θ = 30° to 60° showing MgO(200) and IrMn₃(200), a = 0.377 nm (Fig. 1b); XRR thickness calibration on a ~20 nm film (Fig. 1c).

**What standard practice requires.** For a claim that depends on the triangular magnetic structure, evidence of L1₂ chemical order: the (100) and (300) superlattice reflections and an order parameter, because the lattice parameters of ordered and disordered IrMn₃ differ negligibly (0.3772 versus 0.378 nm) and only the ordered phase has the triangular structure [C-007]. In-plane epitaxy (φ scans) and a rocking curve are usual for "epitaxial" claims but optional here.

**Assessment.** Gap. The out-of-plane texture and lattice parameter are sound (A-01, A-02), and the XRR calibration is a good practice for thickness. Chemical order, and hence the non-collinear structure the title relies on, is not shown. Composition, deposition rate and the thickness calibration of the 10 nm films themselves (the XRR sample is ~20 nm) are not given.

**Claims affected.** A-03, F-01.

**What would close it.** An XRD scan including 2θ ≈ 23.6° (IrMn₃ (100)) with the integrated-intensity ratio to (200); composition by EDX or RBS.

## Topic 2: SQUID magnetometry and exchange-bias analysis

**What the paper does.** Loops after ±70 kOe field cooling (Figs. 1d, 2a, 2b), H_EB(T) and H_C(T) from 10 to 390 K (Fig. 2c), and fits of a reduced magnetization 1 − m(T) (Fig. 2d).

**What standard practice requires.** Switching fields with uncertainties; a correction for the superconducting magnet's remanent field when shifts are a few to tens of Oe (unverified judgement, P-31); a stated definition of the plotted magnetization; fit parameters that are fitted, with uncertainties, and physically admissible (critical exponents near 0.37 for the 3D Heisenberg class [C-005]; a Bloch exponent of 3/2 and coefficient ~7.6 × 10⁻⁶ K^{−3/2} for Py [C-006]).

**Assessment.** Gap. Measuring both cooling-field signs and a full temperature series is sound and shows the expected reversal of the bias (A-05) and a monotonic H_EB(T). But: H_C at 10 K is misreported (A-07); the asymmetry between +62 and −29 Oe after ±70 kOe cooling is not discussed; T_B has no uncertainty (A-06); the plotted M(T) is undefined and drops by 86% by 300 K, about twenty times the drop a Py layer's saturation magnetization shows (B-06); the power law uses fixed, non-critical β and T_N and does not fit near 100 K (B-02, B-03); the exponential law's energy has inconsistent units and value (B-04).

**Claims affected.** A-04, A-06, A-07, B-01 to B-07.

**What would close it.** Tabulated H₁, H₂ with errors; a Pd or paramagnetic reference to calibrate the field offset after ±70 kOe; the definition of M(T); fits with free parameters and residuals.

## Topic 3: Device geometry and current density

**What the paper does.** A film with two contacts labelled I_DC and R (Fig. 3a, Fig. 5), currents of 0.05 and 0.1 mA, V–I checks to 0.16 mA (Fig. 3b, 3e insets). Lateral dimensions, patterning, contact spacing and two- versus four-terminal configuration are not stated. The paper says the geometry does not allow a critical current density to be determined (p. 14).

**What standard practice requires.** The current density in the active layer, compared with the ranges at which spin-torque and spin Hall auto-oscillations occur: below 10⁷ A/cm² in nanopillars, 10⁸–10⁹ A/cm² in nanocontacts [C-001]; and a geometry that confines the spin current, since uniform spin-Hall torque on micrometre-sized films did not produce auto-oscillation [C-001].

**Assessment.** Gap. Because the width w is not given, the current density can only be bounded. A calculation, with J = I/(w·t), I = 0.1 mA = 1 × 10⁻⁴ A and t = 16 nm = 1.6 × 10⁻⁶ cm (IrMn₃ + Py; including the 2 nm Ti lowers J by 11%; current sharing between layers changes J in the Py by a factor of order one):

| Width w | J (A/cm²) at 0.1 mA | J/10⁷ A/cm² |
|---|---|---|
| 100 nm | 6.3 × 10⁶ | 0.63 |
| 1 µm | 6.3 × 10⁵ | 0.063 |
| 3 µm | 2.1 × 10⁵ | 0.021 |
| 10 µm | 6.3 × 10⁴ | 6.3 × 10⁻³ |
| 100 µm | 6.3 × 10³ | 6.3 × 10⁻⁴ |
| 1 mm | 6.3 × 10² | 6.3 × 10⁻⁵ |
| 5 mm | 1.3 × 10² | 1.3 × 10⁻⁵ |

The scaling is J ∝ I/w. Reaching 10⁷ A/cm² at 0.1 mA would need w ≈ 60 nm; reaching 10⁸ A/cm² would need w ≈ 6 nm. The result is insensitive to t within the stated layer thicknesses and directly sensitive to w, which is the missing input. Joule power is I²R ≈ (10⁻⁴ A)² × 510 Ω ≈ 5 µW, so heating by the measurement current is negligible in any geometry; a heating-driven difference between 0.05 and 0.1 mA is unlikely. The 2.25 × 10⁻¹³ cm² "sample cross-sectional area" of p. 6, if it were the current cross-section, would make w ≈ 1.4 nm for t = 16 nm, which is not a physical device width; its meaning is unknown (B-04).

**Claims affected.** F-01, F-05, F-06, F-07, F-09, G-04.

**What would close it.** The lateral dimensions and patterning of the measured devices and the measurement configuration, with J stated.

## Topic 4: DC magnetotransport as a detector of oscillations

**What the paper does.** R(H) to 70–85 kOe along [001], [011], [010] and R(angle) at 30–85 kOe, at 10, 75 and 300 K (Figs. 3, 4, 6). The "oscillations" are a ripple in R(H) at 300 K and 0.1 mA (Fig. 6).

**What standard practice requires.** Current-driven magnetization oscillations are detected in the frequency domain (microwave spectrum through GMR, TMR or AMR, with frequency, linewidth and power versus current and field) [C-001, C-002, C-004]. A DC resistance measures only the time average of the oscillating resistance.

**Assessment.** Gap. The three field directions and the angular scans are sound practice and allow the AMR of Py to be identified (C-06) and the field-linear magnon-type MR to be seen (D-03). A field-periodic ripple in the DC resistance is not a signature of magnetization oscillation predicted by any mechanism given in the paper; its size would require a ~17° precession cone across the whole film (F-07), and its constancy from 4 to 70 kOe and across field directions conflicts with the expected threshold and angular dependence of spin-Hall torque (E-04, F-07). The sweep rate, sampling and number of sweeps are not given, so a time-periodic artefact mapped onto field cannot be assessed.

**Claims affected.** E-01, E-02, E-04, F-01, F-04, F-07.

**What would close it.** A spectrum-analyser measurement of the device voltage under DC current; R(H) at several sweep rates (a time-periodic artefact changes its field period with sweep rate, a field-periodic effect does not); R versus time at fixed field.

## Topic 5: Controls and nulls

**What the paper does.** Compares Py and Pt adjacent layers, 10/75/300 K, and 0.05/0.1 mA (on what appear to be different samples). The 10 K data serve as a null for the 300 K oscillation.

**What standard practice requires.** A control in which the claimed effect should be absent: a film without IrMn₃ (MgO/Py/Ti, MgO/Pt/Ti), zero or very low current on the same device, and reversed current polarity, since spin-torque effects are odd in current (P-6, P-27); reversal of the IrMn₃ order by opposite field cooling, which reverses the MSHE but not the NMSHE [C-008].

**Assessment.** Gap. None of these controls is reported. The 10 K null differs from the 300 K data in temperature only, so it cannot separate a spin-torque mechanism from any temperature-dependent artefact.

**Claims affected.** E-02, F-01, F-02, F-05, F-06, F-07, F-08, F-09.

**What would close it.** The four controls listed, on the device of Fig. 6.

## Topic 6: Data processing and fitting

**What the paper does.** Fig. 6 shows offset line traces copying 13–37 kOe sections of each curve, without markers; Fig. 2(d) shows three model curves.

**What standard practice requires.** Each processing step described with its parameters, and raw data alongside processed data for the headline (P-9, P-10).

**Assessment.** Gap, but partly mitigated: the ripple of E-01 is visible in the plotted points themselves, so it does not depend on the undescribed trace processing. The Fig. 2(d) fits are not described beyond their formulas, and two of them use fixed parameters.

**Claims affected.** E-01, E-02, B-03, B-06.

**What would close it.** A statement of what the Fig. 6 traces are, and the fit procedure for Fig. 2(d).

## Topic 7: Consistency between measurements and samples

**What the paper does.** Reports values in the text and figures across Figs. 2–6.

**What standard practice requires.** One value per quantity, matching the figures; the same sample identified across figures (P-16, P-19).

**Assessment.** Gap. ΔR values are assigned to the wrong samples (C-05); H_C at 10 K disagrees with Fig. 2(a) (A-07); Figs. 4(a), 4(b) are described as temperature dependences (D-01); the caption of Fig. 4 gives 0–8.5 kOe for 0–85 kOe axes; the text cites the inset of Fig. 2(b) for the V–I data (C-03). The 300 K resistance of the Py sample is ≈ 570 Ω in Fig. 4 and ≈ 510 Ω in Fig. 6, so these are probably different samples or contact configurations, which matters for F-06. No panel was found to duplicate another (P-19): the noise and fine structure differ between all panels compared.

**Claims affected.** A-07, C-03, C-05, D-01, F-06.

**What would close it.** Corrected values and captions, and sample identifiers for each figure.

## Topic 8: Availability of data and code

**What the paper does.** "Data will be made available on reasonable request." (p. 15). No code.

**What standard practice requires.** The data for the main results in a repository with an identifier (P-1).

**Assessment.** Gap. The raw R(H) sweeps with time stamps and temperature logs would allow the artefact question of Topic 4 to be settled without new measurements.

**Claims affected.** E-01, E-02, F-07.

**What would close it.** Deposit of the raw data of Figs. 2, 4 and 6, with time and temperature columns.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available in repository | departs | Topic 8 |
| P-2 | Analysis reproducible | departs | Topic 6; B-03, B-06 |
| P-3 | Uncertainties stated | departs | A-04, A-06, B-03, B-06; Topic 2 |
| P-4 | Uncertainties propagated to derived values | departs | B-04, B-05 |
| P-5 | Calibration described | not enough detail to tell | A-04; Topic 2 |
| P-6 | Control where effect absent | departs | Topic 5; F-01, F-05 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 5 ("typical", "representative" samples, no selection rule) |
| P-8 | Alternatives tested by measurement | departs | D-02, D-03, E-04, F-07 |
| P-9 | Processing steps described | departs | Topic 6 |
| P-10 | Raw data alongside processed | complies | E-01 (ripple visible in the plotted points) |
| P-11 | Robust to processing choices | complies | E-01 |
| P-12 | Tier-3 evidence excludes ordinary explanations | departs | F-01, F-03, F-04, F-07 |
| P-13 | Independent lines of evidence | departs | A-03, B-01, F-07 |
| P-14 | Conclusions match results | departs | F-02, F-04, F-06 |
| P-15 | Values beyond established limits | departs | B-02, B-06; Topic 3 |
| P-16 | Same samples and values throughout | departs | A-07, C-05, D-01; Topic 7 |
| P-17 | Derived numbers recomputable | departs | B-04 (E inconsistent); complies for A-02, B-05, C-05 ratio |
| P-18 | Figures show what text says | departs | B-06, C-02, D-01 |
| P-19 | Separate panels are different data | complies | Topic 7 |
| P-20 | Number of independent samples stated | departs | E-01, E-02, F-06 |
| P-21 | Effect sizes with uncertainties | departs | E-01, E-02 (sizes read by the review, none given) |
| P-22 | Analysis choices disclosed | departs | B-03 (fixed parameters, no fit range) |
| P-23 | Scatter matches measurement noise | not enough detail to tell | E-02, E-05 |
| P-24 | Time- or frequency-domain detection | departs | Topic 4; F-07 |
| P-25 | Current density stated and adequate | departs | Topic 3 |
| P-26 | Geometry permits auto-oscillation | not enough detail to tell | Topic 3; F-07 |
| P-27 | Current magnitude, polarity, field dependence | departs | F-06, F-07; Topic 5 |
| P-28 | Magnon MR separated from dynamics | departs | D-03 |
| P-29 | Chemical order of IrMn₃ established | departs | A-03; Topic 1 |
| P-30 | Admissible fit parameters | departs | B-02, B-03, B-06 |
| P-31 | Magnet remanent field corrected | not enough detail to tell | A-04, A-05; Topic 2 |

## Effect on verdicts

No verdict changed.
