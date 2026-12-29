# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Correction to Davis et al. (2022-12-22) | metadata | could not open | — | added as unverified; C-06 keeps Medium confidence |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-012, C-013 (12 sources).

Records were looked up with `verify_citations.py`. C-001 is a DataCite DOI, not held by Crossref, and was confirmed through the Zenodo API. C-010 first showed a year mismatch (preprint 2018, journal 2019); its identifier was changed to the journal DOI, which matches. Recorded quotations were matched against the downloaded texts (C-001 to C-006, C-009, C-010, C-012, C-013) or the abstract returned by OpenAlex (C-007, C-008). For C-004 the preprint values 0.430 and 0.312 and the published abstract (0.118 ± 0.012, real-time heralding) were re-read; no 20 % figure was found in the preprint. C-006 confirms only that the device amplifies SNSPD pulses; no J/bit value was found.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, I-1 | reductions 12.6 to 24.1 % | 12.6, 16.1, 20.2, 22.2, 22.3, 24.1 % | 1 − g2(filtered)/g2(all clicks), released distributions and pseudo-inverse | yes |
| C-04 | released code gives ± 4.9 % | ± 4.9 % | released error function, last term only | yes |
| C-04, I-1 | Poisson error ± 0.9 % (600 s) | ± 1.1 % at lowest power | resampling, about 300 s per run (about 103 s for run 1); released rates are not multiples of 1/600 in general | no: corrected |
| C-03 | heralds 204 → 149 kcps; singles 80.6 → 58.8 kcps | same | 204.1 × 0.3948; 149.2 × 0.3940 | yes |
| C-06 | 27 % for Davis et al. | 27.4 % | 0.118 / 0.430 | yes |
| D-04, B-02 | minima 0.74 and 0.38; widths 220 and 138 ps | same | delay-scan derivative and TDC histogram | yes |
| D-04 | Fig. 5b minimum about 0.33 | about 0.34 | read off Fig. 5b: 3.7/11.0 | yes |
| C-12 | pseudo-inverse mean near 0.46 | not reproduced (heralded all-click mean is 0.80) | Σ n q(n) | no: sentence replaced |
| B-07 | 12.8 mW | 12.8 mW | 15.3 supplied − 2.5 | yes |
| B-09 | 13.86 ns | 13.86 ns | 167.6 − 116.9 − 16.0 − 20.84 | yes |
| C-05 | simulated reductions 22 and 12 % | 21.9 and 12.3 % | released simulation arrays | yes |
| A-01 | passed fraction 0.384 | 0.384 | 31.0/80.8 kcps; TDC area above the cut | yes |
| C-03 (added here) | herald-rate gain at equal g2: 1.03, 1.07, 1.18, 1.28, 1.26 | — | all-click herald rate interpolated in log rate against log g2, highest to second-lowest power; the lowest point needs extrapolation and is left out | new |

## 3. Quotations

All 36 claim texts were matched against the plain-text extraction: 30 exactly, C-09 as words only, and A-02, C-02, C-06, C-08 and D-05 not found. Those six were compared by hand: they differ only in line-break hyphenation, page breaks or symbols. No claim was mislocated among those checked. The paper quotations in the Major findings were compared by hand.

## 4. Consistency

`claims.json` was built from the registry and blocks after the changes below; the validator compares it with the blocks. The synthesis table was updated by hand for B-07, C-03, D-03 and D-04.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 (Major) | The sentence refers to the photon-number statistics of Fig. 4b, so "single-photon heralding probability" is P(1 given herald), 0.394 against 0.395 | no | verdict raised to Supported; severity removed; rate loss kept as a caveat | Sec. III, "For the heralded photon-number statistics … Fig. 4 (b)", and the Fig. 4b caption: the claim is about the conditional distribution, and the paper claims nothing about herald rate |
| C-04 (Major) | "Likewise" carries over "up to"; Fig. 4c shows every power; the error is overstated, not understated | partly | answered with evidence; Major kept | — (the text nowhere says 24 % is the lowest-power value, while the neighbouring 34 % is the highest-power value) |
| C-06 (Major) | 24 % is still comparable to 13 to 27 %, and the paper already lists a higher value | yes, in the block | answered; Major kept, since "favorably" must be withdrawn | — |
| C-07 (Major) | Fig. 3c shows one- and two-photon peaks well separated (minimum about 1 %) | no | answered with evidence; Major kept: no confusion probability is given or compared | — |
| D-04 (Major) | Sec. II states the blurring, Sec. IV proposes integration to improve resolution, and Fig. 5b shows the same circuit separating two from three | partly | severity lowered to Minor | Sec. II, "slight degradation in jitter performance leading to blurring between the peaks for two and three photons"; Fig. 5b; Sec. IV on integration; App. E. It is an outlook on unbuilt hardware, no headline claim depends on it, and a caveat on confusion leaves it standing |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-03 judged against a reading of "heralding probability" that the paper's context excludes | Supported, Medium; herald-rate loss moved to a caveat, with the equal-g2 comparison | group_C, 06, claims.json | C-03 | yes: Partially Supported (Major) → Supported |
| 2 | D-04 severity above what the rubric's test allows given Sec. II and Fig. 5b | Major → Minor, confidence Medium; finding moved to Section 4 | group_D, 06, claims.json | D-04 | severity only |
| 3 | B-07 called Contradicted, but appendix D says the signals "partially" dissipate outside, so 2.5 mW need not equal the 4.9 mW | Partially Supported, Medium: split not derivable | group_B, 05, 06, claims.json | B-07 | yes: Contradicted → Partially Supported |
| 4 | D-03 confidence High although the reading of "n=0,1 and 2+" is a judgement | Medium | group_D, 06, claims.json | D-03 | no |
| 5 | Integration time said to be 600 s from rate granularity; the rates indicate about 300 s | error restated as about ± 1.1 % | group_C, 06 | C-04 | no |
| 6 | C-12 block gave a corrected mean of about 0.46 that does not follow from the data | sentence replaced | group_C | C-12 | no |
| 7 | The Davis correction was relied on as a caveat without a citations entry | C-014 added, unverified | citations.json, 06, ref_35 | C-06 | no |
| 8 | C-010 record mismatch from using the preprint id | journal DOI | citations.json | A-01, A-05 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014, the 2022 correction to Davis et al. (content not read). C-06 and finding I-2 use the 27 % from the preprint, whose 0.118 difference the published abstract repeats; the correction or the published full text could change the baseline, so both stay at Medium confidence. The publisher page refused the request, and the repository copies found by search are on hosts this session's network settings do not allow. Not checked: replay of the raw time-tag streams; the published full texts of the sources read as preprints or abstracts.
