# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 11 of 11 match (C-010's title compared by hand against the OpenAlex record: agrees). Opened in this phase: C-001 and C-005 full text; C-002, C-003, C-004 abstracts (Europe PMC); C-006 abstract (nature.com); C-007 to C-010 abstracts (OpenAlex). C-011 was not reopened; its recorded quotation is used only for the reference check.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Rao et al., Nature 615, 823 | abstract | error | unsupported | E-02 had cited it for "RTN amplitude is what limits level spacing", which the abstract does not say. Sentence narrowed; the RTN criterion is now marked as reviewer judgement. Verdict unchanged. |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-009, C-010, C-011 (10 sources). C-008 and C-010 were also described in D-05 as "single-device studies", which their abstracts do not say; wording corrected (the recorded quotations and records are valid).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, ON/OFF ratios | 10 below 2, 4 below 1 | 9 below 2, 4 below 1 (one 0.98) | column-height reading of fig2.png, panels e and f, 100 positions | yes, within reading error ("about 90" kept) |
| C-06 | means 8.3e-5, 2.6e-5 A; ratios 3.2, 8.6, 3.5 | 8.4e-5, 2.6e-5 A; 3.3, 8.8, 3.4 | same reading | yes |
| C-02 | CV about 29% and 13% for C-001 | 29%, 13% | 0.40/1.36; 0.27/2.09 | yes |
| D-01 | states span about 0.035 to 0.2-0.3 uS | same | Fig. 3c re-read | yes |
| D-01, I-4 | Fig. 3 currents "about 1e3" below Fig. 2 OFF | about 200 to 800 | 2.49e-5 A / (3e-8 to 1.1e-7 A) | no; corrected |
| D-04 | state 16 whiskers about 0.003 to 0.098 uS | same | Fig. 3d re-read | yes |
| F-01 | final current set by last bit | same | Fig. 5a: words ending 0 end near 60-90 uA, ending 1 near 195-290 uA | yes |
| F-02 | -3 V gives high current; SET is positive | same | Fig. 5a, p. 17; Fig. 2a | yes |
| F-03 read | 53-203 nJ (block), 50-200 nJ (synthesis) | 39-203 nJ at 0.7 V, up to 290 nJ at 1 V | 0.7 V x 55 uA x 1 ms; 1 V x 290 uA x 1 ms | partly; now "about 40 to 300 nJ" |
| F-03 write | 600 nJ; 7 nJ | 600 nJ; 7.2 nJ | 3 V x 2e-4 A x 1 ms; 3 V x 4e-4 A x 6 us | yes |
| E-01 | exponents 0.91-1.50, mean 1.17, 10 of 16 within 0.25 of 1 | same | Fig. 4e re-read, sum 18.73/16 | yes |
| E-05 | about 40 ms; 41 s; 123 s | 39 ms; 41 s; 123 s | 160/4096; 4096 x 0.01; 4096 x 0.03 | yes |
| A-02 | 22-32 nm | 21.6-32.4 nm | 0.02-0.03 A/s x 10800 s | yes |
| 05_methods, Topic 6 | Fig. 2 40-360 uS; Fig. 5 90-400 uS | about 0.6-360 uS; 55-440 uS | I/V from Figs. 2e, f, i and 5a | no; corrected |
| B-08 | nonlinearity about 3 | about 3 | Fig. 2a, 0.7 V over 0.35 V, log-scale reading | yes (approximate) |

## 3. Quotations

All 44 claim texts were matched against the paper text: 40 exact, 1 as words only (D-03, numbers and symbols checked by hand), 3 not found by the script (A-01, D-01, D-02). The three were checked by hand: they differ only by end-of-line hyphenation ("surface-absorbed", "well-separated", "pulse-controlled"). Locations of the headline quotations agree with the text.

## 4. Consistency

Before this phase no difference was found between blocks, synthesis table and `claims.json`. All changes below were made in the blocks, synthesis and `claims.json` together (rebuilt with `build_claims.py`); group summary counts were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | Switching without compliance is shown whatever its cause | partly | verdict and severity lowered (Unsupported/Critical to Partially Supported/Major) | p. 7 and Fig. 2a; the narrower claim of compliance-free switching stands, the TiOx cause does not |
| B-09 | No compliance circuit or series selector is used at each crosspoint | no | verdict and severity lowered (Unsupported/Critical to Partially Supported/Major) | p. 7, Fig. 2; part of the circuit overhead is removed, array bottlenecks remain open |
| D-01 | Fig. 4a shows 16 levels separated for 160 s | no (Fig. 4a was not weighed) | verdict and severity lowered (Contradicted/Critical to Partially Supported/Major) | Fig. 4a, p. 15; separation holds on apparently one device, not across devices or cycles |
| D-02 | 4-bit refers to the input words; supplement may hold more | partly | verdict changed Contradicted to Unsupported (the data do not show pulse-set levels rather than conflict with them); severity stays Critical | none: no pulse-programmed multilevel set in the main text (p. 11 states sweeps) |
| F-01 | The whole measured response (all reads) distinguishes the words | yes, but dismissed | verdict and severity lowered (Contradicted/Critical to Partially Supported/Major) | Fig. 5a, p. 17; the trajectories identify all words, the final output does not |
| G-01 | A two-state compliance-free material is a candidate platform | partly | verdict and severity lowered (Unsupported/Critical to Partially Supported/Major) | Fig. 2 and p. 7; the narrower candidate claim stands |
| F-02 | A sign or wiring convention slip; the toggling is unaffected | yes (alternatives) | severity lowered (Major to Minor) | Fig. 5a and p. 17; after a polarity correction the conclusions are unchanged |
| F-03 | Energies come from a separate measurement in Supplementary Fig. 20 | partly | verdict changed Unsupported to Cannot Evaluate; severity stays Major | p. 17 cites Supplementary Fig. 20, not supplied |
| A-01 | TiOx formation is chemically expected | yes | none | — |
| A-06, B-01 | Evidence is in Supplementary Fig. 2 and Note 1 | yes | none | — |
| A-07 | "At par" is meant qualitatively | yes (Fig. 3c against C-001) | none | — |
| B-08 | Nonlinearity for 30 devices is in Supplementary Fig. 7 | yes | none | — |
| C-01 | The yield criterion is stated (p. 8) | yes | none: abstract and conclusions drop the criterion | — |
| C-02 | CVs are stated, and V values resemble ref. 35 | yes | none: current spread remains | — |
| C-07, C-08 | p. 9 says "representative device"; 50-device data are supplementary | yes | none: the abstract states it for the array | — |
| C-11, C-12 | Comparison is by architecture class | yes (C-001 to C-003) | none | — |
| D-04 | Envelopes are relative to each cycle | yes | none | — |
| E-02, E-03 | All 16 traces are shown and stay ordered | yes | none: no amplitude statistics, 160 s only | — |
| F-04, F-05 | State mapping is what is meant by in-memory computing | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Headline severity rule not applied where a narrower claim stands | verdicts and severities as in section 5 | group_B, D, F, G; synthesis; claims.json | B-03, B-09, D-01, F-01, G-01 | yes |
| 2 | D-02 rated Contradicted | Unsupported | group_D; synthesis; claims.json | D-02 | yes |
| 3 | F-02 severity; F-03 verdict and read-energy range | Minor; Cannot Evaluate; 40-300 nJ | group_F; synthesis; claims.json | F-02, F-03 | yes (F-03) |
| 4 | C-006 attribution | narrowed; status corrected | group_E; citations.json; synthesis appendix B | E-02 | no |
| 5 | Refs. 30, 32 called single-device studies | described as their abstracts read | group_D | D-05 | no |
| 6 | Current ratio and conductance ranges | corrected | group_D; 05_methods; synthesis | D-01 | no |
| 7 | Synthesis summary, main problems and headline table | rewritten to match; issues renumbered | synthesis | all above | — |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Access was abstract only for C-002, C-003, C-004, C-006 to C-011.
