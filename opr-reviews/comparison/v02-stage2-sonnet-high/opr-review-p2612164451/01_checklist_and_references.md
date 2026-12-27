# Phase 1: Checklist and reference triage

## Part A: Checklist

Sources: the seven core cards (C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS), then ad hoc items. There are no user concerns (standard review).

### Core-card items

| Item | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data statement, p. 11 |
| P-2 | Is the analysis code available, or the analysis described in enough detail to repeat (HLN and Hall fits)? | C-AVAILABILITY 2 | Eqs. 2-4, pp. 7-10 |
| P-3 | Does each headline quantity (αR, µ2DEG, n2DEG, Bφ, Bso, MR, RRR) carry an uncertainty and a stated way of getting it? | C-UNCERTAINTY 1 | Figs. 4-6, abstract |
| P-4 | Are uncertainties carried into derived quantities (lφ, lso, αR, µ, n)? | C-UNCERTAINTY 2 | Eqs. after 2; Fig. 5; Fig. 6 |
| P-5 | Is calibration described (thickness calibration, thermometry, field, geometry factors, contact geometry)? | C-UNCERTAINTY 3 | Methods p. 2 |
| P-6 | Is there a control in which the claimed effect should be absent (STA on an insulating substrate, bare annealed STO, STO from the same thermal history)? | C-CONTROLS 1 | Hall, WAL, 2DEG claims |
| P-7 | Were analysis choices (fit window, fixed parameters, films shown) fixed in advance or disclosed? (Randomization and blinding are not applicable to this kind of measurement and are folded into P-22.) | C-CONTROLS 2 | Figs. 4-6 |
| P-8 | For each headline interpretation (WAL as origin of the low-field cusp; Rashba as the cause; the 2DEG as the nonlinear-Hall channel), is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | Secs. III.B |
| P-9 | Is every processing step described (symmetrization, antisymmetrization, conversion to σxx, background term, fit window)? | C-PROCESSING 1 | pp. 7-10 |
| P-10 | Are raw (unsymmetrized) data shown or available for the key results? | C-PROCESSING 2 | Figs. 4-6 |
| P-11 | Do the extracted parameters survive changes of fit window and of the quadratic background term? | C-PROCESSING 3 | Fig. 5 |
| P-12 | For each tier-3 claim (Rashba, "giant", "establish"), is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | H6, H8, H10 |
| P-13 | Does more than one independent kind of measurement support the Rashba and 2DEG claims? | C-EVIDENCE 2 | H3, H6, H8 |
| P-14 | Does each abstract and conclusion statement correspond to a result stated no more strongly than that result? | C-EVIDENCE 3 | Abstract, Sec. IV |
| P-15 | Does any value lie beyond established limits or far beyond others' best values (ρ(2 K) ~10^-8 Ω cm in a ~10 nm film; RRR ~3900; ∼10^6 prefactor; implied mean free path)? | C-EVIDENCE 4 | Figs. 3, 5 |
| P-16 | Does each quantity have one value wherever it appears (thicknesses, A and B, n, c, Td trend, orders of magnitude)? | C-CONSISTENCY 1 | whole paper and SI |
| P-17 | Can quoted derived numbers be recomputed (αR from lso, the Fermi-liquid fit, strain, volume, n against the XPS Ta4+ fraction, MR enhancement ratios)? | C-CONSISTENCY 2 | pp. 3, 6, 8 |
| P-18 | Does each figure show what the text says (axes, units, labels)? | C-CONSISTENCY 3 | Figs. 3, 5, 6, S4 |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 1f / S4c; Figs. 4, 5a / S8 |
| P-20 | Is the number of independent samples stated for each result? | C-STATISTICS 1 | all |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | H4, H6, H7 |
| P-22 | Are choices that affect results (films shown, fixed parameters, fit range) disclosed? | C-STATISTICS 3 | Figs. 4-6 |
| P-23 | Does the scatter fit the measurement (data following fit curves more closely than noise allows; curves plotted as data)? | C-STATISTICS 4 | Figs. 5a, 6a |

Core-card items dropped: none. P-7 is narrowed as stated.

### Ad hoc items

Techniques the paper uses: XRD/XRR/RSM structure; AFM; XPS valence analysis; four-terminal ρ(T) and a Fermi-liquid fit; magnetoresistance (Kohler scaling); low-field magnetoconductance with HLN; Hall effect with a three-carrier model; Rashba parameter from lso. Ad hoc items are written for the three that carry the headline: WAL/Rashba extraction, multi-carrier Hall analysis, and film-versus-substrate conduction. Not written for XRD, AFM, XPS and the Fermi-liquid fit, which support the headline only indirectly; they are covered by the core items and Phase 5.

**WAL and Rashba extraction** (benchmark: the two closest published analyses, opened in this run, [C-002] Okuma et al., SrTaO3 on LSAT; [C-003] Okuma et al., SrNbO3 on LSAT; and the Hikami-Larkin-Nagaoka paper, record only [C-004])

- P-24 (ad hoc). Is the prefactor α of the fit physically meaningful (order 1 per two-dimensional channel), and does the fitted Δσ match the measured Δσ in size and not only in shape? Applies to Eq. 2, Fig. 5a, Fig. S8. Benchmark: [C-002], [C-003] fit sheet conductance in units of e²/πh with prefactor fixed.
- P-25 (ad hoc). Does the fit use the model that matches the spin-relaxation mechanism (ILP for Rashba/D'yakonov-Perel versus HLN for Elliott-Yafet), and is the mechanism tested (for example τso ∝ 1/τp)? Applies to Eq. 2 and the Rashba conversion. Benchmark: [C-003] tested τso against τp and rejected HLN because Lp was two orders off; [C-002] used ILP.
- P-26 (ad hoc). Is the sample two-dimensional for the phase-coherence length (lφ ≥ thickness is not the only criterion; lφ < thickness means a 3D film), and is the WAL region limited to low field? Applies to pp. 8-9, Fig. 5. Benchmark: [C-002] restricts the analysis to films with Lin larger than the thickness.
- P-27 (ad hoc). Is αR computed from lso with a stated effective mass and band model, and is its uncertainty stated? Applies to the sentence after Fig. 5f. Benchmark: [C-002] Eqs. 2-4 (m = 2.8 m0 stated, kF from the sheet density).
- P-28 (ad hoc). Can the WAL signal be assigned to the interface, and not to the film or to the substrate (thickness dependence of lso, gate or angle dependence, comparison with a film on an insulating substrate)? Applies to "interfacial" in the abstract. Benchmark: [C-002] used an insulating substrate "to exclude interface conduction"; [C-003] states the parallel-conduction problem for films on STO.

**Multi-carrier Hall analysis** (benchmark: [C-001] Zhang et al., the cited source of the three-carrier model; record-only [C-005] Vurgaftman et al. mobility-spectrum analysis)

- P-29 (ad hoc). Does the model reproduce the zero-field sheet resistance and the magnetoresistance as well as Rxy (a joint fit), and are sheet and volume densities treated consistently? Applies to Eqs. 3-4, Fig. 6. Benchmark: [C-001] writes the total conductance as the sum of channels n2D = n3D × thickness.
- P-30 (ad hoc). Are enough parameters left free for a unique result, and are the fixed ones fixed at values appropriate to the temperature of the fit (a room-temperature mobility used at 2 K)? Applies to the constraint of nSTA, µSTA, µSTO. Benchmark: [C-001] calls its fits "semi-qualitative", "order-of-magnitude".
- P-31 (ad hoc). Is the sign of each channel derived from the data or assumed, and is an all-electron two-channel alternative tested? Applies to s2DEG = +1. Benchmark: [C-001] states the hole-like assignment is a choice.
- P-32 (ad hoc). Are uncertainties of the fitted n and µ given and do they allow the headline "∼3000 cm² V^-1 s^-1"? Applies to Fig. 6c, d.

**Film versus substrate conduction** (benchmark: [C-001], [C-002])

- P-33 (ad hoc). Is the low-temperature film resistivity ρ = R_s × t interpreted as a property of the film although parallel channels carry the current (and is a control on an insulating substrate shown)? Applies to Fig. 3, Eq. 1, Table S1. Benchmark: [C-001] states that the measured resistivity "is given by G_Total^-1 multiplied by the thickness".
- P-34 (ad hoc). Is the critical thickness and the thickness window used consistent with the cited work on STA? Applies to p. 3. Benchmark: [C-002] (films above ≈ 25 nm unstable, up to 74 nm studied).
- P-35 (ad hoc). Does the carrier density from Hall agree with the valence fraction from XPS and with one electron per cell? Applies to pp. 4, 8, Fig. 2, Fig. S9c. Benchmark: none needed (arithmetic).

Items whose benchmark could not be fully read are marked in Phase 7 as unverified judgement where the record only was confirmed ([C-004], [C-005]).

## Part B: Reference triage

Record check ran with `scripts/verify_citations.py` on all references with a DOI, taking the DOI from the paper's own entry where printed and otherwise from the Crossref record found by title and first author in this run. All 57 identified records match the reference text (first author, year, title) after correcting four DOIs that I first guessed wrongly; no mismatch is attributable to the paper. Notices attached to records: [61] has a correction (doi:10.1063/5.0329983), [31] an erratum (doi:10.1038/nature04773); neither affects a claim in this paper.

Reference [28] and [37] are the same work (J. Zhang et al., Small Science 2, doi:10.1002/smsc.202100087) listed twice. The record matches.

### Priority references

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [28] = [37] Zhang et al., Small Science 2 (2021) | sole support for "a high-mobility 2DEG forms at STA/STO by charge transfer"; basis of the three-carrier method; source of numbers (µSTO, nSTO range, RRR, ρ(2 K) 10^-8 Ω cm, ohmic junction) | p. 2 (intro), pp. 5, 6, 10 | matches | none found | high |
| [30] Okuma et al., Appl. Phys. Express 17, 093001 (2024) | comparison/benchmark for αR; basis for "critical thickness ∼80 nm"; source of the rocking-curve comparison; novelty claim | pp. 2, 3, 8, Fig. 5d | matches | none found | high |
| [59] Okuma et al., Phys. Rev. Materials 8, 015001 (2024) | comparison (αR = 1.0×10^-12 eV m for SrNbO3); method precedent for αR from WAL | p. 8, Fig. 5d | matches | none found | high |
| [33] Ali et al., Mater. Chem. Phys. 162, 308 (2015) | source of a key number (bulk a = 4.007 Å, sets strain −2.5%) | p. 3 | matches (a theoretical study) | none found | high (number behind "coherently strained") |
| [45] Hikami, Larkin, Nagaoka (1980) | theoretical basis of the WAL analysis | p. 7 | matches | none found | high (classic; record only) |
| [43] Zhang et al., Phys. Rev. B 104, L161404 (2021) | support for "consistent with values previously reported" for MR | p. 7 | matches | none found | medium |
| [29] X. Zhang et al., Phys. Rev. B 108, 235114 (2023) | one of several supports for ρ against pO2, n, and µ values | pp. 4, 8, 10 | matches | none found | medium |
| [56] Caviglia et al. (2010), [55] Hurand et al. (2015), [57] Lin et al. (2019) | comparison for Bso and Bφ ranges; benchmarks in Fig. 5d | p. 8 | match | none found | medium |
| [60] Vurgaftman et al. (1998), [61] Dill et al. (2025) | basis of the multi-carrier Hall method | p. 9 | match | [61] correction notice | medium |
| [62] Reagor and Butko (2005), [63] Spinelli et al. (2010), [64] Santander-Syro et al. (2011) | sources of µSTO ≈ 1000 and nSTO range | p. 10 | match | none found | medium |
| [58] Lee and Ramakrishnan (1985) | basis for lφ ∝ T^-p interpretation | p. 8 | matches | none found | medium |
| [30, 32, 46-54] | sources of Fig. 5d values | Fig. 5 caption | match (see below for [30], [59]) | none found | medium |
| [37] | duplicate of [28] | pp. 5, 6 | matches | none found | see [28] |

### Background references (low priority, record matches, no notice unless stated)

[1]-[27], [31] (erratum on record, not relevant), [34]-[36], [38]-[42], [44]. [39] (Abrikosov book), [40] (Landau 1956) and [44] (Kohler 1938) have no DOI: not checked. [18] has no DOI in the paper; the Journal of Applied Physics 133, 240701 record was not checked separately.

### Incomplete or placeholder citations

None found in the text. Two issues: [28] and [37] duplicate one another; [3], [13], [15], [20], [25], [42] carry 2025-2026 dates and DOIs that resolved.

### Relevant work not cited

- Knap et al., Phys. Rev. B 53, 3912 (1996), doi:10.1103/PhysRevB.53.3912 (record confirmed in this run, content not read): the standard fit of weak antilocalization with the Iordanskii-Lyanda-Geller-Pikus model for Rashba systems. The paper uses the HLN form to extract a Rashba parameter; a reader would expect the ILP model or an argument for HLN. [C-003] and [C-002] used ILP.
- Okuma et al. (2024) [30] is cited, but its main point (STA on insulating LSAT, to exclude interface conduction; αR 8.8×10^-13 to 1.7×10^-12 eV m) is not discussed against the present result. The reader would expect that discussion because the quoted αR overlaps this range.

## Reading list candidates for Phase 2

[28]/[37], [30], [59], [43], [33], [45], [29].
