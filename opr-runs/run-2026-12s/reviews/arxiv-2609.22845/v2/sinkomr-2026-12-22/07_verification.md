# Verification log

Done in a fresh context: yes
Web access: yes (limited: some publisher and repository hosts were not reachable)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Kumar et al. (2023) | full_text (arXiv v1) | error | other | quotation said "(MOS) structure", source says "(MOS) capacitor"; fixed; oxide thickness corrected to 48-56 nm; status corrected |
| C-006 | Ousdal et al. (2026) | metadata | could not open | - | stays unverified; only F-07 (Minor, Low) uses it |

Valid: C-001, C-002, C-007 (quotations matched against the preprint text), C-005 (3 sources at full text, 1 at abstract level). C-005's page could not be reopened; a second search summary reports the same statement. Record lookups matched for C-001, C-002, C-004, C-005, C-006 and, on a repeat after an HTTP 429, C-007.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-04, F-05 | 2.5 mT | 2.50 mT | 70 MHz / 28 MHz per mT | yes |
| F-04, I-2 | 0.29 µeV | 0.29 µeV | 2 x 5.79e-5 eV/T x 2.5e-3 T | yes |
| F-04 | mixing 3e-6 | 2.9e-6 | 0.29e-6 eV / 0.1 eV | yes |
| C-02, I-3 | 14 MHz per mT | 13.9 | (28.02 - 0.14)/2 | yes |
| F-01 | 3.5 nm | 3.5 nm | 1708^2 x 0.0015 / 1239.84 | yes |
| F-02 | 1708 nm | 1707.8 nm | 1239.84 / 0.726 | yes |
| F-01 | 1707.9 nm bump "a quarter" of main peak; smaller than 1709.9 and 1712.6 | ratio 0.28; smaller than 1709.9 and 1710.5, larger than 1712.6 | Fig. 4C heights 143, 513, 292, 157, 126 (pixels) | no, fixed |
| D-01, D-02 | Ni/Pd 2 to 4 times below Ti/Al | 1.6 to 4 | Fig. 3C at 0.04 µm: 1.54/0.38 = 4.0; at 0.5 µm: 1.26/0.78 = 1.6 | no, fixed |
| D-03 | 2.45 | 2.45 | 0.93 / 0.38 | yes |
| D-04 | about 3 | 3.2 | 1.535 / 0.483 at 0.15 µm | yes |
| F-05 | 0.65 mT | 0.64 mT | 18 MHz / 28 | yes |
| E-03 | low-density Pd bright range exceeds Ti, Al | yes | 0.77 - 0.10 = 0.67 µm against 0.46 and 0.065 | new |

## 3. Quotations

All 39 claim texts were matched mechanically against the paper's text: 36 exact, 2 as words only (B-06, E-02), 1 not found (B-01, line-break hyphenation of "Ti- and Al-"). The three were read on the page renders and are verbatim. E-03 was verbatim but cut before its restriction to Pd (see below).

## 4. Consistency

No claim differed between block, synthesis table and `claims.json` before the corrections. `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | no PL means no usable spin signal | no | answered in B-04: spin properties are still untested; Major kept | - |
| B-07 | emission is plainly quenched under Ni | partly | split into B-07 (spin state, Critical) and B-09 (emission, Partially Supported, Major), as the rubric requires when one part holds | Fig. 1E, Fig. 3C |
| C-02 | muonium lost at 110 nm under Ni, present in controls | yes | none | - |
| C-06 | Al is non-magnetic; omission disclosed; Al compared optically | partly | answered; Major kept (headline rule) | - |
| D-01 | "quenched" means against Ti and Al | yes | verdict kept: even so not "almost completely" | - |
| D-02 | suppression within the Ni profile and against Ti/Al | partly | answered; kept | - |
| D-05 | reduction means dip depth within each profile, as in the preceding sentence | no | verdict Contradicted to Partially Supported; severity Major to Minor (wording needs a reference, conclusions stand) | Results p. 4, 2.5-fold rise sentence, and Fig. 3C: Ni dip 0.55, Pd 0.34, Pd maximum deeper |
| E-02 | high-density case darkens Pd to about 0.4 µm; claim is only the initial dip | no | verdict Unsupported to Partially Supported; Major kept | Fig. S10A: supports a qualitative dip only |
| E-03 | the sentence concerns Pd only | no (review judged it against Al and Ni) | quote extended; re-judged; Contradicted to Partially Supported; Major kept | Results p. 7, "under Pd contacts as compared to Ti and Al"; Fig. S10A holds, Fig. 4B does not |
| E-04 | interface Ni is darker than Pd despite lower barrier | no | answered; verdict kept; added that Fig. S10A darkens Ni | - |
| F-01 | laser duplicate gives visibility; line matches literature | yes | kept; added reference-trace peak at 1707.8 nm | - |
| F-02 (was Major) | the sentence states only the location | no | verdict Partially Supported to Supported; severity removed | Results p. 7; C-001 gives 0.726 eV. Absorption versus emission is carried by F-01 and F-03 |
| F-03 | doublet line plus stray field | yes | none | - |
| F-04 | "eigenstate mixing" of sublevels is real for transverse fields | partly | verdict Contradicted to Partially Supported; Critical kept (the narrower form gives the headline mechanism F-05 no support) | Discussion p. 7: the sentence itself names eigenstate mixing only; a transverse field does mix quartet sublevels |
| F-05 | stated as "likely", mechanism left to future work | no | answered: title, abstract and conclusion ignore the caveat; Critical kept | - |
| G-01 | contacts demonstrably change emission | yes | none | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-03 quote cut before "under Pd contacts"; judged against Al and Ni | full sentence; re-judged | registry, group_E, synthesis, methods | E-03 | yes |
| 2 | E-02, E-04, F-05 and the synthesis ignored the high-density simulation where it favours either side | added | group_E, group_F, synthesis | E-02, E-04, F-05 | E-02 yes |
| 3 | D-05 ignored the within-profile reading | re-judged | group_D, synthesis | D-05 | yes |
| 4 | F-02 faulted for something the claim does not say | Supported | group_F, ref_32, synthesis, methods | F-02 | yes |
| 5 | F-04 judged Contradicted although sublevel mixing is correct | Partially Supported | group_F, ref_S1, synthesis | F-04 | yes |
| 6 | B-07 joined two statements with different support | split, B-09 added | registry, group_B, group_G, synthesis | B-07, B-09, G-01 | new claim |
| 7 | Fig. 4C peak comparison wrong (1712.6 nm) | 1710.5 nm; reference peak noted | group_F, synthesis | F-01 | no |
| 8 | Ratio "2 to 4" | 1.6 to 4 | group_D, synthesis | D-01, D-02 | no |
| 9 | C-004 quotation and oxide thickness | fixed | citations, ref_29, group_C | C-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (Ref. [33]), used only in F-07, which rests on the paper's own argument.
