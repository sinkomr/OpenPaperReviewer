# Phase 5: Methods deep-dive

## Topic 1: Ellipsometry of a 30-nm film on GaAs: what the spectra contain

**What the paper does.** Multi-angle SE (65, 70, 75°) at room temperature, 0.5–5 eV, Semilab SE-2000 (Sec. III). Fig. 1 shows the pseudo-dielectric function ⟨ε⟩ of film plus substrate; the film's ε is obtained by fitting a model (Sec. IV.A), whose layer structure is described only in the missing Supplementary material.

**What standard practice requires.** The layer model (substrate, film, overlayer or roughness), how the substrate's own critical points and thin-film interference are handled, and evidence that a feature comes from the film (P-24, P-26, P-42). For GaAs at room temperature, E1 lies at ≈ 2.95 eV (C-007) and is itself well described by a Lorentzian line shape (C-006).

**Assessment.** Gap. The substrate is visible in every spectrum (the 1.42-eV GaAs E0 step in all panels of Fig. 1), and the reported "Lorentzian" at y = 0.31 (2.83–2.89 eV) sits beside the GaAs E1 and the film's P-shifted E1. Without the layer model and a Mn-free film of the same y, film absorption and substrate or interference structure cannot be told apart. The Ga(As,P) references measured in the same geometry do show E0 moving with y as expected, which is sound evidence that the film's E0 is resolved.

**Claims affected.** B-04, B-06, B-07, C-01, C-03, E-03.

**What would close it.** The layer model and fitted ε of each film; SE on Mn-free Ga(As,P) at y = 0.26 and 0.31 of the same thickness; ideally one film transferred to, or grown on, a substrate without critical points in 2.5–3.2 eV.

## Topic 2: The critical-point fit and the quantities derived from it

**What the paper does.** Adachi critical-point model [34] with E0 and E1, plus a Drude term and a free Lorentz oscillator EL (Sec. IV.A); fit in Semilab SEA. Table II reports E0, EL, Gamma and N with uncertainties; no fitted curves, residuals, figure of merit or correlation information are shown, and m* for N is not given.

**What standard practice requires.** The functional form justified and the number of free parameters matched to what the data resolve; correlations and determinacy of each parameter; residuals; a test that an added component is needed; how uncertainties were obtained (P-45 to P-50).

**Assessment.** Gap. Several reported uncertainties exceed the values (Gamma 0.339 ± 0.5 eV; N 6.03×10²⁰ ± 1×10²¹ and 1.44×10²⁰ ± 6×10²⁰ cm⁻³), showing that the Lorentz width at low y and the Drude density for two films are not determined. The fitted widths do not support the "sharp vs broad" contrast the interpretation relies on (B-07). One N value (1.61×10²¹ cm⁻³) reaches the total Mn density without comment (B-10). E0 values are given with small uncertainties and behave consistently across the series, which is the soundest output of the fit.

**Claims affected.** B-04, B-06, B-07, B-10, B-12, C-01, C-03.

**What would close it.** Fitted spectra with components and residuals for all six Mn spectra and the references; the χ² (or MSE) with and without the Lorentz term; the parameter correlation matrix; m* and the Drude range.

## Topic 3: HARPES energy reference, resolution and band-edge positions

**What the paper does.** EF referenced to the Fermi edge of the Cu sample carrier with identical settings (Sec. IV.B, p. 9); 100 meV photon bandwidth at 3300 eV; 25 K; constant-energy maps at 0.5-eV steps (Fig. 3); 7-eV feature positions (Fig. 4(c)) without error bars; dispersions along Γ-X with parabolas overlaid (Fig. 4(d, e)).

**What standard practice requires.** A stated EF determination and resolutions compared with the shifts claimed; a defined procedure for band-edge positions (leading edge, EDC/MDC fits) with uncertainties; a check that peak positions are free of charging or photovoltage (P-28, P-33, P-34, P-35).

**Assessment.** Sound for the reference itself: a metal Fermi edge measured with identical settings is the standard reference, and the 0.4 eV shifts are four times the resolution. Gap for the band edge: no VBM position is extracted for any film, the paper itself says the shift vanishes near EF and cannot locate the edge, and no flux or core-level check separates band shifts from electrostatic offsets between undoped references and heavily doped Mn films.

**Claims affected.** D-02, D-03, D-07, E-01, E-05.

**What would close it.** Fitted VBM positions with uncertainties for all films; a core level measured in the same runs; a photon-flux series on the Ga(As,P) references.

## Topic 4: HARPES processing and what the maps can show

**What the paper does.** Momentum-resolved intensity divided by the zone-integrated intensity, a momentum-independent background subtracted, different intensity scales per energy cut (Sec. IV.B, p. 8); spectra integrated over 0.5 and 0.1 Å⁻¹ around Γ, normalized at 2 eV and offset (Fig. 4(a, b)).

**What standard practice requires.** Each step described (P-14), unprocessed data alongside (P-15, P-32), features robust to processing choices (P-16), and intensity claims checked against matrix-element effects (P-31).

**Assessment.** Partly sound: the normalization is described, and its side effect (brighter band edges near EF) is acknowledged. Gaps: unnormalized maps are not shown; similarity between maps is judged by eye at 0.5-eV steps; the near-Γ integrated spectra are described as "total DOS" (D-04), which they are not.

**Claims affected.** D-01, D-02, D-04.

**What would close it.** Raw maps beside the normalized ones; a quantitative similarity measure or band-contour fit; zone-integrated spectra for DOS statements.

## Topic 5: Samples, composition and controls

**What the paper does.** One film per composition: three (Ga,Mn)(As,P) with nominal x = 0.07 and two Ga(As,P) references; each Mn film measured as-grown and annealed by SE; only annealed y = 0.11 and 0.26 by HARPES (Sec. II, IV.B). Lattice parameters in Table I; how x, y and thickness were determined is not stated; reference films' growth temperature, thickness and doping not given.

**What standard practice requires.** Composition measured on the film (P-40); the number of independent samples (P-17, P-51); controls in which the effect should be absent (P-7); sample-to-sample variation related to measured properties (P-53).

**Assessment.** Sound: Table I is internally consistent (strain and misfit recompute exactly; Ga(As,P) follows Vegard's law), and as-grown/annealed pairs give a within-film comparison. Gaps: no Mn-free film at y = 0.26 or 0.31, so the optical features at those y have no control; no LT-grown Mn-free film taken through the same anneal; Mn content and substitutional fraction not measured although N and TC vary widely; n = 1 per composition with no repeat growth; HARPES missing for y = 0.31, the sample on which the "localized" end of the argument rests.

**Claims affected.** A-01, B-04, B-06, C-01, C-03, D-03, E-02, E-03, E-04.

**What would close it.** Mn-free Ga(As,P) films at y = 0.26 and 0.31 (as-grown and annealed) measured by SE and HARPES; SIMS or channeling for Mn; HARPES on y = 0.31.

## Topic 6: Consistency between techniques and across the paper

**What the paper does.** Combines room-temperature SE on as-grown and annealed films with 25-K HARPES on annealed films; reports values in Table II, Fig. 2 and the text.

**What standard practice requires.** The same value wherever a quantity appears (P-3), figures that match the text (P-5), and independent techniques applied to the same samples and states (P-11).

**Assessment.** Gap. Fig. 2(c)'s as-grown/annealed legend is the reverse of Table II (B-11). The Lorentzian ranges differ between abstract and text (2.0–2.8 vs 2.0–2.6 eV; 2.6–2.9 vs 2.8 eV). The optical-gap variation is described as "less than 0.2 eV" when the data span 0.034 eV. The two techniques overlap only for annealed y = 0.11 and 0.26, where the optical features the interpretation emphasizes are weakest or absent, so they do not independently test the same assertion. The SE (room temperature) and HARPES (25 K) temperatures differ, which matters for EF and band positions but is not discussed.

**Claims affected.** B-04, B-06, B-09, B-11, E-01, E-03.

**What would close it.** Corrected legend and consistent ranges; HARPES and SE on the same films and states, including y = 0.31.

## Topic 7: Availability of data and supplementary material

**What the paper does.** "All data that support the findings of this study are included within the article and the supplementary file." Reference [20] is a placeholder ("See Supplemental Material [url]"); no supplement is on arXiv.

**What standard practice requires.** Data for the main results available, with an identifier (P-1); analysis detail sufficient to repeat (P-2).

**Assessment.** Gap. The HRXRD and SQUID data, the SE fitting description, Table 1s and the Ga(As,P) strain and band-gap analysis are all referred to but unavailable; no raw spectra or maps are deposited.

**Claims affected.** A-02, A-05, B-08, B-12, and indirectly every SE-derived quantity.

**What would close it.** Posting the supplement and the SE (Ψ, Δ) and HARPES data in a repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | Topic 7; B-12 |
| P-3 | Same value everywhere | departs | B-11; Topic 6 |
| P-4 | Derived numbers recompute | complies | A-02; B-10 (N vs Mn density) |
| P-5 | Figures match text | departs | B-11; D-04 |
| P-6 | Separate panels, separate data | complies | B-05 (as-grown/annealed differ in noise); Fig. 3 rows differ |
| P-7 | Control where effect absent | departs | C-01; C-03; Topic 5 |
| P-8 | Protection against expectation | not enough detail to tell | not stated in the paper |
| P-9 | Alternatives tested | departs | C-01; C-02; C-03; C-04 |
| P-10 | Tier-3 evidence | not applicable | no tier-3 claims registered |
| P-11 | Independent lines of evidence | departs | Topic 6; E-03 |
| P-12 | Conclusions match results | departs | E-01; E-02; E-03; F-01 |
| P-13 | Values beyond limits | departs | B-10 (N ≥ Mn density) |
| P-14 | Processing described | complies | Topic 4 (HARPES); SE fit in missing supplement (Topic 2) |
| P-15 | Unprocessed data shown | not enough detail to tell | Fig. 1 shows measured ⟨ε⟩; raw maps not shown (Topic 4) |
| P-16 | Robust to processing | not enough detail to tell | Topic 4 |
| P-17 | Number of samples | departs | Topic 5 (n = 1 per composition) |
| P-18 | Effect sizes with uncertainties | departs | B-07; D-05 (no error bars) |
| P-19 | Analysis choices disclosed | complies | HARPES only on annealed films is stated (p. 7) |
| P-20 | Scatter vs uncertainty | not enough detail to tell | Fig. 2(c), Fig. 4(c) have no error bars |
| P-21 | Uncertainty stated | departs | A-05 (TC); D-05; Table II mostly complies |
| P-22 | Uncertainty propagated | not enough detail to tell | B-10 (m* not stated) |
| P-23 | Calibration described | complies | Topic 3 (Cu Fermi edge); SE calibration not described |
| P-24 | Substrate and interference handled | not enough detail to tell | Topic 1 |
| P-25 | Band-gap extraction stated | not enough detail to tell | B-08; C-04 |
| P-26 | SE model, fit quality, correlations | departs | B-12; Topic 2 |
| P-27 | Carrier-density model and range | departs | B-10 |
| P-28 | EF determination and resolution | complies | Topic 3 |
| P-29 | Bulk vs surface origin | not enough detail to tell | D-07 |
| P-30 | kz assignment | complies | free-electron final state stated (Sec. III); not critical to claims |
| P-31 | Matrix elements for intensity claims | departs | D-04 |
| P-32 | Unfiltered maps shown | departs | Topic 4 |
| P-33 | Band-edge extraction procedure | departs | D-02; D-03; Topic 3 |
| P-34 | Charging control | not enough detail to tell | D-07 |
| P-35 | Binding-energy reference cross-checked | not enough detail to tell | Topic 3 (no core-level check) |
| P-36 | Information depth vs claim | not enough detail to tell | D-07 |
| P-37 | Sample history and surface prep | departs | D-07 (not described) |
| P-38 | Growth conditions | complies | Sec. II with [15] (A-03) |
| P-39 | Thickness determination | departs | A-01 |
| P-40 | Composition measured on film | departs | A-01; E-02 |
| P-41 | Strain with both parameters | not enough detail to tell | A-02 (relaxed a derived assuming full strain; [15] reports RSMs on a comparable series) |
| P-42 | Signal from film, not substrate | departs | Topic 1; B-06; C-03 |
| P-43 | XRD calibration | not enough detail to tell | A-02 (data in missing supplement) |
| P-44 | More than a symmetric scan | not enough detail to tell | A-02 |
| P-45 | Model form and components justified | departs | Topic 2 |
| P-46 | Parameters determined | departs | B-07; B-10; Topic 2 |
| P-47 | Residuals shown | departs | B-12 |
| P-48 | Test for added component | departs | B-04; B-07 |
| P-49 | Fixed parameters stated | departs | B-10 (m*) |
| P-50 | How fit uncertainties obtained | departs | B-12 |
| P-51 | Samples made and measured | departs | Topic 5 |
| P-52 | Independent preparations | complies | as-grown and annealed pieces are stated as such; distinct growths per composition |
| P-53 | Variation tied to sample properties | departs | E-02 (N, TC vary; not related to the spectra) |
| P-54 | Ageing and history between measurements | not enough detail to tell | Topic 6 |
| P-55 | Comparison with other labs' values | not enough detail to tell | D-05 ([38] data plotted, no uncertainties) |
| P-56 | Beam footprint and depth | complies | Sec. III gives the footprint; depth under D-07 |
| P-57 | Resolution vs shifts | complies | Topic 3 (100 meV vs 0.4 eV) |
| P-58 | Beam damage | not enough detail to tell | not addressed; no claim rests on time-dependent changes |

## Effect on verdicts

No verdict changed.
