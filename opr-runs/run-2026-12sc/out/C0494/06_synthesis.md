# Review of "Interfacial Strain and Structural Defects Govern the Performance of Tantalum Superconducting Waveguide Resonators"

| | |
|---|---|
| Paper | arXiv:2607.02238v1 |
| Notices on the paper | none found on the arXiv abstract page (checked 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares sputtered Ta resonators on Si grown at 20 °C, at 600 °C, and at room temperature on Nb, TiN and TaN seeds, and attributes the differences to interfacial strain and structural defects. The measured performance differences stand: internal quality factors near 1.5 million, a film on TaN about ten times worse than on Nb or TiN, and a repeat batch that agrees. The explanation is much weaker than the title and abstract say. The reported link between microstrain and quality factor rests on Williamson-Hall fits of which the only one shown has a negative intercept, so it yields a negative crystallite size where a positive one is printed, and its slope uncertainty is about half what the plotted points give. Strain and defects are never varied independently of seed chemistry and recipe.

**In plain language.** The authors made superconducting circuits from tantalum on different underlayers and measured how much energy they lose. One underlayer, tantalum nitride, is clearly much worse. The paper says strain at the buried surface is the reason, but the strain numbers are not reliable and other reasons have not been ruled out.

## 2. What the paper establishes

- HR-TEM resolves interfacial disorder under TaN and not under Nb (H-04), and the choice of seed, an interface-engineering step, strongly changes loss (H-06).
- Seeds of 10 nm or more of Nb, TiN and TaN give films showing only alpha-Ta reflections, and room-temperature growth on bare Si gives a beta-rich film (A-02, B-01). A 3 nm Nb or TaN seed does not, in this process (E-01).
- Transport is consistent across the three seeded films (C-01, C-04, C-05, D-06), and roughness is measured (A-03).
- Single-photon Qi means of about 1.5e6 (D-01), a large and reproduced penalty for the TaN stack (D-02, D-05), and a flat, low Qi for the beta-rich film (D-03).
- No strong dependence of Qi on seed thickness between 10 and 20 nm (E-03, E-04).
- The Ta(110) spacing of 10 nm films is largest on TaN, then TiN, then Nb (F-03); fits to the plotted peaks in this review give the same order.
- In the lamellae imaged, a disturbed band lies in the Si under TaN and not under Nb (G-01); EELS shows no coarse intermixing (G-03).

Replication on a second batch and the use of confidence intervals over many resonators are sound practice.

## 3. Main problems

### 3.1 Critical

#### I-1: The microstrain-Qi correlation is not supported by the fits (H-03, F-01, F-02)

The Williamson-Hall intercept is K_L λ / D and must be positive. The line drawn in Fig. S6(c) for Ta on TaN crosses x = 0 at about -0.0022. Using the paper's K_L = 0.9 and λ = 0.154 nm, D = 0.1386 nm / (-0.0022) = -63 nm: about the magnitude of the printed 64.2 nm with the opposite sign. Least squares on the four digitised points gives slope 0.0198 ± 0.0084 and intercept -0.0021 ± 0.0087 (1 s.e., 2 degrees of freedom), against a quoted slope uncertainty of 0.0042; the 95 % interval on the slope includes zero. The (110) widths read from Fig. 6(b) are within 0.04° of one another, so the ranking depends on the weaker high-angle peaks. The Nb and TiN fits are not shown, the films are 10 nm proxies and not the resonator films, and there are three points in the correlation.

![Williamson-Hall points for Ta on TaN with the fitted line extended to zero](figures/wh_tan_intercept.png)

*The line reaches x = 0 below zero. Redrawn from points digitised from Fig. S6(c) of Singer et al., arXiv:2607.02238v1 (CC BY 4.0); the line is this review's least-squares fit, extended.*

The paper says four peaks give large errors but a fair relative comparison (Sec. IV.C), and that the (110) peak shift has the same order (Fig. 6b). The first does not address the negative intercept. The shift is real (F-03), but it measures uniform lattice expansion, not microstrain, and so does not rescue this correlation.

This does not show that the films have equal strain. It shows that the analysis does not determine it. **To resolve:** publish all three fits with per-peak errors, and measure strain by a method that does not need this extrapolation, on the resonator films.

### 3.2 Major

#### I-2: Strain and defects are not shown to govern performance (H-01, H-02, H-05)

The evidence is an association across seed stacks that differ in material, chemistry, recipe and film structure at once. No experiment changes strain or defect density with the rest fixed. The statement that an Nb seed "guarantees" minimum distortion goes beyond one process; an Nb-buffered interface prepared with Ar cleaning showed amorphous layers elsewhere [C-002]. What stands is narrower: loss depends strongly on the seed stack, the worst stack shows a disturbed interface, and in this process the Nb stack does not. **To resolve:** a TaN pressure and N2 series with stress, TEM and Qi measured on the same wafers.

#### I-3: The location and origin of the TaN loss are not isolated (E-05, F-05)

The thickness series makes loss inside the seed volume unlikely (E-04). Placing the loss at buried interfaces then follows by elimination, with no participation study or edge inspection, so trench surfaces, sidewalls and exposed seed edges remain (E-05). The two nitrides were not deposited alike (SI Sec. 5, though Sec. IV.A states one nitrogen flow for both). The authors' earlier study of overlapping films attributes the TaN result to a recipe not optimized for stoichiometry [C-001]; the present paper does not test or discuss that. **To resolve:** CPW width series with TLS fits, composition of the TaN seed, and cross-sections of the etched edges.

## 4. Minor and cosmetic points

- A-01: "above 500 °C" rests on 600 °C alone, which keeps some beta; 500 °C is visibly mixed.
- C-02: Tc of 4.0-4.2 K is a little below the usual bulk value; the cited reference could not be read.
- C-03 (cosmetic): the 20 °C transition spans about 2.5-1.65 K in Fig. 3(b), not 2-1.8 K.
- E-04: a TaN film that improves with thickness (noted on p.6) could mask a thickness-proportional loss.
- F-02: the plotted fit's negative intercept gives a crystallite size of about -63 nm, against +64.2 nm printed (Contradicted; no conclusion uses it).
- F-06: cubic lattice constants of fcc nitrides and bcc Ta are compared without an orientation relation; under a 45° cube relation TaN would be closer to Ta than TiN is.
- H-04: TEM supports the TaN/Nb contrast with one lamella each, qualitatively; TiN was not imaged.
- D-04: Nb's lead over 600 °C growth lies within the confidence bands.
- E-02: the Fig. 5(d) markers order 20 > 10 > 15 nm and do not match the printed values.
- E-06: equal Ta-oxide loss is assumed, not shown, for sidewalls.
- F-04: the peak shift could include nitrogen uptake as well as stress.
- F-07: the source for TaN intermixing could not be read; the paper's own EELS shows none.
- F-08: the TiN-buffer source used laser deposition.
- G-02: the Si disturbance cannot be assigned to stress rather than implantation.
- H-07: earlier structure-loss studies exist [C-003, C-001].
- H-08: ref. [12] concerns strain on a qubit junction barrier [C-006].
- H-09: the 15 million figure is a transmon quality factor [C-005].
- GI-XRD at 0.5° is near the critical angle of Ta; it probes only about 4-13 nm of the 200 nm films (reviewer estimate, Methods Topic 2).
- Inconsistencies to fix: TiN recipe, TaN Tc (4.7 against 4.86 K), crystallite-size range, Fig. S6(a) caption, a missing 100 °C spectrum, Table S1 β-Ta c, TaN reference lines in Fig. S5(a).

## 5. Concerns raised at intake

None (standard review; the run was automated).

## 6. References

Support their use: [56], [52], [33]. In part: [30] (its TiN-seeded Qi is 5.0e5, not 0.91e6), [31] (amorphous Si there came from Ar cleaning), [29] (qubit, not resonator, Q), [55] (laser deposition). Does not support: [12]. Could not be read well enough: [53] (abstract only), [54] and [39] (record only).

## 7. Methods

Resonator statistics and replication are sound, but no TLS decomposition is made; from Fig. 4 both the power-dependent and the high-power parts of the TaN loss are roughly 10-20 times those of Nb. The strain analysis has the problem in I-1. GI-XRD is surface-weighted. Seed recipes are stated inconsistently and compound composition is not measured. TEM is qualitative and incomplete across stacks. Data are available on request only.

## 8. What would settle the open questions

1. **(smallest set for I-1)** All three Williamson-Hall fits with errors, and an independent strain measurement on the resonator films.
2. A TaN recipe series (pressure, N2 fraction) with Qi, composition, stress and TEM.
3. CPW width/gap series on TaN and Nb stacks with TLS fits.
4. Cross-sections of etched resonator edges for each seed.
5. Geometric phase analysis including TiN and 600 °C films.
6. Several chips per stack with per-resonator values.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: Qi up to 1.5 million at 100 mK, single photon | established |
| D-02: seeds give markedly different RF performance | established |
| H-01: strain and defects govern performance | established in part |
| H-02: difference attributed to interfacial strain and defects | established in part |
| H-03: microstrain correlates with quality factor | not established |
| H-04: HR-TEM resolves disorder supporting this | established |
| H-06: interface engineering is critical | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Alpha-Ta on seeds and on heated Si | 1 | Partially Supported | Minor | High |
| A-02 | Seeded films show only alpha peaks | 1 | Supported |  | High |
| A-03 | RMS roughness | 1 | Supported |  | Medium |
| B-01 | Phase-20 °C film | 1 | Supported |  | High |
| C-01 | Resistivities | 1 | Supported |  | Medium |
| C-02 | Critical temperatures | 1 | Partially Supported | Minor | Medium |
| C-03 | Width of the 20 °C transition | 1 | Contradicted | Cosmetic | High |
| C-04 | RRR values | 1 | Supported |  | Medium |
| C-05 | Defect scattering in beta film | 1 | Supported |  | High |
| D-01 | Qi up to 1.5 million | 2 | Supported |  | High |
| D-02 | Seed-dependent RF performance | 2 | Supported |  | High |
| D-03 | 20 °C film power independent | 1 | Supported |  | High |
| D-04 | Single-photon ranking | 1 | Partially Supported | Minor | High |
| D-05 | Second batch | 1 | Supported |  | High |
| D-06 | Same DC properties on three seeds | 1 | Supported |  | Medium |
| E-01 | 3 nm seeds do not nucleate alpha | 1 | Supported |  | Medium |
| E-02 | TaN thickness series values | 1 | Partially Supported | Minor | Medium |
| E-03 | Nb thickness series | 1 | Supported |  | High |
| E-04 | Seed bulk not limiting | 2 | Partially Supported | Minor | Medium |
| E-05 | Loss located at buried interfaces | 2 | Partially Supported | Major | Medium |
| E-06 | Surface oxide loss the same | 1 | Partially Supported | Minor | Medium |
| F-01 | Microstrain values | 2 | Unsupported | Major | High |
| F-02 | Crystallite sizes | 2 | Contradicted | Minor | High |
| F-03 | Macroscopic peak shift | 1 | Supported |  | High |
| F-04 | Shift read as tensile strain | 1 | Partially Supported | Minor | Medium |
| F-05 | TiN versus TaN difference | 2 | Partially Supported | Major | Medium |
| F-06 | Lattice mismatch argument | 2 | Unsupported | Minor | Medium |
| F-07 | TaN intermixes | 2 | Cannot Evaluate | Minor | Low |
| F-08 | TiN epitaxy, TaN needs buffer | 1 | Partially Supported | Minor | Medium |
| G-01 | HRTEM: disturbed Si under TaN | 2 | Supported |  | Medium |
| G-02 | Si strain reflects stack stress | 2 | Unsupported | Minor | Medium |
| G-03 | EELS: no intermixing | 1 | Supported |  | Medium |
| H-01 | Title: strain and defects govern | 3 | Partially Supported | Major | Medium |
| H-02 | Attribution to strain and defects | 2 | Partially Supported | Major | Medium |
| H-03 | Williamson-Hall correlation | 2 | Unsupported | Critical | High |
| H-04 | HR-TEM supports the interpretation | 2 | Supported |  | Medium |
| H-05 | Nb seed guarantees minimum strain | 3 | Partially Supported | Major | Medium |
| H-06 | Critical role of interface engineering | 2 | Supported |  | Medium |
| H-07 | Novelty | 2 | Partially Supported | Minor | Medium |
| H-08 | Citation of strain-TLS precedent | 1 | Unsupported | Minor | Medium |
| H-09 | 15 million benchmark | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Singer, B. Schoof, H. Gupta, D. Zahn, J. Weber, M. Tornow, Tantalum thin films sputtered on silicon and on different seed layers: material characterization and coplanar waveguide resonator performance, IEEE QCE (2024) | full_text | confirmed |
| C-002 | Y. Urade et al., Microwave characterization of tantalum superconducting resonators on silicon substrate with niobium buffer layer, APL Materials 12, 021132 (2024) | full_text | confirmed |
| C-003 | L. D. Alegria et al., Two-level systems in nucleated and non-nucleated epitaxial alpha-tantalum films, Appl. Phys. Lett. 123, 062601 (2023) | full_text | confirmed |
| C-004 | J. Wenner et al., Surface loss simulations of superconducting coplanar waveguide resonators, Appl. Phys. Lett. 99, 113513 (2011) | full_text | confirmed |
| C-005 | M. P. Bland et al., Millisecond lifetimes and coherence times in 2D transmon qubits, Nature 647, 343 (2025) | full_text | confirmed |
| C-006 | G. J. Grabovskij et al., Strain tuning of individual atomic tunneling systems detected by a superconducting qubit, Science 338, 232 (2012) | abstract | confirmed |
| C-007 | S. Ohya et al., Room temperature deposition of sputtered TiN films for superconducting coplanar waveguide resonators, Supercond. Sci. Technol. 27, 015009 (2014) | full_text | confirmed |
| C-008 | A. Zaman, E. Meletis, Microstructure and mechanical properties of TaN thin films prepared by reactive magnetron sputtering, Coatings 7, 209 (2017) | abstract | confirmed |
| C-009 | H. Wang et al., Epitaxial growth of TaN thin films on Si(100) and Si(111) using a TiN buffer layer, Appl. Phys. Lett. 80, 2323 (2002) | abstract | confirmed |
| C-010 | L. Zhang et al., Microstructure, residual stress, and fracture of sputtered TiN films, Surf. Coat. Technol. 224, 120 (2013) | metadata | unverified |
| C-011 | R. Idczak, W. Nowak, M. Babij, V. H. Tran, Type-II superconductivity in cold-rolled tantalum, Phys. Lett. A 384, 126750 (2020) | metadata | unverified |
| C-012 | A. Khorsand Zak, W. H. Abd. Majid, M. E. Abrishami, R. Yousefi, X-ray analysis of ZnO nanoparticles by Williamson-Hall and size-strain plot methods, Solid State Sci. 13, 251 (2011) | none | unverified |
| C-013 | M. Birkholz, Thin Film Analysis by X-Ray Scattering, Wiley-VCH (2006) | none | unverified |

## Appendix C: Limits of this review

- Publisher sites were not reachable. [53], [55], [12] were read as abstracts; [54], [39] and the two checklist benchmarks were not read. Preprint versions were read for [29]-[31], [33], [52], [56]; only searched passages of them.
- Most references were not checked at all: the paper prints no identifiers.
- Numbers from figures were digitised from embedded or rendered images; they carry reading uncertainty. The strain fit could be redone only for Ta on TaN.
- The X-ray depth estimate uses recalled optical constants.
- No raw data, TEM originals or line profiles were available.
