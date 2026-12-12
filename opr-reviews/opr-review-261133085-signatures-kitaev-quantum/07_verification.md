# Verification log

Done in a fresh context: no. No tool for spawning sub-agents was available in this session, so the whole method, including this phase, was run by a single agent (Claude Opus 5.5). The checks below were made by re-reading the phase files against the paper and the opened sources, and by scripts (quotation matching, table consistency, record lookup), to limit reliance on memory of the reasoning.
Web access: yes

The run was not resumed: the output folder did not exist at the start.

## 1. Sources

No source checked in this phase gave an error, and none that the review relies on failed to open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Sandilands et al., PRB 94, 195156 (2016) | abstract | valid for what the review attributes to it (abstract content only) | — | kept; the review states that the TH ≈ 0.375|K| attribution could not be checked in it, and no negative verdict rests on it |

Valid: C-001 to C-010 (10 sources), each opened in this run; quotations matched to the opened text by script (C-001's quotation contains math glyphs that the text extraction renders differently and was matched by eye to the Fig. 2 caption of arXiv 1703.01081). `verify_citations.py citations.json`: 24 of 24 records match; no notices.

Unverified (metadata only, by design): C-011 to C-024, paper references [10]–[14], [43], [52]–[56], [60]–[62], mentioned in claim blocks as "records checked, not opened". No verdict, Contradicted finding or Critical severity rests on any of them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-03, F-05 | 8 meV ≈ 93 K | 92.8 K | 8×10⁻³ eV / 8.617×10⁻⁵ eV K⁻¹ | yes |
| A-02 | f− ≈ 2.60 and ≈ 2.09 GHz | 2.601, 2.090 GHz | 2.870 − 0.028 GHz/mT × 9.59 (27.86) mT | yes |
| Topic 6 | 27.66 vs 22.66 mT ≈ 0.14 GHz | 0.14 GHz | 0.028 × 5.00 | yes |
| F-05, F-11, §3.1 | 0.375 × |K| ≈ 35 K for 8 meV | 34.8 K | 0.375 × 92.8 | yes |
| F-11 | 50 K needs |K| ≈ 11.5 meV | 133 K = 11.5 meV | 50/0.375 = 133 K; ×8.617×10⁻⁵ | yes |
| F-05 | 5–15 meV ≈ 58–174 K | 58, 174 K | 5/0.08617, 15/0.08617 (meV/K) | yes |
| A-03 | ~30 nm ↔ ~1% yield; 0.3–3% → 58–18 nm | 31.6; 57.7; 18.3 nm | spacing = (yield × 10¹³ cm⁻²)^(−1/2) | yes |
| B table | Γ_ex values (e.g. 10 K: 0.13 ms⁻¹) | 0.134 | 1/4.71 − 1/12.7 | yes |
| B table | Γ_ex at 100 K 0.03 ms⁻¹ | 0.034 | 1/6.66 − 1/8.6 | yes |
| B-06, §3.2 | off-flake T1 changes four-fold | 4.4× | 13.1/2.95 | yes |
| D-06 | fast group relaxes ~100–1000× faster than thin-flake NVs | 3.3–5.8 ms / 8–50 µs ≈ 70–700 | ratio of time constants | yes (order of magnitude) |
| G-04 | 8 nm ≈ 13 layers | ~13 | 8 nm / ~0.6 nm interlayer spacing | yes |
| Appendix A | 15 S, 20 PS, 9 U, 1 C | same | count over `claims.json` | yes |

## 3. Quotations

All 45 registry claim texts and all 33 "Claim (verbatim)" quotations in the scrutiny files were compared with the paper text by script (whitespace, hyphen and glyph normalised). Three registry quotations initially failed because the PDF encodes "α" as a private-use glyph; the quotations were corrected from "−RuCl3" to "α−RuCl3" throughout the review (correction 1). After that, all matched and all are within 60 words. Locations were checked by hand for headline claims.

## 4. Consistency

Verdict, severity, tier and confidence for every claim were compared by script between the scrutiny files, the synthesis Appendix A and `claims.json`: no differences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| F-06, F-07, G-01 (Critical) | "We only say 'consistent with' and 'may be related'; the coincidence of our onset with Raman, neutron and specific-heat scales is suggestive, not a proof." | yes: the verdicts concern the title ("Signatures … revealed by") and the abstract ("the emergence of low-energy fractionalized excitations"), which are not hedged; G-01 notes the hedged body text. The coincidence itself is recorded as F-05, Partially Supported | none |
| F-06 | "The field dependence (C-02) shows enhanced low-frequency spectral weight, as expected for fractionalized excitations." | yes: C-03 — two frequencies, no off-flake control at the higher field, and no model prediction to compare | none |
| B-04 (Major) | "Fig. 2a plainly shows T1 falling below 100 K." | yes: printed values 100 K 6.66, 80 K 6.86, 70 K 6.53 ms are within ~1σ; Γ_ex is flat to ~70 K (group B table) | none |
| B-06 (Major, Contradicted) | "We meant the flake contribution; the off-flake curve accounts for the background." | yes: the sentence as written is contradicted by Fig. S6, and the onset (100 K) and anomaly (160 K) are read from raw T1 | none |
| D-03 (Major) | "Fig. 3b compares all flakes at the same temperature and field." | yes: one flake per thickness; thickness confounded with contact and coverage | none |
| D-06, D-07 (Major) | "η falls gradually from 100 K, i.e. the heterogeneity grows with the magnetic dynamics; a fixed geometry would not do that. Flake-1 also covers the spot and shows one component." | partly: a fixed spread of coupling also produces a falling η and resolvable components as the flake's noise grows; flake-1's noise is weaker and a thin flake conforms better. The slow T1 matching the off-flake T1 is not explained by the authors' reading. Confidence kept at Medium | none |
| E-04 (Major) | "Flake-3 T1 changes near 160 K, matching χ." | yes: the same change of slope occurs off the flake (Fig. S6), and the cited source attributes the bulk 165 K anomaly to a structural transition | none |
| F-05 (Major) | "The abstract claims only consistency with ~8 meV." | yes: Partially Supported records exactly that narrower reading | none |
| F-13 (Major) | as D-06 | yes | none |
| G-03 (Major) | "Micron-scale flakes are local compared with bulk neutron or Raman samples." | yes after correction 2: the block now accepts locality relative to bulk probes; non-invasiveness and nanoscale resolution remain unshown | wording adjusted; verdict unchanged |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Quotations rendered "α−RuCl3" as "−RuCl3" (PDF glyph lost) | Restored "α" in all quotations | 00, 02, 03_scrutiny/*, 06 | all quoting α-RuCl3 | no |
| 2 | G-03 did not credit locality relative to bulk probes | Added that qualification to the Internal evidence | 03_scrutiny/group_G.md | G-03 | no |
| 3 | Blocked-by entries listed for claims that fail on their own evidence (B-09, D-06, D-07, F-05) | Removed; blocked-by kept only where a claim fails because its dependency fails (B-08, F-13, G-01) | 03_scrutiny/group_B, D, F | B-09, D-06, D-07, F-05 | no |
| 4 | F-09 and F-12 used a non-template block form | Rewritten in the full form | 03_scrutiny/group_F.md | F-09, F-12 | no |
| 5 | Phase 1 benchmark for P-35 named a review (Casola et al.) that, on opening, does not state the subtraction practice | Benchmark replaced by the paper's own Eq. 3 (a matter of logic); Casola et al. not cited | 01_checklist_and_references.md | P-35 | no |
| 6 | F-01 and G-03 mentioned paper references only by record | Removed those mentions so that no statement leans on unopened sources | 03_scrutiny/group_F.md, group_G.md | F-01, G-03 | no |

No tier, verdict or severity was changed in this phase, and none was changed to satisfy the validator.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was so marked).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 to C-024 (paper references [10]–[14], [43], [52]–[56], [60]–[62]; records only). They are mentioned for context in B-02, B-07, B-08, C-01, D-01, E-03, F-09, A-03 and D-06, always marked as not opened; no verdict rests on them.
