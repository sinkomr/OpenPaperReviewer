# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Yamada and Sakata 1986 | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-013 | Chubukov and Jolicoeur 1992 (record for the paper's ref. 5) | metadata | could not open | — | stays unverified; record match only |
| C-014 | Plumer and Mailhot 1995 (closest record for ref. 36) | metadata | could not open | — | stays unverified |
| C-015 | Ref. 30, Xu et al. 2024 | metadata | could not open | — | stays unverified |
| C-017 | Ref. 37, unpublished | none | could not open | — | entry added (it was cited but not in the table) |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-016 (12 sources).

How they were checked:
- Every recorded quotation was found mechanically in the copy of the source downloaded in this run.
- The record lookup matched the DOI entries. Its arXiv queries mostly timed out or were rate-limited, so the ten arXiv records (title, authors, journal reference) were confirmed from the arXiv abstract pages instead. The two year mismatches it reported (C-009, C-010) are preprint year against journal year.
- The statements attached to C-002, C-003, C-004, C-005, C-006, C-008 and C-009 were searched in the text: ref. 39 reports no linear law in its Y phase, ref. 41 does not mention supersolids, ref. 38 does not discuss entropy release, ref. 43's preprint does not mention the Rb compound.
- The paper's refs. 10 and 29, noted in Phase 1 as not found, are not relied on; the note now says "not located in this run".

## 2. Numbers

Recomputed from marker positions and lines in the vector drawings of the paper's figures.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, I-1: logistic fit to Fig. 8 | χ² = 3.6, 11 d.o.f., no point over 1.3 bars | 3.63; largest residual 1.28 bars (18 T) | 4-parameter least squares on 15 points, bar 0.041 | yes |
| D-04, I-1: "structure in the derivative comes from the interpolation" | — | point-to-point slopes 0.039, 0.033, 0.076, 0.021 per T between 13.5 and 22 T | differences of adjacent points | no: the points do show a flattening and step, at about the size of the bars |
| D-06: dM/dH extrema | 0.152 max, 0.095 min, 63 % | 0.153, 0.095, 0.11 at 10.2, 15.3, 18.1 T; 62 % | derivative curve | yes |
| D-05: fractions | 0.38, 0.68 | 0.380, 0.677 (over 26 T value: 0.376, 0.670) | marker heights | yes |
| D-05: 2/3 crossing with a Van Vleck term | 15.4 to about 14 T | 15.4 to 14.3 T | slope 0.0138 per T over 22–26 T removed, renormalized | yes |
| D-07: line through 20–26 T gaps | 2.4 K/T, zero near 15 T | 2.45 K/T, 14.7 T | gaps 13.5, 17, 22.5, 28 K | yes |
| B-04: widths at 0.5 T | 0.10, 0.13, 0.15 MHz | 0.097–0.104 (1.7–4 K), 0.133–0.136 (1.0–1.4 K), 0.154–0.162 (≤0.5 K) | half-maximum width of each trace | yes |
| B-05: exponents | 1.00 (2 T), 1.12 (4 T), 0.86 (1 T) | 1.01 ± 0.08, 1.13 ± 0.05, 0.85 | log–log fit, same ranges | yes |
| B-08: θCW/TN | 23–28 | 52.3/2.3 = 22.7; 52.3/1.85 = 28.3 | — | yes |
| C-05: refit within "below TN" of Fig. 5 | T^5.2 against activation at 11.5 T, 0.089 / 0.090 | T^5.1, 0.081 / 0.080 (1.0–2.35 K) | rms in ln(1/T1) | yes |
| C-05: "a power law fits better at 8 T"; "no window is stated" | 0.093 / 0.238 over 1.0–3.1 K | over the drawn window 1.6–3.1 K activation wins, 0.050 / 0.090, Δ = 7.7 K; at 11.5 T (1.2–3.1 K) 0.062 / 0.195 | Fig. 7b solid lines give the windows | no: the earlier comparison used windows the paper did not use |
| C-02 | 1.85 K "not 2.0 ± 0.2 K" | 1.85 K lies inside 1.8–2.2 K | — | no |
| C-03, C-04, D-08: TN from Figs. 5 and 9 | as tabulated | same values within 0.05 K; both Fig. 9 series carry ±0.5 K bars, which the review had noted for one only | 600 dpi render | values yes; reading of significance no |
| D-02: activation parameters | 8.4 K (15.5 T), 28 K (26 T) | 8.6 K, 27.6 K | drawn windows | yes, within reading error |

## 3. Quotations

All 33 claim texts were matched against the paper's text: 30 exactly; A-03, D-06 and D-09 were checked by hand and are verbatim (a stray summation sign, a page break around a caption and a line-end hyphen defeat the match). Other quoted passages in the phase files were matched against the paper and the source texts; none was altered or mislocated.

## 4. Consistency

Before the corrections no verdict, severity or confidence differed between the scrutiny blocks and the synthesis table. `claims.json` was then built from the blocks. "Blocked by" was removed from C-06, D-05 and D-07, which also fail for reasons of their own.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | A 1/T1 peak is the usual NMR sign of ordering; the abstract says it is suppressed around 4 T | partly | stays Major; confidence to Medium (order against freezing is a judgement) | — |
| B-05 | The linear law is clear at 2 T inside the low-field regime | partly | stays Major; confidence to Medium | — (1 T range, β and the 4 T wording are not answered) |
| B-06 | Only a suggestion and a candidate; single crystals are said to be needed | no | verdict to Partially Supported; severity Critical to Major | Secs. III B ("consistent with … further confirmation would require single-crystal measurements"), VI, VII. The gapless, compatible-with reading survives; "suggesting" still has to be weakened |
| B-07 | No peak at 4 T down to 0.3 K; H_C1 said to be imprecise | yes | none | — |
| C-01 | Representative temperature series are shown; 8 T is at its transition at 1.6 K | partly | point about 8 T added; stays Major | — |
| C-03 | The paper itself says the dome is not well established | no | Unsupported (was Contradicted); Major to Minor | Sec. IV B, "although not well established by our data"; abstract and summary do not use the dome |
| C-04 | The ±0.5 K bars of Fig. 9 overlap at every field | no | Partially Supported (was Contradicted); Major to Minor | Fig. 9; the two methods agree to about 1 K, which leaves every conclusion standing |
| C-05 | Fig. 7b shows the windows, over which activation is clearly better | no | Major to Minor | Fig. 7b and Sec. V B ("limited temperature window"); 11.5 T gap stands, with "below TN" and uniqueness caveats |
| C-06 | Activated fits from 8 to 18 T are good over their windows | partly | stays Major | — (nothing at 5 T, no 6 T fit) |
| D-04 | Curve is a guide to the eye; the raw points flatten and step | partly | wording corrected; stays Major | — (abstract drops the caveat) |
| D-05 | Δf is within about one bar of the fractions | yes | stays Major; confidence to Medium | — |
| D-06 | Plateaus are not named in the abstract; verification is asked for | partly | stays Critical and Contradicted; reply added to the block | — (the introduction states them, and dM/dH is at its maximum at 1/3) |
| D-07 | Gap upturn, saturation and the 18–20 T step put a boundary near 18 T | yes | stays Major | — |
| D-08 | The 1/T1-based TN does peak at 10–11.5 T; the dome is hedged | no | Major to Minor; confidence to Medium | Sec. IV B hedge and the Fig. 9 1/T1 series; the comparison is not repeated in abstract or summary |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Said fit windows were not stated and a power law did as well or better, without using the windows drawn in Fig. 7b | Refit and rewritten | group_C, 05, 00, 06 | C-05, C-06 | severity (C-05) |
| 2 | Fig. 9 error bars on the spectral TN values overlooked | Added | group_C, 00, 06 | C-04, C-03, D-08 | C-04 yes |
| 3 | The paper's own hedge on the dome overlooked | Added | group_C, group_D, 06 | C-03, D-08 | C-03 yes |
| 4 | 1.85 K described as outside 2.0 ± 0.2 K; claim half right judged Contradicted | Fixed | group_C, 06 | C-02 | yes, to Partially Supported |
| 5 | "Structure in the derivative comes from the interpolation" overstated | Now: not established within the bars | group_D, 06 | D-04, D-07 | no |
| 6 | Supersolid finding rated as removing the claim, against the paper's hedged wording and narrower sentence | Re-rated | group_B, ref_39, 06 | B-06 | yes |
| 7 | Passage where the paper reads the 10 T peak as stabilization not addressed; 1/3 and 2/3 not distinguished | Added | group_D, 06 | D-06 | no |
| 8 | Two-magnon formulae described more broadly than ref. used shows | Wording now follows the source | group_C | C-05 | no |
| 9 | Ref. 37 missing from the citations table | C-017 added | citations.json, ref_37, 06 | — | no |
| 10 | Refs. 10 and 29 stated as "not found" | "Not located in this run" | 01 | — | no |

Final sweep: no source was found in error, and after the corrections a search of the phase files found no remaining use of the withdrawn statements outside this log.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-001 (powder-pattern analysis as a benchmark), C-013 (author list of ref. 5), C-014 (ref. 36 not found as cited), C-015 (ref. 30, possible source for the Rb compound), C-017 (synthesis and structure). No verdict of Contradicted and no Critical severity rests on them.

Final counts: 5 Supported, 17 Partially Supported, 7 Unsupported, 4 Contradicted, 0 Cannot Evaluate; 1 Critical, 9 Major, 17 Minor, 1 Cosmetic.

Not verified: the figure values are read from drawings, not from the authors' data; the meaning of the error bars is not defined in the paper; the published journal version was not read beyond the abstract recorded in C-016.
