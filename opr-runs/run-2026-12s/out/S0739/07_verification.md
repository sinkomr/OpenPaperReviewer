# Verification log

Done in a fresh context: yes
Web access: yes (record lookup; the three relied-on sources read from downloaded full text)

## 1. Sources

No source has result error. C-004 and C-005 records match (DOI lookup); their content was not read, so they stay unverified. They serve only as benchmarks for checklist items P-9 and P-10, and no verdict rests on them.

Valid: C-001, C-002, C-003 (records match; quotations found in the downloaded texts). 3 sources. The "about 14 %" and "17 %" rises read from the figures of C-001 and C-002 were not re-read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-08, I-1 | X-ray 90 K splitting -0.0015 +- 0.004 A | -0.0015 +- 0.0043 | a(hypot(x,y) - hypot(0.5-x,0.5-y)); 7.63 x sqrt(2) x 0.0004 | yes |
| B-08, B-09 | powder 60 K 0.048, 1.5 K 0.019, +-0.011 | 0.0477, 0.0187, 0.0111 | same formula | yes |
| B-08 | X-ray vs powder 85 K about 3.5 sigma | 3.6 | 0.0425 / hypot(0.011, 0.0043) | yes, if errors independent |
| B-08 | Fig. 7 bars "several times too small" | not established for Ru1-O1 | x-y anticorrelation can reconcile them; Ru1-O3 (z only) gives +-0.0034 | no: reworded |
| Fig. 7b, read at 400 dpi | splitting 0.041-0.050 at 35-85 K; 0.032 at 300 K | 0.050, 0.043, 0.041; 0.032 | differences of plotted points | yes |
| D-02, I-3 | +1.9 % on (0,0,2) | +1.9 % | F_N(002) = 26.35 fm; F_M = 2.695 x 0.99 x 4 x 0.339 = 3.62 fm; ratio squared | yes |
| D-03, I-2 | (0,0,2) 1.015 and 1.028 (IN12) | same | Fig. 11b at 400 dpi | yes |
| D-01, D-03 | structural part falls about 1 %, 60 to 1.5 K | -1.2 % | (26.19/26.35)^2 from PND parameters | yes |
| B-06 | 40e-4 (250-1.5 K), 32e-4 (250-90 K) | 40.2, 32.3 | cell volumes from Table I; Fig. 6e agrees | yes |
| B-10 | 0.009 +- 0.005 A | 0.0089 +- 0.0049 | O3 z x c | yes |
| D-08 | 2.3 and 1.3 sigma | 2.3, 1.3 | 0.34/0.149; 0.16/0.120 | yes |

## 3. Quotations

All 36 claim texts were matched mechanically against the paper's text: 36 exact, 0 not found.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` after repair (`build_claims.py`: 0 problems).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-08 (Critical) | Three powder temperatures show the enhancement consistently; neutrons see oxygen better; the probes may be offset | no | verdict lowered Contradicted to Partially Supported; severity Critical to Major | Fig. 7b,e; Sec. III B (weak X-ray scattering from the rotation). The powder indication stands; corroboration is lacking |
| D-03 (Critical) | (0,0,2) can change through extinction tied to canting domains; the model rests on the 60 K refinement | no | verdict lowered Contradicted to Partially Supported; severity Critical to Major | Sec. III D, end, and [108]. The stated mechanism does not explain the higher 10 K value, but (0,0,2) alone cannot decide; "the phases differ only slightly" survives (Sec. III D; D-04, D-06) |
| B-06 | The invar-like effect rests on the low-temperature volume upturn, not on the ratio | partly | severity lowered Major to Minor | Sec. III B (negative volume expansion below T*); Abstract and Sec. IV do not use the ratio |
| D-10 | The T* conclusion does not rest on the symmetry argument | no | severity lowered Major to Minor | Sec. III C (no transition seen in M(H)); Abstract and Sec. IV do not use the argument |
| B-09 | The distortion is suppressed back to its paramagnetic level | yes, in B-09 | none (headline narrowed: Major) | — |
| B-10 | Fig. 7d shows the trend over several points | yes: the change is about 2 sigma by Table I | none | — |
| D-01 | Magnetization and earlier studies put the easy axis along c | yes: dominant order is accepted | none | — |
| D-02 | The Ru1-only model has the lowest Rwp | yes: no counts or significance test | none | — |
| E-01, E-02, E-04 | Analogy with other ruthenates supports the orbital picture | yes: no measurement or calculation | none | — |
| E-05 | Large in-plane models are excluded | yes: credited | none | — |

Also re-judged (Contradicted verdicts, all Minor): C-05 to Partially Supported (Fig. 10a,b: similar relative to the tenfold difference in kink field); D-05 to Partially Supported (the paper writes "similar to [61]" and describes that model as a common angle, Sec. III D); D-08 to Partially Supported (1.3-2.3 sigma; same ordering, Fig. 12).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 7 bars called several times too small, ignoring x-y correlation | Reworded; significance given as depending on the correlation | group_B, 05_methods, 06_synthesis | B-08, B-09 | see 2 |
| 2 | B-08 rated more strongly than conflicting data allow | Partially Supported, Major; offset between probes discussed | group_B, 06_synthesis, claims.json | B-08 | yes |
| 3 | D-03 did not weigh the paper's extinction passage | Partially Supported, Major | group_D, 06_synthesis, claims.json | D-03 | yes |
| 4 | Severity of B-06 and D-10 too high | Minor | group_B, group_D, 06_synthesis, claims.json | B-06, D-10 | no |
| 5 | Three Minor Contradicted verdicts too strong | Partially Supported | group_C, group_D, ref_61, 06_synthesis, claims.json | C-05, D-05, D-08 | yes |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 (checklist P-9: how to test a refinement-model preference) and C-005 (P-10: refinement reporting guidelines). No claim verdict rests on either.
