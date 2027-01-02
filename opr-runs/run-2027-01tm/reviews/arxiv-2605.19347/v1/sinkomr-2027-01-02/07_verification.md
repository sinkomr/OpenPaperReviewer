# Verification log

Done in a fresh context: yes
Web access: yes (the publisher host for the supplement of reference 8 was refused by the network proxy)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Zhang et al., Mater. Today Phys. 38, 101228 (2023) | metadata | could not open | none | kept as unverified; no finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-010, C-011, C-012 (11 sources). All twelve records match in the record lookup. Supporting quotations were found in the downloaded copies (some across line breaks). C-001 (published version) was reread on domains, field cooling, magnetic group, C = ±2 and the 0.4 eV shift.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, C-03: domain equivalence | identical matrices | identical | Layer moments summed at L = half-integer: helix F = 2(1, i), so balanced chiralities give <FF†> = 4 × in-plane identity; ↑↑↓↓ along e gives F = 2(1+i)e, three 120° domains give 8<ee^T> = 4 × in-plane identity. All nine Pij therefore coincide | yes |
| C-01: Pyy (1 0 7/2) | -0.15 | -0.150 | a = 4.50, c = 8.10 Å; α = atan(1.612/2.715) = 30.7°; -sin²α/(1+cos²α) | yes |
| C-01: Pyy (-1 -1 3/2) | -0.74 | -0.743 | α = atan(2.793/1.164) = 67.4° | yes |
| D-04: Fermi momenta, measured | ±0.093, ±0.165 | ±0.096, ±0.167 | peaks of rows of Fig. 5a at 600 dpi | yes, within ±0.005 |
| D-04: Fermi momenta, calculated | ±0.053, ±0.162 | ±0.052, ±0.161 | line positions in Fig. 5d; 5e the same | yes |
| D-04: ratio | 1.8 | 1.8 | 0.094 / 0.052 | yes |
| D-04: Fermi contours | 0.06 against 0.095 | 0.060, 0.09-0.097 | ring radii in Fig. 5h and 5f | yes |
| D-04: inner values at -0.1 eV | ±0.12, ±0.07 | ±0.11, ±0.067 | same method | measured value corrected |
| C-09 | about 50c (43-67c) | 53c (43-67c); 50c rounded | c/(q1 - q2); 1/(2π × 0.019) = 8.4 | yes |
| C-06 | φ = πq1 | same | layer spacing c/2 | yes |

## 3. Quotations

All 39 claim texts were matched against the paper's text: 38 exactly, 1 (A-02) as words only because of the space-group symbol, which reads correctly in the layout text (p. 5). The quotations behind the Critical and Major findings (abstract, p. 3, p. 5, Note added) were read against the layout text and are correctly located.

## 4. Consistency

Before editing, no verdict, severity or confidence differed between blocks, synthesis appendix and `claims.json`. `claims.json` was rebuilt from the blocks after the changes.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 (Critical) | p. 5 says the DFT indicates nontrivial Chern numbers, and that C = ±2 is effective (a pair of C = ±1), so no protecting axis is needed; the helix matches EuCuAs | partly | answered with evidence; Critical kept: the only support named is a line dispersion, and the headline's "higher-order" has no narrower supported form | — |
| E-03 (Major) | as E-02 | yes, E-02 and I-1 | none; it is the body restatement of E-02 and is counted in the same Critical issue | — |
| C-01 (Major) | a helix gives these Pij for any domain populations; collinear order needs an accidental balance; continuity favours a helix | partly | answered with evidence; Major kept: balance is expected by symmetry without field or strain, and cooling history is not given | — |
| C-03 (Major) | SNP can detect unbalanced collinear domains | yes (data match balanced values, so no discrimination was achieved) | none | — |
| C-04 (Major) | hedged "suggests"; both q are near period 4 | yes: the period is established, the helical character is not | none | — |
| C-05 (Major) | q1 evolves continuously to 2 K, where SNP was done | no | answered in the block | — |
| C-08 (Major) | q2 is close to q1, so a similar structure is natural | yes: nothing resolves its polarization | none | — |
| D-04 (Major) | the outer band and the number and shape of bands agree; the shift is rigid and approximate | partly | answered with evidence: no rigid shift fits both bands; Major kept, since agreement with DFT must be narrowed. A judgement experts could weigh as Minor (confidence Medium) | — |
| F-01 (Major) | a summary sentence resting on Figs. 2-5 | yes | none | — |

No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-10 judged Unsupported because a preprint lacks the anomaly, with the published version unopened | Cannot Evaluate | group_C, ref_10, synthesis, claims.json | C-10 | yes: Unsupported to Cannot Evaluate (severity stays Minor) |
| 2 | Measured inner momentum at -0.1 eV given as ±0.12 | ±0.11; added that no rigid shift fits both bands | group_D | D-04 | no |
| 3 | I-1 named the EuCuAs resemblance as the support and omitted the paper's own wording (dispersion offered as indication; effective charge from a pair) | added and answered | group_E, synthesis | E-02 | no |
| 4 | A Mössbauer result in an opened source (moments 53° from c, possible modulation below TN) was not mentioned | added, with why the SNP data do not follow it at this q | group_C, synthesis, citations.json | C-01, C-05 | no |
| 5 | The authors' best domain-population argument was not stated | added and answered | group_C, synthesis | C-01 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (reference 12), cited by the paper for the A-type proposal and susceptibility (A-03, A-05); both verdicts rest on the other cited works. Not opened: the supplement of reference 8 (the "unresolved pair" wording, E-04) and the published versions of sources read as preprints (C-10, A-01).
