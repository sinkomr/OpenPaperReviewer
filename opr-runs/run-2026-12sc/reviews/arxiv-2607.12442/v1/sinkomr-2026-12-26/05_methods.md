# Methods deep-dive

## Topic 1: High-field thermopower measurement and its calibration

**What the paper does.** dc two-thermometer, one-heater method; RuO2 chips as heater and thermometers, "calibrated in situ" by R(T) from 2 to 60 K each run; fields to 35 T (p.9–10). Apparatus as in Ref. [73] [C-017].

**What standard practice requires.** Resistive thermometers change resistance in a field, so a high-field thermopower needs either a field calibration or a demonstration that the correction to ΔT is negligible (review's judgement; the apparatus paper read states no in-field calibration [C-017]).

**Assessment.** Gap. No field calibration, ΔT value, lead correction or uncertainty on S is given. A 1 % error in ΔT is a 1 % error in S, small beside the 18 % high-temperature field effect if it is monotonic and small, but the paper gives nothing to bound it. A sound point: the low-field zero-S regime below Tc (Fig. 3A–C) is a built-in null for offsets.

**Claims affected.** C-02, C-04, D-01.

**What would close it.** State the thermometer magnetoresistance correction and ΔT; show a null run (S(H) of a normal metal or of the leads).

## Topic 2: Data processing and consistency of scale

**What the paper does.** Field-polarity averaging (Fig. 7); division by T; subtraction of the 40 K trace and a shift to zero at 35 T (Fig. 4D).

**What standard practice requires.** One data set, one scale; each step described.

**Assessment.** Symmetrisation is sound and shown. The scale of the OD6K data differs between figures. Method: curves were read from the PDF vector paths (`pdftocairo -svg`), axes calibrated on the tick marks, segments merged by colour and interpolated at fixed fields.

| Comparison | Temperature label | Ratio |
|---|---|---|
| Fig. 3C / Fig. 4C | 33 K / 33 K | 1.056 at 0 and 35 T |
| Fig. 3C / Fig. 4C | 26 K / 26 K | 1.055 at 0 and 35 T |
| Fig. 3C / Fig. 4C | 41 K / 40 K | 1.056 at 0 and 35 T |
| Fig. 4D / differences formed from Fig. 3C | ten temperatures | 1.09–1.12 (1.11–1.12 for nine) |
| Fig. 7B (divided by 5.1 K) / Fig. 3C | 5.1 K | 1.113 at 3, 5, 10, 20 T |

The 4D comparison used a least-squares slope between 5 and 33 T. The Fig. 4D shift to zero at 35 T also removes anything that survives at 35 T. Fig. 3C has 11 traces and 10 legend entries.

**Claims affected.** C-04, C-05, C-08.

**What would close it.** Replot all panels from one file and publish it.

## Topic 3: Boltzmann calculation

**What the paper does.** Jones–Zener σxx on a tight-binding band [45]; S = αxx/σxx (Eq. 9); three τ(φ) forms (Eq. 11).

**What standard practice requires.** S in a field is the xx element of σ⁻¹α; the Mott relation sign as in [C-001].

**Assessment.** Gap in the field calculation; sign and units errors in the printed formulas; parameters not listed. Sound: using an independently measured band structure as input.

**Check done by this review (illustrative, not the paper's model).** Two-dimensional tight binding ε = −2t(cos kx + cos ky) − 4t′ cos kx cos ky − 2t″(cos 2kx + cos 2ky), with (t′, t″)/t = (−0.14, 0.07), (−0.20, 0), (−0.25, 0.10); τ isotropic, or 1/τ ∝ 1 + sin¹²2φ or 1 + cos¹²2φ.

- Sign: at p = 0.20, ∂ln σxx/∂ε = +0.36 to +0.76 per t in all nine cases.
- Field term: write σxx = s0 + s2 B², σxy = h B. To order B², the Mott-form S changes by a term proportional to ∂(s2/s0)/∂ε (what Eq. 9 keeps) plus ½ ∂(h/s0)²/∂ε (what it omits). Derivation: S ∝ −(σxx σ′xx + σxy σ′xy)/(σxx² + σxy²); expanding gives B² [(s2/s0)′ + (h/s0)(h/s0)′]. At p = 0.26, omitted/retained ran from −1.33 to +1.80 (nine cases; several near 0.2, several near −1).

The result is sensitive to band parameters. It shows that the omitted term is not small; it does not show what the authors' parameters would give.

**Claims affected.** B-01, B-02, B-03, D-01, D-02, D-03.

**What would close it.** Full-tensor calculation with listed parameters.

## Topic 4: Vortex-thermopower reconstruction

**What the paper does.** Eq. (2) with ρ(H) from a 24 K crystal [61], Nernst from a 22 K crystal [43], constant Sn/ρn, and a factor 8–10 on Svx (Fig. 5).

**What standard practice requires.** Inputs from the measured sample and no free scale.

**Assessment.** Gap: semi-quantitative illustration, with its limits partly stated.

**Claims affected.** E-02, E-03, E-05.

**What would close it.** Nernst, resistivity, Hall angle and thermopower on one crystal.

## Topic 5: Two-liquid model

**What the paper does.** Series resistivity (Eq. 3), a CDL drift-diffusion model (Eqs. 5), a linear-MR estimate (Eqs. 6–8).

**What standard practice requires.** Transport equations that include the drive of each quantity discussed; symmetry checks [C-002]; regime of validity [C-004].

**Assessment.** Gap: no thermal drive and no thermopower; no comparison with data; μB ≫ 1 not examined. Sound: the paper states that Eq. (3) is a limiting form and not a composition law.

**Added in Phase 7: imperfect compensation.** Two carriers with conductance weights 1 and 1 − δ, equal mobility, opposite thermopowers ±S1 and x = μB give S_xx = (s a + d x² b)/(s² + d² x²), with s = 2 − δ, d = δ, a = δ S1, b = (2 − δ) S1. It vanishes for δ = 0. For δ = 0.05, S_xx(x)/S1 = 0.026, 0.051, 0.25 and 2.4 at x = 0, 1, 3, 10. So near compensation does not by itself keep the field-dependent value small.

**Claims affected.** F-03 to F-06, F-09, F-10.

**What would close it.** Network or effective-medium calculation with thermoelectric coefficients.

## Topic 6: Samples, replication and availability

**What the paper does.** Four dopings, one trace set each; Tc with transition widths.

**What standard practice requires.** Number of crystals, uncertainties, and data access.

**Assessment.** Gap: replication and uncertainties not stated; no data or code statement. Sound: the doping series spans Tc from 23 K to below 2 K and resistivity is shown for every crystal.

**Claims affected.** C-04, E-06.

**What would close it.** A data deposit and a statement of crystals measured.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | uncertainties stated | departs | A-02, C-06; Topic 6 |
| P-3 | thermometry calibration in field | not enough detail to tell | Topic 1 |
| P-4 | controls and nulls | departs (field reversal done; no non-SC reference) | E-01; Topic 1 |
| P-5 | alternatives tested | departs | E-01, E-06, C-07 |
| P-6 | processing steps and robustness | complies for symmetrisation; departs for the 4D shift | C-08, C-09 |
| P-7 | evidence for tier-3 claims | departs | F-01, F-03, F-06, F-09 |
| P-8 | abstract matches results | departs | B-01, E-01, E-07 |
| P-9 | same data agree between figures | departs | C-04; Topic 2 |
| P-10 | numbers and formulas recompute | departs | B-02, B-03, D-02 |
| P-11 | number of crystals | not enough detail to tell | Topic 6 |
| P-12 | analysis choices disclosed and fixed | departs (disclosed, not fixed) | B-01, B-07, E-02 |
| P-13 | full tensors in field | departs | D-01; Topic 3 |
| P-14 | symmetry of CDL thermopower | departs | F-05 |
| P-15 | linear-MR regime | not enough detail to tell | F-04 |
| P-16 | same-crystal inputs, no free scale | departs | E-02, E-03 |
| P-17 | thermometry validated (unverified judgement) | not enough detail to tell | Topic 1 |

## Effect on verdicts

No verdict changed.
