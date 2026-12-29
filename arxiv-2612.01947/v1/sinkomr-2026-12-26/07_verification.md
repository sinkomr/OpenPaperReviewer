# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the review folder, not the reasoning behind them)
Web access: yes (several publisher hosts blocked; OpenAlex, Europe PMC and Crossref worked)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Beese and Mohr 2011 [46] | metadata | could not open | none | removed from the basis of E-05, which rests on the paper |
| C-007 | Sohrabi et al. 2020 [21] | metadata | could not open | none | stays unverified |
| C-008 | Zotov et al. 2025 [23] | none | could not open | none | stays unverified; A-03 remains Cannot Evaluate |

Valid: C-001, C-002, C-003 (record and abstract; unverified for the paper's use), C-004, C-005 (record and abstract; unverified for the paper's use) (5 sources).

Record lookup (verify_citations.py): 6 match; C-002 flagged on first author because the reference text had no authors (added); C-008 not found. C-001 was re-opened in full (Europe PMC PMC6702197); it supports the statements the review takes from it, but not the paper's own p.2 use of it, which the Phase 4 note had judged "Supports" (corrected below). The C-002, C-003, C-004 and C-005 abstracts were re-read through OpenAlex.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-07 dip, 230 m/s | 220 MPa | 219 | 3650-59×2.3-3295 | yes |
| A-07 dip, 245 m/s | 170 MPa | 172 | 3760-64×2.0-3460 | yes |
| A-07 dip, 120 m/s | 155 MPa | 155 | 3413-73×2.3-3090 | yes |
| A-05, fit at 10 mm | 2683 MPa | 2683 | 3413-730 | yes |
| C-04, face values after 800°C | 2440, 2030, 2220 MPa | same within 20 MPa | Fig. 14 at 300 dpi | yes |
| D-02, rise in top band | "at least 205 K" | 188-205 K or more | 482.9-295.1; 500-295.1 | no: corrected |
| D-02, adiabatic estimate | 169 K | 169 K | 0.9×1e9×0.7/(7900×472) | yes |
| D-04, flow stress | 4.4 GPa | 4.38 GPa | (300+1700×0.7^0.88)×(1+0.2 ln 1e4) | yes |
| D-04, ratio of C | about 24 | 24.4 | 0.2/0.00818 | yes |
| B-13, microstrain slope | 2.1e-3 | 2.15e-3 | (7.51-4.14)e-3/(3.30-1.73) | yes |

## 3. Quotations

All 40 claim texts were matched against the paper's text by build_claims.py: 36 exact, 4 as words only (B-01, B-08, B-09, C-07; none carries a Critical or Major finding), none missing. The quotations inside the blocks behind Critical and Major findings were compared by hand with the text; no error found.

## 4. Consistency

No mismatch between blocks, synthesis table and claims.json before the changes. claims.json was rebuilt from the registry and blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | The α(110) line is absent as received and present at all four velocities; α' forms in 321 under dynamic compression | yes: δ-ferrite alternative, single line, p.17, no magnetometry | none | — |
| E-01 | p.9 says "may indirectly indicate"; zone D looks multi-grained and 25 g indents are 15-20% softer | yes: no EBSD or data for zone D before annealing | none | — |
| E-05 | p.23 words it as "likely" and cites [46] | partly | answered with evidence (no stress state computed; conclusion 1 is unhedged) | — |
| C-04 | Only 120 and 245 m/s are compared in the micrographs; 245 is softer than 120 | no | verdict lowered (Contradicted to Partially Supported), severity Critical to Major | Fig. 14a,c (p.15): 2220 against 2440 MPa, so a narrower form stands; the minimum does not |
| E-02 | The simulation shows strain concentrated at the face only at high velocity | partly, and judged too weakly | verdict lowered (Contradicted to Partially Supported), severity Critical to Major | p.20 and Fig. A2b,d: the narrower model statement stands. The old reasoning from annealed-zone length does not refute it |
| B-07 | The claim reports what was seen on identically prepared sections | no; B-14, a like null observation, was accepted | verdict lowered in weight (Partially Supported to Supported), severity Major to none | p.5 and p.10, Fig. 9: no conclusion rests on a velocity threshold |
| E-03 | p.17 reaches slip and twinning by excluding refinement and martensite | partly | verdict Partially Supported to Supported, severity Major to none | p.17 item 2, Figs. 8, 11c, 12: no competing mechanism of comparable size is indicated, and the claim gives no shares |
| A-04 | p.8 itself gives 3100-3220 MPa at 10 mm; "away" may mean the unmeasured rear | partly | severity lowered Major to Minor, confidence High to Medium | p.8 and conclusions (p.24): neither conclusion uses the sentence |
| A-07 | The fall from the near-surface peak is about 600 MPa at 230 m/s | yes | none | — |
| B-05 | The methods describe magnetometry that could give the number | yes: no reading reported | none | — |
| C-01 | "Significant" change refers to general recrystallization; p.13 reports the local regions | yes: the abstract omits them | none | — |
| C-06 | p.15 gives only that the zone exceeds 11 mm; the trend with velocity is clear | yes: narrower trend accepted | none | — |
| D-01 | p.17 and p.20 say it is a simulation; Fig. A2 shows shapes side by side | partly | answered with evidence (p.18 claims experimental support; no comparison reported) | — |
| D-02 | The map is consistent with about 200 K | partly, with a wrong band calculation | reasoning corrected, confidence High to Medium; verdict and severity kept | — |
| D-04 | The parameters were determined from over 300 combinations against final shape | yes: no residual, reference rate or melting temperature | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-04 rated as if no narrower form stood | Partially Supported, Major | group_C, synthesis, claims.json | C-04 | yes |
| 2 | E-02 dismissed the simulation and argued from the annealed-zone length | Partially Supported, Major; reasoning rewritten | group_E, synthesis, claims.json | E-02 | yes |
| 3 | B-07 held to a stricter standard than B-14 | Supported | group_B, synthesis, 05_methods, claims.json | B-07 | yes |
| 4 | E-03 lowered for missing quantification of a claim that gives none | Supported | group_E, synthesis, claims.json | E-03 | yes |
| 5 | A-04 rated Major though no conclusion uses it | Minor, confidence Medium | group_A, synthesis, claims.json | A-04 | no (severity) |
| 6 | D-02 said a 500 K peak means a rise of at least 205 K; the top band starts at 188 K | Corrected; confidence Medium | group_D, synthesis, claims.json | D-02 | no |
| 7 | C = 8.18e-3 carried the citation C-004, whose abstract gives no values | Marked as the paper's figure, not checked | group_D, synthesis, citations.json | D-04 | no |
| 8 | Reference note on [22] said the source supports the paper's corrosion statement; it reports the opposite | Citation verdict Contradicts; stated in synthesis section 6 | ref_22, synthesis, citations.json | none | no |
| 9 | Unverified C-006 listed in the basis of a Critical finding | Removed from basis | group_E, claims.json | E-05 | no |
| 10 | C-002 reference had no authors; synthesis said [20] could not be read though its abstract was | Corrected | citations.json, synthesis | E-06 | no |

Final sweep: no source was found to be nonexistent or misattributed; a search of the phase files found no remaining statement that relies on a source for more than was read.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 [86] (abstract only; microcracks at similar velocities, no claim verdict rests on it); C-005 [20] (abstract only; onset strain and 301LN rate figures quoted by the paper); C-006 [46] (record only; the paper's triaxiality explanation); C-007 [21] (record only; onset, rate and compression effects quoted by the paper); C-008 [23] (not reached; the comparison value in A-03). No Contradicted verdict or Critical severity rests on any of them.
