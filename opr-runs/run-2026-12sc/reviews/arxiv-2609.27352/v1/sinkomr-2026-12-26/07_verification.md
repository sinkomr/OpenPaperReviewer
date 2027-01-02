# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | H.-S. Lee et al., New J. Phys. 10, 063003 (2008) | full_text | error | misattributed | author order corrected; criticism of the paper's reference [20] dropped |
| C-016 | Carter et al., Solid State Commun. 39, 41 (1981) | metadata | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001 to C-007, C-009 to C-015 (14 sources). Records matched by lookup: 16 of 16. Quotations were matched against downloaded text for C-001 to C-003, C-005 to C-007, C-011, C-012 and C-014, against the published abstract (OpenAlex) for C-004, C-008 to C-010 and C-015, and against the PubMed Central page for C-013. The C-001 quotation did not cover the Ta-Te temperature it is used for; it was replaced by one from the same text that does. The publisher full text of [12] (C-004) was tried once more and the host is blocked here; it stays abstract only.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, B-02 rms (T) | 0.06/0.22; 0.11/0.23; 0.18/0.35 | same | reviewer's fit script rerun on its digitized points; points checked by eye against Fig. 3b | yes |
| C-02 rms, fixed endpoints | Tinkham 0.22, Eq. 3 0.28, GL 0.45 T | 0.221, 0.284, 0.447 | same script; Eq. 3 form checked against the page image | yes |
| C-02 at 0° and 80° | 3.11 vs 2.25; 6.72 vs 5.94 T | same | Fig. 3b | yes |
| C-05 | 0.53 and 0.33 | same | (3.11−2.03)/2.03; (8.24−6.19)/6.19 | yes |
| C-09 | 1.33, 1.36, ≈1.4; 9.6 T | same | 8.24/6.19; 8.42/6.19; 8.7/6.18; 1.55×6.18 | yes |
| E-01 | printed coefficient gives slope 0.041 | 0.041; 0.998 with 2/π² | numerical solution; Eq. 5 read on the page image | yes |
| E-03 | w = 0.99 at limit; max enhancement 1.21 | 1.203 (w = 0.99), 1.213 (w = 1); rms 0.038 vs 0.033 T | numerical solution with slope 5.56 T/K | yes |
| D-02 | 12.8 nm, 4.07 nm | same | √(Φ0/2π·2.0 T); Φ0/(2π ξab·6.3 T) | yes |
| D-03 | ≈2.5 | 2.46-2.51 | 6.17/2.51; 6.3/2.51 | yes |
| D-04 | Maki α 2.9 and 1.0 | 2.93, 1.02 | 0.5275×5.56; 0.5275×1.92 | yes |

## 3. Quotations

The claim check matched 31 of 39 claim texts exactly. B-05, C-01, C-06, D-02, E-04, F-01, F-02 and F-03 were not matched (line breaks, hyphenation, symbols) and were compared by hand with the text and page images; all are verbatim apart from that typography.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` was found before the changes below. After them, `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Wall grains are single-crystalline (Supplement); R(T) resembles other Ta-Te quasicrystals; c axis shown by the GL fit | partly | answered with evidence (no diffraction of the measured grain); Major kept | — |
| C-02 | Extrapolation is disclosed and the curve tracks the points | partly | answered with evidence: abstract omits it, and Eq. 3 adds nothing beyond Tinkham; Major kept | — |
| C-07 | In-plane current dependence is a known sheath signature | yes | none; Major kept | — |
| C-06 | Large cleaved ab faces and parallel field favour a sheath there | partly | none; Major kept (side faces and surface controls not addressed) | — |
| C-04 | Worded "suggest", and the paper says the out-of-plane origin needs further study | no | severity lowered Major to Minor | Sec. IV, "Further local structural and spectroscopic studies will be required to clarify the origin of the two-step transition"; no headline claim depends on C-04 |
| C-05 | The sentence is about the shape: broad in-plane, two-step out of plane | partly | verdict raised to Supported (was Partially Supported, Major) | Sec. III and Figs. 3a, 4; the inference to ab faces is judged under C-06 and C-07 |
| C-09 | Resistive fields need not be thermodynamic; the paper's own reference [19] reports about 1.4 in-plane | no | verdict Unsupported to Partially Supported; severity Major to Minor | Sec. IV, "resistively defined critical fields do not necessarily coincide with the thermodynamic Hc2 and Hc3"; the claim is only non-contradiction |
| E-03 | Only "may contribute" is claimed, as "a possible origin" | no | verdict Partially Supported to Supported; severity Major to none; the limits stay in the block and in synthesis section 4 | Abstract and Sec. IV, "A possible origin of the upward deviation"; a stated possibility survives the lack of a model comparison |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review faulted the paper for listing H.-S. Lee first in [20]; the article itself does | Criticism removed; C-008 corrected, now read in full | 01, 06, citations.json | C-10 | no |
| 2 | C-09 described low measured ratios as coming from imperfect surfaces and omitted that [19] reports about 1.4 in-plane for MgB2 itself | Reasoning rewritten and re-judged | 03 C, 04 ref_19 and ref_25, 06, claims.json | C-09, C-07 | yes |
| 3 | C-05 and E-03 judged more than the sentences claim; C-04 rated above the paper's own caveat | Re-judged as in section 5; issues I-3 and I-4 moved to section 4 | 03 C and E, 06, claims.json | C-04, C-05, E-03 | yes |
| 4 | Methods note attributed standard practice to sources that do not prescribe it; wrong angle gaps (36-49°, 51-64°) | Marked as judgement or reworded; gap is 36-79° | 05 | C-02 | no |
| 5 | Unconfirmed remark that Fig. S1b shows a grain with more than one piece | Removed | 03 A | A-01 | no |
| 6 | C-001 quotation did not support its use | Replaced | citations.json | A-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-016 (Carter et al., [18]), the source of the model in E-02 and E-03; the review checked the printed equations on their own terms and no verdict rests on the source. The Maki relation used in D-04 is recalled, not opened.
