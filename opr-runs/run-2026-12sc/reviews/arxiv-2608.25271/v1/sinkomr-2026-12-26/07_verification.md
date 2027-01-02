# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No source ended as error or could not open. Valid: C-001 to C-013 (13 sources).

Record lookup (`verify_citations.py`): first run, 11 matches and 1 mismatch (C-005: the arXiv identifier gives 2002, the published article is 2003). The identifier was changed to the published DOI and then matched; all 12 records then listed matched. C-013 was added afterwards, opened from the publisher (BIPM), and its record also matched.

Quotations of C-001, C-002 and C-005 to C-012 were matched mechanically against the copies read. The abstracts behind C-003 and C-004 were fetched again from OpenAlex; they support the two-gap specific heat, 2Δ/kBTc ≈ 4.90 and Hc3/Hc2 ≈ 18.3. C-006 was read for the statements attached to it (normal-state valley at 1 T, dissipative reading of the core spectra, two-gap fit, stated tunneling regime). Refs. [33] and [34] were read as abstracts only, so no statement about their gap values or surface Tc is presented as checked.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03 | 3.76 | 3.76 | 2 × 0.68 / (0.08617 × 4.2) | yes |
| C-02 | 1.16 meV; 5.9 | 1.16; 5.9 | 4.90 × 0.08617 × 5.5 / 2; 2 × 1.4 / (0.08617 × 5.5) | yes |
| C-09 | 24 %; 31 %; 18 % | same | 0.45/1.90; 1.90/1.45 − 1; 0.34/1.86 | yes |
| D-02 | 0.73, 0.62, 0.77 T | 0.73, 0.62, 0.77 T | linear fits to the ten ZBC readings (all; ≤ 0.3 T; ≥ 0.3 T), solved for ZBC = 1 | yes |
| D-01 | 2.8 and 5.6 flux quanta | same | B × (240 nm)² / 2.07e-15 Wb | yes |
| E-05 | ξ ≈ 20 nm | 20 nm | (Φ0 / 2π × 0.82 T)^1/2 | yes |
| Methods Topic 1 | 1.4 and 4.8 Å | 1.36 and 4.8 Å | ln 20 / 2.2; ln 40000 / 2.2 | yes |
| A-06 | no vector pair gives about 7.2 nm | none | differences of hexagonal reciprocal vectors, a = 6.9 and 3.84 Å, 13.9°, orders ≤ 8 and ≤ 4, searched for 6.8-7.6 nm: no hit | yes |
| C-04 | continuous peak shift only with broadening near 3 K | consistent | script of the review rerun: a continuous shift at 3 K, a jump or two peaks at 1.2-2 K | yes |
| D-07 (new) | 0.30/0.53 and 0.58/0.76 | same | pixel positions in Fig. 3(b,c) at 350 dpi, baseline taken at ±4 mV | yes |

## 3. Quotations

All claim texts were matched by `build_claims.py`: 36 of 39 exactly, B-03 ignoring symbols, B-02 and D-04 not found because of hyphenation across lines; both were read in the text and are verbatim. Quoted strings in the scrutiny, methods and synthesis files were matched against the paper's text. One was not verbatim (C-03 block, "more extended bulk states" for "the more spatially extended bulk states") and one shortened a claim's wording (F-01 block); both were corrected. "established" in the synthesis is the review's own word.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. Appendix A of the synthesis was updated for A-01, C-05 and D-07.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | p. 4 says "predominantly"; Tc and gap are below bulk values, and Figs. 2(d) and 3 later show a thickness-independent gap with a separate field scale | yes, in I-1: these fix no depth | none; Major stands | — |
| C-03 | Field and thickness behaviour of the large gap differ from the small one, and Fig. S6(c) shows no R_N dependence in field | yes, in the block; Tc of the large gap is still unmeasured | none; Major stands | — |
| C-04 | Two plateaus and a smooth crossover (Fig. 2b), field-selective loss of one feature (Fig. S6) | yes: no decomposition or weights | none; Major stands | — |
| C-05 | The 78 nm crossover is near 10 MΩ; Pb and Fig. S6(c) show no junction effect down to 0.1 MΩ | yes down to 0.1 MΩ; not below | confidence lowered to Medium (depends on a judgement about the low-resistance range); Major stands | — |
| D-04 | The field ordering is visible at 10, 5 and 1 MΩ (Fig. S5), independent of contact | yes: ordering accepted, labels inherited from C-03 | none; Major stands | — |
| D-06 | A surface state with enhanced critical field is expected from transport (ref. [34]) | yes: a perpendicular field does not locate a condensate | none; Major stands | — |
| D-07 (new) | Both series fade by about 0.7 T, and Fig. S6(c) shows R_N independence at 0.30 T | partly: S6(c) stops at 0.1 MΩ, the difference is at 0.01 MΩ | recorded as Partially Supported, Major | — |
| E-03 | The change is complete at ≥ 0.1 MΩ (Figs. 4d, S7); p. 7 discusses dissipation and hybridization | partly | block now says contact does not explain Figs. 4(d), S7; abstract and summary still say "exclusively"/"uniquely", so Major stands | — |
| F-01 | p. 7 states that junction-induced effects are not excluded | yes: the abstract and summary do not carry the caveat | none; Major stands | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-01 was Contradicted, but the cited works are silent on SrSn3 and refs. [33,34] support the facts | Unsupported, Minor | group_A, ref_28, ref_29, synthesis, claims.json | A-01 | yes |
| 2 | The review missed that Fig. 3(b,c) does not show the "nearly identical" field evolution stated on p. 6 | claim D-07 added (Partially Supported, Major); added to I-2, the summary, methods Topic 1 | registry, group_C, group_D, 00_extraction, methods, synthesis, claims.json | D-07, C-05, D-03 | new claim |
| 3 | I-2 said thin films cross over at 5-100 kΩ | the 30.6 and 5 nm films cross over at about 80 and 10 kΩ, data to 5 kΩ | synthesis | C-05 | no |
| 4 | E-03 block raised contact without noting that Figs. 4(d), S7 are above 0.1 MΩ | sentence added | group_E | E-03 | no |
| 5 | C-05 confidence High | Medium | group_C, synthesis, claims.json | C-05 | confidence only |
| 6 | C-005 identified by arXiv id with a different year; C-006 quotation carried a line-break hyphen | published DOI; quotation cleaned | citations.json | — | no |
| 7 | JCGM 100:2008 cited in methods with no table entry | opened and added as C-013 | methods, citations.json, synthesis | — | no |
| 8 | An unverified recollection ("MgB2-type behaviour") in D-04; two inexact quoted phrases | removed; corrected | group_C, group_D, group_F | D-04, C-03, F-01 | no |
| 9 | Citation verification recorded as partial although every listed source is confirmed | all | synthesis, run.json | — | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Two sources (C-003, C-004) are confirmed from their abstracts only; bulk gap values, bulk critical field and surface Tc were not checked in them.
