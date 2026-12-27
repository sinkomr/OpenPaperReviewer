# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Das Sarma et al., PRL 94, 136401 | full_text | error | unsupported | D-01 and the reference note said it fits n below about 2-4 nc, unlike the paper; its ranges reach about 2-3 nc. Text patched, verdict unchanged |

Valid: C-002, C-003, C-004, C-005, C-006, C-008, C-010 (7 sources). C-001 to C-003 were reopened in full text. C-004 (the quoted passage) and the abstracts of C-005, C-006, C-008 and C-010 were reopened.
Not opened beyond the record: C-007, C-009 (status unverified).
Record lookup (`verify_citations.py`): 10 of 10 match.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-08 | nc = 6.2 x 10^12 | 6.19 x 10^12 | 1.255 uF cm^-2 x 0.79 V / q | yes |
| B-08 | ±0.05 V gives ±0.39 x 10^12 (6 %) | 0.39, 6.3 % | 1.255e-6 x 0.05 / q | yes |
| B-03 | 0.68 V shift = 5.3 x 10^12 | 5.33 | 1.255e-6 x 0.68 / q | yes |
| D-03, D-04 | floor 5.57 = 0.90 x 6.19 | 5.571 | product | yes |
| D-01, D-02, Topic 3 | t, R^2 against nc; best nc 4.8, t 1.7 | same | refit of the 26 vector points of Fig. 4(b) | yes |
| Synthesis 1 | t about 0.8 to 2.1 for nc 3.9-6.1 | 0.83 to 2.15 | same refit | no, now 0.8 to 2.2 |
| D-03 | t = 1.31 to 0.87 at 1.40-1.65 V | 1.31, 1.21, 1.11, 1.02, 0.94, 0.87 | refit with nc = 0.90 n(VMIT); Fig. S6 6 K points 1.31, 1.21, 1.11, 1.02, 0.95, 0.88 | yes, from 1.4 V up only |
| C-02 | ln σ change 0.32 at 7 meV; kT 11.6-24.6 meV | 0.317; 11.6-24.6 | Ea/k x (1/135 - 1/285) | yes |
| D-01 | data reach about 2.6 nc | 2.9 nc (2.6 n at 1.4 V) | 15.98 / 5.57; 15.98 / 6.19 | no, corrected |
| B-02 | 0.83-1.9 x 10^13 at 2.0 V | 0.85-1.90 | 624 vector markers of Fig. 2(a) | no, corrected |
| B-02, I-7 | above 3 V spread ±7-10 % | ±4-7 % | half of full spread 0.16-0.37 over the mean at each Vg | no, corrected |
| F-01 | slope about 5 uF cm^-2 | 4.8 | 3 x 10^13 x q per V | yes |
| Table S1 ratios (F-03) | 5.7, 2.2, 2.6, 4.7 | same | Ea,max / 25.85 | yes |

## 3. Quotations

All 38 claim texts match the paper's text exactly (`build_claims.py --paper`). Quoted source passages for C-001, C-002, C-003 and C-004 were found in the reopened sources. The abstract quoted in Phase 0 was compared with the PDF text. Short quoted words inside reasoning were not matched separately.

## 4. Consistency

No differences between blocks, synthesis table and `claims.json` before the changes. `claims.json` was rebuilt from the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 (Critical) | dσ/dT crossover lies just above 1.4 V as [15] expects; three more devices show Ea reaching zero; the 6 K scaling picks 1.4 V | yes (C-02, C-05, D-03) | none | — |
| E-01 (Critical) | three signatures, four devices, and percolation explains all | yes (B-02 to B-04, C-03, D-03) | none | — |
| E-02 (Critical) | the collapse against Vg rather than overdrive shows localized carriers | partly (B-04) | answered with evidence: localized charge near onset would not single out percolation | — |
| E-03 (Critical) | the conclusion says only "a key factor"; [26] shows HfO2 matters | yes (A-04, E-03): no dielectric or channel variation, and [26] concerns stress | none | — |
| A-06 | the main text states it uses the 1 nA criterion | yes; the claim says the conclusions do not depend on that choice | none | — |
| B-02 | scatter near VHall is noise; constancy is "within experimental uncertainty" (p. 5) | yes: no uncertainties are given and the claim says "once Vg ≥ VHall" | numbers corrected | — |
| B-04 | an ideal single free population would not put 1 nA 0.5 V above the charge onset at 6 K | no | answered with evidence; verdict kept | — |
| B-05 | the 6 K offset shows gate charge that does not conduct | no | verdict lowered to Partially Supported; severity kept | Figs. S4(b) and 2(b): zero Hall charge near 0.6 V but 1 nA only at 1.09 V, so localized charge is plausible; distinct populations are still not measured |
| B-08 | S4 states the omitted VMIT uncertainty and the extrapolation | yes; the conclusions still use nc as a critical carrier density and figure of merit (p. 6) | block clarified; Major kept | — |
| C-02 | window disclosed; low-T data excluded for a stated reason; replicated | yes | none | — |
| C-04 | the fits follow the data and Ea is large at low Vg | yes: the low-Vg Arrhenius data are not shown | none | — |
| D-01 | numbers reproduce over a decade | yes | reference description corrected | — |
| D-02 | 1.31 equals the accepted conductivity exponent | partly | answered with evidence: set by the floor | — |
| D-03 | VMIT was not optimized on the scaling | yes: the floor is tied to VMIT | none | — |
| D-04 | S5 says parameters depend on window and range and is not a standalone nc | yes: the text does not say the value is at the bound, and t and the validation rest on it | none | — |
| D-05 | the allowed range is a model assumption, and S5 says so | no | verdict lowered to Partially Supported; severity Major to Minor | S5, p. 15, last paragraph (dependence on allowed range; not a standalone nc): the sentence is true in that sense, and naming the floor completes it; what it affects is carried by D-03 and D-04 |
| D-07 | t stays near 4/3 with high R^2 from 6 to 20 K | yes, and strengthened by Fig. S6 at 15 and 20 K | answered with evidence | — |
| E-04 | 147 meV is plotted and every tabulated value exceeds 2 kT | yes | none | — |
| E-06 | the hierarchy is defined with the 1 nA criterion (p. 2) | yes; Major rests on the percolative meaning (C-03) | none | — |
| F-03 | Table S1 reports the values from the same analysis | yes: the data are not shown | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | [15] fit range misdescribed | Range and comparison rewritten; C-001 marked corrected | group_D, ref_15, citations.json, 06 | D-01 | no |
| 2 | Fig. 2(a) spread above 3 V overstated; minimum at 2.0 V | ±4-7 %; 0.85 | group_B, 00, 06 | B-02 | no |
| 3 | B-04 said thermal statistics of one population suffice, without facing the 6 K offset | Offset stated; wording narrowed | group_B, 06 (I-8) | B-04 | no |
| 4 | B-05 ignored the paper's own support for localized charge | Unsupported to Partially Supported; block dependency removed | group_B, 06, claims.json | B-05 | yes |
| 5 | D-05 rated as if S5 gave no caveat | Unsupported, Major to Partially Supported, Minor | group_D, 06, claims.json | D-05 | yes |
| 6 | D-06 check missed that the 15 and 20 K curves favour other VMIT (and gave the range as 1.25-1.65 V) | Note and summary rewritten; evidence added to D-07 and I-4 | group_D, 06 | D-06, D-07 | no |
| 7 | Synthesis said the refit reproduces the whole 6 K curve of Fig. S6 | Limited to 1.4 V upward | 06 | D-03 | no |
| 8 | Agreement of 1.31 with the correct exponent not acknowledged | Stated | group_D, 05, 06, ref_16 | D-02 | no |
| 9 | Smaller figures: t range, 2.6 nc | 0.8-2.2; 2.9 nc | group_D, 06 | D-01 | no |
| 10 | `used_for` incomplete | C-02, D-02, E-09 added | citations.json | — | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the misdescribed statement about [15]. No source was removed.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (Takagi), part of B-06, which is Cannot Evaluate; C-009 (Stauffer and Aharony), no finding rests on it. The expectation that an activated law be tested with Ea above kT (P-19, C-04) is the reviewer's judgement and has no checked source.
