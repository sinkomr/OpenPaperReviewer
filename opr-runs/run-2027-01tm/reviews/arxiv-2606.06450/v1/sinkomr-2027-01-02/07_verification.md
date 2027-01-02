# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Every outside source cited in phases 1 to 6 has an entry in `citations.json` (20). Record lookup (`verify_citations.py`): 20 of 20 match. Recorded quotations were matched mechanically against the open copies: all found.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Pan et al., arXiv:2602.04561 | full_text | error | misattributed (title was a paraphrase) | real title entered; status corrected |
| C-012 | Polshyn et al., PRL 121, 226801 | full_text | error | other (values in Fig. 2c, not Fig. 3b) | pointer, value and quotation corrected; C-08 unchanged |
| C-018 | Eisenstein et al., PRB 50, 1760 | metadata | could not open | — | stays unverified (C-09) |
| C-019 | Du et al., PRL 70, 2944 | metadata | could not open | — | searched in Phase 7; stays unverified (C-09) |
| C-020 | Goodall et al., PRB 31, 6597 | metadata | could not open | — | searched in Phase 7; stays unverified (checklist P-12) |

Valid: C-001 to C-011, C-013, C-015 to C-017 (15 sources). Versions read are arXiv copies where noted in `citations.json`.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, digitised gaps at paper's zero | 0.58, 0.094 meV | 0.58, 0.105 meV | own trace extraction from Fig. SI 1 (p. 19) at 900 dpi, area between zero crossings | yes (2/5 within digitisation error) |
| C-01, zero shift ±0.25 | 0.51–0.66; 0.054–0.146 meV | 0.51–0.66; 0.055–0.154 meV | same trace, offset added, fixed limits | yes |
| C-01, size of the shift | ±0.25, "comparable with the spread" | half-difference 0.22 (spread 0.44) | 2/3 windows at +0.25 and −0.19 eV nm² | corrected to ±0.22: 0.52–0.65 and about 0.06–0.15 meV (±12 %, ±40 %) |
| C-03 | 5.9–7.6 K | 6.0–7.6 K | 0.515/0.08617; 0.652/0.08617 | corrected |
| C-03 | 0.6 meV = 7.0 K | 6.96 K | 0.6/0.08617 | yes |
| A-03 | 9 and 12 quoted errors; 16 % | 9.3; 12.2; 16 % | (0.465−0.4)/0.007; (0.691−0.6667)/0.002; 0.465/0.4 | yes |
| A-04 | 5 and 8 quoted errors; 7 % | 5.4; 8; 6.4 % | (0.640−0.602)/0.007; (1.033−1.017)/0.002; 0.35/0.329 | yes |
| A-08 | C = 1 position ν = 0.383 | 0.383 | n1 = 2/(√3 (11.5 nm)²) = 8.73×10¹¹ cm⁻²; 0.333 + 1.8 × 2.418×10¹⁰/8.73×10¹¹ | yes |
| A-09 | λ ≈ 12.4 nm; text prints 3 for √3 | 12.4 nm; printed 3 confirmed on p. 24 image | sqrt(2/(√3 × 7.5×10⁻³ nm⁻²)) | yes |
| D-02 | factors of about five | 5.8, 5.2 | 0.64/0.11; 0.52/0.10 | yes |
| E-02, E-04 (Fig. 4c) | peak at 1.012; R* < 0.03 for 0.91–1.02; 0.36 at 0.81 | consistent with the page image | visual check of p. 5 | yes |
| A-09, claim on D1 references | "D1 is the device of refs. [3, 4]" (ref_3, ref_4, Topic 6) | the paper says D2 is that device (§II, p. 4) | text check | corrected |

The Fig. 2c pixel fit (0.338, 0.451 and so on) was not repeated; no verdict rests on it, since Table I gives the slopes.

## 3. Quotations

All 39 claim texts were matched against the paper text: 32 exact, 7 not found by the matcher (A-03, A-05, A-09, C-09, E-01, E-03, E-05). Each of the 7 was checked by hand against the text or page image; the breaks are page layout, figures and mathematics.

## 4. Consistency

`claims.json` was built from the registry and the blocks after the corrections; the synthesis table was updated to match (A-03, C-01, D-01, D-03, E-04).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 (Major) | The 2/5 assignment rests on filling and earlier transport; Table I errors are declared statistical only | partly | severity lowered to Minor; verdict unchanged | §II, pp. 3–4 (agreement with Hall resistivities of refs. [3, 4]) and SI X, p. 23 (no systematics included). The slope caveat leaves the identification standing. A common capacitance error does not explain 2/5, so the note stays |
| C-01 (Major) | 7 K is approximate; two-sided windows raise the 2/3 and 3/5 errors; hierarchy survives | no | severity lowered to Minor; verdict stays Contradicted | SI IX A, pp. 19–21 (two-sided average increases the uncertainty; 2/3 ±0.1, 3/5 ±0.05) and Fig. 3, p. 4. The finding calls for an uncertainty on 1/3 and 2/5; 7 K and the fall toward half filling stand |
| D-01 (Major) | The wording is "a surprising level of" symmetry; pairs, hierarchy and peak gaps match; the CDW exception is stated | partly | verdict changed to Supported | §III, p. 4 (pattern of Jain fractions; "trivial CDW states ... only present below half-filling") and Fig. 3 (1/3 and 2/3 comparable over much of D = 830–890). The offset D ranges remain a note |
| D-03 (Major) | The claim concerns the FQAH effect; the earlier report is an unrefereed optical signature without Hall data | partly | verdict changed to Supported | Introduction, p. 2 ("previously measured by transport experiments"). No zero-field transport or thermodynamic 1/3 state was found; citing [C-014] stays as advice |
| E-02 (Major) | The body calls it a crossover; the bulk is shown to be compressible | no | answered with evidence; unchanged | — (abstract and title go with "distinct transition" and "gapless"; no temperature or current dependence) |
| E-04 (Major) | The statement is about their measurement, labelled non-local in §IV and Fig. 4 | partly | answered; unchanged; confidence High to Medium | — (abstract says "transport measurements" without the limit and §V concludes a ballistic edge) |
| E-05 (Major) | Worded as a suggestion; Hall quantisation known from ref. [4] | yes | none | — (§V states the edge mode without hedge) |
| E-07 (Major) | Fig. 4a shows a light region at ν = 1/2 with a resistance dip | yes | kept; Fig. SI 6 removed as evidence because D = 855 lies below the Fig. 4 range | — |
| E-08 (Major) | The h/e² value at 1/2 is established in ref. [4]; a gap separates it from EQAH | yes | none | — (rests on the unshown gap) |
| E-09 (Major) | §V names Wigner-solid and re-entrant states and claims only the direct observation | partly | answered; unchanged | — (ordinary plateaus are not addressed) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-01 rated Partially Supported, Major | Supported (defence pass) | group_D, synthesis | D-01 | yes |
| 2 | D-03 rated Partially Supported, Major | Supported (defence pass) | group_D, ref_30, synthesis | D-03 | yes |
| 3 | A-03 severity Major | Minor | group_A, synthesis | A-03 | no (severity) |
| 4 | C-01 severity Major; shift of 0.25 described as the spread of the windows | Minor; shift 0.22 (half-difference); two-sided errors acknowledged | group_C, 05_methods, synthesis | C-01, C-03 | no (severity) |
| 5 | Text said D1 is the device of refs. [3, 4] | it is D2 | ref_3, ref_4, 05_methods | none | no |
| 6 | E-07 used Fig. SI 6, measured outside the relevant D range | removed | group_E | E-07 | no |
| 7 | E-02 did not state that the body says "crossover"; E-04 confidence High | reply added; Medium | group_E, synthesis | E-02, E-04 | no |
| 8 | C-014 title paraphrased | real title | citations, synthesis | D-03 | no |
| 9 | C-012 figure pointer and value | Fig. 2c, about 22–25 K | citations, group_C | C-08 | no |

Synthesis summary, main problems (7 Major items to 3), open questions and headline table were rewritten to match.

Final sweep: after corrections, a search of the phase files found no remaining use of a source marked as an error in its erroneous form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-018 and C-019 (the GaAs comparison, C-09, left Cannot Evaluate); C-020 (benchmark for checklist item P-12, used as unverified judgement).
