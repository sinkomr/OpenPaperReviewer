# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review's output, not its reasoning)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Bigi et al. 2025 | full_text | error | other | Quotation was cut mid-word; completed. The review's statement that the source describes no regime with intercalant order above the host's was too strong: for Cr1.25Te2 it reports order vanishing first in CrTe2 planes, then intercalant moments randomizing near 240 K. ref_32 and F-02 corrected; verdict unchanged |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-008, C-009 (8 sources; quotations matched against the saved full text, or for C-007 and C-008 against the abstract fetched from Europe PMC). C-003: the record lookup flags the year (arXiv first posted 2024; the version cited, v2, is 2025).

Added in this phase: C-010 (the paper's ref. [38], preprint, full text), C-011 (ref. [18], abstract), C-012 (ref. [19], abstract). The review had judged the "[17–21]" support and the mechanism without them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-12 | Ms 2.83×10⁵ A/m; ½µ0Ms² 5.0×10⁴; Ku 1.06×10⁶ J/m³; ratio 21 | same | V = 11.982·7.8109·9.0316·sin 131.542° = 632.7 Å³; 9.64 Cr × 2 µB / V; ½·Ms·7.5 T | yes |
| B-12 | ratio about 6 with Hk 1.5 T | 5.6 | Ms(1.5 µB) = 2.12×10⁵; Ku = 1.59×10⁵; Kd = 2.8×10⁴ | yes |
| B-13 | 70% | 71% | (1.96/1.5)² = 1.71 | yes |
| B-14, I-2 | change about 2% of Ku | 1.9% | (4.8−2.8)×10⁴ / 1.06×10⁶ | yes |
| B-06 | ZFC 3.5, FC 9.7 ×10⁻³ emu | 3.6, 9.7 | pixel positions on a 900 dpi render of Fig. 2(c), 2 K | yes |
| B-08 | gap 0.35 at 200 and 170 K, 0.9 at 100 K | 0.34, 0.28, 0.81 (0.37 at 150 K) | same method | yes within reading error; verdict re-judged |
| B-10 | 0.39 µB/f.u. predicted at 1.5 T, about 1.05 plotted | 0.39; about 1.05 | 1.8·1.5/7 | yes |
| C-05 | widths about 35–40 K and 10 K | broad peak about 3 times wider than the T_C peak; the high side of the 171 K peak does not fall to half height | Fig. 2(e) crop | yes, approximately |
| D-03, D-05, D-12, E-05 | Fig. 4(e) values | cooling 179, 182, 230, 233, 242, 254; warming 238, 233, 247, 245, 241, 254 nm | 350 dpi render | yes |
| E-02 | maximum, not minimum | same | d²E/dR² = −2b; adding a correctly signed Zeeman R² term still gives no finite-R minimum | yes |
| A-07 | mirrored half-spectrum | confirmed | the two embedded images correlate 0.9999 unflipped (1 px offset); the page places one with a negative x scale | yes |
| A-03, A-05, B-02 | x 0.204; 3.7%; 1.91 µB | 0.2045; 3.7%; 1.91 | 1.636/8; 4.05/3.905; 2.3/1.205 | yes |

## 3. Quotations

All 53 claim texts were matched against the paper's text by script: 41 exact, 12 as words only (symbols and line breaks), 0 not found. The words-only ones behind Major findings (B-11, B-12, B-14, C-06, D-02, D-07) were compared by hand and are verbatim up to symbol rendering.

## 4. Consistency

Scrutiny blocks, synthesis Appendix A and `claims.json` agree after the corrections below (`claims.json` rebuilt from the blocks).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-07 | Ref. [38] shows Néel skyrmions with local-only inversion breaking; the text calls it a "natural framework" (p. 13) | no | answered with evidence; stays Critical: the Conclusion states the origin flatly and nothing here measures it | — |
| A-01 | The setting was chosen from Rint and refined in C2/m | yes | none | — |
| B-06, B-09 | Loose wording; skyrmions could form on warming in field | yes | none | — |
| B-07, B-10, B-11, B-14 | Pinning was mentioned; 7 T sweeps exist (Sec. V.D) | partly | answered: the data are not shown; wording added to B-10 | — |
| B-08 | The gap does grow below about 170 K | no | verdict lowered (Contradicted to Partially Supported); severity kept | Fig. 2(c): the growth is visible, but the link to skyrmions is still not shown |
| B-12 | Bubbles also form when anisotropy dominates | yes | none | — |
| C-05, C-06 | The anomaly is a change within the bubble regime | yes for C-06 | C-05 confidence High to Medium ("sharp" is qualitative) | — |
| C-07, D-02, D-12, E-01, F-02, F-04 | Narrower forms stand | yes | none | — |
| D-05 | Fig. 4(e) shows growth between 200 and 175 K | yes | none | — |
| D-07 | The behaviour is stated as observed | yes | none; no data compare the histories | — |
| E-02 | A heuristic scaling argument | yes | none | — |
| E-04 | Field dependence does indicate dipolar fields, and the cited sister-compound study says so | no | verdict lowered (Contradicted to Unsupported) | p. 13; C-001 supports the dipolar half but cannot discriminate DMI |
| E-05 | Bubbles at 100 K do not contradict a window that includes 100 K | no | verdict lowered (Contradicted to Unsupported); severity Major to Minor | Figs. 3(c,d), 4(e): the growth on which E-01 rests does not depend on a lower limit |
| F-01 | The paper cites ref. [38] for local-only breaking (p. 13) | no | severity lowered Major to Minor | p. 13, ref. [38]: correcting which references are cited leaves the statement standing |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "No onset at 170 K", Contradicted | Growth below about 170 K acknowledged | group_B, synthesis | B-08 | yes: Partially Supported |
| 2 | Field-dependent size treated as contradicting the claim | Source reads it as dipolar, in a DMI material | group_E, synthesis, ref_21 | E-04 | yes: Unsupported |
| 3 | Absence below 100 K treated as contradiction | No lower limit shown | group_E, synthesis | E-05 | yes: Unsupported, Minor |
| 4 | Paper's ref. [38] omitted; refs. [18], [19] unread | Opened and added | group_E, group_F, ref_18, ref_19, ref_38, synthesis, citations | E-07, F-01 | F-01 severity: Minor |
| 5 | Bigi description and quotation | See section 1 | ref_32, group_F, citations | F-02, C-05 | no |
| 6 | 7 T sweeps in Methods not mentioned | Added | group_B, synthesis | B-10 | no |

Final sweep: no phase file still uses the corrected Bigi description or quotation; no source is marked nonexistent or misattributed.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none relied on. The published version of ref. [31] was not reached; statements rest on the preprint and say so. Ref. [25] and background references were checked for record at most and no finding rests on them.
