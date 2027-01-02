# Review of "Thermodynamic and electrical transport properties of the half-Heusler plumbide TbAuPb"

| | |
|---|---|
| Paper | arXiv:2607.14011v1 |
| Notices on the paper | none found on the arXiv page; journal record (Phys. Rev. Materials 10, 064407) not checked |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6; effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports single crystals of TbAuPb, its magnetism and heat capacity, magnetoresistance, angular magnetoresistance and Hall effect, and band-structure calculations. The basic materials results hold: the half-Heusler structure, antiferromagnetic order near 4.5 to 5 K, an anomaly at Bc ≈ 5 T (2 K), hole-like multiband Hall response, and an angular magnetoresistance that gains new lobes in field. One headline statement does not stand: that the field-induced ferromagnetic state is topologically trivial. The paper's own band plot keeps Γ6 below Γ8, its text calls the state transient, and no invariant is computed. The quantitative transport analysis also does not close: the two-band carrier parameters and the Hall conductivity cannot be reconciled with the measured resistivity, and the stated angular-rotation axes do not fit the symmetry of the data.

**In plain language.** The authors grew crystals of a new-to-study magnetic material and measured how it conducts electricity in magnetic fields. The measurements of its magnetic ordering look solid. The numbers given for how many charge carriers it has do not add up against the paper's own resistance data. A claim from computer calculations about how its electronic "topology" changes in a magnet is not shown.

## 2. What the paper establishes

- Cubic MgAgAs-type (half-Heusler) structure, with a careful single-crystal refinement (A-01); the inversion-strength parameter arithmetic (A-04).
- Curie-Weiss behaviour with µeff = 9.4 µB (B-01), long-range order near TN (B-02), a field-induced anomaly at Bc (B-03) and the Dulong-Petit approach (B-05).
- RRR 5.3 (C-01), negative MR between TN and about 50 K (C-04), large positive MR near 45° at 2 K (C-07), and a contrast with GdAuPb (C-09).
- Angular magnetoresistance that gains higher harmonics from about 3 to 6 T at 2 K while a 7 K control stays two-fold (D-02), showing coupling to the magnetic order (D-03).
- A positive, curved Hall resistivity: more than one carrier population with holes predominating (E-01).
- In the calculations: a semimetal (F-01) with inverted band order in the nonmagnetic state (F-02), a correct DOS-to-γ conversion (F-04) and a pressure trend (F-07).

## 3. Main problems

### 3.1 Critical

#### I-1: The ferromagnetic state is not shown to be topologically trivial (F-03)

The abstract says TbAuPb "becomes topologically trivial in the field-induced ferromagnetic state". In Fig. 5(a), right, the state labelled Γ6 still lies about 0.7 eV below Γ8; by the criterion in the Introduction, trivial order would need Γ8 below Γ6 [C-003]. Section IV argues from s-type weight on the conduction bands, which the right panel does draw as s-type, and then says other bands also carry s weight, indicating "some transient state between topologically trivial and nontrivial band order". With magnetic order, time-reversal symmetry is broken and the nonmagnetic Z2 classification does not carry over. No Chern number, Berry curvature or Weyl-node search is shown. Orbital weights at Γ and a Weyl-node or Chern-number calculation would settle it.

### 3.2 Major

#### I-2: Carrier parameters and Hall conductivity do not close against the resistivity (E-02, E-05)

Fig. 4(c) and Table I are the paper's quantitative Hall analysis. Three checks, all from the paper's own numbers (reading errors a few per cent):

| T (K) | ρ(0) from Table I (µΩ cm) | ρ(0) measured, Fig. 2a | σxy(9 T) in Fig. 4c | σxy(9 T) from Figs. 2 and 4b (Ω⁻¹cm⁻¹) |
|---|---|---|---|---|
| 100 | 1750 | 268 | 117 | 78 |
| 200 | 3400 | 283 | 98 | 64 |
| 300 | 320 | 293 | 93 | 55 |

The 300 K row looks consistent in ρ only because its n1 (6.5×10¹⁹ cm⁻³) gives σxy = 795 Ω⁻¹cm⁻¹, not 93. With 6.5×10¹⁸ the fit is reproduced (101) and ρ(0) becomes 2800 µΩ cm. So the tabulated densities do not account for the conduction, even before the 1.5 to 1.7 scale difference in σxy (E-05). That difference alone could come from a second specimen, which the paper neither states nor excludes. Explanations not excluded: a further low-mobility band, or a Hall specimen that differs from the resistivity specimen. A stated tensor inversion, and a joint σxx and σxy fit with uncertainties, would settle it. The sign of the Hall response (E-01) is not affected.

#### I-3: The angular-rotation geometry does not fit the data (D-05)

With current along [1-10] and the field in the (1-10) plane, cubic F-43m symmetry and Onsager reciprocity require ρ(θ) to be mirror-symmetric about [001] and [110]. Figure 3 is mirror-symmetric about θ = 0° and 90°, but Fig. 3(a) refers θ to [111] and [11-2], neither of which is such a line. Also, after removing the stated offsets, ρ at 9 T is 66.6 µΩ cm at 0° and 56.8 at 90°, while Fig. 2(b) implies about 76 for B ∥ [111]. Possible explanations include a mislabelled axis, a different specimen, a (111) twin or undescribed symmetrisation. The change of AMR shape with field (D-02) survives; which crystal directions the lobes point to does not follow until θ = 0 is identified.

#### I-4: The high-field state is not shown to be antiferromagnetic (B-04)

M(B) and MR show a change at Bc and M(7 T) ≈ 2.85 of 9 µB, so the state above Bc is not polarized. Nothing shows that it is ordered, or how. The paper itself says neutron diffraction is needed for the magnetic structures. In-field heat capacity and diffraction would settle it.

#### I-5: The anomalous Hall effect is asserted in the Summary but not extracted (E-04)

Section III B says the anomalous term "can not be reliably separated" and allows Fermi-surface reconstruction as the origin of the slope change; a bump near 1.5 T at TN is reported there but not analysed; the Summary says the data indicate an anomalous Hall effect. Field-dependent mobilities are a further ordinary route [C-009].

## 4. Minor and cosmetic points

- A-02: EDX does not establish single-phase crystals; a feature near 7 K in dρ/dT could be residual Pb, which superconducts at 7.2 K [C-007]. This is a hypothesis; a field of about 0.1 T should remove it if so.
- A-03: an uncited 1988 study of RAuPb compounds exists [C-008]; check it before calling TbAuPb new.
- B-02 (Supported): C(T) puts TN at about 4.5 K, so the 5 K data are not in the ordered state.
- C-02: the dρ/dT maximum is at about 4.1 K.
- C-03: TMR maxima are at 7.2 and 6.6 T at 2 and 3 K, not near Bc of 5 and 4 T.
- C-05: the clear LMR sign change below TN is at 4 K, not 5 K.
- C-06: at 2 K the 90° curve is separated from the others below Bc; the Bc line in Fig. 2(d), about 5.4 T, differs from the 5 T of Fig. 1(c).
- C-08: angle-dependent MR does not indicate non-collinear order in particular.
- C-10: paramagnetic MR is positive at 100 to 300 K.
- D-01: at 1 and 3 T there are no peaks at 90°.
- D-04: the large side lobes are near 70°, 110°, 250°, 290° (small ones near 30°, 150°, 210°, 330°); the stated 123° and 203° do not match the large lobes.
- E-03: a mobility change at Bc is a third explanation for the slope change.
- F-05: negative MR reaches −26 % and is anisotropic at 2 K.
- F-06: calculated anticrossings lie 30 to 110 meV above EF and are not linked to the data.
- F-08: the field-driven topology change rests on F-03; support from [31] and [46] for a pressure-driven change is not confirmed.
- F-09: the ARPES source is more hedged, and speaks of Berry phase, not curvature.
- The 4f treatment in the nonmagnetic calculation and all fit uncertainties are not stated.

## 6. References

Chadov et al. [27] supports the band-inversion criterion (full text, preprint). Al-Sawai et al. [2] supports the inversion-strength relation for nonmagnetic compounds (abstract). Chen et al. [38] supports the TbPtBi inversion (abstract). The GdAuPb paper [31] supports the MR and AHE statements, not a pressure-driven change (abstract). The ARPES study [43] supports its citation in part (full text, preprint). Saeidi and Nourbakhsh [46] could not be read. All 46 listed references exist as cited.

## 7. Methods

Structure determination and Curie-Weiss analysis are sound, and the 7 K angular sweep is a useful control. Gaps: no phase-purity check for Pb flux; no test of the high-field magnetic order; undescribed rotation origin, offsets and tensor inversion; σxx not used in the carrier fit; FM topology not computed; no uncertainties, specimen list or data deposit.

## 8. What would settle the open questions

1. State how σxy was computed and on which crystal; refit σxx and σxy together (resolves I-2).
2. Identify θ = 0 by Laue diffraction and show raw ρ(θ) (resolves I-3).
3. Compute orbital weights at Γ and Weyl nodes or Chern numbers for the FM state (resolves I-1, the only Critical issue; this alone is the minimum for it).
4. In-field C(T) and neutron diffraction (I-4).
5. Hall data to higher field with ρxx (I-5).
6. ρ(T) near 7 K at zero field and 0.1 T (A-02).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: half-Heusler structure | established |
| B-02: antiferromagnetic order at TN = 5 K | established |
| B-04: different AFM phase in high field | established in part |
| D-02: AMR changes symmetry near the transition | established |
| D-03: transport coupled to magnetic order | established |
| E-01: multiband, hole-dominated transport | established |
| F-02: band inverted, nonmagnetic state | established |
| F-03: topologically trivial, FM state | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | MgAgAs-type structure | 1 | Supported |  | High |
| A-02 | single phase, near-equiatomic | 1 | Partially Supported | Minor | Medium |
| A-03 | TbAuPb novel and previously unstudied | 2 | Cannot Evaluate | Minor | Low |
| A-04 | band-inversion parameter t | 1 | Supported |  | High |
| B-01 | Curie-Weiss parameters | 1 | Supported |  | High |
| B-02 | antiferromagnetic order at 5 K | 1 | Supported |  | Medium |
| B-03 | field-induced anomaly at Bc | 1 | Supported |  | High |
| B-04 | high-field phase is another antiferromagnet | 2 | Partially Supported | Major | Medium |
| B-05 | Dulong-Petit approach | 1 | Supported |  | High |
| C-01 | semimetallic-like ρ(T), RRR 5.3 | 1 | Supported |  | Medium |
| C-02 | dρ/dT peak at TN | 1 | Partially Supported | Minor | Medium |
| C-03 | TMR maximum near Bc | 2 | Contradicted | Minor | High |
| C-04 | negative MR above TN | 1 | Supported |  | Medium |
| C-05 | LMR sign change at 5 K | 1 | Partially Supported | Minor | Medium |
| C-06 | isotherms overlap below Bc | 1 | Partially Supported | Minor | High |
| C-07 | large positive MR near 45° | 2 | Supported |  | High |
| C-08 | non-collinear moments in high field | 2 | Unsupported | Minor | Medium |
| C-09 | MR differs from GdAuPb | 1 | Supported |  | Medium |
| C-10 | negative MR in the paramagnetic state | 1 | Partially Supported | Minor | High |
| D-01 | peaks at 90° invert above 5 T | 1 | Contradicted | Minor | High |
| D-02 | AMR changes shape near Bc | 2 | Supported |  | Medium |
| D-03 | transport coupled to magnetic order | 1 | Supported |  | High |
| D-04 | AMR peak angles | 1 | Contradicted | Minor | High |
| D-05 | stated rotation geometry | 2 | Contradicted | Major | Medium |
| E-01 | multiband, holes predominate | 2 | Supported |  | Medium |
| E-02 | two-band carrier parameters | 2 | Unsupported | Major | High |
| E-03 | slope change at Bc: AHE or Fermi surface | 2 | Partially Supported | Minor | Medium |
| E-04 | anomalous Hall effect present | 2 | Unsupported | Major | High |
| E-05 | Hall conductivity curves | 1 | Unsupported | Major | Medium |
| F-01 | semimetal with pockets at Γ and X | 1 | Supported |  | Medium |
| F-02 | band inverted in the nonmagnetic state | 2 | Supported |  | Medium |
| F-03 | topologically trivial in the FM state | 2 | Unsupported | Critical | Medium |
| F-04 | Sommerfeld coefficient from DOS | 1 | Supported |  | High |
| F-05 | no chiral anomaly; negative MR small and isotropic | 2 | Partially Supported | Minor | Medium |
| F-06 | anticrossings may contribute | 2 | Partially Supported | Minor | Medium |
| F-07 | pressure trend of band order | 2 | Supported |  | Medium |
| F-08 | close to a topological critical point | 2 | Unsupported | Minor | Medium |
| F-09 | ARPES on RPtBi | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liu et al., Appl. Phys. Lett. 124, 033102 (2024) | abstract | confirmed |
| C-002 | Saeidi and Nourbakhsh, J. Magn. Magn. Mater. 451, 681 (2018) | metadata | unverified |
| C-003 | Chadov et al., Nat. Mater. 9, 541 (2010) | full_text | confirmed |
| C-004 | Al-Sawai et al., Phys. Rev. B 82, 125208 (2010) | abstract | confirmed |
| C-005 | Chen et al., Appl. Phys. Lett. 122, 201902 (2023) | abstract | confirmed |
| C-006 | Liu et al., Phys. Rev. B 83, 205133 (2011) | full_text | confirmed |
| C-007 | Sokolov et al., arXiv:cond-mat/0703765 | full_text | confirmed |
| C-008 | Marazza, Rossi and Ferro, J. Less-Common Met. 138, 189 (1988) | metadata | unverified |
| C-009 | Kurumaji et al., PNAS 121, e2318411121 (2024) | full_text | confirmed |
| C-010 | Kusakabe et al., Phys. Rev. B 112, 205119 (2025) | abstract | confirmed |
| C-011 | de Gennes and Friedel, J. Phys. Chem. Solids 4, 71 (1958) | metadata | unverified |

## Appendix C: Limits of this review

- Values read from plots carry the reading uncertainties given in the extraction; no raw data were available.
- The published journal version was not opened, so differences from arXiv v1 and notices on it are not known.
- [31], [38], [2] were read as abstracts only; [46] was not read after searches of OpenAlex, Crossref, Semantic Scholar and arXiv (an index page was not reachable); [37] was not opened.
- [27] and [43] were read as arXiv preprints.
- The 1988 RAuPb study was reached only as a bibliographic record; ScienceDirect refused automated access.
- The symmetry argument (I-3) and the Drude checks (I-2) are the review's own derivations and have not been checked by a person.
- CSD deposition 2522510 was not opened.
