# Verification log

Done in a fresh context: yes (a separate agent with the phase files and sources, not the reasoning that produced them)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008, C-009, C-012, C-013, C-015, C-016, C-017 | paper references [27], [28], [33], [34], [36], [14], [15] | metadata | not opened | — | added to the table as unverified; no verdict rests on them |
| C-010, C-011, C-014 | paper references [29], [30], [35] | none | could not open / not opened | — | added as unverified; no verdict rests on them |

Valid: C-001 to C-007 (7 sources). Quotations for C-001, C-002, C-004 were matched in the downloaded texts, C-003 by hand (ligature), C-005 to C-007 against abstracts re-fetched from OpenAlex. The record lookup matched 14 entries; two have no identifier and C-014 (ref. [35]) has no registry record. C-003 carries an addendum on its record, which does not touch the statement it is cited for. These entries C-008 to C-017 were missing from the table although the verdict blocks mention the works.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, Fig. 5 stars (c, w, h) | (10.1, 16.5), (15.6, 6.9), (15.25, 0.65) | (10.13, 16.45), (15.61, 6.87), (15.23, 0.63) | embedded image; axis ticks at 19.78 and 22.91 px/unit; star bounding box with point-symmetry correction | yes |
| D-05, ref. [37] Fig. 7 stars (c, w, h) | (10.2, 16.4), (15.7, 6.9), (15.1, 0.45) | (10.26, 16.37), (15.71, 6.81), (15.16, 0.42) | same method, 19.0 and 21.91 px/unit | yes, to 0.1 |
| D-05, offsets | 0.2 or less, "within reading and overlay uncertainty" | 0.15, 0.12, 0.22 | Euclidean distance of the pairs above | partly: calculated-cluster centroids agree to 0.04, so the offsets exceed reading uncertainty; corrected |
| D-05, star size | not stated | 2.1 units | 41 px / 19.78 | added |
| B-04 | one spectrum per 14.4 min; at least 200 points per spectrum | same | 1440/100; 20000/100 | yes |
| D-02 | PC1 + PC2 = 66.6 % | 66.6 % | 42.8 + 23.8 (Fig. 4a) | yes |

## 3. Quotations

The claim check over 32 claim texts found 28 exactly and 2 as words only (B-03, B-04); B-01 and E-04 were not found because of a hyphenated line break and interleaved caption text, and were checked by hand as verbatim. The quotations from the paper in the D-05, C-04 and D-08 blocks were checked against the text and are verbatim. The wording attributed to ref. [37] in D-07 ("unknown samples is future work") was looser than the source and was reworded.

## 4. Consistency

No verdict, severity or confidence differed between blocks, synthesis table and draft `claims.json` before this phase. Blocks B-05 and C-05 pointed to D-06 or D-07 where D-05 was meant; corrected. `claims.json` was rebuilt with the script after the changes.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 (was Critical) | The text and caption state PIONEER measured the points; the same materials, processed alike, should project where ref. [37] found them; the stars are not at identical coordinates; [37] states no source for its c-BN and w-BN spectra; Fig. 1 shows measured c-BN spectra; the abstract claims only that the analysis can be applied | partly | verdict kept (no spectrum or processing is shown); severity lowered to Major; headline set to no; wording on positions and on NewSUBARU narrowed | Abstract, sentences 9 and 10: the title and abstract claims do not depend on PIONEER data having been analysed, so they stand in the form E-01 and E-02 already give them if D-05 is right |
| B-05 | Fig. 1 shows two maps with many spectra; p. 3 gives a daily rate | yes | none | — |
| B-06 | Fig. 1 spectra show clear c-BN structure, especially at the N K edge | yes | none | — |
| C-03 | p. 5 and Fig. 3 describe the model; side arrows are annotation, and the graph is "primarily" causal | partly | answered in the block; kept, because a tier-2 central data-model claim is shown only as a drawn schematic | — |
| C-05 | Provenance follows from linked records; p. 6 says results can be traced back | yes | none | — |
| D-06 | Ref. [37] reports all three measured spectra aligning with their clusters | yes | none | — |
| D-07 | The sentence is a prospect following from D-06 | yes | none | — |
| D-08 | Fig. 3 says only "Suggests" a "New Material Candidate" | no | answered in the block; kept, since p. 6 states discovery without qualification | — |
| E-01 | The abstract offers the ML part as previously reported and applicable | partly | answered under I-1; kept, since "integrates" is not shown by any dataset and p. 7 repeats it | — |
| E-02 | The sentence speaks of a foundation and of future planning | yes | none | — |
| E-04 | A general closing remark about automation, not a measured result | partly | kept: it asserts "significantly" in the conclusions without a measure | — |

The one Contradicted verdict (C-04) was also tested. p. 5, "designed primarily based on the causal relationships between data", and the causal chain of Fig. 3 support the rule in a narrower form: lowered to Partially Supported, confidence Medium; severity stays Minor.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-05 marked headline although the abstract does not rest on it, so rated Critical | headline no; Major | registry, group_D, synthesis, ref_37, claims.json | D-05 | severity only |
| 2 | Star positions said to agree within reading uncertainty | offsets stated, with calculated-point agreement and star size; proximity said not to decide origin | group_D, ref_37, 05_methods, synthesis | D-05 | no |
| 3 | NewSUBARU statement attached to the Fig. 7 spectrum | attributed to the Fig. 2b spectrum, whose peaks reappear in Fig. 7a | group_D, ref_37, synthesis | D-05 | no |
| 4 | p. 5 "primarily" not considered | added; verdict and confidence revised | group_C, synthesis, claims.json | C-04, C-03 | C-04: Contradicted to Partially Supported |
| 5 | Wrong claim ids; D-07 source wording; calculated set described as vacancy-only; Fig. 3 wording omitted | fixed | group_B, group_C, group_D, synthesis | B-05, C-05, D-07, D-08 | no |
| 6 | Mentioned works missing from the citations table | C-008 to C-017 added as unverified | citations.json, synthesis | A-04, B-02, B-07, C-03, E-02, E-03, E-04 | no |

Final sweep: no source is marked as an error; the phase files were searched for the superseded positions wording and severity.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 to C-011 (C-03: they are general database references), C-012, C-013 (E-02), C-014, C-015 (B-07, E-03, E-04), C-016, C-017 (textbook citations under A-04 and B-02). Each is mentioned only as what the paper cites, or by title; no verdict depends on one. The supplementary file of ref. [37] was not reached.

## 8. Follow-up check of 2026-12-24: Fig. 5 stars (D-05, I-1)

**Result.** Reuse of the ref. [37] points is not confirmed. The evidence for it is stronger than in the original review, but still only suggestive.

**Who checked.** An AI session separate from the one recorded in `run.json`.

**Positions.** Star centres in the embedded images, each panel calibrated on its own axis ticks. A cluster of calculated points that appears in both figures agrees to 0.01 units.

| Phase | Fig. 5 | Ref. [37], Fig. 7 | Separation |
|---|---|---|---|
| c-BN | (10.11, 16.45) | (10.24, 16.36) | 0.16 |
| w-BN | (15.59, 6.87) | (15.75, 6.81) | 0.17 |
| h-BN | (15.24, 0.63) | (15.17, 0.44) | 0.20 |

**New evidence.** The supplement of ref. [37], which the original review could not reach, shows one h-BN spectrum after four background corrections (Fig. S4e): (15.91, 0.19), (14.83, 0.34), (15.06, 0.92) and (15.20, 0.65). They lie 0.3 to 1.1 units apart. All three Fig. 5 stars are closer to the earlier points than that.

**Why it is not confirmed.**

- The same materials measured again and processed alike should land close together.
- The scatter of a repeat measurement is not reported. If it is 0.15 units per axis, all three would fall this close by chance about 1 time in 8; at 0.45 units, about 1 time in 2,500. The estimate assumes independent, normally distributed offsets.
- The Fig. 5 stars are about 2.1 units wide and appear to be drawn over the plot, so their centres may not be exact.
- No PIONEER spectrum is shown for the three points. Fig. 1 shows c-BN spectra without naming the instrument.

**What changed.** Text of D-05, I-1, one methods entry, the limits and the ref. [37] notes. No verdict, severity or confidence changed. Sections 1 to 7 describe the original review and are left as they were.
