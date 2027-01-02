# Verification log

Done in a fresh context: yes
Web access: yes (partly restricted by the network policy)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Lavrijsen thesis | none | could not open | — | kept unverified; no verdict rests on it |
| C-010 | Bhatti et al. | abstract | could not open (value of A not in the abstract) | — | kept unverified; no verdict rests on it |
| C-011 | Peria et al. | none | could not open | — | kept unverified; no verdict rests on it |
| C-012 | Adhikari et al. | none | could not open (not opened) | — | kept unverified; D-05 (Minor) does not rest on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). Records: `verify_citations.py` matched all 9 entries with a DOI; 3 have no identifier. Quotations of C-001, C-003, C-004 and C-006 matched the downloaded copies mechanically, C-002 by reading the lines (two-column layout); C-005, C-007, C-008 against abstracts. One descriptive word attached to C-005 ("annealed") is not in the abstract and was removed.

## 2. Numbers

Recomputed with code written for this pass; Fig. 2(g) points re-digitized (46 of 48 markers separated).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03 | α 0.899, Hk 102.5 kA/m, Dc 2.18 mJ/m2 | same | 2πAt/(p kB T); 2Keff/(μ0 Ms); 4√(A Keff)/π | yes |
| B-03, I-1 Eq. (1) at D = 1.86 | 1.95, 0, 2.18, 10.3 kA/m | 1.95, 0, 2.27, 10.19 | α Hk (1−D/Dc−Hx/Hk)² at 0, 15, 31, 49 | two values corrected; block now notes invalidity past 15 kA/m |
| B-03 tilt | slopes 0.0134, 0.0132; 0.76° | 0.0136, 0.0132; 0.76–0.78° | linear fit to the odd part in Hx | yes |
| B-03 | rms about 1 kA/m | 1.08 (II), 1.00 (II+IV) | D-only least squares | yes |
| B-03 | D from intercept 1.86; slope 2.16 | 1.84–1.89; 2.16 | quadratic fits, Eqs. S2, S3 | yes |
| B-03 (new) | mean branch falls 0.15 kA/m | 2.19 to 2.04; 1.61 to 1.46 | even part, 15 to 49 kA/m | — |
| D-01, D-02, D-03 | 1.50, 1.49; measured-Ms 0.28, 0.53, 1.00, 0.85, 0.62 | same | D = π Ms Δf/(2γk), k = 4π sin45°/532 nm = 16.70 rad/µm | yes |
| D-01 | 0.10 below the 9% Ms uncertainty | 0.14 mJ/m2 | 150/1650 × 1.50 | yes |
| C-02 | 0.95; 1.66 per live volume | 0.95; 1.66 | sharp-wall formula, half-period 2.8 µm | yes |
| C-03, E-02 | 1.70; 1.93; 2.37; Δ 15.1 nm | 1.70; 1.93; 2.37; 15.07 nm | own implementation of S8–S10, stationary in period | yes |
| Topic 1 (new) | diluted-Ms set 1.99, 1.91, 1.53 | computed here | Ms 936, t 0.7 nm, Keff 106 | — |
| E-01 | 1.5 combined standard errors | 1.49 | 0.36/√(0.22²+0.10²) | yes |
| Topic 3 | Dthr 0.18 (paper) | 0.185 | Eq. (S7) | yes |
| Topic 4 | 9.0, 11.5, 11.1 GHz | 8.9, 11.4, 10.9 | thin-film formula | yes, within rounding |

**Keff normalization (assumption scrutinised).** The paper does not say which volume Keff uses. Loop-area energy per film area is fixed, so per-live-volume K is 0.7/0.397 times the per-nominal value. A rough integration of the digitized IP loops in the plotted (nominal) units gives about 320, 220, 130 and 140 kJ/m3 for 0.1–0.4 nm, against 231, 145, 106 and 213 in Fig. 1(d). It does not reproduce Fig. 1(d), but for 0.3 nm it is much closer to 106 per nominal volume than to 106 per live volume. It remains an inference (C-02, C-03 confidence Medium). The diluted-Ms reading, which is also self-consistent, was missing from the review and is now stated.

## 3. Quotations

All 19 claim texts match the paper's text exactly (`build_claims.py`). Short quotations checked: "independently measured for our samples", "nearly sixfold", "yields the best agreement", "reliably quantify".

## 4. Consistency

No differences after repair; `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 (was Major) | The claim is about which edge nucleates; uniform tilt cannot pick an edge | no | verdict Partially Supported to Supported; severity Major to none | Sec. III A, p. 3 and Fig. 2(a)–(d): the edge reverses with Hx and with Hz. The conclusion (intrinsic asymmetry) survives; tilt in field values stays under B-03 |
| B-03 | SI fits a free quadratic and takes D from C, which tilt does not affect and which agrees with BLS | partly | answered with evidence; Critical kept | — (the other coefficients break the model; D from C barely depends on the data and moves to 2.55 with Keff per live volume. Sec. V states the dependence on inputs, not the model's failure) |
| A-02 | The assumption is stated openly, and 0 nm shows 1650 | partly | answered; Major kept | — (Sec. II states it, but Abstract and Sec. V drop it) |
| C-02 | The paper itself calls 0.95 an underestimate | partly | Major kept | — (Sec. III B's caveat concerns wall width, not volume; E-02 rests on the number) |
| C-03 | "Under these assumptions"; A dependence shown in Fig. 6(b) | yes for A, not volume | Major kept | — |
| D-01 | Sec. II says all D use Mref | partly | Major kept | — (conclusions give D without the condition) |
| D-02 | Ms is measured (0 nm, Fig. 1(d)) and intrinsic Ms is unchanged | no | answered with evidence; verdict kept | — (Sec. II says constancy is assumed; the 0.3 nm film measures 936) |
| D-03 | Δf itself rises monotonically | yes | none | — |
| E-01 | With the stated inputs the three agree within errors; Sec. V lists the caveats | yes | Major kept | — (Abstract claim ignores them; one value unsupported) |
| E-02 | Finite width raises D at any fixed inputs | yes | Major kept | — ("relative to BLS" fails under either one-volume set) |
| E-05 | A prospective statement; tuning is shown | yes | Major kept | — ("reliably quantify" is not prospective) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-01 judged on field values, not on edge selection | Supported, no severity | group_B, synthesis, methods | B-01 | yes |
| 2 | Eq. (1) values at 31 and 49 kA/m; validity range not stated | corrected | group_B, synthesis | B-03 | no |
| 3 | Missed: SI quadratic route, intercept insensitivity, that I and III are also easy-edge | added | group_B, synthesis | B-03 | no |
| 4 | "With one convention" gave only the live-layer set | both sets given; loop-area check noted | group_C, group_E, methods, synthesis | C-02, C-03, E-01, E-02 | no |
| 5 | "annealed" attributed to C-005 | removed | group_A | A-02 | no |
| 6 | 0 nm 1650±150 in Fig. 1(d) not mentioned | added | group_A, group_D | A-02, D-02 | no |

Final sweep: no source is marked as an error; no phase file relies on a removed statement.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (source of Ms = 1650 kA/m: A-02, D-02 note it could not be read); C-010 and C-011 (source of A = 27.5 pJ/m and the 0.5–10 pJ/m range: C-03, E-01 context only); C-012 (growth-morphology explanation: D-05).

Verdicts after verification: 4 Supported, 12 Partially Supported, 2 Unsupported, 1 Contradicted. Severities: 1 Critical, 9 Major, 5 Minor.
