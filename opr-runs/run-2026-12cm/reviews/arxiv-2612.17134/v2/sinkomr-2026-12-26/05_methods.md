# Phase 5: Methods

## Topic 1: THz measurement and inversion

**What the paper does.** Films of about 10 nm on both faces of a 0.4 mm sapphire substrate; complex transmission inverted with full Fresnel expressions for σ1 and ε' (p. 3, p. 8).

**What standard practice requires.** σ1 with its uncertainty, the substrate and thickness inputs, and the number of samples.

**Assessment.** Sound in design: the etalon raises sensitivity and the spectra in Fig. S1 show the gap clearly. Gap: no uncertainties; the two films are assumed identical without a test; the two spectrometers are not identified; Fig. 4 extends past the stated 60 cm^-1.

**Claims affected.** C-01, C-02, C-05.

**What would close it.** Error bars on σ1, instrument ranges, and a single-film control or evidence that both films have the same gap.

## Topic 2: Frequency scale, normalization and fit

**What the paper does.** Plots data and model against ω/Δ0, fits V_u, V_c, ξ_V and a normalization (Fig. 4 caption).

**What standard practice requires.** Fit range, objective function, parameter uncertainties and correlations, and sensitivity curves.

**Assessment.** Gap. The scale Δ0 = 17.45 cm^-1 recovered here equals half the Zimmermann onset of Fig. S1(a), so the threshold is inherited from a homogeneous-gap fit. No objective function, uncertainty or parameter variation is given. The band drawn is the spread over realizations.

**Claims affected.** E-01 to E-07, F-03.

**What would close it.** A χ² map over (V_c/V_u, ξ_V/ξ0) with the fit range and the standard error of the realization mean.

## Topic 3: BdG model and optical response

**What the paper does.** Self-consistent BdG, Eq. (1), t = 1, n = 0.5, U = 2, Fourier-filtered Gaussian potential (pp. 1-2).

**What standard practice requires.** The conductivity formula, whether vertex (collective-mode) corrections are included, and the broadening of the discrete spectrum [C-001].

**Assessment.** The ground state is a standard construction. Gap: the optical response method is not described at all, so it cannot be repeated or checked for gauge invariance; broadening sets how sharp any threshold looks.

**Claims affected.** B-01, B-05, B-06, A-04, E-01.

**What would close it.** The Kubo expression, vertex treatment, broadening, and a check against Mattis-Bardeen/Zimmermann in the uniform dirty limit.

## Topic 4: Lattice size and disorder regime

**What the paper does.** Gives no lattice size. Fig. 1(a) shows about 32 sites across. V = 0.25 in Figs. 1-2; V_u = 0.5, V_c = 1 in the fit.

**What standard practice requires.** Lattice size, finite-size convergence, and parameters mapped to the material (k_F l, ħ/τ against Δ).

**Assessment.** Gap. Golden-rule estimate (B-01): l ≈ 30a and k_F l ≈ 55 at V = 0.25; l ≈ 7.5a and k_F l ≈ 14 for V_u = 0.5 alone (the extra scattering from V_c = 1 is not estimated, so these are upper bounds for the fit run). The Fig. 1(f) axis implies ξ0 ≈ 3.8a, so ξ_V = 2ξ0 ≈ 7.7a on a lattice of about 32a, about 5.5 correlation areas per realization. Sputtered NbN of similar thickness has k_F l ≈ 5.7 [C-007]; comparing a 2D lattice with that 3D transport value is good to order of magnitude only.

**Claims affected.** B-01, B-06, E-01, E-06, E-07.

**What would close it.** State L; repeat the fit at two larger L; justify V_c = 1t for twin domains.

## Topic 5: TEM and the length-scale comparison

**What the paper does.** One cross-section image with two boxed regions and one marked 10 nm length (Fig. 3).

**What standard practice requires.** Several fields or plan view, a domain-size distribution, and a stated relation between domain size and the model's correlation length.

**Assessment.** The image supports two orientations. Gap: no size statistics; no evidence that orientation changes the electronic parameters.

**Claims affected.** D-02, D-04, E-07.

**What would close it.** Plan-view histogram and an STS gap map on these films.

## Topic 6: Consistency between quantities

**What the paper does.** Derives ν_pl, λ_L and 2Δ against temperature (Fig. S2) and quotes RRR (p. 8).

**What standard practice requires.** Quoted numbers that follow from the plotted ones.

**Assessment.** Mostly sound: λ_L = 1/(2πν_pl) checks, the dirty-limit sum-rule estimate agrees within 15 percent, and 2Δ = 4.4 meV matches the 35 cm^-1 fit onset. The RRR value does not follow from Fig. S1 (C-03), and the Fig. 1(f) axis label does not match its legend (B-08).

**Claims affected.** C-03, C-07, B-08.

**What would close it.** Correct the two items.

## Topic 7: Data and code availability

**What the paper does.** No statement.

**What standard practice requires.** Spectra and code, or a reason they cannot be shared.

**Assessment.** Gap. Combined with Topic 3, the calculation cannot be reproduced from the text.

**Claims affected.** E-01 to E-07.

**What would close it.** Deposit the spectra, parameters and BdG/conductivity code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Uncertainties on quantities | departs | Topics 1, 2; E-07 |
| P-3 | Control and alternatives | departs | E-06, F-01 |
| P-4 | Processing steps described | not enough detail to tell | Topics 1, 2 |
| P-5 | Conclusions matched to results | departs | F-01, F-02, E-06 |
| P-6 | Independent lines of evidence | departs | E-06, F-01 |
| P-7 | Internal numbers agree | departs | C-03, B-08, E-02 |
| P-8 | Sample and field counts | departs | C-01, D-02 |
| P-9 | Analysis choices varied | departs | E-03, E-04, E-05 |
| P-10 | Gauge-invariant response | not enough detail to tell | A-04; Topic 3 |
| P-11 | Threshold against spectral gap | departs | A-03 |
| P-12 | Lattice size and convergence | departs | Topic 4 |
| P-13 | Disorder matched to film | departs | Topic 4; B-01, E-06 |
| P-14 | Competing fit to data | departs | E-06 |
| P-15 | TEM size statistics | departs | D-02 |

## Effect on verdicts

No verdict changed.
