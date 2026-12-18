# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: pulsed laser deposition and wet etching (sample preparation, characterization deferred to earlier papers); He-FIB irradiation with SRIM/TRIM dose modelling; four-probe magnetotransport R(B, T) and R(α); critical-current measurement from I-V curves with a voltage criterion; scaling analysis with an effective field B*. Ad hoc items were written for three of them: He-FIB dosing and SRIM modelling (the technique behind the fluence comparison with YBCO), periodic-pinning magnetotransport (the matching evidence), and angular scaling (the evidence behind the abstract's last result sentence). No items were written for film growth or lithography, which carry no headline claim here.

No user concerns: standard review.

### Core cards

| Id | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and is the place stated? | C-AVAILABILITY 1 | Data availability, p. 8 |
| P-2 | Is the analysis (Tc definition, Jc, ρ, γ fit, scaling) described well enough to repeat? | C-AVAILABILITY 2 | Secs. II.B-II.D, IV |
| P-3 | Does each headline quantity carry an uncertainty, and is its origin stated? | C-UNCERTAINTY 1 | ΔTc, γ, Bm, ratios, Jc |
| P-4 | Are uncertainties carried into derived quantities (ρ, Jc, B*)? | C-UNCERTAINTY 2 | Figs. 5-7 |
| P-5 | Are field, temperature and angle calibration described? | C-UNCERTAINTY 3 | Sec. IV.C, Fig. 4 |
| P-6 | Is there a control in which the matching effect should be absent, and is it shown? | C-CONTROLS 1 | Figs. 3-6 |
| P-8 | Is each ordinary alternative to the headline interpretations tested by measurement? | C-CONTROLS 3 | Secs. II.C, II.D |
| P-9 | Is each processing step (Tc by inflection point, Jc interpolation, ρ conversion, B* rescaling) described? | C-PROCESSING 1 | Secs. II.B-II.D, IV.C |
| P-10 | Are unprocessed data shown or available next to the processed ones? | C-PROCESSING 2 | Figs. 5-7 |
| P-11 | Do the scaling and collapse survive reasonable changes of γ and of the angle zero? | C-PROCESSING 3 | Fig. 5 |
| P-12 | For the tier-3 interpretation (confinement of pancake vortices), is the evidence stronger than for the routine claims? | C-EVIDENCE 1 | Abstract, Sec. II.C |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Abstract |
| P-14 | Does each concluding statement match a specific result, no more strongly stated? | C-EVIDENCE 3 | Abstract, Sec. III |
| P-15 | Does any quoted value lie beyond an established limit or best value, and is it discussed? | C-EVIDENCE 4 | Jc, anisotropy, λab |
| P-16 | Are the same samples and values given everywhere (abstract, text, methods, figures)? | C-CONSISTENCY 1 | Whole paper |
| P-17 | Can the quoted numbers be recomputed (Bm, dip angles, ρ and Jc from R and Ic, ratios)? | C-CONSISTENCY 2 | Secs. II.B-II.D |
| P-18 | Do figures show what the text says, with axes and units that allow checking? | C-CONSISTENCY 3 | Figs. 2-7 |
| P-19 | Where panels are separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 3, 5, 6 |
| P-20 | Is the number of independent samples behind each result stated, with the unit of replication? | C-STATISTICS 1 | Figs. 3-7 |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Secs. II.B-II.D |
| P-22 | Are analysis choices (which bridge, which temperature, which fluences) disclosed? | C-STATISTICS 3 | Whole paper |
| P-23 | Is scatter in keeping with the measurement (no more smoothing than stated)? | C-STATISTICS 4 | Figs. 3-6 |

Dropped: C-CONTROLS 2 (blinding and randomization), which plainly does not apply to a single-device transport measurement with no subjective scoring.

### Ad hoc items

| Id | Question | Technique | Benchmark | Applies at |
|---|---|---|---|---|
| P-24 | When ion numbers per spot are compared across materials, are the beam width, pitch and film thickness the same, or is the comparison put on a common basis such as peak areal fluence or dpa? | He-FIB dosing | Ref. [40] (C-001): reports beam FWHM about 9 nm, pitch 15-40 nm, dose in ki/dot | Sec. II.B, Sec. III |
| P-25 | Is the dpa threshold taken from another material (YBCO) applied with its conditions stated, and are the effects SRIM omits (channeling, dynamic annealing, substrate) discussed? | SRIM modelling | Ref. [52] (C-002): threshold derived from broad-beam fluence, channeling discussed | Sec. II.A, Fig. 2 |
| P-26 | Is the fluence series made under one set of beam conditions on one chip, or is the chip a separate variable? | He-FIB dosing | Ref. [40] (C-001): doses compared on the same substrate with otherwise identical conditions | Secs. II.B, IV.B |
| P-27 | Do the matching minima sit at Φ0/a² and its multiples for both field signs, and is the dip depth compared with a measurement without the array? | periodic-pinning transport | Ref. [40] (C-001) | Figs. 3, 5, 6 |
| P-28 | Does the angular scaling distinguish the fitted γ from the geometric limit B cos α (γ → ∞) and from the intrinsic anisotropy, given the angle zero and its uncertainty? | angular scaling | Ref. [63] (C-004): states that γ → ∞ gives B∥ = Ba cos α; Ref. [3] (C-003): intrinsic γ about 180 | Sec. II.C, Fig. 5 |

## Part B: Reference triage

Record checks were made with `verify_citations.py` on all 65 references (59 given an identifier from Crossref; the script compared first author, year and title), and notices were looked for in the same records: 57 records match (several report "title not found in the reference text" only because the registry title carries MathML; first author and year agree); [29] was given a DOI that the registry does not hold (record not checked); [1], [20], [23], [24], [50], [52] (journal record), [58] have no identifier and were not checked. For [52] the arXiv preprint 2606.14588 carries the same title, first author and 2026. No correction, expression of concern or retraction was found on any record that could be looked up.

### Priority references

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [40] Karrer et al., PR Applied 22, 014043 (2024) | comparison / benchmark for the ions-per-spot comparison (sole basis of "two to four times") | Sec. II.B, Sec. III | matches (arXiv:2404.05382) | none found | high |
| [52] Aichner et al., PR Applied 26, 044076 (2026) | source of a key number (dpa ≳ 0.3) and of "carrier concentration essentially unaffected" | Secs. I, II.A | no identifier for the journal record; arXiv:2606.14588 matches title and first author | none found | high |
| [3] Aichner et al., Sci. Rep. 15, 11855 (2025) | source of numbers (λab about 200 nm, anisotropy about 180) and of film characterization | Secs. I, II.B, IV.A | matches | none found | high |
| [63] Aichner et al., Condens. Matter 8, 32 (2023) | comparison (YBCO scaling) | Sec. II.C | matches | none found | high |
| [62] Blatter, Geshkenbein, Larkin, PRL 68, 875 (1992) | theoretical basis of Eq. (1) | Sec. II.C | matches | none found | high |
| [43] Tolpygo et al., PRB 53, 12462 (1996) | source of numbers (8.4 eV, 2.8 eV, "weakens or destroys superconductivity locally") | Sec. II.A | matches | none found | high |
| [8] Raffy et al., PRL 66, 2515 (1991) | comparison (unpatterned Bi-2212 angular behaviour) | Sec. II.C | matches | none found | medium |
| [56] Ziegler et al., NIM B 268, 1818 (2010) | basis of a method (SRIM) | Sec. II.A | matches | none found | medium |
| [53] Kinchin and Pease (1955) | theoretical basis of the factor-3 hypothesis | Sec. II.A | matches | none found | medium |
| [54] Torsello et al., PRMaterials 2, 014801 (2018) | source of a number (0.15 eV) | Sec. II.A | matches | none found | medium |
| [57] Summers et al., APL 55, 1469 (1989) | support for ΔTc proportional to the number of defects | Sec. II.A | matches | none found | medium |
| [58] Gray et al., SUST 35, 035010 (2022) | support for chain-oxygen sensitivity | Sec. II.B | not checked (no identifier) | not checked | medium |
| [60], [61] Tachiki and Takahashi; Feinberg and Villard | theory of intrinsic pinning / lock-in | Sec. II.C | match | none found | medium |

Background, low priority, record matches and no notice: [2], [4]-[7], [9]-[19], [21]-[22], [25]-[27], [30]-[42], [44]-[49], [51], [55], [59], [64]-[65]. Background and not checked (no identifier, or the identifier tried was not in the registry): [1], [20], [23], [24], [29], [50]. No background reference has a record that does not match. Background references [20] (degradation in water-bearing environments) and [21] (dissipative regimes in atomically thin Bi-2212) support the abstract's statement that patterning ultrathin Bi-2212 is hard.

### Incomplete or placeholder citations

None: every [n] in the text has an entry in the list (spot check of every number from 1 to 65). Ref. [28] is an arXiv preprint (2511.19197), which matches.

### Relevant work not cited

- P. H. Kes, J. Aarts, V. M. Vinokur, C. J. van der Beek, Dissipation in highly anisotropic superconductors, Phys. Rev. Lett. 64, 1063 (1990). A reader would expect it next to the sentence calling the B cos α-type scaling "surprising" for the highly anisotropic compound, because it concerns the two-dimensional dissipation regime of layered superconductors. Only its bibliographic record was reached in this run (C-008).

### Reading list for Phase 4

[3], [40], [52], [63] (opened in full), and [43], [62], [8] (high or main support for a claim; attempted, see Phase 4).
