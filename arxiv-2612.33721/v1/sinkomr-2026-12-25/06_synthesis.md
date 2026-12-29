# Review of "Superconductivity above 90 K in pressurized infinite-layer LaNiO2 single crystals"

| | |
|---|---|
| Paper | arXiv:2612.33721v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium (phases 0-6 and, separately, 7) |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Phase 7 verification was done by a separate agent.

## 1. Summary

The paper reports pressure-induced superconductivity in single crystals prepared as infinite-layer LaNiO2: resistance onsets up to 96 K and zero resistance at 28 K at 56.9 GPa. The resistance drops, their field suppression and their appearance in a second crystal are shown. What is not shown is which phase superconducts, and how much of it: there is no magnetic screening measurement, the 90 K figure depends on the onset criterion, and two parts of the characterization do not support the sample description (Raman bands that the stated structure does not allow, and a ferromagnetic signal far larger than a trace impurity). A statement that the lattice compresses nearly isotropically is contradicted by the paper's own numbers.

**In plain language.** Under very high pressure, the electrical resistance of these nickel oxide crystals starts to fall at about 96 K and vanishes completely at 28 K. That points to superconductivity, but the tests do not yet show that the intended compound, or much of each crystal, is responsible. Some descriptions of the material's purity and of how it squeezes under pressure need correction.

## 2. What the paper establishes

- Resistance drops under pressure, with zero resistance at low current from 39.4 GPa (C-02), suppressed by magnetic field (C-05) and seen in a second crystal (C-06). Helium as pressure medium is a good choice for hydrostatic conditions.
- The onset, as the paper defines it, rises to 96 K at 56.9 GPa without saturating (C-04, C-08), at about 2 K/GPa (E-01).
- The infinite-layer majority phase and its lattice constants (A-02), the domain structure (A-06), and the P4/mmm symmetry to 45.5 GPa at room temperature (D-01).
- Metallic behaviour above about 50 K with a weak upturn (B-01).
- The onset is comparable with the Ruddlesden-Popper record (E-03), and no earlier bulk infinite-layer report was found (E-04, E-08).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The superconducting phase and the meaning of 90 K (C-01, E-05)

The 96 K value is where R(T) departs from a straight line. The 90 % of normal resistance line drawn in Extended Data Fig. 4a meets the curves near 80 K, and zero resistance is at 28 K. R(T) has several steps (Fig. 3b), no diamagnetic measurement is shown, structure is known only to 45.5 GPa at room temperature, and at 3-5 mA the zero-field resistance stays finite. A minority or filamentary phase is not excluded. A magnetic measurement under pressure with a volume fraction, and composition of the measured crystals, would resolve it.

#### I-2: Homogeneity and phase purity rest partly on unassigned Raman bands (A-03, A-04)

Fig. 1e shows a strong band near 630 cm-1 and, distinctly in the crystal only, a weaker one near 525 cm-1. P4/mmm LaNiO2 has no first-order Raman-active modes; ref. 8, which the paper cites, says so and sees no phonon features in reduced crystals [C-001], in line with [C-002] and [C-003]. Agreement with the authors' own powder shows similarity, not purity. EDS shows a uniform cation ratio on one crystal and says nothing about oxygen. The bands need to be assigned.

#### I-3: The magnetic data contain much more than a trace of Ni (B-03, B-04)

Magnetization saturates near 0.135 µB per formula unit at 300 K (Fig. 2c). If this is Ni metal (about 0.6 µB per atom, a standard value not checked against a source here), at least a fifth of the Ni, roughly 6 wt% of the sample, is metallic. Ref. 46 estimated under 2 wt% [C-004]; ref. 45 saw none [C-005]. The spin-glass signatures are read without subtracting this background, and the low-temperature resistance upturn is weak rather than clearly insulating.

#### I-4: One drop measured at the lowest pressure is not a threshold (C-03)

20.8 GPa is the first pressure shown; no curve between ambient and 20.8 GPa establishes where the drop begins.

## 4. Minor and cosmetic points

- The compression is not nearly isotropic (D-02): from Fig. 4e,f, a falls 3.6 % and c 5.6 % between 9.5 and 45.5 GPa (5.3 % and 8.0 % against ambient). The proposed reason for the high rate of Tc increase therefore loses its premise (E-02); it is offered only as a possibility (p. 6), and no abstract or conclusion statement rests on it.
- Narrower Raman bands do not demonstrate better crystallinity (A-05); crystal-versus-pellet transport may reflect grain boundaries (B-02).
- The membrane-compression citation could not be checked: the preprint of ref. 24 has no lattice data and the published full text was not reached (D-03).
- V0 = 52.07 Å3 is 1.4 % below the measured 52.79 Å3 and no fit uncertainties are given (D-04).
- The bulk-modulus comparison holds against one La4Ni3O10 study (152 GPa), not another (188 GPa); La4Ni3O8 was not checked (D-05).
- Fig. 5 places the Hg-1223 maximum near 15 GPa instead of about 31 GPa, and its top Nd membrane point reads about 67 K at 91 GPa against 74.2 K in the text (E-07).
- The Fig. 5 caption swaps the Crystal #5 and #6 onset symbols relative to the figure legend.
- A crystal #6 point (legend's symbol) near 31 GPa in Fig. 5 has no curve; Fig. 3 gives 52.2 and 52.3 GPa for the same run.
- The second lattice constant of the single-crystal refinement is written b where c is meant; the flux ratio in Methods names a compound not among the reagents.
- The supplementary-information sentence ends in a placeholder; "Temperture" is misspelled on the figure axes.
- The pressure gauge for transport is not stated.

## 6. References

Refs. 1, 2, 6-9, 23, 25, 32 (in part), 46 support the uses checked. Ref. 45 does not support the statement about Ni impurities. Ref. 24 supports the Tc values and rate; the compression statement was not found in the version read. Ref. 8 itself argues against the Raman reading. Ref. 49 and the full data of ref. 50 were not reached. Relevant uncited work: a statement on the absent Raman modes [C-002], a prediction of pressure-induced superconductivity in an undoped infinite-layer nickelate [C-018], and superconductivity in undoped NdNiO2 films [C-019].

## 7. Methods

Sound: helium medium, a second crystal, field dependence at several pressures, powder diffraction under pressure with Le Bail fits. Gaps: no magnetic screening; onset criterion and uncertainties; pressure gauge; Raman assignment; impurity quantification; uncertainties on the equation of state; data only on request.

## 8. What would settle the open questions

The first three would address the Major findings on phase and purity.

1. Diamagnetic measurement under pressure, with a volume fraction.
2. Phase and oxygen/hydrogen analysis of crystals from the transport batches, and assignment of the Raman bands.
3. Quantified Ni content and impurity-corrected magnetization.
4. R(T) below 20.8 GPa.
5. Structure at low temperature and at 57 GPa; axial compressibilities with uncertainties.
6. Tc by several criteria with uncertainties; deposited raw data; corrected Fig. 5.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: onset above 90 K, zero at 28 K in infinite-layer LaNiO2 | established in part |
| C-03: emerges at 20.8 GPa | established in part |
| C-04: onset rises to 96 K | established |
| C-08: no saturation | established |
| E-03: comparable to RP record (onset) | established |
| E-04: first above 77 K onset in bulk infinite-layer | established |
| A-03: near-surface homogeneity | established in part |
| B-03: insulating spin-glass ground state | established in part |
| E-05: platform for high-Tc study | established in part |
| E-06: potential for higher Tc | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ambient-pressure flux growth | 2 | Supported |  | Medium |
| A-02 | Infinite-layer phase and lattice constants | 1 | Supported |  | High |
| A-03 | Near-surface compositional homogeneity | 1 | Partially Supported | Major | Medium |
| A-04 | Raman spectra match pure-phase LaNiO2 | 1 | Contradicted | Major | Medium |
| A-05 | Sharper Raman peaks mean better crystallinity | 1 | Unsupported | Minor | Medium |
| A-06 | Three domains | 1 | Supported |  | High |
| B-01 | Metallic above 50 K with an upturn | 1 | Supported |  | High |
| B-02 | Crystals better than powders | 1 | Partially Supported | Minor | Medium |
| B-03 | Insulating spin-glass ground state | 2 | Partially Supported | Major | Medium |
| B-04 | Ni impurities only in trace amounts | 1 | Contradicted | Major | Medium |
| C-01 | Onset above 90 K, zero at 28 K, in infinite-layer LaNiO2 | 3 | Partially Supported | Major | Medium |
| C-02 | Resistance drops and zero resistance | 2 | Supported |  | High |
| C-03 | Superconductivity emerges at 20.8 GPa | 2 | Partially Supported | Major | High |
| C-04 | Onset rises to 96 K at 56.9 GPa | 3 | Supported |  | Medium |
| C-05 | Field suppresses the transition | 1 | Supported |  | High |
| C-06 | Reproduction in a second crystal | 2 | Supported |  | High |
| C-07 | Low-temperature upturn suppressed | 1 | Supported |  | High |
| C-08 | No saturation | 2 | Supported |  | Medium |
| D-01 | P4/mmm kept to 45.5 GPa | 1 | Supported |  | High |
| D-02 | Nearly isotropic compression | 1 | Contradicted | Minor | High |
| D-03 | Contrast with membranes | 2 | Cannot Evaluate | Minor | Medium |
| D-04 | V0 shows the fit is reliable | 1 | Partially Supported | Minor | Medium |
| D-05 | Bulk modulus much larger than trilayers | 1 | Partially Supported | Minor | Medium |
| E-01 | Rate of about 2 K/GPa | 2 | Supported |  | High |
| E-02 | Isotropic compression explains the rate | 2 | Unsupported | Minor | High |
| E-03 | Comparable to the RP record | 2 | Supported |  | High |
| E-04 | First above 77 K in bulk infinite-layer samples | 3 | Supported |  | Low |
| E-05 | A platform for high-Tc study | 2 | Partially Supported | Major | Medium |
| E-06 | Potential for higher Tc | 1 | Supported |  | Medium |
| E-07 | Comparison data in Fig. 5 | 1 | Contradicted | Minor | Medium |
| E-08 | No earlier bulk superconductivity | 2 | Supported |  | Medium |
| E-09 | Infinite-layer family background | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Puphal et al., Topotactic transformation of single crystals..., Sci. Adv. 7, eabl8091 (2021) | full_text | confirmed |
| C-002 | Hayashida et al., Lattice dynamics of the infinite-layer nickelate LaNiO2, arXiv:2509.03750 (2025) | full_text | confirmed |
| C-003 | Burns et al., Phonons in CaCuO2, Phys. Rev. B 40, 6717 (1989) | abstract | confirmed |
| C-004 | Puphal et al., Synthesis and physical properties of LaNiO2 crystals, Phys. Rev. Mater. 7, 014804 (2023) | full_text | corrected |
| C-005 | Lin et al., Universal spin-glass behaviour in bulk LaNiO2, PrNiO2 and NdNiO2, New J. Phys. 24, 013022 (2022) | full_text | confirmed |
| C-006 | Lee et al., High-temperature superconductivity in Nd0.85Sr0.15NiO2 membranes under pressure, arXiv:2604.09525 (2026) | full_text | confirmed |
| C-007 | Lee et al., same title, Nature (2026) | abstract | confirmed |
| C-008 | Li et al., Bulk superconductivity up to 96 K in pressurized nickelate single crystals, Nature 649, 871 (2026) | abstract | confirmed |
| C-009 | Cai et al., Enhanced and robust superconductivity in La0.8Sr0.2NiO2 membranes..., arXiv:2608.02042 (2026) | full_text | confirmed |
| C-010 | Gao et al., Superconductivity up to 164 K in HgBa2Cam-1CumO2m+2+δ..., Phys. Rev. B 50, 4260 (1994) | abstract | confirmed |
| C-011 | Li et al., Absence of superconductivity in bulk Nd1-xSrxNiO2, Commun. Mater. 1, 16 (2020) | abstract | confirmed |
| C-012 | Li, J. et al., Structural transition, electric transport, and electronic structures in the compressed trilayer nickelate La4Ni3O10, arXiv:2311.16763 | full_text | confirmed |
| C-013 | Zhu et al., Superconductivity in pressurized trilayer La4Ni3O10-δ single crystals, arXiv:2311.07353 | full_text | confirmed |
| C-014 | Li et al., Superconductivity in an infinite-layer nickelate, Nature 572, 624 (2019) | abstract | confirmed |
| C-015 | Chow, Luo and Ariando, Bulk superconductivity near 40 K in hole-doped SmNiO2..., Nature 642, 58 (2025) | abstract | confirmed |
| C-016 | Wang et al., Pressure-induced monotonic enhancement of Tc..., Nat. Commun. 13, 4367 (2022) | abstract | confirmed |
| C-017 | Wang, B.-X. et al., Synthesis and characterization of bulk Nd1-xSrxNiO2 and Nd1-xSrxNiO3, Phys. Rev. Mater. 4, 084409 (2020) | abstract | confirmed |
| C-018 | Di Cataldo et al., Unconventional superconductivity without doping: infinite-layer nickelates under pressure, arXiv:2311.06195 (2023) | abstract | confirmed |
| C-019 | Parzyck et al., Superconductivity in the parent infinite-layer nickelate NdNiO2, arXiv:2410.02007 (2024) | abstract | confirmed |
| C-020 | Eremets et al., High-temperature superconductivity in hydrides: experimental evidence and details, arXiv:2201.05137 (2022) | abstract | corrected |
| C-021 | Cheng et al., Pressure effect on the structural transition... T'-La4Ni3O8, Phys. Rev. Lett. 108, 236403 (2012) | abstract | unverified |

## Appendix C: Limits of this review

- Published full texts of refs. 9, 24, 50 were not reached; ref. 49's bulk modulus was not found. For several preprint and arXiv versions only the relevant passages were read.
- Values read from figures carry the reading uncertainty given in the extraction; no raw data were available.
- No supplementary material was supplied; the paper's link to it is a placeholder.
- The Ni estimate uses a standard moment of metallic Ni that was not checked against a source.
- The priority search was limited to arXiv and general web search.
- Checklist benchmarks cited on the core cards were not reopened in this run.
