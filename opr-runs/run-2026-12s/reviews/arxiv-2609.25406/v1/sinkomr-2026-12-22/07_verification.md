# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found misattributed, nonexistent or not supporting its recorded quotation. C-004's description in the review went further than its abstract (it was said to report a magnetization-odd conversion with this symmetry); the statement was narrowed (row 5 below), and the citation itself stands.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Chuang et al. 2020 | abstract | error (statement attached by the review) | unsupported | wording narrowed in synthesis, F-01 and ref_14 |

Valid: C-001, C-002, C-003, C-005, C-006 (record only), C-007, C-008 (record only), C-009 (record only). C-007 to C-009 were added in this phase for record statements made in the triage.

C-002 was re-read: perpendicular [Co90Fe10/Ni] multilayer with Cu and Py, MOKE torque and spin-Seebeck measurements, spin polarization rotated about the multilayer magnetization. The review's material and mechanism are right. The source also says the effect may partly arise from interfaces inside its multilayer, which the review had left out. Its recorded quotation is in the published version (publisher page), not in the arXiv preprint; the URL was changed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, C-04 baselines, Fig. 3c,d (350 dpi) | about 80 µΩ | 81, 80 µΩ | MSHE(+h) −30 vs MISHE(−h, reversed M) 51; MSHE(−h) −73 vs 7 | yes |
| B-01, Fig. 4b | 35–40 µΩ | 35, 40 µΩ | 160 vs 125; 25 vs −15 | yes |
| C-04 step signs | opposite | +43, −44 µΩ | −30−(−73); 7−51 | yes |
| D-01, Fig. 3b vs Fig. S3 | 2.2/0.095 vs 1.77/0.035 mΩ | same | read from renders | yes |
| B-03 λ from Eq. (S1) | 0.47, 0.21 nm | 0.474, 0.212 nm (parallel: 0.286) | own solution of Eq. (S1) | yes |
| B-03 attenuation | 8 %, 0.01 % | 7.6 %, 0.012 % | exp(−0.8/0.31), exp(−2.8/0.31); with 0.87 nm: 40 %, 4 % | yes, but used the multilayer λ for Pt layers |
| B-03 Pt λ | 0.87 nm | 0.865 nm | 0.61 fΩm² / 70.488 µΩ·cm | yes |
| D-04, E-01 shunting factor | x ≈ 0.12 | 0.122, 0.124 with the script's inputs | but those inputs give a reference signal of 0.82 mΩ against 2.2 mΩ measured | no |
| E-01 sensitivity | about ±30 % | under 10 % once the reference signal is imposed (x = 0.073–0.078 for D1, 0.082–0.089 for D5) | polarization solved from the reference signal for λ_Py 3–8 nm, λ_Cu 700–2000 nm, ρ_Py 23 µΩ·cm | no |
| C-01 precession | ≲0.1 rad | 0.095 rad | 2π × 28 GHz/T × 0.09 T × 6 ps; the field value is a rough assumption | yes, as an order of magnitude |
| E-01 table | D2 σρ 3.99 % | 3.26, 3.99, 4.90, 2.26 % | σ × 70.488 µΩ·cm; mean of listed θ 3.75 ± 0.58 | yes |
| D-04 | 15.9 % | 15.86 % | 2250 × 70.488e-6 | yes |
| E-03 | 23 ± 4 % | 23.0 ± 3.8 % | 3.8/16.5 in quadrature | yes |

## 3. Quotations

All 25 claim texts were matched against the paper's text. C-03 had lost the "=" between the two amplitudes; restored from the page render. B-01 is unmatched only because of the line-break hyphen in "spin-valve" (checked by hand). The D-02 quotation "saturates both the Py and PMA magnetizations along x" is on p. 7.

## 4. Consistency

`claims.json` was rebuilt from the blocks. The synthesis rows for C-04, D-01 and D-02 were updated to match. No other difference.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | Between +1 and −1 T the multilayer magnetization reverses with the injected spins; an SHE odd in M would then give no step, but a large step is seen. | no (the review said the data could not test parity) | verdict lowered (Unsupported to Partially Supported), severity lowered (Critical to Major) | p. 7, "saturates both the Py and PMA magnetizations along x", and the Fig. 4a,b steps between ±x. A sign-preserving component is therefore shown; the preset comparison, an odd admixture and the perpendicular case are not, so the claim stands only in that narrower form. |
| D-01 | The multilayer, design and electrical configurations are the same, and Note 4 says openly that Fig. 4 is D5. | partly | severity lowered (Major to Minor); confidence High to Medium, since unreported D5 MSHE data cannot be excluded | Note 4, p. 14; p. 7 "The SHE and ISHE electrical configurations are the same"; p. 8 "measured in the same PMA multilayer". Every conclusion other than the wording stands; the cross-device ratio is judged in E-03. |
| B-03 | λ is an effective absorption parameter of the whole electrode under a stated transparent-interface assumption (p. 5); it need not apply inside the Pt layers. | partly | estimate qualified; severity kept, because the paper reports it as a material property and the angle rests on it | — |
| C-01 | A step that reverses with M, in both directions of conversion, is a magnetic spin Hall response wherever it arises. | yes | none; the paper assigns it to the multilayer's conductivity tensor, which the data do not isolate | — |
| E-01 | Parameters come from supplementary Refs. [2,3], the reference LSV fixes much of them, and ±0.6 includes device scatter. | no | ±30 % claim removed; severity kept (effective, model-dependent value) | — |
| F-01 | The introduction cites both precedents and claims only unambiguous electrical isolation. | partly | added to F-01 and I-3; severity kept, since the abstract sentence is broader (headline rule) | — |
| F-02 | A Pt/Co multilayer is a conventional ferromagnet, and theory predicts the effect in Fe, Co and Ni. | yes | none | — |

C-04 (Minor, outside the Major set) was also re-judged: the claim is about the step signs, which obey reciprocity; the offsets it had been marked down for belong to B-01.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 said the data cannot distinguish even from odd; the ±x step does so for a sign-preserving component | rewritten; no Critical finding remains | group_D, 05, 06 | D-02 | yes: Unsupported/Critical to Partially Supported/Major |
| 2 | D-01 rated above what it changes | severity and confidence lowered | group_D, 06 | D-01 | severity Major to Minor |
| 3 | C-04 marked down for something it does not assert | Supported | group_C, 05, 06 | C-04 | yes: Partially Supported/Minor to Supported |
| 4 | Shunting-factor check used inputs that do not reproduce the reference signal; "±30 %" unfounded | redone with the reference constraint | group_D, group_E, 05, 06 | D-04, E-01, E-04 | no |
| 5 | C-004 described as reporting a magnetization-odd conversion with this symmetry | narrowed to what the abstract says | group_F, ref_14, 06 | F-01 | no |
| 6 | Attenuation estimate applied the multilayer λ to Pt layers without saying so | both estimates given | group_B, 06 | B-03 | no |
| 7 | Polarity-reversal alternative was wrong: it would reverse the step too | corrected | group_B | B-01 | no |
| 8 | C-002 caveat on internal interfaces omitted; C-001 presented as if independent of C-002 | added | group_C, group_F, ref_6, citations | C-01, F-01 | no |
| 9 | C-03 claim text not verbatim | "=" restored | registry | C-03 | no |
| 10 | Record statements without table entries | C-007 to C-009 added | citations, 06 | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (Büttiker 1986), named as the benchmark for reciprocity checks; the relation used is the one printed in the paper's Note 3. C-008 (publisher correction on Kimata 2019) and C-009 (page number of Büttiker 1988), record statements only. No verdict or severity rests on them.
