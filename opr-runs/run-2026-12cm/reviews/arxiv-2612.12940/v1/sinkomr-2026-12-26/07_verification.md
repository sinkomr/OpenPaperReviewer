# Verification log

Done in a fresh context: yes
Web access: yes (some hosts refused by network settings, among them bioRxiv)

## 1. Sources

All nine records match on DOI lookup. C-001 was reopened in full text; abstracts of C-002 and C-004 to C-009 were reread through OpenAlex; the reactor concentration range in C-005 was checked on the PubMed Central page.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Ma et al. 2015 | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-004 | Caldwell et al. 2020 | abstract | error | unsupported | control temperature removed from Methods Topic 2 |
| C-006 | Tanaka et al. 1980 | abstract | error | unsupported | Methods Topic 1 reworded as reviewer inference |
| C-007 | Zhou and Jin 2020 | abstract | error | unsupported | Methods Topic 1 reworded as reviewer inference |

Valid: C-001, C-002, C-005, C-008, C-009 (5 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, I-1: extra osmotic pressure, 1x PBS | 0.25, 6, 90 kPa | 0.25, 6.2, 94 kPa | RT[√((0.8f)² + 4·0.16²) − 0.32], f = 0.01, 0.05, 0.20, T = 298 K | yes, rounded |
| E-01: same, 0.25x PBS | 0.99, 23, 240 kPa; ratios about 4, 4, 3 | 0.99, 23, 245 kPa; 4.0, 3.8, 2.6 | same with 0.04 mol/L | yes, rounded |
| E-01: monomer concentration as made | 1.6 mol/L | 1.60 mol/L | 0.284 mL × 0.40 g/mL / 71.08 g/mol per mL | yes |
| E-05: rate ratios and equivalents | 8, 68, 560; 12, 1.4, 0.17 h | 8.2, 67, 550; 11.7, 1.4, 0.17 h | exp[(Ea/R)(1/296 − 1/340)]; 96 h / ratio | yes, rounded |
| E-05: expected change | near or below ±2.5 % | about 5 % at the 12 h end | 11 % × 12/24 = 5.5 % | no, reworded |
| B-02: line fits | 0.87 and 0.24 %/h; intercepts −10, −4 % | 0.87, 0.24; −10.5, −4.4 | least squares on 24–96 h | yes |
| B-05: standard error | about 4.5 % | 4.4 % | √(9²/6 + 6²/6) | yes |
| B-06: ratio | about fourfold | 3.8 | 72 / 19 | yes |
| C-01: diameter ratio | 1.29 (isotropic 1.20) | 1.30 (1.20) | 6.9 / 5.3; 1.72^(1/3) | corrected to 1.30 |
| C-03: diameter change | about 0.25 mm | 0.3 mm | 5.8 − 5.5 | corrected |

Values read from Figs. 2 and 4 were compared with the page images and agree within the stated reading error.

## 3. Quotations

All 31 claim texts match the paper's text exactly. Quoted strings of 12 characters or more in the synthesis and scrutiny blocks were matched against the paper, the C-001 text and the citation table; none was unmatched. Shorter quotations were not checked mechanically.

## 4. Consistency

No difference in verdict, severity or confidence between scrutiny blocks, synthesis table and `claims.json` was reported before the corrections; `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | "Largely unexplored" allows the listed coating studies; Sec. 1 calls the transfer to synthetic polymer materials an open question | partly | kept Partially Supported, Major (headline rule); confidence to Medium; reply added | — (Sec. 1 also says many applications target synthetic coatings) |
| E-01 | Crosslinker hydrolysis (Sec. 3.1) is itself loss of crosslinks, and weight gain follows | yes: no measurement separates it from added charge | kept Major; added C-009 on the salt response of unaged gels | — |
| E-02 | [23] does report temperature-dependent hydrolysis of chains and crosslinker | yes, for the hydrolysis; not for increased water content | kept Contradicted, Major: the explanation lacks the cited support | — |
| E-03 | The paper only says "might be accelerated" and "likely explanation" | partly | severity lowered to Minor | Sec. 3.1 words it as a possibility; Sec. 4 does not state the mechanism, so its conclusions stand after the support is corrected |
| E-04 | Hydrolysis is degradation, and the change persists | yes (strongest reading) | kept Major: the paper speaks of break-down, which is not shown | — |
| E-05 | "H2O2 only" necessarily means without heating; Sec. 2.4 states room temperature | partly: Sec. 4 generalizes beyond 96 h | kept Major; expected-change wording corrected; confidence to Medium | — |
| E-06 | The sentence names weight change as the indicator | yes: the indicator is not a measure of scission | kept Major | — |
| E-07 | "Appears", and limited to the cycles tested (Sec. 3.3) | yes: what is stable is the swelling response, not a measured break-down | kept Major (headline rule) | — |
| F-02 | The abstract says only "promising"; Sec. 4 says crosslink density still has to be studied | no | verdict changed to Supported, severity removed | Sec. 4: "for this purpose future systematic studies ... are necessary"; Fig. 4 shows a lasting, graded network change, whatever its chemistry |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-02 faulted for a limitation the paper states | Supported; dependency on E-06 removed; synthesis, methods updated | group_F, registry, 05, 06, claims.json | F-02 | yes: Partially Supported (Major) to Supported |
| 2 | E-03 rated Major although worded as a possibility | Minor; caveat added; listed among minor points | group_E, 06, claims.json | E-03 | severity only |
| 3 | E-05 expected change understated at the low activation energy | reworded | group_E, 06 | E-05 | no |
| 4 | A-01, E-05 confidence High for a judgement | Medium | group_A, group_E, 06, claims.json | A-01, E-05 | no |
| 5 | "Crosslink loss alone gives no such salt response" stated as fact | softened; C-009 observation added | group_E, citations.json | E-01 | no |
| 6 | C-004, C-006, C-007 attached to statements they do not make | reworded; status corrected | 05, 06, ref_12, citations.json | A-02, E-05, E-01 | no |
| 7 | C-008 described as showing alkaline storage | "alkaline conditions" | 06 | E-01 | no |
| 8 | C-01 ratio and C-03 difference slightly off | corrected | group_C | C-01, C-03 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the statements recorded as source errors.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 (ref. [24]). The review only reports that it could not be read (E-03, ref_24, synthesis 3.2 and 6).
