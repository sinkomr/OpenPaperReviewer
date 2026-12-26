# Verification log

Done in a fresh context: yes
Web access: yes (the vendor host universal-robots.com was refused by the network proxy)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Universal Robots, UR16e fact sheet | none | could not open (HTTP 403 at the proxy) | — | entry added; unverified; A-04 stays Cannot Evaluate |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). Each recorded quotation was found mechanically in the fetched copy. C-001 and C-002 were re-read in full with their figures; C-003 and C-004 were re-read at the passages used; C-005 to C-007 were checked at the quoted passages.

Record lookup: C-004 matches. C-001 to C-003 and C-005 to C-007 are "not found" in the registry the script queries; all six DOIs resolve at doi.org/api/handles and the copies carry the DOI (registry coverage, not an error).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, I-3: Fig. 4 of C-001, radiation at 11.4 MV/m, before/after | 0.6 / 5 mGy/h | 0.6 / 5 | log-axis positions on the crop, about 66 px per decade from 1 mGy/h | yes |
| B-03: same at 10 MV/m | 0.04 / 0.3 (dropped from the block when rewritten) | 0.04 / 0.3 | as above | yes |
| B-03, I-3: Q0 at 11.4 MV/m | 1.6e10 / 1.3e10 | 1.6e10 / 1.3e10 | about 132 px per decade from 1e10 | yes |
| B-03, I-3: radiation near 13.7 MV/m | not stated before | about 6 / 6 mGy/h | as above | added |
| B-03: C-002 radiation at 11.4 MV/m | 0.7, 0.07 mSv | 0.7, 0.07 | text and Fig. 3 | yes |
| C-02 | about half | 47 % or 50 % | 9/19; (9+3)/(19+5) = 12/24 | yes |
| D-02 | clocking within 0.1–0.2 degrees | 0.11–0.23 degrees | atan(0.2 mm / 100 mm), atan(0.2 mm / 50 mm) | yes, approximately |
| A-04, Methods Topic 3 | 28 %, 5.5 % | 27.5 %, 5.5 % | 5.5/20; 5.5/100 | yes |
| C-02, Table 2 total | 19 | 19 | 5+3+9+2 | yes |

## 3. Quotations

All 32 claim texts were compared with the paper's text: 31 matched exactly. B-01 did not match because the extraction drops the hyphen of "high-power" at a line break; checked by hand, it is verbatim and on p.2. Other double-quoted strings in the phase files were matched mechanically; those not found are source titles, the listing comment, an elided quotation or headings.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after the repairs; `claims.json` was built from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-04 (Critical) | Duration or detection statistics are the "metrics"; the finding concerns only an announcement | partly | none to verdict or severity (a headline abstract claim that does not stand is Critical by rule); synthesis now says no other result depends on it | — |
| E-03 (Major) | Bellows tooling was developed (p.2) and Table 1 gives torque accuracy; deleting the phrase repairs it | partly | none: it is part of the abstract's headline description of the work, which must be narrowed, and no passage describes torque control | — |
| E-02 (Major) | A conference paper is brief; coupler steps are detailed | yes | none | — |
| B-03 (Major) | The sentence is about later installations, not the cavity in C-001 Fig. 4; C-002 reports comparable radiation for one cavity; C-001 reports no significant contamination | no | verdict and severity kept, reasoning rewritten: still no data for the later installations, and this is the paper's only performance result for them | — |
| C-04 (Major) | The title says "at Fermilab" | no | verdict and severity kept (the Conclusion sentence is unscoped; a headline claim that holds only narrower is Major); narrower statement and I-4 corrected | — |
| D-02 (Major) | The claim is that a system "has been developed", which the pipeline and figures show; it states no accuracy | no | verdict raised to Supported, severity removed; the missing accuracy and success rate kept as a note | pp.3–4 (pipeline and hardware), Fig. 7, p.4 "Extension to Other Cavity Types" and Fig. 8: these establish development, which is all the sentence asserts |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-03's main counter-evidence (C-001 Fig. 4) is for the first installation, while the sentence concerns the later ones | block, I-3, caption, §6, open question, ref note rewritten | group_B, 06, ref_14 | B-03 | no |
| 2 | Omitted: C-002 reports cavity 2 comparable between its two tests; the radiation series converge near 13.7 MV/m | added | group_B, 06, 05, ref_15, citations.json | B-03 | no |
| 3 | D-02 judged against accuracy claims the sentence does not make | Supported; I-5 removed, gap moved to §4 | group_D, 05, 06, claims.json | D-02 | yes: Partially Supported / Major to Supported |
| 4 | C-04 and I-4 did not note that the title scopes "first" to Fermilab | scope stated; C-004's CEA coupler remark added | group_C, 06, citations.json | C-04 | no |
| 5 | Vendor data sheet mentioned as unreached but had no citation entry | C-008 added | citations.json, 06 | A-04 | no |
| 6 | D-01 described two unread model papers from recall | reworded to what the paper says | group_D | D-01 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (UR16e fact sheet): the Table 1 force and torque accuracies and speed condition are unchecked (A-04, Cannot Evaluate). No Critical or Major finding rests on it.
