# Verification log

Done in a fresh context: yes
Web access: yes (record lookup only; no source newly opened)

Sources read in Phase 4 were checked against the copies saved then. Fig. 4 was re-digitised from the PDF vector markers; Figs. 3, 5 and 7 were read again from the images.

## 1. Sources

Record lookup (`verify_citations.py`): C-001 to C-008 match. Recorded quotations checked in the saved full texts for C-001, C-002, C-003, C-004, C-005; C-007 checked for the compound (FNLC-919) and the absence of a thermal-history statement. C-006 and C-008 are abstract-only and carry no Major finding.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Bogi and Faetti 2001 [20] | metadata | could not open (not opened) | none | added to the table as unverified; no finding rests on it |
| C-010 | BenchChem web guide [21] | none | could not open (not opened) | none | added as unverified |
| C-011 | Lagerwall 1999 [29] | none | could not open (book) | none | added as unverified; E-10 stays Cannot Evaluate |

Valid: C-001 to C-008 (8 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05 | f·φω 0.37-0.39, 46 Hz-1 kHz | 0.371-0.387 | re-digitised markers | yes |
| D-05 | Fig. 5 1 : 0.88 : 0.46 | 1 : 0.89 : 0.47 | slopes 1.10e-3, 0.98e-3, 0.51e-3 | yes |
| D-05 | Fig. 4 1 : 0.039 : 0.0031 | 1 : 0.039 : 0.0031 | 1.50e-4/3.81e-3; 1.18e-5/3.81e-3 | yes |
| D-05 | 3.4, 0.15, 0.02 V | 3.43, 0.153, 0.023 V | Fig. 4 value / Fig. 5 slope | yes |
| D-07 | fc 0.5, 2.7, about 6 kHz; pole 0.93, 0.37 | 0.54, 2.7, 6.2 kHz; 0.92, 0.37 | f/tan(lag); 1/sqrt(1+(f/6000)^2) relative to 100 Hz | yes |
| D-04 | 43 at 61 Hz, 63 at 101 Hz | 42.6, 63 | 1/0.0235, 1/0.0159 | yes |
| E-07 | 1.6 at 100 Hz, about 30 at 2.5 kHz | 1.6, about 30 | 1.6e-4/1.0e-4; 1.4e-4/4.5e-6 | yes (SmZA value at 2.5 kHz is coarse) |
| C-01 | 58 at 45 Hz, 72 at 101 Hz | 58.2, 71.8 | re-digitised Fig. 2 | yes |
| C-06 | about 9 and 15 | about 9 and 15 | 1.23e-3/1.4e-4; 1.4e-3/0.9e-4 | yes |
| A-02 | 4/π against π/2 | 1.273, 1.571 | single-mode projection | yes |
| A-04 | 6.8e2, 68, 6.8e4 | 678, 68, 6.8e4 | P/(Δε ε0 E0) | yes |
| Topic 3 | 2.0 rad at 0.14 V, γ1 = 1; τd about 1 s | 2.0 rad (paper's prefactor); 1.01 s | Eq. 6 high-frequency limit; d²γ1/(π²K) | yes |

Optics of D-09 and E-06: Eq. 8 is even in θ; with θ = θ0 + θ1(t) the term linear in θ1 is proportional to θ0, and it cancels between equal populations tilting ±θ1. Confirmed.

## 3. Quotations

All 41 claim texts matched mechanically: 30 exact, 10 as words only, 1 not found (C-01). C-01, C-02 and D-05 lose the glyphs ω and φ in extraction; checked against the page images and verbatim. F-01 and F-02 texts carried an added annotation, now moved to the location; A-03 was cut mid-sentence and is now complete. The other words-only matches (A-01, A-03, C-03, C-04, C-06, C-07, D-02, D-09) belong to symbol-bearing sentences and were not all checked by hand beyond the text layout.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after rebuilding with `build_claims.py --write`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-02 | "In some cases quantitative" means scaling laws and the threshold, which agree | no: the block's own strongest reading conceded a narrower form | verdict lowered to Partially Supported; Critical to Major; confidence Medium | p. 6 (Vc = 0.82 Vrms from literature K11, Δε); Fig. 2 inset (1/f at high f); Fig. 5 (linear in V); Fig. 4 upper inset (lag to 90°). The narrower claim stands; magnitudes remain untested |
| D-05 | Figs. 4 and 5 were taken under different conditions | partly | answered with evidence (constant-V statement, p. 6-7; gain-phase relation) | — |
| D-06 | The fall-off with frequency is there | yes | none | — |
| D-07 | "Qualitatively captured": the lag runs 0 to 90° | yes, lag trend accepted | wording of the single-pole argument corrected | — |
| D-09 | Pretilt from rubbed polyimide gives the linear term | partly | answered with evidence | — |
| E-06 | Unequal populations or walls give ω | yes (alternatives) | none | — |
| E-07 | At 15 kHz the ratio can exceed 100 | yes, in the block | added to synthesis | — |
| D-03 | Small 2ω does show Eq. 7's dielectric term is not needed | no | verdict Unsupported to Partially Supported; Major kept | p. 9, Fig. 4 (2ω far below ω). That narrower statement stands; the fit of Eq. 6 does not |
| B-02 | Field is uniform; the 5CB threshold confirms it | no, for the nematics | verdict Unsupported to Partially Supported; Major kept | p. 6, 5CB threshold. Holds for the nematics; not shown for NF |
| E-02 | Ref. [10] shows bookshelf on cooling | yes, but verdict did not reflect it | verdict Unsupported to Partially Supported; Major kept | p. 11 with [10]; cooling half stands, heating half does not |
| E-05 | Same sample, large history effect | yes | none | — |
| F-01, F-03, F-05 | The harmonic contrast is large and real | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-02 rated Critical although a narrower form was stated to hold | Partially Supported, Major, Medium; synthesis I-1, summary, headline table rewritten | 03 group_F, 06 | F-02 | yes |
| 2 | Unsupported used where the review itself gave a narrower form that holds | Partially Supported | 03 groups B, D, E; 04 refs 10, 16, 17; 06 | B-02, D-03, E-02 | yes |
| 3 | "Fig. 5 and the phase inset are mutually consistent with one relaxation" overstated: they differ below about 3 kHz | narrowed; gain-phase argument added | 03 group_D, 06 | D-05, D-07 | no |
| 4 | Confidence Medium on a verdict resting on recalled constants | Low | 03 group_B, 06 | B-03 | confidence only |
| 5 | [20], [21], [29] cited without table entries | added as unverified | citations.json, 06 | B-03, E-10 | no |
| 6 | Claim texts with added annotation or cut short | fixed | 02 | A-03, F-01, F-02 | no |
| 7 | D-04, D-09, E-06 missing a reply or wording implying partial support | sentences added | 03, 06 | D-04, D-09, E-06 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 [20] and C-010 [21] (5CB constants; B-03 uses recalled values, confidence Low); C-011 [29] (E-10, Cannot Evaluate). C-006 [27] and C-008 [30] were read as abstracts only.
