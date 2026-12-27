# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). The record lookup matched all seven, and each downloaded preprint was searched for the passage used. C-004 and C-006 had recorded quotations that did not carry the specific statement; they were replaced (section 6). Published versions of the journal papers were not read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, ideal period at 2.3° | 5.7 nm | 5.7 nm | a1a2/sqrt((a1−a2)² + a1a2θ²) = 10.348/sqrt(0.01664+0.01664) = 56.7 Å | yes |
| B-01, Fig. 2e | 6.4 nm, line at 6.0 nm | same | figure read | yes |
| C-01, L50 | 10 nm (60 kV), 11 nm (100 kV) | 10.1, 11.0 nm | 0.5λ/θ_E^0.75; θ_E = 1.50e-5, 9.2e-6 rad | yes; a worst-case half-signal diameter |
| E-02, Fig. 4e against Fig. 3e | 0.127, 0.218 against 0.25, 0.44 | same | ratios 0.51, 0.50; theory 0.20/0.40 = 0.50, 0.15/0.16 = 0.94 | values yes; the uniform factor of one half had not been noted |
| B-07 | 12 %, 19 % | 12 %, 19 % | 0.3/2.5; (2.5−2.03)/2.5 | yes |
| C-07, Fig. 3e | 14–18 meV; 0.72 against 0.44 | about 14, 17 meV | 1.771−1.757; 1.729−1.712 | yes, within reading error |
| C-09 | about 90 meV uniaxial, order 200 meV biaxial | 88, 202 meV | 2×44; ×2.3 (MoS2 factor) | yes |
| D-01, Fig. 4b | contrast about 0.6; theory metric 0.55 | 0.61; about 0.55 | (1100−425)/1100; colour of the point at 2.8 | yes |
| D-05, Fig. 2d | about 3.65 (0°), 2.8 (2.3°) | same | figure read | yes |

## 3. Quotations

All 47 claim texts were matched mechanically: 45 exact, F-02 as words only, D-09 not found. Both were compared by hand with p. 11–12 and differ only by extraction of subscripts and symbols. Source quotations were matched against the downloaded texts; C-001 matches apart from inline reference numbers.

## 4. Consistency

No difference between the blocks, the synthesis table and `claims.json` after the rebuild.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | "Similar" is not "equal"; 0.4 nm is small beside the 4 nm excess at 0° | partly | verdict and severity lowered | p. 6, Fig. 2e: the contrast between the two samples survives with a caveat about residual strain |
| B-07 | Fig. S20c holds the analysis | yes | none | — |
| C-01 | 1 Å is the probe; the sites are several nm apart | partly (block said a 1 nm resolution still meets the title) | severity lowered, confidence Medium | p. 10, Fig. 4a inset and 4b: sites 3–5 nm apart can be compared at about 1 nm; site contrast is judged in D-02, D-03 |
| C-04 | Fig. 3e gives EELS peaks II and III at 2.3° | no; the block said EELS had no resolved peak II | verdict and severity lowered | Fig. 3c, 3e: both experiments report three; two calculated peaks still support "multiple peaks need not mean localization" |
| C-10 | The electron density of peak III is at AA in ref. 13 too | no | severity lowered | p. 10 Fig. 4a and p. 11–12: no conclusion depends on the character of peak III; ref. 13 supplement |
| C-11 | "This" refers to the peak I sentence | partly | verdict changed to Supported | p. 10: the sentence follows the peak I statement directly, and both refs. support it |
| D-01 | "Significant" is relative to 0° and experiment is flat | yes | none | — |
| D-02 | The same procedure gives flat 2.3° spectra; Fig. S24 agrees | yes, in methods; S24 unseen | none | — |
| D-03 | Delocalization of 1 nm cannot give so much Bernal signal | no; summary said delocalization alone explains it | summary reworded; verdict kept, as the cause is not separated | — |
| D-04 | Fig. S20 shows it | yes | none | — |
| D-07, F-03, F-04 | Fig. S24 and S20 compare strained and unstrained | yes | none | — |
| E-01 | Fig. 4e shows the ratio rising with area ratio, including an intermediate point | no | block strengthened, confidence Medium; kept Major because errors overlap and conditions are few | — |
| E-02 | The ordinate is Fig. 3e's ratio halved, so nothing changes | no | severity lowered, confidence Medium | Figs. 3e, 4e: 0.218/0.44 and 0.127/0.25 are both one half, so ordering and trend survive |
| E-03, E-04, E-05 | Trend is monotonic over six points | yes | none | — |
| F-01, F-02 | Contrast differs clearly between 0° and 2.3° | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Similar" read as contradicted | Partially Supported, Minor | group_B, synthesis, claims | B-01 | yes |
| 2 | 1 Å finding rated above its effect | Minor, Medium | group_C, synthesis, claims | C-01 | no |
| 3 | EELS deconvolution in Fig. 3e overlooked | Partially Supported, Minor, Medium | group_C, synthesis, claims | C-04 | yes |
| 4 | Peak III issue rated Major; ref. 13 electron density at AA not mentioned | Minor | group_C, ref_13, synthesis, claims | C-10 | no |
| 5 | Agreement sentence applied to the wrong statement | Supported | group_C, ref_13, checklist table in methods, synthesis, claims | C-11 | yes |
| 6 | Uniform factor of one half in Fig. 4e missed; "points not identified" overstated | E-02 Minor; E-01, E-04 text updated | group_E, methods, synthesis, claims | E-01, E-02, E-04 | no |
| 7 | Aperture remark in the delocalization estimate was wrong for the cited formula | Reworded as dipole, worst-case estimate | group_C, methods, synthesis | C-01 | no |
| 8 | D-03 summary overstated | Reworded | group_D, claims | D-03 | no |
| 9 | "Comparable-strength" for peaks at 20 % and 50 % of peak I | "Prominent extra peaks" | group_F | F-02 | no |
| 10 | C-004 quotation generic; C-006 quotation did not show the homobilayer scope | Replaced; notes and C-002 `used_for` updated | citations.json | C-09, F-02 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Refs. 12, 13, 22, 29 and 45 were read as preprints only.
