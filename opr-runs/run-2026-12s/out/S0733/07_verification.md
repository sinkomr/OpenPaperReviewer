# Verification log

Done in a fresh context: yes
Web access: yes (records looked up by script; sources read from the arXiv copies)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | ref. 31 (Cavanagh) | full_text | error | unsupported | the review said it gives an in-plane d-vector only in a limit; its main text gives in-plane d to leading order. Statement corrected, D-11 redone |
| C-012 to C-017 | refs. 12, 16, 21, 24, 27, 28 | none | could not open (not attempted) | - | entries added as unverified |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-010, C-011 (10 sources). C-010 (ref. 32) and C-011 (ref. 18) were relied on without an entry; added and confirmed.

The record script reports "year" mismatches for C-001, C-004, C-005 and C-006: the references give the journal year and the arXiv record the preprint year. Authors and titles agree.

C-008: the value Hc = 31 mT, which the paper attributes to ref. 4, was not found in its arXiv text. The review no longer cites C-008 for it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, D-05, Fig. 3B readings | -0.078, -0.072, -0.045, +0.012, +0.009% | same | read from the page at 400 dpi | yes |
| Fig. 3A readings | 10±3 mT (6 T), 1±2 mT (8 T) | same | read | yes |
| C-03, K(As1) at 8 T | 2.036 (0.6 K), 2.021 (0.055 K) | same | read from the embedded panel image | yes |
| C-03, "drop across TSC" | 0.015% mostly around TSC | flat below TSC | 2.019, 2.019, 2.020, 2.021 at 0.2, 0.15, 0.1, 0.055 K | no; corrected |
| C-03, slope fits | 0.027-0.034 %/K | 0.029-0.037 %/K, Delta K +0.001 to +0.005% | weighted fits, lower bounds 0.2-0.4 K; -0.015 + 0.54 x slope | about; updated |
| C-02 | about -0.08, -0.07% | -0.084, -0.068% | -0.146+0.062; -0.102+0.034 | yes |
| D-02, D-04 | 3.9 T, 4.0 T | 3.85, 4.0 T | chi = 5585 x dK / 15500; V = 54.4 cm3; Hc/sqrt(4 pi chi/V) | yes |
| D-02 range | 3.3-4.8 T | 3.32-4.76 T | 3.85 x sqrt(0.078/(0.078±0.027)) | yes |
| Topic 4, 4.5 T centroid | 0.18 MHz, 0.07 MHz low | 0.185 MHz, 0.07 MHz | arrows 0.094, 0.276; normal line 0.256 | yes |
| Topic 4, 1.2 T offset | 0.02 MHz | 0.01 MHz | arrows -0.103, 0.277 give 0.087; normal line 0.098 | no; corrected |
| B-01 | 25.7 mT | 25.7 mT | 0.375/2/7.29 | yes |
| B-11 | 6-fold, 11-fold | about 5.4, 11 | Fig. 4 readings | yes |

## 3. Quotations

All 43 claim texts were matched by script: 37 exact, 2 as words only (A-01, C-10), 4 not found (C-01, D-08, D-11, D-13). The last six were compared by hand; they are broken by page numbers, figure pages, hyphenation or symbols and are verbatim. Source quotations in the citations table were matched against the downloaded texts.

## 4. Consistency

No difference was found between blocks, synthesis table and claims.json before the changes below. claims.json was rebuilt from the registry and blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 (was Major) | K is flat below TSC at 8 T, so no reduction is seen whatever the slope | no; the review said the drop was around TSC | verdict raised to Supported, severity removed | Fig. 2F (p. 5), KAs1 and TSC line; p. 8. The missing slope and error-bar detail stay as a note |
| C-10 (was Major) | the line-position argument already excludes the internal field | partly | severity lowered to Minor | p. 9, "We now discuss the origin": c-axis fields cancel at As(1), in-plane fields are negligible. The conclusion does not need the onset argument |
| D-05 | SC2 near H* is mixed; at 8 T the odd-parity state is seen | yes, D-07 and Strongest reading | none | - |
| D-07 | the text offers coexistence as one of three scenarios | partly; the abstract says "reveals" | none | - |
| D-08 | the claim is hedged "likely" and symmetry permits mixing | yes; the early crystal showed the reduction without AFM | none | - |
| D-13 | raw 8 T data are flat and superconductivity was checked under pulses (Fig. S3) | yes after C-03 change: one series, second setup, change not at H* | none | - |
| B-05 | both scales are higher in the better crystal | yes: supports a link, not an origin | none | - |

D-09 (Minor) and D-11 (Minor) were also retested: D-09's trends are as ref. 17 reports (p. 9), and D-11's theories give an in-plane d-vector (p. 10). Both are now Supported.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | 8 T drop placed below or around TSC | rewritten; main problem I-2 removed | group_C, group_D, methods, synthesis | C-03, D-05, D-06, D-13 | C-03 Partially Supported/Major to Supported |
| 2 | C-10 rated Major | Minor, moved to section 4 | group_C, synthesis | C-10 | severity only |
| 3 | ref. 31 misdescribed | corrected | group_D, ref_31, citations, synthesis | D-11 | Partially Supported/Minor to Supported |
| 4 | D-09 treated differing magnitudes as differing trends; omitted that ref. 17 subtracted no normal trend | rewritten | group_D, ref_17, synthesis | D-09 | Partially Supported/Minor to Supported |
| 5 | 1.2 T centroid offset 0.02 MHz | 0.01 MHz | methods | - | no |
| 6 | sources without citation entries | C-010 to C-017 added | citations, synthesis | B-07, A-03, C-01, C-07, D-02, D-08, D-11 | no |
| 7 | Hc attributed to the opened ref. 4 text | noted as not found | citations, ref_4, synthesis | D-02 | no |
| 8 | E-01 described unopened refs | says titles only | group_E | E-01 | no |
| 9 | "the paper's own group" wording; ref. 23 paraphrase | reworded | synthesis | D-05, B-10 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of a statement marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: refs. 12 (muSR comparison, B-07), 16 and 21 (A-03, Cannot Evaluate), 24 (hyperfine couplings in D-02 and D-04; bulk-susceptibility comparison in C-01), 27 and 28 (the paper's Volovik comparison, C-07). No Critical finding or Contradicted verdict exists.
