# Phase 5: Methods deep-dive

Conversions use γµ = 2π × 135.5 MHz/T = 0.0851 µs⁻¹ G⁻¹ = 13.55 kHz/G [C-003].

## Topic 1: Zero-field µSR at a pulsed source: what part of the signal is observed

**What the paper does.** ZF spectra are recorded at ISIS on EMU (Ho) and HIFI (Gd) over 0–12 µs (Fig. 2) and fitted with relaxing components plus a constant. The paper notes once that an oscillation may lie "beyond the time resolution of the ISIS pulse width" (p. 3).

**What standard practice requires.** At a pulsed source the pulse width sets an upper limit on observable precession frequencies [C-001]. A signal that precesses or dephases faster than that is seen only as missing initial asymmetry, so the missing fraction has to be quantified and carried into the interpretation (P-17). In a powder with static fields, one third of the polarization lies along the local field and decays only through dynamics [C-001]; the low-temperature signal has to be read with that in mind (P-18).

**Assessment.** Gap. The data themselves are informative and the paper shows them: the relaxing asymmetry falls from ≈ 20 % to ≈ 4.4–5.4 % in the Ho compound across 10 K (Fig. 3a) and from ≈ 13.7–16.9 % to ≈ 5.0 % in the Gd compound between 15 and 12 K (Fig. 3c). The paper uses this as a sign of ordering (B-03, C-04), which is sound. It does not draw the consequence: below the transition, 73–78 % (Ho) and 64–70 % (Gd) of the signal is outside the window, so neither fit function describes the static field distribution, and what is fitted is the surviving, dynamically relaxing remainder. Statements about "broad" (Ho) or "narrow" (Gd) static field distributions therefore have no observed line shape behind them. The paper's calculated fields, 0.78–1.68 kG (Ho) and 3.2–5.1 kG (Gd), correspond to 10.5–22.7 MHz and 44–69 MHz, which is the paper's own reason to expect no visible precession.

**Claims affected.** B-05, C-03, C-07, D-04, E-04, E-07, F-01.

**What would close it.** ZF measurements at a continuous source with sub-nanosecond resolution for both compounds, giving frequencies, line widths and magnetic volume fractions.

## Topic 2: Fit models, background and comparability of the two compounds

**What the paper does.** Ho: two exponentials plus constant, Eq. (2), with Abg = 0.907 % (ZF), 1.5 % (LF scans) and ≈ 2.4 % (2000 G scan). Gd: exponential plus Gaussian plus constant, Eq. (3), with Abg = 11 %. Fits are made with WiMDA [34]. The fitted curves are shown on the data (Figs. 2, 5, 8a) and parameters are plotted with error bars (Figs. 3, 6, 7, 8). The paper raises the covariance of A1 and A2 itself (p. 8).

**What standard practice requires.** Each processing step described well enough to repeat (P-8); features that survive reasonable changes of the model (P-10); the same model applied to both samples before a difference of line shape is interpreted (P-19, unverified judgement); a control measured the same way as the sample (P-6).

**Assessment.** Gap, with sound elements. Sound: raw spectra with fits are shown for representative temperatures and fields, parameters carry error bars, and the covariance concern is stated openly. Missing: fit range, binning, which parameters were fixed or shared, any χ², any alternative model for either compound. The Gd compound was measured on a different instrument, over 5–50 K instead of 2–100 K, with a background twelve times larger, and with no LF data, so it does not function as a like-for-like control. The three different Abg values for the same Ho sample are not explained (a field-dependent α or background is possible, and would be normal, but is not stated). Above ≈ 50 K the two Ho rates differ by a factor of about three and the amplitudes carry ±1–2.5 %; the one-point anomalies at 46 K (ZF) and 52–55 K (2000 G) have the anticorrelated form that parameter trade-off produces.

**Claims affected.** B-01, B-02, B-07, C-01, C-02, C-07, C-08, C-09, C-10, D-13.

**What would close it.** Global fits with the amplitude ratio fixed, a stretched-exponential fit and the cross-application of Eqs. (2) and (3) to both data sets, each with χ²; an empty-holder measurement on HIFI; both compounds on one instrument.

## Topic 3: Longitudinal-field measurements

**What the paper does.** LF scans on the Ho compound at 5, 10, 30, 50 and 60 K at eight fields from 25 to 3000 G (Figs. 5–7), and a temperature scan at 2000 G from 2 to 60 K (Fig. 8). The instrument is not named. Incomplete recovery of the asymmetry is read as evidence of dynamics and of inhomogeneity.

**What standard practice requires.** A longitudinal field separates static from dynamic relaxation when it is large compared with the internal field: only "in the limit of large BL" is the polarization held [C-001] (P-20).

**Assessment.** Gap. The measurements are a reasonable set and the temperature choices bracket both transitions. The interpretation is the weak point: the largest field is about twice the internal field the paper itself quotes (≈ 1.4–1.5 kG in Table I; 0.78–1.68 kG calculated), and the paper calls 2000 G "comparable to the characteristic internal field" (p. 7). Partial recovery (≈ 4.6 % to ≈ 9.8 % of ≈ 20 % at 5 K) is then expected for static fields. What does indicate dynamics is the microsecond-scale relaxation of the surviving signal in field. No quantitative decoupling model (static Kubo-Toyabe in field, or a powder average for a fixed field magnitude) is fitted. No LF data exist for the Gd compound, although the abstract says ZF and LF measurements reveal the difference between "the two compounds". Text statements about the amplitudes at 5 K, 10 K and in the 2000 G scan do not match Figs. 6a,b and 8b (D-01, D-12).

**Claims affected.** D-01, D-03, D-04, D-11, D-12, D-14, C-08, F-01.

**What would close it.** LF scans to at least 1 T on both compounds, with the recovered initial asymmetry compared against the static decoupling curve.

## Topic 4: Redfield analysis

**What the paper does.** λ2(H) at five temperatures is fitted with Eq. (4), λ(H) = 2γµ²Hloc²τc/[1 + (γµHτc)²], and Table I lists Hloc, τc and ν = 1/τc without uncertainties. λ1 is not analysed because its field dependence is "weak and irregular" (p. 7).

**What standard practice requires.** Fitted parameters that reproduce the fitted curve through the stated equation (P-16, P-22); use of the fast-fluctuation form only where the fluctuation rate is large compared with γµHloc (P-23; the regime is described in C-001, the numerical statement is this review's judgement); uncertainties, especially where one or two points define the roll-off (P-3, P-23).

**Assessment.** Gap, and the most consequential one. Recalculation from Table I:

| T (K) | Hloc (G) | τc (µs) | 1/τc (MHz) | γµHloc (µs⁻¹) | γµHlocτc | λ(0) = 2(γµHloc)²τc (µs⁻¹) | Plateau of fitted curve, Fig. 7 (µs⁻¹, ± 0.02) | λ(0) / plateau | Hloc that reproduces the plateau (G) | H½ = 1/(γµτc) (G) |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 1488.2 | 0.0215 | 46.5 | 126.7 | 2.72 | 690 | 0.60 | 1150 | 44 | 546 |
| 10 | 1412.5 | 0.0125 | 80.0 | 120.3 | 1.50 | 362 | 0.83 | 436 | 68 | 940 |
| 30 | 1102.4 | 0.0061 | 163.9 | 93.9 | 0.57 | 108 | 0.385 | 279 | 66 | 1926 |
| 50 | 842.1 | 0.0055 | 181.8 | 71.7 | 0.39 | 57 | 0.313 | 181 | 63 | 2136 |
| 60 | 781.4 | 0.0053 | 188.7 | 66.5 | 0.35 | 47 | 0.275 | 171 | 60 | 2216 |

Worked example, 5 K: γµHloc = 0.0851 µs⁻¹ G⁻¹ × 1488.2 G = 126.7 µs⁻¹; λ(0) = 2 × (126.7 µs⁻¹)² × 0.0215 µs = 690 µs⁻¹. Inverse: Hloc = √(0.60 µs⁻¹ / (2 × 0.0215 µs)) / 0.0851 µs⁻¹ G⁻¹ = 3.74 µs⁻¹ / 0.0851 µs⁻¹ G⁻¹ = 44 G.

The tabulated ν equals 1/τc, and the tabulated τc is of the size the roll-off of the plotted curves shows: the curves halve at about 900, 1075, 2450, 2400 and 1870 G, against the H½ column above, which agrees within 15–30 % from 10 to 60 K and differs by a factor of 1.65 at 5 K (D-09). The tabulated Hloc is not consistent with the plotted rates by factors of 170–1150 in λ, that is 13–34 in field. The fields that correspond to the plotted rates are 44–68 G (55–75 G with τc taken from the curves) and do not fall with temperature. At 5 and 10 K the tabulated pair would also violate the fast-fluctuation condition (γµHlocτc = 2.7 and 1.5). The roll-off at 30 and 50 K is defined by the 3000 G point alone. The interpretation drawn, that a large Hloc above the ordering temperature shows surviving correlations and that Hloc together with τc shows inhomogeneity, would not follow even from correct numbers (D-08, D-10). Ref. [36] could not be opened [C-009]; none of this depends on it.

**Claims affected.** D-07, D-08, D-09, D-10, E-06, E-07.

**What would close it.** The fit function as coded, γµ as used, parameters with uncertainties that reproduce Fig. 7, more field points above 1 kG, and a fit that allows a distribution of τc compared with the single-τc fit.

## Topic 5: Muon-site and dipolar-field calculation

**What the paper does.** The MEOWN code [35] is used on an 80³ grid with 5000 training iterations, 500 L-BFGS-B and 500 Newton-Raphson steps (p. 9). Two sites are reported for each compound, with one dipolar field per site and per magnetic phase, from moments attributed to Ref. [18] (Ho) and stated without source (Gd).

**What standard practice requires.** Site candidates relaxed together with the lattice and ranked by energy; an unperturbed electrostatic potential is an approximation that "works reasonably well in materials in which atomic displacements don't play a major role in stabilising a diamagnetic muon site" [C-002] (P-24). Validation independent of the data being explained (P-25). Stated and sourced inputs, and fields at all magnetically inequivalent positions (P-26). Comparison with a measured quantity of the same kind (P-27, unverified judgement).

**Assessment.** Gap. The calculation is a reasonable thing to attempt and gives a useful order of magnitude: kilogauss fields, which agrees with a point-dipole estimate (≈ 0.17 T for 5 µB at 3 Å) and with the missing asymmetry. Beyond that: the version of the method that existed when the paper was posted had been benchmarked on MnSi and four fluorides, with a 20 % field error for CoF2, no oxide, and no host-lattice relaxation [C-005]; the later version lists these two ruthenates with this paper as their experimental reference [C-005], so the validation is circular for them. Inputs are not given (structure, moment directions, site energies). The Ho moments are the 8.1 K values of Ref. [18], called saturation moments [C-004]. For Gd no magnetic structure is stated; none has been determined [C-007]; the later version of Ref. [35] shows that the Ho K1 vector was assumed [C-005]; and 7.94 µB is the paramagnetic effective moment, not gS = 7 µB. One field per site is given although K1 and K2 make equivalent positions magnetically inequivalent. The comparisons made are with quantities of a different kind: a fluctuating-field amplitude (E-06) and a Gaussian rate equivalent to 1.5–3 G (E-04). The text calls the fields "electric dipolar fields" (p. 3) and "electronic dipolar field" (p. 9); magnetic dipolar fields of electronic moments are meant.

**Claims affected.** E-01, E-02, E-03, E-04, E-05, E-06, E-07, E-08, E-09.

**What would close it.** Input and output files; a relaxed first-principles check of at least the lowest-energy site; fields at every inequivalent position for the 1.5 K moments; and measured precession frequencies to compare with.

## Topic 6: Samples and characterization

**What the paper does.** One polycrystalline sample of each compound, made by solid-state reaction "as described in Ref. [21]" (p. 2). No characterization is shown.

**What standard practice requires.** The number of independent samples stated (P-28) and evidence that the measured samples are the phase studied, since a magnetic impurity phase or a spread of composition is itself a source of inhomogeneous muon signals (P-7).

**Assessment.** Gap. For a paper whose headline is magnetic inhomogeneity, sample inhomogeneity is the first ordinary alternative, and nothing rules it out for these samples. Earlier work on samples made by the same route reports phase purity within 2 % [C-004]; whether the samples measured here are the same ones is not said. The loss of 73–78 % of the asymmetry does show that the bulk of the Ho sample orders, which limits how much of the signal an impurity could carry.

**Claims affected.** A-01, F-01, C-03.

**What would close it.** Diffraction patterns with refinement, and magnetization or heat capacity, for the two samples measured.

## Topic 7: Uncertainties and statistics

**What the paper does.** Error bars are plotted on fitted amplitudes and rates (Figs. 3, 6, 7, 8). None are given for the ratio in Fig. 4, for Table I, for the transition temperatures or for the calculated fields.

**What standard practice requires.** An uncertainty on each headline quantity and its propagation into derived quantities (P-3, P-4); scatter in keeping with the error bars (P-30).

**Assessment.** Gap for the derived quantities; sound for the primary parameters. Where error bars are shown they look consistent with the point-to-point scatter (for example λ2 in Fig. 7, A1 and A2 in Fig. 3a above 40 K), with the 46 K point the exception discussed under B-07. The quantities that carry the arguments, A1/A2 (C-09, C-10), Hloc and τc (D-07, D-09) and "46 K" (B-07), have none. The fields on p. 9 are quoted to five significant figures from a method whose own benchmark error is 20 % or more.

**Claims affected.** B-07, C-09, C-10, D-07, D-09, E-01, E-06.

**What would close it.** Propagated error bars in Fig. 4, uncertainties in Table I, a stated criterion and uncertainty for each transition temperature, and calculated fields rounded to their real precision.

## Topic 8: Availability of data, code and analysis detail

**What the paper does.** No data-availability statement. Proposal numbers for the two experiments are given in the acknowledgments and as Refs. [47], [48]. The muon-site code is described as protected by a copyright registration (Ref. [35] note), and the later version of Ref. [35] says it is available from the corresponding authors.

**What standard practice requires.** Data and code, or enough detail to repeat the analysis (P-1, P-2).

**Assessment.** Gap. The facility proposal numbers are a useful pointer, since raw data from such experiments are normally archived by the facility under those numbers, but the paper gives no data identifier and does not say so. The analysis cannot be repeated from the paper: fit ranges, fixed parameters and the calculation inputs are missing (Topics 2, 4, 5).

**Claims affected.** None directly; it limits the checking of D-07 and E-01 to what the figures allow.

**What would close it.** Data identifiers for the two experiments, the fit setup files, and the input and output of the site calculation.

## Topic 9: Internal consistency of text, figures and numbers

**What the paper does.** See the individual claims.

**What standard practice requires.** One value per quantity and text that matches the figures (P-15, P-16).

**Assessment.** Gap. (1) TN1 is 46 K in the abstract and a "previously reported transition below 50 K" in the text; Ref. [18] gives ≈ 50 K (A-04). (2) The LF figures are cited in the text one number below their captions throughout pp. 5–8. (3) Which Gd component dominates at low temperature is stated oppositely on pp. 4 and 5 (C-05). (4) The field dependence of A2 at 5 and 10 K and the temperature range of the redistribution at 2000 G are misdescribed (D-01, D-12). (5) The origin of the two Ho components is geometric on p. 9 and not geometric on p. 5 (E-05, C-09). (6) The cause of the Ho–Gd difference is rare-earth anisotropy in the abstract and conclusion and "not just" anisotropy on p. 10 (F-03). (7) Table I does not follow from Eq. (4) (Topic 4). (8) The State column of Table I reads "Spin reorientation" at 30 K, a state for which the paper shows no evidence of its own. (9) Fig. 3a's axis is labelled "asimmetry"; "homogenous" appears for "homogeneous" on p. 9. Separate figures show separate data (P-31): the spectra in Figs. 2a, 5 and 8a differ in noise and detail as independent runs do.

**Claims affected.** A-04, C-05, D-01, D-12, E-05, F-03, D-07.

**What would close it.** A pass through the text against the figures and table.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Code and analysis detail | departs | Topics 5, 8; claim E-01 |
| P-3 | Uncertainty on each quantity | departs | Topic 7; claims B-07, D-07, D-09 |
| P-4 | Uncertainties propagated | departs | Topic 7; claims C-09, C-10, E-06 |
| P-5 | Calibration and background described | not enough detail to tell | Topic 2; claims A-03, C-02 |
| P-6 | Control comparison | departs | Topic 2; claims C-07, C-08 |
| P-7 | Alternatives tested by measurement | departs | Topics 1, 6; claims B-02, B-05, D-04, F-03 |
| P-8 | Processing steps described | departs | Topic 2 |
| P-9 | Unprocessed data shown | complies | Topic 2 (spectra in Figs. 2, 5, 8a) |
| P-10 | Robustness to fit model | departs | Topic 2; claims B-01, C-01, D-13 |
| P-11 | Evidence for broad or tier-3 claims | departs | claims F-02, F-04 |
| P-12 | Independent lines of evidence | departs | claims C-03, E-07, F-01, F-02 |
| P-13 | Conclusions matched to results | departs | claims B-07, D-10, F-01, F-02 |
| P-14 | Values against established limits and own equations | departs | Topic 4; claims D-07, E-04 |
| P-15 | Same values and labels everywhere | departs | Topic 9; claims A-04, C-05, D-01, D-12 |
| P-16 | Numbers that can be recomputed | departs | Topic 4; claim D-07 (ν = 1/τc does recompute) |
| P-17 | Missing asymmetry at a pulsed source | departs | Topic 1; claims B-05, C-03 |
| P-18 | One-third component respected | departs | Topic 1; claims D-04, C-03 |
| P-19 | Model choice justified and common to both | departs | Topic 2; claims C-07, B-02 |
| P-20 | LF large compared with internal field | departs | Topic 3; claim D-03 |
| P-21 | Multi-site against multi-phase tested | departs | claims C-09, C-10, E-05 |
| P-22 | Redfield parameters reproduce the data | departs | Topic 4; claim D-07 |
| P-23 | Redfield validity and uncertainties | departs | Topic 4; claims D-07, D-09 |
| P-24 | Lattice distortion in site calculation | departs | Topic 5; claim E-01 |
| P-25 | Site method validated independently | departs | Topic 5; claims E-01, E-07 |
| P-26 | Inputs of dipolar calculation stated | departs | Topic 5; claims E-02, E-03 |
| P-27 | Like compared with like | departs | Topic 5; claims E-04, E-06 |
| P-28 | Number of independent samples | not enough detail to tell | Topic 6; claim A-01 (one sample each, implied) |
| P-29 | Analysis choices disclosed | complies | claim D-06 (restriction to λ2 disclosed); fit-function choice not discussed, Topic 2 |
| P-30 | Scatter against error bars | complies | Topic 7 |
| P-31 | Separate measurements, separate data | complies | Topic 9 |

## Effect on verdicts

No verdict changed.
