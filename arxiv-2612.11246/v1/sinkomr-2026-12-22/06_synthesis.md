# Review of "Field-Induced Néel Vector Rotation and Magnon Gap in the Frustrated Antiferromagnet GdIn3"

| | |
|---|---|
| Paper | arXiv:2612.11246v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports crystal growth, magnetometry, heat capacity, a molecular-field exchange analysis and DFT for cubic GdIn3, and claims a field-induced Néel-vector rotation near 0.5 T and a 28.45 K magnon gap. The structure, the antiferromagnetic transition near 46 K, the Curie–Weiss fit, the low-field magnetization anomaly and the algebra of the exchange analysis stand. The magnon gap does not: the paper's own spin-flop field of 0.5 T corresponds to a gap below 1 K, and below 6.6 K its heat-capacity data follow the gapless form γT + βT³ closely (they do not by themselves exclude a smaller gap). The rotation claim holds only as a reorientation of moments or domains, and the magnetization figures disagree with the susceptibility figures by about 20 %.

**In plain language.** The paper says it found an energy threshold that magnetic waves in this material must overcome. Its own measurements point the other way. A weak magnet already tips the magnetic moments, which a large threshold would prevent. The other findings about when the material orders magnetically are sound.

## 2. What the paper establishes

- Cubic AuCu3-type structure (A-01) and antiferromagnetic order near 46 K seen in susceptibility and heat capacity (B-01, E-01).
- Curie–Weiss moment near the Gd3+ value and a negative θ (B-02).
- A field-induced change between about 0.3 and 2 T: M(B) kink and χ plateau (D-01, B-04), consistent with moments turning perpendicular to the field (D-02).
- M(B) linear to 7 T (B-07).
- Within molecular-field theory, two exchange constants cannot give both temperatures, a third can, and C-type order is compatible (C-01, C-02, C-03).
- Magnetic entropy close to R ln 8, as far as the background allows (E-02); a reasonable lattice model at high T (E-03).
- Calculated metallic bands (A-02, A-04) and no altermagnetism for the doubled C-type cell (D-06).

## 3. Main problems

### 3.1 Critical

#### I-1: The 28.45 K magnon gap is not supported by the paper's data (E-06, E-07, E-09)

Three independent points. First, an antiferromagnet's moments flop when gµB·B reaches roughly the lowest gap; 0.5 T is 0.67 K, while 28.45 K is 21 T (Fig. 4b against §III.D). Second, Cp/T is linear in T² at low T (Fig. 6a inset), and digitised Fig. 6c points from 2 to 6.6 K fit γT + βT³ with rms 0.003–0.006 J/mol K, against 0.023–0.026 for the 28.45 K form (two independent digitisations); the best-fit gap depends on the range (about 16 to 28 K). The "T³ fit" drawn for comparison tends to about 0.33 J/mol K at T = 0, so it is not the gapless law. Third, the offered validation compares 21 T with a high-field transition at 30–32 T and calls it close agreement. A gapped form can describe 2–14 K, but so can a gapless form with a higher-order term. A second, higher gapped magnon branch is not excluded, but it would not give activated behaviour while a soft branch exists. The statement about ∆/TN and frustration falls with the gap. Resolution: refit with correct forms, and measure the gap spectroscopically.

### 3.2 Major

#### I-2: Néel-vector rotation and competing structures go beyond bulk magnetization (D-03, D-04)

The data show a reorientation. They do not show a single Néel vector along B at low field (χ(2 K)/χ(TN) ≈ 0.6, where a single parallel domain would give about zero), a second magnetic structure, or C/E coexistence. A field of 0.5 T gains about 3 mK per Gd, against exchange energies of kelvins, so it cannot select another ordering vector. The paper itself says E-type is hypothetical, yet presents rotation between competing configurations in §I and Fig. 5. Resolution: diffraction or resonant x-ray scattering in field; torque against angle.

#### I-3: Magnetization scale is internally inconsistent (B-05)

At 5 T and 2 K, Fig. 4a gives M/B = 0.061 emu/mol and Fig. 3a gives 0.051; at 60 K the ratio is also about 1.19. At 0.1 T and 2 K, Fig. 3a and 3b differ by about 17 %. The quoted χ(TN) = 0.0527 agrees with Fig. 3a within about 2 %, but Fig. 3b gives 0.050 and Fig. 4a about 0.060. Signs and shapes survive; absolute values, including the moment if Fig. 4 were right, need checking. Resolution: raw moments, mass and corrections.

#### I-4: Low-temperature γ, β and θD include magnetic contributions (E-04)

Total Cp/T in the ordered state is read as electronic plus phonon terms. The paper's own background gives a lattice β of about 1.2 mJ/mol K⁴, not 4.4; the rest appears in Cmag. Resolution: measure a non-magnetic analogue.

#### I-5: "Considerably high frustration" overstates f ≈ 2.3 (B-03)

Strong frustration is conventionally f of order 10 or more [C-006], and the paper's own J1–J2 mean-field reference value is 3. The narrower statement, competing exchange of moderate size, stands.

## 4. Minor and cosmetic points

- Ref. 17 is resonant x-ray diffraction on single crystals, not powder neutron diffraction (C-04); the earlier studies were not all polycrystalline (C-05).
- Bc′ from Eq. 1 is 74 T, not 78 T (B-08).
- The slope softening with temperature is not what Fig. 4 shows below TN (B-06).
- "Weakly first-order" has no hysteresis evidence (D-05).
- The skyrmion proposal rests on a C/E coexistence the paper has not observed; it is worded as a suggestion for further study (D-07).
- ∆/TN is tied to frustration without a stated relation, and falls with the gap (E-08).
- The AFM Dirac crossing is not resolved in Fig. 2b (A-03).
- 32 T and 3.5 µB from ref. 15 could not be checked; a later study gives 30 T [C-002] (B-09).
- Magnetovolume coupling is offered without testing fluctuations (E-05).
- Frustration-induced gap without anisotropy lacks shown support (E-10).
- The mean-field curve is only rough and not a test of RKKY (E-11).
- Appendix A/B cross-reference: the text sends the C/G condition to Appendix A; it is in Appendix B.
- No data statement, fit ranges or uncertainties.

## 6. References

Ref. 17 supports the C-type vector but not the technique or sample form attributed to it. Ref. 15 could not be read beyond its record. Ref. 62's abstract concerns magnon decay. Refs. 29 and 61 were not opened.

## 7. Methods

Magnetometry shows the transition and crossover clearly but its normalisation conflicts between figures. Reorientation is inferred from one field direction. The heat-capacity background has no reference compound. The gap comparison uses a wrong gapless curve. The molecular-field algebra is sound and its underdetermination is stated. DFT parameters are largely given; magnetic symmetry and U are not.

## 8. What would settle the open questions

Smallest set for the Critical issue: (1) refit Fig. 6c and the inset with γT+βT³ and the gapped form over stated ranges, with residuals; (2) antiferromagnetic resonance or inelastic scattering for the gap.

Further: diffraction or resonant x-ray scattering in field; torque against field angle; one normalised magnetometry data set; LaIn3 heat capacity; heat capacity below 1 K.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: AFM order at 46 K | established |
| B-02: Curie–Weiss parameters | established |
| B-03: considerably high frustration | established in part |
| C-03: molecular-field description | established |
| D-01: 0.5 T anomaly | established |
| D-02: spin-flop-like reorientation | established |
| D-03: compelling evidence for Néel-vector rotation | established in part |
| D-04: rotation between competing configurations | established in part |
| E-02: entropy approaches R ln 8 | established |
| E-06: 28.45 K magnon gap | contradicted |
| E-07: gapless spectrum ruled out | contradicted |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | cubic structure | 1 | Supported | none | High |
| A-02 | DFT metallic bands | 1 | Supported | none | Medium |
| A-03 | Dirac crossing in AFM phase | 2 | Partially Supported | Minor | Medium |
| A-04 | RKKY stabilises order | 1 | Supported | none | Medium |
| B-01 | Néel cusp | 1 | Supported | none | High |
| B-02 | Curie–Weiss parameters | 1 | Supported | none | Medium |
| B-03 | degree of frustration | 2 | Partially Supported | Major | Medium |
| B-04 | high-field plateau | 1 | Supported | none | High |
| B-05 | susceptibility scale | 1 | Partially Supported | Major | High |
| B-06 | slope softening | 1 | Contradicted | Minor | High |
| B-07 | linear magnetization | 1 | Supported | none | High |
| B-08 | saturation field estimate | 1 | Partially Supported | Minor | High |
| B-09 | previous high-field result | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | two-neighbour model insufficient | 2 | Supported | none | High |
| C-02 | J3 value | 2 | Supported | none | High |
| C-03 | C-type compatibility | 2 | Supported | none | High |
| C-04 | powder neutron diffraction | 1 | Contradicted | Minor | High |
| C-05 | earlier polycrystal studies | 1 | Contradicted | Minor | Medium |
| D-01 | low-field anomaly | 1 | Supported | none | High |
| D-02 | spin-flop-like reorientation | 2 | Supported | none | Medium |
| D-03 | compelling evidence, hallmark | 2 | Partially Supported | Major | Medium |
| D-04 | competing configurations | 3 | Partially Supported | Major | High |
| D-05 | weakly first order | 2 | Unsupported | Minor | High |
| D-06 | not an altermagnet | 1 | Supported | none | Medium |
| D-07 | skyrmion conditions | 3 | Unsupported | Minor | High |
| E-01 | λ anomaly | 1 | Supported | none | High |
| E-02 | entropy recovery | 1 | Supported | none | Medium |
| E-03 | background and gamma | 1 | Supported | none | Medium |
| E-04 | gamma, beta and Debye temperature | 2 | Unsupported | Major | High |
| E-05 | jump and magnetovolume coupling | 2 | Unsupported | Minor | Medium |
| E-06 | finite gap | 3 | Contradicted | Critical | High |
| E-07 | gapless spectrum ruled out | 3 | Contradicted | Critical | High |
| E-08 | gap versus frustration scale | 2 | Unsupported | Minor | High |
| E-09 | critical field validation | 3 | Contradicted | Major | High |
| E-10 | gap without anisotropy | 2 | Unsupported | Minor | Medium |
| E-11 | mean-field curve | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Malachias et al., PRB 77, 094425 (2008) | abstract | confirmed |
| C-002 | Kletowski et al., High-field de Haas–van Alphen effect in GdIn3, Phys. Status Solidi A 196, 356 (2003) | abstract | confirmed |
| C-003 | Kletowski et al., High magnetic field properties of GdIn3, Physica B 281-282, 163 (2000) | metadata | unverified |
| C-004 | Yin et al., Electronic structure of antiferromagnetic Dirac semimetal candidate GdIn3, PRMaterials 6, 084203 (2022) | abstract | confirmed |
| C-006 | Ramirez and Syzranov, Short-range order and hidden energy scale in geometrically frustrated magnets, Mater. Adv. 6, 1213 (2025); arXiv 2024 | full_text | corrected |
| C-007 | Johnston, Unified molecular field theory for collinear and noncollinear Heisenberg antiferromagnets, PRB 91, 064427 (2015); arXiv 2014 | full_text | corrected |
| C-008 | Zhitomirsky and Chernyshev, Spontaneous magnon decays, Rev. Mod. Phys. 85, 219 (2013); arXiv 2012 | abstract | confirmed |
| C-009 | Šmejkal, Sinova and Jungwirth, Beyond conventional ferromagnetism and antiferromagnetism, PRX 12, 031042 (2022) | full_text | confirmed |
| C-010 | Silva et al., Physical properties of antiferromagnetic single crystal GdIn3, Mater. Lett. 175 (2016) | metadata | unverified |
| C-011 | Bogdanov, Zhuravlev and Rößler, Spin-flop transition in uniaxial antiferromagnets, PRB 75, 094425 (2007); arXiv 2006 | abstract | confirmed |
| C-012 | García, Sereni and Aligia, Specific heat of Gd3+ and Eu2+ based magnetic compounds, PRB 113, 054410 (2026); arXiv 2024 | full_text | corrected |

## Appendix C: Limits of this review

Ref. 15 and refs 29 and 61 were not read; several hosts were blocked by the session's network settings, so sources were mostly read as abstracts. Fit statistics come from points digitised from Fig. 6c (about ±0.03 J/mol K), not the authors' data. C-05 also rests partly on the title of ref. 16, whose text was not read [C-010]. No supplementary material exists. No DFT was rerun.
