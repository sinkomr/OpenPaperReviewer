# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses that matter to its headline: (1) four-probe sheet-resistance transport in thin granular films, with isotherm crossing-point analysis; (2) finite-size scaling and the activated-scaling fit of the effective exponent zν; (3) interpretation of re-entrant R(T) and a non-monotonic boundary through superconducting fluctuations, granularity and spin-orbit coupling; (4) two-coil mutual-inductance superfluid stiffness (taken from ref. 32, not measured here); (5) XRD/SEM/EDX structure and composition (shown only in the supplement). Ad hoc items were written for (1), (2) and (3). Technique (4) is covered by P-10 and the claim blocks; technique (5) by the core cards.

### Core-card items

| Id | Question (short) | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability, p. 14 |
| P-2 | Is the analysis (crossing-point rule, scaling-collapse procedure, fits) described well enough to repeat? | C-AVAILABILITY 2 | p. 8–9 |
| P-3 | Does each headline quantity carry an uncertainty (Bc(T), zν, Bc*, Rsq, thickness, grain size)? | C-UNCERTAINTY 1 | Figs. 3, 4; p. 8–11 |
| P-4 | Are uncertainties carried into derived quantities (zν from slopes, Bc* from fits)? | C-UNCERTAINTY 2 | Eq. (3); Figs. 3b, 3c, 4d, 4h |
| P-5 | Is the calibration of thermometry, field, current and thickness described? | C-UNCERTAINTY 3 | Methods, p. 13–14 |
| P-6 | Is there a control in which the anomalous boundary should be absent (for example a sample on the "conventional" side, or a measurement-artefact check)? | C-CONTROLS 1 | Figs. 2 to 4 |
| P-7 | Were selection and analysis choices (which isotherms form a group, which crossings are kept) fixed independently of the result? | C-CONTROLS 2 | p. 8 |
| P-8 | Is each ordinary alternative to the "fluctuation, not SOC" interpretation tested by a measurement? | C-CONTROLS 3 | p. 11–13 |
| P-9 | Is each step from raw R(B,T) to the crossing points, scaling plots and zν described? | C-PROCESSING 1 | p. 8 |
| P-10 | Are raw and processed data shown side by side for the headline results? | C-PROCESSING 2 | Figs. 2 to 4 |
| P-11 | Do the headline features survive changes to the processing choices (grouping of isotherms, fitting range)? | C-PROCESSING 3 | Fig. 3 |
| P-12 | Is the evidence proportionate to the claims (a non-monotonic boundary and divergent exponent in several films)? | C-EVIDENCE 1 | Abstract; Figs. 3 and 4 |
| P-13 | Is more than one kind of measurement behind each headline claim? | C-EVIDENCE 2 | Abstract; p. 11–13 |
| P-14 | Does each concluding statement match a specific result? | C-EVIDENCE 3 | Abstract; Summary, p. 13 |
| P-15 | Does any value lie beyond established limits or reference values? | C-EVIDENCE 4 | ξ, Rsq, Bc values, p. 1 to 13 |
| P-16 | Are the same samples and values given everywhere (abstract, text, figures, supplement, listing)? | C-CONSISTENCY 1 | Whole paper |
| P-17 | Can quoted numbers be recomputed (percentages, ratios, ξ from Bc, resistivity)? | C-CONSISTENCY 2 | p. 5, 9, 11 |
| P-18 | Does each figure show what the text says, with labelled axes, units and legends? | C-CONSISTENCY 3 | Figs. 1 to 5 |
| P-19 | Are panels presented as separate measurements actually different data? | C-CONSISTENCY 4 | Figs. 2 to 4 |
| P-20 | Is the number of independent samples (per thickness, per orientation) stated? | C-STATISTICS 1 | Whole paper |
| P-21 | Are conclusions based on effect sizes with uncertainties, not only on visual crossing or divergence? | C-STATISTICS 2 | p. 8–11 |
| P-22 | Are analysis choices disclosed (fit parameters fixed, points excluded, how panels were chosen)? | C-STATISTICS 3 | Eq. (3); Figs. 3, 4 |
| P-23 | Is the scatter in the data what the measurement should give? | C-STATISTICS 4 | Figs. 3a, 3b, 4c, 4d |

All seven core cards apply; none was dropped. C-PROCESSING applies because crossing points, rescaled isotherms and zν are derived quantities.

### Ad hoc items

| Id | Question | Source and benchmark | Where it applies |
|---|---|---|---|
| P-24 | Are the crossing points between adjacent isotherms located with a stated rule and uncertainty, and are adjacent isotherms far enough apart to give a well-defined intersection? | ad hoc; benchmark C-001 (groups of neighbouring isotherms; scaling within each group) | Figs. 2d, 3a, 4b, 4c, 4f, 4g |
| P-25 | Is the activated-scaling form zν ∝ |B − Bc*|^(−νψ) fitted with exponents appropriate to the geometry and with the fit's constraint on Bc* shown (number of points, range, alternatives such as a constant or a power law in T)? | ad hoc; benchmarks C-004 (2D random transverse-field Ising: ν = 1.24(2), ψ = 0.48(2), νψ = 0.60(6)), C-003 (quasi-1D wires: ν = 1.9(2), ψ = 0.53(6)) | Eq. (3); Figs. 3b, 3c, 4d, 4h |
| P-26 | Is the claimed divergence of zν reached in the measured range (values well above conventional ones), with uncertainties on zν? | ad hoc; benchmark C-001 (quotes zν = 3.42 ± 0.25 for the 0.5 to 0.7 K group in Pb and shows growth with field) | Figs. 3 and 4; p. 8–11 |
| P-27 | Is the anomalous (non-monotonic) phase boundary tested against superconducting-fluctuation theory (Aslamazov–Larkin and density-of-states corrections) and against a spin-orbit-modified WHH boundary before one is chosen? | ad hoc; benchmark C-001 (compares both with data) | p. 11–13 |
| P-28 | Are measurement current, self-heating and thermometer field dependence at 0.3 K stated for films of 10 to 45 kΩ per square? | ad hoc; unverified judgement (no opened source gives a standard; it is general low-temperature transport practice) | Methods, p. 14 |
| P-29 | Is the superfluid stiffness used in the argument measured on the films whose transitions are analysed? | ad hoc; benchmark C-002 (Js measured on 55 and 23 nm Nb2.5Sn films only) | p. 12–13 |

Core-card benchmarks sit in the cards themselves; the items above are the method's only technique-specific checks.

## Part B: Reference triage

Record checks were done by looking up every reference with an identifier on Crossref through `verify_citations.py` (45 of 45 matched on first author, year and title). I supplied the identifiers after a bibliographic title search, so the check confirms that each reference exists as cited; it says nothing about what the reference contains. References 2, 12, 13 and 37 (books, a 1994 Physica B item and a Physics Today article) have no identifier here and were not checked. No notice (correction, concern, retraction) appeared in the records for the 45 looked up.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 28 Liu et al., Nat. Commun. 10, 3633 (2019) | comparison and benchmark; sole support for the statement that the Pb anomaly was attributed to SOI; basis of the "contrast" in the abstract | Intro p. 2; Discussion p. 11 | matches | none found | high |
| 29 Wang et al., Sci. Adv. 10 (2024) | comparison and benchmark; support for the LAO/KTO statement | p. 2, 11 | matches (Sci. Adv. 10, adp1402; the paper's "10(48), 1402" is a loose form of the article id) | none found | high |
| 32 Poojary et al., J. Alloys Compd. 1058, 186937 (2026) | source of key numbers (Js, ξ, grain size, composition, thickness of the insulating crossover) | p. 3, 12 | matches | none found | high |
| 17 Xing et al., Science 350, 542 (2015) | basis of the scaling method and of the "conventional" boundary | p. 2 (with 18 to 21) | matches | none found | high |
| 45 Del Maestro et al., PRL 101, 035701 (2008) | source of ν, ψ for the activated-scaling fit | p. 9 | matches | none found | high |
| 46 Kovács and Iglói, PRB 82, 054437 (2010) | source of ν, ψ for the activated-scaling fit | p. 9 | matches | none found | high |
| 44 Goldman, Int. J. Mod. Phys. B 24, 4081 (2010) | basis of the finite-size scaling form (Eqs. 1, 2) | p. 8 | matches | none found | medium |
| 38 Iansiti et al.; 39 Raychaudhuri and Dutta; 40 Beloborodov et al. | theoretical basis of the granular-film Hamiltonian and of the phase-fluctuation argument | p. 5, 12 | match | none found | medium |
| 35, 36 Bose and Ayyub; Bose | framework of granular films for re-entrance | p. 5 | match | none found | medium |
| 41 Yadav et al. 2023; 42 Parab et al. 2017; 43 Postolova et al. 2017 | precedents for re-entrant R(T) in granular films | p. 6 | match | none found | medium |
| 47, 48 Pracht et al.; Bachar and Moshe | precedent for enhanced fluctuations in granular Al | p. 12 | match | none found | medium |
| 49 Kumar et al., APL 103, 262601 (2013) | basis of the two-coil Js method | p. 14 | matches | none found | medium |
| 16 Han et al.; 18 to 21; 22, 23 | precedents for QGS in other systems | p. 2 | match | none found | low |

Background, low priority, all matching with no notices: refs 1, 3 to 11, 14, 15, 19 to 27, 30, 31, 33, 34. Not checked (no identifier): refs 2, 12, 13, 37.

### Incomplete or placeholder citations in the text

- "as theoretically described by Larkin et al." (p. 11): no reference number and no entry in the list.
- "SOI in Nb2.5Sn is expected to be moderate" (p. 11) and "a classical A15 superconductor with intermediate spin-orbit coupling" (p. 3): no source given for either.
- "InOx and TiN 3,14,15" (p. 2): none of the three titles in the list names TiN (title-level reading; the sources were not opened).
- Competing-interests statement is placeholder text (p. 20).
- Figures S1, S2, S3 and the "supplementary information" are cited but not supplied.

### Relevant work not cited

None named; I did not search for uncited work beyond the sources read.
