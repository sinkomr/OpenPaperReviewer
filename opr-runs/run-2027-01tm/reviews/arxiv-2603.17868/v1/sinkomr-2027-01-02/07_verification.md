# Verification log

Done in a fresh context: yes
Web access: yes (some hosts refused by the network policy)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Rabuffetti et al. 2008 | metadata | could not open | none | dropped; A-06 now rests on C-020, read in full |
| C-013 | Mortelmans et al. 2020 | metadata | could not open | none | stays marked unverified; C-05 judged from C-003 and the paper |
| C-014 | Tang et al. 2022 | metadata | could not open | none | D-05 stays Cannot Evaluate |
| C-015 | Concepción et al. 2018 | metadata | could not open | none | no verdict rests on it |
| C-016 | Netsou et al. 2020 | metadata | could not open | none | no statement rests on it |
| C-017 | Rodrigues et al. 2023 | metadata | could not open | none | no verdict rests on it |
| C-018, C-019 | Liu et al. 2012; Ferhat et al. 2000 | metadata | could not open | none | background to B-05 only |

Valid: C-001 to C-010, C-012, C-020 (12 sources).

Record lookup (verify_citations.py): the entries it checked match. Recorded quotations of C-001 to C-010 and C-012 were matched mechanically against the saved arXiv copies. C-001, C-002, C-005, C-006 and C-010 were re-read in the passages that carry the findings. C-020 was added in this phase.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-04, mica α over ±1 T | -0.63 to -0.70 | -0.64 to -0.71 | independent least squares on the vector curves of Fig. 6a, G = 8e-9/1.693e-5 = 4.73e-4 S | yes |
| E-04, ±0.25 T | -0.77 to -1.18 up to 30 K | ±0.2 T: -0.79 to -1.56; ±0.3 T: -0.75 to -0.93 | same fit | broadly; text now gives the new values |
| E-04 hand check, 5 K, 1 T | -1.64e-5 and -2.19e-5 S | same | 4.73e-4 × (1/1.036 − 1); 0.89 × 1.233e-5 × 1.99 | yes |
| E-05, SrTiO3 α | -0.82 to -0.55 | same | G = 16e-9/1.520e-5 | yes |
| C-04, C-06 | 5.1e11, 5.3e11 | same | 9e11 × (0.3/0.56 × 3.048/9)^(1/3); 5e11 × (0.3/0.25 × 3.048/3)^(1/3) | yes |
| C-02 | pulses 2-10 average 2.9 | same | (36 − 10)/9 | yes |
| D-11 synthesis | "exceeds the others by 30-50 %" | 30 % and 51 % over BaF2 and Si3N4; 3.5 times mica | 1.540/1.184; 1.540/1.021; 1.540/0.4402 | no, corrected |
| D-09 | 23 % | 23 % | 26.66/21.70 | yes |
| D-10 | 7.5 times | 7.5 | 26.66/3.55 | yes |
| D-07, D-08 | table mobilities; factor 24 | 83.8, 21.7, 26.7, 3.55; 23.6 | σ/(ne); 83.76/3.55 | yes |
| E-08 | p ≈ 1 | 0.95 (mica) | 2 × log10(88/29.5) | yes |
| A-02 | 50-pulse peak 135.1-135.5 | same | peak positions from the vector paths of Fig. 1 | yes |

## 3. Quotations

All 56 claim texts were matched against the paper's text by build_claims.py: 42 exactly, 14 as words only (symbols, subscripts and exponents), none missing. The 14 were read against the layout text and agree. E-07's quotation omitted the hedge "Temperature-dependent measurements further suggest that"; it was added to the registry and the block.

## 4. Consistency

claims.json was rebuilt from the registry and the blocks. The synthesis table was updated for A-08, C-02, C-06, D-10 and E-04. No other differences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-06 | The body only says the signal "has been associated" with Te-poor phases and "may arise" | yes; abstract is unhedged | hedge noted; open source added for the substrate band | — |
| B-10 | Sec. 3.1.4 gives the bare-substrate ordering in words, and cleaved mica is known to be flat | yes: other substrate properties change too | none | — |
| E-07 | The sentence says "suggest", and a surface channel is read from α with [37] | partly | quotation completed; [37] used gating | — |
| F-03 | Mica has the highest mobility and lowest density, favourable for topological transport | yes: neither lever is varied and surface transport is not isolated | none | — |
| A-08 | The claim means the grown films; the 10-pulse SrTiO3 deviation is stated in Sec. 3.1.1 | partly | confidence High to Medium; severity kept, since abstract and conclusion drop the limit and the headline rule applies | — |
| B-09 | Sec. 3.1.3 says the SrTiO3 profile is less well defined but steps match 1 QL | yes | none | — |
| B-11 | The text reports the measurement | yes: the data are absent | none | — |
| C-02 | Sec. 3.2: the SrTiO3 rate starts high and falls; SI Table 2 shows the contrast at 10 pulses | no | verdict lowered to Partially Supported, severity Major to Minor | Sec. 3.2, p. 7, and SI Table 2: a high first-pulse rate is what the paper describes, and the higher uptake on SrTiO3 is shown without the one-pulse values |
| C-05 | Sec. 3.2 names the dichalcogenide framework and says the values exceed most vdW ranges | no; the block said the material class was not stated | statement corrected; severity kept, since the conclusion drops both qualifications | — |
| C-06 | After the same single pulse SrTiO3 has more islands | partly | reply added; confidence High to Medium | — |
| C-07 | Sec. 3.2 explains uptake by charged, active terminations | partly | reply added; severity kept, headline wording must change | — |
| D-03 | Non-equilibrium PLD may give Te vacancies | yes | none | — |
| D-09 | Rank order follows morphology at both ends | yes | none | — |
| D-10 | "Structural disorder" covers porosity | yes, but the grain-boundary part stays unshown | confidence High to Medium; summary reworded | — |
| D-11 | The body says "may be related" | yes | none | — |
| E-04 | HLN is a low-field form and Sec. 2 says low-field curves were fitted; narrow windows give α nearer -1 | only in part | verdict lowered to Partially Supported; severity stays Major | Sec. 2 (low-field fitting): \|α\| of order one survives; the value near -1 still needs the window |
| F-01 | Sec. 3.3 words the link as "may be related" | yes: no link is measured | none | — |
| F-02 | BaF2 is nearly lattice matched yet worse | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-02 judged on an argument the paper answers | Partially Supported, Minor | group_C, synthesis | C-02 | yes |
| 2 | E-04 did not weigh low-field fitting | Partially Supported, Major; window results restated | group_E, synthesis | E-04 | yes |
| 3 | C-05 said the paper does not give the benchmark's material class; it does (Sec. 3.2) | rewritten; temperature range taken from C-003 | group_C, synthesis | C-05 | no |
| 4 | Synthesis said the SrTiO3 density exceeds "the others" by 30-50 % | BaF2 and Si3N4 by 30-50 %, mica 3.5 times | synthesis | D-11 | no |
| 5 | A-06 cited an unread source for the substrate band | replaced by C-020 | group_A, synthesis, citations | A-06 | no |
| 6 | E-06 omitted that [37] reads α near -1 as a surface plus the rest of the film; [37] listed as plain support | added; [37] now "Supports in part" | group_E, ref_37, synthesis, citations | E-06 | no |
| 7 | E-07 quotation omitted its hedge | added | registry, group_E, synthesis | E-07 | no |
| 8 | Confidence too high where experts could differ | Medium | group_A, group_C, group_D | A-08, C-06, D-10 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. C-011 appears only as a removed entry.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (origin of the Fig. 5a ranges, C-05), C-014 (typical PLD transport values, D-05), C-015 (the paper's Te-poor Raman assignment, A-06), C-016 (native defects), C-017 (confinement precedent, A-03), C-018 and C-019 (spiral growth, B-05). No Critical finding or Contradicted verdict rests on any of them. Paper references [22]-[24], [25], [27], [28], [32], [38], [41] and [42] were not read.
