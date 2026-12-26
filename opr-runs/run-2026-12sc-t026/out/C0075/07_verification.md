# Verification log

Done in a fresh context: yes
Web access: yes (JACoW and SLAC hosts blocked by the network policy)

Mechanical checks: the record lookup gave 13 matches, 8 entries without a DOI or arXiv identifier and 1 not found (C-014: Crossref has no record of the JACoW DOI; the DOI, title and first author are printed on the opened paper). No mismatch. Recorded quotations were matched against the copies read (C-001, C-006, C-008, C-012, C-014, C-016 to C-018, C-023), by hand where line breaks defeated the match (C-019, with its published abstract), and against a fresh fetch of the abstract record (C-005, C-007, C-009). The context statements for C-001, C-012, C-014, C-018 and C-023 were spot-checked in the text. No Critical or Major finding and no Contradicted verdict rests on an outside source.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Emma et al., FEL2014, [48] | none | could not open | — | stays unverified, marked so |
| C-003 | Decker et al., IPAC2014, [49] | none | could not open | — | unverified; E-03 Cannot Evaluate |
| C-004 | Zhang, LCLS-II-TN-26-02, [64] | none | could not open | — | unverified |
| C-010 | Behrens et al. 2014, [35] | metadata | could not open | — | unverified; method named only |
| C-011 | Alsberg et al., SRF2025, [23] | none | could not open | — | unverified; B-02 Cannot Evaluate |
| C-013 | Zacarias et al., SRF2023, [21] | none | could not open | — | unverified; search summary labelled as such in B-04 |
| C-015 | Porter et al., SRF2023, [62] | metadata | could not open | — | unverified; B-06 Cannot Evaluate |
| C-021 | Decker et al., FEL2026, [63] | none | could not open | — | unverified; E-10 Cannot Evaluate |
| C-022 | Moeller et al. 2015, [31] | metadata | could not open | — | unverified; method named only |
| C-024 | unidentified paper seen as a search summary | none | error | other | statement removed from E-03 |

Valid: C-001, C-005, C-006, C-007, C-008, C-009, C-012, C-014, C-016, C-017, C-018, C-019, C-023 (13 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-06 (Contradicted) | 7,740 | 7,742 (7,738) | 929,000/120 (928,571/120) | yes |
| E-01, I-1 (Major) | 10% under the bound | 10% | (5 − 4.5)/5 | yes |
| E-08 slope | 3.8–3.9 | 3.90; 3.84 from the drawn line | 0.44×3.1/0.35; (4.9+5.15)/(1.28+1.34) | yes |
| E-08 linac-only share | 5% | 5.1% | (2×3.5/31)² | yes |
| E-08 upper bound | 27% | 27% | 0.03×75 pC×76 keV/pC = 171 keV = 4.6×10⁻⁵; (2×(3.5+4.6)/31)² | yes |
| E-11 | 1.6–2.3 times | 1.64–2.30 | √(3.5²+4.56²)/3.5; (3.5+4.56)/3.5 | yes |
| C-03 | 20.1 kW | 20.1 kW | 3.75 GeV×75 pC×71.4 kHz | yes |
| C-02 | 18.2 W | 18.2 W | 0.275 mJ×66.3 kHz | yes |
| C-04 | 200 eV | 200 eV | 950×3.75²/(3.9×(1+5.68²/2)) | yes |

## 3. Quotations

All 44 claim texts were matched against the paper's text: 41 exactly. B-03, C-04 (a table row) and E-08 (hyphenated "X-ray") were checked by hand and are verbatim. A-06's statement of where 120 Hz is printed was wrong (p.6); corrected.

## 4. Consistency

The 44 rows of the synthesis table agree with the scrutiny blocks and `claims.json` in tier, verdict, severity and confidence. Two claim ids were missing from `used_for` (D-01 in C-010, D-02 in C-022); added.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (I-1) | Fig. 5 is offered only as "an example" (p.6) of stability seen generally; a second record on the same facility gives 3.5×10⁻⁵; either is well inside the 1×10⁻⁴ design figure. | partly | answered with evidence: I-1 now addresses the "example" wording | — |

Re-rating on the rubric's tests alone: E-01 is a headline claim that stands only in narrower form (the two records), so Major. No passage of the paper supplies the frequency implied by "routinely". No severity or verdict changed.

The one Contradicted verdict (A-06) was also tested: 929 kHz (Table 1) over 120 Hz (Fig. 1 caption) is below 8,000, and no passage gives a lower predecessor rate. It stands, Minor.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-03 relied on a search summary of an unnamed paper | sentence removed; recorded as C-024, removed | group_E.md, citations.json | E-03 | no |
| 2 | A-06 gave p.6 as a place where 120 Hz is stated | changed to Fig. 1 caption (p.2) and p.5 | group_A.md, claims.json | A-06 | no |
| 3 | I-1 did not answer the "example" wording | one sentence added | 06_synthesis.md | E-01 | no |
| 4 | `used_for` incomplete; C-014 record note missing | added | citations.json | D-01, D-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-002 (design jitter and RF budget: B-03, E-01, E-03); C-003 (LCLS-NC jitter: E-03); C-004 (wakefield loss factor: E-08, E-11); C-011 (B-02); C-013 (in-tunnel Q0 remark: B-04); C-015 (B-06); C-021 (E-10); C-010 and C-022 (benchmarks named in the checklist, D-01, D-02). No Contradicted verdict or Critical severity rests on any of them.

## Commit history

The first commit on this branch is labelled "draft before Phase 7 verification". Phase 7 had already finished writing when it was made, so it holds the verified files. This note was added afterwards; no claim, verdict or source changed.
