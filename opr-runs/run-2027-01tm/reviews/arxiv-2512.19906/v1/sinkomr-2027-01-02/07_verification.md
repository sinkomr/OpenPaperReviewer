# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning that produced them)
Web access: yes. Records were looked up with verify_citations.py (19 of 19 match). Source statements were checked against the copies saved during the review, not downloaded again.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Kondo et al. (Ref. 23) | full_text | error | unsupported | patched: D-07 reworded, D-09 citation dropped |
| C-015 | Wang et al. (Ref. 22) | metadata | could not open | none | stays unverified; D-10 Cannot Evaluate |
| C-019 | Ma et al. (Ref. 9) | metadata | could not open | none | stays unverified; D-08 rests on C-016 to C-018 |

Valid: C-002 to C-014, C-016 to C-018 (16 sources). Each recorded quotation was found in a saved copy after removing spacing and punctuation. The passages behind the Major findings (C-001, C-005, C-007, C-008) and the numbers behind B-03, B-05 and B-09 (C-002, C-006) were read in context.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-06, I-3 | 0.46 meV Zeeman at 4 T | 0.463 meV | 2 x 57.88 ueV/T x 4 T | yes |
| F-04, I-3 | 25 to 145 per ohm cm near -0.1 eV; 65 at 0 eV | same | read from Fig. 10 | yes |
| F-01, F-04 | measured about 50 | 52 to 62 | 0.075/1.2^2 x 1000 = 52; Hall angle 0.068/(1.1 to 1.3 mOhm cm) | yes, about |
| E-01 | more than 20 WCC tracks | yes | Fig. 8; 12 occupied states in the f-core model, 38 in the magnetic one | yes |
| B-05 | 2.1 uB; factor 3.3 | 2.14; 3.27 | 0.133 x 90000 / 5585; 7 x 5585 / 90000 / 0.133 | yes |
| B-03 | 3.6 J/(mol K), a fifth of R ln 8; 3.5 times | 3.57; 0.21; 3.7 | trapezoid of Cp/T, 2 to 7.2 K; 23/6.3 | yes, about |
| C-06 | 0.48 per angstrom of kz | 0.48 | V0 = 10 eV, work function 4.4 eV assumed | yes |
| C-10 | 2pi/c = 0.800; 4pi/(sqrt3 a) = 1.52 | 0.800; 1.519 | from a, c | yes |
| A-02 | 1.6% and 1.3% | 1.59%, 1.28% | 4.853/4.7771; 7.953/7.8524 | yes |
| B-09 | Ref. 21: 1.07 to 1.22 mOhm cm | 1.03 to 1.22 | read from its Fig. 1e | no, corrected |

## 3. Quotations

All claim texts were matched by build_claims.py. A-04, A-06, C-08, F-01 and F-02 raised text-match warnings and were compared by hand with the PDF: all are verbatim and correctly located (the misses come from column, figure and page breaks and from symbols). Source quotations were compared as in section 1; C-015 and C-019 have none.

## 4. Consistency

No disagreement found beyond the changes below. claims.json was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 | Fig. 8(e), the kz = 0 plane, is the index defined for an antiferromagnet, and it is non-trivial | no | severity lowered, Major to Minor | Fig. 8(e), Sec. V: the conclusion of a non-trivial index survives within PBE+U [C-008]; functional dependence is counted under E-02, surfaces under E-05 |
| E-02 | The wording is "indicates", PBE+U is stated, Ref. 17 agrees | yes | none; noted that Ref. 23 reports no invariant | none |
| D-06 | The inversion is visible in the calculation shown | yes | none | none |
| E-05 | Above TN time reversal holds, so all surfaces are gapless | yes, conditional on E-02 | none | none |
| F-04 | About 65 at calculated E_F agrees in order of magnitude with 50 | yes | none | none |
| F-06 | Sec. V A names two effects, local canting and a global Zeeman-like term | yes | none | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E_F given as 110 meV below the Dirac point in Ref. 23 | about 0.1 eV below the calculated valence-band top, 60 meV below the crossing | group_D, ref_23, citations.json | D-07 | no |
| 2 | Ref. 23 cited for the orbital split, which it does not state | citation dropped; rests on Fig. 7 | group_D, citations.json | D-09 | no |
| 3 | Sample-mass error offered for the heat capacity, though the curve above TN agrees with Ref. 42 | explanation withdrawn; finding limited to the ordered state | group_B, 05_methods, 06_synthesis | B-03, B-05 | no |
| 4 | Ref. 23's gap could read as a trivial invariant | states that it reports none | group_D, group_E, ref_23, 06_synthesis | D-06, E-02 | no |
| 5 | Severity of E-01 | Major to Minor (section 5) | group_E, 06_synthesis | E-01 | no |
| 6 | Resistivity range from Ref. 21 | 1.03 to 1.22 mOhm cm | group_B | B-09 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source for a statement marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-015 (D-10, Cannot Evaluate; the Sec. I statement on a Dirac semimetal is not judged); C-019 (one of the four works under D-08, by title and record only).
