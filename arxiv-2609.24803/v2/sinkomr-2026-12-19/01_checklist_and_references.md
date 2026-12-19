# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper's headline rests on: (a) DC/low-frequency two-terminal transport of FIB-patterned Nb/Pt/Ni/Pt/Nb nano-pillars across the Nb superconducting transition, read as hysteretic R(H) and branch differences ΔR(H); (b) an I-odd and M-odd resistance read as a "spin valve"; (c) Tc suppression of Nb/Pt/Ni trilayers read as evidence of triplet conversion; (d) in-plane SQUID magnetometry read as evidence of an out-of-plane Ni component; (e) AFM roughness of single Nb films read as interface roughness of the device stacks. I wrote ad hoc items for (a), (b), (c) and (d), one or two each; none for (e), which core cards C-CONSISTENCY and C-EVIDENCE already cover.

### Core cards (P-1 to P-22)

| Item | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability statement, p. 6 |
| P-2 | Is the analysis described well enough to repeat (ΔR, Lorentz fits)? | C-AVAILABILITY 2 | Fig. 3, 4 |
| P-3 | Does each quantity carry an uncertainty, and how obtained (Tc, R, ΔR, RMS, saturation field)? | C-UNCERTAINTY 1 | Figs. 1-4, p. 3 |
| P-4 | Are uncertainties carried into derived quantities (ΔR, ratios, enhancement factors)? | C-UNCERTAINTY 2 | pp. 2, 5 |
| P-5 | Is the calibration and measurement scheme (current, thermometry, field) described? | C-UNCERTAINTY 3 | p. 3, Methods |
| P-6 | Is there a comparison where the effect should be absent, and is it shown absent? | C-CONTROLS 1 | smooth devices; Fig. 1 |
| P-7 | For each headline interpretation, is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | Fig. 4, p. 5 |
| P-8 | Is each processing step described (ΔR, fits, normalisation)? | C-PROCESSING 1 | Figs. 2c, 3, 4 |
| P-9 | Is unprocessed data shown alongside the processed? | C-PROCESSING 2 | Fig. 4a, 4b |
| P-10 | Do the features survive reasonable changes in processing (branch subtraction, fit form)? | C-PROCESSING 3 | Fig. 3, 4 |
| P-11 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | H1, H2, H7 |
| P-12 | Is there more than one independent kind of measurement for each headline claim? | C-EVIDENCE 2 | H1, H2, H3 |
| P-13 | Does each conclusion correspond to a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract, p. 5 |
| P-14 | Does any value lie beyond established limits or far beyond others' values? | C-EVIDENCE 4 | ΔR ≈ 0.4 Ω |
| P-15 | Same samples and values everywhere (abstract, text, captions, SI)? | C-CONSISTENCY 1 | Nb thickness, device lists |
| P-16 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | RMS, enhancement factor |
| P-17 | Does each figure show what the text says (axes, labels, panels)? | C-CONSISTENCY 3 | Figs. 1-4, S1, S2 |
| P-18 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 4d, S2c, S2d |
| P-19 | Is the number of independent samples stated for each result? | C-STATISTICS 1 | smooth / rough device sets |
| P-20 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Fig. 4 |
| P-21 | Were analysis and selection choices (which devices, representative curves) disclosed? | C-STATISTICS 3 | pp. 3-4 |
| P-22 | Is the scatter consistent with the stated measurement? | C-STATISTICS 4 | Figs. 3, S1, S2 |

Dropped: C-CONTROLS item 2 (randomised allocation and blinding), which has no meaning for a comparison of two device batches made from separately deposited multilayers; the disclosure of selection is kept as P-21.

### Ad hoc items (P-23 to P-27)

| Item | Question | Source | Applies to | Benchmark |
|---|---|---|---|---|
| P-23 | Does the observed signature (a resistance step that follows the sign of M_Ni and changes sign with the bias current) distinguish a triplet-spin spin valve from the unidirectional magnetoresistance known in normal-metal/ferromagnet bilayers with spin-orbit coupling (a resistance odd in both current and magnetization)? | ad hoc (b) | Fig. 4d, S2c | Avci et al., arXiv:1502.06898 (Nat. Phys. 11, 570 (2015)), opened in full text in this run |
| P-24 | Is the amplitude's dependence on bias current (linear or quadratic) shown, and is the effect measured above the Nb Tc with the same ± bias to test the normal-state contribution? | ad hoc (b) | Fig. 4d | same source [Avci et al.: the effect scales linearly with current density in Pt|Co] |
| P-25 | Is the resistance in the state used for the measurement carried by the barrier, rather than by electrode material that is still in its transition? | ad hoc (a) | Fig. 4a, S2a, S2b | The authors' own earlier work, arXiv:2605.17066 (ref. [34]), restricts its spin-valve readout to a window (4-7 K) "where the junction resistance predominantly comes from the Ni-Pt bilayer only"; opened in full text |
| P-26 | Is the Tc suppression compared with a reference without the proposed triplet source (Nb/Pt without Ni; collinear Ni), and is it related to non-collinear magnetism? | ad hoc (c) | Fig. 1 | Flokstra et al., arXiv:1404.2950 (ref. [35]), opened in full text: suppression by triplet drainage grows with magnetic non-collinearity; collinear states shift Tc by only a few mK |
| P-27 | Is an out-of-plane magnetisation component inferred from a measurement that can see one (out-of-plane or angle-dependent loops), and is the "saturation field" defined? | ad hoc (d) | Fig. 2c, p. 3 | Satchell et al., arXiv:1904.08798 (ref. [28]), opened in full text: they measured in-plane, 45° and out-of-plane loops to establish canting |

All benchmarks were opened in this run; none is marked as unverified judgement.

## Part B: Reference triage

References were taken from the list on pp. 6-7. Record checks used the Crossref and arXiv records (`verify_citations.py` on the items with an identifier found by Crossref bibliographic search; the identifiers are mine, not the paper's, since the reference list gives none). Result: 15 of 15 records looked up matched (author, year, title; for [36] and [39] the title field is not compared by the script and was compared by hand: both match). No correction, expression-of-concern or retraction notice was reported for any of them.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [34] Nayak et al., arXiv:2605.17066 | source of a number (the ≈ 1 mΩ earlier valve effect); basis of the device and of the SSHE interpretation; comparison | pp. 2, 5 | matches (arXiv record) | none | high |
| [18] Mal'shukov & Chu, PRB 78, 104503 | theoretical basis of the triplet spin-Hall moment | pp. 1-2 | matches (DOI 10.1103/PhysRevB.78.104503; the arXiv title is "Spin-Hall effects in a Josephson contact") | none | high |
| [27] Bergeret & Tokatly, PRB 89, 134517 | theoretical basis of singlet-triplet conversion by SOC | pp. 1, 3, 5 | matches | none | high |
| [28] Satchell, Loloee, Birge, PRB 99, 174519 | theoretical basis (canted magnetization) and comparison | pp. 1, 5 | matches | none | high |
| [42] Banerjee et al., PRB 97, 184521 | sole support for reading the delayed transition as pair drainage | p. 5 | matches | none | medium |
| [35] Flokstra et al., PRB 91, 060501(R) | support for reading Tc suppression as triplet drainage | p. 2 | matches | none | high (sole support, with [36], for the Tc argument) |
| [36] Singh et al., PRX 5, 021019 | same | p. 2 | matches | none | medium |
| [30] Flokstra et al., Nat. Commun. 14, 5081 | one of several supports for triplets at Nb/Pt | p. 2 | matches | none | medium |
| [31] Jeon et al., Nat. Mater. 17, 499 | same | p. 2 | matches | none | medium |
| [32] De Vasconcellos Neto et al., ACS Appl. Nano Mater. 9, 8227 (2026) | same | p. 2 | matches (DOI 10.1021/acsanm.6c00735) | none | medium |
| [33] Paschoa et al., APL 124 (2024) | same | p. 2 | matches | none | medium |
| [29] Gor'kov & Rashba, PRL 87, 037004 | theoretical basis of triplet admixture with SOC | p. 2 | matches | none | low |
| [38] Rao et al., Thin Solid Films 805, 140503 | support for pressure raising Nb roughness | p. 3 | matches (Crossref record also exists as an SSRN preprint) | none | medium |
| [39] Stoeffler & Gautier, PRB 44, 10389 | support for roughness affecting Ni saturation | p. 3 | matches | none | medium |
| [41] Zhao et al., PRB 60, 1216 | support for roughness broadening switching | p. 3 | matches | none | medium |
| [43] Senapati et al., Nat. Commun. 14, 7415 | basis of thickness calibration | pp. 6 | record found (DOI 10.1038/s41467-023-42987-9); article number not compared | none | low |

Background, low priority: [1]-[17], [19]-[26], [37], [40], [43]. [1] matches (DOI 10.1103/PhysRevLett.61.2472); [25] matches; [37] and [40] and the remaining background references were not individually checked, as they have no identifier and no claim leans on them beyond background; none is known to mismatch.

Incomplete or placeholder citations: none found. Citation numbers match entries. The in-text label "Figure 2" for the Tc plot (it is Fig. 1) and "inset of Fig. 2(a)" for the AFM images (they are in Fig. 2(c)) are figure-label errors, not citation errors.

Relevant work not cited, where a specific source can be named: Avci et al., Nat. Phys. 11, 570 (2015) (arXiv:1502.06898), the unidirectional magnetoresistance of Pt|Co bilayers, because the paper's observable is a resistance odd in current and magnetization (P-23). It was opened in this run.

## Reading list for Phase 4

[34], [18], [27], [28], [42], [35] (high or sole support). [30]-[33] are medium; they could not be opened beyond their records in this run and are listed as not read.
