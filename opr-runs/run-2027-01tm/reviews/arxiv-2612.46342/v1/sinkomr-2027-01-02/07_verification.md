# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Ref. [29] of the paper (under review) | none | could not open | — | entry added (it was named in F-05 without one); marked unverified; no finding rests on it |

Valid: C-001 to C-011 (11 sources). Records looked up with `verify_citations.py`: 11 match. Quotations were matched against the downloaded arXiv texts; those of C-006, C-007, C-009 and C-011 are split by two-column extraction and were checked by hand. The texts behind the Critical and Major findings (C-001, C-002, C-003, C-004) were read at the passages used, and the published abstract of C-001 was read again through OpenAlex. Two quotations were replaced by clearer ones from the same sources (C-008, C-010); this is not a source error.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| G-03 | zone vertex 0.780 1/A | 0.780 | 4π/(3 × 5.3689) | yes |
| G-03 | edge corners 0.39 | 0.390 | 0.780 × cos 60°; Fig. 2(a) and Fig. 6(d) re-read | yes |
| G-03 | SS1 0.10 from K | 0.10 | 0.49 − 0.39 | yes |
| G-03 | SS3 about 0.24 | 0.24 | 0.63 − 0.39 | yes |
| G-03 | SS2 distance affected | not affected | Fig. 5(c): K at 0.78, consistent; 0.78 − 0.65 = 0.13 | no: corrected |
| C-02 | 22% of a kz period | 22% | 2π × 3/13.176 = 1.431; (5.88 − 5.56)/1.431 = 0.22 | yes |
| C-02 (added) | whole scan 38% | 38% | (6.05 − 5.50)/1.431 | added |
| G-02 | SS1, SS2 differ by 0.08 as plotted | 0.08 | 0.13 − 0.05 | yes |
| F-01 | humps −0.12, −0.26 eV | as stated | Fig. 7(d) | yes |

## 3. Quotations

All 35 claim texts were matched against `paper_flow.txt` with `build_claims.py --paper`: 34 exact; G-04 is split by a page break and the Fig. 8 caption, and was checked by hand as verbatim (Sec. IV). Quotations in the synthesis were compared by hand with the paper.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` before the corrections below. `claims.json` was rebuilt from the registry and blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 | SS2 is seen on a surface cleaved at 300 K and cooled | yes, in D-03 and I-1 | none | — |
| G-02 | the comparison with earlier work is stated to be "not absolute" (Sec. IV) | no | answered in G-02 and I-2; the conclusions ignore the caveat | — |
| G-07 | same as G-02 | no | answered with G-02 | — |
| A-03 | an introductory citation; no result depends on it | no | severity lowered, Major to Minor | Secs. III.D, III.E and Abstract: the SS2/SS3 comparison rests on the paper's own data; Sec. IV uses ref. [22] only as "could be linked to", so every conclusion stands once corrected |
| C-02 | the full plotted scan is wider than the orange box | partly | answered with evidence (38% of a period) | — |
| C-03 | "non zero" is a slip; Supp. II compares polarisations | yes | none; polarisation does not test kz | — |
| C-04 | Fig. 4(c) plots SS1 positions after the cycle; Figs. 4(e,g) keep a shoulder | no | answered in C-04 | — |
| D-01 | Supp. III compares light and polarisation | yes | none | — |
| D-02 | there is weight at EF at high temperature | partly | wording made precise (right-hand K) | — |
| E-02 | SS3 is lost irreversibly while bulk beta-prime recovers, so it is surface-sensitive | no | verdict lowered in strength, Unsupported to Partially Supported; severity stays Major | Sec. III.E, Fig. 6(c-f): a bulk state would be expected to return; a spot move is not excluded and no kz test is shown |
| E-06 | wording is "likely"; bulk band returns | yes | none | — |
| F-02 | the paper offers spin-orbit coupling as another origin and defers the question | no | severity lowered, Major to Minor | Sec. III.F (second model and "future experiments"); the Abstract and Sec. IV do not use the model, so every conclusion stands without it |
| G-01 | three features are plainly seen | yes | none | — |
| G-03 | SS2 is measured from a correctly placed K; the ordering SS1 < SS2 < SS3 survives | no | text corrected; severity stays, as the SS1 distance doubles and its contrast with SS2 nearly disappears | — |
| G-04 | Fig. S7 of ref. [19] and the journal supplement of ref. [20] may show the Co state | yes | added that Morali's main text shows a Co calculation | — |
| G-05 | the data are in the supplement | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-03 said a "supplementary calculation finds that band inversion survives"; the statement is in the Fig. 1 caption of the arXiv version and does not say that; the published abstract was said to name surface states as well as arcs | reworded | group_A, synthesis | A-03 | no |
| 2 | A-03 rated Major | Minor; moved to Section 4 | group_A, synthesis | A-03 | severity |
| 3 | Synthesis said no calculation is compared with the data; bulk DFT is overlaid | "no slab (surface-state) calculation" | synthesis | — | no |
| 4 | G-03 implied all distances are affected; SS2 uses a consistent K | limited to SS1 and SS3 | group_G, synthesis | G-03 | no |
| 5 | E-02 did not answer the irreversible loss with bulk-band recovery | Partially Supported | group_E, synthesis | E-02 | yes |
| 6 | E-06 gave termination patches as "tens of micrometres" citing two sources | the source's own figure (40-50 um2), one source | group_E | E-06 | no |
| 7 | F-02 rated Major | Minor; moved to Section 4 | group_F, synthesis | F-02 | severity |
| 8 | G-02 and I-2 omitted the caveat stated in Sec. IV | added and answered | group_G, synthesis | G-02, G-07 | no |
| 9 | C-02, C-04, D-02 lacked the authors' strongest reply or precision | added | group_C, group_D, synthesis | C-02, C-04, D-02 | no |
| 10 | I-1 ran together what Secs. III.D and III.F say about the 300 K cleave | reworded | synthesis | D-03 | no |
| 11 | Ref. [29] had no citations entry | C-012 added, unverified | citations, synthesis | F-05 | no |

Final sweep: no source was marked as an error; a search of the phase files for the corrected statements found no remaining use outside this log.

## 7. Outcome

Citation verification: partial, because C-012 is unverified; every source that a finding rests on (C-001 to C-011) is confirmed.
Sources still unverified and the statements that rest on them: C-012, ref. [29] of the paper; only the Cannot Evaluate verdict on F-05, which rests on its not being available.
