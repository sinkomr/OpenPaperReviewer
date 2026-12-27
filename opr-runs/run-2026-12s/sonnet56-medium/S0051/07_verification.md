# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning that produced them)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Mal'shukov and Chu 2008 | full_text | error | unsupported | patched: C-06, ref_18, synthesis; verdict on C-06 unaffected |
| C-017 | Rao et al. 2024 | metadata | could not open (no abstract from OpenAlex or Semantic Scholar) | none | stays unverified |
| C-018 | Basumatary et al. 2023 | metadata | could not open (no abstract, closed) | none | stays unverified |

Valid: C-001, C-002, C-003, C-005 to C-016 (15 sources). The record lookup matched all 18 records. Quotations of C-001 to C-010 and C-016 were matched against the downloaded source texts, mechanically or by search (C-007 quotation replaced by the source's Eq. (1)); abstracts for C-011 to C-015 were re-fetched from OpenAlex.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01 | RMS at most 0.55 nm for a 1.1 nm range | 0.55 nm | 1.1/2 (Popoviciu) | yes |
| B-01 | Tc 0.17-0.39 K below Nb/Ni | 0.17, 0.39 K | 8.10-7.93; 8.10-7.71 (read from Fig. 1) | yes |
| E-03 | factor five between 2 and 4 K | 5.3 | 0.42/0.08 | yes |
| E-03 (added) | rough/smooth ratio above 100 | 200 | 0.4 Ω / 2 mΩ | yes |
| Methods, Topic 5 | about 25 mΩ·µm² | 25.2 | 0.42 × 0.3 × 0.2 | yes |
| D-07 | sizes differ by 25-50 percent | 26, 52 percent | 1-0.31/0.42; 1-0.13/0.27 | yes (approximately) |

Figure values behind Major and Critical findings (Figs. 4, S1, S2; preprint Fig. 4c) were re-read and agree within the stated reading uncertainty.

## 3. Quotations

All 34 claim texts were matched against the paper text. 30 matched exactly. A-06, D-02, E-01 and E-04 were checked by hand: they differ only by line-break hyphenation or a page break.

## 4. Consistency

No difference between blocks and claims.json before the changes below. claims.json was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-06 | ΔR reverses with current (Fig. 4d), as a current-set moment predicts | yes, in E-01 and D-05 (nonreciprocity, thermoelectric) | none; stays Critical | — |
| E-01 | stray fields and vortices cannot reverse ΔR with current | partly | answered in synthesis I-1; stays Critical | — |
| E-02 | roughness supplies SOC, so it sets conversion efficiency | yes (C-01; efficiency unmeasured) | none; stays Critical | — |
| F-02 | a current- and field-controlled hysteretic device is new | yes, in F-02 | none; stays Critical | — |
| A-02 | device SEM shows the roughness in the barrier itself | partly | severity lowered, Major to Minor | Figs. 3a,c and Fig. 3 caption: the comparison of rough and smooth barriers stands; only a nm-scale measure is missing |
| A-05, A-06, C-02 | higher saturation and coercive field, refs [39, 40] | yes | none | — |
| B-02 | wording says "consistent with"; triplets at Nb/Pt are reported elsewhere | yes (B-04); "confirms" is the claim | none | — |
| C-01 | the paper allows a small SOC in real samples | yes | none | — |
| D-05, F-01 | operationally valve-like | yes | none | — |
| D-06 | coercivity can change from 10 K to 2 K | yes | none | — |
| D-08 | hysteretic ΔR appears in rough devices at two Ni thicknesses, reversal shown at 20 nm | partly | severity lowered, Major to Minor | Figs. 4a,d and S2c,d: reproduction stands; the 40 nm polarity needs a correction |
| E-03 | the matched smooth device here is below about 2 mΩ at 2 K | no | verdict raised from Unsupported to Partially Supported; stays Major | Fig. 4a,b; Results p. 4: the rough-to-smooth difference holds, attribution to roughness alone does not |
| E-04 | the sentence claims only consistency | no | verdict Partially Supported to Supported (Major to none) | Discussion p. 5 ("is consistent with the hypothesis") and Fig. 4b |
| E-07 | the smooth null is observed | yes (D-03) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Edge spin accumulation attributed to the Rashba case of [18]; the source gives it only for cubic Dresselhaus | restated; C-004 marked corrected | group_C, ref_18, synthesis, citations | C-06 | no |
| 2 | D-07 claim text joined a causal sentence with the observation under one Supported verdict | claim text reduced to the observation; the cause stays under C-06 | registry, group_D | D-07 | no |
| 3 | A-02 severity did not allow for the device SEM | Major to Minor | group_A, synthesis | A-02 | severity |
| 4 | D-08 severity too high for a polarity and caption gap | Major to Minor | group_D, synthesis | D-08 | severity |
| 5 | E-03 ignored the matched smooth device as a comparison | Unsupported to Partially Supported, confidence High to Medium | group_E, synthesis | E-03 | yes |
| 6 | E-04 judged a stronger statement than the sentence makes | Supported | group_E, synthesis | E-04 | yes |
| 7 | An inference about out-of-plane fields attached to [41] as if from its abstract | marked as the reviewer's inference | group_A | A-05 | no |
| 8 | Synthesis said stray fields and vortices could explain the signal without addressing its sign reversal | stated which effects could reverse it | synthesis | E-01 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of a source marked as an error in its erroneous sense.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-017 ([38], cited only as unread in the reference section) and C-018 ([40], noted as unread in A-05 and the reference section). No verdict rests on either.
