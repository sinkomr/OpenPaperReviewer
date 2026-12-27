# Review of "Giant Rashba-type spin splitting and high-mobility transport at the SrTaO3/SrTiO3 heterointerface"

| | |
|---|---|
| Paper | arXiv:2612.16445v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports SrTaO3 films on SrTiO3 with a 1200 % magnetoresistance, a non-linear Hall effect, a hole-like interfacial electron gas of mobility about 3000 cm²/Vs, and a "giant" interfacial Rashba coupling of 1.2×10^-12 eV·m from weak antilocalization. The growth of oriented epitaxial films, the large magnetoresistance of one 11.4 nm sample and the multicarrier character of the low-temperature Hall effect are established. The spin-orbit and interface-mobility claims are not. The main reason: the magnetoconductance fitted as weak antilocalization is about 10^6 times larger than the quantum correction scale e²/h, so the fit cannot yield a spin-orbit length or a Rashba coefficient. The comparison holds within the film thickness and, by an estimate, also if the whole substrate conducts.

**In plain language.** The films grow well and their resistance changes strongly in a magnetic field. The paper reads that change as a delicate quantum effect and derives a strong spin coupling from it, but the change is far too large to be that effect. It is also not shown which layer carries the current. The mobility number comes from a model with several values fixed by assumption.

## 2. What the paper establishes

- c-axis oriented, cube-on-cube epitaxial films with sub-nanometre roughness (A-01, A-02, A-06); one reciprocal space map with matched in-plane lattice (A-03).
- A Ta4+ component in XPS (B-01).
- Room-temperature resistivities of order 10^-4 Ω cm (B-09), and a thickness dependence that needs channels other than the film (B-11).
- About 1200 % magnetoresistance at 2 K, 9 T in the 11.4 nm stack, above 100 % in the four films shown (C-01, C-03).
- Linear Hall response at 100-300 K and a 300 K mobility of 25 cm²/Vs (D-01, D-03); clearly multicarrier Hall response below 20 K (D-05).

## 3. Main problems

### 3.1 Critical

#### I-1: The weak-antilocalization analysis cannot hold (C-05, C-06, C-07)
For the 22.3 nm film the fitted change is about 5×10^2 S/µm (Fig. 5a). Times thickness that is about 11 S, against e²/(πh) = 1.2×10^-5 S. The fitted prefactor α ∼ 10^6 (p. 8) states the same mismatch, and a 22 nm film has about 55 unit cells, so parallel channels cannot supply it. Even a 3D correction through an assumed 0.5 mm substrate is about 0.3 S. Classical multiband magnetoresistance of high-mobility carriers is the ordinary explanation; the source the paper uses for its Hall model reads it that way [C-001]. The quoted lφ ∝ T^-1/2 also disagrees with the plotted points (exponent 0.8-1.0). Resolved by showing a residual of order e²/h after a classical fit.

#### I-2: No Rashba value, ranking, splitting or interfacial assignment (C-09, C-10, C-11, C-12)
The coefficient follows from the rejected lengths and an unstated effective mass (2.8 m0 reproduces it; m0 gives 3.3×10^-12). No splitting is measured; with the paper's interface density the estimate is about 3 meV. The paper's own Fig. 5d shows four oxide systems with larger values, one ten times larger [C-004]. SrTaO3 films grown on LSAT, without this interface, gave a similar range [C-002].

#### I-3: The interfacial hole gas and its mobility rest on an under-determined model (D-07, D-08, D-06)
The sign and location are set by hand (s2DEG = +1). Three parameters are fixed, including a film mobility held at its 300 K value although the paper's own data show the apparent mobility changing 30-fold by 100 K. Its Hall-to-longitudinal ratio at 9 T (about 20) exceeds what mobilities of 3000 allow (µB ≈ 2.7). The model's zero-field conductance is about 0.11 S against a measured 33 S for the 11.4 nm sample at 2 K (substrate term assumes 0.5 mm thickness; removing it widens the gap). The source of the scheme calls it semi-qualitative and says the hole assignment was chosen [C-001].

#### I-4: The concluding claim of a high-mobility, strong-coupling platform (E-04)
Follows I-2 and I-3. High stack conductance had already been reported [C-001].

### 3.2 Major

#### I-5: The tenfold advantage over LaAlO3/SrTiO3 does not hold as stated (E-01)
The paper claims a factor of ten over LaAlO3/SrTiO3. Its reference [31] reports more than 10,000 cm²/Vs [C-003]. Such values are tied to reducing growth, and films grown at higher oxygen pressure give far less [C-008], so only a comparison with named samples could stand.

#### I-6: Film quality claim against broad film reflections (A-05)
A 0.08° rocking width is quoted, but the θ-2θ film peaks of the 41.2 nm film are about 2° wide, implying coherence of a few nanometres, and the ω peak position (22.7°) is unexplained.

#### I-7: Which layer conducts (B-07, D-04)
Transport trends are attributed to film valence, and high-temperature transport to the bulk film, without a substrate control. Low-pressure growth makes SrTiO3 conduct [C-008, C-009], and SrTaO3 on an insulating substrate was found nearly temperature independent near 10^-4 Ω cm [C-001].

#### I-8: The Fermi-liquid conclusion does not follow from the fit table (B-12)
B is 5-6 % of A, not orders of magnitude smaller, in the three rows of Table S1 that reproduce their curves. The other three reproduce them only if B is 100 times larger. The T³ term then exceeds the T² term above about 8-19 K; T² can lead only below that.

(D-06 is Major and is treated within I-3.)

## 4. Minor and cosmetic points
- A-04: the 80 nm relaxation thickness is not in the cited work.
- A-07, B-03: homogeneity and stoichiometry are not shown.
- B-02: XPS fractions lack uncertainty.
- B-04: the 3×10^-4 Torr film does upturn (Fig. 3a).
- B-05, B-06, B-08: RRR and nanoscale "resistivities" describe the stack.
- B-10, C-02: thickness trend not monotonic; the MR ratio is 3.6-7, not 10.
- B-13: main-text fit values match no row of Table S1.
- C-04: no data above 50 K. C-08: large unexplained Bso peaks.
- C-13, E-02, E-03: citation and comparison slips.
- D-02, D-09, D-10: densities stated more uniformly or firmly than the plots show.
- Eq. 2 as written with α = -1 gives the opposite sign to the data at low field.
- [28] and [37] are the same work. Thickness labels differ between places.

## 5. Concerns raised at intake

None; standard review.

## 6. References
[28] supports the Hall scheme only with caveats the paper omits, and argues against reading stack resistivities as film properties. [30] reports SrTaO3 on LSAT, not SrNbO3 or an 80 nm strain limit. [31] contradicts the mobility comparison. [29] reports 430 cm²/Vs, not about 3000. [59] and [49] report what they are cited for; [43] is SrNbO3 only. Other references were not read.

## 7. Methods
Sound: growth characterisation for orientation and roughness; symmetrization of MR and antisymmetrization of Hall data. Gaps: no substrate control; no classical-background treatment or size check for WAL; Hall fit not tied to Rxx; fit tables without uncertainties or, in places, not reproducing the curves; no replicate counts.

## 8. What would settle the open questions
1. **(Smallest set)** STA on an insulating substrate and a bare SrTiO3 substrate from the same growth conditions.
2. **(Smallest set)** Joint Rxx(B), Rxy(B) fit on one device with all parameters; then look for a low-field residual of order e²/h.
3. A direct probe of spin splitting (quantum oscillations, ARPES, or spin-charge conversion).
4. Gating or thickness-subtraction to locate the carriers.
5. Rocking curves with stated detector angle; corrected Table S1; deposited data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: MR about 1200 % | established |
| C-05: pronounced WAL | not established |
| C-09: αR ≈ 1.2×10^-12 eV m | not established |
| C-10: among the largest αR | contradicted |
| C-11: giant Rashba splitting observed | not established |
| C-12: coupling is interfacial | not established |
| D-05: multichannel conduction | established |
| D-07: hole-like interfacial 2DEG | not established |
| D-08: mobility about 3000 cm²/Vs | not established |
| E-04: high-mobility strong-coupling platform | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | single phase, c-axis oriented | 1 | Supported | none | High |
| A-02 | cube-on-cube epitaxy | 1 | Supported | none | High |
| A-03 | coherent strain | 1 | Supported | none | Medium |
| A-04 | strain relaxation thickness | 2 | Unsupported | Minor | Medium |
| A-05 | rocking curve and crystal quality | 2 | Unsupported | Major | Medium |
| A-06 | surface roughness | 1 | Supported | none | High |
| A-07 | no pinholes, homogeneous | 1 | Unsupported | Minor | High |
| B-01 | two Ta valence states | 1 | Supported | none | Medium |
| B-02 | Ta4+ fraction against oxygen pressure | 2 | Partially Supported | Minor | Medium |
| B-03 | stoichiometry from survey | 1 | Unsupported | Minor | High |
| B-04 | metallic down to 2 K everywhere | 1 | Contradicted | Minor | High |
| B-05 | effect of oxygen pressure | 1 | Partially Supported | Minor | High |
| B-06 | optimal growth condition | 2 | Partially Supported | Minor | High |
| B-07 | valence controls transport | 2 | Unsupported | Major | High |
| B-08 | nominal 2 K resistivity | 3 | Partially Supported | Minor | High |
| B-09 | room-temperature resistivity range | 1 | Supported | none | High |
| B-10 | resistivity against thickness | 1 | Contradicted | Minor | High |
| B-11 | parallel channels | 1 | Supported | none | High |
| B-12 | T-squared Fermi liquid | 2 | Contradicted | Major | High |
| B-13 | quoted fit coefficients | 1 | Contradicted | Minor | High |
| C-01 | 1200 percent magnetoresistance | 2 | Supported | none | High |
| C-02 | tenfold enhancement | 1 | Contradicted | Minor | High |
| C-03 | MR above 100 percent | 1 | Supported | none | High |
| C-04 | Kohler behaviour at high temperature | 1 | Cannot Evaluate | Minor | High |
| C-05 | weak antilocalization | 3 | Unsupported | Critical | High |
| C-06 | HLN fit and prefactor | 3 | Contradicted | Major | High |
| C-07 | phase-coherence length law | 2 | Contradicted | Major | High |
| C-08 | spin-orbit field behaviour | 2 | Partially Supported | Minor | Medium |
| C-09 | Rashba coefficient | 3 | Unsupported | Critical | High |
| C-10 | ranking of the Rashba value | 3 | Contradicted | Critical | High |
| C-11 | giant Rashba splitting observed | 3 | Unsupported | Critical | High |
| C-12 | coupling is interfacial | 3 | Unsupported | Critical | High |
| C-13 | comparison with SrNbO3 | 1 | Partially Supported | Minor | High |
| D-01 | linear Hall effect at high temperature | 1 | Supported | none | High |
| D-02 | carrier density | 1 | Partially Supported | Minor | High |
| D-03 | room-temperature mobility | 1 | Supported | none | High |
| D-04 | bulk film dominates at high temperature | 2 | Partially Supported | Major | Medium |
| D-05 | multicarrier conduction | 2 | Supported | none | High |
| D-06 | three-carrier fit is unique and meaningful | 2 | Unsupported | Major | High |
| D-07 | hole-like interfacial gas | 3 | Unsupported | Critical | High |
| D-08 | mobility of 3000 | 3 | Unsupported | Critical | Medium |
| D-09 | interface density constant | 1 | Contradicted | Minor | High |
| D-10 | substrate carrier density | 2 | Unsupported | Minor | High |
| E-01 | mobility tenfold above LAO/STO | 3 | Contradicted | Major | High |
| E-02 | agreement with earlier mobilities | 2 | Partially Supported | Minor | Medium |
| E-03 | Rashba value above other oxide films | 2 | Partially Supported | Minor | Medium |
| E-04 | platform for spin-orbitronics | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang et al., Small Science 2021 | full_text | confirmed |
| C-002 | Okuma et al., APEX 2024 | full_text | confirmed |
| C-003 | Ohtomo and Hwang, Nature 2004 | abstract | confirmed |
| C-004 | Kwon et al., Sci. Rep. 2023 | full_text | confirmed |
| C-005 | Zhang et al., PRB 2021 | full_text | confirmed |
| C-006 | Zhang et al., PRB 2023 | abstract | confirmed |
| C-007 | Okuma et al., PRMaterials 2024 | full_text | confirmed |
| C-008 | Herranz et al., PRL 2007 | full_text | confirmed |
| C-009 | Kalabukhov et al., PRB 2007 | abstract | confirmed |

## Appendix C: Limits of this review
- Raw data are not available; plot values are read by eye from rendered figures.
- Every outside source the review relies on was opened (some only as abstracts). Most of the paper's own references were not opened, including the Hikami-Larkin-Nagaoka original. The checklist benchmarks for P-5, P-13 and P-14 are unverified judgement.
- The corrigendum to [31] was not read. Long sources were read in the relevant parts.
- The substrate thickness used in the conductance estimates is an assumption (0.5 mm). The 3D quantum-correction estimate uses a textbook formula from recall.
- Plot readings put the resistance and Hall data at odds (I-3); a mis-scaled resistivity axis cannot be excluded from the paper.
- The explanation that the narrow rocking peak contains substrate intensity is a hypothesis.
