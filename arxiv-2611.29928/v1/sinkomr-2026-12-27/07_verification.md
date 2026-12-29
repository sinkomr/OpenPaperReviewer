# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

`verify_citations.py`: 14 of 14 records match (C-012 title compared by hand; the record carries subscript markup). Opened again for findings on Major claims: the abstracts of C-004, C-013 and C-014. Quotations of C-005, C-006, C-009, C-010 and C-012 were checked against OpenAlex abstracts, C-011 against the preprint text, C-001, C-002 and C-008 against the PubMed Central text.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Xue et al. (2017) | metadata | could not open | | stays unverified; no verdict rests on it |
| C-007 | Cha and Ju (2013) | metadata | could not open | | stays unverified; E-01 and E-04 do not rest on it |
| C-014 | Sebald et al. (2009) | abstract | error | unsupported | statement narrowed in E-05 and methods Topic 7; citation status corrected |

Valid: C-001, C-002, C-004, C-005, C-006, C-008, C-009, C-010, C-011, C-012, C-013 (11 sources). The recorded quotation of C-008 was replaced by one that supports the 1 Hz figure the review uses it for.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, I-1: in-phase residual at 110 Hz | 8.5 nA | 8.5 | 287.3 − 1.45 × 192.3 | yes |
| C-01: share and sensitivity | 3%; 1.9 nA per 0.01 | 3.0%; 1.92 | 8.5/287.3; 0.01 × 192.3 | yes |
| I-1: pad/reference ratio at 110 Hz | 1.49 | 1.494 | 287.3/192.3 | yes |
| C-01, I-1: 90° treatment at 110 Hz | 69 nA | 69.2 | √(287.3² − 278.8²) | yes |
| C-02: ratio 1.34, 10 to 110 Hz | 32, 29, 26, 30 nA | 32.2, 28.9, 25.9, 29.6 | red − 1.34 × blue | yes |
| B-01: fits to Fig. 4a | 30.5, 8.2, 11.0 nA; 25° | 30.52, 8.19, 11.00; 25.4° | `fit.py` rerun | yes |
| B-01: heater-off point of Fig. 4b | not stated before | ratio 1.45–1.46 | reference 11.4/1.45 = 7.9; 11.5/7.9 = 1.46 | added |
| E-05: output and drive-loss estimates | 0.4 nW; 6 µW | 0.40 nW; 5.7 µW | I²/(4ωC); πfCV² tan δ, assumed inputs | yes |
| D-04: τ from phase and amplitude | 27, 90 ms | 27, 94 ms | tan 40°/31.4; √(1/0.32² − 1)/31.4 | yes |
| C-03 (random check) | 76%, 62% | 76%, 62% | 30.5/127.46; 47.9/127.46 | yes |
| D-02 (random check) | 87%, 64%, 42% | 87%, 64%, 41% | (T − 35)/21 read values | yes, within reading |
| B-04 (random check) | 0.40 to 0.82 nA/K | 0.40, 0.55, 0.68, 0.82 | excess/ΔT | yes |

Images looked at again: Fig. 1 (star at about 5 K, about 110 Hz) and Fig. 4 (factor "× 1.45" in panel b only; values consistent with the extraction).

## 3. Quotations

All 32 registry claim texts were matched against the reading-order text with `build_claims.py --paper`: 26 exact, 6 not found. By hand, ignoring spaces and hyphens, A-01, D-01, D-04, E-01 and E-03 match in full (line-break hyphenation); A-05 matches apart from a figure caption that falls between "poling" and "process". None was altered or mislocated. The contact-condition caveat on p.3 and the figure label "Piezoelectric × 1.45" were checked by hand.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. E-05 confidence changed from High to Medium in the block, Appendix A and `claims.json`. No other difference in verdict, severity or confidence.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | The factor 1.45 is the heater-off pad/reference ratio (Fig. 4b, 0.5 K), the mismatch is disclosed on p.3, and a padless reference plus heater-off is a sound separation | no: the review said the factor had no visible basis and that heater-off data gave 1.34 | answered with evidence; wording corrected. Verdict and Major stand: the factor is supported at 5 Hz only, is absent from Fig. 4c, and phase is not used | — |
| C-01 | At 110 Hz the pad current exceeds the reference by 95 nA, and the 5 Hz pad factor need not hold at 110 Hz | yes | none. A frequency dependence of the factor is unmeasured either way; no heater-off or waveform is shown above 5 Hz. Major stands: up to about 10 Hz survives | — |
| C-02 | Fig. 4c plots a monotonic rise, and thermal lag could justify not subtracting in phase | yes (90° treatment) | none. The rise above 10 Hz depends on the untested treatment; Major stands | — |
| D-04 | The claim says "a key factor", p.3 states the contact conditions are uncertain, and interface resistance dominates so thin a stack | partly | answered with evidence: the caveat is now quoted in I-4; the abstract and conclusions drop it, so the rubric's stated-limitation rule does not cap it at Minor. Phase/amplitude argument weakened (single pole does not describe switched contact) and removed from the synthesis | — |
| E-04 | The text gives 5 K and 110 Hz as separate limits, and either measured point still lies beyond prior work | yes | none to severity: the figure's joint point is its headline comparison and must be replaced by two points, which is a narrowing (Major). "Blocked by C-01" removed, since the finding fails independently | — |
| E-05 | A conference paper may call pyrocurrent generation "energy harvesting"; a current from a steady source is shown | yes (what stands) | confidence lowered to Medium (experts may weigh the word differently). Major stands: the headline must be narrowed to current generation | — |

No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Said the factor 1.45 had no basis and that heater-off data gave 1.34, overlooking that the heater-off point of Fig. 4b gives 1.45–1.46 | stated that it matches that point; 1.34 labelled as a fit to Fig. 4a | group_B, group_C, 05_methods, 06_synthesis, figure and `plot.py` label | B-01, C-01, C-02 | no |
| 2 | B-03 and B-05 measured the excess against the scaled reference, which is circular at the heater-off point | restated with unscaled values and the pad current's own rise | group_B | B-03, B-05 | no |
| 3 | C-014 cited for output power being the usual figure of merit, which its abstract does not say | narrowed; marked as reviewer's judgement | group_E, 05_methods, citations.json | E-05 | no (confidence lowered) |
| 4 | E-04 listed as blocked by C-01 although it fails on its own | removed | group_E, claims.json | E-04 | no |
| 5 | E-08 called [4] an earlier driven-cantilever concept the paper cites as prior work, without saying the abstract gives no drive and the paper lists [4] with passive systems | reworded | group_E, 06_synthesis | E-08 | no |
| 6 | 1 Hz correction called "the same correction" as fact | "about what that factor would remove" | 06_synthesis | B-01 | no |
| 7 | Stated-limitation passage behind D-04 not mentioned; single-pole argument overstated | caveat added; argument removed from synthesis and hedged in the block | 06_synthesis, group_D | D-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the unsupported statement.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 (breathing-sensor background citation, no verdict); C-007 (the plotted point of [7] in Fig. 1 and its frequency, noted as unchecked in E-01 and E-04).
