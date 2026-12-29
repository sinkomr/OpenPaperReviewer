# Verification log

Done in a fresh context: yes
Web access: yes (record lookups by verify_citations.py; sources read from the copies downloaded in this run)

## 1. Sources

No source has the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources).

Each recorded quotation was matched mechanically against the text of the downloaded copy (all six found). `verify_citations.py`: four records match; C-004 and C-005 were reported as year mismatches only because the reference text gave no year, now added (2021, 2019). The C-002 title is returned by Crossref as MathML and was compared by eye. C-005's quotation was extended to include the 1.8% figure the review uses. C-002 was reread for the inverted star term and dimerization (D-07). The 34 record checks of the paper's own references (Phase 1) were not repeated.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, I-1, Topic 2 | well-depth spread 0.22, 0.62, 2.2 GHz at 0.1, 0.3, 1% | 0.222, 0.618, 2.195 (and 20, 57, 140 MHz mode spread) | disorder.py rerun | yes |
| B-04, I-2 | 4.83 GHz against about 4.4 at −33.9 µT | 4.378 GHz | ED rerun, R = 5, Φ/Φ0 = −0.3942; −33.9/28.7/3 = −0.394; 0.45/4.83 = 9% | yes |
| B-06 | solvable by sparse diagonalization | levels 4.4162, 5.3356 GHz reproduced in 89 s on 4 cores | ED rerun | yes |
| B-07 | NN points up to about 0.2 GHz above exact | top points about 5.75 GHz, exact maximum 5.56 | Fig. 3d re-read at 400 dpi; edB.log | yes |
| C-06 | three groups at −0.32 | 5.23, 5.26, 5.30 GHz | edA.log | yes |
| C-05 | below-CGS doublet close to 38 MHz ground splitting | the transition that would give it (0→2, 4.416 GHz) is parity forbidden | ED rerun: strong lines 1→2 and 0→3 only | comparison misleading; corrected |
| C-05, C-08 | Fig. 4a lines 5.289–5.401 GHz | 5.288, 5.311, 5.390, 5.401 | Fig. 4a re-read; span 0.11 GHz | yes |
| C-04 | data do not distinguish "few-percent-broken" symmetry | 2% gives 273 MHz mode spread against a 112 MHz quadruplet | disorder.py | no; corrected to percent level |
| A-03 | 3(√3−1)EJ | −3EJ and −3√3 EJ | by hand from Eq. 1 | yes |
| A-05 | largest departure about 6% | 27.00/25.5 = 1.059 | Eq. S2 | yes |
| B-01 | 86/3 = 28.7 µT; 7% | 28.67; 86/80 = 1.075 | arithmetic | yes |
| C-10 | 0.003 and 0.02 per local minimum | 0.0033, 0.021 | exp(−4.5/1.04), exp(−3.2/1.04), normalized | yes |
| C-12 | labels of Figs. S5c, S5d exchanged in text | S5c (diamond) two lines, S5d (triangle) three | Fig. S5 viewed | yes |

The harmonic-code and NN-VMC comparisons at other fluxes were taken from the logs, not rerun.

## 3. Quotations

All 35 claim texts were matched by build_claims.py: 33 exact. C-01 and C-04 were checked by hand (split across a page or column break) and are verbatim. Quoted phrases used in the defence pass were matched against the paper text; "appropriately connected lattice" is split by the column layout on p. 2 and was checked by hand.

## 4. Consistency

No disagreement between blocks and synthesis table before this phase's changes; claims.json was rebuilt from the registry and blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 (Major) | Results already say "qualitative" and note discrepancies; one fitted parameter predicts the flux dependence | partly | answered with evidence; kept (headline abstract claim drops the qualifier) | — |
| C-04 (Major) | claims form of V and compatibility, not exactness; D-05 is supported | partly | narrowed statement corrected ("few percent" to percent level); kept | — |
| D-04 (Major) | all 4 + 2 line families appear within 0.11 GHz, so junction spread is about 1% or less | no | answered with evidence; kept (1% still offsets wells by about 2 GHz; Discussion says "exact") | — |
| C-06 (Major) | disorder localizes the states, so one line per well; exceptions are stated | no | severity lowered to Minor | Results p. 5 ("Higher-lying bands depart from expected multiplicities…") and Sec. SIV E; low-band counts 4 and 2 stand |
| C-09 (Major) | Discussion says only "additional evidence"; no count at CGS is stated; abstract does not use the count | partly | headline removed; severity lowered to Minor | Discussion p. 6 and Results p. 5; six minima rest on the potential (D-05), so the conclusions stand |
| D-03 (Major) | preceding sentences tie the merging to Z3 clock variables; not a conclusion | no | severity lowered to Minor | Results p. 6 ("it is a consequence of gauge phases being the Z3 clock variables"); D-02 stands |
| D-07 (Major) | hedged outlook naming inter-vertex couplings and an appropriately connected lattice, citing [15] | partly | severity lowered to Minor | Introduction p. 2 and Discussion p. 6; no result depends on the outlook |

Contradicted verdicts: A-01's reply (the sentence is scoped by the circuit-QED context, and p. 2 itself reports the earlier crossbars) was accepted: verdict changed to Partially Supported. B-06 stays Contradicted: the statement is made about this five-variable problem, which the review solved by sparse diagonalization.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-01 judged on wording stripped of its circuit-QED context | Partially Supported, Medium | group_A, synthesis, ref_30, claims.json | A-01 | yes |
| 2 | Parity-forbidden splitting compared with observed doublet | comparison removed, limit stated | group_C, synthesis | C-05, C-08 | no |
| 3 | "few-percent" asymmetry not excluded contradicted the review's own numbers; junction spread bound from line span not mentioned | restated | group_C, group_D, 05_methods, synthesis | C-04, D-04 | no |
| 4 | Severities and one headline flag after the defence pass | C-06, C-09, D-03, D-07 to Minor; C-09 not headline; C-06 confidence Medium | group_C, group_D, registry, synthesis, claims.json | C-06, C-09, D-03, D-07 | no |
| 5 | Main problems listed five issues | now two (I-1, I-2); others moved to minor points; section 8 references updated | synthesis | — | no |
| 6 | Citation years and one quotation incomplete | added | citations.json | — | no |

Final sweep: no source is marked as an error, so none is in use as one.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Sources were read as preprints where a published version exists.
