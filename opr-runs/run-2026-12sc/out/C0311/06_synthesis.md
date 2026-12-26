# Review of "High-Temperature Superconductivity of the Fe-Se-H compound"

| | |
|---|---|
| Paper | arXiv:2608.27349v2 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that an FeSe crystal crumbled to powder under hydrogen at 180 °C and that the powder is superconducting at 3.6-25 K and at 295 K, with Tc about 340 K. The evidence is the field dependence of the derivative microwave absorption in an EPR spectrometer. The spectra are real measurements and are curved at all temperatures, but superconductivity is not shown at any of them. The most important reason: nothing distinguishes these curves from a non-superconducting background (the 25 K and 295 K traces have nearly the same shape, and there is no blank or control), and the one quantitative argument, a vortex-counting relation, uses a vortex's area where the particle's area belongs. The rising integrated absorption in Fig. 3b depends on a constant offset between Figs. 2 and 3a, which the paper does not mention.

**In plain language.** The authors heated a small crystal in hydrogen, got a powder, and measured how it absorbs microwaves in a magnetic field. They read the curves as room-temperature superconductivity. The measurements do not show that: the material was never identified, no standard superconductivity test was done, and key steps of the analysis do not hold up.

## 2. What the paper establishes

- A crystal treated in H2 became a powder (B-01), and that powder gives broad, curved dP/dH traces at 3.6, 25 and 295 K that persist at 25 K (D-01, D-08).
- The FeSe crystal's curved signal is absent at 11 K, above its Tc, apart from resonances (C-03). This is a sound positive and negative reference for the instrument on that crystal.
- The signal is a field derivative of absorbed power (C-01).
- The background statement on high-pressure hydrides (A-02) and the up to 15% compression in hydrogenated Fe(Te,Se) (A-04) are supported.

## 3. Main problems

### 3.1 Critical

#### I-1: The material is not identified (B-03)

No diffraction, composition or hydrogen measurement shows that hydrogen entered the sample or that a new compound formed (Sec. 2). Magnetic secondary phases are common in off-stoichiometric FeSe [C-018]. Resolve with XRD, elemental analysis and a hydrogen assay.

#### I-2: A curved microwave signal is taken as superconductivity (C-02, D-05, D-09, G-01, G-02)

Vortices can produce field-dependent absorption; the converse is not shown. Low-field and field-dependent microwave absorption also occur in magnetic materials [C-019], and resonator or normal-state losses are not excluded by any blank. From the digitized points, the 25 K and 295 K traces correlate at 0.986 in shape (the 295 K one is about 1.9 times larger), and no temperature is shown at which the signal appears or vanishes. That gives no basis for Tc > 295 K, nor for superconductivity at 25 K, nor for the conclusions that follow (first room-temperature iron-based superconductor, 37-fold Tc increase). The authors' crystal study, read as a preprint, establishes Tc by magnetometry [C-015]; the powder has no such measurement. Resolve with magnetization and resistance against temperature on the powder, plus blank and control spectra.

#### I-3: The vortex argument does not hold (E-04, E-06, E-07, G-04, F-02)

- The step in external field that admits one flux quantum into a particle is about Φ0/(μ0 A), with A the particle cross-section. For 200 µm (Sec. 2): δH = 2.07e-15 Wb / (4π×1e-7 H/m × 3.1e-8 m²) = 0.052 A/m = 6.6e-4 Oe, not 20 Oe. Eqs. (1)-(3) use π λ²/4 instead.
- With the paper's own inputs Eq. (3) gives 25.5 Oe, not 22.5 Oe. The cited source for λ(0) = 0.9 µm, read as a preprint, gives no λ [C-016]; measurements give an in-plane value of about 400-445 nm [C-017, C-020]; 400 nm moves the result to 66-96 Oe (445 nm: 53-77 Oe).
- The ripples have a median peak spacing of 19 Oe at 3.6, 25 and 295 K (with moderate smoothing) but no spectral line near 20 Oe, come from one sweep per temperature, and were measured with unstated settings; the same authors' crystal work used 20 Oe modulation [C-015] (possible instrumental origin: hypothesis).
- Tc = 340 K is 295 K divided by the crystal's T/Tc = 0.87; with Tc = 8.8 K for the crystal the same steps give 371 K.

Resolve with repeated low-modulation sweeps against a blank and a measured transition.

### 3.2 Major

#### I-4: Resemblance to the superconducting crystal is superficial (D-02)

Both sets are broadly U-shaped, but the crystal's curvature disappears above Tc and its low-field signal changes sign; the powder does neither, and at 295 K its minimum lies elsewhere.

#### I-5: The integrated absorption depends on an added constant (D-03, D-04)

Fig. 3a equals the 295 K trace of Fig. 2 plus about 2.2e5 a.u. (correlation 0.9995). Fig. 3b is its integral. Integrating Fig. 2's trace instead gives a curve that rises, falls below zero and returns to about zero, so the statement that absorption rises monotonically to 6000 Oe, and its vortex-density reading, are not established. The true baseline is unknown.

![Offset between Fig. 2 and Fig. 3a and its effect on the integral](figures/offset.png)

*What to look at: the two left curves differ by a constant; only the offset one integrates to a monotonic curve. Redrawn from vector data of Figs. 2 and 3 of Bondarenko et al., arXiv:2608.27349v2; digitized and integrated by this review.*

#### I-6: The fine structure is one sweep, weakly periodic (E-02)

Spacings in Figs. 7-9 range from 9 to 29 Oe. The panels are windows of the Fig. 2 sweep (see section 4).

#### I-7: Equal periods do not give equal reduced temperature (F-01)

The step assumes the powder and crystal share λ(0) and λ(T), while the paper argues their electronic states differ. The model would also predict a period 2.3 times longer at 3.6 K than at 295 K, which is not seen.

#### I-8: λ input and downstream implications (E-05, G-03, G-05)

λ is not in the cited source. The compression mechanism has no lattice data for this sample, and in the cited Fe(Te,Se) work the 15% compression (250 °C) came with loss of the 14 K phase [C-011]. The device implication follows only from room-temperature superconductivity.

## 4. Minor and cosmetic points

- E-01: the "higher field resolution" panels are the Fig. 2 sweep re-plotted (same 1.47 Oe grid and values).
- B-02, D-07: compression as the cause of crumbling and a surface oxide are untested.
- D-06: the 3400 Oe minimum applies at 295 K; "broadened resonance" is untested.
- E-03: crystal ripples have no 11 K comparison window.
- C-05: crystal minima are at about 1750-2350 Oe, not 1300 Oe.
- F-03: Δ(0) is 51.6 meV (Conclusion 3: 52 meV), not 54 meV.
- A-03: the 50 K example is organic-ion intercalation; proton gating reaches 44 K.
- A-01, A-05, C-04: refs. 4-5 do not concern raising Tc; the Jc factor is 4-30 by field; 1400 Oe corresponds to g = 4.8.

![Figs. 7-9 against the Fig. 2 points](figures/zoom_overlay.png)

*What to look at: the line of each panel passes through the Fig. 2 points. From vector data of Figs. 2 and 7-9 of Bondarenko et al., arXiv:2608.27349v2; overlaid after removing one constant per panel.*

## 6. References

[15] (preprint) supports the crystal data but not the inference that any nonlinear curve means superconductivity; it gives minima at 2000-2500 Oe and g = 4.8. [16] (preprint) has no penetration depth. [11] supports 15% compression (at 250 °C) and Jc up to 30 times. [8] and [9] support 44 K and 50 K, the latter without hydrogen doping. [5] does not support its use. Books [12], [14], reference [10] and reference [13] were not read.

## 7. Methods

Sample treatment conditions are stated, and a crystal with known Tc was measured on the same instrument. Gaps: no characterization of the powder; no blank, control or independent method; an undisclosed offset before integration; fine structure read from single sweeps with unstated modulation; a flux relation with the wrong area; no uncertainties, data statement or repeats.

## 8. What would settle the open questions

Smallest set for the Critical findings (items 1-3):

1. M(T), zero-field-cooled and field-cooled, 2-350 K, and resistance of a pressed or contacted sample.
2. XRD, composition and hydrogen content of the same powder.
3. Empty-resonator and control-powder spectra with identical settings.
4. Repeated up and down narrow sweeps at modulation about 1 Oe.
5. Raw spectra with baseline and processing steps.
6. A second preparation.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: New compound Fe-Se-H | not established |
| C-02: Nonlinear field dependence means superconductivity | not established |
| D-02: Powder curves resemble crystal's | established in part |
| D-05: U shape at 295 K gives Tc > 295 K | not established |
| D-09: Powder superconducts above 3×8 K | not established |
| E-02: Quasi-periodic ~20 Oe structure | established in part |
| E-04: Caused by vortices at 295 K | not established |
| E-06: Calculated period matches, vortices counted | contradicted |
| E-07: Evidence of type-II superconductivity | not established |
| F-02: Tc = 340 K | not established |
| G-01: Room-temperature superconductivity obtained | not established |
| G-02: 37-fold Tc increase | not established |
| G-04: EPR visualizes vortices to 295 K | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Hydrogen as a route to higher Tc | 1 | Partially Supported | Cosmetic | Medium |
| A-02 | 205-250 K hydrides under pressure | 1 | Supported |  | Medium |
| A-03 | Ambient-pressure H-doped record about 50 K | 1 | Partially Supported | Minor | High |
| A-04 | Up to 15% lattice compression in Fe(Te,Se) | 2 | Supported |  | Medium |
| A-05 | Jc x30 and Tc +1 K in prior work | 2 | Partially Supported | Cosmetic | High |
| B-01 | Crystal became ~200 µm powder | 1 | Supported |  | Medium |
| B-02 | Crumbling from internal compression | 2 | Unsupported | Minor | Medium |
| B-03 | A new compound Fe-Se-H formed | 3 | Unsupported | Critical | High |
| C-01 | Signal is dP/dH | 1 | Supported |  | Medium |
| C-02 | Nonlinear field dependence implies superconductivity | 3 | Unsupported | Critical | High |
| C-03 | Crystal signal flat at 11 K | 1 | Supported |  | High |
| C-04 | Resonances at 1400 and 3400 Oe, g = 4.2 and 2.0 | 1 | Partially Supported | Cosmetic | High |
| C-05 | Crystal minima near 1300 Oe | 1 | Contradicted | Minor | High |
| D-01 | Powder curves are nonlinear and U-shaped | 2 | Supported |  | High |
| D-02 | Powder curves resemble the superconducting crystal's | 2 | Partially Supported | Major | High |
| D-03 | Absorbed power rises monotonically with field | 2 | Unsupported | Major | High |
| D-04 | P(H) explained by vortex density | 3 | Unsupported | Major | High |
| D-05 | Unchanged U shape means Tc above 295 K | 3 | Unsupported | Critical | High |
| D-06 | Powder minimum at 3400 Oe, broadened resonance | 2 | Partially Supported | Minor | Medium |
| D-07 | Surface oxide on particles | 2 | Unsupported | Minor | High |
| D-08 | Powder signal nonlinear at 25 K | 1 | Supported |  | High |
| D-09 | Powder superconducting above 3 x 8 K | 3 | Unsupported | Critical | High |
| E-01 | Narrow-range recordings give higher resolution | 2 | Contradicted | Minor | High |
| E-02 | Quasi-periodic structure, ~20 Oe | 2 | Partially Supported | Major | Medium |
| E-03 | Crystal shows ~20 Oe structure at 7 K | 2 | Partially Supported | Minor | Medium |
| E-04 | Ripples caused by vortices at 295 K | 3 | Unsupported | Critical | High |
| E-05 | λ of FeSe about 1 µm from ref. 16 | 1 | Contradicted | Major | Medium |
| E-06 | Calculated period matches; ripples count vortices | 3 | Contradicted | Critical | High |
| E-07 | Ripples are evidence of type-II superconductivity | 3 | Unsupported | Critical | High |
| F-01 | Equal periods imply equal λ at equal T/Tc | 3 | Unsupported | Major | High |
| F-02 | Tc = 340 K | 3 | Unsupported | Critical | High |
| F-03 | Gap 54 meV | 2 | Contradicted | Minor | High |
| G-01 | Room-temperature superconductivity obtained | 3 | Unsupported | Critical | High |
| G-02 | Hydrogenation raises Tc 37-fold | 3 | Unsupported | Critical | High |
| G-03 | Cause is internal compression | 3 | Unsupported | Major | High |
| G-04 | EPR visualizes vortices up to 295 K | 3 | Unsupported | Critical | High |
| G-05 | Removes the need for cooling devices | 3 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. Kawae et al., Superconductivity in Palladium Hydride Systems, J. Phys. Soc. Jpn. 89, 051004 (2020) | abstract | confirmed |
| C-002 | S. Matsuishi et al., Structural analysis and superconductivity of CeFeAsO1-xHx, Phys. Rev. B 85, 014514 (2012) | abstract | confirmed |
| C-003 | C. Zhang et al., Role of hydrogen impurities in the high-Tc superconductivity of infinite-layer nickelates, Phys. Rev. B 112, 054512 (2025) | abstract | confirmed |
| C-004 | K. Miyakawa et al., Hydrogen-impurity-induced conductance peaks in constriction type Josephson junctions, Appl. Phys. Express 15, 013002 (2021) | abstract | confirmed |
| C-005 | Y. Watanabe et al., Uniaxial Negative Thermal Expansion in a Weak-Itinerant-Ferromagnetic Phase of CoZr2H3.49, J. Am. Chem. Soc. 148, 7895 (2026) | full_text | confirmed |
| C-006 | H. M. Syed, C. J. Webb, E. MacA. Gray, Hydrogen-modified superconductors: A review, Prog. Solid State Chem. 44, 20 (2016) | metadata | unverified |
| C-007 | S.I. Bondarenko et al., Hydrogen in superconductors (Review article), Low Temp. Phys. 50, 597 (2024) | full_text | confirmed |
| C-008 | Y. Meng et al., Protonation-induced discrete superconducting phases in bulk FeSe single crystals, Phys. Rev. B 105, 134506 (2022) | full_text | confirmed |
| C-009 | M. Z. Shi et al., FeSe-based superconductors with a superconducting transition temperature of 50 K, New J. Phys. 20, 123007 (2018) | full_text | confirmed |
| C-010 | A.I. Prokhvatilov et al., The effect of sorption of air and hydrogen components on the structural characteristics, Low Temp. Phys. 46, 181 (2020) | metadata | unverified |
| C-011 | S.I. Bondarenko et al., The impact of hydrogenation on structural and superconducting properties of FeTe0.65Se0.35 single crystals, Materials 14, 7900 (2021) | full_text | confirmed |
| C-012 | C.P. Poole, Electron spin resonance, Interscience (1967) | none | unverified |
| C-013 | M. J. Stephen, J. Bardeen, Viscosity of Type-II Superconductors, Phys. Rev. Lett. 14, 112 (1965) | metadata | unverified |
| C-014 | D. Saint-James, G. Sarma, E.J. Thomas, Type II Superconductivity, Pergamon (1969) | none | unverified |
| C-015 | S.I. Bondarenko et al., Determination of the properties of a superconducting single crystal FeSe using an EPR spectroscopy, Fiz. Nizk. Temp. 52, 1291 (2026) | full_text | confirmed |
| C-016 | S. Kasahara et al., Evidence for an Fulde-Ferrell-Larkin-Ovchinnikov State with Segmented Vortices in the BCS-BEC-Crossover Superconductor FeSe, Phys. Rev. Lett. 124, 107001 (2020) | full_text | confirmed |
| C-017 | S. Kasahara et al., Field-induced superconducting phase of FeSe in the BCS-BEC cross-over, Proc. Natl. Acad. Sci. USA 111, 16309 (2014) | full_text | confirmed |
| C-018 | A. J. Williams, T. M. McQueen, R. J. Cava, The stoichiometry of FeSe, Solid State Commun. 149, 1507 (2009) | full_text | corrected |
| C-019 | J. Liu et al., Strange memory effect of low-field microwave absorption in copper-substituted lead apatite, arXiv:2312.10391 (2023) | full_text | confirmed |
| C-020 | M. Abdel-Hafiez et al., Temperature dependence of lower critical field Hc1(T) shows nodeless superconductivity in FeSe, Phys. Rev. B 88, 174512 (2013) | full_text | confirmed |

## Appendix C: Limits of this review

- [15], [16], [8], [5], [7] were read as arXiv preprints; the findings on λ (E-05) rest on the preprint of [16].
- [1]-[4] were checked at abstract level; [6], [10], [12], [13], [14] were not read.
- Values from figures were read from the PDF's vector data; marker-centre offsets of a few 1e3 a.u. apply.
- No raw data, instrument settings for the powder, or supplementary material exist to check.
- The blank-control and baseline requirements are judgement without an opened benchmark.
