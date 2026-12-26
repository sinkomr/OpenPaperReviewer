# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the paper)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Schilling et al., Nature 363, 56 (1993) | metadata | could not open (abstract not available) | none | kept as unverified; no finding rests on it |

Valid: C-001 to C-013 (13 sources). The record lookup matched all 14 entries; titles of C-006, C-007 and C-011 were compared by hand. C-013 had been read only in abstract; its preprint was opened in this phase and reports a two-step transition, which changed D-03 (section 6, no. 1). The review's search for a higher nickelate onset (E-03) was not repeated.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-04, Crystal #6 low range | about 1.5 K/GPa | 1.54 | (108 − 73)/(51.5 − 28.8) | yes |
| E-04, Crystal #6 high range | about 0.5 K/GPa | 0.51 (fit 0.54) | (116.5 − 108)/(68.2 − 51.5) | yes, but depends on the split: 1.15 and 1.06 when split at 47 GPa |
| E-04, Crystal #7 | gains about 2 K from 71.1 to 75.2 GPa | 2 K | 112 − 110; from 64.9 GPa it is 11 K, 1.07 K/GPa | yes, but unrepresentative |
| E-04, Crystal #8 | about 1 K/GPa | 1.01 | (103 − 69)/(71 − 37.3) | yes |
| I-1, E-02, Fig. 3a low-temperature feature | step of several ohms below about 20 K | a knee of a few ohms, poorly resolved | read from a 1200 dpi crop; y axis 0 to 200 Ω | reworded |
| D-04, Fig. 3b inset | zero within about ±0.5 mΩ | readings from about −0.3 to 1.1 mΩ | read from the inset | no; now "within about 1 mΩ" |
| Fig. 3c (I-1, D-04) | about 3.1 Ω at onset, 1.6 Ω at 30 K | about 3.1 and 1.65 Ω | read from the panel | yes |
| B-04 | La:Ni 1.25 to 1.37, near 4/3 | −6 % to +3 % of 1.333 | 1.25/1.333; 1.37/1.333 | yes |

## 3. Quotations

All 38 claim texts were matched against the paper's text: 36 exactly. E-05 (hyphenated line break) and E-07 (split across pages 4 and 5) were checked by hand and are verbatim. The Fig. 3c caption pressure (67.1 GPa), the panel labels (68.2 GPa) and ED Fig. 4b (67.1 GPa, 116.3 K) behind D-07 were confirmed on the page images.

## 4. Consistency

`claims.json` was built from the registry and the blocks. No difference between blocks and synthesis table was found beyond the changes below. Counts after correction: 23 Supported, 10 Partially Supported, 2 Contradicted, 2 Cannot Evaluate, 1 Unsupported.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 (Major) | Methods give R1 typically below 4 % for the single-crystal refinements, a powder fit gives Rwp 5.96 %, and an earlier study proposed rock-salt LaO blocks | no; the R1 statement was missed | answered in the block and synthesis; Major kept, since coordinates, occupancies, data and a comparison are still absent | — |
| E-02 (Major) | Field suppression in every crystal shown, onsets only above the transition, "signatures" wording | partly | answered; Major kept: the claim says superconductivity emerges, with no diamagnetism and zero only near 3 K | — |
| E-03 (Major) | The conclusion says Tconset; the 96 K benchmark is an onset too | partly | answered; Major kept: the abstract says "highest Tc", and zero resistance is near 3 K | — |
| E-04 (Major) | Every crystal is still rising at its highest pressure; no plateau is shown; the slowing in #6 rests on one jump between 47 and 51.5 GPa | no | verdict raised to Supported, severity removed | Fig. 5 and p. 5 ("has not saturated up to our highest pressure"): #7 and #8 rise about 1 K/GPa throughout, and #6 split at 47 GPa rises at 1.15 and 1.06 K/GPa |
| E-05 (Major) | The conclusion calls the coordination "a promising structural motif" | no | answered; Major kept: the abstract says the findings "identify" it | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 rested on C-013's abstract not mentioning two steps; its full text reports a two-step transition, and the claim says only that such transitions have been reported in films | D-03 rewritten; C-013 confirmed; C-010 judged as supporting | group_D, ref_37, ref_48, synthesis, citations | D-03 | yes: Partially Supported (Minor) to Supported |
| 2 | E-04 overstated the flattening: it depended on the chosen split point | E-04 rewritten; problem I-4 removed; summary, section 2, headline table and methods updated | group_E, 05_methods, synthesis | E-04, E-06 (wording) | yes: Partially Supported (Major) to Supported |
| 3 | The review said no single-crystal refinement information was given or referred to; Methods (p. 9) quote R1 below 4 % | stated wherever the point is made | 00_extraction, group_C, 05_methods, synthesis | C-02 | no |
| 4 | The low-temperature feature below the transition was described as a clear step of several ohms | reworded as a small, poorly resolved knee | 00_extraction, group_D, group_E, 05_methods, synthesis | D-02, E-02 | no |
| 5 | D-04 zero-resistance noise given as ±0.5 mΩ | "within about 1 mΩ" | 00_extraction, group_D | D-04 | no |
| 6 | Ref. 39 was mentioned in the synthesis without a citations entry | added as C-014 | citations, synthesis | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (ref. 39); only the statement in the synthesis that it was confirmed as a record. The 134 K value was checked in ref. 38 (C-005).
