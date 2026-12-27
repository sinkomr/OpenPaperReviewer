# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-015 | Cullity and Graham, ref. [41] | metadata | could not open | n/a | kept as unverified; no finding rests on it |

Valid: C-001 to C-014 (14 sources). C-012 to C-014 were added here: the review relied on them (refs [40], [9], [45]) without a table entry. Record lookup: 15 of 15 match (C-005 and C-010 titles contain markup and were compared by hand). The Gueye et al. and Ahmad et al. statements were checked again in their full text. The quotations for C-007, C-009 and C-005 did not support the statement attached to them well and were replaced after reading the abstract (C-007, C-009) or full-text passages (C-005). The DOI that the paper's PDF links for ref. [9] (10.1021/acsnano.8b03153) returns "not found", and the link on ref. [45] is the DOI of ref. [47], as the review says.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01 | -22%, +14% | -21.8%, +14.0% | 7.99/10.22 - 1; 11.65/10.22 - 1 | yes |
| C-01 | 2.6 µB per Co/Fe atom | 2.64 | 1.022e6 × (5.69e-10)^3 / (16 × 0.48) / 9.274e-24 | yes |
| D-08, D-01 | 4.0e5; at most 6.3e5 A/m | 3.99e5; 6.35e5 | (1.98 or 3.15) × 4 × 9.274e-24 / (5.69e-10)^3 | yes |
| C-03 | µ0Hk ≈ 1.66 T | 1.66 T | 2 × 0.847e6 / 1.022e6 | yes |
| C-03 | Ku/(µ0Ms²/2) = 1.1-1.3 | 1.29, 1.27, 1.13 | at 0, +0.25, -0.25% | yes |
| C-05 | λ ≈ -2.6e-4 | -2.6e-4 | -(2/3)(0.21e6)/(535e6) | yes |
| C-05 | 3e-6 if axis in GPa | 3.0e-6 | (2/3)(0.21e6)/(47.1e9) | yes |
| C-05 (added) | -3.0e-4 if axis in 10 MPa | -3.0e-4 | -(2/3)(0.21e6)/(471e6); axis/strain = 213-214 per 1% | new |
| C-05 | positive λ of order 2e-5 | 2.7e-5 | Ku ≈ 8e5 × 0.06/2 = 2.4e4; (2/3)(2.4e4)/6e8 | yes (order of magnitude) |
| D-07 | Co+Fe 1.18, 1.59, 1.89, 1.75, 1.65, 1.41 | same | sums of Table I rows 0 to 5% | yes |
| D-07 | Al needed +0.80; -0.49 to -0.01 | same | Fig. 5b minus Co+Fe | yes |
| D-07 | compressive Al ≈ -0.49 | -0.38 to -0.49 | Fig. 5b (3.15) minus Co+Fe at -1 to -5% | no; corrected |

Values read off Figs. 2 to 5 that the Critical and Major findings use were checked against the page images and agree.

## 3. Quotations

All 33 claim texts were matched against the column-order text: 25 exact, 3 on words only (B-05, E-02, E-03), 5 not found (B-04, C-06, C-07, D-05, D-08). The eight were compared by hand and are verbatim; the misses come from hyphenation, symbols and, for D-08, a table splitting the sentence.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The one change of severity (A-01) was applied to the block, the synthesis text, the appendix table and `claims.json`. No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (Critical) | Ms comes from measured M-H data (Fig. 4 caption); trends are regular in both directions; SQUID loops are in the supplement (Fig. S8) | partly | answered: the block and synthesis now say "main text", note the trends, and say S8 is cited only for anisotropy; Critical kept, since nothing in the paper shows per-strain loops, volume, background or uncertainty | — |
| C-02 | The introduction gives a band-width argument and ref. [24] | yes | none; Major kept | — |
| B-02 | Strains are within the elastic limit, no cracking, and pre-bent films give reproducible states (p.2) | yes | none; reproducibility across films is not recovery on one film | — |
| F-01 | DFT compares two compositions; stoichiometric films are reported to behave conventionally (p.2) | yes | none | — |
| C-03 | Ku may come from other loops than the MOKE ones shown | yes | none | — |
| C-05 | The stress axis may be in other units, and the fit magnitude is then meaningful | partly | answered with evidence: units of 10 MPa give -3.0e-4 | — |
| D-01 | p.4 says the models are not the exact amorphous structure | partly | answered in synthesis: the abstract still states the origin without that limit, so Major stands | — |
| D-07 | Al moments, not tabulated, close the gap | partly | answered in the block | — |
| D-08 | "Consistent" means the direction only | yes | none | — |
| D-10 | Fig. S9 shows the mechanism | yes | none; the text quantifies no splitting and the figure was unavailable | — |
| D-11 | The claim is a model-based explanation | yes | none | — |
| A-01 (Major) | EDXS over multiple regions confirmed about 52 at.% Al | no | severity lowered to Minor | p.2 states the method and value; the missing data and uncertainty leave every conclusion standing as written, and the structural and Ms concerns are carried by D-01 and C-01 |

Also: for E-02 (Minor), the sentence would hold if J < 0; the passage concerns compensation (J > 0), so the verdict stands and the block now says so.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-01 rated Major for missing supplement data | Minor | group_A, synthesis, claims.json | A-01 | severity only |
| 2 | "No M-H loops" did not say "in the main text" or mention Fig. S8 | qualified | group_C, synthesis | C-01 | no |
| 3 | Ref. [26] left as "could not be judged" although its full text never mentions Heusler alloys | "does not support" | ref_26, group_C, synthesis, citations.json | C-02 | no |
| 4 | Ref. [48] read only as abstract; its comparison is with ref. [47] | full-text passages read; "supports in part" | ref_48, group_C, synthesis, citations.json | C-06 | no |
| 5 | Gueye anisotropy magnitude worded unclearly | stated as about 60 mT at about 1 GPa | group_C | C-03 | no |
| 6 | Stress-axis reading omitted | added | group_C, synthesis | C-05 | no |
| 7 | Compressive Al range wrong | -0.38 to -0.49 | group_D | D-07 | no |
| 8 | Weak supporting quotations (C-007, C-009) | replaced | citations.json | C-07, D-03 | no |
| 9 | Sources relied on without a table entry (refs [9], [40], [41], [45]) | added C-012 to C-015 | citations.json, synthesis, group_D | D-03 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-015 (ref. [41], record only), on which only the remark that its DOI record year (2008) differs from the printed year (2011) rests. The paper's supplement was not available, so statements about its contents are not checked.
