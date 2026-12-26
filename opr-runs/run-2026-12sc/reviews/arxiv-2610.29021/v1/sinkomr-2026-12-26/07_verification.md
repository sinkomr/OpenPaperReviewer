# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records of the eleven entries with a DOI or arXiv identifier were looked up with `verify_citations.py`. The four year "mismatches" (C-004, C-005, C-006, C-009) are arXiv submission years against the published year or a reference that gives no year; first author and title agree. C-011 had no identifier; Crossref gives doi:10.1016/S0921-4534(99)00471-2 and it was added.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Kawayama et al. 1999 | metadata | could not open | — | stays unverified; the Nb comparison is marked unverified in the synthesis |
| C-012 | Seoane Souto et al. 2024 | full_text | error | unsupported | the review said the source does not state the requirement; its text requires an asymmetric current-phase relation with a two-harmonic example. Statement corrected, C-04 re-judged |

Valid: C-001 to C-010 (10 sources). One limit inside C-007: the recorded abstract supports the twist dependence, not the figures "below 1%" and "10.4% at -35 mT", which came from search-result summaries. The publisher page returned HTTP 403 and the repository pages (research.utwente.nl, pure.bit.edu.cn) are outside the allowed network. The figures are now marked unverified and nothing rests on them.

Abstracts of C-001 and C-010 were re-read and also support the statements on Fraunhofer patterns and integer steps. C-003 was checked for the strong coupling near 45 degrees and the isotropic component cited under E-05.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, A1 implied Rn | 1.25-1.4 ohm | 1.25-1.41 | 0.235 mV / 0.188 mA; / 0.167 mA | yes |
| B-01, A1 with R above Tc | about 0.6 mV | 0.58-0.66 mV | (28/8 = 3.5 ohm) x 0.167-0.188 mA (plot value re-read on Fig. 1c) | yes |
| B-01, B1 implied Rn and alternatives | 4.8 ohm; 0.15, 0.46 mV | 4.8; 0.15, 0.46 | 0.29/0.060; 2.5 x 0.060; (115/15) x 0.060 (Fig. 1d, f re-read) | yes |
| B-02 | factor of 20 or more; over ten times | 19-54 | 150 uV / 8 uV; / 2.8 uV | yes |
| B-03 | 1.5-2.2 orders | 1.49-2.21 | log10(240/7.7), log10(290/1.8) | yes |
| B-06 fits | A1 0.252, 0.154 mV; B1 0.24, 0.156 mV | same | printed formula with the panel parameters | yes |
| C-05 | 0.155; 0.06 at 1.6 K | 0.155 ± 0.019; 0.059 | (0.175-0.128)/0.303; (0.188-0.167)/0.355 | yes |
| D-02 thickness | 1.48 nm | 1.48 (1.64 for a 0.09 T node) | 2.07e-15 / (B x 14e-6) | yes |
| D-02 period | 1.8-6 mT; "at least 17 times smaller" | 1.8-6.0 mT; 15-17 times | d_m = 120 tanh(t/240) = 24.6-81.9 nm; 90-100 mT / 6.0 mT | factor changed to "at least 15" |
| D-02 interfering width | of order 0.2 um or less | 0.25-0.83 um or less | 2.07e-15 / (0.1 x 82e-9 or 25e-9) | no; changed to "below about 1 um" |
| D-03 nodes | 0.83 and 2.5 | 0.833, 2.5 | sin(pi f) = sin(0.2 pi f) | yes |
| E-05 cos 6θ | 0.10, 0.59, 0.87, 0.87, 0.99 | same | 16, 69, 65, 25, 29 degrees | yes |
| Jc ratios | 89; 6 | 89.3; 5.9 | 893/10; 200/34 | yes |

## 3. Quotations

All 36 claim texts were matched by `build_claims.py`: 29 exact, 3 as words only (A-04, B-01, B-06; checked by eye, verbatim), 4 not found (B-02, B-03, B-05, F-04). The four were checked by hand and are verbatim; they are broken by a line-end hyphen or, for B-05, by the Fig. 2 caption. Several locations used the wrong page and were corrected (correction 7). The quoted caveat added to E-05 is verbatim from p. 12.

## 4. Consistency

No difference was found between blocks and synthesis before the corrections. `claims.json` was built from the registry and blocks after them; Appendix A was updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | Rn is the slope of the finite-voltage branch, a usual choice, which gives 0.24 mV for A1; the resistance above Tc would only raise the value | in part: B1's value matches no reading, and no definition is given | none to verdict or severity; confidence High to Medium, since experts may weigh the A1 reading differently | — |
| C-04 | "Phenomenologically": any unequal critical currents mean the junction's effective current-phase relation is skewed, with time-reversal broken; p. 6 already names trapped vortices, an extrinsic cause | no | verdict lowered to Partially Supported; severity lowered Major to Minor | p. 8 ("Phenomenologically") and p. 6 (trapped vortices); no abstract or concluding statement claims an intrinsic second harmonic or interface time-reversal breaking, so the conclusions stand with a caveat |
| D-02 | Yabuki et al. use lambda = 5 nm for thin NbSe2; or the current flows in only part of the overlap (p. 8) | partly | answered with evidence: even with 5 nm the period is at most about 23 mT; a narrow active region contradicts the 14 um width used | — |
| D-03 | The lobe shape, scaled to the first node, shows non-uniformity whatever the absolute width; p. 8 words it cautiously | yes: the inversion is not unique and its placement on a 14 um junction rests on D-02 | wording only | — |
| E-03 | The sentence only says a comparison is made; p. 11 calls a systematic study future work and p. 12 asks for better sample control | no | verdict Partially Supported to Supported; severity Major removed; confidence High to Medium | pp. 11-12: the comparison is presented as qualitative and preliminary; its inference is judged under E-05 and F-02 |
| E-05 | "seems to favor", followed at once by the need for a stringent test with controlled sample quality | no | severity lowered Major to Minor (limitation stated by the paper) | p. 12: "Still, a stringent test on the pairing symmetry would require meticulous control over the sample quality"; the abstract claims no s-wave component |
| F-02 | A "platform" is a prospect, and p. 11 says the systematic study is future work | yes: the abstract says "demonstrates", which goes beyond the stated caveat while device scatter is unresolved | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Source statement about Ref. 31 (C-012); C-04 judged as if it claimed an intrinsic relation | Source statement and quotation corrected; C-04 re-judged | group_C, ref_13, ref_31, ref_32, citations, synthesis | C-04 | yes: Contradicted to Partially Supported; Major to Minor |
| 2 | E-03 narrowed although the sentence claims only that a comparison is made | Verdict changed | group_E, 05_methods, synthesis | E-03 | yes: to Supported; Major removed |
| 3 | E-05 rated Major despite the paper's stated caveat | Severity changed; main problem I-4 rewritten around F-02 and renumbered I-3; old I-3 (diode) moved to minor points | group_E, synthesis | E-05, C-04, F-02 | severity only: Major to Minor |
| 4 | B-01 confidence | High to Medium | group_B, synthesis | B-01 | no |
| 5 | D-02 factor "17" at the upper end; interfering width "0.2 um or less" wrong | "at least 15"; "below about 1 um"; reply on lambda added | group_D, synthesis | D-02, D-03 | no |
| 6 | Ref. 29 percentages presented as read | Marked unverified | group_C, ref_29, citations, synthesis | C-06 | no |
| 7 | Page numbers of C-02, C-03, C-04, E-04, E-06, E-07, F-04 and coverage rows | Corrected to PDF pages | registry, group_C, group_F, ref_31, ref_32 | those claims | no |
| 8 | C-011 had no identifier | DOI added | citations, ref_21 | B-03 | no |
| 9 | Synthesis mentioned Ref. 19 as read, with no citation entry and no use | Sentence removed; Ref. 30 added to the arXiv-version list; B-02 row notes the unverified Nb values | synthesis | B-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. C-012 is used only with its corrected statement.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (Ref. 21), the Nb/Bi2212 IcRn range in B-02 and B-03. No Contradicted verdict or Major finding rests on it. The Ref. 29 percentages in C-06 are also unverified.
