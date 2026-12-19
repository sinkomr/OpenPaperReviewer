# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques used by the paper: (1) ZF µSR with exponential and Gaussian fits (Eqs. 2, 3); (2) LF µSR with field scans and a 2000 G temperature scan; (3) Redfield (BPP-type) analysis of λ2(H) (Eq. 4); (4) muon-site and dipolar-field calculation with the authors' own code MEOWN; (5) use of the ZF asymmetry ratio A1/A2 as a diagnostic of phase coexistence. Ad hoc items were written for techniques 1–5 (grouped below); the sources are named in each item.

No user concerns were given (standard review); no `user` items.

### Core-card items (every card applies; items dropped are listed at the end)

| Item | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Data for the main results available, with where and in what form | C-AVAILABILITY 1 | whole paper |
| P-2 | Analysis code available or analysis described precisely enough to repeat | C-AVAILABILITY 2 | Eqs. 2–4; MEOWN runs; Sec. III |
| P-3 | Each quantity carries an uncertainty with its derivation | C-UNCERTAINTY 1 | Table I; Figs. 3, 6, 7, 8; calculated fields |
| P-4 | Uncertainties carried into derived quantities (Hloc, τc, ν, dipolar fields) | C-UNCERTAINTY 2 | Table I; p. 9 |
| P-5 | Calibration described (α, time zero, background) | C-UNCERTAINTY 3 | Sec. II; Abg values |
| P-6 | A comparison in which the claimed effect is absent | C-CONTROLS 1 | Ho vs Gd; paramagnetic range; non-magnetic Ln analogue |
| P-7 | Protection against expectation (blind or fixed analysis) | C-CONTROLS 2 | fits; choice of components |
| P-8 | Each ordinary alternative to the headline interpretations tested by measurement | C-CONTROLS 3 | inhomogeneity; multi-site; impurity; nuclear moments; Ho hyperfine |
| P-9 | Each processing step (fit model, background, binning) described | C-PROCESSING 1 | Sec. II, III |
| P-10 | Unprocessed data for the key results available | C-PROCESSING 2 | Figs. 2, 5, 8a |
| P-11 | Features survive reasonable changes of fit choices | C-PROCESSING 3 | A1/A2 trends; τc; 46 K feature |
| P-12 | Evidence proportionate to the claim (tier-3 claims) | C-EVIDENCE 1 | H-6; novelty claims |
| P-13 | More than one independent line of evidence for each headline claim | C-EVIDENCE 2 | inhomogeneity; Ho/Gd contrast |
| P-14 | Abstract and conclusions traceable to specific results | C-EVIDENCE 3 | Abstract; Sec. IV |
| P-15 | Values beyond established limits or reported ranges accounted for | C-EVIDENCE 4 | Table I fields; τc; σ vs dipolar fields |
| P-16 | Same samples and values everywhere | C-CONSISTENCY 1 | TN1 46 vs ~50 K; Abg; figure numbering |
| P-17 | Derived numbers recomputable from reported inputs | C-CONSISTENCY 2 | Table I; Eq. 4; field-to-frequency; 2/3 drop |
| P-18 | Figures show what the text says | C-CONSISTENCY 3 | Figs. 3, 4, 6 vs text |
| P-19 | Separate panels are separate data | C-CONSISTENCY 4 | Figs. 2, 5, 8 |
| P-20 | Number of independent samples, unit of replication | C-STATISTICS 1 | one sample per compound |
| P-21 | Effect sizes with uncertainties, not thresholds | C-STATISTICS 2 | fit parameters; A1/A2 |
| P-22 | Analysis choices disclosed | C-STATISTICS 3 | fit ranges; free/fixed parameters |
| P-23 | Scatter fits the measurement | C-STATISTICS 4 | Figs. 3, 6, 7, 8 |

Dropped: none. All cards apply (the paper reports measured and derived quantities and processed data).

### Ad hoc items (technique-specific)

| Item | Question | Technique | Benchmark |
|---|---|---|---|
| P-24 | Is the inference "incomplete LF decoupling ⇒ dynamics" made against a quantitative expectation for a purely static field distribution of the stated width (Kubo–Toyabe-type decoupling in an applied field), and is the highest field several times the internal field? | LF µSR | Blundell 1999 (C-004): LF distinguishes static distributions from fluctuations |
| P-25 | Is a zero-field exponential-plus-Gaussian description given a physical meaning (field width, fluctuation rate) that matches the field scale the paper itself computes? Is the 1/3 and 2/3 split of a static powder state used with the right fractions of the total asymmetry? | ZF µSR | Blundell 1999 (C-004): the 1/3 tail of the static Kubo–Toyabe function |
| P-26 | Can oscillations at the computed internal-field scale be resolved at a pulsed source, so that their absence is informative? | ZF µSR at ISIS | Blundell 1999 (C-004): pulse width sets an upper limit on measurable precession frequencies |
| P-27 | Is the Redfield form applied within its validity (fast-fluctuation limit γμHlocτc ≪ 1), with fit parameters that reproduce the plotted curve and uncertainties on them? | Redfield fit | Hayano et al. 1979 and Slichter [36]: not opened in this run, so this item is an unverified judgement; the arithmetic is checked from Eq. 4 itself |
| P-28 | Are muon sites validated by relaxation of the host, comparison with independent DFT+µ or measured precession, and are the moments entering the dipolar sum traceable to a neutron refinement of the right phase and temperature? | muon-site calculation | Möller et al. 2013 (C-003): sites cannot be determined reliably from the electrostatic potential alone; Pandey et al. (C-002): scope and limits of MEOWN |

## Part B: Reference triage

The paper's references have no DOIs in the list. DOIs were found by a bibliographic lookup (Crossref) for 19 references with a journal or arXiv record; `verify_citations.py` was run once on them and all 19 matched on first author, year and (where the record's title text allowed a comparison) title; no correction, expression of concern or retraction notice was reported for any. The titles of [7], [18], [25], [27], [37], [38] and [42] were not text-compared by the script because the record title contains markup; they were compared by hand against the record titles and agree.

### Priority references

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [18] Basu et al., PRB 102, 020409 (2020) | Source of TN1, TN2, K1 and K2 structures, phase coexistence, the moments used in the dipolar sums; sole support for the coexistence of two magnetic phases | Intro; p. 3, 9 | matches (doi:10.1103/PhysRevB.102.020409; arXiv:2005.10861) | none found | high |
| [35] Pandey et al., arXiv:2609.17063 (MEOWN) | Basis of the muon-site and dipolar-field method; sole support for the calculations | p. 3, 9, 11 | matches (arXiv:2609.17063, v2 of 9 Dec 2026) | none found | high |
| [36] Slichter, Principles of Magnetic Resonance (1990) | Theoretical basis of the Redfield analysis (Eq. 4) | p. 7 | not checked (textbook, no identifier) | not checked | high (theory basis); cannot be opened in this run |
| [21] Doi and Hinatsu, J. Mater. Chem. 12, 1792 (2002) | Gd compound: preparation and TN = 14.5 K | p. 2, 5 | matches (doi:10.1039/b111504a) | none found | medium |
| [20] Kushwaha et al., PRB 109, 224418 (2024) | Ho compound: ferroelectricity below TN2, two competing phases | Intro; p. 11 | matches | none found | medium |
| [41] Zorko et al., Nat. Commun. 5, 3222 (2014) | Comparison for "frustration-induced inhomogeneity" | p. 12 | matches | none found | medium |
| [42–46] Lewtas; Lancaster; Vorob'ev (×2); Basu | Support for "such a unique phenomenon is not reported in any d-f coupled magnetic systems" | p. 12 | [42] matches; [43]–[45] not looked up; [46] not looked up | none found for [42] | medium |
| [37], [38] Jeevan 2011; Gill 2022 | Cited for "similar effects" of A1/A2 redistribution | p. 8 | matches | none found | medium |
| [22], [39] Kumar et al. | Magnetocaloric responses of Ho, Tb, Gd; Gd vs anisotropic R in R2BaNiO5 | p. 10 | [39] matches; [22] arXiv:2512.24758 listed as "(2026)" with journal ACS Appl. Energy Mater.; not looked up | none found | medium |
| [28], [29], [30] Hillier 2022; Blundell et al. book; Le Yaouanc & de Réotier | µSR background and "uniquely suited" statements | Intro; p. 3 | [28] matches; books not checked | none found for [28] | low |

### Background references

[1]–[4], [6], [8]–[17], [19], [23]–[27], [31]–[34], [40], [47], [48]: background, low priority. Record check: [5], [7], [16], [17], [25], [27], [31], [32], [34] match their Crossref records. [15] (Doi, Wakeshima and Hinatsu, J. Mater. Chem. 11, 3135 (2001)) was not matched: a Crossref search returned a different 2000 paper, so the record is marked `not checked`. [47] and [48] are beam-time proposal titles ("Muon spin relaxation study of the complex magnetic ground states of a ruthenate dimer system (2025)" and "Investigation of ground state of ru and gd+3 ions (s-state lanthanide ion) in ba3gdru2o9 (2025)") with a single author name, no venue and no identifier, so no record can be checked. [1]–[4], [6], [8]–[14], [19], [23], [24], [26], [33], [40], [43]–[46] were not checked (no identifier at hand and the argument does not lean on them).

### Incomplete or placeholder citations

- [47] and [48] are proposal acknowledgements listed as references, with no data identifier. [35] is a preprint by overlapping authors whose "benchmark" for these two compounds cites the present paper (see Phase 4).
- No "[ref]" placeholders in the text.
- Text figure references: the 2000 G temperature scan is called "Fig. 7a-c", "Fig. 7b", "Fig. 7c" and "Fig. 7(b)" (pp. 7, 8) but is Fig. 8 in its caption (p. 9); the Redfield fits are called "Fig. 6(a-e)" (p. 7) but are in Fig. 7. Cosmetic.

### Relevant work not cited

- Möller et al., "Playing quantum hide-and-seek with the muon: localizing muon stopping sites", Phys. Scr. 88, 068510 (2013), arXiv:1307.0651 (C-003): a reader would expect it given the muon-site claim, because it states that muon sites cannot be determined reliably from the electrostatic potential of the unperturbed host alone.
- Blundell, "Spin-polarized muons in condensed matter physics", Contemp. Phys. 40, 175 (1999), arXiv:cond-mat/0207699 (C-004): for the static/dynamic distinction by longitudinal field and the pulse-width limit at pulsed sources.
