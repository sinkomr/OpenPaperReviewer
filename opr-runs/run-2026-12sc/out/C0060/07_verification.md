# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Krinner et al. 2022 (Ref. 36) | full_text | error | other: review said the crosstalk pulse is not called net-zero; Fig. 11 caption says "60 ns net-zero flux pulse" | corrected; F-05 re-judged |
| C-008 | Manenti et al. 2021 (Ref. 26) | full_text | error | other: review said only "500 nH" is printed; the preprint also states "M = 500 fH" twice | corrected; now supports 0.5 pH |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-009, C-010, C-011 (quotations matched mechanically against the downloaded text), C-012 (added: the correction notice on Ref. 64 that the review mentioned without an entry; full text read on Europe PMC). Records: the arXiv API lookup failed or timed out for C-001, C-002, C-003, C-005 and C-009; C-001 to C-003 and C-005 were matched on Crossref, C-009 rests on the opened preprint. The year mismatches for C-007 and C-010 are preprint against published year. Published versions were not opened. Ref. 47 is not relied on.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 | 12.5, 26 times | 12.5, 26.1 | 62.6/5; 62.6/2.4 | yes |
| A-03 | 65, 68 pH; 40.7 dB | 65.0, 68; 40.7 | I = 2V/R x 10^(-41/20), M = Φ0/I | yes |
| A-04 | 733 | 733 | (65/2.4)^2 | yes |
| A-04 attenuators | 1250, 4950 ohm I^2; input 5.05 I, 10 I | same | T pad 40.9/10.1/40.9 ohm | yes |
| A-04 stages | 138/929 uW; 1.36/0.31 uW; 0.16/111 nW | same | I = 33 and 862 uA; Ref. 8 0.42, 0.15 ohm | yes; the 4 K cell was miswritten ("1.67 mA" squared times 49.5 ohm is right, the current label and "1250 x 0" were garbled) |
| A-05 (old) | 150 XYZ, 170 flux lines | arithmetic right, but omits passive load | 200/1.36; 19/0.111 | replaced |
| A-05 (new) | 1.76/1.00 uW; 0.74/0.77 uW | — | Ref. 8 Table 2 passive + DC; break-even 0.53 Φ0 | new |
| C-06 | ratios 0.57-0.72; Q 1.28, 1.21 vs 2.31, 1.78e6; excess 9.0, 9.9 /ms | same | from Ref. 45 and paper medians | yes |
| C-02 | 64 mK | 64.2 mK | ln((1-p)/p) = hf/kT | yes |
| D-03 | 4.36e-4 | 4.36e-4 | t/6T1 + t/3T2e | yes |
| E-04 | 0.0127 uPhi0, 28.6 us | same | M sqrt(4kT/Z0); (1/4)(dω/dΦ)^2 S | yes |
| F-01 (Fig. 9) | 2.7, 0.75, 1.4, 1.7e-4 | 2.7, 0.73, 1.39, 1.7e-4 | slopes read from Fig. 9a,b over 35.6 V | yes |
| F-05 | 3.2e-4 median | 3.16e-4 | median of 272 entries of Ref. 36 Fig. 11a | yes |
| F-05 margin | >10 | 33 | 3.2e-4/9.6e-6 | yes |
| I-2 | two to seven | 1.9 to 6.7 | 5e-4 / measured | yes |
| G-02 | 3.1e-4 | 3.14e-4 | 1250 x 10^(-6.6) | yes |

Figures looked at again: Figs. 8, 9.

## 3. Quotations

All claim texts matched with build_claims.py: 30 exact, 5 as words only (D-03, E-01, E-02, E-04, F-05), 2 not found (B-03, D-02) because of two-column extraction. D-02, D-03, F-05 and B-03 were compared by eye with the layout text and are verbatim; E-01, E-02 and E-04 differ only in symbols. Source quotations: all matched.

## 4. Consistency

No pre-existing difference found between blocks, synthesis table and claims.json (build_claims.py reported no problem). claims.json was rebuilt after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 (Major) | The paper states R = 50 ohm; the saving is deliberately spent on 20 dB more attenuation; total dissipation still falls about 7 times | partly | severity lowered to Minor | Sec. II ("where we take R = 50 Ω"), Sec. IV ("This is what allows the line to carry 20 dB more attenuation"): no conclusion depends on a factor of 700 per stage as wired |
| A-05 (Major) | Larger M lowers current and heat at any given wiring; total dissipation falls; one cable is removed | no (passive load and total omitted) | verdict raised to Supported | Abstract; Sec. II (I ∝ 1/M, I²R ∝ 1/M²); Sec. V (two lines to one), with Ref. 8 Table 2: per-qubit load not higher for bias up to Φ0/2 |
| C-06 (Major) | QB2 is within the range of published devices and, at 4.30 GHz, of Ref. 45's six qubits | partly | kept; device B values and the reply added | — (range does not exclude a cost from the line; one qubit) |
| F-02 (Major) | The paper itself sets its values below Ref. 49's 5e-4 and notes the single pair | no | severity lowered to Minor | Sec. IV ("and below the average of 5×10−4"), App. H1: the conclusion that the values are low stands |
| F-03 (Major) | 26 times less current; values below every conventional average quoted | partly | kept (headline); argument and Ref. 49 comparison added | — (no same-layout control; stray flux of a spiral not shown equal) |
| F-04 (Major, Cannot Evaluate) | Standard method of Ref. 36; the bias-error remark, longer pulses and even dispersive shift show the sequence is sensitive to the linear term; an echo would have cancelled the dispersive shift | partly (suggested an echo, which the data argue against) | Partially Supported, Minor | App. H2 ("a small error in the bias of the target qubit would also make the dispersive shift depend on the sign of the pulse"; "We used longer flux pulses to increase the measured phase shift"): equal coverage of both lobes is excluded, and the comparison survives a threefold error |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. 36 said not to describe a net-zero pulse | corrected from Fig. 11; median recomputed | group_F, ref_36, citations, synthesis | F-04, F-05 | F-05 Cannot Evaluate (Minor) to Supported |
| 2 | Ref. 26 said unable to confirm 0.5 pH | "M = 500 fH" quoted | ref_26, citations, synthesis, run.json | A-02, G-01 | no |
| 3 | Heat load omitted the total and the passive load of the removed line | added from Ref. 8 Table 2 | group_A, ref_8, 05_methods, synthesis | A-04, A-05 | A-04 severity Major to Minor; A-05 Partially Supported (Major) to Supported |
| 4 | F-02 severity not met by the rubric test | lowered | group_F, ref_49, synthesis | F-02 | severity Major to Minor |
| 5 | F-04 offered an echo as a possibility and did not credit the paper's remarks | rewritten | group_F, synthesis | F-04, F-05 | Cannot Evaluate (Major) to Partially Supported (Minor) |
| 6 | C-06 omitted the second-device values of Ref. 45 | added | group_C, ref_45, synthesis | C-06 | no |
| 7 | Correction notice cited without an entry | C-012 added | citations, synthesis | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none of the sources the review relies on. Not checked: published versions where a preprint was read; the paper's Refs. 34, 57 and 85-88 (population values, C-02, Low confidence), Ref. 84, the 0.7 pH of Ref. 49, the Ref. 80 median of 4.6e-4, and Ref. 47.
