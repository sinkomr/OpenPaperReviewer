# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No source was in error or could not be opened.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012 (12 sources). `verify_citations.py`: 12 records match. The recorded quotations of C-001 to C-005 and C-007 to C-011 were found in the downloaded texts by normalised text match; the C-006 and C-012 abstracts were re-fetched from OpenAlex. C-006 was also opened as arXiv:1605.08356 (pairing section) and its access raised to full text. One statement about the content of unread references [46]–[48] (block C-09) was removed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, Fig. 2b fixed-Λ | flat from 1.0 to 1.7 K | step of ≈ 0.013 µs⁻¹ | 0.114 (1.0–1.2 K) − 0.101 (1.4–1.7 K), read from a zoom | no, corrected |
| C-05 | 0.156 mT | 0.156 mT | √2 × 0.094 / 851.4 | yes |
| C-05 | 0.20 and 0.10 mT | 0.20 and 0.10 mT | √(0.202² − 0.108²)/851.4; √2 × 0.06/851.4 | yes |
| C-06 | 3–5 and 15 | 3.0, 4.9, 15 | 0.152 / 0.05, 0.031, 0.01 | yes |
| B-03 | 22 % | 22 % | (0.245 − 0.19)/0.245 | yes |
| B-04 (added) | ≈ 70 % expected loss | 0.71 | 1 − (60/122 − 0.28)/0.72 | yes |
| B-08 | 1.07 K; 1.11 K; 1.16 | same | 0.15/(1.63 × 0.08617); 0.16/(1.67 × 0.08617); 0.15/(0.08617 × 1.5) | yes |
| B-09 | 0.83, 0.50, 0.23 vs 0.78, 0.50, 0.28 | same | Fig. 1c points / 1.50; 1 − (T/1.06)² | yes |
| B-09 | shape of a critical field | shape of Hc(T) − Happ | (Hc0(1 − T²/Tc²) − H)/(Hc0 − H) = 1 − T²/T*²; T* = 1.48 √(1 − 60/122) = 1.055 K | wording corrected |
| C-11 | 0.56 | 0.56 | exp(−0.072 × 8) | yes |

## 3. Quotations

All 44 claim texts were matched mechanically against the paper's text. C-06 was not found (subscripts and line breaks) and was checked by hand: verbatim. F-01 matches as words only (ellipsis and symbols): checked by hand. C-05 loses a radical sign in extraction, as its block says.

## 4. Consistency

No mismatch between blocks, synthesis table and `claims.json` after the corrections; `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | Fixed-Λ fit, DOLLY and PCA show changes starting well above 0.95 K, near Tc | no | answered with evidence; block narrowed; confidence High to Medium; severity kept (onset at Tc still not shown) | — |
| C-03 | Two instruments and LF decoupling agree on static fields below Tc | yes | none | — |
| C-10 | Extra width is Gaussian and T-dependent, unlike dilute moments | no | answered in block; confidence High to Medium | — |
| B-04 | A bulk intermediate state would lose far more asymmetry and sit near 120 G | partly | answered with evidence; claim narrowed to the type-II indication; verdict and severity kept | — |
| B-08 | In-field Tc is the usual choice in TF-µSR fits | no | stated in block and I-2; severity kept (vortex assumption and two values remain) | — |
| B-09 | Heat capacity and tunnelling independently indicate nodeless gaps | yes | none; the claim is about what TF-µSR establishes | — |
| D-06 | The WCC method and index are stated and are standard | yes | none; the evidence itself is absent | — |
| E-06 | Sec. V gives a symmetry classification, which is a GL-type analysis | partly | block says so; no free energy selects INT; severity kept | — |
| E-07 | \|q\| < 1 is generic, so a full gap follows | no | block and I-4 corrected; the finding now rests on the weak-SOC assumption and the missing spectrum; severity kept | — |
| F-03 | The wording is modest ("extends the family") but asserts coexistence | yes | none | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | FLAME σZF called flat from 1.0 to 1.7 K; PCA and fixed-Λ evidence omitted | Weak elevation to ≈ 1.3–1.4 K stated | group_C, 00, 05, 06 | C-02, C-03 | no (confidence lowered) |
| 2 | 1.6 K said to match no measurement; it is about the transition onset in Fig. S1 | Contradicted to Partially Supported | group_C, 06 | C-04 | yes |
| 3 | B-04 judged a sentence whose first half holds; intermediate state overstated | Claim narrowed to its second clause; expected 70 % loss added | 02, group_B, 06 | B-04 | no |
| 4 | Intermediate-state width described as Hc(T) | Hc(T) − Happ | group_B, 06 | B-09 | no |
| 5 | Full gap presented as needing special conditions | \|q\| < 1 generic; weak-SOC assumption is the gap | group_E, 06 | E-07 | no |
| 6 | Content of unread [46]–[48] asserted | Removed | group_C | C-09 | no |
| 7 | C-006 read only as abstract | Pairing section read; access updated | citations, ref_60, 06 | E-06, E-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-012 was read as an abstract only. Paper references not opened ([46]–[48], [55], [56] and the background list) carry no statement of this review about their content.
