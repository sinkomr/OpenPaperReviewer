# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-003, C-004 (4 sources). Records: `verify_citations.py` matched three; for C-004 it reports a year difference only (arXiv 2025, journal 2026 as printed in the paper). All four recorded quotations were found mechanically in the copies read (preprints or accepted manuscript). Eq. (11) and the wire-bond passage of C-001, the trapping threshold in C-003, and Fig. 4 and the 1.1 K sentence of C-002 were also checked. Ref. [10] of the paper is named in the limits only; no finding relies on it, so it has no table entry. The verification line is therefore `all` (it was `partial`).

## 2. Numbers

Recomputed with separate code (scripts read the PDF's vector paths with pdfplumber; gap taken both as the tanh form and as a numerical BCS solution).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, C-03 common Tc, loss | 2.48 K (2.30-2.66), chi2 136/165 | 2.48 K (2.30-2.66), 136.3/165 | weighted non-negative fit of Eq. (2); BCS gap: 2.52 K | yes |
| C-03 per film | -542: 2.50 (2.34-2.68); -737: 1.28 (1.16-2.12; 4.1); others 1.30 | same | same fit per film | yes |
| C-03 removing quasiparticle term | 768, 30, 2-4 | 769, 30, 2-5 | chi2 difference | yes |
| C-03 frequency chi2 | 1476/28, 400/44, 0.4/27, 9/36, 53/30 | 1475, 400, 0.4, 9.0, 53.3 | Eq. (5), one B per film, 2.4 K | yes |
| C-03 per resonator | -542 36/44, spread 1.6-2.3; -737 one resonator 1257/9 | 35.6/44, spread 1.6; 1256/9 | one B per resonator | spread corrected to 1.6 |
| C-04 curve-derived B | 4.35e-4, 3.6e-4, 1.3e-5, 1.55e-5, 2.1e-5 | 4.3e-4, 3.65e-4, 1.33e-5, 1.6e-5, 2.2e-5 (tanh); about 5.2e-4, 4.3e-4, 1.6e-5, 1.9e-5, 2.6e-5 (BCS) | fit to Fig. 3 solid curves | yes; factor 2.15-2.3 (tanh), 2.5-2.7 (BCS) |
| C-05 amplitudes | A = 5.7e-4, 2.2e-4, 4.4e-6, 4.8e-6, 6.7e-6 | same | data fit | yes |
| C-05 error on 1/Qi | 1.5-3e-8 | about 1-5e-8 | 8% of 1/Qi | no, corrected |
| Methods weak-film curve fits | A 7-10e-6, 2-4% | 4.5-7e-6, 1-3% | fit to curves | no, corrected |
| C-06 ratios | 1.4, 0.64; 0.24, 0.23, 0.11 | 1.40, 0.63; 0.23, 0.22, 0.10 | Fig. 4a A / curve B | yes |
| B-04 | chi2 10, 19, 54; fall 0.1 ppm or less | 9.7, 18.6, 54; fall up to 0.22 ppm | data and fit | fall corrected |
| C-08 (random) | ratios below 2.2e-6 and 1.4e-3 | 2.1e-6, 1.5e-3 at 0.9 K | g and k at 9 K over 2.4 K | yes |
| A-02 context (random) | slope estimate 0.30 deg/GPa | 0.300 | 4 x 0.397 x tan 19.1 / 104.9 GPa, in degrees | yes |
| E-05 (random) | +240 MPa | +240 | (2.6-7.3)e-6 x (-293) x 104.9/0.603 GPa | yes |
| D-02 context (random) | threshold about 57 µT | 57.5 µT | 2.07e-15 Wb / (6 µm)^2 | yes |
| B-05 (random) | lowest saturation about 2% | about 2% | Fig. S6a | yes |

The C-04 conventions were checked: with Eq. (1), loss (Eq. 2 with Eq. 4) and shift (Eqs. 5, 7) carry one participation factor, and Eq. (7) includes the 1/2. No gap form tried brings Fig. 4b into agreement at 2.4 K. A code that omitted the 1/2 would explain most of the gap, which the block now says. The verdict stands.

## 3. Quotations

All 26 claim texts were matched by `build_claims.py`: 24 exactly, A-04 as words only (checked by hand against Sec. II.B: subscripted symbols; verbatim). C-04's text had "B2nd s" for the paper's "Bs2nd" (a caption with a subscript and superscript); it was corrected and remains unmatched by the plain-text search only for that reason. Checked by hand against the Fig. 4 caption.

## 4. Consistency

No disagreement was found between blocks, synthesis table and `claims.json`; `claims.json` was rebuilt after the changes.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 (Major) | Two different recipes are both anomalous, and stress orders the films better than pressure or throw alone; the claim is a correlation | partly | reply added to the block and I-1; severity kept: one chip per recipe, and the result is two films against three | — |
| C-03 (Major) | A common Tc does fit all losses; weak films are expected to be insensitive; -737's frequency misfit is one odd resonator | partly | text narrowed; confidence High to Medium (error bars are assigned); severity kept: 2.4 K rests on one film and the -542 shifts spread about the shared curves | — |
| C-05 (Major) | Fig. 4 shows a rise of about two orders of magnitude; Sec. III itself describes a threshold | yes | reply noted; severity kept: the graded dependence (abstract, Sec. IV.A) is narrowed to two groups, and a narrowed headline claim is Major | — |
| D-01 (Major) | All chips are stitched and three show no anomaly; the fitted Tc is twice that of Al | partly | severity lowered to Minor | App. A step 13 and Figs. 2-4 (stitched chips without the anomaly); App. D and Sec. IV.C (Al 1.2 K against 2.4 K). Bonds alone therefore do not produce the anomaly, so the conclusion survives without the weak control |
| C-04 (Contradicted, Minor) | B is an effective weight; a different normalisation was used | yes | verdict kept, since Eqs. (5) and (7) define it; likely explanation stated | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Error bars treated as of unknown quality; in fact fixed 8% and max(0.1 ppm, 5%) | stated; chi-square marked indicative; P-3 to "departs" | group_C, 05, 06 | C-01, C-03, C-05 | no |
| 2 | "A different gap interpolation changes the basis function by roughly 10%" understated the effect on B (20-30%); factor quoted as 2.2 without its dependence | factors given per gap form; likely 1/2 explanation made explicit; note on 2.6 K curve shapes | group_C, 06 | C-04, C-06 | no |
| 3 | -737 frequency misfit presented as shared-amplitude failure | attributed mostly to one resonator | group_C, 06 | C-03 | no |
| 4 | Amplitude spread, error size on 1/Qi, weak-film curve amplitudes | corrected as in section 2 | group_C, 05 | C-03, C-05 | no |
| 5 | B-04: fall of weak films given as 0.1 ppm or less | 0.03-0.22 ppm; -371 flat | group_B, 06 | B-04 | no |
| 6 | D-01 rated Major | Minor; moved to section 4 of the synthesis | group_D, 05, 06 | D-01 | no (severity only) |
| 7 | Recipe argument in the authors' favour missing | added | group_B, 06 | B-02 | no |
| 8 | Claim text C-04 not verbatim | corrected | 02, group_C | C-04 | no |
| 9 | 2.3 K absent from [22] stated without noting the unread supplement | noted in synthesis | 06 | E-03 | no |
| 10 | Verification line `partial` with every table source confirmed | `all` | 06, run.json | - | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. The Mattis-Bardeen forms of Eqs. (G1), (G2) and Eq. (I1) were not checked against the paper's references [34] and [10]; the review uses them as the paper prints them.
