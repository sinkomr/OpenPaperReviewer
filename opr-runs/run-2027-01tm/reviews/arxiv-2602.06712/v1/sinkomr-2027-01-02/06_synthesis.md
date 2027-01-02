# Review of "Physical properties of RhGe and CoGe single crystals synthesized under high pressure"

| | |
|---|---|
| Paper | arXiv:2602.06712v1 |
| Notices on the paper | none found (arXiv listing; Crossref record of the journal version, Chin. Phys. Lett. 42, 110708) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports the growth of B20 RhGe and CoGe crystals and their resistivity, magnetization, Hall effect, magnetoresistance and heat capacity. The basic picture holds: both are metals with a low apparent carrier density and small electronic heat capacity, and neither shows superconductivity or magnetic order down to 2 K. Several statements built on that picture do not hold as written. The susceptibility shown is not positive over most of the range, so "paramagnetism" is not demonstrated. The CoGe resistivity upturn is assigned to electron-electron interaction, but its fitted √T slope is several hundred times what that theory gives. The refined RhGe atomic positions imply an impossible 1.74 Å Rh-Ge distance. No headline claim fails outright: each holds in a narrower form.

**In plain language.** The authors made small crystals of two metal compounds and measured how they conduct electricity, respond to magnets and store heat. The main description, two poorly magnetic metals with few mobile electrons, is supported. Some explanations and some printed numbers do not match the paper's own graphs.

## 2. What the paper establishes

- Faceted B20 crystals of both compounds were grown at 5 GPa (A-01), with lattice parameters matching earlier work (A-05) and plausible CoGe atomic positions (A-07).
- Both are metallic (B-01); RhGe has RRR about 27 (B-02) and near-linear ρ(T) at high temperature (B-12).
- Hall data give electron-dominated response with apparent densities near 4×10²⁰ cm⁻³ and consistent mobilities (D-05, D-06, D-09). The RhGe magnetoresistance is large and follows H^1.75 (D-02).
- No bulk superconductivity in the RhGe crystals (B-07, C-03) and no superconductivity or ferromagnetism down to 2 K (F-06). The 1 mT susceptibility test is sensitive enough to exclude shielding fractions of about 0.1 %.
- Small γ, of order a few tenths of mJ mol⁻¹ K⁻², far below MnGe and FeGe (E-05), consistent with calculated small Fermi pockets (F-01, F-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "Paramagnetism" is not shown by the plotted susceptibility (C-01, F-03)

In Fig. 2c the RhGe signal is about +0.015×10⁻³ emu mol⁻¹ Oe⁻¹ at low temperature with scatter of ±0.03, and about −0.03×10⁻³ at 300 K. In Fig. 2d CoGe is positive only below about 40 K and about −0.02×10⁻³ from 100 to 300 K. The polycrystalline CoGe study the paper cites concludes that its intrinsic susceptibility may be diamagnetic (DiTusa et al., C-003, preprint: the abstract says diamagnetic; the body calls the measured signal paramagnetic and possibly extrinsic). The supported statement is that neither compound orders and that the susceptibility is very small; if "paramagnetism" means only "no magnetic order", that much holds. A holder background may shift the values; none is described. The authors' earlier RhGe crystals gave a positive value about ten times the scale of these data (C-002, preprint), which leaves the RhGe sign open. Resolve with M(H) at several temperatures and a stated background subtraction.

#### I-2: The mechanisms offered for the CoGe upturn are not supported (B-09, B-10)

The inset of Fig. 2b gives a √T slope near 280 S cm⁻¹ K^-1/2 (±30 %). The three-dimensional interaction correction, evaluated with the paper's own n and μ (formula from C-006), is about 0.4-0.5 S cm⁻¹ K^-1/2. The factor of about 600 is far larger than any effect of effective mass or multiple pockets that the reviewer can identify; these estimates are single-band with a free-electron mass. Separately, Kondo scattering and weak localisation are dismissed because the total magnetoresistance is positive. Weak localisation is probably negligible anyway, by the same size estimate (k_F l near 110), but Kondo scattering is not excluded. A positive total can contain a negative part: the 9 T magnetoresistance (noisy data) is about 0.7 % at 2 K against 2.7 % at 20 K while the mobility changes by only 4 %. The Curie tail and the 25 % Co excess make magnetic scattering a live candidate. Resolve with magnetoresistance at several temperatures inside the upturn, a Kohler analysis and competing ρ(T) fits.

#### I-3: "Fermi-liquid scaling" rests on an intermediate-temperature exponent (B-05)

ρ0 + AT^n with n ≈ 2 fits 20-70 K in RhGe and 40-70 K in CoGe. In such a window electron-phonon scattering can pass through an apparent exponent of 2, CoGe turns upward below 25 K, and no low-temperature or window-dependence test is shown. The supported statement is the power law over those windows. Plot ρ against T² down to 2 K.

#### I-4: "High-quality" does not apply equally to CoGe (A-03)

CoGe has RRR about 2.8, an upturn, a Curie tail and an EDX ratio Co:Ge = 1.25(1):1, which the paper itself reads as excess Co and defects (p. 5). The RhGe data (RRR about 27) support good quality. State the CoGe off-stoichiometry wherever quality is claimed, and measure composition with standards.

## 4. Minor and cosmetic points

- RhGe atomic positions (A-06, Contradicted): u(Rh) = 0.1086 and u(Ge) = 0.9023 with a = 4.859 Å give a shortest Rh-Ge distance of 1.74 Å, which is not physical (2.47 Å for the reported 0.128 and 0.834). The cited RhGe study gives u(Rh) = 0.12809(11), u(Ge) = 0.83368(13) (C-001, preprint). This may be a typing error or a wrong refinement minimum; correct or re-refine and list bond lengths. It is rated Minor because the B20 identification rests on peak positions and the lattice parameter, and no conclusion uses u.
- Numbers that disagree with the figures: CoGe RRR 2 (figure: 2.8, B-03); ρ(300 K) 120 µΩ cm (137, B-04); RhGe μ at 50 K of 350 (about 550-600, D-10); MR 600 % (550 %, D-01).
- Table 1 gives CoGe n = 2.5×10²⁰ against 3.5×10²⁰ in the text (F-10), and cites a reference [52] that is not in the list (F-11).
- Impurity fraction: should be about 0.075 %, not 2.8 % (C-07).
- 3NR for two atoms is 49.9, not 57 J mol⁻¹ K⁻¹ (E-02).
- Θ_D uncertainty for RhGe should be about ±13 K (E-03); the CoGe C_p fit has systematic residuals (E-04); C_p alone cannot exclude a weak jump (E-01).
- Above 160 K, added holes would raise, not lower, the single-band n_a (D-08).
- The CoGe upturn "explained" by μ is circular (B-11).
- "Same Pauli paramagnetism" as Ref. [42], which concludes the intrinsic response may be diamagnetic (C-04); CoGe paramagnetism cited to two reviews, apparently a numbering error (F-07; records only).
- The composition explanation for absent superconductivity is untested, and the authors' earlier work concluded otherwise (B-08).
- Size "up to millimeter" against photographs of about 0.5 mm (A-02); phase purity limits (A-04); RhGe EDX 1.08 (A-09); Laue not indexed (A-11); R factor as proof of reliability (A-12); two 4a coordinates with sign errors (A-08); multiband inference (D-03); CoGe magnetoresistance called comparable to a polycrystal whose value is under 0.1 % (D-04); correlation strength from γ (E-06); surface-correlation platform (F-05).
- Labels: the text cites Fig. 2(b) for the 1 mT inset (it is in 2(c)) and Fig. 1(c) for the upturn (2(b)); Fig. 2 caption letters for χ are wrong; Fig. 1 caption swaps the atom colours relative to the legend; ρ_xx = neμ should be 1/ρ_xx = neμ; "APRES" for ARPES.

## 5. Concerns raised at intake

None: standard review; the run was automated.

## 6. References

Ref. [35] (C-001) and [37] (C-002) support the uses made of them; [35] also contradicts the printed RhGe coordinates (A-06). Ref. [42] (C-003) supports the heat-capacity and RRR comparisons; its CoGe magnetoresistance is much smaller than the paper's, and it concludes CoGe may be intrinsically diamagnetic. Ref. [44] (C-004) supports the CoSi comparison for its lower-mobility crystals. Ref. [47] (C-005) supports the band-structure description. Ref. [46] (C-007) was read as an abstract only. No RhSn values were found in [19] (C-008), and [52] does not exist in the list. Refs [38] and [39] were checked as records only.

## 7. Methods

Sound: growth conditions are stated; lattice parameters agree with earlier work; Hall-derived quantities are arithmetically consistent with the resistivity; superconductivity is tested by three probes. Gaps: composition without standards; RhGe refinement; unstated geometry, symmetrisation, holder background, fit windows, sample numbers and masses; no data statement.

## 8. What would settle the open questions

There are no Critical findings. For the Major ones, most decisive first:

1. M(H) at 2-300 K with measured holder background (I-1).
2. CoGe MR and ρ at 2-25 K in zero field and 9 T, with Kohler analysis and Kondo, ln T and √T fits (I-2).
3. ρ against T² below 20 K and exponent against fit window (I-3).
4. WDS composition and refinement with occupancies of the measured crystals (I-4).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: crystals of both compounds grown | established |
| A-03: crystals are high quality | established in part |
| B-01: metallic behaviour | established |
| B-05: Fermi-liquid scaling | established in part |
| C-01: paramagnetism in both | established in part |
| F-01: low-density semimetals, weak correlations | established |
| F-06: no superconductivity or ferromagnetism to 2 K | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystals grown | 1 | Supported | none | High |
| A-02 | Crystal size | 1 | Partially Supported | Minor | High |
| A-03 | Crystal quality | 1 | Partially Supported | Major | Medium |
| A-04 | Phase purity | 1 | Partially Supported | Minor | Medium |
| A-05 | Lattice parameters | 1 | Supported | none | High |
| A-06 | RhGe atomic positions | 1 | Contradicted | Minor | High |
| A-07 | CoGe atomic positions | 1 | Supported | none | Medium |
| A-08 | Printed Wyckoff coordinates | 1 | Contradicted | Minor | High |
| A-09 | RhGe composition | 1 | Partially Supported | Minor | Medium |
| A-10 | CoGe composition | 1 | Supported | none | Medium |
| A-11 | Laue quality | 1 | Partially Supported | Minor | Medium |
| A-12 | Refinement reliability | 1 | Unsupported | Minor | High |
| B-01 | Metallic behaviour | 1 | Supported | none | High |
| B-02 | RhGe RRR | 1 | Supported | none | High |
| B-03 | CoGe RRR | 1 | Contradicted | Minor | High |
| B-04 | CoGe room-temperature resistivity | 1 | Contradicted | Minor | High |
| B-05 | Fermi-liquid scaling | 2 | Partially Supported | Major | Medium |
| B-06 | Fitted exponents | 1 | Supported | none | Medium |
| B-07 | No superconductivity above 1.8 K | 2 | Supported | none | High |
| B-08 | Why no superconductivity | 2 | Unsupported | Minor | Medium |
| B-09 | WL and Kondo excluded | 2 | Unsupported | Major | Medium |
| B-10 | Electron-electron interaction | 2 | Contradicted | Major | Medium |
| B-11 | Origin of upturn in mobility | 1 | Unsupported | Minor | High |
| B-12 | RhGe high-temperature resistivity | 1 | Supported | none | High |
| C-01 | Paramagnetism | 1 | Partially Supported | Major | Medium |
| C-02 | RhGe weak temperature dependence | 1 | Supported | none | High |
| C-03 | No diamagnetic transition at 1 mT | 1 | Supported | none | High |
| C-04 | Agreement with CoGe polycrystal | 1 | Partially Supported | Minor | Medium |
| C-05 | CoGe upturn | 1 | Supported | none | Medium |
| C-06 | Curie constant | 1 | Supported | none | High |
| C-07 | Impurity fraction | 1 | Contradicted | Minor | High |
| D-01 | RhGe magnetoresistance size | 1 | Partially Supported | Minor | High |
| D-02 | MR power law | 1 | Supported | none | High |
| D-03 | Multiband inference | 1 | Partially Supported | Minor | Medium |
| D-04 | CoGe magnetoresistance | 1 | Partially Supported | Minor | Medium |
| D-05 | Electron-dominated Hall response | 1 | Supported | none | High |
| D-06 | Apparent carrier density | 1 | Supported | none | High |
| D-07 | Closeness to CoSi | 1 | Supported | none | Medium |
| D-08 | Thermally activated holes | 2 | Contradicted | Minor | High |
| D-09 | Mobilities at 2 K | 1 | Supported | none | High |
| D-10 | RhGe mobility at 50 K | 1 | Contradicted | Minor | High |
| D-11 | Mobility explains RhGe MR | 1 | Supported | none | Medium |
| E-01 | No specific-heat anomaly | 1 | Partially Supported | Minor | Medium |
| E-02 | Dulong-Petit value | 1 | Contradicted | Minor | High |
| E-03 | RhGe γ and Debye temperature | 1 | Partially Supported | Minor | High |
| E-04 | CoGe fit | 1 | Partially Supported | Minor | Medium |
| E-05 | γ against other B20 compounds | 1 | Supported | none | Medium |
| E-06 | Weak correlations from γ | 2 | Partially Supported | Minor | Medium |
| F-01 | Semimetal with weak correlations | 2 | Supported | none | Medium |
| F-02 | Calculated band structure | 1 | Supported | none | Medium |
| F-03 | Measurements confirm predictions | 1 | Partially Supported | Major | Medium |
| F-04 | Expected topology | 2 | Supported | none | Medium |
| F-05 | Platform for surface correlations | 2 | Unsupported | Minor | Medium |
| F-06 | No SC or FM to 2 K | 2 | Supported | none | High |
| F-07 | Prior CoGe paramagnetism citation | 1 | Unsupported | Minor | Medium |
| F-08 | Prior polycrystal report | 1 | Supported | none | High |
| F-09 | Preliminary crystal results | 1 | Supported | none | High |
| F-10 | Table 1: CoGe carrier density | 1 | Contradicted | Minor | High |
| F-11 | Table 1: RhSn row | 1 | Cannot Evaluate | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Tsvyashchenko et al., Superconductivity and magnetism in noncentrosymmetric RhGe, J. Alloys Compd. 686, 431 (2016) | full_text | confirmed |
| C-002 | Dong et al., High pressure growth of transition-metal monosilicide RhGe single crystals, Chin. Phys. B 34, 088101 (2025) | full_text | confirmed |
| C-003 | DiTusa et al., Magnetic, thermodynamic, and electrical transport properties of the noncentrosymmetric B20 germanides MnGe and CoGe, Phys. Rev. B 90, 144404 (2014) | full_text | confirmed |
| C-004 | Xu et al., Crystal growth and quantum oscillations in the topological chiral semimetal CoSi, Phys. Rev. B 100, 045104 (2019) | full_text | confirmed |
| C-005 | Magnitskaya et al., Electron and phonon properties of noncentrosymmetric RhGe from ab initio calculations, J. Magn. Magn. Mater. 470, 127 (2019) | full_text | confirmed |
| C-006 | Lakhani and Kumar, Observation of multichannel quantum coherent transport and electron-electron interaction in Bi2Te3 single crystal, arXiv:1901.06674 (2019) | full_text | confirmed |
| C-007 | Stishov et al., Self-doping effects in cobalt silicide CoSi: Electrical, magnetic, elastic, and thermodynamic properties, Phys. Rev. B 86, 064433 (2012) | abstract | confirmed |
| C-008 | Li et al., Chiral fermion reversal in chiral crystals, Nat. Commun. 10, 5505 (2019) | full_text | confirmed |
| C-009 | Mardanya et al., Unconventional superconducting pairing in a B20 multifold Weyl fermion semimetal, Phys. Rev. Mater. 8, L091801 (2024) | full_text | confirmed |
| C-010 | Lee and Ramakrishnan, Disordered electronic systems, Rev. Mod. Phys. 57, 287 (1985) | metadata | unverified |
| C-011 | Kondo, Resistance Minimum in Dilute Magnetic Alloys, Prog. Theor. Phys. 32, 37 (1964) | metadata | unverified |

## Appendix C: Limits of this review

- The journal version (Chin. Phys. Lett. 42, 110708) was not opened or compared; findings refer to arXiv v1.
- Refs [35], [37], [42], [44], [47], [19], [32] were read as arXiv preprints; findings resting on [35] (A-06), [37] and [42] (I-1) may differ from the published texts.
- [46] was read as an abstract; [38], [39] as records only; [41], [45] and [52] were not read.
- The interaction-correction formula was taken from an arXiv paper that quotes it (C-006), not from the original review, which was not opened.
- Values read from plots carry the reading uncertainties given; raw data are not available.
- No refinement files, EDX spectra or data were supplied.
