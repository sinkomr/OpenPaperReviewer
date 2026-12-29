# Verification log

Done in a fresh context: yes (separate agent with the phase files, not the reasoning behind them)
Web access: yes

## 1. Sources

Only sources whose result is error or could not open are listed; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Shi et al., Nature 2020 | metadata | could not open | — | keep as unverified; only A-09 (Cannot Evaluate, Minor) rests on it |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources).

How they were checked: all six records match (scripts/verify_citations.py). Supporting quotations and the statements attached to them were compared with the copies of C-001, C-003, C-004 and C-005 from Phase 4; the C-002 abstract was fetched again from OpenAlex. An open-copy search for C-002 (scripts/open_copies.py) found none. For C-006 the same search lists only the eScholarship copy, which Phase 4 recorded as unreachable from this run; it was not retried. The room-temperature energies cited from C-003 are read from its Figure 1c.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, Fig. 5c depths at 2, 4, 6, 11 min | 24, 41, 43, 67 nm | same, ±3 nm | rim ≈ 73 minus minima ≈ 49, 32, 30, 6 | yes |
| D-05, Table S4 | 23.4, 37.1, 52.0, 67.4 nm | same | paper text | yes |
| B-09, weighted rates, PEA | 0.095, 0.105, 0.106, 0.160 µm/min | same | 1/SD² line fits to plotted widths | yes |
| B-09, E_a ± 1 s.e. | 17.5 ± 8.8; 19.0 ± 7.4 kJ/mol | 17.6 ± 8.7; 18.8 ± 7.4 | least squares on plotted ln k vs 1/T; R = 8.314 | yes, within reading precision |
| B-09, 95% half-widths | ±38, ±32 kJ/mol | ±37, ±32 | 4.30 × s.e. | yes |
| B-09, unweighted fits | 13.4 and 13.8 | 13.5; 14.5 (13.8 with 0.32 µm at 30 °C) | unweighted slopes of histogram means | partly; corrected |
| B-09, effect of input replacements | replacing the 3 min value changes the fit; 14 ± 15 with both | 3 min only: 17.2 ± 9.2; 1 min only or both: about 14 ± 15 | weighted refits | no; corrected |
| D-07 width differences | 0.02, 0.04, 0.11, 0.10, 0.15 µm | same | Table S4 | yes |
| D-08 depth rates | 11.7, 6.9, 7.5, 3.1 nm/min | same | Table S4 differences over 2, 2, 2, 5 min | yes |
| D-08, "with Fig. 5c values the fall is steeper" | steeper | 12, 8.5, 1, 4.8 nm/min | Fig. 5c depths | no; corrected |
| E-08 energy offsets | 0.19, 0.26 eV | 0.18, 0.25 eV | 1239.84/487 − 1239.84/525; 1239.84/555 − 1239.84/626 | no; corrected |
| B-07 20 min length difference | 0.89 µm, 22%, s.e. ≈ 0.1 µm | same | 4.87 − 3.98; √(0.76² + 0.73²)/10 | yes |
| B-03 width increments | 0.22, 0.50, 0.99 µm | same | Fig. S4 labels | yes |
| B-02 width increments | 0.42, 0.30, 0.11 µm | same | Fig. S3 labels | yes |

Figure readings confirmed on the images: Figs. S5e,i and S6a,e are identical; S8d is labelled 0.92 µm with a histogram centred near 1.08; S11e is labelled 0.32 µm with a histogram centred near 0.43; Fig. 3j plots 0.73 µm at 40 °C, 1 min against 0.88 in S3g; S28 second bands near 487 and 555 nm; Fig. S24 small added peaks; Fig. 6e window 405–415 nm with 405 nm excitation (Methods); a nearly continuous emitting rim in Fig. 6d,f.

## 3. Quotations

All 49 claim texts were matched against the paper text with scripts/build_claims.py: 48 exactly. C-02 was not matched because of a hyphenated line break ("well-/defined"); checked by hand, verbatim. The five recorded source quotations match their sources.

## 4. Consistency

No verdict, severity or confidence differed between the blocks, Appendix A and claims.json (claims.json is built from the blocks). D-05 severity was changed in the block and in Appendix A together.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-09 | The values are labelled apparent; only their similarity is used | yes, in part | none; stays Major, because the quoted values and "comparable" must be weakened. A judgement: E_a is in neither abstract nor conclusion | — |
| D-02 | It is worded as a proposal ("We therefore propose") | partly | none; stays Major, because the introduction says "we elucidate the mechanism" | — |
| D-05 | The table may use another line cut or the whole map; the trend and model do not depend on one point | alternative line cut yes; weight no | severity lowered Major → Minor | Fig. 5c (deepening at 2, 11, 30 min), Fig. 3d–i (resumption), SI cavity model section (phenomenological). Correcting the 6 min depth leaves every conclusion standing |
| E-01 | Edges are exposed step edges too; holes are filled (Fig. 6f, S28) | yes | none; "confined" is not shown | — |
| E-02 | Aligned squares and (00l) peaks show epitaxy, as in [24] | yes | none | — |
| E-08 | The blue shift is Br alloying, as stated for PEA2PbI4−x | yes | none in verdict or severity; the names still need narrowing. Summary wording softened | — |
| E-10 | Fig. S25 and p. 22 report larger domains after repeated cycles | yes | none; headline claim, no series shown | — |
| F-01 | [24] covers three compositions and notes solubility limits, so extension was restricted | yes, strongest reading | none | — |
| F-02 | A ligand-free etchant is a new route | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-09 attributed the change in E_a to the 40 °C, 3 min value | The 1 min value (0.73 vs 0.88 µm) drives it; unweighted values and summary restated; basis figures completed | group_B, 06, claims.json | B-09 | no |
| 2 | D-05 rated Major although no conclusion depends on the value | Severity Minor; moved from section 3 to section 4; mechanism finding renumbered I-7 → I-6 | group_D, 06, claims.json | D-05 | no (severity only) |
| 3 | D-08 said Fig. 5c values fall more steeply | Rates from Fig. 5c given | group_D | D-08 | no |
| 4 | E-08 energy offsets 0.19, 0.26 eV; summary stated mixed-halide as fact | 0.18, 0.25 eV; "probably mixed-halide" | group_E, claims.json | E-08 | no |
| 5 | E-06 list of added peaks omitted one near 32.6° | Added | group_E, 06, claims.json | E-06 | no |
| 6 | E-01 wording: "continuous" rim; "S26a–e show iodine" | "nearly continuous"; S26e | group_E, 06 | E-01 | no |
| 7 | E-03: 375 nm in [24] not tied to what it excited | Stated for its emission spectra | group_E | E-03 | no |
| 8 | Appendix C said four references were read in depth, one of which was not read | Restated | 06 | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (Shi et al. 2020): whether it supports the {100} surface-energy statement (A-09, Cannot Evaluate).
