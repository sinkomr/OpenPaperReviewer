# Verification log

Done in a fresh context: yes
Web access: yes (limited: www.bipm.org was not reachable)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | JCGM 100:2008 | metadata | could not open | none | kept, marked unverified; only a checklist benchmark rests on it |

Valid: C-001 to C-010 (10 sources). Quotations were matched against the text of the preprints downloaded in this review (work folder); C-010 was opened in Phase 7 at PubMed Central. The record lookup flagged C-002, C-003, C-004 and C-007 for year only: the arXiv year differs from the journal year. The preprint year was added to the reference text. C-010 carries an addendum, not a retraction. For C-002 the recorded quotation did not show the statement the review uses most (a demountable bus, A-04); it was replaced by one that does.

## 2. Numbers

Recomputed with an independent integration of Eq. (2) using the SM S3 values.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1 table | 0.75/0.45; 0.83/0.72; 0.86/0.87 | 0.748/0.449; 0.827/0.719; 0.858/0.866 | max P_R at 0 and +24 MHz (offset 0.032 added in first row) | yes |
| I-1, D-02 | best gain without dephasing 1.03 | 1.030 | max over detuning / resonant | yes |
| I-1, C-06 | fitted Tphi 1.2-1.4 and 0.22-0.28 us | 1.18-1.34 and 0.21-0.28 us | bisection on Tphi to the Fig. 3d maxima | range corrected to 1.2-1.3 and 0.21-0.28 |
| B-08, C-06 | 0.72, 0.83, 0.86, 0.72 | 0.716, 0.834, 0.858, 0.722 | resonance, one loss removed at a time | yes |
| C-06 (new) | +0.029 with bus loss, -0.013 without | same | P_R(+24, Tphi 1.2 us) - P_R(0, Tphi 183.5 ns), kappa as given or zero | new |
| D-05 | onset 12.9; boundary 0.025 | gain negative at r = 12.5, positive at 13.5; best 1.0006 at 0.025, none at 0.028 | grid in r, gamma_phi = 0 | yes |
| D-05 | 19.6 MHz, 3.6 tau_res | 19.58 MHz, 3.59 | 5.91 x 11.9 / sqrt(12.9); sqrt(12.9) | yes |
| B-06 | 1.6% | 1.63% | 1 - exp(-pi x 19 / 3632) | yes |
| B-04 | Q = 3.63e3 | 3632 | 2 pi x 4.129 GHz x 140 ns | yes |
| B-07 summary | 54 and 94 | 53.5 and 93.4 | 7499/140.2; 13091/140.2 | corrected to 93 |
| C-05 | gain 5.3 points; scatter about 0.15 | 5.3; 0.785 - 0.635 | 78.8 - 73.5; Fig. 3d at +27 and +30 MHz, 300 dpi | yes |

## 3. Quotations

All 29 claim texts matched the paper's text exactly (build_claims.py).

## 4. Consistency

No difference between blocks, synthesis table and claims.json after the changes below; claims.json was built from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-06 | Lower bus population does lower bus loss, and the fit allows dephasing to differ by detuning | no | verdict lowered (Contradicted to Partially Supported), severity lowered (Critical to Major), confidence High to Medium | p.4, Eq. (2) and the per-detuning fit; SM S2.2 (trade-off includes relaxation and dephasing); Fig. 4. In the paper's model the gain vanishes if the bus loss is removed, so reduced participation is a necessary part of it: a narrower form stands. It is not sufficient, so Major |
| D-02 | The competition named is exactly what Fig. 4 and SM S4 show | partly | verdict lowered (Contradicted to Partially Supported), severity Critical to Major | p.5, Fig. 4 and SM S4 (relaxation-only case). The narrower statement stands; in the measured maps dephasing is the larger qubit-side term |
| D-01 | The per-detuning fit is stated openly | no | verdict Partially Supported to Supported (was Major), confidence High to Medium | p.4 ("a separate gamma_phi fitted at each detuning") and SM S3. The claim holds as written with the stated fit; unreported values are a caveat, and the attribution of the gain is judged under C-06 |
| D-06 | The sentence says "relaxation-only", and Fig. 4 says gamma_phi = 0 | partly | severity lowered (Major to Minor) | p.5 and Fig. 4 caption; p.6 summary keeps "In the relaxation-only limit". A stated limitation is at most Minor; its effect on the guidance is judged under E-02 |
| B-08 | "Loss" means excitation dissipated, which dephasing does not do | no | severity lowered (Major to Minor) | SM S3, Eq. (S6): dissipation is fed only by qubit and bus relaxation. The central-limitation conclusion (p.5-6) stands with the caveat |
| C-05 | SM S1.2 compares maxima only within each scan; +24 MHz beats resonance | partly | answered with evidence | SM S1.2 removes the cross-scan comparison but gives no scatter within a scan, and the abstract names no sign; stays Major |
| A-03 | Normal metal in the signal path must dissipate | yes | none | p.3 itself says "possibly"; no measurement splits the loss, so stays Major |
| E-01 | The study states it covers one channel (p.2); push-on parts are demountable by design | partly | none | p.2 does not address reconnection, the property the claim turns on; stays Major |
| E-02 | Total loss and protocol efficiencies are measured | yes | none | the joints' share is not isolated; stays Major |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-06 said the gain is not carried by bus participation | Now: necessary but not sufficient | group_C, 06 | C-06 | yes |
| 2 | D-02 rated as contradicted though a narrower form stands | Re-judged | group_D, 05, 06 | D-02 | yes |
| 3 | D-01 penalised for a limitation the paper states | Re-judged; issue moved to a minor point | group_D, 05, 06 | D-01 | yes |
| 4 | D-06, B-08 severity above the rubric's test | Lowered to Minor; issue headings renumbered | group_B, group_D, 06 | D-06, B-08 | no |
| 5 | Remount source quoted only for its spread | Added that it calls the mount reliable and spans five samples | group_A, 06, citations | A-02, E-01 | no |
| 6 | C-05 did not give the SM's answer on the two resonant values | Added | group_C, 06 | C-05 | no |
| 7 | Small numbers (Tphi ranges; 94) | Corrected | group_B, 06 | B-07, C-06 | no |
| 8 | Benchmark C-010 listed as unopened | Opened and confirmed | 06, citations | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (JCGM 100:2008), the benchmark in 05_methods Topics 2 and 3 that uncertainties and calibration should be stated. No verdict or severity rests on it.
