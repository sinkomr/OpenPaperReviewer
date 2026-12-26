# Verification log

Done in a fresh context: yes
Web access: yes

Date: 2026-12-26.

## 1. Sources

Record lookup (`verify_citations.py`): 13 of 13 entries with an identifier match; C-011 and C-012 have none. Sources behind Major findings and the Contradicted verdict (C-001, C-002, C-003, C-005) were opened again from the copies read in the run. Recorded quotations were matched against the copies read or a fresh lookup (C-008 at PMC; C-010 and C-014 at OpenAlex).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Simon et al., Phys. Rev. Lett. 137, 016001 (2026) | none | could not open | — | stays unverified; F-03 is Cannot Evaluate |
| C-012 | Margineda et al., muSR study of NbFe2 (2017) | none | could not open | — | stays unverified; the remark on its relevance is marked "source not read" |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-013, C-014, C-015 (13 sources; C-007, C-010, C-013, C-014, C-015 on the abstract only).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, I-3 | HP about 6.0 T; 9 T = 1.5 HP | 5.97 T; 1.51 | 1.86 × 3.21; 9 / 5.97 | yes |
| B-03, I-3 | 9 T at most 1.8 HP | 1.83 at Tc = 2.65 K | 9 / (1.86 × 2.65) | yes |
| B-03, I-3 | 11, 17, 23 T | 11.3, 16.7, 23.3 T | (1.9, 2.8, 3.9) × 5.97 | yes |
| B-03, I-3 | about 5.5 HP at T = 0 | 5.3 to 5.5 | 1.5 / sqrt(1 − 0.92 to 0.925) | yes, criterion-sensitive |
| D-04, I-2 | one flux quantum per about 40 µm² at 50 µT | 41 µm² | 2.07e-15 / 5e-5 | yes |
| D-04 | about 0.1 µA | 0.095 µA | 1.9 µA/mT × 0.05 mT | yes |
| I-1 | five-fold and twenty-fold critical current | 5.0 and 21 | 114 / 23; 114 / 5.4 | yes |
| E-04 | about 2 % | 1.9 % | 0.20 / 10.62 | yes |
| D-03 | 0.8 % and 0.7 % | 0.83 %, 0.72 % | 0.8 / 96.2; 0.12 / 16.78 | yes |
| B-08 | 6.2 µm | 6.16 µm | 2.07e-15 / (4.2e-3 × 80e-9) | yes |
| B-07 | Λ = 2 µm | 2 µm | 2 × 0.2² / 0.04 | yes |
| C-02 | maxima at −0.6 and +1.2 mT | same | read again from Fig. 3a | yes |
| C-06 | printed formula gives no diode | same | the sum is A sin(φ0 + δ), so both extrema have magnitude A | yes |

Fig. 2b and Fig. 3a were looked at again.

## 3. Quotations

`build_claims.py` matched 34 of 38 claim texts exactly. C-05, D-04, E-04 and E-07 were checked by hand: they differ only by line breaks, lost hyphens or an interposed figure caption. The pages of the quoted Major claims were checked against the PDF.

## 4. Consistency

Verdict, severity and confidence agree between the blocks, Appendix A and `claims.json`, which was built by the script. Counts: 18 Supported, 10 Partially Supported, 7 Unsupported, 1 Contradicted, 2 Cannot Evaluate; 7 Major, 13 Minor.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 (Major) | The upper points may come from measurements not shown; the Ising result rests also on Tc and ref. [9] | yes: B-02 and B-01 stay Supported; no passage gives the higher-field data | none; a plotted comparison with monolayers still needs its evidence | — |
| D-04 (Major) | Magnet removed, thermal cycles with both cooling protocols, several devices, a reversed-junction null | partly | wording now credits the repeated cycles; ambient flux and interface moments remain untested | — |
| E-02 (Major) | The original order shows a diode in three junctions (ED Fig. 4); ref. [6] argues against an interfacial origin from more devices | partly | wording corrected; the comparison itself has one reversed junction, and E-02 is what "this comparison indicates" | — |
| E-05 (Major) | Same device before and after NbSe2 intercalation | yes, E-05 and I-1 | none; no phase is measured | — |
| E-08 (Major) | Pristine NbSe2 below gives no diode; intercalated NbSe2 below does | yes: ref. [6] has the diode with unintercalated TaS2 below | none | — |
| F-01 (Major) | A zero-field diode needs broken time-reversal symmetry, which ref. [6] attributes to TaS2 | yes, I-1, I-2 | none; the hybrid electrode is not isolated as the source. Major, not Critical: a narrower statement survives | — |
| F-06 (Major) | Theory and ref. [6] support a multiband reading | yes, F-02 kept Supported | none; the title states more than compatibility | — |

No severity or verdict was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "One junction per stacking order": the original order has three junctions | Stated as three original junctions against one reversed junction | 06_synthesis.md, group_E.md | E-02, E-06 | no |
| 2 | A garbled sentence on the interfacial alternative | Rewritten | group_E.md | E-02 | no |
| 3 | "Single field-cooling test" left out the reported repeated thermal cycles | Both stated | 06_synthesis.md, 05_methods.md, group_D.md | D-04 | no |
| 4 | Ref. [6] said to be cited for theory only; it is also cited in [4–6] | Added | 06_synthesis.md, ref_6.md | E-08 | no |
| 5 | Orange lines said to mark abrupt jumps on both sides, and neither branch monotonic | Abrupt drop on the positive side only; only Isw+ said to be non-monotonic | group_C.md | C-02 | no |
| 6 | Remark on ref. [39] not marked as resting on an unread source | Marked | 06_synthesis.md | B-06 | no |

Final sweep: no source was found in error, so none marked as such remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (the spectroscopic interband scattering of ref. [47]; F-03, Cannot Evaluate) and C-012 (the remark that ref. [39] appears unrelated to its sentence; B-06). No Contradicted verdict or Major finding rests on either.
