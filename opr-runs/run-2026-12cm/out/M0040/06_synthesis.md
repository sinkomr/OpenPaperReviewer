# Review of "Degradation mechanisms of annealed GaAsPBi films grown by molecular beam epitaxy"

| | |
|---|---|
| Paper | arXiv:2612.38212v1 (accepted manuscript of Surfaces and Interfaces 40, 103031) |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper anneals one MBE-grown GaAsPBi film on GaAs two ways: in forming gas with photoluminescence (PL) after each step, and in ultra-high vacuum while imaging the surface. The central observations hold: annealing raises PL strongly, and in vacuum new line defects appear near 520 °C, native oxide opens near 580 °C, and the film breaks up with gallium droplets near 670 °C. Several conclusions drawn from them need narrowing. The most important points are that the PL data put the best forming-gas anneal at 550 °C, well below the 600 °C ceiling the conclusion gives, and that the 670 °C event is not "congruent" sublimation, since it leaves gallium behind.

**In plain language.** The authors heated a thin experimental semiconductor film to see when it improves and when it falls apart. The pictures of it falling apart are informative. The recommended temperature ceiling is higher than their own light-emission data favour, and some statements about why things happen, or how general they are, were not tested.

## 2. What the paper establishes

- Annealing in forming gas raises the integrated low-temperature PL about 30 times at 550 °C at 300 mW (B-01, B-02), with the same area re-probed and the same trend at 10 mW.
- The surface is essentially unchanged optically up to 600 °C (one small local feature in Fig. 1c); clear blisters appear at 650 °C and grow at 700 °C (B-03).
- In vacuum, the surface is reported unchanged to about 500-510 °C, then new <110> lines consistent with misfit dislocations appear (D-01, D-02, F-02). Watching one region while heating is done well.
- Oxide opens near 580 °C, and XPEEM maps that are mutual negatives show which areas are still oxidised (E-01, E-03, E-04).
- Blisters, oxide openings and voids often follow <110> lines (E-02); decomposition near 670 °C produces gallium droplets (F-04).
- Temperatures are as read on the authors' instruments; no calibration is described.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The forming-gas temperature ceiling is not where the PL is best (B-05)

Read from Fig. 2b, integrated PL at 300 mW is about 34 after 550 °C, 5 after 600 °C and 15 after 650 and 700 °C (10 mW: 7.5, 1.5, 3.8, 4.7). The text reports the 550 °C maximum (p. 10), but the conclusion gives "provided that the annealing temperature TA does not exceed 600°C" without it. At 600 °C the PL is still above as-grown but only about one seventh of the maximum, and surface flatness after annealing is judged only by optical microscopy. Single anneals of fresh pieces near 525-625 °C, with PL and AFM, would fix the limit.

#### I-2: The 670 °C decomposition is called congruent sublimation (F-01)

Fig. 6 shows gallium droplets forming during the hold at about 670 °C, and the text says the group-V species leave readily. That is loss of group V faster than gallium, which the cited droplet work calls noncongruent evaporation [C-001, abstract]. The paper's use of TC as an upper limit (p. 21) makes ~670 °C at most a bound on that limit, not an observation of congruent sublimation. The established statement is that the film decomposes with Ga accumulation near 670 °C in vacuum; the abstract should say so.

#### I-3: No chemical change at the buried interface is measured (G-01)

XPS and XPEEM probe the top few nanometres of a 200 nm film. Interface dislocations are inferred from surface lines, and interface intermixing is offered as a "likely" explanation of PL (p. 11) without a composition measurement. "the GaAsPBi surface and the underlying GaAsPBi/GaAs interface undergo structural and chemical changes" holds as: surface structure and chemistry change, and dislocations inferred to be interfacial are generated. SIMS or cross-section microscopy would test the rest.

#### I-4: Generality beyond this film is not shown (G-02)

One growth run of one composition is studied, a mismatched film. The paper notes that lattice-matched GaAsPBi can be grown; such a film has no misfit to drive the first step of the sequence. The sequence plausibly applies to similar mismatched, air-exposed films. A lattice-matched film is the direct test.

## 4. Minor and cosmetic points

- A-01, A-02: composition and lattice constant do not quite agree. With recalled constants (not checked in this run) the stated composition would give an out-of-plane spacing of about 5.55 Å if fully strained, against the measured 5.5050 Å. A symmetric scan of a strained film gives the out-of-plane spacing, so the 2.6% is not the relaxed-lattice mismatch. Reciprocal-space maps and a bulk composition measurement would resolve it.
- B-04: PL collapses at 600 °C, where only one small surface feature is visible, and partly recovers at 650 °C when blisters are clear; the two onsets agree only coarsely.
- B-06: the "slight improvement" up to 700 °C is over the 600 °C minimum; PL stays below the 550 °C value.
- G-04: partial oxide openings along dislocations can be frozen in (Fig. 4f); control of position or size, and use for patterning, are not shown.
- E-06, E-07: Bi 4f7/2 at 159 eV matches Bi2O3 (158.97 eV) rather than metal (156.93 eV) [C-002]; metallic Bi on GaAsBi is fitted at 157.7 eV [C-003]. Bi oxide is detectable, and the initial surface Bi is probably oxidised.
- D-04: the drawing's own numbers give 200/tan 54.7° ≈ 142 nm, not ~120 nm.
- A-04, A-05, B-07, B-08, B-09, B-10: mechanisms (strain-driven Bi inhomogeneity, peak assignment, hydrogen passivation, disintegration, intermixing, composition from a ~0.02 eV shift) are proposed rather than tested.
- D-03, D-05, D-06: dissociation of band h1, the in situ/ex situ difference and the "rapid increase" in density are not quantified or compared by the same method.
- E-05, E-08: the oxide map is of shifted Ga 3d, so phosphorus oxide is not spatially identified; the O-transfer argument uses diatomic bond energies and omits Ga.
- F-06: no elemental analysis of the covered-area voids; the text says both that the film there sublimated and that it remains as GaAsP.
- F-07: droplet motion along [110] is not separated from crystal anisotropy.
- G-05: real-time in situ TEM of misfit dislocations was reported by 1994 [C-006].
- F-03, F-05, E-09, A-04: Cannot Evaluate for want of a readable source or a full literature search.
- Cosmetic: Fig. 1b says 0 °C and the text 30 °C; the grey-shaded region in the Fig. 2b caption is not visible; the 10 mW series is normalised at 400 °C although 450 °C is lower; ex situ step list omits 650 °C.

## 6. References

[13] supports its use; [17] and [10] support theirs in part. [5], [6], [12], [30] and [32] could not be judged: only abstracts or records were reached. [6]'s abstract concerns Ga-droplet-induced inhomogeneity, not dislocation strain; [12]'s abstract reports a film with Bi 0.18, against 0.048 here. All references with identifiers match their records; [27] carries a publisher erratum (production errors) that affects nothing here.

## 7. Methods

Same-region in situ imaging and complementary chemical maps are sound. Re-probing one PL spot is sound for showing a large gain. Gaps: no temperature calibration; one sample and one point per temperature; no H2-free control; no independent confirmation of dislocations; no elemental analysis of droplets or voids; no bulk composition. Videos V1-V3 were not obtained.

## 8. What would settle the open questions

1. Single-step anneals at 525-625 °C with PL and AFM (I-1).
2. Droplet-free evaporation range by species-resolved flux or thickness loss (I-2).
3. SIMS or STEM-EDS across the interface before and after annealing (I-3).
4. A lattice-matched film through the same UHV run (I-4).
5. Reciprocal-space maps and RBS or SIMS composition; high-resolution Bi 4f with an energy reference.
6. Temperature calibration with uncertainty.

No finding is Critical. Items 1 and 2 need the least new work to resolve the largest points.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: annealing improves optical quality | established |
| B-05: flat and improved up to 600 °C | established in part |
| D-01: temperature limit ~510 °C | established |
| D-02: interfacial dislocations at ~520 °C | established |
| E-01: oxide desorption at ~580 °C | established |
| E-02: damage preferential above dislocations | established |
| F-01: congruent sublimation at ~670 °C | established in part |
| G-01: surface and interface structural and chemical changes | established in part |
| G-02: applies to GaAsPBi films in general | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Film composition | 1 | Unsupported | Minor | Medium |
| A-02 | Lattice constants and mismatch | 1 | Partially Supported | Minor | Medium |
| A-03 | As-grown stripes from relaxation | 1 | Supported | — | Medium |
| A-04 | Strain-driven Bi inhomogeneity | 2 | Cannot Evaluate | Minor | Low |
| A-05 | Meaning of the multiple PL peaks | 2 | Partially Supported | Minor | Medium |
| B-01 | Annealing improves PL | 1 | Supported | — | Medium |
| B-02 | PL dependence on temperature | 1 | Supported | — | Medium |
| B-03 | Blister onset | 1 | Supported | — | Medium |
| B-04 | PL loss and surface damage coincide | 2 | Partially Supported | Minor | Medium |
| B-05 | Ex situ safe temperature | 2 | Partially Supported | Major | Medium |
| B-06 | Gain up to 700 °C | 2 | Partially Supported | Minor | Medium |
| B-07 | Role of hydrogen | 2 | Unsupported | Minor | Medium |
| B-08 | Disintegration along dislocations | 2 | Unsupported | Minor | Medium |
| B-09 | Interface intermixing raises PL | 2 | Unsupported | Minor | Medium |
| B-10 | Peak IV shift and composition | 2 | Unsupported | Minor | Medium |
| D-01 | UHV temperature limit | 2 | Supported | — | Medium |
| D-02 | Dislocation nucleation at ~520 °C | 2 | Supported | — | Medium |
| D-03 | Dissociation of band h1 | 2 | Unsupported | Minor | Medium |
| D-04 | Offset of buried dislocations | 1 | Contradicted | Minor | High |
| D-05 | Ex situ lacks dislocation generation | 2 | Unsupported | Minor | Medium |
| D-06 | Rapid increase of dislocation density | 2 | Partially Supported | Minor | Medium |
| E-01 | Oxide desorption at ~580 °C | 1 | Supported | — | Medium |
| E-02 | Damage preferential above dislocations | 2 | Supported | — | Medium |
| E-03 | As oxide gone, P oxide remains | 1 | Supported | — | Medium |
| E-04 | XPEEM contrast | 1 | Supported | — | High |
| E-05 | Identity of the remaining oxide | 2 | Partially Supported | Minor | Medium |
| E-06 | Bi oxides undetectable | 1 | Contradicted | Minor | Medium |
| E-07 | Origin of the initial Bi signal | 2 | Unsupported | Minor | Medium |
| E-08 | Oxygen transfer from As to P | 2 | Unsupported | Minor | Low |
| E-09 | First observation claim | 2 | Cannot Evaluate | Minor | Low |
| F-01 | Congruent sublimation at ~670 °C | 2 | Partially Supported | Major | Medium |
| F-02 | Further relaxation below 670 °C | 2 | Supported | — | Medium |
| F-03 | Expected sublimation range | 2 | Cannot Evaluate | Minor | Low |
| F-04 | Droplets are gallium | 1 | Supported | — | Medium |
| F-05 | Removing Bi droplets at 625 °C | 1 | Cannot Evaluate | Minor | Low |
| F-06 | Bi droplet voids under the cover | 2 | Unsupported | Minor | Medium |
| F-07 | Etching along dislocations | 2 | Partially Supported | Minor | Medium |
| G-01 | Surface and interface changes | 2 | Partially Supported | Major | Medium |
| G-02 | Generality | 2 | Partially Supported | Major | Medium |
| G-03 | No prior annealing study | 1 | Supported | — | Low |
| G-04 | Bottom-up oxide patterning | 2 | Partially Supported | Minor | Medium |
| G-05 | LEEM versus TEM | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Tersoff, Jesson, Tang, Running droplets of gallium from evaporation of gallium arsenide, Science 324, 236 (2009) | abstract | confirmed |
| C-002 | Zatsepin et al., XPS and DFT study of pulsed Bi-implantation of bulk and thin-films of ZnO, arXiv:1607.01470 | full_text | confirmed |
| C-003 | Honolka et al., Electronic properties of Bi-doped GaAs(001) semiconductors, arXiv:1806.08256 | full_text | confirmed |
| C-004 | Tait, Yan, Millunchick, Droplet induced compositional inhomogeneities in GaAsBi, Appl. Phys. Lett. 111, 042105 (2017) | abstract | confirmed |
| C-005 | Himwas et al., GaAsPBi epitaxial layer grown by molecular beam epitaxy, Semicond. Sci. Technol. 35, 095009 (2020) | abstract | confirmed |
| C-006 | Hull and Bean, In Situ Observations of Misfit Dislocations in Lattice-Mismatched Epitaxial Semiconductor Heterostructures, MRS Bulletin 19, 32 (1994) | abstract | confirmed |
| C-007 | Himwas, Panyakeow, Kanjanachuchai, Optical properties of as-grown and annealed InAs quantum dots on InGaAs cross-hatch patterns, Nanoscale Res. Lett. 6, 496 (2011) | abstract | confirmed |
| C-008 | Lewis, Masnadi-Shirazi, Tiedje, Growth of high Bi concentration GaAs1-xBix by molecular beam epitaxy, Appl. Phys. Lett. 101, 082112 (2012) | abstract | confirmed |
| C-009 | Andrews et al., Modeling cross-hatch surface morphology in growing mismatched layers, J. Appl. Phys. 91, 1933 (2002) | abstract | confirmed |
| C-010 | Ludewig et al., Electrical injection Ga(AsBi)/(AlGa)As single quantum well laser, Appl. Phys. Lett. 102, 242115 (2013) | abstract | confirmed |
| C-011 | Brown et al., Fundamental reactions controlling anion exchange during mixed anion heterojunction formation, J. Appl. Phys. 99, 093510 (2006) | abstract | confirmed |
| C-012 | Borisenko and Hesketh, Rapid Thermal Processing of Semiconductors, Springer (1997), p. 117 | metadata | unverified |
| C-013 | Erratum: Au-catalyzed desorption of GaAs oxides, Nanotechnology 30, 299601 (2019) | full_text | confirmed |

## Appendix C: Limits of this review

- Videos V1-V3 not obtained.
- A repository copy of [17] is listed by OpenAlex (orca.cardiff.ac.uk) but the host was blocked.
- [5], [6], [10], [12], [13], [15], [17], [32] read as abstracts only; [30] as a record only; no other paper references were opened beyond their records.
- The reading of Fig. 2b values carries about ±1 (300 mW) and ±0.5 (10 mW) axis units.
- Lattice constants of GaAs, GaP and GaBi and the elastic-constant ratio used in the composition check are recalled values.
- No raw data were available.
