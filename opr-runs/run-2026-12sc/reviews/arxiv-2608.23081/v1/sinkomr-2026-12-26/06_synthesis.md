# Review of "Interplay of Magnetic Order, Structural Stability, and Orbital Ordering in BaFe2X3 (X = S and Se)"

| | |
|---|---|
| Paper | arXiv:2608.23081v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper combines two resistivity curves with DFT and DFT+U calculations of BaFe2S3 and BaFe2Se3 to argue that magnetic order sets structure, orbital order and transport, and thereby explains why the two compounds differ. The calculations do show that relaxed bond lengths, occupied densities and band anisotropy depend on the magnetic order, and GGA without U gives the observed stripe (S) and block (Se) ground states. The explanation of the transport contrast is only partly supported: bands, orbitals and transport are computed only for BaFe2Se3, and sigma/tau at a fixed level inside a band omits the carrier activation that controls an insulator's resistivity. The U = 0 gaps in Table I have the right ordering, but the paper does not use them for this argument. The default U = 3 eV gives the wrong magnetic ground state for BaFe2S3 and gaps several times the measured ones, and the named antiferroic orbital patterns are not visible in the figures.

**In plain language.** The authors use computer calculations to ask why one of two closely related iron compounds conducts much worse than the other. The calculations show that the way the iron magnets line up changes the atomic arrangement. They give only a partial hint of why the two compounds conduct differently, because only one of the two was analyzed in detail, and the quantity computed is not the one measured.

## 2. What the paper establishes

- Both compounds show resistivity slope anomalies above TN (A-01, A-03); orbital involvement is a reasonable, hedged reading supported by earlier spectroscopy (A-02).
- Among four collinear orders, GGA gives stripe for BaFe2S3 (B-04) and block for BaFe2Se3; U = 3 eV gives block for both (B-05, B-06). Reporting both U values openly in Table I is what lets a reader check this.
- Relaxed structure and occupied-state density depend on magnetic order (B-02, B-03, C-12, C-11), with a torus of Se density inside the spin block (C-09).
- Band degeneracy in the Cmcm Neel state and splitting in the Pnma Neel state are shown (C-01, C-02, C-03, C-05, C-06).
- GGA without U reproduces both observed magnetic ground states (B-10), with a larger gap for the selenide state than for the sulfide one (Table I(a)).
- Table II shows that sigma/tau anisotropy varies strongly between states, and that the Block-B leg hole value is about 4 times below the Stripe one (D-02 to D-05, D-09).
- Comparing two starting structures for the block states (Table IV) is a useful robustness test (F-08).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The transport explanation of the contrast is not established (D-06, E-01, D-07)

Table II, the only transport evidence, contains BaFe2Se3 alone. Its Stripe state is a P21/c structure with a claimed antiferroic order, while the argument assigns the sulfide a Cmcm stripe state with y2-z2 orbitals that is not computed (D-07). sigma/tau with the chemical potential 0.1 or 0.2 eV inside a band describes a doped metal. The measured difference is between insulators: about 55 times at 300 K and 1000 times at 200 K from Fig. 2, against a factor of about 4 in Table II. Measured activation energies for the selenide are 0.13-0.2 eV [C-003] [C-004] and the sulfide gap is 0.06-0.07 eV [C-002]. An order-of-magnitude estimate (review's own): with rho proportional to exp(Ea/kT), Ea(Se) = 0.13-0.2 eV against Ea(S) = 0.03-0.035 eV (half the 0.06-0.07 eV gap) gives exp[(0.095 to 0.17)/0.0259] = 40 to 700 at 300 K, before any difference in mobility. This assumes intrinsic activation, which hopping data [C-004] call into question.

The strongest reply is in the paper's own Table I(a): at U = 0 the gap is 0.13 eV for Stripe BaFe2S3 and 0.47 eV for Block-B BaFe2Se3, so the calculations are consistent in sign with a more resistive selenide. This keeps a narrower form of the claims (Major rather than Critical). It does not establish the orbital and cluster mechanism, and at the default U = 3 eV the two gaps are nearly equal (1.26 and 1.23 eV). It would be resolved by computing BaFe2S3 in its observed state and sigma(T) for both compounds with gaps that match experiment.

#### I-2: The adopted U = 3 eV is not supported (B-08, E-02)

Table I shows that U = 0 gives both observed magnetic ground states, whereas U = 3 eV puts BaFe2S3 in Block-B, 12 meV below stripe. For BaFe2Se3, nothing shown prefers U = 3; an earlier study adopted pure GGA as best [C-001]. U = 3 gaps are 1.07-1.26 eV against measured 0.25 eV (optical, Se) [C-003] and 0.06-0.07 eV (S) [C-002]. The paper states the BaFe2S3 failure, and its statement that both observed tendencies are reproduced holds at U = 0 (B-10). Repeat that analysis at a U justified by moments, bond lengths and gaps.

#### I-3: The named orbital orders are not shown (C-07, C-08, C-10)

In Fig. 5(c) each Fe site carries the same four-lobed density; no alternation of 3x2-r2 and 3z2-r2 is visible. In Block-B (Figs. 5(d), 8(f)) densities differ between sites, but not recognizably in that pattern. No occupations are given. Table III also gives the Neel state a leg tilt (2.80-2.85 deg) as large as Stripe and larger than Block-B, so it does not support a staggered distortion unique to these two. Site-resolved occupation matrices and Fe displacement vectors would settle this. This reading rests on rendered figures, so small modulations cannot be excluded.

#### I-4: The predicted Pc structure is not robust as shown (B-11)

Pc appears for U = 3 eV from a Pmn21 start. U = 0 gives P21; a Pm start gives Pmn21, 37.8 meV higher. No coordinates, displacement sizes, tolerance test or spin treatment in the symmetry search are given. Phonon work on the same compound argues for Pm [C-009]. Publish the structure and test tolerance and U.

## 4. Minor and cosmetic points

- A-04: the cited ARPES abstract [C-007] reports a splitting only possibly related to altermagnetism, not a resolved spin splitting.
- A-05: Ref. [8] gives about 425 K and an isostructural transition [C-006].
- A-07: Fig. 2 has no methods or provenance; the Se curve resembles a published one [C-003].
- B-07: at U = 0 the Se ground state is low-symmetry P21.
- B-09: stronger Se localization rests on measured moments more than on the U argument.
- B-12 (cosmetic): "1 x 1 x 2" supercell with a as the leg.
- C-04: no symmetry analysis; a spin-exchanging translation normally forces degeneracy [C-018].
- D-01: Fig. 6(a,b) show closed pockets, not quasi-one-dimensional surfaces.
- E-02: the computed gaps are not compared with measured ones; insulating states are obtained.
- D-08: the resistivity ratio depends strongly on temperature.
- E-03: structure and orbitals change together between the two Neel states.
- F-02: the mirror operations in Eq. (A2) do not close with the listed inversion and rotations.
- F-05: the Neel tilt exceeds the Block-B tilt called substantial.
- F-06: Pm (text), Pmc21 (Table IV) and Pmn21 (Fig. 8 labels) for Block-A.
- F-07: the 1.07 eV reference gap belongs to Block-A; the like-for-like value is 1.06 eV.
- Reference [25] (spglib) is given as npj Comput. Mater. 10, 94; the spglib paper is in Sci. Technol. Adv. Mater. Methods 4, 2384822 [C-011].

## 6. References

References read support their use for the stripe order [C-010], orbital anisotropy [C-013], Pmn21 structure [C-003], block order [C-004] [C-005], Pm assignment [C-009], Cmcm structure [C-016] and hole-type Hall response [C-008]. Refs. [7] and [8] support narrower statements. Ref. [24] could be read only as an abstract [C-014]. Two directly relevant earlier DFT studies are not cited [C-001] [C-002].

## 7. Methods

Resistivity: undocumented. Functional and U: both reported, default not justified. Relaxation: two starts compared for block states, but no coordinates or convergence data. Orbitals: density plots only. Transport: adequate for band anisotropy, not for insulating resistivity [C-019]. No data or code statement.

## 8. What would settle the open questions

1. (Resolves I-1.) The same electronic-structure and transport analysis for BaFe2S3 in its observed state, and sigma(T) for both compounds at the intrinsic chemical potential with realistic gaps.
2. A U scan with moments, bond lengths and gaps against experiment.
3. Site-resolved orbital occupations and Fe displacement vectors.
4. Relaxed coordinates, a tolerance scan and the spin treatment behind the Pc label.
5. Methods and provenance for Fig. 2.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: resistivity anomalies above TN | established |
| A-02: orbital degrees of freedom matter | established |
| B-03: magnetic order influences structure | established |
| C-12: magnetic order influences orbital ordering | established |
| D-05: magnetic order influences transport anisotropy | established |
| D-04: Block-B lower leg hole conductivity | established |
| B-10: observed magnetic tendencies reproduced | established |
| B-11: Pc structure predicted | established in part |
| C-08: antiferroic order in Block-B | established in part |
| D-06: explains higher Se resistivity | established in part |
| E-01: microscopic understanding of the contrast | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Resistivity anomalies above TN | 1 | Supported | none | High |
| A-02 | Orbital degrees of freedom matter | 1 | Supported | none | Medium |
| A-03 | Resistivity suppressed below T* in BaFe2S3 | 1 | Supported | none | High |
| A-04 | Altermagnetic ARPES splitting | 2 | Partially Supported | Minor | Medium |
| A-05 | Second transition near 400 K | 1 | Partially Supported | Minor | High |
| A-06 | Hole carriers under pressure | 1 | Supported | none | High |
| A-07 | Resistivity measurements were performed | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Stage-1 energies | 1 | Supported | none | Medium |
| B-02 | Disproportionation removed under Neel order | 1 | Supported | none | Medium |
| B-03 | Magnetic order influences structure | 2 | Supported | none | Medium |
| B-04 | GGA gives stripe order for BaFe2S3 | 1 | Supported | none | High |
| B-05 | U = 3 eV fails for BaFe2S3 | 1 | Supported | none | High |
| B-06 | Block-B with Pc at U = 3 for BaFe2Se3 | 2 | Supported | none | High |
| B-07 | GGA favours high symmetry and misses the distortion | 2 | Partially Supported | Minor | High |
| B-08 | BaFe2Se3 better reproduced by GGA+U | 2 | Unsupported | Major | High |
| B-09 | Stronger localization in BaFe2Se3 | 1 | Partially Supported | Minor | Medium |
| B-10 | Experimental magnetic tendencies reproduced | 2 | Supported | none | High |
| B-11 | Predicted Pc structure | 2 | Partially Supported | Major | Medium |
| B-12 | Block supercell dimensions | 1 | Partially Supported | Cosmetic | Medium |
| C-01 | Cmcm Neel degeneracy | 1 | Supported | none | High |
| C-02 | Splitting in Pnma Neel state | 2 | Supported | none | High |
| C-03 | Weak splitting in Stripe and Block-B | 1 | Supported | none | Medium |
| C-04 | Symmetry does not prohibit splitting | 2 | Unsupported | Minor | Medium |
| C-05 | Ferroic orbitals in Cmcm Neel | 1 | Supported | none | High |
| C-06 | Alternating tilt in Pnma Neel | 1 | Supported | none | High |
| C-07 | Antiferroic order in Stripe | 2 | Unsupported | Major | Medium |
| C-08 | Antiferroic order in Block-B | 2 | Partially Supported | Major | Medium |
| C-09 | Fe4Se cluster orbital | 2 | Supported | none | Medium |
| C-10 | Staggered distortion only in Stripe and Block-B | 2 | Partially Supported | Major | Medium |
| C-11 | Pmn21 alone does not give the Fig. 1(c) order | 1 | Supported | none | Medium |
| C-12 | Magnetic order influences orbital ordering | 2 | Supported | none | Medium |
| D-01 | Quasi-1D constant-energy surfaces | 1 | Contradicted | Minor | High |
| D-02 | Stripe hole anisotropy | 1 | Supported | none | High |
| D-03 | Block-B anisotropy by carrier side | 1 | Supported | none | High |
| D-04 | Block-B lower leg hole conductivity | 2 | Supported | none | High |
| D-05 | Magnetic order influences transport anisotropy | 2 | Supported | none | Medium |
| D-06 | Explanation of the resistivity contrast | 2 | Partially Supported | Major | Medium |
| D-07 | Orbital character assumed for BaFe2S3 | 2 | Unsupported | Major | High |
| D-08 | Two-orders resistivity difference | 1 | Partially Supported | Minor | High |
| D-09 | Confinement by block order | 2 | Supported | none | Medium |
| E-01 | Microscopic understanding of the contrast | 2 | Partially Supported | Major | Medium |
| E-02 | Mott-insulating state reproduced | 2 | Partially Supported | Minor | High |
| E-03 | Ferroic orbital change modifies leg conductivity | 2 | Partially Supported | Minor | Medium |
| F-01 | Single Fe orbit in Pnma | 1 | Supported | none | Medium |
| F-02 | Pmnb symmetry operations | 1 | Contradicted | Minor | High |
| F-03 | Two Fe sublattices in Pmn21 | 1 | Supported | none | Medium |
| F-04 | Zigzag distinguishes Block-B from Block-A | 1 | Supported | none | High |
| F-05 | Neel ladder relatively undistorted | 1 | Partially Supported | Minor | High |
| F-06 | Block-A space group | 1 | Contradicted | Minor | High |
| F-07 | Gap increase on symmetry lowering | 1 | Partially Supported | Minor | High |
| F-08 | Pm distortion not a local minimum | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. Zhang, L.-F. Lin, J.-J. Zhang, E. Dagotto, S. Dong, Sequential structural and antiferromagnetic transitions in BaFe2Se3 under pressure, Phys. Rev. B 97, 045119 (2018) | full_text | confirmed |
| C-002 | M.-T. Suzuki, R. Arita, H. Ikeda, First-principles study of magnetic properties in Fe-ladder compound BaFe2S3, Phys. Rev. B 92, 085116 (2015) | full_text | confirmed |
| C-003 | T. Aoyama et al., Polar state induced by block-type lattice distortions in BaFe2Se3, Phys. Rev. B 99, 241109 (2019) | full_text | confirmed |
| C-004 | Y. Nambu et al., Block magnetism coupled with local distortion in the iron-based spin-ladder compound BaFe2Se3, Phys. Rev. B 85, 064413 (2012) | full_text | confirmed |
| C-005 | S. Dong, J.-M. Liu, E. Dagotto, BaFe2Se3: a high TC magnetic multiferroic with large ferrielectric polarization, Phys. Rev. Lett. 113, 187204 (2014) | full_text | confirmed |
| C-006 | V. Svitlyk et al., Crystal structure of BaFe2Se3 as a function of temperature and pressure, J. Phys.: Condens. Matter 25, 315403 (2013) | full_text | confirmed |
| C-007 | S. Iwasaki et al., Possible altermagnetic band splitting in a Fe spin ladder system, J. Phys. Soc. Jpn. 94, 123704 (2025) | abstract | confirmed |
| C-008 | T. Aoyama, K. Ohgushi, Magnetotransport properties of iron-based ladder compounds, J. Phys. Soc. Jpn. 95, 054702 (2026) | full_text | confirmed |
| C-009 | M. J. Weseloh et al., Space group symmetry of BaFe2Se3: ab initio-experiment phonon study, J. Phys.: Condens. Matter 34, 255401 (2022) | full_text | confirmed |
| C-010 | H. Takahashi et al., Pressure-induced superconductivity in the iron-based ladder material BaFe2S3, Nat. Mater. 14, 1008 (2015) | full_text | confirmed |
| C-011 | A. Togo, K. Shinohara, I. Tanaka, Spglib: a software library for crystal symmetry search, Sci. Technol. Adv. Mater. Methods 4, 2384822 (2024) | full_text | confirmed |
| C-013 | K. Takubo et al., Orbital order and fluctuations in the two-leg ladder materials BaFe2X3 and CsFe2Se3, Phys. Rev. B 96, 115157 (2017) | full_text | confirmed |
| C-014 | W. Zheng et al., Room temperature polar structure and multiferroicity in BaFe2Se3, Phys. Rev. B 101, 020101 (2020) | abstract | confirmed |
| C-016 | L. Zheng et al., Gradual enhancement of stripe-type antiferromagnetism in BaFe2S3 under pressure, Phys. Rev. B 98, 180402 (2018) | full_text | confirmed |
| C-018 | L. Šmejkal, J. Sinova, T. Jungwirth, Beyond conventional ferromagnetism and antiferromagnetism, Phys. Rev. X 12, 031042 (2022) | full_text | confirmed |
| C-019 | G. K. H. Madsen, J. Carrete, M. J. Verstraete, BoltzTraP2, Comput. Phys. Commun. 231, 140 (2018) | full_text | confirmed |

## Appendix C: Limits of this review

- No calculations were rerun; no structures or data are available.
- Orbital and Fermi-surface findings rest on rendered figures.
- Published versions were not opened; preprints or abstracts were read. Ref. [24] was abstract only (HAL refused by the network policy), so the source of the Pm and Pmn21 starting structures was not checked. Ref. [7] was abstract only; [C-011] read as its arXiv preprint.
- Not read: [3] beyond abstract, [11], [14] (bibliographic record only) and background references.
- Gap values from the literature mix optical, activation and theoretical-citation sources.
