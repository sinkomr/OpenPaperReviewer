# Phase 1: Checklist and reference triage

## Part A: Checklist

### Techniques the paper uses

1. A multi-agent LLM system that controls a PPMS and external lock-in electronics (headline). No ad hoc items beyond P-28/P-29, because no benchmark standard for evaluating autonomous experiment agents was opened in this run (see below).
2. AC lock-in transport (resistance, Hall, magnetoresistance) in a high-mobility semimetal, TaP (Fig. 2, Fig. 3). Ad hoc items P-24, P-25.
3. Second-harmonic (2ω) transverse voltage with I ∥ B in a Co2MnGa Hall bar, used to separate nonlinear transport from Joule-heating thermoelectric effects (Fig. 4). Ad hoc items P-26, P-27.
4. Retrieval-augmented generation (RAG) over laboratory sequence files, manuals and literature. Covered by P-28 and the core cards; not written separately.

### Core-card items

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where and in what form? | C-AVAILABILITY 1 | Data statement; SI 7.1 |
| P-2 | Is the analysis code available, or is the analysis described well enough to repeat? | C-AVAILABILITY 2 | Methods p. 9; SI 2.2 |
| P-3 | Does each reported quantity carry an uncertainty, and does the paper say how it was obtained? | C-UNCERTAINTY 1 | Figs 2–4; Fig. 3 has no uncertainties |
| P-4 | Are uncertainties carried into derived quantities (SNR, gates, exponents)? | C-UNCERTAINTY 2 | SI Eqs. S2–S11 |
| P-5 | Is the calibration of each instrument and of the programmed current described? | C-UNCERTAINTY 3 | Methods p. 9; SI 7.1 (programmed current is not an independent measure) |
| P-6 | Is there a comparison in which the claimed effect should be absent, and is it shown to be absent there? | C-CONTROLS 1 | Agent-versus-baseline; reference resistor (SI Fig. 5); Co2MnGa controls |
| P-7 | Were steps taken against expectation (a pre-fixed analysis, blinding, randomized order)? | C-CONTROLS 2 | Thresholds; timing protocol "fixed before inspection" (SI p. 8) |
| P-8 | For each headline interpretation, is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | Fig. 4 (electronic against thermal); Fig. 2 (overload cause) |
| P-9 | Is every step from raw data to the plotted or quoted result described? | C-PROCESSING 1 | Fig. 3 (stated unprocessed); Fig. 4 normalizations |
| P-10 | Is unprocessed data shown or available next to processed data for headline results? | C-PROCESSING 2 | Fig. 3; Fig. 4 |
| P-11 | Do the features survive reasonable changes of processing parameters? | C-PROCESSING 3 | Fig. 2 gates; Fig. 4 phase decomposition |
| P-12 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | No tier-3 claim was registered; E-01 is judged against this item |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Headline claims A-01, E-01, E-02 |
| P-14 | Does each conclusion in the abstract and final section correspond to a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; Discussion |
| P-15 | Does a value lie beyond an established limit, and is it commented on? | C-EVIDENCE 4 | Fig. 3 magnetoresistance; Fig. 2 values |
| P-16 | Are the same samples and values given wherever they appear? | C-CONSISTENCY 1 | Abstract, Methods, SI; Fig. 4 caption and panels |
| P-17 | Can the quoted statistics and derived numbers be reproduced from the values given? | C-CONSISTENCY 2 | SI Eqs. S4–S8; token counts; windows count |
| P-18 | Does each figure show what the text says, with labelled axes, units and scales? | C-CONSISTENCY 3 | Figs 2–4; "resistance" against Y/I |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 2b/2c; Fig. 3 curves; SI Fig. 4c–e |
| P-20 | Is the number of independent samples stated, with the unit of replication? | C-STATISTICS 1 | One sample per material; one campaign each |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Gates; exponents |
| P-22 | Were the analysis choices that affect the result fixed in advance, or disclosed? | C-STATISTICS 3 | Thresholds; selection of the examples shown |
| P-23 | Is the scatter what the stated measurement should give? | C-STATISTICS 4 | Fig. 2b–d; Fig. 4 |

Dropped core items: none. P-12 is kept even though no tier-3 claim was registered, because E-01 asks for generalization from two demonstrations.

### Ad hoc items

| Id | Question | Source | Benchmark | Where it applies |
|---|---|---|---|---|
| P-24 | In a high-mobility semimetal, are field-even and field-odd parts of the transverse and longitudinal signals separated, and are contact misalignment and current jetting considered? | ad hoc (transport) | Arnold et al., Nat. Commun. 7, 11615 (2016) [ref. 13], read in this run (C-001): it reports that longitudinal MR in TaP "can be affected by an inhomogeneous current distribution" | Fig. 3 |
| P-25 | Are the TaP resistance and magnetoresistance values in line with published values (about 1.8×10^4 % at 9 T below 25 K; about 100 % at room temperature)? | ad hoc (transport) | Arnold et al. (C-001), SI of the preprint | Fig. 3 |
| P-26 | For a second-harmonic transverse voltage: are the current exponent, field parity, temperature and frequency dependences shown, and are Joule-heating (anomalous Nernst) contributions given a quantitative estimate? | ad hoc (nonlinear transport) | Ma et al., Nature 565, 337 (2019) (C-004): "quadratic I − V characteristic, which, combined with the 2ω frequency, establishes its second-order nature". Only the current-exponent and 2ω items come from that paper (it works at zero field, with no field-parity or frequency sweeps); the other items are the reviewer's judgement. Joule heating is not discussed there; the thermal item rests on the next row | Fig. 4 |
| P-27 | Is the size of the observed 2ω voltage compared with what Joule heating and the anomalous Nernst effect could give in this device, with the device dimensions stated? | ad hoc (nonlinear transport) | Guin et al., NPG Asia Mater. 11, 16 (2019) (C-002): S^A_yx ≈ 6.0 µV/K at room temperature in Co2MnGa. Device dimensions and the heat path are the paper's to supply: unverified judgement for this part | Fig. 4 |
| P-28 | Does the paper compare the agent's decisions with a baseline (a human operator, a scripted rule set), report repeated runs, and separate retrieval leakage? | ad hoc (agent evaluation) | None opened: unverified judgement | Methods p. 10; SI 6 |
| P-29 | Does the paper state how many human interventions occurred, and what part of each decision came from a human-defined menu or threshold? | ad hoc (agent evaluation) | None opened: unverified judgement | Figs 2–3; SI Figs 4–5 |

Ad hoc items were not written for RAG; the model-selection step in the paper is covered by P-28.

## Part B: Reference triage

The record check was done by identifier lookup for 23 of the 34 references (21 match; the others are explained below). Refs 4, 11, 12, 18, 23, 24, 26, 30 to 33 were not checked (no identifier given in the paper and no unambiguous lookup). Each claim that leans on an outside source is listed.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 13 Arnold 2016 | Basis for "TaP, a Weyl semimetal"; comparison for TaP magnetoresistance; source of the current-jetting caveat | p. 2 (with 14, 15), p. 4 (Fig. 3 text) | matches (doi:10.1038/ncomms11615) | none found | high |
| 25 Guin 2019 | Theoretical basis for the thermal alternative in Co2MnGa ("large anomalous Nernst response") | p. 5 | matches (doi:10.1038/s41427-019-0116-z) | none found | high |
| 34 Han 2020 | Sole source for the preparation of the TaP sample | p. 10 | the arXiv record reads 2019; the published record reads Nat. Commun. 11, 6167 (2020), doi:10.1038/s41467-020-19850-2 (found by a title query). Matches as cited | none found | high |
| 22 Lewis 2020 | Basis of the method name (RAG) | p. 2 | matches (arXiv:2005.11401) | none found | medium; not read (the paper does not describe its retrieval implementation, and the review does not lean on Lewis et al.) |
| 17, 20, 26 | Support for "extends self-driving laboratory concepts" (E-03) | p. 7 | 17, 20 match; 26 not checked | none found | medium; not read (context for a significance claim) |
| 14, 15 | Examples of transport artifacts in high-mobility semimetals | p. 2 | 14 matches by DOI (title not in the reference text); 15 matches | none found | low (15 is the only one in this group opened for text, as a download; not used) |
| 23, 24 | Instrument manual and application note, basis for the control software | p. 2 | not checked (vendor documents) | not checked | low |
| 12 van der Pauw | Contact geometry affects resistivity | p. 1 | not checked (no DOI) | not checked | low |

Background references checked on one line: 1, 2, 3, 5, 6, 7, 8, 9, 10, 16, 19, 21, 27, 29 match their records. Ref. 16's DOI was found by title query (10.1016/j.trechm.2019.02.007) after a first guess at the DOI failed; the paper's citation matches the record. Ref. 28 (Szymanski 2023) matches by DOI; the record shows a later correction notice (doi:10.1038/s41586-025-09992-y). The paper cites it for robotic synthesis in the Discussion (background, p. 7); no claim leans on it. The title in the paper ("novel materials") differs from the title on the record ("inorganic materials"); this is Cosmetic.

Incomplete citations in the text:

- p. 7: the pointer "(Supplementary Information Section 4)" after "extends self-driving laboratory concepts" leads to the safety rules, which contain no comparison with self-driving laboratories.
- Refs 31 ("Photon Sci. 1, 252 (2026)"), 32 ("Appl. Phys. Rev. 9 (2022)", no page or article number) and 33 ("Nat. Mach. Intell. 1–12 (2026)", no volume) are incomplete.
- Ref. 16's author name is typeset "H"ase".

Relevant work not cited (both opened in this run, see Appendix B of the synthesis):

- Boiko, MacKnight, Gomes, "Emergent autonomous scientific research capabilities of large language models", arXiv:2304.05332 (2023) (C-005). It reports an LLM-agent system that plans and runs experiments on laboratory equipment and discusses safety. A reader would expect it in the Discussion of agents that control instruments, next to the cited ref. 33.
- Ma et al., Nature 565, 337 (2019), arXiv:1809.09279 (C-004). It reports the second-harmonic nonlinear Hall measurement the Co2MnGa section is built on, and reports the I² law and the 2ω frequency as its criteria for a second-order response (the field-parity and frequency-sweep checks in P-26 are not taken from that paper, which works at zero field; they are the reviewer's judgement).

## Reading list for Phase 4 (fixed at the end of Phase 2)

Refs 13, 25 and 34.
