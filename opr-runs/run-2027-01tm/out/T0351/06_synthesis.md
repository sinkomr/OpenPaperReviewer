# Review of "Unusual strain relaxation and Dirac semimetallic behavior in epitaxial antiperovskite nitrides"

| | |
|---|---|
| Paper | arXiv:2512.18195v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports oriented Ni3InN films grown by pulsed laser deposition on LaAlO3, SrTiO3 and DyScO3, and reads them as showing unusual strain relaxation from high stiffness, strain-controlled Fermi-liquid transport, Dirac semimetallic and strange-metal behaviour, and an overdoped correlated regime. The oriented growth, the (001) to (011) change on DyScO3, the calculated phonon stability and the nearly temperature-independent resistivity are supported. The interpretations are not. The single most important reason: the paper's own XRD and STEM give a film lattice spacing of about 3.78–3.79 Å with c/a ≈ 1, not the 3.84 Å behind the quoted misfits, so the films are relaxed, the "compressive" case is not compressive, and there is no measured strain variable for the strain-based conclusions. Separately, the measured Hall mobility below 1 cm²/Vs gives no support to a high-mobility Dirac metal.

**In plain language.** The authors made very thin crystalline films of a nickel–indium nitride on three different crystal supports. The films conduct electricity in a way that hardly changes with temperature. The bigger explanations offered, that stretching the film controls its behaviour and that it hosts exotic fast electrons, are not shown by the measurements. The amount of nitrogen in the films was also not measured.

## 2. What the paper establishes

- Oriented films with the antiperovskite metal sublattice grow on all three substrates; (001) on SrTiO3 and LaAlO3 (A-03, B-01 in narrowed form) and (011) on DyScO3 (A-04), shown by XRD and atomic-resolution STEM.
- The target is a single cubic phase (A-02).
- Calculated phonons show stoichiometric cubic Ni3InN is dynamically stable (C-01), consistent with an earlier bulk synthesis [C-002].
- STEM resolves periodic misfit realignment on SrTiO3 (B-03) and shows relaxation close to the interface (B-06). Fig. S3 shows the usual coherent-strain behaviour of oxide films for contrast (B-08).
- The films are metals whose resistivity changes by only 3–4 % between 2 and 300 K (E-01), with a slope of about 2×10⁻⁸ Ω·cm/K (E-06).
- The band calculation is metallic (D-02), and formal counting gives Ni +2/3 (D-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The strain axis is not what the films show (A-05, E-04, E-05)

The misfits (−1.30, +1.69, +2.81 %) follow from a film constant of 3.84 Å. Figs. 2A and S5 give 3.78–3.79 Å out of plane (fig. S12, on LSAT, 3.76–3.78 Å), and Fig. 3G gives c/a ≈ 1. With 3.785 Å the misfits are about +0.1, +3.2 and +4.4 %. Fig. S6's slip of half a cell per 15 cells independently gives 3.3 % on SrTiO3. The paper's values are nominal ones for ideal bulk material. The three films hold no measurably different elastic strain, and "strain-controlled" Fermi-liquid behaviour and its link to strain-tuned Ni-3d bandwidth have no controlled variable; no per-film fit, bandwidth or hybridization is given either. Film-to-film differences may come from orientation, interface, defects or composition. Reciprocal-space maps and per-film fits would resolve it.

![XRD scans of Fig. 2A, enlarged](figures/fig2a_xrd.png)

*What to look at: in the top (LaAlO3) trace the 001 and 002 labels sit on the starred substrate peaks; the film 002 shoulder (middle) and 022 peak (bottom) correspond to about 3.79 Å. From Fig. 2A of Cui et al., arXiv:2512.18195v1; cropped and enlarged.*

#### I-2: Orientation and relaxation mechanism (C-07, C-08)

The surface-energy ordering in Fig. 2F comes from an undocumented slab calculation at strain states that the relaxed films do not have, with a 1 % margin at the middle point. With the measured constant SrTiO3 (about 3.2 %) would lie past the plotted crossing, yet its film is (001). No experiment varies stiffness, and calculated Ni3InN is not exceptionally stiff (SrTiO3 is stiffer [C-007]). Interface chemistry, the disordered-looking interlayer and ordinary misfit relaxation are not excluded. The orientation change itself is real; its cause is open.

#### I-3: Dirac semimetal (D-03)

The calculated linear crossings near M are gapped by spin-orbit coupling (as the paper says), many other bands cross E_F, and the carrier density is 3–6×10²² cm⁻³. Hall mobility is 0.6–1.0 cm²/Vs, a mean free path of about 0.5 nm. No spectroscopy or oscillation measurement isolates a Dirac carrier; a hidden minority pocket is not excluded, but none is shown. The title's "Dirac semimetallic behavior" is not established.

#### I-4: Strange metal and overdoped correlated metal (E-13, F-02)

A 6 µΩ·cm rise on a 155 µΩ·cm residual resistivity is expected of a disordered ordinary metal; no scattering rate or correlation strength is measured or calculated. A formal valence does not fix a doping regime. A related preprint on Ni3InN films reports mostly Ni3+ from X-ray absorption [C-003].

### 3.2 Major

#### I-5: What was synthesized (A-01)

Nitrogen in the films is neither mapped nor quantified, growth had no stated nitrogen source, and the spacing is about 1.3 % below the target's. Films of Ni–In antiperovskite type are shown; Ni3InN stoichiometry is not. N-K quantification would settle it.

#### I-6: Coherent interfaces and stability under strain (B-01, B-05, C-09)

SrTiO3 shows misfit dislocations (the caption of fig. S6 says so) and a 0.76 nm dark layer; the film is relaxed. c/a = 1 is what relaxation gives and does not show resistance to strain. Three chemically different substrates cannot define an abrupt critical threshold.

#### I-7: Stiffness compared with oxides (C-05)

Room-temperature SrTiO3 constants give E of about 267 GPa along [100] and 286 GPa as a polycrystal average (computed here from values tabulated in [C-007]), above the 201.5 GPa quoted. Ni3InN does exceed the oxides the paper lists. SrTiO3 and LaAlO3 are absent from Table 1.

#### I-8: Topological edge channel (D-04, E-14)

No invariant or gap is established for this 3D metal, and the cited works are two-dimensional [C-012, C-013]. The film's sheet conductance is about 500 e²/h, so quantized edge channels cannot govern transport.

#### I-9: Transport numbers and comparisons (E-03, E-07, E-10)

- The ρ₀ + AT² values come with no fit, no sample name and no uncertainty (ρ₀ matches the LaAlO3 film); the T² term is about 1 µΩ·cm at 65 K.
- "Outperforming most reported antiperovskite nitrides" is not shown: refs. 56 and 27 report coefficients near 10⁻⁶ K⁻¹ [C-004, C-005] against about 1.3×10⁻⁴ K⁻¹ here, and ref. 25 is similar (1.5×10⁻⁴) [C-006].
- Fig. S14 densities do not follow from the R_xy traces of fig. S13 at 30 nm; its main panel and inset differ about fourfold. Fig. S14 does agree with the resistivities of Fig. 4C, so the fig. S13 scale may be at fault.

![Fig. S13, magnetoresistance and Hall traces](figures/figS13_hall.png)

*What to look at: in panel b the main axis reaches about 0.01 Ω at 5 T, the 10 K inset about 0.03 Ω. From fig. S13 of Cui et al., arXiv:2512.18195v1; cropped.*

#### I-10: Optical assignment (F-01)

Several arrows mark no visible peak, no calculated spectrum supports the assignment, and the LaAlO3-film σ1 at 0.5 eV is about 2.8 times its dc conductivity.

## 4. Minor and cosmetic points

- A-03: on LaAlO3 the XRD film peaks are hidden under the substrate's.
- E-08: the "experiment" curve of fig. S11 (104–109 µΩ·cm) is none of the films of Fig. 4C; a curve with these values appears in [C-003] as a film on LSAT. The calculated curve is 2.5 times lower, so the agreement is qualitative only.
- E-15: "exceptional conductivity" has no stated benchmark; 155–222 µΩ·cm is high for a metal.
- F-03: suitability for precision devices is not tested (no drift, ageing or reproducibility data).
- B-02, B-04: the termination model and gap widths rest on single maps or images.
- B-07: refs. 50 and 51 could not be read.
- C-02, C-03: Ti3InN has C11 < C12 in Fig. 2G, which is mechanically unstable and conflicts with its reported dynamical stability.
- C-04: 201.5 GPa has no stated definition; Fig. 2G gives about 180 GPa (isotropic) or 219 GPa ([100]); ref. 33 gives 172 GPa (PBE) [C-001].
- C-06: a Poisson ratio like steel's is not a stability criterion.
- E-02: a low-temperature upturn is not a Fermi-liquid signature.
- E-09: temperature-dependent XRD is on an LSAT film that Methods does not list.
- E-11, E-12: the strain trend of mobility fails at 10 K; the correlation attribution is untested.
- Ref. 21, a Mn-doping calculation by its title (unverified: not opened), is cited for Ni3ZnN superconductivity; the experimental report is [C-008]. Fig. 1C places that discovery in 2022, while [C-008] dates from 2008.
- The Ni3InN panel of Fig. 1D is on a different vertical scale from the shared axis.
- Methods lists "(011)-oriented DyScO3", while the substrate peaks are pseudocubic (001); the ellipsometry paragraph refers to "RP nickelate" films; "Ferm-liquid".
- Earlier bulk Ni3InN work [C-002] (a = 3.8445 Å, T² resistivity, spin-glass-like magnetism) is not cited or discussed.

## 6. References

Refs. 33 and (for the general statement) 27 support their use at least in part; ref. 25 reports a value similar to the present one; ref. 56, cited as outperformed, reports a far smaller coefficient; refs. 52 and 53 concern 2D systems and do not support a QSH-like phase here; refs. 21, 41, 50, 51, 54 and 55 could not be read well enough to judge.

## 7. Methods

Sound: atomic-resolution STEM for orientation and dislocations, phase check of the target, phonon calculation, clear ρ(T) data. Gaps: no film composition; no reciprocal-space maps shown; one film per substrate; no fits; Hall data that do not reconcile; undocumented surface, edge-state and transport calculations; ellipsometry without a model; no deposited data or code.

## 8. What would settle the open questions

1. Reciprocal-space maps of all three films and a stated strain-free constant. (Smallest set for the Critical findings: items 1–3.)
2. Nitrogen quantification of the films.
3. Per-film ρ–T fits on replicate films, with thickness, geometry and raw Hall data.
4. ARPES or quantum oscillations for the Dirac claim; a measured mass enhancement for the correlation claims.
5. Documented surface/interface energies and a same-chemistry substrate or thickness series.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Synthesis of Ni3InN films | established in part |
| A-04: (011) orientation on DyScO3 | established |
| B-01: Coherent (001) interfaces | established in part |
| C-01: Ni3InN is dynamically stable | established |
| C-07: (011) preference agrees with surface energies | not established |
| C-08: Stiffness governs the unusual strain relaxation | not established |
| D-03: Dirac semimetal with high-mobility Dirac band | not established |
| E-01: Nearly temperature-independent resistivity | established |
| E-04: Strain-controlled Fermi-liquid behaviour | not established |
| E-05: Link to Ni-3d bandwidth and hybridization | not established |
| E-13: Strange-metal transport | not established |
| F-02: Overdoped correlated-metal regime | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Synthesis of Ni3InN films | 2 | Partially Supported | Major | Medium |
| A-02 | Target is pure and stoichiometric | 1 | Supported | none | High |
| A-03 | XRD orientation on LaAlO3 and SrTiO3 | 1 | Partially Supported | Minor | High |
| A-04 | (011) orientation on DyScO3 | 2 | Supported | none | High |
| A-05 | Quoted misfit strains | 1 | Contradicted | Critical | Medium |
| B-01 | Coherent (001) interfaces | 2 | Partially Supported | Major | High |
| B-02 | LaAlO3 interface termination | 2 | Partially Supported | Minor | Medium |
| B-03 | Periodic realignment on SrTiO3 | 1 | Supported | none | High |
| B-04 | Dark-layer width against misfit | 2 | Partially Supported | Minor | Medium |
| B-05 | c/a near 1 shows structural stability under strain | 2 | Unsupported | Major | High |
| B-06 | Relaxation is local at the interface | 1 | Supported | none | Medium |
| B-07 | Strain persistence in perovskite oxides | 1 | Cannot Evaluate | Minor | Low |
| B-08 | Contrast with perovskite oxide films | 1 | Supported | none | High |
| C-01 | Ni3InN is dynamically stable | 1 | Supported | none | High |
| C-02 | Stability across the X3InN series | 1 | Partially Supported | Minor | Medium |
| C-03 | C11 high and C44 low in all X3InN | 1 | Contradicted | Minor | High |
| C-04 | Young's modulus value | 1 | Unsupported | Minor | Medium |
| C-05 | Stiffness matches or surpasses perovskite oxides | 2 | Partially Supported | Major | High |
| C-06 | Poisson ratio implies mechanical stability | 1 | Unsupported | Minor | High |
| C-07 | (011) preference agrees with surface energies | 2 | Unsupported | Critical | Medium |
| C-08 | Stiffness governs the unusual strain relaxation | 2 | Unsupported | Critical | High |
| C-09 | Abrupt relaxation beyond a critical strain | 2 | Unsupported | Major | High |
| D-01 | Formal Ni valence +2/3 | 1 | Supported | none | Medium |
| D-02 | Bands without and with spin-orbit coupling | 1 | Supported | none | High |
| D-03 | Dirac semimetal with high-mobility Dirac band | 3 | Unsupported | Critical | High |
| D-04 | Quantum-spin-Hall-like phase | 3 | Unsupported | Major | Medium |
| E-01 | Nearly temperature-independent resistivity | 1 | Supported | none | High |
| E-02 | Upturn below 20 K indicates Fermi-liquid transport | 2 | Unsupported | Minor | High |
| E-03 | Fermi-liquid fit values | 2 | Unsupported | Major | High |
| E-04 | Strain-controlled Fermi-liquid behaviour | 2 | Unsupported | Critical | High |
| E-05 | Link to Ni-3d bandwidth and hybridization | 2 | Unsupported | Critical | High |
| E-06 | High-temperature slope value | 1 | Supported | none | High |
| E-07 | Slope outperforms most antiperovskite nitrides | 2 | Unsupported | Major | Medium |
| E-08 | Transport calculation agrees with experiment | 2 | Partially Supported | Minor | High |
| E-09 | Structural stability from 10 to 300 K | 1 | Partially Supported | Minor | High |
| E-10 | Carrier density on LaAlO3 | 2 | Partially Supported | Major | Medium |
| E-11 | Strain trend of n and mobility | 2 | Partially Supported | Minor | Medium |
| E-12 | Temperature dependence attributed to correlation | 2 | Unsupported | Minor | Medium |
| E-13 | Strange-metal transport | 3 | Unsupported | Critical | High |
| E-14 | Two-channel explanation with edge states | 3 | Contradicted | Major | Medium |
| E-15 | Exceptional conductivity | 2 | Unsupported | Minor | Medium |
| F-01 | Optical excitations assigned | 2 | Unsupported | Major | Medium |
| F-02 | Overdoped correlated-metal regime | 3 | Unsupported | Critical | Medium |
| F-03 | Suitability for precision devices | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Z. F. Hou, Elastic properties and electronic structures of antiperovskite-type InNCo3 and InNNi3, Solid State Communications 150, 1874 (2010) | full_text | confirmed |
| C-002 | W. H. Cao et al., Preparation and properties of antiperovskite-type nitrides: InNNi3 and InNCo3, Journal of Solid State Chemistry 182, 3353 (2009) | abstract | confirmed |
| C-003 | T. Cui et al., Charge transfer induced insulating state at antiperovskite/perovskite heterointerfaces, arXiv preprint (2025) | full_text | confirmed |
| C-004 | K. Takenaka et al., Extremely low temperature coefficient of resistance in antiperovskite Mn3Ag1−xCuxN, Applied Physics Letters 98, 022103 (2011) | abstract | confirmed |
| C-005 | A. Ji, C. Li, Z. Cao, Ternary Cu3NPdx exhibiting invariant electrical resistivity over 200K, Applied Physics Letters 89, 252120 (2006) | abstract | confirmed |
| C-006 | C. X. Quintela et al., Epitaxial thin films of Dirac semimetal antiperovskite Cu3PdN, APL Materials 5, 096103 (2017) | abstract | confirmed |
| C-007 | F. El-Mellouhi et al., Accurate modeling of the cubic and antiferrodistortive phases of SrTiO3 with screened hybrid density functional theory, arXiv preprint (2011) | full_text | confirmed |
| C-008 | M. Uehara et al., New anti-perovskite-type superconductor ZnNyNi3, arXiv preprint (2008) | full_text | confirmed |
| C-009 | Y. Wen et al., First-principles study of the structural, electronic, and magnetic properties of Mn-doped Ni3XN (X=Al, Cu, In) compounds, Solid State Communications 325, 114168 (2021) | metadata | unverified |
| C-010 | E. O. Chi, W. S. Kim, N. H. Hur, Nearly zero temperature coefficient of resistivity in antiperovskite compound CuNMn3, Solid State Communications 120, 307 (2001) | metadata | unverified |
| C-011 | L. Chu et al., Magnetic transition, lattice variation and electronic transport properties of Ag-doped Mn3Ni1−xAgxN antiperovskite compounds, Scripta Materialia 67, 173 (2012) | metadata | unverified |
| C-012 | S. M. Young, C. L. Kane, Dirac semimetals in two dimensions, Physical Review Letters 115, 126803 (2015) | full_text | confirmed |
| C-013 | Y. Li et al., Dirac fermions in strongly bound graphene systems, Physical Review Letters 109, 206802 (2012) | full_text | confirmed |
| C-014 | R. Zhang et al., Prediction of the hardest BiFeO3 from first-principles calculations, Physical Chemistry Chemical Physics 25, 5049 (2023) | abstract | confirmed |
| C-015 | H. N. Lee et al., Strong polarization enhancement in asymmetric three-component ferroelectric superlattices, Nature 433, 395 (2005) | metadata | unverified |
| C-016 | J.-Y. Chauleau et al., Multi-stimuli manipulation of antiferromagnetic domains assessed by second-harmonic imaging, Nature Materials 16, 803 (2017) | metadata | unverified |

## Appendix C: Limits of this review

- Values read from figures (peak positions, elastic constants, Hall traces) carry the reading uncertainty of rasterized plots; no raw data were available.
- Sources C-009, C-010, C-011, C-015, C-016 were not read. The values of Bell and Rupprecht were taken from a secondary table [C-007]. C-002, C-004, C-005, C-006, C-014 were read as abstracts only.
- The supplement of the related preprint [C-003] was not seen.
- A web search result mentioned a journal version of this paper; it was not opened, and may differ from v1.
- Ref. 54 [C-010] is described by its title only (unverified).
- The Mooij-type behaviour mentioned under E-13 is recalled, not checked.
