# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS (all in `references/checklists/INDEX.md`). User concerns: none (standard review; intake not asked because the run is automated).

Dropped: C-STATISTICS item 2 (effect sizes rather than significance thresholds): the paper uses no significance test. No other core item was dropped.

| Id | Question (short form of the card question) | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability statement (p. 11); Secs. 3.1–3.5 |
| P-2 | Is the analysis code available, or described well enough to rewrite? | C-AVAILABILITY 2 | Sec. 2, Data availability (p. 11) |
| P-3 | Does each reported quantity carry an uncertainty, and how was it obtained? | C-UNCERTAINTY 1 | Secs. 3.1, 3.3, 3.4 (counts, 4%, 0.72 GPa, 18%) |
| P-4 | Are uncertainties carried into derived quantities (including EOS and calibration)? | C-UNCERTAINTY 2 | Sec. 3.4 (diffraction-derived pressure) |
| P-5 | Is the calibration of each instrument described (detector/geometry, ruby scale, EOS)? | C-UNCERTAINTY 3 | Sec. 3.1, 3.4 |
| P-6 | Is there a comparison in which the claimed effect should be absent, and is it shown absent? (here: frames without sample; unconstrained vs constrained matching; independent dataset) | C-CONTROLS 1 | Secs. 3.2–3.4 |
| P-7 | Were steps taken against expectation: was the automated workflow fixed before the manual result was known, was anyone blind, were thresholds set in advance? | C-CONTROLS 2 | Secs. 2, 3.2 |
| P-8 | For each headline interpretation, is each ordinary alternative tested (e.g. residual clusters as subtraction artefacts)? | C-CONTROLS 3 | Secs. 2.4, 3.3, Fig. 4c |
| P-9 | Is each processing step described well enough to repeat (spot suppression, SNIP, quality flags, matching criteria, clustering)? | C-PROCESSING 1 | Secs. 2.1–2.4 |
| P-10 | Are unprocessed data shown or available next to the processed ones for the headline results? | C-PROCESSING 2 | Figs. 2–4; p. 11 |
| P-11 | Do the results survive reasonable changes in processing parameters? | C-PROCESSING 3 | Secs. 2–3 |
| P-12 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | No tier-3 claim registered; applied to tier-2 headline claims |
| P-13 | Does more than one independent kind of evidence support each headline claim? | C-EVIDENCE 2 | Sec. 3.2 (agreement with manual analysis) |
| P-14 | Does each conclusion match a specific result, at the same strength? | C-EVIDENCE 3 | Abstract, Sec. 5 |
| P-15 | Does any value lie beyond an established limit? | C-EVIDENCE 4 | Secs. 3.3–3.5 |
| P-16 | Are the same samples and values given everywhere (abstract, text, captions, figures)? | C-CONSISTENCY 1 | Throughout (series size, pressure range, frame counts) |
| P-17 | Can the quoted statistics and derived numbers be recomputed? | C-CONSISTENCY 2 | Secs. 3.1, 3.3 |
| P-18 | Does each figure show what the text says, with axes, units and labels that allow checking? | C-CONSISTENCY 3 | Figs. 3, 4 |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 3 left vs right |
| P-20 | Is the number of independent samples and the unit of replication stated? | C-STATISTICS 1 | Sec. 3 (one sample, one cell, one run) |
| P-21 | Are analysis choices (frames shown, tuning, exclusions, comparisons) disclosed? | C-STATISTICS 3 | Secs. 3.2, 3.3 |
| P-22 | Is the scatter in line with the stated measurement? | C-STATISTICS 4 | Sec. 3.4 (0.72 GPa median only) |
| P-23 | Are the pressure scales (ruby gauge and tungsten EOS) named, with their uncertainty, so that "agreement" can be interpreted? | ad hoc (pressure scale), benchmark C-002 | Secs. 3.1, 3.4 |
| P-24 | Is the tungsten EOS applied inside the range and conditions of its source, with gasket-versus-chamber pressure differences considered? | ad hoc (pressure scale), benchmark C-001 (ref. [8]) | Sec. 3.4 |
| P-25 | Is the automated result compared with a ground truth by a quantitative metric (true and false positives per frame and per peak), on data not used for tuning? | ad hoc (automated analysis), benchmark C-004 (supports only the general practice of reporting accuracy on classified patterns; the judgement about this paper is unverified) | Secs. 3.2, 3.3 |
| P-26 | Is the time saving stated for the same task, with hardware, setup and tuning time included? | ad hoc (automated analysis), benchmark C-005 (general reproducibility practice; the specific judgement is unverified) | Secs. 3.1, 3.5 |
| P-27 | Are fit-quality criteria defined numerically, and are they used with the caution that goodness-of-fit indices need? | ad hoc (peak fitting), benchmark C-003 | Sec. 2.2 |
| P-28 | Are the parameters and software versions needed to reproduce the reported counts given? | ad hoc (automated analysis), benchmark C-005 | Secs. 2–3; p. 11 |

Techniques the paper uses: synchrotron angle-dispersive powder diffraction in a diamond-anvil cell; azimuthal integration (pyFAI); SNIP background subtraction; pseudo-Voigt peak fitting and tracking; equation-of-state-based phase matching; ruby-fluorescence pressure measurement and tungsten-EOS pressure determination; unsupervised co-occurrence clustering of residual peaks. Ad hoc items were written for pressure determination (P-23, P-24), validation of an automated analysis (P-25, P-26, P-28) and peak-fit quality criteria (P-27). No ad hoc items were written for azimuthal integration, SNIP background subtraction or clustering: the paper's claims about them are tool descriptions, with no specific benchmark claim to test.

## Part B: Reference triage

Record check: `verify_citations.py` was run on all eight references with identifiers; each record matches the reference as cited (first author, year, title). No correction, expression of concern or retraction was returned for any of them. For [8] the title field was reported as "not found in the reference text" by the script because the record's title carries MathML markup; the title read by hand ("Equations of state of six metals above 94 GPa") agrees.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [8] Dewaele, Loubeyre, Mezouar, Phys. Rev. B 70, 094112 (2004) | Source of a number: the tungsten third-order Birch–Murnaghan EOS that underlies the 0.72 GPa agreement with ruby (headline claim) and the tungsten library entries | Sec. 3.4 (p. 7) | matches | none found (OpenAlex: not retracted) | high |
| [2] Prescher & Prakapenka, High Pressure Res. 35, 223 (2015) | One of several supports for the description of existing tools, on which the statement of the gap rests (significance claim) | Introduction (p. 1); Sec. 2.5 (p. 5) | matches | none found | medium |
| [1] pyFAI | Basis of a method (integration) | Sec. 2.1 | matches | none found | low |
| [3] GSAS-II | Comparison to existing tool; export target | Intro, Sec. 2.5, Sec. 4 | matches | none found | low |
| [4], [5] SNIP | Basis of a method (background) | Sec. 2.1 | matches | none found | low |
| [6] Birch 1947; [7] Vinet et al. 1987 | Theoretical basis of the EOS forms | Sec. 2.3 | matches | none found | low |

Background references [1], [3]–[7] were checked for record and notices only; all match, none carries a notice.

Incomplete or missing citations in the text:

- No placeholder citations ("[ref]") and no citation without a list entry. Reference list holds eight entries only.
- Cited-for-nothing statements: no reference is given for the ruby pressure scale, for the equations of state of neon or the other library phases, for any competing or earlier automated or machine-learning diffraction-analysis methods, or for the "Supplementary Material" (not supplied).
- Work the paper does not cite and a reader would expect: (a) the ruby pressure scale recommended by the high-pressure community, Shen et al., High Pressure Res. 40, 299 (2020), C-002, because the paper compares ruby pressures with tungsten-derived pressures but names no ruby scale; (b) earlier automated powder-diffraction analysis work, for example Park et al., IUCrJ 4, 486 (2017), C-004, because the paper states the gap in terms of existing tools but cites only three integration and refinement programs, with no automated phase-identification work.

The reading list for Phase 4 is fixed at the end of Phase 2.
