# Phase 1: Checklist and reference triage

## Part A: Checklist

**Techniques the paper uses:** (1) single-crystal DC magnetometry on an MPMS (χ(T) ZFC/FC, M(H) loops, Curie–Weiss fits), (2) heat capacity by the relaxation method on a PPMS (with a γT + βT^3 fit), (3) four-probe resistivity, (4) single-crystal x-ray diffraction and EDS composition, (5) construction of an H–T phase diagram from (1)–(3). I wrote ad hoc items for (1), (2) and (4). Resistivity thermal-hysteresis is covered by P-26; (5) is covered by core items.

**Core-card items** (cards in `references/checklists/core/`; card benchmark sources used here are listed in Part C):

| Item | Source | Question (short) | Where it applies |
|---|---|---|---|
| P-1 | C-AVAILABILITY 1 | Are data for the main results available, and where? | whole paper (no statement) |
| P-2 | C-AVAILABILITY 2 | Is the analysis detailed enough to repeat (fits, Ms, T_C definitions)? | Fig. 2c, Table III, p. 5 |
| P-3 | C-UNCERTAINTY 1 | Does each reported quantity carry an uncertainty? | Tables I–III, text values |
| P-4 | C-UNCERTAINTY 2 | Are uncertainties carried into derived quantities (γ0, μeff, θp, Ms/n)? | Table III, p. 5 |
| P-5 | C-UNCERTAINTY 3 | Is calibration of the instruments described? | Methods, p. 2 |
| P-6 | C-CONTROLS 1 | Is there a comparison where the effect should be absent (e.g. addenda, holder background, remanent field)? | M(H), C(T) |
| P-8 | C-CONTROLS 3 | Is each ordinary alternative to each headline interpretation tested by a measurement? | FIM ground state; phase labels; CEF-splitting claim |
| P-9 | C-PROCESSING 1 | Is each processing step between raw data and plotted value described? | Fits, offsets, a.u. axes |
| P-10 | C-PROCESSING 2 | Are unprocessed data shown or available for key results? | Fig. 4, 5 (offset, arbitrary units) |
| P-11 | C-PROCESSING 3 | Do the features survive reasonable changes of fit window/parameters? | γ0/β fit, Curie–Weiss fit |
| P-12 | C-EVIDENCE 1 | Is the evidence for the tier-3 claim strong enough to exclude ordinary explanations? | "ferrimagnetic ground state" |
| P-13 | C-EVIDENCE 2 | Does more than one independent kind of measurement support each headline claim? | all |
| P-14 | C-EVIDENCE 3 | Is each conclusion in the abstract/summary matched to a result, at the same strength? | abstract, p. 7 |
| P-15 | C-EVIDENCE 4 | Is any value beyond an established limit or far from standard values, and is it addressed? | μeff, Ms, γ0, θD implied |
| P-16 | C-CONSISTENCY 1 | Are the same samples and the same values given everywhere? | abstract, text, tables, figures |
| P-17 | C-CONSISTENCY 2 | Can derived numbers be recomputed from the inputs given? | Table I volumes, γ0, Ms/n |
| P-18 | C-CONSISTENCY 3 | Does each figure show what the text says, with labelled axes and units? | Figs. 2–6 |
| P-19 | C-CONSISTENCY 4 | Are panels presented as separate measurements actually different data? | Fig. 2d vs 3c; 3f vs 4; 5a/5b |
| P-20 | C-STATISTICS 1 | Is the number of independent samples (crystals) stated per result? | all |
| P-21 | C-STATISTICS 2 | Are conclusions based on effect sizes with uncertainties? | T_C, T_M differences; hysteresis |
| P-22 | C-STATISTICS 3 | Are choices that affect the result (which data shown, definitions of transition temperatures) disclosed? | Table III, Fig. 6 |
| P-23 | C-STATISTICS 4 | Is the scatter consistent with the stated measurement? | Figs. 2–5 |

**Dropped as plainly not applicable:** C-CONTROLS 2 (randomisation, blinding of allocation or analysis) because this is a materials-property measurement series on a few crystals; I did not write an item for it. Numbering therefore skips P-7.

**Ad hoc items** (technique-specific; each names a benchmark source from Part C, or is marked unverified judgement where none is named):

| Item | Technique | Question | Benchmark | Where |
|---|---|---|---|---|
| P-24 | magnetometry | Is the demagnetizing field estimated and the applied field corrected to an internal field, given the sample shape and M reached? Hysteresis widths and metamagnetic fields are compared with the demagnetizing field N·4πM. | C-001 | Figs. 3–4, 6; text p. 4–6 |
| P-25 | magnetometry | Is the field and temperature history of every M(H), ZFC and FC curve stated (virgin curve, field after saturation, sweep rate, remanent field of the magnet), and are both branches of a first-order hysteresis used for phase boundaries? | unverified judgement (no benchmark source named) | Figs. 2d, 3c, 3f, 4, 6 |
| P-26 | heat capacity and ρ(T) | Are thermal hysteresis, relaxation-method artefacts (thermal lag, sample coupling, addenda) excluded before a first-order transition is claimed from hysteresis? | C-002 (heat capacity). For ρ(T) lag: unverified judgement | Fig. 2b inset, Fig. 5a inset, Fig. 5c |
| P-27 | heat capacity | Is γ0 obtained from a fit window in which a Sommerfeld-plus-phonon form is valid, with window and uncertainty stated, and is the mole unit (formula unit or Ce) stated? | unverified judgement (no benchmark source named) | Fig. 2c, Table III |
| P-28 | XRD | Are refinement statistics, number of reflections and site occupancies given for each compound whose structure is claimed? | C-003 | Tables I–II |
| P-29 | EDS | Is EDS composition quantified with a stated standard, number of points and accuracy, adequate to exclude site deficiency or secondary phases? | C-004 | Methods, p. 2 |
| P-30 | magnetometry | Is a microscopic probe (neutron diffraction, μSR, x-ray magnetic scattering) available for a claim of a particular magnetic structure type (ferrimagnet vs canted AFM or cluster glass)? | unverified judgement (no benchmark source named) | "ferrimagnetic ground state" |

Items P-24 to P-30 are tagged `ad hoc`; no `user` items (standard review).

## Part B: Reference triage

Record check by DOI lookup (Crossref) with `verify_citations.py`: refs 14–24 matched on first author, year and title (recorded in citations.json; re-checked in Phase 7). Refs 1–13 were background and were recorded in Phase 1 as matching but are not in citations.json; nothing in the review rests on them. DOIs were found by a Crossref bibliographic query on the reference text and then checked against that text (ref 25, PRB 112, 134454, had no hit: record not found by that query, so `not checked`). No retraction or expression of concern was found. Ref 4 (Brando et al., RMP 88, 025006) has a separate Crossref record titled "Publisher's Note: Metallic quantum ferromagnets" (doi:10.1103/revmodphys.88.039901), content not opened; it is a background reference.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [14] Su et al., PRB 110, 144432 (2024) | comparison / benchmark for Co (FM, cluster-glass coexistence in its title); basis of the growth method; cited for CEF–Kondo ρ hump | p. 1, p. 2 (Methods), p. 3 (Results), p. 5–6 | matches | none found | **high**: benchmark for the headline Rh-resembles-Co claim; title reports cluster-glass behaviour in the sister compound |
| [15] Pikul et al., Intermetallics 53, 40 (2014) | comparison for Co M(H), FM ground state | p. 1, p. 4, p. 6 | matches | none found | medium |
| [16] Wu et al., PRB 113, 134431 (2026) | basis for "non-collinear FM" structure of Co and for site-dependent ordered moments used in the Rh inference and the Ir FIM scenario | p. 1, p. 6, p. 7 | matches | none found | medium |
| [17] Sologub et al., J. Alloys Compd. 307, 31 (2000) | comparison: polycrystal Ce5IrGe2 "AFM transition near 12.5 K" | p. 2 | matches | none found | medium |
| [18] Skornia et al., J. Alloys Compd. 775, 524 (2019) | comparison: Ce5RhGe2 FM, T_C ≈ 11.5 K | p. 1, p. 2 | matches | none found | medium |
| [19], [20] Skornia et al. (Ce5PdGe2, Ce5RuGe2) | precedent: FIM and metamagnetism in family | p. 2, p. 7 | matches | none found | low |
| [21] Fisk et al. (YbBiPt), [22] Zhang et al. (Ce2NiAl6Si5) | support for "field-induced partial gapping of the Fermi surface" | p. 5 | matches | none found | medium: supports a tier-2 interpretation |
| [23] Aasland et al. (Ca3Co2O6), [24] Chen et al. (TbRh6Ge4), [25] Zhang et al. (RRh6Ge4) | comparison: fractional plateaus in other systems | p. 7 | [23], [24] match; [25] not checked | none found | low |

Background, low priority: [1]–[13] (introduction; records match; no notice found except the Publisher's Note on [4] described above).

**Incomplete or placeholder citations:** none in the text; the "PACS number(s):" field in the header is empty.

**Relevant work not cited:** none that I can name from a source opened in this run. The paper's own reference [14] reports cluster-glass behaviour in Ce5CoGe2 (per its title) and the paper does not discuss whether a glassy component could contribute to the Ir hysteresis; that is a point on the paper's own reference and goes into the alternatives checks.

## Part C: Benchmark sources named in this phase

| Id | Source | Used for |
|---|---|---|
| C-001 | Aharoni, Demagnetizing factors for rectangular ferromagnetic prisms, J. Appl. Phys. 83, 3432 (1998), doi:10.1063/1.367113 | P-24 |
| C-002 | Lashley et al., Critical examination of heat capacity measurements made on a Quantum Design physical property measurement system, Cryogenics 43, 369 (2003), doi:10.1016/S0011-2275(03)00092-4 | P-26 |
| C-003 | Sheldrick, Crystal structure refinement with SHELXL, Acta Cryst. C71, 3 (2015), doi:10.1107/S2053229614024218 | P-28 |
| C-004 | Newbury and Ritchie, Is scanning electron microscopy/energy dispersive X-ray spectrometry (SEM/EDS) quantitative?, Scanning 35, 141 (2013), doi:10.1002/sca.21041 | P-29 |
| C-005 | JCGM 100:2008, Guide to the expression of uncertainty in measurement, doi:10.59161/JCGM100-2008E | P-3, P-4, P-5 (card benchmark) |
| C-006 | Wilkinson et al., The FAIR Guiding Principles for scientific data management and stewardship, Sci. Data 3, 160018 (2016), doi:10.1038/sdata.2016.18 | P-1 (card benchmark) |
| C-007 | Ioannidis, Why most published research findings are false, PLoS Med. 2, e124 (2005), doi:10.1371/journal.pmed.0020124 | P-12 (card benchmark) |

Access reached in this phase: records for C-001 to C-007 matched by identifier lookup; C-006 abstract opened at nature.com; the others were not opened (publisher access refused by the network), so they are unverified judgements about content and no finding rests on them.
