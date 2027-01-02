# Review of "Magnetic and electrical transport properties of single-crystalline half-Heusler antimonide HoNiSb"

| | |
|---|---|
| Paper | arXiv:2612.07705v1 (journal DOI 10.1016/j.jallcom.2026.191190; the journal version was not read) |
| Notices on the paper | none found (arXiv listing and Crossref record checked) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports flux-grown HoNiSb crystals, their magnetisation, heat capacity and magnetoresistance, and defect calculations. The metallic-like resistivity, the Curie-Weiss moment, the crystal-field heat-capacity maximum and the low formation energy of Ni-site defects hold up. The headline that a field reconstructs the Fermi surface, and the conclusion that four-fold angular magnetoresistance comes from Fermi-surface topology, are not established: nothing probes the Fermi surface, and the cubic lattice already allows a four-fold term. The paper's own powder pattern also shows split reflections that a single HoNiSb lattice does not explain, which bears on phase purity and on the ordering temperature.

**In plain language.** The authors grew crystals of a holmium-nickel-antimony compound and measured how they respond to magnets, heat and electric current. The basic measurements look reasonable. The claim that a magnetic field reorganises the electrons inside the material goes further than these measurements can show. The X-ray data also suggest the samples may contain more than one crystalline phase.

## 2. What the paper establishes

- Crystals with a composition near 1:1:1 and a four-fold Laue pattern were grown (A-01, A-03).
- The resistivity rises from 53 to 75 µΩ cm between 2 and 300 K (RRR 1.40), a poor-metal behaviour unlike the semiconducting polycrystals reported earlier (D-01, D-02, G-02), with a drop below a magnetic transition that fits loss of spin-disorder scattering (D-03).
- The high-temperature susceptibility follows Curie-Weiss behaviour with the free Ho3+ moment (B-01), and there is a broad inflection in M(B) near 1-1.5 T (B-06).
- A crystal-field Schottky curve, recomputed here from the drawn levels, reproduces the 40 K maximum (C-04); the entropy near the transition is consistent with R ln 3 (C-06).
- Above 100 K the magnetoresistance is positive, about 8-9% at 7 T (D-07), and a four-fold angular component persists to 50 K at 1 T (E-03, E-05).
- In the calculations the ideal compound is a semiconductor (F-03) and Ni vacancies and interstitials are much cheaper than other point defects (F-01, F-02).

## 3. Main problems

### 3.1 Critical

#### I-1: The Fermi-surface conclusions are not supported (E-09, G-05, F-06)

The evidence is a change with field of the 2 K angular resistivity, 0.1-1.3% in size, between 1 and 3 T (Fig. 3c). Over the same range the magnetisation rises from about 1.9 to 5.4 µB and passes a metamagnetic-like inflection (Fig. 2b). Ordinary anisotropic magnetoresistance that follows the magnetisation, spin reorientation, or a changing balance of orbital and spin terms would each give such a change. No quantum oscillations, Hall data or field-dependent calculation is reported, no Fermi surface is shown, and the calculations have no field and keep the Ho 4f states in the core (F-06). The abstract and body say "likely" and "may"; the conclusion states that the symmetry originates from the topology of the Fermi surface.

**Would resolve it:** quantum oscillations or high-field Hall and magnetoresistance on the same crystals, and angular magnetoresistance computed from the bands.

### 3.2 Major

#### I-2: The powder pattern does not show a single HoNiSb phase (A-04)

Read from Fig. 1d, the strong 200, 220 and 400 reflections have their main maxima at positions giving a = 6.18 ± 0.02 Å (Cu Kα assumed), with shoulders near the spacing expected for HoNiSb. HoNiSb is reported at 6.262 Å [C-018] and about 6.29 Å [C-017]. The 200 line is 4-5 times as high as the 220 line; an ordered HoNiSb powder should give about 0.4. Texture can raise 200 but cannot make two spacings. A second cubic phase, for instance an NaCl-type Ho(Sb,Bi), is one possible explanation (hypothesis); two half-Heusler compositions or a specimen-height artefact are others. It is falsified if a two-phase refinement of the raw data returns a single lattice with a ≈ 6.26 Å. No lattice parameter is printed.

![Fig. 1d with reflection positions for two lattice parameters](figures/xrd_positions.png)

*What to look at: the main maxima of 200, 220, 400 and 420 sit on the blue ticks (a = 6.18 Å), with shoulders toward the red ticks (a = 6.262 Å). From Fig. 1d of Agarwal et al., arXiv:2612.07705v1; cropped, with tick marks and a legend added.*

#### I-3: The ordering temperature and its assignment are not settled (C-01)

The heat-capacity maximum is at 5.7 K, the dρ/dT peak at 4.0 K, and χ shows only broad maxima near 3-3.5 K and a ZFC-FC split below about 4.5-5 K. HoBi, which can grow from Bi flux, orders at 5.7 K [C-014, C-016], as does HoSb [C-015]. A bulk transition with antiferromagnetic character near 4-6 K is shown; "TN = 5 K in HoNiSb" is not. The M(B) curve lacks the metamagnetic steps of the binaries, so they are unlikely to be most of the measured crystal; a minority fraction is not excluded.

**Would resolve it:** all three probes on one piece verified as single phase, or single-crystal neutron diffraction.

#### I-4: The symmetry argument starts from a wrong premise (E-04, E-08)

The paper states that [100] is a two-fold axis. In F-43m the cube axes are -4 axes, which act on a magnetic field as 90° rotations, so the lattice by itself permits a four-fold term, and requires exact four-fold symmetry if B rotates normal to I ∥ [100]. The rotation is described as in the (100) plane, which is that normal plane, yet θ is defined from the current. The data already have a two-fold term about as large as the four-fold one at 1 T, so the C4 to C2 crossover is the growth and sign change of the former. The inference that the pattern "most likely" reflects Fermi-surface symmetry rests on dismissing the lattice.

**Would resolve it:** state the geometry and give the two-fold and four-fold amplitudes against field and temperature.

#### I-5: Band structures describe 25% defects (F-04, F-05, G-03)

Bands were computed for one defect in a conventional cell of four formula units: Ho4Ni3Sb4 or Ho4Ni5Sb4. EDS puts Ni/Ho at 0.95-0.98, within a few percent of stoichiometry. The statements that Ni defects make the compound metallic and thereby affect its measured properties hold for the model at 25%, not yet for the crystals. A Ni-site deficiency of 8% has been refined in a polycrystalline HoNiSb sample [C-017], still well below 25%.

**Would resolve it:** density of states for the 96-atom (1/32) cells and a measured Ni occupancy.

## 4. Minor and cosmetic points

- **A-02** (Partially Supported): The table in Fig. 1b gives 1:0.95:0.89; no point count or uncertainty is stated.
- **A-05** (Unsupported): The 200 intensity is far above what HoNiSb predicts relative to 220, so it cannot be used to fix the site assignment.
- **B-02** (Contradicted): The plotted Curie-Weiss line extrapolates to about −5 K, not −17.4 K.
- **B-03** (Cannot Evaluate): The cited values are not in the accessible abstract, and the paper does not quote them.
- **B-04** (Unsupported): A few-percent ZFC-FC split has other ordinary causes and none is tested.
- **B-05** (Contradicted): The inset maxima lie near 3.0 K (FC) and 3.5 K (ZFC), not 2.5 K.
- **B-07** (Partially Supported): The reduced moment at 7 T is measured; how much is CEF rather than exchange or field limit is not calculated.
- **C-02** (Partially Supported): The peak is rounded and broad, so its order is not fixed by its shape.
- **C-05** (Contradicted): The excess would need γ of about 4-30 mJ mol⁻¹ K⁻² that varies with T, and it falls at high T, unlike a term linear in T.
- **C-07** (Partially Supported): Lattice subtraction can explain the overshoot; a metallic electronic term of this size is about twenty times too small.
- **D-04** (Unsupported): No longitudinal MR isotherms are shown, and the angle data cover only 2 K up to 3 T and 1 T up to 50 K.
- **D-05** (Contradicted): At 50 K the MR rises to 7 T, and at 20 K it is nearly flat.
- **D-06** (Partially Supported): Spin alignment is a reasonable cause below about 20 K, but no comparison with M(B) is made.
- **D-08** (Unsupported): Neither mechanism is tested; the cited model concerns spin-split bands in a magnetic semiconductor, not disorder localisation.
- **E-01** (Partially Supported): A two-fold term is already present at 1 T; it dominates by 3 T.
- **E-02** (Contradicted): Orbital (Lorentz) MR is largest for B ⊥ I, but at high field ρ at 90° is the minimum.
- **E-06** (Unsupported): The cited work shows four-fold angular MR only at 1.8 K and 9 T.
- **E-07** (Cannot Evaluate): Only the abstract was reached; it does not state the torque result as described.
- **F-07** (Unsupported): High defect concentrations are not measured; EDS is close to stoichiometry.
- **G-01** (Partially Supported): C and ρ detect a transition; its antiferromagnetic character rests on χ, θp and earlier neutron work.
- **G-04** (Partially Supported): The decrease occurs only at and below about 10-20 K.
- Cosmetic, not tied to a claim: captions are labelled "Rysunek" and the bibliography "Literatura"; the 3nR line in Fig. 2c is drawn sloped; the dM/dB arrow is at 1.5 T while the text says 1.25 T.

## 6. References

All 49 references with a DOI matched their records; Ref. 32 has none and was not checked. Ref. [31] supports the LuNiSb reference data and analogy, but its vacancy result is a model. Refs. [33], [39], [44], [50] support their use in part (abstracts). Ref. [47] shows four-fold angular magnetoresistance only at 1.8 K, not a temperature-independent one (submitted version). Refs. [25], [29], [30], [41], [42], [45], [46] could not be judged from what was reachable. Work that would help the reader and is not cited: Ciesielski et al., arXiv:1805.02435, with the lattice parameter and Ni occupancy of HoNiSb [C-017].

## 7. Methods

Crystal growth, the Laue and EDS characterisation, the susceptibility and heat-capacity measurements and the defect formation energies are sound in outline. Gaps: no powder refinement or lattice parameter; Curie-Weiss parameters that do not match the plotted line; a lattice background that leaves 1-2 J mol⁻¹ K⁻¹ unexplained at high temperature; an unclear field-rotation geometry with no alignment control; no Fermi-surface probe; defect bands at one high concentration; no specimen counts, uncertainties or data statement.

## 8. What would settle the open questions

1. **(Smallest set for the Critical findings)** Quantum oscillations or high-field Hall and magnetoresistance on the measured crystals.
2. **(Same set)** A stated rotation geometry, both geometries measured, with C2 and C4 amplitudes against B and T.
3. Two-phase Rietveld refinement and EDS or backscatter maps of polished sections.
4. χ, C and ρ on one verified single-phase piece; neutron diffraction.
5. Density of states for dilute Ni defects; measured Ni occupancy.
6. Curie-Weiss fit parameters with uncertainties; a mass-scaled lattice reference.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Flux-grown crystals | established |
| C-01: TN = 5 K | established in part |
| D-01: Poor metal vs polycrystals | established |
| E-09: Fermi-surface reconstruction | not established |
| F-01: Low formation energies | established |
| F-05: Defects modify properties | established in part |
| G-05: Four-fold from topology | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Flux-grown crystals | 1 | Supported |  | High |
| A-02 | EDS stoichiometry | 1 | Partially Supported | Minor | High |
| A-03 | Laue quality | 1 | Supported |  | Medium |
| A-04 | XRD indexing | 1 | Partially Supported | Major | Medium |
| A-05 | Site occupancy from 200/111 | 1 | Unsupported | Minor | Medium |
| B-01 | Curie-Weiss moment | 1 | Supported |  | High |
| B-02 | Weiss temperature | 1 | Contradicted | Minor | High |
| B-03 | Agreement with polycrystals | 1 | Cannot Evaluate | Minor | Low |
| B-04 | Canting from ZFC-FC | 2 | Unsupported | Minor | Medium |
| B-05 | Maximum at Tt | 1 | Contradicted | Minor | High |
| B-06 | Metamagnetic inflection | 1 | Supported |  | Medium |
| B-07 | Reduced saturation from CEF | 1 | Partially Supported | Minor | Medium |
| C-01 | TN = 5 K | 2 | Partially Supported | Major | Medium |
| C-02 | Lambda anomaly | 1 | Partially Supported | Minor | Medium |
| C-03 | No feature at Tt | 1 | Supported |  | High |
| C-04 | CEF Schottky maximum | 1 | Supported |  | High |
| C-05 | Excess attributed to electrons | 1 | Contradicted | Minor | High |
| C-06 | Entropy at TN | 1 | Supported |  | Medium |
| C-07 | Entropy overshoot | 1 | Partially Supported | Minor | High |
| D-01 | Poor metal vs polycrystals | 2 | Supported |  | Medium |
| D-02 | Low RRR | 1 | Supported |  | High |
| D-03 | Kink and spin disorder | 1 | Supported |  | Medium |
| D-04 | Isotropic MR | 1 | Unsupported | Minor | High |
| D-05 | MR shape to 50 K | 1 | Contradicted | Minor | High |
| D-06 | Negative slope from dGF | 2 | Partially Supported | Minor | Medium |
| D-07 | High-T MR | 1 | Supported |  | High |
| D-08 | Positive MR origins | 2 | Unsupported | Minor | Medium |
| D-09 | Contrast with polycrystals | 2 | Supported |  | Medium |
| E-01 | C4 to C2 crossover | 2 | Partially Supported | Minor | High |
| E-02 | Lorentz force reading | 1 | Contradicted | Minor | Medium |
| E-03 | Four-fold to 50 K | 1 | Supported |  | Medium |
| E-04 | [100] called two-fold | 1 | Contradicted | Major | High |
| E-05 | Magnetism not sole cause | 1 | Supported |  | High |
| E-06 | Pd3Pb comparison | 1 | Unsupported | Minor | High |
| E-07 | TbPtBi comparison | 1 | Cannot Evaluate | Minor | Low |
| E-08 | Fermi-surface symmetry | 3 | Unsupported | Major | High |
| E-09 | Fermi-surface reconstruction | 3 | Unsupported | Critical | High |
| F-01 | Low formation energies | 2 | Supported |  | Medium |
| F-02 | Antisites unlikely | 1 | Supported |  | Medium |
| F-03 | Ideal semiconductor | 1 | Supported |  | High |
| F-04 | Vacancy gives metal | 2 | Partially Supported | Major | High |
| F-05 | Defects modify properties | 2 | Partially Supported | Major | Medium |
| F-06 | Pockets explain four-fold | 3 | Unsupported | Major | High |
| F-07 | RENiSb weak metallicity | 2 | Unsupported | Minor | Medium |
| G-01 | AFM confirmed by three probes | 1 | Partially Supported | Minor | High |
| G-02 | Disorder scattering | 1 | Supported |  | Medium |
| G-03 | DFT supports metallicity | 2 | Partially Supported | Major | High |
| G-04 | Positive MR falls at high field | 1 | Partially Supported | Minor | High |
| G-05 | Four-fold from topology | 3 | Unsupported | Critical | High |
| G-06 | Family-wide disorder | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | I. Karla, J. Pierre, R. V. Skolozdra, Physical properties and giant magnetoresistance in RNiSb compounds, J. Alloys Compd. 265, 42 (1998) | abstract | confirmed |
| C-002 | J. Pierre, I. Karla, Giant magnetoresistance in RENiSb semiconductors (RE=Tb,Dy,Ho), J. Magn. Magn. Mater. 217, 74 (2000) | metadata | unverified |
| C-003 | K. Ciesielski et al., High-temperature power factor of half-Heusler phases RENiSb (RE = Sc, Dy, Ho, Er, Tm, Lu), J. Alloys Compd. 816, 152596 (2020) | abstract | confirmed |
| C-004 | S. Sportouch et al., Observed Properties and Electronic Structure of RNiSb Compounds (R = Ho, Er, Tm, Yb and Y), MRS Proc. 545, 421 (1998) | abstract | confirmed |
| C-005 | A. Agarwal et al., Magnetic and electrical transport properties of the single-crystalline half-Heusler antiferromagnet DyNiSb, Phys. Rev. B 112, 184433 (2025) | full_text | confirmed |
| C-006 | I. Karla, J. Pierre, B. Ouladdiaf, Magnetic structures of RNiSb compounds (R=rare earths) investigated by neutron diffraction, Physica B 253, 215 (1998) | abstract | confirmed |
| C-007 | I. Karla et al., Crystalline electric field in RNiSb compounds investigated by inelastic neutron scattering, Physica B 271, 294 (1999) | metadata | unverified |
| C-008 | Y. Shapira, R. L. Kautz, Effect of spin splitting of the conduction band on the resistivity and Hall coefficient, Phys. Rev. B 10, 4781 (1974) | abstract | confirmed |
| C-009 | A. Collaudin et al., Angle Dependence of the Orbital Magnetoresistance in Bismuth, Phys. Rev. X 5, 021022 (2015) | abstract | confirmed |
| C-010 | J. Chen et al., Anisotropic magnetoresistance and the field-induced anomalous valley inversion in half-Heusler TbPtBi, Appl. Phys. Lett. 122 (2023) | abstract | confirmed |
| C-011 | N. J. Ghimire et al., Anisotropic angular magnetoresistance and Fermi surface topology of the candidate novel topological metal Pd3Pb, Phys. Rev. Mater. 2, 081201 (2018) | full_text | confirmed |
| C-012 | P. Dey, B. Dutta, Decisive role of interstitial defects in half-Heusler semiconductors: An ab initio study, Phys. Rev. Mater. 5, 035407 (2021) | abstract | confirmed |
| C-013 | M. J. Winiarski, K. Bilińska, High thermoelectric power factors of p-type half-Heusler alloys YNiSb, LuNiSb, YPdSb, and LuPdSb, Intermetallics 108, 55 (2019) | abstract | confirmed |
| C-014 | A. Fente et al., Low temperature magnetic transitions of single crystal HoBi, arXiv:1309.1113 | full_text | confirmed |
| C-015 | J.-M. Zhang et al., Topological quantum phase transition in the magnetic semimetal HoSb, arXiv:2104.12054 | full_text | confirmed |
| C-016 | J. Gaudet et al., Spin-orbital order and excitons in magnetoresistive HoBi, arXiv:2301.05141 | full_text | confirmed |
| C-017 | K. Ciesielski et al., High-temperature thermoelectric properties of half-Heusler phases Er1-xHoxNiSb, arXiv:1805.02435 | full_text | confirmed |
| C-018 | S. T. Baidak, A. V. Lukoyanov, Common Topological Features in Band Structure of RNiSb and RSb Compounds for R = Tb, Dy, Ho, Materials 16, 242 (2023) | full_text | confirmed |
| C-019 | L. B. McCusker et al., Rietveld refinement guidelines, J. Appl. Cryst. 32, 36 (1999) | abstract | confirmed |
| C-020 | S. Mugiraneza, A. M. Hallas, Tutorial: a beginner's guide to interpreting magnetic susceptibility data with the Curie-Weiss law, Commun. Phys. 5, 95 (2022) | abstract | confirmed |

## Appendix C: Limits of this review

- The journal version was not read; findings apply to arXiv v1.
- Values from figures were read from raster images; reading uncertainties are given with each. The XRD lattice parameters assume Cu Kα, which the paper does not state. No raw data were available.
- Refs. [25] and [42] were not reached; Refs. [29], [30], [33], [39], [41], [44], [45], [46], [50] only as abstracts or summaries (open-copy searches: OpenAlex and arXiv). Ref. [39]'s repository copy and Ref. [29]'s publisher copy could not be downloaded from this session.
- The statements about what a normal demonstration needs for Fermi-surface and defect claims are reviewer judgement without a verified benchmark.
- The identification of a second phase is a hypothesis and was not tested.
