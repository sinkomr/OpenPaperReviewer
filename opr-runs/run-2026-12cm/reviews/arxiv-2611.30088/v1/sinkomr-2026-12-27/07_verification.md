# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Nine sources cited in phases 1 to 6; all have entries. Records looked up with `verify_citations.py` (9 match) and OpenAlex (none flagged retracted). Quotations of C-001, C-002, C-003 and C-005 found in the downloaded preprints; those of C-004, C-006 to C-009 found in the OpenAlex abstracts (C-004 differs only in TeX markup).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Takegami et al. [24] | abstract | could not open (full text) | — | stays unverified; the abstract does not give the 1.5 eV peak; no finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009 (8 sources). No citation was misattributed or nonexistent. One description of C-002 was wrong (functional; correction 1).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, 05_methods: Fig. 4 fit table | rms/max, widths, shifts | identical | `fit.py` re-run; output identical to the earlier log | yes |
| 05_methods: model reproduces 50 and 250 meV curves | rms 1.2, 7 px | 1.2, 7.0 (`check.py`); 0.8, 2.2 with an independent colour extraction | | yes |
| D-01, I-1: Fig. 3(b) offsets | 5, 12, 20, 28 meV | 4, 12, 20, 29 | mean of three intensity levels (`f3b.py`); two upper levels of its output are contaminated by the FD-divided curves and were not used | yes |
| I-1: offset as evidence of a shift | 28 meV | 13–18 meV beyond the paper's model | equal-intensity positions on Fig. 4: data − model DOS 20–37 meV; 150 meV + FD model − model DOS 6–24 meV | incomplete; corrected |
| D-05: shift range | 15–35 meV | 14–47 meV across fits with a shift | fit table | no; corrected to 15–45 |
| B-04: orbital heights | 3z2-r2 as tall as t2g | peak heights yes; mean heights 0.35–0.65 eV similar for 3z2-r2, dxy, dxz,yz | digitised Fig. 2; t2g sum ≥ 2 × 3z2-r2 (occlusion makes this rough) | peak statement yes; its inference no |
| C-02: peak positions | 0.46, 0.58, 0.74; data 0.51 | 0.455, 0.575, 0.74; 0.51; guide line 0.55 | pixel positions, Fig. 1 | yes |
| C-02: eV of U per 0.1 eV | 0.7 | 0.71 | 0.1 / ((0.74 − 0.46)/2) | yes |
| D-03: gold width at 300 K | 233 meV | 232.7 | 9 × 25.85 | yes |
| D-05: slope | 0.1 meV/K | 0.097 | 28 / 290 | yes |

## 3. Quotations

All 24 claim texts matched against `paper_plain.txt`: 20 exact, 3 on words only (A-04, B-01, B-06: symbols), 1 not found (B-07), which is verbatim apart from the line-break hyphen in "nonbonding" (the registry writes "non-bonding"; Cosmetic extraction difference, left as is). Quotations used in the Major findings were read against the text.

## 4. Consistency

No mismatch between blocks and the synthesis table before this phase's changes. `claims.json` was built from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 | The raw offset is what a 300 K Fermi factor and broadening produce, and the model includes both | no | answered with evidence: 13–18 meV remains; wording corrected; severity Major kept | — |
| B-04 | The claim says "hybridized with O 2p", and among Ni d the broad t2g curves outweigh the narrow 3z2-r2 spikes | no | verdict raised to Supported (Major removed) | p.5 and Fig. 2: O p is named in the claim; t2g is the largest Ni d share, so the sentence holds as a model-based assignment |
| C-02 | p.4 already says 3 ±1 eV, the abstract says "estimation", and Fig. 1's guide line matches U = 3 | no | answered with evidence; severity Major kept because the summary drops the qualifiers and alignment and magnetic state are not treated; confidence High to Medium | — |
| C-03 | [9] shows its result survives cRPA parameters | no | answered: this concerns [9]'s own model, not the DFT+U value; Major kept | — |
| C-04 | The sentence says "overall", and the paper itself states that DFT fails near EF | partly | severity lowered to Minor | p.4 (DFT fails near EF) and p.6 ("In contrast, Sr3252 is experimentally non-metallic…"): the limit is stated, so no conclusion changes |
| C-05 | A deeper 3z2-r2 level indicates a fuller orbital | no | answered in the block; Major kept | — |
| D-06 | It is a "might" sentence and the paper says the data are limited | partly | severity lowered to Minor | p.7, "might suggest" and "limited data … make it difficult to further discuss the origin": no measured result rests on it |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Bands of [9] described as PBE | PBEsol | group_C, ref_9 | C-04 | no |
| 2 | Raw 28 meV offset presented without the part the paper's model already produces | stated; remainder 13–18 meV | group_D, 05_methods, synthesis | D-05 | no |
| 3 | Shift range 15–35 meV narrower than the fits | 15–45 meV | group_D | D-05 | no |
| 4 | Figure caption did not say it shows the wider-window fit with residuals left | caption completed | synthesis | D-05 | no |
| 5 | B-04 rested on peak heights | block rewritten | group_B, synthesis | B-04 | yes: Partially Supported (Major) to Supported |
| 6 | B-03 omitted the 0.55 eV guide line | added; confidence Medium | group_B, synthesis | B-03 | no |
| 7 | C-02 omitted what the paper states and the guide line | added; confidence Medium | group_C, synthesis | C-02 | no |
| 8 | Severity of C-04 and D-06 | Major to Minor; moved to minor points; Major findings renumbered | group_C, group_D, synthesis | C-04, D-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (ref. [24]); only the statement that the 1.5 eV value could not be checked (synthesis, References; ref_24).
