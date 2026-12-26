# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Tromp et al., Nat. Mater. 22, 703 | full text (arXiv) | error | misattributed (title shortened) | full title restored; status corrected |
| C-016 to C-029 | Paper's refs. [1-6], [16], [33], [53], [54], [58], [59], [60], [67] | none | could not open (not attempted) | - | entered as unverified; dependent statements marked |

Valid: C-001 to C-013 and C-015 (14 sources). For each, the recorded quotation was found mechanically in the arXiv PDF held in the work folder. Records: 15 entries with identifiers match Crossref or arXiv after these changes: C-004 and C-005 given their journal DOIs, C-012 spelled Holbæk, C-007 full title. C-012 has a publisher correction (2024-09-11) whose content was not read. The published version of C-011 was not opened; the review only says the value 0.018 is not in the preprint.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, x = 0.09, 3.0 K | P = 3.5E-4; standard 0.0014, printed 1.2 (10^6 S/m) | 3.5E-4; 0.00138; 1.21 | script rerun; Eq. (2) compared with the rendered page | yes |
| C-04, second denominator made consistent | (not stated) | 0.0012 | same parameters; added to the block | - |
| C-04, printed form over 2.1-3.5 K | 1.3 to 20 times the data | 1.34 to 20.4 | model/data ratios | yes |
| C-04, swapped weights | within about 1.6 from 2.5 to 3.5 K | 0.63 to 1.37 of data | ratios | yes |
| C-04/C-06, P(T) | stated distribution | matches Fig. S5b | read from figure | yes |
| C-05 | 1.38 K and 2.09 K | 1.376 K, 2.085 K | P(T) = 0.31 | yes |
| A-04 | up to 13 % from mean | 13.5 % largest area; relative standard deviation 7.9, 9.5, 5.6, 3.9, 4.9 % | Table S1 | value yes, conclusion no |
| B-04 | slope about 200 K per unit x | 210 | 2.1 K / 0.01 | yes |
| E-02 | 38 %, 64 % | 37.7 %, 64.2 % | 11.7/31.0; 17/26.5 | yes |
| D-03 | 0.051 | 0.0514 | 16.6/323 | yes |
| C-01 | about 3E3 S/m, 70 times below | 3.05E3, 72 | e^2/(32 hbar xi_c) eps^-1/2 | yes |

## 3. Quotations

All 50 claim texts were matched mechanically against the paper's text: 50 exact. Page numbers in the locations of most main-text claims and of B-07 did not correspond to the PDF pages and were corrected. Quoted phrases of three or more words in the phase files were matched against the paper and sources; the only misses are the arXiv page comment and the review's own wording.

## 4. Consistency

After corrections, verdict, severity and confidence agree for all 50 claims between scrutiny blocks, the synthesis table and `claims.json`. `claims.json` was built with `build_claims.py --write`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | No Sn clustering in STM; anomalies vanish on both sides, and x = 0.06 has a similar EDS spread | yes, B-04 and I-2 | none | - |
| B-05 | Strain would affect all dopings, not one window (Note 9(i)); STM shows no correlation | partly | answered in the block and I-2 | - |
| B-07 | Cycling is a cited method [29]; STM strain maps also exist | yes (the cited work anneals by cycling to far higher temperature); the STM maps are a separate, local test | label corrected from "only strain test" to "transport strain test" | - |
| C-02 | The fitted narrow width is of the order of the gap spread | no | answered in the block and I-3 | - |
| C-04 | "Oversimplified" is stated; Ξ is not a specific parameter (Note 5) | yes: the caveat concerns interpretation, not failure to regenerate the curves | none | - |
| C-06 | Widths are not specific parameters; only the order of magnitude of the tail matters | no | severity lowered Major to Minor | Note 5 and Fig. S5c, d: the widths are not specific parameters. No conclusion depends on the exact 0.1 %; the failure of the fit is carried by C-04 |
| D-01 | "Beyond xc" is bounded to the stripe phase | no | verdict Partially Supported (Major) to Supported | Introduction, p. 2 ("uniquely from the (short-range) single-Q CDW phase"); Discussion, p. 7 ("peculiarly in the charge-stripe phase regime (II)"). The claim holds in that window: three probes at x = 0.09, macroscopic probes at x = 0.07 |
| E-05 | Note 15 masking shows q1 persists at zero energy | yes, E-05 | none | - |
| F-01, F-06 | Note 15: extended stripe disorder can break pairs where point defects cannot | partly | answered in the F-01 block and I-4; severity kept, since the abstract and Discussion go on to assert sign reversal | - |
| F-02 | Gapped spectra everywhere with partial filling | yes | none | - |
| F-04 | The local correlation has the wrong sign for simple competition | yes (coherence versus amplitude; global Tc0 drop) | "blocked by F-03" removed: F-04 fails on its own argument | - |
| F-05 | Offered only as "most likely scenario" | yes; confidence Low | none | - |
| F-07 | Extension is loosely worded for doped members | yes: the sentence names CsV3Sb5 itself | none | - |
| F-13 | The premise (pair breaking by weak nonmagnetic disorder implies sign change) is general; Note 15 states the kagome caveat | no | severity lowered Major to Minor | Results, p. 6 (condition of weak, nonmagnetic disorder [33]) and Note 15. The inference does not rest on [34]; its application is judged in F-01 and F-06 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-04 judged Contradicted on single-area deviations; the relative standard deviation is below 10 % for every composition | Supported, High; printed x = 0.30 average noted as 0.303 | group_A, 05, 06 | A-04 | yes: Contradicted (Minor) to Supported |
| 2 | D-01 objection answered by the paper | Supported; I-3 rewritten for C-02 alone; headline table | group_D, 06 | D-01 | yes: Partially Supported (Major) to Supported |
| 3 | C-06 severity | Minor | group_C, 06 | C-06 | severity only |
| 4 | F-13 severity; kagome caveat the paper states was not credited | Minor; reply added | group_F, 06, ref_34 | F-13, F-01 | severity only |
| 5 | Ref. [34] citation verdict "Contradicts" overstated | "Supports in part" | ref_34 | F-13 | no |
| 6 | "Blocked by" used for claims that fail on their own (C-07, F-04) | removed | group_C, group_F | C-07, F-04 | no |
| 7 | B-07 described as the only strain test | "transport strain test" | registry, group_B, 06 | B-07 | no |
| 8 | Page numbers in locations | corrected to PDF pages | registry, groups A-F, 01, ref files | most claims | no |
| 9 | I-2, I-3, I-4 omitted the paper's replies | added | group_B, group_C, group_F, 06 | B-05, C-02, F-01 | no |
| 10 | Records and unopened references missing from the citations table | fixed and added | citations.json, 01, ref_30, ref_31, 06 | - | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. (The one corrected record, C-014, is used with its full title in the citations table; the statements attached to it are unchanged.)

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- [16] (C-022): the x = 0 vortex-core peak with which F-11 compares.
- [60] (C-028): the x = 0 spectrum used in the E-04 comparison.
- [33], [58], [59] (C-023, C-026, C-027): the general premise kept in F-13.
- [1-6] (C-016 to C-021): the background statement A-01 (confidence Low).
- [53], [54], [67] (C-024, C-025, C-029): mentioned only; no verdict rests on them.
