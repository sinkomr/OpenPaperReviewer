# Review of "Face-to-face anneal temperature controls lattice parameter in Ta(C,N) virtual substrates for AlGaN power electronics"

| | |
|---|---|
| Paper | arXiv:2609.24893v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper anneals sputtered (111) TaC films face to face in N2 at 1525-1650 °C and reports that temperature tunes the lattice parameter, giving Ta(C,N) virtual substrates lattice-matched to AlxGa1-xN for x = 0.5-1. It does show that annealing puts nitrogen into a rock-salt film, narrows the rocking curves, and that above 1550 °C the out-of-plane spacing drops while secondary phases grow. It does not show the 0.5-1 range: the measured out-of-plane spacings correspond to about x = 0.44-0.78, the high end only in multiphase films, and no in-plane parameter or AlGaN growth is reported. The composition data also disagree with a monotonic temperature trend and with each other in places.

**In plain language.** The researchers heated thin metal-carbide films in nitrogen to make templates for growing power-electronics crystals. Nitrogen does get in and the films become smoother in some conditions. The evidence does not yet show that the template spacing can be tuned over the whole advertised range, or that crystals grown on it would fit.

## 2. What the paper establishes

- Nitrogen enters rock-salt TaC films on face-to-face annealing (B-07, G-04), seen by XRD, EPMA, WD-XRF and, weakly, EELS.
- The (111) out-of-plane spacing is lower by about 0.02 Å after 1600-1650 °C than after 1525-1550 °C (B-02).
- Rocking-curve broad components narrow on annealing at every temperature, measured on the same pieces before and after (D-03, D-06), which is a sound design.
- RMS roughness has its minimum of 5.2 nm at 1550 °C and reaches 53 nm at 1650 °C (D-09); terrace edges are sharper at 1525-1550 °C (D-10).
- From 1550 to 1600-1650 °C secondary phases grow while the (113) width, roughness and terrace definition worsen (G-06).
- Hexagonal TaN appears from 1525 °C (B-03); the as-grown films are (111) textured (A-03).
- Prior-work framing and unstrained conversions are sound (A-01, A-02, D-01, F-02, F-06, G-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The x = 0.5-1 lattice-matched range is not demonstrated (G-07, F-03)

x = 1 needs d(111) ≈ 2.541 Å; the smallest measured value is 2.5546 Å (x ≈ 0.78), in films the paper itself does not recommend (Fig. 3A). The recommended 1525-1550 °C films correspond to about x = 0.44-0.56 out of plane. The statement that in-plane matching is at x = 0.6-0.7 has no in-plane data behind it, and its stated direction is wrong: a larger in-plane parameter means less Al (Fig. 1A), not more. Resolution: reciprocal-space maps and films that actually reach the claimed spacing.

### 3.2 Major

#### I-2: Temperature control of composition and lattice is not shown (C-02, C-04, G-02, G-03)

Table S1 gives N/(C+N) = 0.44 at 1525 °C and 0.14-0.15 at 1550 °C, and Fig. S1B shows the same ordering, against the statements that N rises and C falls with temperature. The spacing takes two levels, not a continuum, and no nitrogen-free anneal on these films separates N uptake from annealing effects. An earlier preprint found d(111) of one TaC film almost unchanged by an Ar anneal at 1600 °C (2.563 to 2.564 Å) while other lattice measures changed [C-004]; that makes annealing alone a less likely cause of the drop but does not replace a matched control. Resolution: replicate anneals and an Ar control series.

#### I-3: The high-temperature composition is phase-averaged and no solubility limit follows (G-05, F-07)

The N-rich EPMA value (0.26 carbon fraction) averages rock salt, hexagonal TaN and TaON, so neither the rock-salt site fraction nor a limit on N substitution follows. Its temperature is also given as 1600 °C in Fig. 3B and 1650 °C in Table S1 (C-03, minor). Resolution: phase-resolved composition.

#### I-4: No conductivity measurement of the Ta(C,N) films (G-08)

Conductivity of TaC does not carry over automatically to multiphase annealed films. Resolution: sheet resistance of the annealed films.

#### I-5: The processing recommendation does not avoid secondary phases (G-10)

Hexagonal TaN is present at 1525 and 1550 °C, so ≤1550 °C reduces secondary phases but does not avoid them, and nothing below 1525 °C was tested. Resolution: phase fractions against temperature.

## 4. Minor and cosmetic points

- Reference numbers in the text are shifted against the list in several places (6, 7, 15-17, 14, 18, 22); ref. 23 is never cited.
- C-01: converting Table S1 gives anion/Ta = 0.49-0.82 as grown and 0.67-0.82 at 1525-1550 °C, which contradicts "slightly carbon deficient" and "approach stoichiometric"; correct the sentence or the EPMA calibration.
- F-05: the cited calculations find rock salt dominant in basin size, not thermodynamically stable, over most of the quoted range [C-002].
- E-04: one lamella cannot assign the secondary phase to radial variation.
- B-01: TaON rests on one reflection. B-04: two different TaC references differ by the size of the offset discussed. B-05: "0.01-0.02 Å" is at most 0.005 Å. B-06: the 1550 °C spacings are above TaC.
- C-03: the N-rich EPMA sample is assigned two temperatures; the matching WD-XRF spectra at 1600 and 1650 °C limit the effect.
- C-05: oxidation did occur (TaON); Fig. S1 panel C is called D.
- D-02, D-04, D-05, D-07, D-08, D-11, D-12: mechanism, trend and facet statements stronger than the data; the facet maps use different axis ranges.
- E-01, E-02, E-03: twins not shown; blur is not a strain measurement; the N-K signal is very weak.
- F-01: x is the N fraction while TaCxN1-x makes x the C fraction. F-04: Table S1 shows C loss at 1525 °C. F-08: hypothesis rests on one pair. F-09: alumina-oxygen route untested, and the sentence reverses which anion replaces which.
- G-09: device benefit is an outlook, not a result.
- TaN reference values differ between p. 5, Fig. 1A and Fig. 3A. pO2 maximum is ~25 ppm (p. 3) and ~20 ppm (p. 11). "10 μm2 scans" are 10 × 10 µm. Film thickness is not stated.

## 6. References

Read: ref. 12 in full (contradicts the paper's use); ref. 8, 6, 9, 10, 23 as abstracts. Ref. 8 supports the single-composition precedent; ref. 9 supports the tilt/twist principle in GaN; ref. 6 does not support the TaC XRD statements it is attached to; ref. 10 could not be judged; ref. 23 supports the mechanism only by analogy. A preprint not cited by the paper reports Ar face-to-face annealing of TaC and is relevant as a control [C-004].

## 7. Methods

XRD positions carry the headline but lack in-plane data and a consistent reference set. EPMA lacks protocol and uncertainties; WD-XRF gives a useful independent check. There is one anneal series, no nitrogen-free control and no replicate trend; before/after rocking curves are a strength. Facet maps are not on common scales. No data availability statement.

## 8. What would settle the open questions

1. Reciprocal-space maps giving in-plane and out-of-plane parameters for every film (smallest set for I-1, with item 2).
2. Films demonstrating the claimed end of the range, and AlGaN growth on them (I-1).
3. Ar-anneal control series and replicate N2 anneals at 1525 and 1550 °C (I-2).
4. EPMA protocol, uncertainties and a corrected sample assignment; RBS/NRA cross-check (I-3, section 4).
5. Phase-resolved composition by STEM-EELS on a 1600 °C film (I-3).
6. Sheet resistance of the annealed films (I-4).
7. XRD mapping across the 1550 °C film and anneals below 1525 °C (I-5).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| G-02: temperature controls lattice parameter | established in part |
| G-03: method for tunable Ta(C,N) | established in part |
| G-04: below 1600 °C N taken up on C and vacancy sites | established |
| G-05: at ≥1600 °C N primarily on anion sites | established in part |
| G-06: degradation with secondary phases | established |
| G-07: tunable substrates for x = 0.5-1 | not established |
| B-07: rock-salt Ta(C,N) forms | established |
| G-10: ≤1550 °C preferred | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Prior TaC substrates only shown for one AlGaN composition | 1 | Supported | none | Medium |
| A-02 | Face-to-face geometry prevents decomposition and improves crystallinity | 1 | Supported | none | Medium |
| A-03 | As-grown films: (111) texture, in-plane twins, small (200) fraction | 1 | Supported | none | Medium |
| B-01 | Secondary phases at and above 1600 °C | 2 | Partially Supported | Minor | Medium |
| B-02 | Shift to higher angle above 1550 °C | 2 | Supported | none | High |
| B-03 | Hexagonal TaN already at 1525 °C | 1 | Supported | none | Medium |
| B-04 | As-grown d-spacing exceeds TaC, attributed to strain | 2 | Partially Supported | Minor | Medium |
| B-05 | Grouping of d-spacings by temperature | 1 | Partially Supported | Minor | High |
| B-06 | Annealed films intermediate between TaC and TaN | 2 | Partially Supported | Minor | High |
| B-07 | Rock-salt Ta(C,N) formed by nitridation of TaC | 2 | Supported | none | High |
| C-01 | As-grown slightly C deficient; annealed near stoichiometric | 2 | Contradicted | Minor | High |
| C-02 | N:C ratio rises with anneal temperature | 2 | Contradicted | Major | High |
| C-03 | 1650 °C film is about 75 % N on anion sites | 2 | Partially Supported | Minor | High |
| C-04 | WD-XRF confirms N up and C down with temperature | 2 | Contradicted | Major | High |
| C-05 | Constant Ta signal excludes significant oxidation and evaporation | 1 | Partially Supported | Minor | Medium |
| D-01 | (111) senses tilt; (113) senses tilt and twist | 1 | Supported | none | Medium |
| D-02 | Two-component as-grown peaks and their origin | 2 | Partially Supported | Minor | Medium |
| D-03 | Broad component narrows on annealing | 1 | Supported | none | High |
| D-04 | Highly mistilted grains are reoriented | 2 | Partially Supported | Minor | Medium |
| D-05 | 1550 °C gives the narrowest peaks; degradation above | 2 | Partially Supported | Minor | Medium |
| D-06 | Annealed films better than as grown at every temperature | 1 | Supported | none | High |
| D-07 | Terrace size increases with temperature | 1 | Unsupported | Minor | Medium |
| D-08 | RMS roughness follows a similar trend | 1 | Partially Supported | Minor | High |
| D-09 | Roughness minimum and maximum | 1 | Supported | none | High |
| D-10 | Terraces lose definition above 1550 °C | 1 | Supported | none | Medium |
| D-11 | Domain walls absent under other conditions | 1 | Unsupported | Minor | High |
| D-12 | Facet orientation: six-fold at low T, lost at high T | 2 | Partially Supported | Minor | Medium |
| E-01 | STEM confirms (111) rock salt with twins | 1 | Partially Supported | Minor | Medium |
| E-02 | Interface blur indicates biaxial strain | 2 | Unsupported | Minor | High |
| E-03 | Uniform C and N, abrupt interface, no oxygen | 2 | Partially Supported | Minor | Medium |
| E-04 | Secondary phases are lateral, from radial variation | 2 | Unsupported | Minor | High |
| F-01 | Intermediate N fractions at 1525-1550 °C | 2 | Partially Supported | Minor | Medium |
| F-02 | Equivalent AlGaN compositions ignoring strain | 2 | Supported | none | Medium |
| F-03 | In-plane matching is at x = 0.6-0.7 | 3 | Unsupported | Major | High |
| F-04 | Not enough thermal energy to remove C; structure stable | 2 | Contradicted | Minor | Medium |
| F-05 | Predicted stability window of rock-salt Ta(C,N) | 2 | Contradicted | Minor | High |
| F-06 | Effective x = 0.76 after high-temperature anneal | 2 | Supported | none | Medium |
| F-07 | N substitution saturates, limited by temperature | 2 | Unsupported | Major | High |
| F-08 | Vacancy filling at low temperature, substitution at high | 2 | Partially Supported | Minor | Medium |
| F-09 | Oxygen from alumina mediates carbon removal | 2 | Unsupported | Minor | High |
| G-01 | TaC suits Al0.5Ga0.5N: matching and conductivity | 1 | Supported | none | Medium |
| G-02 | Anneal temperature controls the lattice parameter | 2 | Partially Supported | Major | High |
| G-03 | A method for tunable rock-salt Ta(C,N) virtual substrates | 2 | Partially Supported | Major | High |
| G-04 | Below 1600 °C N goes to carbon and vacancy sites | 2 | Supported | none | Medium |
| G-05 | At 1600 °C and above N primarily occupies the anion sublattice | 2 | Partially Supported | Major | Medium |
| G-06 | Quality and morphology degrade with secondary phases | 1 | Supported | none | Medium |
| G-07 | Lattice-matched substrates for any x from 0.5 to 1 | 3 | Unsupported | Critical | High |
| G-08 | The Ta(C,N) substrates are conductive | 2 | Unsupported | Major | High |
| G-09 | Enables vertical devices with fewer defects | 3 | Unsupported | Minor | High |
| G-10 | At most 1550 °C preferred, avoiding secondary phases | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Roberts et al. 2024, PRX Energy | abstract | confirmed |
| C-002 | Novick et al. 2025, JACS | full_text | confirmed |
| C-003 | Xie et al. 2011 | abstract | confirmed |
| C-004 | Roberts et al. 2022, arXiv:2208.11769 | full_text | corrected |
| C-005 | Glechner et al. 2018 | full_text | confirmed |
| C-006 | Heying et al. 1996 | abstract | confirmed |
| C-007 | Lee et al. 2005 | abstract | unverified |
| C-008 | Mikita et al. 2016 | abstract | confirmed |

## Appendix C: Limits of this review

- Refs. 8, 6, 9, 10, 23 were read as abstracts only; refs. 1-5, 7, 11, 13-22 were checked as records at most (15 and 17 not checked). One cited source (C-007, ref. 10) remains unverified, so citation verification is partial.
- The review's first use of the Ar-anneal preprint [C-004] misread its Table 1; Phase 7 corrected it (07_verification.md).
- Values read from plots carry the stated reading uncertainty; facet-map radii are a reviewer estimate from rendered colours.
- No raw data are available. The EPMA benchmarks are unverified judgement.
- No search was made for other demonstrations of compositionally varied TaC-based substrates.
