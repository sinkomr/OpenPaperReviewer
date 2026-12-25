# Review of "Emergent Quantum Geometric Phases in Holey Graphene"

| | |
|---|---|
| Paper | arXiv:2609.39500v2 |
| Notices on the paper | none found on the arXiv landing page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetotransport in encapsulated graphene with square antidot lattices (periods 100–400 nm shown, two devices). It establishes the main antidot commensurability peak and fine oscillations on that peak whose period is close to one flux quantum per lithographic cell. It does not establish that these are Brown-Zak oscillations, that a hierarchy of periods at √2a, 2a and 3a exists, or that the data violate the classical-regime criterion. The most important reason is that the discriminating test for Brown-Zak oscillations, maxima at fields that do not move with carrier density, is not shown, and the Fig. 3c traces indicate that the maxima do move.

**In plain language.** The authors punched regular arrays of tiny holes into graphene and saw resistance bumps when electrons' circular paths fit around the holes; that part is solid. Small ripples on top of the bumps are also real, but the data shown do not prove they have the quantum origin the paper gives them. One headline statement about a theoretical limit is wrong by the paper's own numbers.

## 2. What the paper establishes

- The single-antidot commensurability peak at a ≈ 2R_c in all regions shown (B-01), present down to 0.45e12 cm^-2 (B-08), with Shubnikov-de Haas fans at higher field (B-05).
- Fine oscillations on that peak that fade by about 15 K (C-01). Their period does not depend on density within the scatter (C-03), matches one flux quantum per cell to within 6 % (C-04), and is neither Shubnikov-de Haas nor classical (C-06).
- My independent re-analysis of the plotted traces supports the reality of the main ripple: it is periodic and, after a field offset of about 0.01–0.02 T (also seen in the smooth trace), mirrors between +B and −B. This is a strength of the data.

## 3. Main problems

### 3.1 Critical

#### I-1: The Brown-Zak identification is not shown (C-05, E-02)

Brown-Zak maxima occur at rational flux per cell, at the same fields for every density (Huber et al. [C-004]; Krishna Kumar et al. [C-005]). The paper shows only that the period is density independent. Each of the 12 Fig. 3c traces has a field-symmetric comb of maxima (after a small offset), but the combs at different densities do not line up (adjacent-density correlation −0.57 to +0.67; pooled phase coherence 0.38 against 0.97 within a trace). The cited Brown-Zak studies also report oscillations periodic in 1/B, mainly below one flux quantum per cell, not periodic in B at 6–20 quanta as here. Quantized periodic orbits in antidot arrays give oscillations whose phase depends on energy and which damp exponentially on warming ([C-006]; the paper's own reference [25], [C-002]); this alternative is not tested. The "moiré-like spectra" claim rests on the identification, since no satellite point or gap is seen. Limits: digitized figure data, unknown sweep order, one device. *Resolve:* a dense Rxx(B, n) map showing whether ripple maxima are vertical lines.

#### I-2: The higher-order bands and the dynamic-lattice mechanism are not established (C-07, C-08)

The labelled band frequencies are 2.25, 4.4 and 8.6 times the fundamental (75 nm) and 2.3 and 4.7 (100 nm), not 2, 4 and 9 (against lithographic lengths they agree within 8 %). Each FFT column is scaled to its own maximum and no noise floor is shown. The Fig. 2 trace of the same region has weak weight near the 2a frequency around 1 T (1.3–1.8 Ohm, against about 20–30 Ohm for the main ripple), nothing clearly above neighbouring bands at √2a or 3a, and no consistent ±B phase. The mechanism that replaces the antidot density by n_a/k is asserted, not derived, and a magnetic field does not change the lattice. *Resolve:* unnormalized spectra with a noise floor, both field signs, repeat sweeps, stated window and density.

#### I-3: The criterion said to be violated is satisfied (B-09, B-10)

With the paper's own formula, at 0.45e12 cm^-2 λF = 52.8 nm and λF/2π = 8.4 nm, far below D = 50 nm; the data shown at that density are for D = 100 nm. The cited source [C-001] reports that the classical regime sets in when λF ≈ a − d, and shows peaks in some samples at λF = 75 nm; these data do not go beyond that. The conclusion that the quantum-classical transition is more gradual than reported therefore does not follow. *Resolve:* remove the claim, or measure the density at which H1 disappears in each region and compare λF with D.

### 3.2 Major

#### I-4: H2 and H9 are not resolved, and broadening is not tested (B-02, B-03)

In Fig. 2, H2 sits at a resistance minimum and nothing separate appears at H9; both exist only as components of a fit with no stated parameters. H1 and a broad inner maximum are resolved. Broadening by several orbit families is plausible [C-008] but not tested.

#### I-5: Quality and ballisticity of the patterned regions are unmeasured (A-01, B-11, E-03)

Mobility is given for pristine regions only; SEM images are of h-BN test flakes. The peaks show ballistic orbits about one antidot, not preserved intrinsic properties, suppressed edge scattering, scalability or a moiré platform.

#### I-6: Theory and simulation do not carry the mechanism (C-09, D-03, C-10)

Eqs. (2)–(4) give gap positions that move with density, unlike Brown-Zak maxima. The simulation shows a drift from a toward √2a without 2a or 3a bands, and its caption contradicts the text on the direction. Coherence over many cells rests on the unestablished bands.

#### I-7: No quantum-geometric phase is measured (E-01)

What is measured is a flux periodicity.

## 4. Minor and cosmetic points

- Fig. 3a's dashed line matches a = 200 nm, not the 150 nm region stated, and its 4–8 kOhm scale differs from the ~1 kOhm of Fig. 2 (B-06).
- l_mfp ≳ 1 µm holds only above about 0.7e12 cm^-2 (A-02).
- For a = 100 nm the antidot density is 8, not more than 10, times below n* (A-03).
- No edge-roughness measurement (A-04).
- "Kac's theorem" for phase-volume conservation should be Liouville; the cited article was not read (B-04).
- Weak localization at 50 nm is not tested (B-07).
- Ripples "across all" peaks are clear only on H1 (C-02).
- Simulation shows only an H1-like peak, with a coarse FFT (D-01, D-02).
- The two GaAs references given for the first observation of Brown-Zak oscillations report commensurability and quantized periodic orbits in their abstracts (E-04).
- Moiré Brown-Zak oscillations do not need sub-kelvin temperatures (E-05).
- "Extended Data" is cited but absent; no Θ = 300 nm data are shown although listed; no data or code statement; Fig. 3a uses a cyclic colour map.

## 6. References

Sandner [4] does not support the use made of it. Weiss 1991 and 1993 [24, 25] do not report Brown-Zak oscillations in their abstracts. Krishna Kumar [17] and Huber [19] support the existence of Brown-Zak oscillations and supply the position test the paper omits. Power [5] supports multi-antidot states; Jessen [41] supports the framing only in part. Kac [36] could not be read.

## 7. Methods

Sound: several periods per device, density and temperature series, disorder-averaged simulation. Gaps: patterned-region characterization; undisclosed FFT window and background; column-normalized spectra; no position or field-symmetry test; no data or code.

## 8. What would settle the open questions

1. (Critical) Dense Rxx(B, n) map of the fine structure, one sweep direction: fixed-field maxima or not.
2. (Critical) Unnormalized FFT amplitudes with noise floor, ±B and repeat sweeps, window stated.
3. (Critical) Correction of the criterion statement; H1 disappearance density per region.
4. Temperature dependence of ripple amplitude compared with periodic-orbit and miniband predictions.
5. Patterned-region mobility and SEM of the measured devices; corrected Fig. 3a.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: high-quality lattices preserving intrinsic properties | established in part |
| B-01: H1 at a ≈ 2Rc | established |
| B-02: H1, H2, H4, H9 resolved | established in part |
| B-03: broadening from multiple orbits | established in part |
| B-09: classical criterion violated | contradicted |
| B-10: more gradual transition | not established |
| B-11: firmly ballistic, edge scattering suppressed | established in part |
| C-03: density-independent period | established |
| C-04: period matches lithography | established |
| C-05: Brown-Zak oscillations | not established |
| C-07: bands at √2a, 2a, 3a | not established |
| C-08: field-dependent effective density | not established |
| E-01: geometric phase measurable | established in part |
| E-02: moiré-like spectra generated | not established |
| E-03: tunable moiré platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Quality of the patterned lattices | 2 | Partially Supported | Major | Medium |
| A-02 | Pristine-region quality | 1 | Partially Supported | Minor | Medium |
| A-03 | Antidot density scale | 1 | Partially Supported | Minor | High |
| A-04 | Cryo-etching and edge roughness | 2 | Unsupported | Minor | Medium |
| B-01 | H1 antidot peak | 1 | Supported | none | High |
| B-02 | Resolved H1, H2, H4, H9 | 2 | Partially Supported | Major | High |
| B-03 | Broadening by multiple orbits | 2 | Partially Supported | Major | Medium |
| B-04 | Kac mechanism | 1 | Partially Supported | Minor | Low |
| B-05 | Shubnikov-de Haas fan | 1 | Supported | none | High |
| B-06 | Dashed H1 line in Fig. 3a | 1 | Contradicted | Minor | High |
| B-07 | Zero-field peak as weak localization | 2 | Partially Supported | Minor | Medium |
| B-08 | Peaks down to 0.45e12 | 2 | Supported | none | High |
| B-09 | Breakdown criterion | 3 | Contradicted | Critical | High |
| B-10 | More gradual quantum-classical transition | 3 | Unsupported | Critical | High |
| B-11 | Ballistic limit and suppressed edge scattering | 2 | Partially Supported | Major | Medium |
| C-01 | Thermal suppression | 1 | Supported | none | High |
| C-02 | Ripples across all peaks | 2 | Partially Supported | Minor | Medium |
| C-03 | Density-independent period | 2 | Supported | none | Medium |
| C-04 | Period matches lithography | 2 | Supported | none | High |
| C-05 | Identification as Brown-Zak | 2 | Unsupported | Critical | Medium |
| C-06 | Not SdH or classical | 1 | Supported | none | Medium |
| C-07 | Higher bands at √2a, 2a, 3a | 3 | Unsupported | Critical | Medium |
| C-08 | Field-dependent effective density | 3 | Unsupported | Critical | Medium |
| C-09 | Wannier-based derivation | 2 | Unsupported | Major | Medium |
| C-10 | Coherence across many cells | 2 | Unsupported | Major | Medium |
| D-01 | Simulation reproduces features | 2 | Partially Supported | Minor | High |
| D-02 | Simulated H1 period | 2 | Partially Supported | Minor | Medium |
| D-03 | Simulated rescaling | 2 | Unsupported | Major | High |
| E-01 | Geometric phase measurable | 2 | Partially Supported | Major | Medium |
| E-02 | Moiré-like spectra generated | 2 | Unsupported | Critical | Medium |
| E-03 | Platform | 2 | Partially Supported | Major | Medium |
| E-04 | Brown-Zak first observed in GaAs | 1 | Unsupported | Minor | Medium |
| E-05 | No sub-kelvin demands | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sandner, A. et al., Ballistic Transport in Graphene Antidot Lattices, Nano Letters 15, 8402 (2015) | full_text | confirmed |
| C-002 | Weiss, D. et al., Quantized periodic orbits in large antidot arrays, Physical Review Letters 70, 4118 (1993) | abstract | confirmed |
| C-003 | Weiss, D. et al., Fabrication and characterization of deep mesa etched anti-dot superlattices in GaAs-AlGaAs heterostructures, Applied Physics Letters 58, 2960 (1991) | abstract | confirmed |
| C-004 | Huber, R. et al., Band conductivity oscillations in a gate-tunable graphene superlattice, Nature Communications 13, 2856 (2022) | full_text | confirmed |
| C-005 | Krishna Kumar, R. et al., High-temperature quantum oscillations caused by recurring Bloch states in graphene superlattices, Science 357, 181 (2017) | full_text | confirmed |
| C-006 | Hackenbroich, G. and von Oppen, F., Semiclassical theory of transport in antidot lattices, arXiv (1994) | full_text | confirmed |
| C-007 | Jessen, B. S. et al., Lithographic band structure engineering of graphene, Nature Nanotechnology 14, 340 (2019) | abstract | confirmed |
| C-008 | Power, S. R. et al., Electron trajectories and magnetotransport in nanopatterned graphene under commensurability conditions, Physical Review B 96, 075425 (2017) | full_text | confirmed |
| C-009 | Kac, M., Random Walk and the Theory of Brownian Motion, The American Mathematical Monthly 54, 369 (1947) | metadata | unverified |

## Appendix C: Limits of this review

- Extended Data, raw data and code were not available.
- The re-analysis of Figs. 2 and 3c uses traces read from the PDF vector paths, not raw data; densities of individual Fig. 3c curves, sweep directions and the FFT settings are unknown.
- Weiss 1991 and 1993 and Jessen 2019 were read as abstracts only; Kac 1947 was not read. Statements about Liouville's theorem and magnetic translations are from standard physics, not from an opened source.
- Phases 0–6 were done by one agent; Phase 7 separately.
