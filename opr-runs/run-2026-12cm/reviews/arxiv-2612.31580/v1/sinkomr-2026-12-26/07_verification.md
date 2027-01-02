# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Kasai et al. 2026, ref. 15 (arXiv copy) | full_text | error | unsupported | the review said the source does not support "stiff internal modes"; it contrasts magnetic skyrmions, rigid where deformation is small, with soft polar ones. B-06 re-judged; B-07, B-09 reworded |

Valid: C-001, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (9 sources).

All 17 records match Crossref. C-001, C-002, C-004, C-005, C-006 and C-009 quotations were matched against the copies Phase 4 read; C-003, C-007, C-008 and C-010 against the OpenAlex abstracts, fetched again. Added, unverified (record only, not opened): C-011 (corrigendum to ref. 1), C-012 (correction to ref. 11, found in the record lookup and previously reported as "no notice"), C-013 to C-017 (refs. 29, 33, 34, 35, 42). No search for open copies was made for these; no verdict rests on them. The paper's other references listed in the Phase 1 triage table were not relied on and have no entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03 lobe sizes (ED Fig. 3a,b, 450 dpi) | table in block | same within ±1 nm | contours re-read | yes |
| B-03 ratios of sizes | 5–13% narrower; 13–29% longer; 15% wider; 79% longer | same | 14.0/14.8, 21/24; 10.7/9.5, 18/14; 17/14.8; 17/9.5 | yes |
| B-02 tensile strain at 40 nm | about 6% | about 6% | ED Fig. 3e re-read | yes |
| A-06 electrons per packet | about 5 | 5.2 | 0.125 × 4096² / (40 × 10^4) | yes |
| C-05 visibility | 0.43 at 2 nm, 0.15 at 3 nm | 0.432, 0.151 | exp(−2π²s²/9.7²) | yes |
| E-02 net drift | −2.1 ± 4.3% | −2.06 ± 4.26% | (−0.43 ± 0.89) × 4.79 | yes |
| C-04 pooled ratio | 0.239 | 0.239 | 85.8 / 359.4 | yes |
| D-03 changes | 16%, 42% | 16%, 42% | 2.17/2.57; 0.93/1.61 | yes |
| 05_methods Topic 3 | ~50, ~440, ~3,900 K | 48, 436, 3,880 K | P × ln term / (4π kd) | yes |
| E-05 wall (Fig. 5d, 900 dpi) | contour outside band | outside over a long stretch of the upper half | image re-read | yes |

## 3. Quotations

All 35 claim texts were matched against the paper's text: 28 exactly, 4 as words only (B-05, C-05, E-01, E-06; numbers checked by hand, they agree) and 3 not matched (A-03, E-05, F-01; checked by hand, verbatim, split by line or page breaks or hyphenation).

## 4. Consistency

No difference found between blocks, synthesis table and `claims.json` before the changes below; all three were updated together and `claims.json` rebuilt from the blocks. The Phase 1 triage and the ref. 11 note said ref. 11 carried no notice; its record lists a correction.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 (Major) | Methods call the stacks un-denoised and cross-check period, harmonic and winding on raw data; camera corrections are described | partly | answered with evidence; severity kept: the strain maps and wall profile are not shown from raw frames and the 16-bit step is not named | — |
| B-02 (Major) | the tensile tail is background dilation (SI Note 3); lateral and compressive sides do decay | yes, in B-02 and I-1 | none | — |
| B-03 (was Critical) | "compact" means lateral flare: ratios 1.0–1.3 against 1.46–1.58 for the model | partly: the block gave this as the strongest reading but did not count it as a narrower form | verdict lowered Contradicted → Partially Supported; severity lowered Critical → Major | p. 6 ("the lobe aspect ratio … diagnoses whether core mismatch spreads sideways"), ED Fig. 3f, SI Note 3: a narrower form, less lateral flare than isotropic Volterra, stands (the review's own B-04). Smaller size or shorter range is still not shown |
| B-05 (Major) | "consistent with" a λ of 8–10 nm, given as a model-dependent bracket | partly | verdict lowered Unsupported → Partially Supported; severity kept (main text and conclusions omit the caveat) | SI Note 3, end: the bracket excludes ν = 0.30 Volterra and λ ≪ b; lateral widths are measured (ED Fig. 3) |
| B-07 (Major) | offered as "plausible physical context"; conclusions say "consistent with" | no | answered with evidence; kept, since the main text says "We attribute" and nothing tests it | — |
| C-02 (Major) | tilt matched through I0; high-q noise unchanged; plasma lensing known to the authors | yes, in C-02 (noise floor does not test blur) | none; Fig. 3 re-read, no static sharp feature visible | — |
| C-05 (Major) | random re-nucleation would give grey; walls coincide across fluences and blocks | yes, in C-05 | none | — |
| E-02 (was Contradicted, Major) | the quoted interval is that of the plotted statistic; all slopes consistent with zero | no | verdict lowered Contradicted → Partially Supported; severity lowered Major → Minor | p. 12 and SI Note 5: no statistic shows a drift (p = 0.34–0.64), so E-01 and every conclusion stand once "a few percent" reads about 10% |
| E-03 (Major) | suppression is shown in Fig. 3 and 0.20 mJ/cm² is called moderate | yes, in E-03 | none | — |
| E-04 (Major) | 4.8 × 10^9 pulses measured directly; "freestanding" is defined in Methods | partly | answered with evidence; severity kept for the single field and missing reference; confidence High → Medium | p. 13 answers only the support wording |
| E-05 (Major) | a 90% band allows excursions; late curvature attributed to counting statistics and bend contour | partly | answered with evidence; none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Narrower form of B-03 not counted | verdict and severity lowered; synthesis summary, I-1, critical list, headline table rewritten | group_B, 06, claims.json | B-03 | yes |
| 2 | Ref. 15 described as not supporting "stiff" skyrmions; said to report polar-lattice breakdown itself | B-06 Supported (Minor → none); B-07, B-09 wording; ref note and C-002 corrected | group_B, ref_15, citations.json, 06 | B-06, B-07, B-09 | yes (B-06: Partially Supported → Supported) |
| 3 | E-02 rated as contradicted and Major | lowered; moved to minor points; I-4 now E-04 only | group_E, 06 | E-02 | yes |
| 4 | B-05 marked Unsupported although a narrower form holds | Partially Supported | group_B, 06 | B-05 | yes |
| 5 | Defences not recorded for A-05, E-04, E-05, F-02; group summaries | added; counts updated | group_A, B, E, F | — | no (E-04 confidence) |
| 6 | Ref. 11 correction missed; cited sources without entries | notice added; C-011 to C-017 added | ref_11, 01, citations.json, 06 | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the withdrawn description of ref. 15.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 and C-012 (existence of the corrigendum and correction, from the records only); C-013, C-015 (noted as not opened; method-practice remarks on GPA are the reviewer's judgement); C-014 (B-05 mentions it as not opened); C-016 (B-07 mentions it as not opened); C-017 (C-04 mentions it as not opened). No verdict or severity rests on any of them. Abstract-only sources (C-003, C-007, C-008, C-010) are confirmed at that level; refs. 1, 6, 11, 15, 23 and the lensing paper were read as repository or preprint copies.
