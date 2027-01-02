# Verification log

Done in a fresh context: yes
Web access: yes

Checked: record lookup on all entries with a DOI or arXiv identifier; recorded quotations matched against the downloaded source texts; claim texts matched against the paper; figure readings behind Major findings re-read from pages 13, 15, 16, 18, 20 and 22 (rendered at 300-600 dpi).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Levy Schreier et al., Physica E 76, 82 | full_text | error | misattributed | first author's name put in the record's form; status corrected |
| C-020 | Bernevig et al., Nature Physics (Ref. 11) | metadata | could not open | | stays unverified; E-03 is Partially Supported |
| C-023 | Samuelson et al., PRX (Ref. 36) | abstract | could not open (abstract does not describe the cited use) | | status changed to unverified; no claim rests on it |
| C-025 | Zhou et al., Nature (Ref. 64) | metadata | could not open | | unverified; no claim rests on it |
| C-027 | Su et al., arXiv:2406.17766 (Ref. 59) | metadata | could not open | | added (the review mentions its record title); unverified; no claim rests on it |

Valid: C-001 to C-010, C-012 to C-019, C-021, C-022, C-024, C-026 (22 sources). For C-001 to C-006, C-010 to C-013, C-016, C-019, C-021, C-022 and C-024 the quotation was found mechanically in the downloaded text; C-026 was checked by eye (line break). For C-007, C-008, C-009, C-014, C-015, C-017 and C-018 the abstract quotation recorded in Phase 4 was judged against the statement and not fetched again; no Major finding rests on them alone.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-2, C-08 (Fig. 1j at 2/3) | 1.30, 1.24, 1.18, 1.03 | 1.30, 1.22-1.23, 1.17, 1.02 | pixel positions against the axis frame | yes, within ±0.03 |
| C-08 share of the fall | about a quarter at 104 mK; under half at 51 mK | 0.22; 0.44 | (1.30-1.24)/0.27; (1.30-1.18)/0.27 | yes |
| I-1, C-07 (Rxx at 2/3, 12 mK) | 0.125 | about 0.125 | Figs. 1i, 3b | yes |
| I-1 (device 3, ED Fig. 9d) | new: about 1.25 | 1.25 | 12 mK curve, pixel position | added |
| D-02 block (Fig. 4d flanks) | 60-70 | 55-65 | log axis | no; corrected |
| I-3 (Fig. 4e) | 17, 14.5, 30 | same | read | yes |
| D-10 | 15% below; about 370 kΩ | 15%; 374 kΩ | (17-14.5)/17; 14.5 × 25.81 kΩ | yes |
| C-06, C-02 | 1.02; 6.3 mV; 3.2 mV, 310 V⁻¹ | 1.02; 6.33; 3.17, 316 | 9.7/9.5; 9.5×2/3; 9.5/3 | last rounded wrongly; corrected |
| B-07 | 309 nm, 50 nm | same | A = h/(eΔB); (309-210)/2 | yes |
| B-08 | 3.3 mV | 3.29 mV | e d/(ε0 εr A), d = 41 nm, εr = 3 | yes |
| A-02 | 12.58 nm | 12.58 nm | sqrt(2/(√3 × 0.73e12 cm⁻²)) | yes |
| B-09 | factor 2.2-2.3 | 2.21, 2.32 | 21/9.5; 22/9.5 | yes |

## 3. Quotations

All 42 claim texts were compared with the paper. 22 match the supplied text exactly; the rest differ only by extraction artefacts (subscripts such as CG, xy and bulk, fractions, line numbers) on a second, normalised comparison. D-08's text was shortened to the inference it judges.

## 4. Consistency

Before the edits, claims.json agreed with the blocks. After them it was rebuilt with build_claims.py, and the synthesis table was updated for B-01, B-09, C-08 and D-08. Appendix B was regenerated from citations.json (entries had been cut mid-word).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | V_CG leakage is small, and the line persists over a range of bulk filling wider than the offset | no | severity lowered (Major to Minor) | ED Fig. 3a (p. 18): ν = 1 features move about 0.005 in ν per volt; Methods p. 7-8; Fig. 3c (p. 15): same frequency over 0.63-0.69. A local filling of 2/3 was very probably sampled, so no conclusion needs narrowing on this account |
| C-07 | three probes give C = 1; the dip at 2/3 is stated as residual competition | partly | kept; dispersion evidence and device 3 added | — (ED Fig. 9d counts against the general statement) |
| C-08 | Hall bar is edge-sensitive; the antidot shows charge e up to 100 mK | partly | verdict lowered (Contradicted to Partially Supported); severity kept | Fig. 3e (p. 15) and p. 2: the Hall data alone do not contradict the antidot result; the narrower claim (charge-e charging to 100 mK, C = 1 near base temperature) stands |
| C-09 | edge equilibration cannot give charge e or a dispersion slope of 1 | partly | kept; ED Figs. 5b, 6b added in the review's answer, narrowing now rests on device and temperature coverage | — |
| D-05 | Chern number changes from 2/3 to 1, and the wording is "suggest" | partly | answered with evidence | — (two temperatures only; the abstract carries the claim) |
| D-08 | offered as a suggestion, with verification left to scanning probes; the anomaly is centred on 2/3 | partly | severity lowered (Major to Minor); claim text cut to the inference | p. 6: "it suggests", "Future scanning probe experiments may verify this picture"; the abstract does not state the driving force, so the other conclusions stand |
| D-09 | the body says "candidate" | yes, I-4 | none (abstract, p. 2 and closing paragraph drop the qualifier) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Device 3's non-quantized Rxy at 2/3 (ED Fig. 9d) was not used | added to summary, I-1 (with figure) and blocks | synthesis, group C | C-07, C-09 | no |
| 2 | B-01 severity did not weigh the small leakage or the filling sweep | Major to Minor | group B, synthesis | B-01 | no |
| 3 | B-09 judged Contradicted although half of it (edge versus centre dot) holds | Partially Supported | group B, synthesis | B-09 | yes |
| 4 | C-08 judged Contradicted although the antidot data are compatible with the claim | Partially Supported, Major | group C, synthesis | C-08 | yes |
| 5 | D-08 claim text mixed a supported premise with the inference judged; severity too high | text cut; Minor | registry, group D, synthesis | D-08 | no |
| 6 | Synthesis figure had no temperature legend | replaced fig1j.png with panels i and j; new caption | synthesis, figures | C-08 | no |
| 7 | Fig. 4d flank values and e/3 frequency | corrected | groups C, D | C-02, D-02 | no |
| 8 | Coexistence in C-024 not said to concern field-driven transitions | wording fixed | groups C, D, synthesis, citations | C-07, D-05, D-11 | no |
| 9 | "Localized holes give the same charge" attributed to C-005 | charge now stated as general reasoning | synthesis | D-09 | no |
| 10 | C-011 author form; C-023 marked confirmed; C-026 page range; Ref. 59 missing from table | fixed | citations, synthesis | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its erroneous form. The reference-triage line in 01 keeps the paper's printed form "Schreier", noted there as a record mismatch.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-020 (Ref. 11; part of E-03), C-023 (Ref. 36; reference check only), C-025 (Ref. 64; correction notice only), C-027 (Ref. 59; title note only).
