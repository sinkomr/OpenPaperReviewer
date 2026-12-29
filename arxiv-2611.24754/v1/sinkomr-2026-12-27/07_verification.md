# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Sun et al. 2024 | full_text | error | other | The review said the source makes no trimer prediction. It computes clusters of three or more vacancies and finds deep states and weak transitions. Corrected in E-02, E-03, D-04, D-05 and the synthesis |

Valid: C-002, C-003, C-004, C-005, C-006 (5 sources). C-001 is valid as now described.

Not opened, record only: C-007 to C-013. C-011 to C-013 were added here: the scrutiny blocks named these sources without a table entry.

Records: all 13 identifiers match. C-003 now cites the published version, opened through Europe PMC; its quotation was replaced by the published wording. The C-006 quotation, earlier taken through a fetch agent, is verbatim in the full text. Figure images and the supplement of C-001 were not reached.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, I-1 | named states 0.04 to 0.10 eV above the edge | same | 1.09−1.05; 1.11−1.01 | yes |
| E-01, I-1 | other trimers 0.01 to 0.08 eV below | same | 1.01−1.00; 1.05−0.97 | yes |
| E-04 | monomer 0.27 and 0.54 eV below the edge | same | 1.01−0.74; 1.01−0.47 | yes |
| E-01 | edge about 0.25 V higher | 0.23 and 0.25 | 0.774−0.54; 0.522−0.27 | yes |
| C-04 | 1.14 and 1.88 eV | same | 2.15−1.01; 2.15−0.27 | yes |
| C-04 | two electrons give 1.18 and 1.58 eV | same | 2×0.59; 2×0.79 | yes |
| C-04, N(V), Fig. 4d | 2.15 and 1.0 | about 2.2 and 1.1 | read from the figure | corrected |
| B-01 | residuals up to 0.15 eV; spreads 0.68 and 0.82 eV | same | 0.94−1.09; 0.94−0.26; 1.09−0.27 | yes |
| B-06 | √3a spread 0.41 V | 0.42 V | 0.77−0.35 | corrected |
| D-03 | residuals up to 0.15 eV | same | 0.96−1.11 | yes |
| C-02 | 118 events in 300 s, 0.39 per s | same | 43+24+17+12+7+6+2+3+1+3 (Fig. S12c); 118/300 | yes |

## 3. Quotations

All 35 claim texts were matched against the paper text: 32 exact and 2 as words only. B-08, D-02 and A-05 (split by a figure) were checked by hand and are verbatim. Many page numbers in the registry and blocks were one page low; they were checked page by page against the PDF and corrected. Source quotations were matched against the opened texts.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table was updated for C-04 and E-07; no other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 | The named states are the highest measured, lie below the visible pristine onset, and DFT puts them nearest the edge | in part | answered with evidence; the wording "at least as shallow" for the other trimers removed. Verdict and severity kept: the paper's own edge values (p. 37, p. 39) put both states above the edge | — |
| D-04 | The state is localized, near the onset, and above the other trimers' highest states; the paper says only "points to" | in part | answered with evidence; Major kept, since "in the gap" is not shown | — |
| E-02 | "Predictions" means the general expectation of shallow states in complexes | no | answered with evidence; the finding is stronger, since [18] computes deep states for triads | — |
| E-03 | "Candidates" is a hedged word and no optical result is claimed | yes | answered with evidence (contrary calculation); Major kept | — |
| E-04 | Peaks and edge each carry about 0.02 V, so the separations follow | no | answered with evidence: the error is scatter only and two edge values differ by 0.04 V | — |
| C-04 | The premise is stated, and a separate DFT barrier agrees with it | in part | verdict raised from Unsupported to Partially Supported; severity lowered from Major to Minor | p. 8 states that electrons are taken to end in the conduction band; Fig. 4e and Supplementary Note 3 give 1.19 and 1.15 eV. The rotation and hollow-path conclusions rest on these and Fig. 4a,b, and no abstract or Summary statement uses 1.14 eV. An expert could weigh this differently |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Source [18] described as silent on trimers | Its contrary calculation and g2(0) = 1 added | group_D, group_E, ref_18, citations, synthesis | E-02, E-03, D-04, D-05 | no |
| 2 | "Other trimers at least as shallow" ignored that the named states are higher in energy whatever the edge | Reworded, with the authors' reply stated | group_E, synthesis | E-01 | no |
| 3 | C-04 rated Unsupported, Major | Partially Supported, Minor; I-3 moved to minor points | group_C, synthesis | C-04, C-06 | yes |
| 4 | E-07 faulted a statement that [18] establishes and that [20] reports | Supported | group_E, ref_20, synthesis | E-07 | yes |
| 5 | [20] cited and read as a preprint | Published version cited and read | citations, ref_20, synthesis | E-07, E-08 | with 4 |
| 6 | Page numbers one low; two numerical slips | Corrected | registry, groups A to E, extraction, checklist | several | no |
| 7 | Three cited sources missing from the table; fetch-agent access notes out of date | Added; notes updated | citations, ref_35, synthesis | A-05, B-05, E-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them:

- C-007, C-008 (Stipe et al.): the origin of the noise-analysis method in C-04. The C-04 finding rests on the paper's own data.
- C-009 ([33]): the literature half of the barrier agreement, C-06.
- C-010: the data-identifier benchmark in the methods section.
- C-011, C-012, C-013: named as not opened in B-05, A-05 and E-07. No finding rests on them.
