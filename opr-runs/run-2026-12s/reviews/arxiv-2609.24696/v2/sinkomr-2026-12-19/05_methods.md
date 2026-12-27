# Phase 5: Methods deep-dive

## Topic 1: Samples, orientation and number of crystals

**What the paper does.** Floating-zone crystals [34], X-ray alignment, cut to (100) and (111) surfaces (Sec. IV, p. 8). No composition check, number of crystals, size, alignment accuracy or statement of which crystal gave which dataset.

**What standard practice requires.** For a measurement whose key result depends on a field angle (the β sites change their shift by about ±0.2 meV at 14 T for ±6°; Topic 2), the orientation accuracy and the sample-to-sample reproducibility are reported (P-16, P-20). No source was needed beyond the checklist.

**Assessment.** Gap. The α line position (insensitive to tilt) does not test the alignment of the β sites.

**Claims affected.** A-01, C-02, C-03.

**What would close it.** Laue or diffraction rocking-curve accuracy, and the [111] series on a second crystal.

## Topic 2: Single-ion CEF and Zeeman expectation (an independent calculation made for this review)

**What the paper does.** It gives Eq. 1–2 and Table I, and overlays "expected" positions (arrows) on Fig. 3c; the calculation itself is not shown.

**What I computed.** Definitions: J = 4 multiplet, Stevens operators O20, O40, O43, O60, O63, O66 in the standard Hutchings/Stevens convention, Table I parameters in µeV, local frame with z along the local ⟨111⟩, H = H_CEF − gJ µB B·J with gJ = 0.8, µB = 0.05788 meV/T, field at angle θ to the local axis (azimuth tested, no effect), no transverse field Δi unless stated. Scripts are in `$HOME/opr-work/S0039/calc/cef.py` (work folder, not part of this output). Results (meV):

| Quantity | Result | Observed or stated |
|---|---|---|
| Zero-field levels | 0, 0 (doublet), 9.23, 56.06 (×2), 82.08, 94.39 (×2), 109.09 | E(1) ≈ 9.2; v1, v2 ≈ 55–57; 82.9 (14 T); 94.2 (14 T); 109.9 (14 T) |
| [100] (θ = 54.74°), G1→G2 at 7 T / 14 T | 1.29 / 2.56 | 2.5 at 14 T (Table II) |
| [100], G1→E(1) at 7 T / 14 T | 9.90 / 10.63 (shift 1.40 at 14 T) | shift ≈ 1.15 ± 0.05 at 14 T (Fig. 1d); my calculation is 0.25 meV high (22 % of the observed shift) |
| [111] α (θ = 0°), G1→E(1) at 7 T / 14 T | 10.35 / 11.46 | 11.3 ± 0.1 at 14 T (Fig. 3c) |
| [111] α, G1→G2 at 14 T | 4.46 | not observed |
| [111] β (θ = 70.53°), G1→E(1) at 7 T / 14 T | 9.64 / 10.12 | observed peak 9.2 ± 0.1 at 14 T; paper's arrow 10.1 |
| [111] β, G1→G2 at 14 T | 1.48 (half-splitting 0.74) | "2ΔωZ about 1.4 meV" (p. 7) |
| β G1→E(1) at 14 T for θ = 64.5, 67.5, 70.5, 73.5, 76.5° | 10.33, 10.23, 10.12, 10.02, 9.91 | 6° tilt of the field from [111]: about ±0.2 meV |
| α G1→E(1) at 14 T for 6° tilt | 11.45 | change about 0.01 meV |
| β G1→E(1) at 14 T for field azimuth 0 to 90° in the local plane | 10.123 to 10.124 | azimuth has no effect |

Magnetization (non-interacting single ions, thermal average over all levels, 2 K, per Pr; α site θ = 0°, β sites θ = 70.53°):

| B (T) | M[100] | M[111] | M[111]/M[100] | α | β |
|---|---|---|---|---|---|
| 1 | 0.786 | 0.717 | 0.912 | 2.006 | 0.287 |
| 2 | 1.273 | 1.053 | 0.827 | 2.623 | 0.529 |
| 3 | 1.494 | 1.214 | 0.812 | 2.737 | 0.706 |
| 5 | 1.622 | 1.365 | 0.842 | 2.761 | 0.900 |
| 7 | 1.653 | 1.427 | 0.863 | 2.765 | 0.981 |
| 14 | 1.710 | 1.510 | 0.883 | 2.777 | 1.087 |

The Ising moment of the ground doublet is gJ⟨Jz⟩ = 2.753 µB (C-001 quotes 2.45 µB for its sample). Against Fig. 4 at 7 T: M[100] = 1.22 ± 0.02, M[111] = 1.17 ± 0.02 µB/Pr.

Eq. 3 reconstruction (`calc/sim.py`): two lines at ωm ± ΔωZ with ωm = 9.3 meV, ΔωZ(B) = 0.72 meV × B/14 T (the β half-splitting, consistent with the 0.74 meV above), natural Γ = 0.7 meV (my assumption; the paper does not state Γ), T = 2 K, populations a_up = 1 − a_down with a_down = e^(−2ΔωZ/kT)/(1 + e^(−2ΔωZ/kT)), exchange rate ωf. "As printed" uses I = Re[aᵀ M⁻¹ a] with the symmetric off-diagonal −ωf/2; "weights not squared" uses Re[aᵀ M⁻¹ 1]; "detailed balance" uses rates k_down→up = ωf a_up and k_up→down = ωf a_down with I = Re[1ᵀ M⁻¹ a].

| B (T) | static (ωf = 0): FWHM, peak | as printed, ωf = 2 meV | weights not squared, ωf = 2 meV | detailed balance, ωf = 2 meV |
|---|---|---|---|---|
| 2 | 0.72, 9.39 | 0.74, 9.31 | 0.71, 9.30 | 0.71, 9.36 |
| 5 | 0.70, 9.56 | 0.87, 9.34 | 0.77, 9.32 | 0.71, 9.53 |
| 8 | 0.70, 9.71 | 1.05, 9.39 | 0.87, 9.34 | 0.70, 9.71 |
| 11 | 0.70, 9.87 | 1.28, 9.45 | 1.04, 9.37 | 0.70, 9.86 |
| 14 | 0.70, 10.02 | 1.55, 9.54 | 1.26, 9.42 | 0.70, 10.02 |

(FWHM and peak in meV.) The sensitivity to my assumptions: Γ and the form of the weights change the numbers; the conclusion that the broadening disappears for detailed-balance rates does not.

**Assessment.** Sound as a check of the paper's expectations. The static β expectation is reproduced independently (10.12 meV against the paper's 10.1), which makes the observed absence of shift a real anomaly of the data against the model, and my [100] E(1) shift is 22 % higher than the observed one, which sets the size of the error on the expectation (about ±0.2 meV for β).

**Claims affected.** A-03, B-01, C-01, C-02, C-05, D-01, D-02, D-05, E-01, E-02.

**What would close it.** The paper showing its own full diagonalization against positions with uncertainties (P-24).

## Topic 3: Raman measurement and sample temperature

**What the paper does.** Unpolarized 532 nm, 400 µW, backscattering, Faraday geometry, PPMS-based insert, LN2-cooled CCD (Sec. IV). Spot size, resolution, integration time, thermometry at the sample and power dependence are not stated.

**What standard practice requires.** A heating check at the lowest temperature (a power series or a thermal-population test) for a result that depends on the occupation of levels.

**Assessment.** Mostly sound with a gap. The 5 K simulation in Fig. 2c,d acts as a thermometer (thermal population of G2), and the high-field β data are insensitive to a few kelvin of heating (upper β level 1.3 % at 4 K); the low-field behaviour is not.

**Claims affected.** A-02, C-02, D-06.

**What would close it.** A power series of the [111] spectra at 14 T and a statement of the sample temperature.

## Topic 4: Data processing and presentation

**What the paper does.** Spectra are shown as χ″(a.u.), offset vertically (Figs. 1b, 2, 3c); no description of the Bose-factor correction, background subtraction or normalization; the peak positions and widths against field are not extracted for [111]; simulations are labelled.

**What standard practice requires.** Each step described and the raw data shown for the key result (P-9, P-10, P-11).

**Assessment.** Gap. The key effect (the β line not moving) is visible by eye in the waterfall plot, where no processing is likely to produce a shift; the width increase ("broaden strongly") is not quantified.

**Claims affected.** C-02, D-04.

**What would close it.** Raw and processed spectra at 0, 7 and 14 T, with fits (position, width, weight and uncertainty) of the α and β lines.

## Topic 5: The exchange (motional-narrowing) line-shape model

**What the paper does.** Eq. 3 (p. 5): two Zeeman-split levels with symmetric exchange ωf/2 off-diagonal, intensities from thermal populations, ωf the only adjustable parameter. Γ, ωm and the weights are not stated; ωf = 2 meV is chosen by eye (Fig. 3e).

**What standard practice requires.** Rates that satisfy detailed balance at the bath temperature, all inputs given, a fit with uncertainty, and a test against temperature (P-26, P-27).

**Assessment.** Gap, and a substantive one: see D-05. By my reconstruction the 14 T, 2 K broadening is produced by the symmetric rates, not by the populations; with detailed balance the line is the static one, for any value of the rate (Phase 7 re-check: extra width at most 0.0004 meV for rates from 0.01 to 10⁴ meV at 14 T and 2 K). Also: "ωm = (ωup − ωdown)/2" on p. 6 should be the sum divided by two, and the sign of ΔωZ in the text and in Eq. 3 should be checked (cosmetic).

**Claims affected.** D-02, D-03, D-04, D-05, D-06, E-02, E-03.

**What would close it.** A model with a stated bath and detailed-balance rates, fitted to the field series at several temperatures.

## Topic 6: Magnetization

**What the paper does.** MPMS at 2 K to 7 T, one curve per direction (Fig. 4), cited as agreeing with [11] and [16].

**What standard practice requires.** A stated sample mass and moment scale, a demagnetization estimate, error bars, and a comparison with an orientation-resolved single-ion expectation before a deficit is attributed to one orientation (P-5, P-28).

**Assessment.** Gap. At 2 K the data are below single-ion expectations in both directions, [100] more than [111] (E-01); the curves end at 7 T while the Raman data reach 14 T.

**Claims affected.** A-04, E-01, E-02.

**What would close it.** The same comparison with a stated calibration, to higher field and lower temperature.

## Topic 7: Statistics, replication and uncertainty

**What the paper does.** No uncertainty on any quantity; no fits to the spectra; no statement of the number of crystals or repeat runs; the Raman series are single datasets.

**What standard practice requires.** Uncertainty on each headline quantity (P-3, P-4, P-20, P-22).

**Assessment.** Gap, softened by the size of the main effect: the β line sits about 0.9 meV (nine times the reading uncertainty) from the static prediction, so the observation does not depend on a statistical test.

**Claims affected.** B-01, C-02, D-03, D-04.

**What would close it.** Fitted peak parameters with uncertainties and a repeat on a second crystal.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** "Data are available from the corresponding author on a reasonable request." The supporting information mentioned on p. 4 was not available.

**What standard practice requires.** A repository or a reason (P-1, P-2 and C-AVAILABILITY).

**Assessment.** Gap. The spectral-weight argument (C-04) is not checkable and the line-shape code is not available.

**Claims affected.** C-03, C-04, D-03.

**What would close it.** Deposit the spectra and the supporting information.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Code or analysis detail | departs | Topics 5, 8; D-03 |
| P-3 | Uncertainty on quantities | departs | Topic 7; B-01, C-02 |
| P-4 | Uncertainty carried through | departs | C-03, C-04 |
| P-5 | Calibration | not enough detail to tell | Topics 3, 6; A-04 |
| P-6 | Control where effect absent | complies | α line and [100] data serve as in-sample controls (C-01, D-07) |
| P-7 | Randomization or blinding | not applicable | single-sample spectroscopy; Topic 7 |
| P-8 | Alternatives tested by measurement | departs | C-05, D-02, D-06 |
| P-9 | Processing steps described | departs | Topic 4 |
| P-10 | Unprocessed data shown | departs | Topic 4 |
| P-11 | Robustness to processing | not enough detail to tell | Topic 4; C-02 |
| P-12 | Evidence proportionate to tier-3 claims | departs | D-02, D-06, E-02 |
| P-13 | Independent lines of evidence | departs | D-02 |
| P-14 | Conclusions matched to results | departs | E-02, E-03 |
| P-15 | Values beyond established limits | departs | D-02 (the rate and field are unusual; the paper acknowledges this) |
| P-16 | Same samples and values everywhere | not enough detail to tell | Topic 1; A-01 |
| P-17 | Numbers recomputable | complies | C-04 arithmetic; "2ΔωZ = 1.4 meV" agrees with my 1.48 |
| P-18 | Figures show what the text says | complies | Figs. 1–4 agree with the text; Fig. 1d line vs markers noted in B-01 |
| P-19 | Separate measurements, separate data | complies | Figs. 1b, 2b, 2c, 3c show different data; Fig. 2b is a zoom of Fig. 1b |
| P-20 | Number of independent samples | departs | Topics 1, 7 |
| P-21 | Effect sizes with uncertainties | departs | Topic 7 |
| P-22 | Analysis choices disclosed | departs | Topic 5; D-04 |
| P-23 | Scatter fits the measurement | complies | spectra show ordinary noise; calculated curves are labelled as simulations |
| P-24 | Full CEF plus Zeeman expected positions | not enough detail to tell | Topic 2; C-01, D-01 |
| P-25 | Sample temperature under illumination | not enough detail to tell | Topic 3; A-02 |
| P-26 | Exchange model detailed balance, inputs, fit | departs | Topic 5; D-05 |
| P-27 | Temperature and angle dependence | departs | D-02, D-06 |
| P-28 | Magnetization vs orientation-resolved expectation | departs | Topic 6; E-01, E-02 |

## Effect on verdicts

No verdict changed.
