# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Geffroy, thesis (2023) | none | could not open | — | stays unverified; only D-02 touches it, and no Contradicted or Critical finding rests on it |

Valid: C-001, C-002, C-003, C-005, C-006 (5 sources).

Records: the lookup matched C-001, C-002, C-003, C-005 and C-006 (C-006 on a second attempt after HTTP 429); C-004 has no identifier. The quotations for C-001 to C-003 were matched in the saved full texts, with the surrounding passages read for C-001 and C-002. C-005 and C-006 were re-read as abstracts through OpenAlex; the publisher page saved earlier is a browser check, not the article, so their access stays `abstract`.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01 | 1.2×10^5 m/s, 14 times low | 1.22×10^5; 13.5 | sqrt(eWG/(m*Cµ)), G = 7.75×10^-4 S, W = 3×10^-7 m, C = 3.3×10^-10 F/m, µ = 124 m²/Vs | yes |
| D-01 | neµ = 0.073 S, about 90 times 10 G0; then 1.2×10^6 m/s | 0.073 S; 94; 1.18×10^6 | 3.66×10^15 · e · 124; sqrt(ne²d/(m*ε0·12.5)) | yes |
| D-01 | below vF = 2.6×10^5 m/s | 2.62×10^5 | ħ sqrt(2πn)/m* | yes |
| C-04 | v_B = 1.30 against 1.73×10^6 m/s | 1.30; 1.73 | 2·10 µm/15.4 ps; 10/(15.4/2 − 25/13) | yes |
| C-04 | r = 0.19 | 0.195 | (√11 − √5)/(√11 + √5) | yes |
| D-02, D-03, I-3 | 1.92, 2.42, 1.48; 1.43-2.27; low G 0.76-0.84 | same | Eqs. (5)-(7) rerun on the digitized Fig. 4 points | yes |
| D-02 (added) | +7 to +11% for 1.0-1.1×10^7 m/s | 1.76/1.65; 1.83/1.65 | same rerun | yes |
| D-03 | Fig. 4: 1.65 at 10.25, 0.79 at 2.2, 0.73 at 1.55; 0.7 about 10% low | 0.77 at 2 G0 by interpolation, 9% | figure at 300 dpi | yes |
| D-05 | δ route 1.64, τ route 1.73 at 11 G0 | 1.65; 1.73 (Fig. S17 shows 1.64, 1.73) | 10/(16.0/2 − 25/13) | yes |
| D-06 | 41 nm (58 nm dark) | 41.4; 58.1 | sqrt(2π/n) | yes |
| E-06 | 7 and 56 µm; 15 and 115 µm | 7.3, 56; 15, 117 | v × t | yes |
| E-07 | 12 and 16 | 12.1; 16.3 | 52/4.3; 70/4.3 | yes |
| E-09 | kd = 0.085, about 4% lower | 0.085; 4.4% | Eqs. (2), (8), d = 100 nm | yes |

## 3. Quotations

All 35 claim texts were matched against `paper_raw.txt`: 31 exact, 2 as words only (D-03, E-06), 2 not found (D-01, D-06). All four were checked by hand in the layout text and are verbatim apart from typesetting of symbols and an equation. The short quotations in the Major blocks (E-02, E-09, C-04, D-05) match. Appendix-level paraphrases were not matched.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the registry and blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | δ is flat when the long wire is swept and changes when the short one is, so the cavity involves the short side | partly: the block conceded this but still said Unsupported | verdict lowered in strength from Unsupported to Partially Supported (a narrower form holds); severity stays Major | SI IV p.21, Fig. S16c: the narrower statement is established; "exclusively" and the choice of cavity are not |
| D-01 | "of the form" means only the scaling; with the 2D density Eq. (9) gives 1.2×10^6 m/s | yes, in the block | none: that reading has no dependence on channel number | — |
| D-02 | the cited values differ by under 20% and move v by about the error bars | no | answered with evidence: the shift is now stated; Major kept because nothing is measured on this device or carries an uncertainty | — |
| D-03 | the trend and the order of magnitude are secure | yes (narrowed form) | none | — |
| D-05 | the text claims consistency only, and the two routes do agree in their gate-induced change | partly | severity lowered Major to Minor | SI IV p.21 and Fig. S17 caption: consistency holds; the absolute scale is carried by C-04, D-02, D-03, so only the word "independent" needs correcting |
| E-02 | the width "is expected to remain the same" at 4 K, and the pulse is what is injected | yes | none: the abstract places 4 ps in the waveguide, where it was not measured | — |
| E-08 | the earlier devices had more channels, so channel number cannot explain the higher v/vF | no; one sentence also overstated that v_p2D alone could give a factor of 2 | answered with evidence, sentence corrected; Major kept because pulse width is not varied | — |
| E-09 | an offered rationalisation, not a result | yes on substance | severity lowered Major to Minor; confidence High to Medium (Eq. (8) is a top-gate formula, used for a split gate) | p.4-5, "This can be rationalised through two complementary arguments", and the Discussion p.5, which does not use it: no result changes; the comparison's weakness stays at Major under E-08 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Duplicated reference numbers listed as [1], [11], [12], [13], [17]; [12] appears once and [15] twice (pp.7-8) | [1], [11], [13], [15], [17] | 01, 05, 06 | none | no |
| 2 | 300 K measurement said to be on "a second sample"; SI II.D says an identical sample | "identical sample" | group_A, group_E, 05, 06 | A-05, E-02 | no |
| 3 | C-04 Unsupported although a narrower statement is established | Partially Supported; summary counts updated | group_C, 06, claims.json | C-04 | yes |
| 4 | D-05 rated Major | Minor, with reason | group_D, 06, claims.json | D-05 | no |
| 5 | E-09 rated Major, High confidence | Minor, Medium; moved from 3.2 (I-5 removed) to section 4 | group_E, 06, claims.json, ref_38 | E-09 | no |
| 6 | E-08: "each account for a factor of 2" not supported for v_p2D; channel-number direction not stated | sentence corrected; reply added | group_E, 06 | E-08 | no |
| 7 | D-02 sensitivity range given without saying it is illustrative or what the cited values imply | both stated | group_D, 06 | D-02 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 (Geffroy thesis), cited by the paper alongside Wu et al. for v_p2D; D-02 records that it was not read.
