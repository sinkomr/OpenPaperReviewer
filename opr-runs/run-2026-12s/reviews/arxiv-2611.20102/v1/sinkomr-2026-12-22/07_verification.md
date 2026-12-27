# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper and the downloaded sources, not the drafting reasoning)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Wildes et al., erratum (2026) | metadata | could not open | none | kept as unverified; no verdict rests on it; authors added to the reference string |
| C-007 | Mertens et al., preprint v1 | full_text | could not open the published version | none | stays unverified; C-12 stays Cannot Evaluate |
| C-010 | Jepsen and Fischer (2005) | metadata | could not open | none | stays unverified; statements attached to it are marked as judgement |

Valid: C-001, C-002, C-003, C-004, C-006, C-008, C-009 (7 sources). Their recorded quotations were found mechanically in the downloaded texts. C-008's identifier was changed from the 2019 preprint to the 2020 journal DOI, which matches the year cited; the preprint is what was read. C-006 matched on the first record lookup; a repeat lookup was rate-limited (HTTP 429). C-010's record matched on the repeat lookup. The statements attached to C-004 (C-04) and C-009 (A-05) were checked in the source text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, B-10 | ν2 differs by 111 GHz; field shift 102 GHz | 111; 102 | 2.089 − 1.978; 1.97757 − 1.87546 | yes |
| I-1 | temperature-series ν2 at 1.6 K = 2.09 THz | 2.089 | sqrt(4.370 − 0.007 coth(5/3.2)); minimum in Fig. 1b read near 2.09 | yes |
| A-05 | fringe period 0.19 THz; delay 5.3 ps | 0.19; 5.27 | c/(2 × 2.65 × 298 µm) | yes |
| C-03 | peak σ1 4.4; α 620 cm⁻¹; T 1e-8 | 4.37; 621; 9e-9 | A/γ; σ1/(ε0cn); exp(−621 × 0.0298) | yes |
| C-03 | two-component T 6e-6 | 5.7e-6 | σ1 = 0.223 (0.3/0.035 + 0.7/0.167) = 2.85 | yes |
| C-03 (added) | colour-scale bound 3e-4 | 3e-4 | σ1 = 1.9: α = 270 cm⁻¹; exp(−8.0) | yes |
| B-03 | model ν1′, ν2′ at 1.6 K: 0.758, 2.354 THz | 0.758; 2.354 | Supp. Table 1 | yes |
| C-02 | 7.3 and 20.6 GHz/T | 7.25; 20.6 | 21.75/3; 72.0/3.5 | yes |
| D-04 | K = 1.00e19 N m⁻³ | 1.004e19 | 1.985e-6 (π × 0.716e12)² | yes |
| B-11 | 43% | 42.6% | (2.354 − 1.35)/2.354 | yes |

Figure values checked again on the images: Fig. 1b,c minima; Fig. 3a-g points used by B-03, B-05, B-08, B-10; Fig. 4a,b,e; Supp. Figs. 1 and 2.

## 3. Quotations

All 36 claim texts were matched against the paper's text: 35 exact, 1 (A-05) only when symbols are ignored; A-05 was checked by hand and differs only in the typesetting of the mathematics. The quoted phrases in the Major findings' blocks were compared by eye with the text; one paraphrase in quotation marks in C-05 was made verbatim.

## 4. Consistency

No claim differed between its scrutiny block and the synthesis table before the changes below. `claims.json` was built from the registry and the blocks. Group summaries for B and C were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | The method follows Ref. [67] and Fresnel inversion; fits of every spectrum are shown | yes: Ref. [67] does not fix a window; ripples differ between series | none | — |
| B-03 (Major) | Methods says points are used only where well determined; the 1.6 K field series shows ν1′ near 0.76 THz, so the stiffening holds at 1.6 K too | partly | verdict Partially Supported → Supported; severity Major → none | Methods, "Temperature dependence of the mode parameters" (p. 8); Fig. 4b; Fig. 3h. The conclusion rests on 20 K to TN and is matched by an independent 1.6 K series; what is missing is a sentence on one point |
| B-05 | ΦSRO is preferred over ΦLRO by ΔBIC 30 and 21; the functions are declared approximate | yes: misfit, unconstrained background, no independent measure | none | — |
| B-06 | p. 5 and Supp. Note 2 say the θ = 0° strengths follow correlations developing above TN, which supports "well above the transition" | partly | confidence High → Medium; Major kept, because abstract and conclusion drop the qualification | — |
| B-08 (Major) | Both series show the higher-mode weight larger at 0° well below TN and at 90° above it; Fig. 3g states its estimator | no | severity Major → Minor | Fig. 3g and its caption; Fig. 4e at 1.6 and 120 K. The reversal survives; only its temperature depends on the estimator, and no headline claim uses it |
| B-10 (Contradicted) | The sentence describes the temperature series, where Fig. 1b and Fig. 3d show 2.09 THz and a smooth fall | no | verdict Contradicted → Partially Supported; Major kept, since the zero-field state is not reproduced | p. 4, "Temperature dependence"; Fig. 1b; Fig. 3d. The absence of a step at TN is unaffected |
| C-03 | Sharp smooth σ1 and matching σ2 at 3-4 T; gradual narrowing from 0 T; p. 5 states the composite width | partly | answered with evidence; block and I-3 now state the reply; Major kept | — |
| C-04 | The wording is hedged; p. 6 says the order parameter is unidentified | yes | wording corrected (relaxational dynamics does give a cusp, given couplings); Major kept | — |
| C-05 (Contradicted) | Supp. Table 4c fits ν2, γ2 and A2 jointly; Eq. (S11) gives the linear cusp; Note 3 states what is empirical | no | verdict Contradicted → Partially Supported; confidence High → Medium; Major kept, since the main text omits the qualifications | Supp. Note 3, Eqs. (S10)-(S12) and Supp. Table 4c. A joint description exists; it is partly empirical |
| E-01 | Linewidth and strength changes above TN are visible | yes, via B-05 and B-06 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-03 called the exclusion unexplained and cited a 39 GHz splitting at 1.6 K that the paper gives at 20 K | block rewritten; former issue I-2 moved to minor points; later issues renumbered | group_B, synthesis | B-03 | yes |
| 2 | B-08 severity too high | lowered | group_B, synthesis | B-08 | no |
| 3 | B-10 judged Contradicted although the sentence holds within its series | verdict changed; Fig. 1b evidence added | group_B, synthesis | B-10 | yes |
| 4 | C-05 judged Contradicted, omitting the joint fit of Supp. Table 4c | verdict and block changed | group_C, synthesis | C-05 | yes |
| 5 | C-04 and I-3 said the stated dynamics does not produce the cusp | restated as: it does only with couplings the minimal form does not fix | group_C, synthesis | C-04 | no |
| 6 | C-03 estimate omitted the background and the authors' reply | added both, and a colour-scale bound | group_C, synthesis | C-03 | no |
| 7 | B-06 confidence and wording | lowered; the paper's qualification noted | group_B, synthesis | B-06 | no |
| 8 | "Temperature spectra do not" show ripples, true only at low temperature | narrowed | synthesis | A-05 | no |
| 9 | Citation strings for C-005 and C-008 did not match their records | fixed | citations.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as one).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (the note that the magnetization paper has an erratum); C-007 (C-12, Cannot Evaluate); C-010 (the dynamic-range remark in the checklist item P-10 and Methods topic 2).
