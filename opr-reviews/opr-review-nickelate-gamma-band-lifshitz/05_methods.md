# Phase 5: Methods deep-dive

## Topic 1: Out-of-plane momentum assignment and the choice of photon energies

**What the paper does.** A 49–180 eV photon-energy scan of the STO film (Fig. 2a) is converted to kz "assuming an inner potential of 10 eV" (Fig. 2 caption). The γ intensity is modulated with a period of 1.645 Å⁻¹ (B-01), attributed to bilayer interference (B-03). Photon energies of 75 and 153 eV, both near maxima of that modulation, are then used as "distinct kz sections" for γ in every film (pp. 5–7), and 103 eV for β. Reduced kz (the position within the band's own kz period) is never stated, and the same photon energies are used for films whose c differs by 3% (Fig. 1c).

**What standard practice requires.** The kz of a cut follows from the free-electron final-state relation kz = 0.5123·√(Ekin + V0 − ħ²k∥²/2m) Å⁻¹ (Ekin in eV), with V0 fixed from the observed periodicity of a dispersive band and the intrinsic kz broadening, set by the escape depth, compared with the zone size before Fermi crossings of a three-dimensional band are interpreted [C-011]. The γ band's own kz period is 4π/c, the half-unit-cell periodicity reported in ref. [16] [C-001].

**Assessment.** Gap. A reviewer calculation with the paper's V0 = 10 eV, an assumed work function of 4.4 eV (not stated in the paper; ±0.5 eV changes nothing below), k∥ ≈ 0.88 Å⁻¹ at the γ crossing near X̄ on the M̄–X̄ cut, and c from Fig. 1c gives:

| V0 (eV) | kz(75 eV) | kz(153 eV) | Δkz (Å⁻¹) | Δkz in units of 4π/c, STO (c = 20.15 Å) | same, SLAO (c = 20.77 Å) |
|---|---|---|---|---|---|
| 5 | 4.37 | 6.29 | 1.92 | 3.08 | 3.18 |
| 10 | 4.51 | 6.39 | 1.88 | 3.01 | 3.10 |
| 15 | 4.66 | 6.49 | 1.84 | 2.94 | 3.03 |
| 20 | 4.80 | 6.59 | 1.80 | 2.88 | 2.97 |

For every plausible V0, 75 and 153 eV are about three γ-band kz periods apart, so they probe reduced kz within ~0.1–0.2 of a period of each other; for STO at V0 = 10 eV the reduced positions are 0.24 and 0.25. With the mirror symmetry kz → −kz, the SLAO positions at V0 = 10 eV (0.46 and 0.56) are equivalent to 0.46 and 0.44. These separations (≤ ~0.11 Å⁻¹) are smaller than the kz broadening expected for photoelectrons with an escape depth of several ångströms (order 0.1–0.2 Å⁻¹, an estimate; [C-011] establishes the principle). Within the paper's own kz scale, therefore, 75 and 153 eV are not distinct kz sections, and differences between them must have another origin (matrix element, final-state effects, background treatment, feature overlap).

Conversely, at a single photon energy different films are at different reduced kz: at 153 eV and V0 = 10 eV the reduced positions are ≈ 0.25 (STO), 0.29 (LSAT), 0.44 (LAO) and 0.56 (SLAO, ≡ 0.44), i.e. the strain comparison at fixed hν is not at fixed kz.

The 1.645 Å⁻¹ period identified in Fig. 2a is a matrix-element period set by the intra-bilayer spacing (B-02), about 2.7 times the band's kz period; the Fig. 2a overlay and Fig. 4e schematic appear to draw the γ kz dispersion with the longer period. The free-electron final-state model and the assumed work function are approximations, so this calculation carries Medium confidence; but it uses only the paper's stated V0 and measured c, and the conclusion is insensitive to V0 over 5–20 eV.

**Claims affected.** B-05, B-06, C-08, C-10, C-11, C-12, D-05, E-01, E-03.

**What would close it.** State V0 and how it was fixed; give the reduced kz of every cut for every film using that film's c; map γ kF (or band-top energy) through at least one full 4π/c period on the LAO and SLAO films, choosing photon energies per film so that the same reduced kz are compared.

## Topic 2: ARPES energy reference, resolution and spectral processing

**What the paper does.** Total resolution 10–20 meV and angular resolution < 0.2° (Methods). MDCs "near EF" are fitted (Figs. 2, 3e, 3g, 4c) with an unstated integration window and lineshape; the SLAO 153 eV cut is background-subtracted (Fig. 3d; procedure in Fig. S6); the γ top (~50 meV) comes from a background-subtracted EDC (Fig. S6); slopes from linear fits to MDC dispersions (Fig. S7). EF referencing is not described.

**What standard practice requires.** EF from a metal in contact with the sample at each photon energy; raw and processed spectra side by side; fitting procedures stated; uncertainties on kF and energies [C-011 for kz; T-ARPES items 1, 6, 7].

**Assessment.** Gap. Raw MDCs are shown for most cuts, which is good, and their fits are overlaid. But the crossing/no-crossing distinction for γ rests on weak shoulders (C-09, D-04) and on a background-subtracted cut (C-05, C-06) whose raw data and background are in the missing Fig. S6. No kF, δk or band-top value carries an uncertainty. The MDC window matters: with a band top tens of meV below EF and 10–20 meV resolution, an MDC integrated over a finite window can show weight near the band-top momentum without a true crossing (C-09).

**Claims affected.** C-05, C-06, C-07, C-09, D-04.

**What would close it.** State the EF reference, MDC window and lineshapes; show EDCs at claimed kF with Fermi-function fits; give kF and band-top values with uncertainties; supply Fig. S6 with raw data and the background.

## Topic 3: Sample preparation, oxygen control and the strain series

**What the paper does.** OMBE growth with QCM fluxes calibrated against XRR of binary-oxide films (refs. 42, 43), a shuttered sequence, a common post-growth oxygen-plasma anneal, and transfer to the beamline in a cryogenic UHV suitcase at ~120 K within 15 min (Methods). The oxygen-deficient film differs only in anneal pressure and plasma power.

**What standard practice requires.** Composition, including oxygen, measured on the films (T-THIN-FILM-GROWTH 4); strain measured on each film including the O-def one (item 5).

**Assessment.** Sound in growth description and in sample transfer, which follows the practice of ref. [16] [C-001] of keeping films cold under UHV to limit oxygen loss; the growth recipe is given in enough detail to repeat (P-21). Gap in oxygen content: no film's oxygen stoichiometry is measured, and the O-def film's c-axis is not reported. Since the paper's own result is that oxygen moves γ by an amount comparable to the strain effect, the strain series is not shown to vary strain alone (A-06), and the O-def comparison is not shown to vary oxygen alone (D-02).

**Claims affected.** A-06, C-08, C-12, D-02, D-05, E-01, E-02.

**What would close it.** XAS O K-edge or another oxygen-sensitive probe, and XRD c-axis, on every film including the O-def one.

## Topic 4: Structural characterization

**What the paper does.** θ–2θ scans, RSMs and HAADF-STEM (Fig. 1).

**What standard practice requires.** Phase identification beyond symmetric scans for oriented films; RSM for coherence (T-XRD 1, 2, 8; T-THIN-FILM-GROWTH 5).

**Assessment.** Sound for what is claimed: RSMs show coherent strain on all four films (A-02), c increases monotonically with compressive strain (Fig. 1c), and STEM confirms 2222 stacking in the imaged SLAO region (A-05). Detection limits for intergrowths and the number of bilayers seen in Fig. 1f (seven labels for a 3-UC film) are not discussed; these are minor.

**Claims affected.** A-01, A-02, A-05.

**What would close it.** Not needed for the claims as worded.

## Topic 5: Transport and Hall measurements

**What the paper does.** Four-probe R(T) measured after ARPES; Hall bars with evaporated electrodes; antisymmetrized Hall resistance; R_H(T) from 50 to 200 K (Fig. 4d; details in Fig. S8).

**What standard practice requires.** Raw ρxy(B), field range, linearity, thickness used to convert to R_H; contact geometry (T-TRANSPORT 1–4).

**Assessment.** Partly sound: antisymmetrization is the right offset removal, and the sign pattern is clear and agrees with an independent oxygen-tuning study [C-010]. Gaps: whether the Hall bars are the ARPES films, the field range, ρxy(B) linearity (relevant in a multiband system) and the thickness used are not given in the main text; multiband analysis is not attempted.

**Claims affected.** D-06, D-07, D-08.

**What would close it.** Fig. S8 with ρxy(B), plus a two-carrier analysis constrained by ARPES pocket areas.

## Topic 6: Replication, sample size and uncertainty

**What the paper does.** One film per strain and one O-def film; no statement of how many films were grown, measured or excluded.

**What standard practice requires.** The number of independent samples behind each result and how the shown ones were chosen (C-STATISTICS 1, 3; T-REPRODUCIBILITY 1, 2).

**Assessment.** Gap. Every cross-film comparison is n = 1 per condition, and the decisive comparisons (LAO vs SLAO; SC vs O-def SLAO) are single pairs. Given oxygen sensitivity, film-to-film scatter could be comparable to the effects reported.

**Claims affected.** A-06, C-01, C-08, C-12, D-05, D-06, E-02.

**What would close it.** State the number of films measured per condition and show a repeat for the SLAO and LAO films.

## Topic 7: DFT

**What the paper does.** PBE, PAW, 450 eV, 12×12×12, experimental lattice constants with relaxed internal coordinates; results only in Figs. S3, S4.

**What standard practice requires.** Correlation treatment and structural model stated; calculation that could have disagreed (T-FIRST-PRINCIPLES 1–4, 7).

**Assessment.** Not enough detail to tell. No U, magnetism or Pr treatment is stated, and the figures are missing. Plain GGA is known to misplace the γ band in these films (ref. [30] [C-002] reports a factor 5–10 discrepancy in the γ shift), so DFT can at most support a trend.

**Claims affected.** C-02, C-08.

**What would close it.** Supply Figs. S3, S4 with the method details.

## Topic 8: Availability of data and supplementary material

**What the paper does.** Refers to Figs. S1–S8; none is in the PDF or among arXiv ancillary files. No data or code availability statement.

**What standard practice requires.** Supplementary material accessible; data for main results available [C-AVAILABILITY].

**Assessment.** Gap. Four claims are Cannot Evaluate solely for this reason (C-02, C-03, C-06, C-13), and several others lose part of their support (C-05, C-07, D-06).

**Claims affected.** C-02, C-03, C-05, C-06, C-07, C-13, D-06.

**What would close it.** Post the supplement and the ARPES and transport data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis described enough to repeat | departs | Topic 2 |
| P-3 | Uncertainties on quantities | departs | Topic 2; C-01, C-06 |
| P-4 | Control comparisons | not enough detail to tell | Topic 1; B-05 |
| P-5 | Alternatives tested by measurement | departs | B-05, C-10, C-12, D-05 |
| P-6 | Tier-3 evidence strength | departs | C-10, C-12, E-03 |
| P-7 | Independent lines of evidence | departs | C-12 (ARPES only; Hall is correlative) |
| P-8 | Conclusions matched to results | departs | D-08, E-02 |
| P-9 | Consistency and recomputation | complies | A-03, B-02 |
| P-10 | Figures show what text says; duplicate panels | complies | D-04 (same 153 eV trace reused as reference, legitimately) |
| P-11 | Independent samples per condition | departs | Topic 6 |
| P-12 | Fits vs noise | departs | C-09, D-04 |
| P-13 | Background-subtraction robustness | not enough detail to tell | C-05, C-06 |
| P-14 | EF reference and resolution | not enough detail to tell | Topic 2 |
| P-15 | Surface vs bulk origin | not enough detail to tell | Topic 1 (3-UC film, surface-sensitive probe; not discussed) |
| P-16 | kz assignment and broadening | departs | Topic 1 |
| P-17 | Matrix elements for presence/absence claims | departs | C-05, C-09, C-10 |
| P-18 | Slope extraction procedure | not enough detail to tell | C-07 |
| P-19 | Hall offsets, raw data, multiband | not enough detail to tell | Topic 5 |
| P-20 | Contacts, excitation, geometry | not enough detail to tell | Topic 5 |
| P-21 | Growth conditions given | complies | Topic 3 |
| P-22 | Thickness on measured films | not enough detail to tell | Topic 3 (3 UC from growth sequence; STEM on SLAO only) |
| P-23 | Oxygen content measured | departs | Topic 3 |
| P-24 | Strain measured on films | complies | A-02 (except O-def film: not reported) |
| P-25 | Interface intermixing in 3-UC films | not enough detail to tell | A-05 |
| P-26 | Phase identification beyond symmetric scans | complies | A-01 (STEM on SLAO) |
| P-27 | Angular calibration for c | not enough detail to tell | Topic 4 |
| P-28 | Zero resistance, Tc criterion | complies | A-04 (onset only claimed) |
| P-29 | STEM conditions, dose, representativeness | not enough detail to tell | A-05 |
| P-30 | Transition vs smooth evolution | departs | C-12 (single films at −1.2% and −2.0%) |
| P-31 | DFT details | not enough detail to tell | Topic 7 |
| P-32 | Sample history and timing | not enough detail to tell | Topic 3 (R(T) after ARPES stated; Hall not) |
| P-33 | Beam damage / oxygen loss under beam | not enough detail to tell | not discussed in paper |
| P-34 | Instrument configuration per data set | complies | Methods; captions give hν per panel |
| P-35 | Comparison with other laboratories | departs | E-03 |

## Effect on verdicts

No verdict changed. The Phase 3 verdicts on B-05, B-06, C-08, C-10, C-11, C-12 and D-05 were written using the calculation in Topic 1.
