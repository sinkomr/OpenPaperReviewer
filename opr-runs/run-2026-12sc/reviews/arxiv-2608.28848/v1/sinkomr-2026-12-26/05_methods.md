# Methods

## Topic 1: Spectroscopy, energy resolution and uncertainties

**What the paper does.** 270 mK nominal, T_eff = 410 mK from a Pb fit, 30 µV modulation for spectra (SI Fig. 6, Methods).

**What standard practice requires.** Resolution measured and compared with features; uncertainties on energies [checklist P-3, P-4].

**Assessment.** Sound for resolution (≈ 3.5 kB T_eff = 0.12 meV). Gap: no uncertainty on any gap or bound-state energy, and no fit model or parameters for the two-gap fit.

**Claims affected.** B-03, C-01, C-06.

**What would close it.** Fit function, broadening, parameters and errors.

## Topic 2: QPI

**What the paper does.** FFTs at single energies with 200 µV modulation (SI Fig. 8).

**What standard practice requires.** Resolution well below the scales separated (lock-in arithmetic).

**Assessment.** Gap: modulation exceeds Δ2 = 180 µeV, and intensities are not quantified. The two gaps themselves rest on 30 µV point spectra.

**Claims affected.** B-04, B-05.

**What would close it.** Grid data with ≤ 30 µV modulation.

## Topic 3: Defect selection, controls and nature of the scatterer

**What the paper does.** Five defects at x = 0.3; E_F maps at x = 0 and 0.06; normal-state spectra on two defects; outside-gap map.

**What standard practice requires.** Stated search area and selection rule; a test that distinguishes magnetic from scalar scatterers [C-001, C-009].

**Assessment.** The outside-gap and normal-state controls are sound. Gap: no selection rule or count, no moment test, lower-doping controls mostly at E_F.

**Claims affected.** C-10, D-01, D-02, D-03, E-08.

**What would close it.** Field dependence or spin-polarised STM; defect census.

## Topic 4: Background subtraction

**What the paper does.** Off-defect spectrum subtracted from the centre spectrum (Figs. 2g, 5g); raw spectra are also shown.

**What standard practice requires.** Stated normalisation [P-8].

**Assessment.** Sound that raw data are shown. The subtraction shifts the higher type-I peak by 65 µeV (stated by the paper). Normalisation is unstated.

**Claims affected.** C-01, E-05.

**What would close it.** State normalisation and offset.

## Topic 5: Model and fit

**What the paper does.** Two isotropic Fermi surfaces, point impurity, DOS asymmetry λ = 0.3, 0.2, potentials chosen per defect (Eqs. 25–28); d+id, s++, s± with purely charge or purely magnetic terms.

**What standard practice requires.** The general scalar-plus-exchange potential for every candidate state [C-001]; a stated fit procedure.

**Assessment.** The T-matrix framework is standard and the three nonmagnetic channels are clearly tabulated. Gaps: (i) no mixed potential; (ii) no fit criterion; (iii) Eq. (27) kF1 = 1.79 nm⁻¹ equals half of the x = 0.06 Friedel vector (3.58 nm⁻¹, SI Fig. 4), whereas SI Fig. 8c gives Q1 = 2.8 ± 0.1 nm⁻¹ at x = 0.3, i.e. kF1 ≈ 1.4 nm⁻¹; (iv) ξα ∝ 1/(|Δα| ρα) reproduces the quoted ratio ξ2/ξ1 = 10.1/1.337 = 7.55 = (0.68/0.18) × 2, but ξ = ħv/(πΔ) with v ∝ kF/ρ in two dimensions would also carry kF2/kF1 = 4.0, giving about 31 (parabolic-band estimate); (v) an isotropic model cannot give the twofold patterns. Items (iii) and (iv) affect the calculated spatial dependence, not the on-site energies.

**Claims affected.** E-05, E-06, F-01, F-02.

**What would close it.** Add mixed potentials, use x = 0.3 parameters, justify ξ, release code.

## Topic 6: Internal consistency and availability

**What the paper does.** SI figure cross-references do not match numbering (SI text cites "S7", "S6", Fig. 9 for Pb, Fig. 12 for the DOS calculation); SI Fig. 4 labels x=0.06 data as x=0.6; p. 4 calls Fig. 1f a line cut; [84] and [85] duplicate one paper. No data or code statement.

**What standard practice requires.** Consistent labels; data and code availability.

**Assessment.** Gap, cosmetic for the labels; data availability matters for a model-dependent claim.

**Claims affected.** none directly.

**What would close it.** Correct references; deposit spectra, maps and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | Topics 1, 5 |
| P-3 | Uncertainties on energies | departs | Topic 1; C-06 |
| P-4 | Resolution calibrated | complies | Topic 1; B-02, B-03 |
| P-5 | Control with effect absent | complies | C-03; limits in C-10 |
| P-6 | Alternatives tested by measurement | departs | D-01, C-11 |
| P-7 | Defect selection disclosed | departs | Topic 3 |
| P-8 | Processing and raw data shown | complies | Topic 4 |
| P-9 | Evidence for tier-3 claims | departs | F-01, F-03 |
| P-10 | Conclusions match results | departs | F-01 to F-05 |
| P-11 | Consistency of values and labels | departs | C-06, C-09, E-04, E-10; Topic 6 |
| P-12 | Separate panels differ | complies | compared spectra; no duplicate found by eye |
| P-13 | Sample sizes and scatter | not enough detail to tell | Topic 3 |
| P-14 | Mixed scattering considered | departs | E-07 |
| P-15 | Moment test beyond Kondo | departs | D-01 |
| P-16 | Modulation small compared with scales | departs | B-04 |

## Effect on verdicts

No verdict changed.
