# Verification log

Done in a fresh context: yes
Web access: yes (arXiv, OpenAlex, Crossref; most publisher hosts blocked)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Ederer and Komelj | full_text | error | misattributed (year) | year 2007 changed to 2006; E-05 re-judged because its B-B pair is Cr-Cr |
| C-004 | Tomiyasu et al. 2004 | abstract | could not open (full text) | — | kept as unverified |
| C-005 | Zhu et al. 2021 | metadata | could not open | — | kept as unverified; F-04 stays Cannot Evaluate |
| C-006 to C-017 | paper references mentioned by title or number | metadata | could not open (not attempted beyond the record) | — | added to the table as unverified |

Valid: C-001 (abstract re-opened on OpenAlex, quotation confirmed), C-003 (abstract re-opened, quotation confirmed). C-002 was re-read from the arXiv source (2 sources, plus one corrected).

Records: `verify_citations.py` matched all but the lookups rate limited (HTTP 429): C-003, C-006, C-009, C-010, each then confirmed on OpenAlex. Its "year" mismatch for C-002 is the correction above; its C-001 and C-004 title notes are markup in the registry title.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02, I-1 | Kd 1.7, 3.0, 4.3, 5.7 x 10^-4, "rises 3.4-fold" | 2.0, 2.4, 4.6, 4.0 x 10^-4 (2.3-fold, not monotonic) | Kd = (y - (1-f)c) f/(1-f), c = 4e-4, f from Table S4 (0.280, 0.216, 0.260, 0.194). The earlier figure used f = 0.25 throughout | no; corrected |
| E-02 (ZAO32) | not stated | free Mn negative at y = 0.08 and 0.16 % | (1-0.359) x 0.32 = 0.205 > 0.08; (1-0.333) x 0.32 = 0.213 > 0.16 | added |
| E-11 | 0.36; Mn/Cr 0.25 or 0.125 | same | 0.627/1.7476 = 0.359; 0.08/0.32; 0.08/0.64 | yes |
| E-12 | Mn = Cr at lowest Mn | same | per ZnAl2O4: Cr 2 x 0.0004, Mn 0.0008 | yes |
| E-12 | Kd about 2e-5 to 1.6e-4 (unit not stated) | 0.9 to 3.5 x 10^-4 in the units of the paper's Kd | c = 8e-4 per formula unit | restated |
| E-03 | ln(1/Kd) 7.5-8.7 | 7.7-8.5 | from the corrected Kd | corrected |
| A-06 | 1.0 nm; 1.4 nm one species | same | n = (16 x 0.0032 + 8 x 0.004)/529 A^3; 0.554 n^(-1/3) = 10.3 A; Mn alone 14.1 A | yes |
| E-05, C-002 | J_BB/J_AB about 2.0 and 1.5 | same | 3 u S_A/(4 S_B): 3 x 1.6 x 2.5/6; 3 x 2.0 x 1.5/6 | yes |
| E-06, E-05 | 2.86 A; 3.35 A | same | 8.088 x sqrt(2)/4; 8.088 x sqrt(11)/8 | yes |
| C-02 | B 833.6, 708.6; falls 13-18 % | 833.6, 708.6; falls 12-18 % (0.04 % Cr), 8-15 % (0.32 % Cr) | Eq. S5 applied to Table S3 | lower bound corrected |
| D-01, D-04 | 1.47; mean 0.25 | same | 1.7476/1.192; mean of eight ratios 0.2525 | yes |
| B-09 | spikes about 15.5, 16.6 | same | read again from Fig. S4 | yes |
| B-12 | 0.12 > 0.08 > 0.16 % | same | read again from Fig. 6a | yes |
| B-07 | 6.8 | same | 88000/13000 | yes |

## 3. Quotations

All 50 claim texts were matched against the plain-text extraction: 43 exact, 3 as words only (B-09, C-03, D-02), 4 not found (E-03, E-06, E-10, F-05). E-03, E-06, E-10 and F-05 were checked by hand against the text and are verbatim (symbols and hyphenation defeat the match). B-09, C-03 and D-02 differ only in symbols. The short quotations in E-08 ("We speculate") and F-03 ("remains unclear") are verbatim.

## 4. Consistency

No disagreement was found between blocks and synthesis table before the changes below; `claims.json` was rebuilt from the registry and blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 | the claim says "can form"; Cr EPR loss and PLE shift show Mn perturbs Cr | yes, I-1 and B-04 | none | — |
| E-02 | Table S4 gives (2-5) x 10^-4, a modest range for single powders | no; the review had mis-derived the values | numbers corrected; verdict lowered to Unsupported; stays Critical | Sec. IV, Eq. 1 and Table S4: the stated range reproduces for ZAO4, so it is not contradicted; it is still not established (2.3-fold, ZAO32 impossible) |
| E-11 | the count is applied only to ZAO4, where Mn is not less than Cr | partly | answered with evidence | — |
| C-06 | symmetry lowering by a neighbour is textbook; excitation dependence and ZPL/PSB agree | partly | answered with evidence (ZPL/PSB) | — |
| E-08 | the fall of visible Mn shows re-partition | no | verdict lowered Unsupported to Partially Supported, Critical to Major | Fig. 7c and Sec. II.C: visible Mn falls while nominal Mn rises, so the narrower statement stands; octahedral configurations and quenching do not |
| F-05 | worded "can"; optima coincide roughly with a change in Mn speciation | yes, block | none: the design implication rests on the association model (E-01) | — |
| E-05 | the chromite B-B value is Cr-Cr, not Mn-Cr | no | verdict lowered Contradicted to Unsupported; stays Major | Sec. III states the ratio for Mn positions; the source gives no edge-sharing Mn-Cr value |
| C-03 | E1 moves and E2 does not, which is a change of B | no | verdict lowered to Partially Supported; stays Major | Table S3, Eq. S5: the fall of B holds; attribution to pairs does not |
| E-09 | maxima one grid step apart; the argument needs only the decreases | no | verdict lowered to Partially Supported; severity Major to Minor | Sec. III ("more specifically the decrease in the PL and EPR intensities"), Fig. 5a, 7c |
| E-12 | even at equal Mn and Cr, pairs do not exhaust Mn | no | severity Major to Minor | Sec. III: 0.75 x Cr stays below Mn, so "limited by chromium" holds |
| F-03 | the paper says the stage is unclear; the sentence is an aside | partly | severity Major to Minor | Sec. IV ("remains unclear"; pairs can equilibrate during annealing): no other conclusion rests on it |
| B-06 | the series is declared qualitative | no | severity Major to Minor | Sec. II.C: "reported qualitatively and is not used for the quantitative analysis" |
| B-07 | same; nothing in abstract or conclusions uses it | no | severity Major to Minor | Sec. II.C, same sentence |
| B-01 | XEOL agrees, equal masses, both series | yes, B-01 | none (wording on 0.08 % softened) | — |
| B-02 | both series shift to higher optimum | yes | none | — |
| A-07, C-05 | no sharp Mn2+ lines in Cr PLE | yes, I-5 | none | — |
| D-01 | DPPH reference and per-mass normalization | partly | block corrected (per-mass normalization is stated); severity kept | — |
| D-07 | anisotropy could spread pair lines | partly | answered; I-1 wording narrowed | — |
| B-11, E-07, E-03, F-02 | assignments follow literature; test is of predicted pairs | yes | none (F-02 wording corrected) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Kd series used a flat quarter and was said to rise 3.4-fold | recomputed from Table S4; ZAO32 argument added | group_E, 06 | E-02, E-03 | E-02 Contradicted to Unsupported |
| 2 | chromite B-B exchange read as if Mn-Cr | stated as Cr-Cr | group_E, ref_53, 06, citations | E-05 | Contradicted to Unsupported |
| 3 | narrower form of a headline claim not considered | re-judged | group_E, 06 | E-08 | Unsupported to Partially Supported |
| 4 | near maxima called contradiction | re-judged | group_E, 06 | E-09 | Contradicted to Partially Supported |
| 5 | B fall rejected along with its attribution | separated | group_C, 06 | C-03 | Unsupported to Partially Supported |
| 6 | over-rated severities | lowered (see 5) | blocks, 06 | B-06, B-07, E-12, F-03 | severity only |
| 7 | "no mass" reported for EPR; "mostly the same emitter" | corrected to per-mass normalization; two of four pairs | group_D, group_F, 05, 06 | D-01, F-02 | no |
| 8 | B fall lower bound 13 % | 12 % | group_C | C-02 | no |
| 9 | references mentioned but missing from the citations table | C-006 to C-017 added | citations, 06 | — | no |
| 10 | C-002 year | 2006 | citations | E-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (C-002 is kept in its corrected form).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 (the chromite fit values are taken second-hand from C-002; E-05), C-005 (lifetime report; F-04, Cannot Evaluate), C-006 to C-017 (titles or records only: remarks on refs 35, 38 and 49, and context in B-01, B-05, B-09, B-10, B-11, E-02, E-07). No Contradicted verdict or Critical severity rests on an unverified source.
