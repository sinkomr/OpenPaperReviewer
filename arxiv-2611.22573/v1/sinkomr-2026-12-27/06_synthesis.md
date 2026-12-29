# Review of "Targeted material doping to enable the formation and coherent propagation of Laser Induced Periodic Surface Structures (LIPSS): the ZnO paradigm"

| | |
|---|---|
| Paper | arXiv:2611.22573, v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows Yb-doped ZnO films, scans them with 1030 nm femtosecond pulses at 500 kHz, and reports coherent low-spatial-frequency ripples (LIPSS, period about 0.9 µm) that make the film conduct better along the ripples than across them. The micrographs establish that coherent ripples form on 5 wt% Yb2O3 films on fused silica and sapphire, and that the substrate strongly affects the result. The central causal statement, that free carrier density governs formation and propagation, is not established: carrier density is never varied with composition, structure, substrate and laser dose held fixed. The anisotropy is real in the probe readings, but the quoted parallel and perpendicular sheet resistances come from an in-line four-point probe on a square, which does not measure those two quantities for an anisotropic film. A model made for this review suggests the true anisotropy may be larger, and the true parallel resistance much lower, than reported.

**In plain language.** A laser can carve very fine parallel lines into a thin, transparent, conducting film, so that electricity flows more easily along the lines than across them. The paper shows such lines in one doped zinc oxide film. It does not show that the number of free electrons is what makes them form. The reported electrical numbers need to be measured with a method suited to a material whose conduction differs with direction.

## 2. What the paper establishes

- Yb doping raises carrier density and conductivity of the PLD films (A-01), and lower oxygen pressure raises them further (A-14); Table 2 is internally consistent and its three points lie on a line (A-15).
- Doping removes the c-axis texture of the undoped film (A-10); NIR free-carrier absorption follows the expected order (A-13, A-17); films at 5 and 10 wt% are richer in Yb than their targets (A-07).
- Ripples near 0.9 µm appear on doped films (B-01). On fused silica they are coherent where on soda-lime glass they are confined to spot edges (C-01). On sapphire, fine irregular ripples give way to regular 0.9 µm ripples between 441 and 489 mJ/cm2 (C-09), without cracking in the fields shown (C-10).
- A cross-section shows ridges of roughly film height separated down to the substrate (C-07).
- The ITO and FTO background statements used for contrast agree with the opened FTO study (E-03, E-04).

Sound practice shown: spot size measured by a stated method, fluence defined, processed squares electrically isolated, RBS against a reference with a stated uncertainty.

## 3. Main problems

### 3.1 Critical

#### I-1: The role of free carrier density is not isolated (B-07, B-02, B-05, B-06, B-08, B-09)

- Doping changes Yb content, texture, grain size and defects together with carrier density (Figs. 2, 3; Table 1).
- At nearly equal density the outcome differs: 1 and 5 wt% on glass (3.4e19 and 3.0e19 cm-3) differ in morphology, and 5 wt% on glass and on silica differ strongly (Fig. 5).
- Coherent ripples are reported at about 3e19 (Fig. 5c) and in films grown at lower pressure (about 1.9e20 on glass), with no reported difference attributed to density.
- The suggested threshold of 1e19 cm-3 lies between 9.3e18 (10 wt%, faint ripples) and 8.8e18 (undoped, none), a 6 % difference, using values from Table 1 rows that are inconsistent (I-4). The 10 wt% film, which shows faint ripples, is itself at 9.3e18.
- The undoped control shown is one optical micrograph at a different line spacing and speed (20 µm, 1 m/s against 4 µm, 2.5 m/s).
- The supporting remark that about 1e20 cm-3 is near metallic at 1030 nm does not hold: a Drude estimate (assumed m* = 0.24–0.35 m0, ε∞ = 3.5–4) gives 0.9e21–1.5e21 cm-3, and the film grown like the 3.55e20 cm-3 one still transmits about 76 % on fused silica (Fig. 6). This remark is a parenthesis and no conclusion rests on it (B-10, Minor).
- Coherence "above 1e19" is shown only for 5 wt% films on silica and sapphire, in fields of tens of µm.

The narrower statement the data carry is that some Yb-doped ZnO films form coherent LSF-LIPSS under these conditions while the one undoped film shown does not. To resolve it: vary density at fixed Yb content and structure (for example by O2 pressure) on one substrate, process all at matched dose, and report thresholds and coherence.

### 3.2 Major

#### I-2: The sheet resistances along and across the ripples are not measured by this method (D-01, D-02, D-04, D-05)

The probe has a single 1.27 mm spacing on a 6 × 6 mm² square; it is taken to be an in-line array, the instrument's geometry, which the paper does not state and whose maker's pages could not be opened [C-010, unverified]. For an infinite anisotropic sheet such an array reads the same value, √(R∥R⊥), in both orientations [C-001]; on a finite square the difference arises through the boundaries. The calculation in methods topic 3 (centred, aligned probe, uniform film) maps readings of 2, 8 and 89 to true ratios of about 6, 100 and 10^4, with R∥ read too high by about 2, 9 and 100 times. At 500 mJ/cm2 this would mean R∥ near 105 Ω/□ rather than 920 Ω/□. These corrected values are conditional on the model and are not a substitute for measurement. The authors' own earlier FTO study reports a microprobe cross-check in which R∥ differed by only about 2.6 times [C-002]; no such check is given for ZnO, but it is a reason to hold the corrected values loosely. The qualitative result, higher conductance along the ripples, stands. Each fluence has one value, without uncertainty, repeat or raw data, and the ratio runs from 2 to 89 between 475 and 540 mJ/cm2.

#### I-3: Ridge narrowing does not account for a 16-fold rise in R∥ (D-03)

R∥/R0 = 1/f for a remaining cross-section fraction f. Fig. 8(b) shows f of about 0.6–0.7, giving about 1.5. A factor 16 would need f near 0.06. The image gives widths only, and no cross-section on sapphire shows the ridge height, so the explanation is not shown rather than refuted. Unless the ridges are much thinner than the film, either the probe reading overstates R∥ (I-2) or the ridge material or continuity is degraded. A cross-section at 500 mJ/cm2 and a bar-geometry measurement would decide.

#### I-4: Table 1 is internally inconsistent (A-05)

ρ should equal 1/(qnµ). Computed: 0.67, 0.036, 0.0116, 0.137 and 1.68 Ω cm for 0, 1, 2.5, 5, 10 wt%; printed: 0.396, 0.0185, 0.0604, 0.13, 0.35. The printed 2.5 wt% resistivity is also 9.8 times its sheet resistance times 335 nm. The carrier densities that enter the threshold argument come from this table.

#### I-5: Causes of morphology are not separated, and thickness is not studied (C-02, C-03, C-04, C-05)

Substrates differ in thermal expansion, softening and composition as well as conductivity; stress from expansion mismatch could explain cracking on silica (hypothesis). The 350 fs and 800 fs images differ in fluence by 32 %. No electrical data accompany the 800 fs area. All films are about 350 nm, so no thickness role can be seen.

#### I-6: The composition result has no data (E-01)

The statement that Yb/Zn is unchanged up to 590 mJ/cm2, on which the contrast with ITO and FTO rests for ZnO, has no EDX values, figure or table.

#### I-7: Preservation of ZnO's functional properties is not tested (A-02)

Only transmission and transport are measured, and the film structure changes strongly on doping.

## 4. Minor and cosmetic points

- A density near 1e20 cm-3 is not close to metallic behaviour at 1030 nm (B-10).
- Pulse separation at 500 kHz is 2 µs, not 2 ns (B-04).
- (100) is allowed in wurtzite; it is not "symmetry-forbidden" (A-11). The text cites Fig. 3 for disorder at 5 wt%, which Fig. 3 does not contain.
- "About hundred times" (Introduction), "several times" (abstract) and "about ten times" (conclusion) should be one value with its condition (D-06).
- The sentence saying propagation "does compromise" properties appears to lack "not" or is otherwise garbled (D-07).
- Transparency of pure ZnO holds only above the band edge (A-03); fringe amplitude does not measure vacancies or density (A-04).
- Table 1 trends and their attribution to structure are uncertain (A-06, A-12); the grain-size statement lacks an undoped image (A-09).
- The Yb enrichment mechanism and the mass argument for laser-induced Yb rise are not tested (A-08, E-02); the intercept is not a measured undoped value (A-16).
- Weaker ablation at 1 wt% is not traceable to a cause (B-03); consistency with earlier work and the statement about earlier HSF results are only partly checkable (B-11, B-12).
- Cracks at 350 fs are shown but their electrical effect is not (C-06); sublimation is plausible, not demonstrated (C-08); Fig. S5 was not supplied (C-11).
- Broader applicability is not tested (E-05).
- Editorial: "[**]" placeholder reference (p. 5); Fig. 8(c) is labelled "(a)"; cracking on silica is cited to Fig. 7(b) instead of 7(a); "Ni" appears among the RBS elements; the contribution list includes a name absent from the author list.

## 6. References

Records of 51 of 52 references match; the one reported missing ([27]) is a DOI split over a line. [4] (full text) supports the FTO composition and carrier statements and documents the same probe procedure and a microprobe cross-check, without an analysis that converts probe readings into sheet-resistance components. [50] (abstract only) studied ZnO single crystals at 800 nm and explains the fine (HSF) ripples through photoexcited carriers. [3], [39], [41] and [52] could not be read. Miccoli et al. (2015) on four-probe measurement of anisotropic sheets is not cited and is relevant.

## 7. Methods

- Growth and transport: the low-pressure series is consistent and useful; Table 1 is not; no undoped film at the low pressure.
- Laser comparisons: comparisons change more than one thing; no thresholds or FFT periods reported.
- Four-point probing: not able to give the two sheet-resistance components.
- Composition: RBS ratios reported; NRA and EDX values absent.
- Structure and morphology: texture loss and the cross-section are sound; lattice-deformation argument is not.
- Replication, uncertainty, data: absent.

## 8. What would settle the open questions

1. Tensor-resolved resistance (patterned bars or Montgomery) on areas processed at 475, 500 and 540 mJ/cm2, repeated. Resolves I-2 and I-3.
2. A carrier-density series at fixed Yb content and structure, including an undoped film, at matched dose with thresholds and large-area coherence. This is the smallest set that resolves the Critical finding I-1.
3. Corrected Table 1 with raw Hall data, and Hall data on silica and sapphire.
4. EDX and NRA tables; Fig. S5; FFT periods.
5. Fluence series at 350 and 800 fs with crack density; substrate series that separates conductivity from expansion; a thickness series.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Yb doping raises carrier density and conductivity | established |
| B-06: coherent LSF-LIPSS above 1e19 cm-3 | established in part |
| B-07: key role of free carrier density | not established |
| C-01: coherent on silica, edge-only on soda-lime | established |
| C-02: substrate thermal conductivity plays a crucial role | established in part |
| C-04: pulse duration crucial for cracking | established in part |
| D-04: about ten times anisotropy with small penalty | established in part |
| D-05: large anisotropy easily generated | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Yb doping raises carrier density and conductivity | 2 | Supported |  | Medium |
| A-02 | Functional properties of pure ZnO preserved | 2 | Unsupported | Major | Medium |
| A-03 | Transmission of pure ZnO | 1 | Partially Supported | Cosmetic | High |
| A-04 | Density and crystal quality read from fringe amplitude | 1 | Partially Supported | Minor | Medium |
| A-05 | Table 1 electrical parameters | 1 | Contradicted | Major | High |
| A-06 | Carrier density peaks at 2.5 wt% | 2 | Partially Supported | Minor | Medium |
| A-07 | Films richer in Yb than targets | 1 | Supported |  | Medium |
| A-08 | Cause of the Yb enrichment | 1 | Partially Supported | Minor | Low |
| A-09 | Grain size against doping | 1 | Partially Supported | Minor | Medium |
| A-10 | Loss of c-axis texture on doping | 2 | Supported |  | High |
| A-11 | (100) called symmetry-forbidden | 1 | Contradicted | Minor | High |
| A-12 | Structure causes the fall in n and µ above 2.5 wt% | 2 | Unsupported | Minor | Medium |
| A-13 | NIR transmission at 5 and 10 wt% | 1 | Supported |  | High |
| A-14 | Low-pressure growth raises n | 1 | Supported |  | High |
| A-15 | Linear n against Yb2O3 content | 1 | Supported |  | Medium |
| A-16 | Intercept as oxygen-vacancy density of undoped film | 2 | Unsupported | Minor | Medium |
| A-17 | TCO-like spectra of optimized films | 1 | Supported |  | High |
| B-01 | LSF features at 1, 5, 10 wt% | 2 | Supported |  | Medium |
| B-02 | No LIPSS on the undoped film | 2 | Partially Supported | Major | Medium |
| B-03 | Weaker ablation at 1 wt% attributed to n and disorder | 1 | Unsupported | Minor | Medium |
| B-04 | Pulse separation quoted as 2 ns | 1 | Contradicted | Cosmetic | High |
| B-05 | Lower carrier-density limit of about 1e19 cm-3 | 2 | Unsupported | Major | High |
| B-06 | Coherent LSF-LIPSS above 1e19 cm-3 | 2 | Partially Supported | Major | Medium |
| B-07 | Key role of free carrier density demonstrated | 2 | Unsupported | Critical | Medium |
| B-08 | Low n at 10 wt% causes homogeneous melting | 2 | Unsupported | Major | Medium |
| B-09 | High rate, speed and n near 1e20 enable LSF-LIPSS | 2 | Unsupported | Major | Medium |
| B-10 | 1e20 cm-3 close to metallic at 1030 nm | 2 | Contradicted | Minor | High |
| B-11 | Perfect consistency with Dufft and Feng | 1 | Partially Supported | Minor | Medium |
| B-12 | Earlier ZnO work mainly saw HSF-LIPSS | 1 | Cannot Evaluate | Minor | Low |
| C-01 | Coherent on silica, edge-only on soda-lime | 2 | Supported |  | Medium |
| C-02 | Substrate thermal conductivity plays a crucial role | 2 | Partially Supported | Major | Medium |
| C-03 | Film thickness plays a crucial role | 2 | Unsupported | Major | High |
| C-04 | Pulse duration crucial for cracking | 2 | Partially Supported | Major | Medium |
| C-05 | 800 fs preserves conductivity | 2 | Unsupported | Major | High |
| C-06 | Cracks at 350 fs on silica stop conduction | 1 | Partially Supported | Minor | Medium |
| C-07 | Valleys reach the substrate | 1 | Supported |  | High |
| C-08 | Ablation mechanism is ZnO sublimation | 2 | Partially Supported | Minor | Medium |
| C-09 | HSF below, coherent LSF above about 460 on sapphire | 1 | Supported |  | Medium |
| C-10 | No cracking on sapphire | 1 | Supported |  | Medium |
| C-11 | Same-condition substrate comparison in SIF | 1 | Cannot Evaluate | Minor | High |
| D-01 | Anisotropy at 475 and 540 mJ/cm2 | 2 | Unsupported | Major | Medium |
| D-02 | R∥ = 920 Ω/□, R⊥ = 7.5 kΩ/□ at 500 mJ/cm2 | 2 | Unsupported | Major | Medium |
| D-03 | Factor 16 in R∥ explained by ridge cross-section | 2 | Unsupported | Major | Medium |
| D-04 | About ten times anisotropy with small penalty | 2 | Partially Supported | Major | Medium |
| D-05 | Easily generated large anisotropy, several times | 2 | Partially Supported | Major | Medium |
| D-06 | About a hundred times anisotropy | 2 | Unsupported | Minor | Medium |
| D-07 | Electrical properties of ridges and feasibility | 1 | Partially Supported | Minor | Medium |
| E-01 | Yb/Zn unchanged by laser processing | 2 | Cannot Evaluate | Major | High |
| E-02 | Yb rise expected from its mass | 1 | Unsupported | Minor | Medium |
| E-03 | Unlike ITO and FTO, where composition changes drive LIPSS | 1 | Supported |  | Medium |
| E-04 | ITO and FTO carry about 1e20 cm-3 | 1 | Supported |  | Medium |
| E-05 | Applies to macroscopic applications and other ZnO TCOs | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | I. Miccoli, F. Edler, H. Pfnür, C. Tegenkamp, The 100th anniversary of the four-point probe technique: the role of probe geometries in isotropic and anisotropic systems, J. Phys.: Condens. Matter 27, 223201 (2015) | full_text | confirmed |
| C-002 | G. Gomez-Munoz et al., Formation and Coherent Propagation of Femtosecond-Laser-Induced Periodic Surface Structures (LIPSS) in Fluorine-Doped Tin Oxide, ACS Appl. Mater. Interfaces 18, 36283 (2026) | full_text | confirmed |
| C-003 | D. Dufft, A. Rosenfeld, S. K. Das, R. Grunwald, J. Bonse, Femtosecond laser-induced periodic surface structures revisited: A comparative study on ZnO, J. Appl. Phys. 105, 034908 (2009) | abstract | corrected |
| C-004 | D. Klimm, S. Ganschow, D. Schulz, R. Fornari, The growth of ZnO crystals from the melt, arXiv:0712.1444 (2007); J. Cryst. Growth (2008) | full_text | confirmed |
| C-005 | C. Lopez-Santos et al., Anisotropic Resistivity Surfaces Produced in ITO Films by Laser-Induced Nanoscale Self-organization, Adv. Opt. Mater. 9 (2021) | metadata | unverified |
| C-006 | J. F. Ramos-Justicia et al., Tuning optical and electrical properties of zinc oxide PLD films, Ceram. Int. 52, 1132 (2026) | metadata | unverified |
| C-007 | P. Feng et al., Femtosecond laser-induced subwavelength ripples formed by asymmetrical grating splitting, Appl. Surf. Sci. 372, 52 (2016) | metadata | unverified |
| C-009 | J. Schou, Physical aspects of the pulsed laser deposition technique: The stoichiometric transfer of material from target to film, Appl. Surf. Sci. 255, 5191 (2009) | metadata | unverified |
| C-010 | Ossila, Four-Point Probe product pages (manufacturer) | none | unverified |

## Appendix C: Limits of this review

- The Supporting Information File (Figs. S1–S5 and RBS details) was not supplied and is not on arXiv.
- [3], [39], [41] and [52] were not read; [50] only as abstract; [40], [43], [44] and [46]–[49], [6] were not opened. Several publisher and repository hosts were blocked in this session.
- Ridge fractions and periods were estimated from published images by thresholding and by eye, not from raw data.
- The four-probe model assumes an in-line probe (maker's pages not opened) and a probe position, orientation and uniformity that the paper does not state.
- No raw data were available.
