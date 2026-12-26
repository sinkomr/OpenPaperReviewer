# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error and none could not be opened; `citations.json` holds them all.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-011, C-012, C-013, C-014 (11 sources; records matched by verify_citations.py, 11 of 11).

C-013 was record-only before this phase; its abstract was read here (OpenAlex). C-014 (ref. 35) was added because the synthesis cites it for a year; its abstract was read (Semantic Scholar) and the year matched the Crossref record. Quotations for C-001 to C-007, C-011 and C-012 were found again in the copies read in earlier phases. C-011 and C-012 were reread around the quoted lines. Preprints were read where the citations table says so. The correction recorded on C-005 was not read; no finding rests on it. The paper's other references were checked for their record only, and no finding rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01 block | 7.9 K for θ0 20.4, θ̃0 26.0 | 8.0 K | 4.2×3.03×(sin20.38/sin26.05)² | no, corrected |
| E-01, I-1 | θ̃0 26.0 deg | 26.05 deg | arctan(26/70 × √(3.03/1.75)) | yes |
| E-01, I-1 | 8.0 / 12.7 / 7.4 / 4.2 K | 8.00 / 12.7 / 7.35 / 4.2 | (c_A+c_B)/(a_A²+a_B²); 4.2×3.03; 4.2×1.75; 4.2 | yes |
| E-03, I-1 | 3 to 9 mK | 2.9 to 9.5 mK | (4.2 to 12.7 K)×(6.9 to 7.5)×10⁻⁴ | yes |
| E-02 | T_eff/T 6.9×10⁻⁴ at g=2540 | 6.8×10⁻⁴ | 1/(1+g/1.053)+g×1.06×10⁻⁷ | yes |
| D-07, I-2 | data/curve 2.3 at 126 Hz (G=200) | about 2.0 at 126 Hz, 2.4 at 125 Hz | pixel reading of Fig. 6b | no, corrected |
| D-07, I-2 | 1.4 at G=100 peak | 1.3 to 1.5 | Fig. 6b | yes |
| D-08 | slope ratios 192 (A), 130 (B) | 192, 129 | 25.4/0.132; 19.0/0.147 (Figs. 5, 7 reread) | yes |
| D-08 | predicted ratio "about 250" | 244 | 202×√(3.03×4.2/8.0)×cos26.05/cos20.38 | roughly; restated as 244 |
| D-08 | T ≈ 12.7 K from A's ratio | 10 to 13 K | depends on whether coil-C coupling scales with the pickup couplings | no, corrected |
| F-03 | 2×10⁻⁸ kg | 2.4×10⁻⁸ kg | π(1×10⁻⁴)²(1×10⁻⁴)×7500 | yes |
| G-02 | 3.0×10⁻⁴⁶ | 2.96×10⁻⁴⁶ | ħ²/(4×9.4×10⁻²⁴) | yes |
| G-04 | 3.1 nK; 3.3 nK | 3.12; 3.32 nK | ħω0/2k_B; ω0√((S_th+S_BA)S_imp)/k_B at 130 Hz | yes |
| B-04 | 4.2×10⁻³ at g=250 against about 2×10⁻³ plotted | 4.2×10⁻³; Fig. 11 reread | formula as E-02 | yes |
| D-02 | 171 | 171 | 0.12/7×10⁻⁴ | yes |
| E-05 | factor 25 to 31 | 25.7 to 31.4 | 1/(T_eff/T) at g=26, 32 | yes |

## 3. Quotations

All 39 claim texts were matched by build_claims.py. Two registry texts were not verbatim and were corrected: D-09 ("these two frequencies" for "These values for the two frequencies") and G-02 ("back-action" for "backaction"). F-04 and G-05 are not matched by plain text (hyphenation; page break and ellipsis); both were compared by hand and agree. B-01 matches as words only and contains no numbers. Quotations in the blocks of D-07, D-08, D-10 and E-03 were compared by hand and agree.

## 4. Consistency

No disagreement was found before the changes below. claims.json was rebuilt from the registry and blocks, and the synthesis table was updated to match; validate_review.py was then run.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-06 (Major) | The sentence claims independent monitoring that reveals squashing and cross-talk, not an out-of-loop temperature; Figs. 4 and 6 show exactly that. | no | verdict raised to Supported; severity removed | Sec. VII and VI A ("used only to monitor the cooling under squashing conditions"), Figs. 4, 6: B's peak falls with gain without dipping below its floor, and is asymmetric. The missing temperature stays under E-03, the misfit under D-07. |
| D-07 (Major) | A is the channel used for cooling and it fits; B fits at high pressure and low gain; B's departure may be cross-talk modelling only. | yes, in the block's strongest reading | none; the sentence says "all features", and no passage addresses Fig. 6b at high gain | — |
| D-08 (Major) | A's ratio, the one used for Fig. 9, agrees with the damping ratio; near the optimum T_eff/T is insensitive to g; the check is one sentence on which no conclusion rests. | partly | severity lowered to Minor | Sec. V and Fig. 9: cooling is computed from A's g and c_A "without requiring precise knowledge of the zero-gain temperature or the coupling"; A's slope ratio 192 agrees with 202 (Sec. IV C, Figs. 5, 7). Every conclusion stands once the sentence is limited to A. Its bearing on the calibration is counted under E-01. |
| D-10 (Major) | A common coupling or gain factor cancels in the channel ratio, so the angle does not assume unchanged overall coupling; a rotation is the natural mechanism and the paper calls it only "compatible". | no; the block wrongly said the angle needs unchanged overall coupling | verdict raised to Partially Supported; block corrected; severity kept | Sec. VI A states the mechanism is not fully understood, but the abstract's T rests on it |
| E-01 (Major, headline) | The paper says "Estimating" and "Assuming", states it lacks a full picture (Sec. VI A), and a pure rotation preserves the quadrature sum, giving 8.0 K. Fixed SQUID electronics make a readout-gain change unlikely. | partly | answered in the block and I-1; confidence lowered to Medium; severity kept (headline rule) | Sec. VI A states an open mechanism but the ±1.3 K in the abstract and Sec. VII excludes it; gain ratios do not confirm a pure rotation |
| E-03 (Major, headline) | The cooling ratio is independent of T and the range is at most a factor of about 2 around 6 mK. | yes, "a few mK" | confidence lowered to Medium; severity kept (headline rule) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-06 judged on something the sentence does not claim | Supported, no severity, confidence Medium | 03 group_D, 06, claims.json | D-06 | yes |
| 2 | D-10 block said the angle needs unchanged overall coupling | common factors cancel; Partially Supported, confidence Medium | 03 group_D, 06, claims.json | D-10 | yes |
| 3 | D-08 rated Major; coil-C factor and implied T misstated | Minor; prediction 244; T 10-13 K; moved from main problems (old I-3) to minor points | 03 group_D, 06, claims.json | D-08 | no (severity) |
| 4 | 7.9 K given for θ̃0 26.0 | 8.0 K | 03 group_E | E-01 | no |
| 5 | Range presented as bounded by the data alone | stated as the spread of alternative assumptions; authors' rotation reading added | 03 group_E, 06 | E-01, E-03 | no (confidence) |
| 6 | Fig. 6b factor 2.3 at 126 Hz | about 2 (2.4 near 125 Hz) | 03 group_D, 06 | D-07 | no |
| 7 | Two claim texts not verbatim | corrected | 02, 03 group_G, claims.json | D-09, G-02 | no |
| 8 | C-013 record-only; ref. 35 had no entry | abstract read; C-014 added; citation verification all | citations.json, 06, run.json | none | no |

No source was marked as an error, so no sweep for one was needed.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Limits: preprints were read for several sources, C-013 and C-014 by abstract only, and the correction on C-005 was not read.

Verdicts: 21 Supported, 5 Partially Supported, 2 Unsupported, 11 Contradicted, 0 Cannot Evaluate. Severities: 0 Critical, 4 Major, 13 Minor, 1 Cosmetic.
