# Verification log

Done in a fresh context: yes
Web access: yes (arXiv and Crossref; many publisher sites could not be reached)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | D. Go et al., Phys. Rev. B 103, L121113 (2021) | full_text | error | unsupported | patched; literature checks of D-03 and D-06 redone |

The record of C-003 is right. The review had made its statement about Cu-oxide/Cu interfaces into one about oxide/Cu interfaces in general, and had left out that the same paragraph cites AlOx/Cu as a sign that Cu oxide is not crucial.

Valid: C-001, C-002, C-004, C-005, C-006, C-007 (6 sources). All 7 records matched in the automatic lookup. C-001, C-003, C-004 and C-005 were checked by searching the full texts and reading the relevant passages; the quotations of C-002 and C-006 were found in the Crossref abstracts, and that of C-007 in the arXiv text.

## 2. Numbers

Fig. 3 and Fig. S1 were read again independently; the values agree within the stated reading errors.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-3: implied R̄_xx, 4 and 6 nm | 36 and 5.1 Ω, factor 7.1 | 36.0 and 5.04 Ω, 7.1 | 36/1.00; 13/2.58 (mΩ over 10⁻³) | yes |
| C-02, I-3: model factor, 4 to 6 nm | 1.9 | 1.91 | 17.3/9.05 Ω/sq | yes |
| C-03: change of Cu fraction | 6% | 6.1% | 0.941/0.886 | yes |
| C-03: change of amplitudes | 2.6 and 26 times | 2.58 and 26.4 | 2.58/1.00; 7.13/0.27 | yes |
| C-03 (added): hysteretic amplitude over Cu fraction, 1–4 nm | constant to about 30% | 0.93, 0.66, 1.12, 1.13 | 0.34/0.367; 0.45/0.686; 0.92/0.822; 1.00/0.886 | yes |
| C-03, I-2: 1/ρ² scaling | −0.2, −7.1, −6.8 | −0.22, −7.13, −6.71 | −7.13 × (ρ₆/ρ)², ρ = 13.1, 2.33, 2.40 (10⁻⁸ Ωm) | last value changed to −6.7 |
| C-03: μB in the 6 nm film | 0.034, prefactor 6 | 0.035, 5.9 | R_H·11 T/ρ, one electron per atom | yes |
| C-03, I-2 (added): field exponent in Fig. S6 of C-001 | about 1.8 | 1.78 | ln(102/25)/ln(11/5) | yes |
| C-06, I-3: expected fall, 6 to 25 nm | 8.6 and 4.0 | 8.56 and 3.97 | 9.05/1.058; 5.04/1.27 | yes |
| C-06: observed fall | 1.37 | 1.37 | 2.58/1.89 | yes |
| D-02, I-2: sinusoidal over hysteretic at 6 nm | 2.8 | 2.76 | 7.13/2.58 | yes |
| D-04: current share in Pt at 1–2 nm Cu | one third to two thirds | 0.31 to 0.63 | 1 − 0.686; 1 − 0.367 | yes |
| E-03: gain over CoO/Pt | about a hundred | 129 | 0.258%/0.002% | yes |
| A-03: dislocation period | 1.28 nm | 1.28 nm | 1/(1/0.1808 − 1/0.2106) | yes |
| C-05: Cu(6) against the model | −16% | −15.5% | 4.9/5.8 − 1 | yes |

## 3. Quotations

All 33 claim texts were compared with the paper: 31 match exactly. A-04 and B-07 were checked by hand; both are verbatim, broken in the extracted text by a page break and a figure. All quotations marked as such in the review files were matched against the paper and the source texts. Those not found automatically were checked by hand and are right: the two above, the quotation from C-006 (subscript in “CuOx”; found in the Crossref abstract) and the passage on CuO at Cu/Pt (split between pp. 9 and 10).

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json`, before or after the corrections. `claims.json` was rebuilt by the script.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | Fig. 3 states that the ratio is plotted, and the ratio does rise | yes, in its block: the ratio rests on an unreported sevenfold fall in R̄_xx, and one sample is missing | none | — |
| C-03 | We say only “in agreement with the hypothesis”, and up to 4 nm the hysteretic amplitude follows our current fractions | no | verdict lowered from Unsupported to Partially Supported; severity stays Major, because the step to 6 nm and the sinusoidal part remain unexplained | Fig. 3 (p. 9) with the model of S.I. 3 (pp. 18–19): 0.34 to 1.00 ×10⁻³ for fractions 0.37 to 0.89. The narrower statement survives for the hysteretic part from 0 to 4 nm |
| C-06 | S.I. 3 gives 94% of the current in Cu at 6 nm whatever the signal does | yes: the block accepts the current share and rejects the inference from saturation; the fall by 1.4 instead of 4 to 9 bears on the interface source | none | — |
| D-01 | The sinusoid is said on p. 6 not to follow the Néel vector, and the hysteretic part is separated | yes: that separates by angular form; p. 8 then uses both parts as orbital | none | — |
| D-02 | The 6 nm trace matches the Pt-free CoO/Cu* | yes: accepted for the hysteretic part only | none | — |
| D-03 | Our introduction (p. 4) says the earlier source could be either interface; ref. [22] says oxygen, not Cu oxide, matters | no | answered with evidence: both points added. Pt, Cu/Pt and the Cu volume are still not excluded, so the rating stays | — |
| D-04 | The match to the Pt-free film shows that Pt is not needed | yes: that film has an oxidised surface, so neither sample isolates CoO/Cu | none | — |
| D-05 | Cu on an oxide must form some Cu–O bonds | yes: accepted as reasonable, but nothing shown measures it | none | — |
| D-06 | The sentence says “in line with”, and the theory shows that oxygen on Cu is enough | no; the review also overstated the source | verdict lowered from Unsupported to Partially Supported; severity stays Major, because the mechanism has no calculation for this interface | p. 10, “in line with theoretical predictions that an ultrathin oxygen layer”: ref. [22] does predict a very large effect for an oxygen layer on Cu. That part survives; the extension to CoO/Cu does not come from the source |
| E-01 | Eight ordered samples and a cap imply reproducibility | yes: no repeat, ageing or room-temperature data | none | — |
| E-02 | The Pt-free film of [21] shows the effect without spin–orbit conversion | yes: prior work, not this series | none | — |
| E-03 | The signal is a hundred times that of CoO/Pt | yes: signal size is not source efficiency | none | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. [22] was said to expect oxide/Cu interfaces in general to be weak | limited to Cu-oxide/Cu; the AlOx/Cu passage added; citation verdict now “Supports in part” | group_D, ref_22, 06, citations.json | D-03, D-06 | D-06: Unsupported to Partially Supported |
| 2 | The agreement of the hysteretic part with the current fraction up to 4 nm was not mentioned | added | group_C, ref_21, 06 | C-03 | C-03: Unsupported to Partially Supported |
| 3 | The ordinary magnetoresistance estimate assumes a quadratic field dependence, while the text of C-001 says linear | both stated; the plotted values rise as about H^1.8, which supports the estimate | group_B, group_C, ref_21, 06 | B-03, C-03 | no |
| 4 | The paper was said not to discuss the conflict with the source assigned in [21] | the statement in its introduction (p. 4) is now given | group_D, 06 | D-03 | no |
| 5 | The summary called the sinusoid the larger component without limits | limited to 6 and 25 nm | 06 | none | no |
| 6 | C-03, C-06, E-02 and E-03 were listed as blocked, although each fails on its own grounds | blocked-by lines removed | group_C, group_E, claims.json | C-03, C-06, E-02, E-03 | no |
| 7 | Ref. [16] was given only one of its two explanations for the decrease | second one added | group_C | C-06 | no |
| 8 | −6.8 in the scaling estimate | −6.7 | group_C, 06 | C-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the overstated reading of C-003.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources the review relies on. Refs. [17], [24], [34] and [37] of the paper were not opened, as the synthesis states.
