# Phase 1: Checklist and reference triage

## Part A: Checklist

No user concerns (standard review, intake not asked: automated run).

Techniques used by the paper: (1) 31P NMR spectroscopy on a powder (line shapes, line splitting, Knight shift); (2) 31P spin-lattice relaxation 1/T1 by inversion recovery (stretched-exponential fits, power-law and activated fits); (3) NMR frequency shift as a proxy for bulk magnetization M(H) and its field derivative; (4) Curie-Weiss analysis of Kn(T); (5) construction of an (H, T) phase diagram from these. Ad hoc items were written for (1)–(4); (5) is covered by the core consistency items.

### Core-card items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, with an identifier, or a reason why not? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (fits, interpolation, averaging) described well enough to reproduce? | C-AVAILABILITY 2 | Sec. II, Sec. V B, Sec. VI (Fig. 8) |
| P-3 | Does each reported quantity carry an uncertainty, with its origin? | C-UNCERTAINTY 1 | θCW, Δ, TN, HC1, HC2, Tx |
| P-4 | Are uncertainties carried into derived quantities (θCW/TN, M/Ms, dM/dH)? | C-UNCERTAINTY 2 | p. 3, Fig. 8 |
| P-5 | Is the field calibration described and how does it enter? | C-UNCERTAINTY 3 | p. 2 (27Al foil) |
| P-6 | Is there a comparison where the claimed effect should be absent (e.g., a field or temperature where no splitting is expected, a non-magnetic reference)? | C-CONTROLS 1 | Fig. 4, Fig. 6 (26 T, 30 K) |
| P-7 | Is every ordinary alternative to each headline interpretation tested by a measurement? | C-CONTROLS 3 | supersolid, plateaus, ordering, QPTs |
| P-8 | Is each processing step (Lorentzian fits, averaging, interpolation, derivative) described with parameters? | C-PROCESSING 1 | Fig. 2c, Fig. 8 |
| P-9 | Are unprocessed data shown alongside processed results? | C-PROCESSING 2 | Fig. 8 derivative vs points |
| P-10 | Do the features claims rest on survive reasonable changes of processing (fit windows, model change, interpolation)? | C-PROCESSING 3 | Fig. 2c (fit model change at 5 K), Fig. 5/7 gap windows, Fig. 8 derivative |
| P-11 | Are tier-3 claims backed by evidence that excludes ordinary explanations? | C-EVIDENCE 1 | supersolid suggestion |
| P-12 | Does more than one independent technique support each headline claim? | C-EVIDENCE 2 | all headline claims (NMR only) |
| P-13 | Does each abstract/summary statement correspond to a result in the body, with the same scope? | C-EVIDENCE 3 | abstract, Summary |
| P-14 | Is any value beyond an established limit, and if so is it addressed? | C-EVIDENCE 4 | Δ, Kn, θCW |
| P-15 | Are the same values, fields and ranges used everywhere (abstract, text, captions, figures)? | C-CONSISTENCY 1 | TN values, field ranges, HC2 phase naming |
| P-16 | Can derived numbers be recomputed from the given inputs? | C-CONSISTENCY 2 | θCW/TN, M/Ms crossings |
| P-17 | Do figures show what the text says, with correct labels? | C-CONSISTENCY 3 | Fig. 3 caption, Fig. 6 citation, Fig. 7b and Fig. 8 axis labels |
| P-18 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 3 vs Fig. 5 (4 T data), Fig. 5 vs Fig. 7a |
| P-19 | Is the number of independent samples stated? | C-STATISTICS 1 | one polycrystalline sample |
| P-20 | Are conclusions based on effect sizes with uncertainties rather than on visual features? | C-STATISTICS 2 | Fig. 8 derivative features |
| P-21 | Are analysis choices (fit windows, which line measured, which data shown) disclosed? | C-STATISTICS 3 | Fig. 5, Fig. 7b |
| P-22 | Is the scatter consistent with the stated error bars? | C-STATISTICS 4 | Fig. 8, Fig. 7b inset |

Dropped: C-CONTROLS 2 (randomization/blinding: not applicable to a single-sample condensed-matter measurement series; no claim depends on it).

### Ad hoc items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-23 | Is long-range magnetic order established by a static spectral signature (line broadening or splitting from internal fields below TN), not by a 1/T1 peak alone? | ad hoc; benchmark: ref. 39 (Na2BaCo(PO4)2 NMR, where each ordered phase is identified by line splitting) [C-001] | Fig. 2a, Fig. 3 (AFM1) |
| P-24 | Are gap values from activated fits given with uncertainties and fit windows, taken well below TN, and checked against the lowest-temperature data? | ad hoc; benchmark: ref. 39, gaps "0.66±0.01 K and 0.44±0.01 K" with fit ranges shown [C-001] | Fig. 5, Fig. 7b |
| P-25 | Is a power law 1/T1 ∝ T^α tested over at least a decade of T, and is α compared with the predictions for the candidate gapless states? | ad hoc; benchmark: ref. 39 (power law over a stated window) [C-001]; magnon-relaxation theory, Beeman and Pincus, Phys. Rev. 166, 359 (1968) [C-008] (unverified judgement) | Fig. 3 |
| P-26 | When NMR shift is used as M(H), is a T-independent (orbital/chemical) shift subtracted, and is the hyperfine coupling shown to be constant (K–χ linearity)? | ad hoc; benchmark: Clogston and Jaccarino, Phys. Rev. 121, 1357 (1961) [C-009] (unverified judgement) | Fig. 8 |
| P-27 | Is a magnetization plateau identified by a field interval of reduced dM/dH (a minimum), confirmed by a bulk magnetization measurement? | ad hoc; benchmark: ref. 43 (high-field magnetization and derivative, B ∥ c) [C-002]; Honecker, Schulenburg and Richter, J. Phys.: Condens. Matter 16, S749 (2004) [C-003] | Fig. 8, Sec. VI |
| P-28 | Is the Curie-Weiss fit for an effective-spin-1/2 Co2+ system made in a window well above |θ| and with a T-independent term, and is θ quoted with its window sensitivity? | ad hoc; benchmark: ref. 43, Curie-Weiss window 40–100 K with χ0 subtracted [C-002] | Fig. 2b, p. 3 |

## Part B: Reference triage

Record checks: references with a DOI found by bibliographic search, or an arXiv identifier, were run through `verify_citations.py` (39 entries, all "matches" on first author, year and, where given, title; no correction or retraction notices reported). The paper itself gives no DOIs.

| Ref | Short citation | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|---|
| 37 | Lu, Yin, Wang 2026, "Synthesis and crystal structure … to be published" | sole support for structure (bilayer, AB stacking, d1–d3, three P sites) and synthesis | p. 2 | not found (unpublished) | — | high (cannot be read) |
| 39 | Xu X Y et al., PRB 112, 125163 (2025) [NMR on Na2BaCo(PO4)2] | comparison/benchmark for the supersolid suggestion (p. 3); also cited for Rb2Co2(SeO3)3 plateaus (p. 6) | p. 3, p. 6 | matches (doi:10.1103/gsk8-1k9q; arXiv:2504.08570) | none found | high |
| 43 | Fu Y et al., PRB 112, 024402 (2025) | cited for Rb2Co2(SeO3)3 plateaus at 1/3, 1/2, 2/3, 5/6 along c | p. 6 | matches arXiv:2501.09619 by authors and title; the PRB volume/page could not be confirmed (no journal ref on the arXiv record) | none found | high |
| 41 | Sakai and Nakano, PRB 83, 100405 (2011) | theoretical support for "onset of supersolid phases" | p. 6 | matches | none found | high |
| 30 | Xu X H et al., Chem. Mater. 36, 4157 (2024) | Rb2Co2(SeO3)3 discovery, face-sharing dimers; support for "proximity to the magnetization plateaus" | p. 1, p. 6 | matches | none found | medium |
| 42 | "Momoi T and Totsuka K 1999 PRB 59 9491" | support for "2/3 plateau rarely seen in single-layered TLAFM" | p. 6 | mismatch: record authors are Momoi, Sakamoto and Kubo, title "Magnetization plateau in a two-dimensional multiple-spin exchange model" | none found | medium |
| 15 | Li Y S et al., Sci. Rep. 5, 16419 (2015) (YbMgGaO4 QSL) | support for 2/3-plateau rarity (p. 6) and QSL background (p. 1) | p. 1, p. 6 | matches | none found | medium |
| 40 | Cui Y et al., PRM 2, 044403 (2018) (Ba8CoNb6O24) | support for "domed feature of TN is typical" | p. 3 | matches | none found | medium |
| 38 | Cui Y et al., Science 380, 1179 (2023) (SrCu2(BO3)2) | support for "onset of SROAFM is typically seen in quasi-2D systems" | p. 3 | matches | none found | low |
| 33 | Chen G V, PRL 133, 136703 (2024) | background: BKT in bilayer cobaltate | p. 1 | matches | none found | low |

Background, low priority (records match unless named): refs. 1–9, 11–14, 16–28, 31, 32, 34, 35. Not found or not checked: ref. 10 (Müller et al., Nat. Commun. 15, 7110 (2024): no record found by bibliographic search; not checked further), ref. 29 (Effenberger 1999, Z. Kristallogr. 214, 472: no record found; the K2Co2(SeO3)3 structure record found by search is by Wildner, so the attribution is uncertain), ref. 36 (Plumer and Caillé 1995, Physica A 215, 310: not found as cited; pages 308–310 of that volume belong to another article). None of these carries a claim.

### Incomplete or placeholder citations

- Ref. 37 is "to be published": the structural basis of the paper cannot be checked.
- Ref. 39 is cited on p. 6 for Rb2Co2(SeO3)3; its record is an NMR study of Na2BaCo(PO4)2 (to be checked in Phase 4).
- "Rb2Co2(SeO3)3" (p. 1) carries no citation of its own at its first mention; ref. 30 follows at the end of the sentence.

### Relevant uncited work

- Zhang S et al., "Magnetization Plateaus in the Spin-Orbit Coupled Bilayer Triangular Lattice Antiferromagnet Rb2Co2(SeO3)3", arXiv:2601.19882 (2026) [C-004]: reports the 1/3, 1/2, 2/3, 5/6 plateaus in Rb2Co2(SeO3)3 that the paper attributes to refs. 39 and 43; a reader would expect it for that statement.
- Ref. 43 itself studies K2Co2(SeO3)3, the sister bilayer compound named on p. 1, with a 2/3 plateau; it bears directly on the "2/3 plateau is rarely observed" statement.
