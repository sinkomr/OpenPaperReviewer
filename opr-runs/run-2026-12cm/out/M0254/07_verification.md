# Verification log

Done in a fresh context: yes
Web access: yes

Scope of the source check: records of all 19 entries were looked up (`verify_citations.py`: 19 match). For the sources under Major findings, the Phase 4 copies of refs 8, 43, 45 and 16 were searched and the passages bearing on the review's statements read; the OpenAlex abstract of ref 26 was re-opened. Other entries rest on the quotation and URL recorded in Phase 4 and were not re-opened.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Cavanna and Alvarado, Soft Matter 2021 | abstract | error | unsupported | patched: the abstract names Weibull and Gamma fits, not peaked distributions; use as a sampling benchmark dropped |
| C-011 | Grooman et al., PLOS ONE 2012 | abstract | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001 to C-009, C-012 to C-019 (17 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, I-1 | 7 to 26 min at 70 nM | 7.1 to 25.5 min | 2 × (250/70); 2 × (250/70)² | yes |
| E-01, Fig. 5A | Q 0.40 to 0.19, falling at 30 min | same; near 0.37 to 0.40 until about 15 min | figure read at 300 dpi | yes; plateau added |
| E-08 | CV 0.24 against 0.175; 53 against 81 µm | same | Fig. 4E | yes |
| C-02 | about 5.5-fold | 5.5 | 0.66 / 0.12 | yes |
| C-06 | 1.5-fold and 2.5-fold | 1.52, 2.46 | 0.32/0.21; 0.32/0.13 | yes |
| C-07 | factor about 2.4 | 2.35 | 4.0 / 1.7 | yes |
| C-07, Topic 4 | field of view not stated | about 3.5 mm | Fig. 3A: panel 1093 px, 800 µm bar 248 px | no; corrected |
| C-08 | displacement about 0.11 mm | 0.115 mm | 0.5 µm/s × 1440 s / 2π | yes |
| D-04 | slopes 1.4, 1.3, 1.2 ×10⁻³ per nM | 1.38, 1.29, 1.23 | differences of Fig. 4E values | yes |
| A-05 | 29 nM | 29.1 nM | 110 × 3.6 / 13.6 | yes |
| B-04, B-05 | Fig. 2G-H plot radius | axis labels read "Pore radius" | page 2 image | yes |

## 3. Quotations

All 50 claim texts were matched against the paper's text: 47 exact, 1 as words only (F-02), 2 not found (B-06, F-08). The three were checked by hand: each is verbatim, interrupted in the text extraction by figure labels or line breaks. Two quoted fragments in the synthesis ("tune viscoelasticity", "stress dominated stiffness") were not verbatim and were replaced.

## 4. Consistency

`build_claims.py` rebuilt `claims.json` from the blocks with 0 problems. The synthesis appendix was updated for E-09. No other difference in verdict, severity or confidence was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 | At 22 h the 70 nM sheet keeps ordered wrinkles and its height pattern had levelled off within 30 min, so no chaotic flow followed | no | answered with evidence; verdict and Major kept, since MT motion is not followed and no critical value is located | — |
| E-08 | The 25 nM sample is essentially unremodelled after 22 h | no | answered with evidence; verdict and Major kept | — |
| E-09 | Co-contraction and colocalization are shown, and the instability is far slower and incomplete at 70 nM | partly | finding softened: Unsupported to Partially Supported; Major kept | Fig. 5A (alignment near its start for about 15 min, against about 2 min to zero at 250 nM; colocalization) and Fig. S4A: these establish contraction and a slowed, incomplete instability over 30 min, not lasting suppression |
| B-08 | Passive networks are static and thermal noise cannot connect dilute bundles; cited passive distributions differ | yes, in the block and I-2 | none; Major kept (claim must be narrowed to "differs from the passive states shown") | — |
| F-01 | As B-08; actuation is plainly shown | yes | none; Major kept | — |
| F-03 | The rising correlation length indicates that a network is forming after the induction time | no | answered with evidence; Unsupported and Major kept, as the order of bundling and percolation is not resolved | — |
| F-05 | The 2.0 µM sample responds late and coarsens least, approaching a stiffness limit | partly | answered with evidence; Unsupported and Major kept, as it still ends with a long correlation length and is reported to oscillate | — |

No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-09 was Unsupported although contraction and a slowed instability are shown | Partially Supported, narrower statement given | group_E, 06, claims.json | E-09 | yes: Unsupported to Partially Supported |
| 2 | Ref 26 abstract described as reporting peaked distributions | reworded; C-010 marked corrected | group_B, group_F, 05, 06, 01, ref_26, citations.json | B-08, F-01 | no |
| 3 | Field of view said to be unstated or unknown | about 3.5 mm from the Fig. 3A scale bar | group_C, 05, 06 | C-07 | no |
| 4 | Replies from the 22 h structures, the correlation length and the 2.0 µM trend not addressed; C-003 evidence on both sides omitted | added | group_E, group_F, 06, citations.json | E-01, E-08, E-09, F-03, F-05 | no |
| 5 | "One sample" stated although replicate number is not given | "one example" | group_B, D, E, F, 06 | B-03, D-01, E-01, F-08 | no |
| 6 | Refs 9 and 18 missing from the reference summary; abstract-only list incomplete; two fragments not verbatim | fixed | 06 | — | no |

Final sweep: after corrections, a search of the phase files found no remaining statement that ref 26 reports peaked distributions. The Phase 1 triage row and the heading of the ref 25 and 26 files still give "peaked" as what the paper cites them for, which is the paper's wording.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (ref 25), cited in B-08 and I-2 only as not judged. No verdict or severity rests on it.
