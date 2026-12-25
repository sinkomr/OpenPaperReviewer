# Review of "Spontaneous Formation of Lateral Defect-Density Gradient in CVD-Grown MoS2 Monolayers"

| | |
|---|---|
| Paper | arXiv:2611.09103v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a CVD-grown MoS2 monolayer flake carries a lateral sulfur-vacancy gradient, seen in photoluminescence (PL) and Raman maps, and attributes it to sulfur depletion during growth. A one-directional gradient in PL intensity and in both Raman modes across one flake is established. A defect gradient is not: no defect is measured. The density analysis uses A1g alone although the paper's own E2g data indicate strain as well. The power series shows the "pristine" and "defective" spots nearly coinciding below 1 mW. Several numbers and descriptions disagree with the figures: the Raman slopes are a factor 2.2 below the plotted lines, the example PL spectra show the A exciton moving the opposite way from the maps, and the Raman offsets in Figs. 3 and 4 have opposite signs.

**In plain language.** The authors found that one tiny crystal of a material three atoms thick looks different to laser light at one end than at the other. That difference is real. The paper does not show that it is caused by missing sulfur atoms, how many are missing, or that such crystals can be made on purpose.

## 2. What the paper establishes

- The flake is a triangle of uniform thickness consistent with a monolayer (A-01, A-02).
- The A-exciton PL intensity falls toward the bottom edge, by about 25 % between the top and bottom thirds of the map (B-01).
- Both Raman intensities rise toward the same edge (D-01), and under 10 mW the two mode positions change along the flake (Fig. 3e,f).
- A1g is the doping-sensitive mode, and strain alone cannot explain its shift (D-05, D-07).
- Above 1 mW the two probed spots separate in A1g position (E-05).
- Showing raw spectra with fit components, and line cuts with every point, made much of the checking here possible.

## 3. Main problems

### 3.1 Critical

#### I-1: No defect is measured, so neither a vacancy gradient nor its use is shown (F-01, F-03, E-07, G-02)

The title quantity, a defect density, is never measured. PL and Raman changes can come from carriers, strain, substrate charge, adsorbates or laser exposure. The step from carriers to sulfur vacancies assumes vacancies are donors, which one CVD study supports [C-005] and hybrid-functional theory disputes [C-006] (see C-02). The power series does not discriminate either. **To resolve:** STEM, XPS, defect PL or LA(M) Raman at both ends of several flakes.

#### I-2: The growth mechanism is proposed but not tested (F-04)

Depletion is chosen by elimination. The SI caption states that the gradient lies along the gas flow with the defective side downstream, which would suit directional depletion, but no image locates the mapped flake or shows its orientation, and no growth parameter is varied. Fig. S1 has no scale bar or size data. The abstract calls this a proposal; p. 10 says the observations "demonstrate" it. **To resolve:** gradient direction against flow direction for many flakes, and growths with varied sulfur supply.

#### I-3: A controllable synthesis route is not demonstrated (G-03)

One flake from one recipe is shown and no growth parameter is varied. **To resolve:** replicate growths and a parameter that changes the gradient predictably.

### 3.2 Major

#### I-4: The PL description and the example spectra disagree with the maps (B-02, B-04; B-03 is Minor)

Values recovered from the colour maps give a median trion/exciton ratio of 0.70 (top third) and 0.87 (bottom third), so trions are not dominant in the defective region as a whole. The A energy falls about 3 meV in the maps, but the "characteristic" spectra of Fig. 2d,e show it rising about 12 meV, and the defective A peak (97 counts) is at the very bottom of the map's range (median 148 in the bottom third). An exciton shift of a few meV does not by itself show gap narrowing; doping blue-shifts the neutral exciton [C-003]. **To resolve:** region-averaged spectra and fit specification.

#### I-5: Strain is set aside although the paper's own data point to it (C-01)

E2g softens by 1.35 cm⁻¹ toward the bottom; the doping that explains A1g would account for about 0.37 cm⁻¹ [C-001]. A two-variable solution with published coefficients [C-002] gives about +0.15 % tensile strain and +1.0×10¹³ cm⁻² electrons at the bottom relative to the top. This is this review's estimate, using coefficients from exfoliated samples. **To resolve:** low-power two-mode decomposition.

#### I-6: Carrier doping is plausible at 10 mW but its size and its static nature are not secured (F-02, D-06, D-09)

About 1.0–1.1×10¹³ cm⁻² follows from A1g at 10 mW. Against it: the trion–exciton splitting should grow by about 39 meV for that change [C-003] but goes from 39 to 37 meV in Fig. 2d,e (which may be unrepresentative, I-4); and below 1 mW the two spots of Fig. 4f coincide. The contrast may be partly light-induced. **To resolve:** maps below 1 mW and repeated power sweeps.

#### I-7: The vacancy-donor premise is stated as settled (C-02)

No citation is given at this point, and published work disagrees [C-005][C-006]. **To resolve:** state it as a hypothesis, or measure vacancy density against carrier density.

#### I-8: Figs. 3 and 4 give incompatible Raman values (E-04)

The E2g offset, defective minus pristine, is about −1.35 cm⁻¹ end to end in Fig. 3e and about +0.2 cm⁻¹ between the two spots in Fig. 4d at the same 10 mW, and absolute positions differ by about 4 cm⁻¹. **To resolve:** a calibration reference and the Fig. 4 spot positions.

## 4. Minor points

- D-04: stated slopes 0.041 and 0.075 cm⁻¹/µm; the plotted lines have 0.090 and 0.167. The ratio to both is close to α = 2.22, which suggests a division by α.
- D-03: A1g does not increase "more than twofold" relative to E2g; both rise 1.6–1.8 times.
- B-03: a red shift of a few meV is mapped; bandgap narrowing does not follow from it, and no conclusion uses it.
- E-01: fitted power-law exponents are about 1.2, not unity.
- E-02, E-03: saturation and faster red shift are only partly shown; the Fig. 4b axis reads "1.84" at every tick.
- E-06: lattice heating should move E2g about as much as A1g [C-007]; photodoping is an untested alternative.
- A-03: uniform thickness is shown, not general homogeneity.
- B-05: the 40 meV splitting is not the zero-doping trion binding energy [C-003].
- B-06: the 140 meV exciton binding energy has no source; suspended monolayers give at least 570 meV [C-008], and a substrate lowers that.
- C-03, C-04, D-08: quenching, trion decay and Raman enhancement mechanisms are asserted.
- F-05, F-06, F-07: neighbouring-flake shifts, flake sizes and wafer-scale morphologies are not shown quantitatively or at all.
- G-01: the priority claim could not be decided. G-04: no surface activation is measured.
- D-10, G-05: the literature range and the data deposit could not be checked.

## 6. References

Chakraborty et al. (ref. 33) and Mouri et al. (ref. 8) support the uses made of them. Michail et al. (ref. 5) supports the sensitivities, but its own two-mode method gives a strain term here. Mak et al. (ref. 10) supports trions, and shows a doping blue shift of the exciton. Hong et al. (ref. 11) and Liu et al. (ref. 32) could not be opened [C-009][C-010]. Refs. 34–37 were not read [C-012][C-014][C-013][C-015].

## 7. Methods

Thickness characterisation is sound, and the maps and line cuts show clear trends. The gaps are a 10 mW mapping power, no frequency reference, unspecified peak fitting, a power series on unlocated spots with one sweep each, no defect-sensitive measurement, and data for one flake only.

## 8. What would settle the open questions

The first three form the smallest set that addresses the Critical findings.

1. A defect-specific measurement at both ends of the gradient.
2. The same maps on several flakes and growths, with orientation to the gas flow.
3. A growth series with varied sulfur supply.
4. PL and Raman maps below 1 mW, with Si reference and reversed scan direction, decomposed into strain and doping.
5. Region-averaged PL spectra with fit constraints and uncertainties.
6. Corrected slopes, readable Fig. 4b axis, and located power-series spots.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: PL gradient across the flake | established |
| F-01: defect-density gradient forms in growth | not established |
| F-02: PL deconvolution identifies electron doping | established in part |
| F-03: doping from sulfur vacancies | not established |
| F-04: precursor depletion causes the gradient | not established |
| E-07: vacancies confirmed responsible | not established |
| G-02: platform across defect densities | not established |
| G-03: route to controlled defect density | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | No visible contrast in OM and SEM | 1 | Supported | none | High |
| A-02 | Monolayer step height | 1 | Supported | none | High |
| A-03 | Thickness is not the cause | 1 | Partially Supported | Minor | High |
| B-01 | PL intensity gradient | 2 | Supported | none | High |
| B-02 | Which component dominates | 2 | Contradicted | Major | Medium |
| B-03 | A-exciton red shift and gap narrowing | 2 | Partially Supported | Minor | Medium |
| B-04 | Are the example spectra characteristic | 1 | Contradicted | Major | High |
| B-05 | Trion binding energy | 1 | Partially Supported | Minor | High |
| B-06 | Exciton binding energy of 140 meV | 1 | Unsupported | Minor | Medium |
| C-01 | Strain set aside | 2 | Unsupported | Major | Medium |
| C-02 | Sulfur vacancies as donors | 2 | Partially Supported | Major | Medium |
| C-03 | Quenching mechanism | 2 | Unsupported | Minor | Medium |
| C-04 | Non-radiative trion decay at vacancies | 2 | Unsupported | Minor | Medium |
| D-01 | Raman intensity gradient | 1 | Supported | none | High |
| D-02 | Caption says decrease | 1 | Supported | none | High |
| D-03 | Twofold greater A1g increase | 1 | Contradicted | Minor | High |
| D-04 | Raman slopes | 2 | Contradicted | Minor | High |
| D-05 | Mode sensitivity to doping | 1 | Supported | none | High |
| D-06 | Raman: doping is primary cause | 2 | Partially Supported | Major | Medium |
| D-07 | Strain cannot explain the A1g shift | 1 | Supported | none | Medium |
| D-08 | Doping enhances Raman intensity | 2 | Unsupported | Minor | Medium |
| D-09 | Density change across the flake | 2 | Partially Supported | Major | Medium |
| D-10 | Agreement with literature range | 1 | Cannot Evaluate | Minor | Low |
| E-01 | Power-law exponent | 1 | Partially Supported | Minor | High |
| E-02 | Saturation in the defective spot | 2 | Partially Supported | Minor | Medium |
| E-03 | Faster red shift above 1 mW | 2 | Partially Supported | Minor | Medium |
| E-04 | E2g offset between spots | 2 | Contradicted | Major | Medium |
| E-05 | Two regimes in A1g | 2 | Supported | none | Medium |
| E-06 | Lattice heating explanation | 2 | Unsupported | Minor | Medium |
| E-07 | Vacancies confirmed as cause | 2 | Unsupported | Critical | High |
| F-01 | A defect-density gradient forms in growth | 2 | Unsupported | Critical | Medium |
| F-02 | PL fits identify electron doping | 2 | Partially Supported | Major | Medium |
| F-03 | Doping originates from sulfur vacancies | 2 | Unsupported | Critical | Medium |
| F-04 | Precursor depletion | 2 | Unsupported | Critical | Medium |
| F-05 | Temperature gradient excluded | 2 | Unsupported | Minor | High |
| F-06 | Upstream flakes larger | 1 | Unsupported | Minor | Medium |
| F-07 | Morphology variation across the wafer | 1 | Unsupported | Minor | High |
| G-01 | Priority claim | 2 | Cannot Evaluate | Minor | Low |
| G-02 | Platform across defect densities | 2 | Unsupported | Critical | Medium |
| G-03 | Tunable, controlled synthesis | 3 | Unsupported | Critical | High |
| G-04 | Surface activation for catalysis | 2 | Unsupported | Minor | High |
| G-05 | Data deposit | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chakraborty et al. 2012 | full_text | confirmed |
| C-002 | Michail et al. 2016 | full_text | confirmed |
| C-003 | Mak et al. 2013 | full_text | confirmed |
| C-004 | Mouri et al. 2013 | full_text | confirmed |
| C-005 | Kim et al. 2014 | full_text | confirmed |
| C-006 | Khalid et al. 2023 | full_text | confirmed |
| C-007 | Lanzillo et al. 2013 | full_text | confirmed |
| C-008 | Klots et al. 2014 | full_text | confirmed |
| C-009 | Hong et al. 2015 | none | unverified |
| C-010 | Liu et al. 2014 | none | unverified |
| C-011 | Zenodo record 23949233 | none | unverified |
| C-012 | Kukucska and Koltai 2017 (paper ref. 34) | none | unverified |
| C-013 | Bhuyan et al. 2022 (paper ref. 36) | none | unverified |
| C-014 | Schmidt et al. 1992 (paper ref. 35) | none | unverified |
| C-015 | Ko et al. 2015 (paper ref. 37) | none | unverified |

## Appendix C: Limits of this review

- The Zenodo data were not reachable, so every number read from a figure comes from pixel positions and colours, not from the data.
- Colour-map values are medians over thirds of the flake; "pristine" and "defective" positions are not given by the paper.
- Refs. 11 and 32 could not be opened; refs. 34–37 and the background references were not read.
- The strain–doping estimate uses coefficients measured on exfoliated, not CVD, samples at different excitation wavelength.
- The novelty search (G-01) was brief.
