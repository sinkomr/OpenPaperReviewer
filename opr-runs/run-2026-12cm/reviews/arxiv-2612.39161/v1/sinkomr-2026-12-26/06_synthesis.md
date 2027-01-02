# Review of "Interfacial control of polar distortions in a ferromagnetic metal"

| | |
|---|---|
| Paper | arXiv:2612.39161v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports sub-picometre Ru displacements in SrRuO3 layers of SrRuO3/SrTiO3 superlattices, pointing from both interfaces toward the layer centre, and attributes them mainly to rotopolar coupling to recovering octahedral tilts, tunable through layer thickness. The displacement measurement in the first sample stands and is carefully tested. The mechanism and the tunability are established only in weaker form. The tilt-scaling test depends on how the measured Sr staggering is converted to tilt angle, and the paper uses one conversion for the profile fits and, implicitly, another for the scaling plot. The difference between two of the samples appears only after a region selection, and the third sample was grown at a different oxygen pressure.

**In plain language.** The authors see atoms in a thin metal film shifted by about a thousandth of an atomic spacing near its boundaries. That shift is convincingly seen. Why it happens, and whether it can be set at will by changing layer thicknesses, is less certain than the paper's wording suggests.

## 2. What the paper establishes

- Coherently strained superlattices that order ferromagnetically (A-01, A-02, A-03).
- An inward, antisymmetric Ru shift in the 12/13 superlattice, positive in every field and in both halves of the frames (B-01, B-02, B-03). Statistics over fields, a Ti internal reference and multislice tests are done well.
- A sharp out-of-plane strain step, narrower than the displacement profile, so a local flexoelectric response alone does not fit (C-02, C-06, C-08, C-10).
- Density-functional cells give an interfacial structural source of inward Ru shifts; tilts reverse the first-plane shift to inward, and the layers stay metallic (D-01, D-03, D-04, D-05).
- The 11/6 region analysed shows no net inward shift, and the strain step does not track the shift across samples (E-02, E-03, E-06, E-07, E-08).
- The route does not require a polar neighbour (F-05).

## 3. Main problems

### 3.1 Critical

None. Each headline claim stands in a narrower form.

### 3.2 Major

#### I-1: The tilt-scaling test depends on which S-to-tilt limit holds (E-04, E-05)

Fig. 4c plots the shift against the rise of the Sr staggering S and calls it a measure of the tilt mismatch phi_inf^2 - phi_0^2. That is so if phi scales as sqrt(S), which the supplement gives for both tilts recovering together (pp. 8-9). It also allows phi proportional to S, used for the main profile fits. The mismatch is then S_inf^2 - S_0^2. Using the rises of Fig. 4c and the first-plane S of Fig. 4a, it grows about 6.6 times from 12/13 to 15/8 while the shift grows 2.1±0.4 times, and a proportional fit has chi-squared about 13 for 2 degrees of freedom (p about 0.002). Taking instead the supplement's statement that the interior tilt and its recovery double (ratio near 4), chi-squared is about 5 (p about 0.1). These are reviewer estimates from figure readings, with errors on S propagated, and they assume equal visible-domain fraction in the lamellae, which the supplement says is unknown (p. 9). So Fig. 4c passes under one assumption and is marginal or fails under the other. The paper states the domain limitation, but its conclusions rest on the scaling without it. The third point lies near the origin, which any proportional law passes, and a second 11/6-lamella region with rising S and no shift is left out of the figure (it is reported, with reduced chi-squared 1.86 when included). **To resolve:** a domain-independent tilt-angle measurement, and one stated conversion used throughout.

#### I-2: Tuning by layer thickness is not isolated (E-01, F-02, F-03)

The 12/13 to 15/8 increase (0.28 to 0.58 pm) holds over flat regions only; over all column lines the values are 0.41±0.05 and 0.46±0.07 pm, and the supplement says the difference "appears only once the steps are excluded" (p. 10). The main text mentions the selection but not this. Excluding steps is a reasonable step, and the rule is stated as fixed in advance. There is one lamella per composition. The suppressed 11/6 sample had its SrTiO3 grown, and was cooled, at 50 mTorr instead of 75 mTorr (p. 8), has a lower TC (94 K) and a third of the moment, and its lamella contains a second layer sequence. The abstract's "suppressed ... while ferromagnetism is retained" is true of this sample, but thickness is not shown to be the cause. The displacements were also measured at room temperature, above TC, so their coexistence with ferromagnetic order at one temperature was not observed. **To resolve:** a thickness series under identical conditions with replicate samples.

#### I-3: Dominance of rotopolar coupling is not established (F-01)

- The tilted cell gives 4.23, 2.20 and 0.28 pm inward on Ru planes 1-3; the data give 0.39, 0.66 and 0.36 pm with weight out to plane 6. The paper states that the measured shift is smaller and more spread.
- The cell **without** tilts moves planes 2 and 3 inward by 0.92 and 0.38 pm (supplement p. 9). The main text reports only that its first plane moves outward.
- The first Ti plane moves about 1.9 pm (no tilts) to 3.7 pm (tilts) toward SrRuO3 in the cells (Fig. 3a, read ±0.3 pm). The measured 0.20±0.08 pm in that direction, less the simulated artefact of 0.13 pm, leaves about 0.07±0.08 pm. Intermixing may reduce it; the paper does not test this.
- Rotopolar dominance then rests on a comparison of two poor local fits, on the strain step not tracking the shift, on these cells, and on I-1. The profile cannot exclude a broadened flexoelectric response, as the paper says; it argues that the cells do, but they do not separate the two couplings.

**To resolve:** intermixed cells at reduced tilt compared plane by plane on Ru and Ti, plus the measurement in I-1.

#### I-4: Control of spatial extent and symmetry is not demonstrated (F-04)

The concluding sentence claims control over magnitude, spatial extent and symmetry. No sample is designed or shown to change the extent; the only symmetry change is the even component in 11/6, whose origin the paper calls unresolved. **To resolve:** remove the extent and symmetry wording, or show samples that change them as predicted.

## 4. Minor and cosmetic points

- B-04: the mistilt correction moves the headline value from 0.47 (Fig. S6c) or 0.48 pm (text) to 0.41 pm; the text says it does not affect the antisymmetric shift.
- B-05: "less than 0.05 pm" is exceeded on single planes of Fig. S8b (about 0.1 pm).
- B-07: Ti is -0.10±0.03 pm, not zero.
- C-01: no screening length or source is given.
- C-03: the tilt recovery parameters rest on the S conversion and domain visibility.
- C-04, C-05: two parameters per interface are fitted, not one; the broadened rotopolar fit is marginal (p about 0.02, reviewer estimate assuming 7 degrees of freedom).
- C-07: lower-interface points fall below the curve in Fig. 3b.
- C-09 (Contradicted): the calculated range 0.6-2.2 pm omits the (1 - f0^2) factor of Eq. (3); with it the range is about 0.47-1.9 pm, so the measured 2.2±0.3 pm lies above it, with 1.9 pm at its lower error bound.
- D-02: tilts reproduce the direction of the shift, not its size, profile or the Ti sublattice (see I-3).
- D-06: metallicity of these films is not measured.
- F-06: relaxed-electrode capacitor calculations, including Gerra et al. [C-007] and [C-006], are not acknowledged in the rigid-electrode sentence.
- F-08: the inversion-breaking and DMI proposal is speculative.
- A-04, A-05, F-07: not checkable (15/8 curves not shown; sources not accessible).
- Numbers: 12/13 period and layers differ between text (9.85 nm; 12.1/13.2) and Fig. S13 (9.83 nm; 11.8/12.8); the 45 stated fields cannot be reconciled because the main 11/6 count is not given; reference [28] announces a "design rule" section that is absent.

## 6. References

Refs [12], [24], [29], [30], [15] and [22] (the last for 6-cell layers only) support their use in the versions read; [23] supports the coupling in an insulator. Ref. [9] was readable only as a preprint whose numbers differ from those quoted, and ref. [34] only as an abstract without the quoted temperature. All but [12] among these were read as preprints.

## 7. Methods

The STEM analysis has real strengths (frame-split reproducibility, field-level errors, multislice and imposed-shift tests, disclosed exclusion rules). Its gaps are the uncalibrated tilt proxy, one lamella per sample, no simulation of mistilt, and a growth-condition confound in the series. The DFT shows a sign change at the first plane with tilts but not quantitative agreement. No data or code statement is given.

## 8. What would settle the open questions

1. Measure tilt angles independently of domain orientation in all three samples (I-1, I-3).
2. Grow a thickness series under identical conditions, including an 11/6 at 75 mTorr, with replicate lamellae (I-2).
3. Show the layer-series result against the selection threshold.
4. Compute intermixed, reduced-tilt cells and compare Ru and Ti plane by plane (I-3).
5. Measure resistivity and, if possible, image below TC.

Items 1 and 2 are the smallest set that addresses the Major findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: ferromagnetic ordering at low temperature | established |
| B-01: inward sub-pm Ru displacement over about 2 nm | established |
| D-03: calculations support an interfacial structural origin | established (direction, not size) |
| E-01: shift rises with tilt recovery from 12/13 to 15/8 | established in part |
| F-01: rotopolar coupling dominant | established in part |
| F-02: suppression by layer thickness with ferromagnetism retained | established in part |
| F-03: tunability by interfacial engineering | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | with both constituent layers coherently strained to the subs... | 1 | Supported | none | High |
| A-02 | with SQUID magnetometry confirming ferromagnetic ordering at... | 1 | Supported | none | High |
| A-03 | The 11/6 superlattice retains ferromagnetic ordering, althou... | 2 | Supported | none | Medium |
| A-04 | The 15/8 superlattice orders at 130 K with 0.65 µB per Ru.... | 1 | Cannot Evaluate | Minor | High |
| A-05 | Layer thickness alone is unlikely to explain the reduction, ... | 1 | Cannot Evaluate | Minor | Low |
| B-01 | Atomic-resolution scanning transmission electron microscopy ... | 2 | Supported | none | Medium |
| B-02 | The displacement reaches a maximum of 0.66 pm in the second ... | 2 | Supported | none | High |
| B-03 | both exhibit inward Ru displacements of 0.42 ± 0.06 pm and 0... | 2 | Supported | none | High |
| B-04 | Referencing each layer to its own mean, and correcting mixed... | 2 | Partially Supported | Minor | High |
| B-05 | Multislice simulations with all cations centred, analysed id... | 2 | Partially Supported | Minor | Medium |
| B-06 | a simulated tilt step alone displaces the Ru by at most 0.03... | 2 | Supported | none | Medium |
| B-07 | In contrast, the Ti displacements fluctuate about zero.... | 1 | Partially Supported | Minor | High |
| C-01 | The spatial extent of the Ru displacement exceeds the charac... | 1 | Unsupported | Minor | Medium |
| C-02 | The out-of-plane Sr spacing changes by 1.1% within one or tw... | 2 | Supported | none | High |
| C-03 | The tilt, measured through the Sr staggering S it induces by... | 2 | Partially Supported | Minor | Medium |
| C-04 | Fitted from each interface with one free amplitude (Fig. S10... | 2 | Partially Supported | Minor | High |
| C-05 | with one ℓ = 2.0 planes (95% interval 1.3 to 3.5) for both i... | 2 | Partially Supported | Minor | Medium |
| C-06 | Including a shared flexoelectric term does not significantly... | 2 | Supported | none | Medium |
| C-07 | With the correlation length determined above, Eq. (3) reprod... | 2 | Partially Supported | Minor | Medium |
| C-08 | In contrast, the measured strain gradient is concentrated wi... | 2 | Supported | none | High |
| C-09 | For the room-temperature tilt of these layers, 3.5 to 5.0◦ f... | 2 | Contradicted | Minor | Medium |
| C-10 | The calculated tilt recovers within one plane, too fast to t... | 2 | Supported | none | Medium |
| D-01 | Without tilts the interface displaces the first Ru plane out... | 2 | Supported | none | Medium |
| D-02 | The inclusion of octahedral tilts therefore reproduces the e... | 2 | Partially Supported | Minor | Medium |
| D-03 | First-principles calculations support an interfacial structu... | 2 | Supported | none | Medium |
| D-04 | In both cells the first Ti plane moves towards the SrRuO3 , ... | 2 | Supported | none | Medium |
| D-05 | The polar layer remains a metal (Fig. 3c): every Ru plane, t... | 2 | Supported | none | High |
| D-06 | the polar distortion coexists with metallic conduction... | 2 | Partially Supported | Minor | Medium |
| E-01 | From the 12/13 to the 15/8 superlattice, the magnitude of th... | 2 | Partially Supported | Major | High |
| E-02 | in the 11/6 superlattice, there is little recovery of S with... | 2 | Supported | none | Medium |
| E-03 | This reduction cannot be explained by the overlap of the two... | 2 | Supported | none | Medium |
| E-04 | Across the three superlattices, the relationship between the... | 2 | Partially Supported | Major | Medium |
| E-05 | its magnitude should scale with the tilt mismatch ϕ2∞ − ϕ20 ... | 2 | Unsupported | Major | High |
| E-06 | The interfacial strain step, however, does not follow the sa... | 2 | Supported | none | High |
| E-07 | is zero within experimental uncertainty in the 12/13 and 15/... | 2 | Supported | none | Medium |
| E-08 | the measured recovery of S provides a lower bound on the oct... | 2 | Supported | none | Medium |
| F-01 | These observations support rotopolar coupling as the dominan... | 2 | Partially Supported | Major | Medium |
| F-02 | By varying the relative thicknesses of the constituent layer... | 2 | Partially Supported | Major | High |
| F-03 | These results demonstrate the tunability of polar distortion... | 2 | Partially Supported | Major | Medium |
| F-04 | Controlling the interfacial tilt mismatch and the spatial re... | 2 | Unsupported | Major | High |
| F-05 | interfacial structural coupling provides a route to inducing... | 2 | Supported | none | Medium |
| F-06 | This structural contribution to the interface dipole is negl... | 2 | Partially Supported | Minor | High |
| F-07 | against an observed Ru displacement of 15 pm, and the tilt a... | 1 | Cannot Evaluate | Minor | Medium |
| F-08 | If the even displacement component observed in the 11/6 supe... | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Peng et al., Flexoelectric polarizing and control of a ferromagnetic metal, Nature Physics 20, 450 (2024) | full_text | confirmed |
| C-002 | Haria et al., Polar topologies in a ferroelastic metal membrane, arXiv (2026) | full_text | confirmed |
| C-003 | Schiaffino and Stengel, Macroscopic polarization from antiferrodistortive cycloids in ferroelastic SrTiO3, Physical Review Letters 119, 137601 (2017) | full_text | confirmed |
| C-004 | Morozovska et al., Roto-flexoelectric coupling impact on the phase diagrams and pyroelectricity of thin SrTiO3 films, Journal of Applied Physics 112, 064111 (2012) | full_text | confirmed |
| C-005 | Benedek and Fennie, Why are there so few perovskite ferroelectrics?, J. Phys. Chem. C 117, 13339 (2013) | full_text | confirmed |
| C-006 | Stengel, Vanderbilt and Spaldin, Enhancement of ferroelectricity at metal-oxide interfaces, Nature Materials 8, 392 (2009) | full_text | confirmed |
| C-007 | Gerra, Tagantsev, Setter and Parlinski, Ionic polarizability of conductive metal oxides and critical thickness for ferroelectricity in BaTiO3, Physical Review Letters 96, 107603 (2006) | abstract | confirmed |
| C-008 | Stengel and Spaldin, Origin of the dielectric dead layer in nanoscale capacitors, Nature 443, 679 (2006) | metadata | unverified |
| C-009 | Bern and Ziese, Magnetotransport and Hall effect studies of SrRuO3/SrTiO3 superlattices, EPJ Web of Conferences 40, 15013 (2013) | abstract | unverified |
| C-010 | Jeong et al., Propagation control of octahedral tilt in SrRuO3 via artificial heterostructuring, Advanced Science 7, 2001643 (2020) | full_text | confirmed |
| C-011 | Cho et al., Tailoring topological Hall effect in SrRuO3/SrTiO3 superlattices, Acta Materialia 216, 117153 (2021) | full_text | confirmed |

## Appendix C: Limits of this review

- No raw images, column positions, code or DFT inputs were available; nothing was reanalysed.
- Values from Figs. 3a and 4a were read by eye from renderings; ranges are reading estimates.
- Ref. [9] published text, ref. [34] article and ref. [14] were not read; several sources were read as preprints only.
- The STEM and DFT ad hoc checklist items are unverified judgement, with no benchmark source opened.
- Background references without identifiers were not record-checked.
