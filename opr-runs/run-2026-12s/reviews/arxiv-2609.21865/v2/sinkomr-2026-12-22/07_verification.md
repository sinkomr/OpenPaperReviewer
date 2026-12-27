# Verification log

Done in a fresh context: yes
Web access: yes (sources checked against the texts downloaded in this run; JACoW and CORE hosts are blocked)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Sung et al. | full_text (preprint) | error | misattributed | journal title and year given for the preprint read; reference patched in place |
| C-010 | Eozenou et al. 2022 | none | could not open | none | stays unverified; no Critical or Major finding rests on it |
| C-011 | Bonin and Röth 1992 | none | could not open | none | stays unverified; its content is not relied on |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). Record lookup: C-002 differs in year only (preprint 2012, journal 2013); noted, not an error. The quotations of C-004 and C-005 were matched by eye (two-column text). C-002's quotation was replaced by the sentence that E-04 now relies on.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 gaps, constant prefactor | 1.31/1.34/1.47 meV | 1.310/1.340/1.474 | rerun of the refit script on the stored Fig. 1b points | yes |
| A-02 gaps, 1/T; 1/T and log | 1.54/1.61/1.73; 1.49/1.55/1.68 | 1.544/1.606/1.734; 1.494/1.550/1.678 | same | yes |
| A-02 shift | 0.18-0.26 meV | 0.18-0.27 | differences of the above | corrected |
| E-02 thick-patch Rs | 2.3 mΩ, 0.2 mΩ | 2.27 mΩ, 0.19 mΩ | (ωμ0ρ/2)^1/2 × 6/71 | arithmetic yes, model wrong for nm layers |
| E-02 thin-film Rs | 14-140 nΩ (new) | 0.085 × (0.17-1.7 µΩ) | (ωμ0λ)² d/ρ, d = 1-10 nm | new |
| E-04 HB at 6 and 10 nm, λ = 40 nm | 1.44, 0.86 T | 1.44, 0.86 T | Φ0/(6λd) | yes |
| E-04 d from 1000 mT nm at 106 mT | 12 nm (paper's figure, repeated without check) | 9.4 nm | 1000/106 | no, added |
| E-06 Q-disease field | 10 mT, 2.3 MV/m | 2.35 MV/m | 10/4.26 | yes |
| E-08 Γ/Δ from Rres | 4.1-4.8% | 4.09-4.85% | invert Eq. (6), prefactor 3.37 µΩ | yes |
| E-08 Rres from Γ/Δ | 8.5, 18.5, 57 nΩ | 8.5, 18.5, 57.4 | Eq. (6) | yes |
| E-09 ratio of Eq. (6) 8% to 2% | about 12 | 14.3 | 18.50/1.30 | no, corrected |
| E-09 λ³/2ρN | 3.2×10^-14 m²/Ω | 3.2×10^-14 | (40 nm)³/(2 nΩ m) | yes |
| C-05 Fisher p, small scan | about 0.05 | 0.010 (23/71, 10/72); 0.046 (21/71, 11/72) | two-sided Fisher | corrected |
| C-09 Fisher p | 0.12 | 0.118 | 6/100 against 1/100 | yes |
| C-02, E-02 Fig. 3a counts | about 71, 23 below 1.3 meV, 6 near zero | same, within ±2 | bars read from the render | yes |

## 3. Quotations

All 39 claim texts were matched mechanically: 33 exact, 3 matching as words only (A-03, C-02, E-09), 3 not found (C-06, E-03, E-06). The six were checked by hand against the extracted text and differ only by line breaks, page breaks, hyphenation or symbols. A-06 was located on p.1, not p.2; corrected in the registry.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after the repairs; `claims.json` is built from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-06 | The 29% coupon was cooled slowly, so it is a Q-disease surface; the two-step coupon at 15% carries its damage | no | answered with evidence; verdict Contradicted to Unsupported; severity stays Critical | pp.7-9, 14 give the rationale, so the paper's data are not strictly inconsistent with the line; they do not establish it, as the hold is stated for the measurements generally and no linear form survives without the point |
| A-02 | A constant prefactor is a common fit form and reproduces the data | yes | none | — |
| B-02 | p.8 states the slow cooldown | partly | answered with evidence; stays Major | the caveat is absent from the Abstract and Conclusion |
| C-02 | 15 against 14% is a slip; a range is given | yes | none (headline rule) | — |
| C-03 | p.9 warns that EP coupons vary | partly | answered with evidence | caveat ignored by Abstract and Conclusion |
| C-04 | The 15% coupon is damaged by its earlier cooldown (p.8) | yes | none | — |
| C-09 | The first half of the sentence, that baking mitigates, is supported | no | verdict Unsupported to Partially Supported | — |
| D-01 | p.7 states the 75/11/14% split | yes | none; dropped by Abstract and Conclusion | — |
| D-03 | 75% fit Usadel and one junction shows the right Δ(T) | yes | none | — |
| D-04 | Attribution is hedged; hydrides "likely candidates" | yes | none; Conclusion says "strongly support" | — |
| D-05 | p.8 is hedged with "could" | yes | none; p.12 says "We further identify" | — |
| E-01 | The values agree with the stated fit formula | yes | none | — |
| E-02 | Text claims only consistency; low-gap layers are nm thin | no | patch estimate redone for thin films and marked not decisive; verdict and severity stand on the gap weighting and prefactor | — |
| E-04 | The estimate uses the empirical scaling of Ref. [29], not the formula with niobium's λ | no | verdict Unsupported to Partially Supported; severity Major to Minor | p.12 defines λ as that of the normal region and p.13 cites [28-29] for the scaling; the Conclusion's "order of ~10 nm" stands |
| E-08 | Values are "slightly larger" but in good agreement | yes | none (headline rule) | — |
| E-09 | p.14 says more statistics are needed to confirm the trend | no | severity Major to Minor | p.14, "More sample statistics is needed to refine these values"; the Conclusion does not claim the trend |
| F-01 | Lower fractions on baked coupons | yes | none | — |
| F-02 | Deleting "first" changes nothing else | no | severity Major to Minor | the Abstract (p.1) states "direct microscopic evidence" without "first" and the Conclusion (pp.14-15) makes no priority claim, so all conclusions stand |
| F-03 | The claim says only "further supports" | yes | none (headline rule) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-06 treated the Q-disease label as contradicted without answering the cooldown rationale | rewritten | group_E, synthesis | E-06 | Contradicted to Unsupported |
| 2 | E-04 applied niobium's λ to a formula the paper states for the normal region; missed that 1000/106 is 9.4 | rewritten | group_E, ref_27, ref_29, synthesis | E-04, F-03, F-04 | Unsupported to Partially Supported; Major to Minor |
| 3 | E-02 patch estimate assumed normal layers thicker than the skin depth | thin-film estimate, not decisive | group_E, synthesis | E-02 | no |
| 4 | C-09 judged a two-part sentence by one part | narrowed statement given | group_C, synthesis | C-09 | Unsupported to Partially Supported |
| 5 | E-09 rating ignored the stated caveat; wrong factor (12) | Minor; 14; units wording | group_E, synthesis | E-09 | severity Major to Minor |
| 6 | F-02 rated above its effect on conclusions | Minor | group_F, synthesis | F-02 | severity Major to Minor |
| 7 | A-06 confidence High on an abstract only | Medium; location p.1 | group_A, registry, synthesis | A-06 | confidence |
| 8 | C-05 p value used other percentages than stated | corrected | group_C | C-05 | no |
| 9 | A-02 shift range and C1 value | corrected | group_A | A-02 | no |
| 10 | B-02, C-03 did not weigh the paper's caveats; D-04 omitted the XRD authors' beam caveat | added | group_B, group_C, group_D | B-02, C-03, D-04 | no |
| 11 | C-009 reference | preprint title and year | citations | D-04, F-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error other than under its corrected reference. Phase 4 and 5 files keep their record of what was found then, with notes where Phase 7 changed a result; repairs to claims are carried in the scrutiny blocks, registry, synthesis, `claims.json` and `citations.json`.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (the remark that reference [7], by its title, does not add to the 50 MV/m statement, A-05); C-011 (the paper's own statement of where the Fig. 14 Q-disease value comes from, E-09; its content is not relied on).
