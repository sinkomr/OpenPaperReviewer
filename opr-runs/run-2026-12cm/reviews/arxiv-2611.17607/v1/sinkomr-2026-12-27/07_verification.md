# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Farchioni et al., Phys. Rev. B 45, 6383 (1992) | metadata | could not open (record only; text not needed) | none | kept for the volume correction, which the record settles; marked unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). All seven records match by DOI lookup. The supporting quotations of C-001 to C-006 were found in the arXiv copies downloaded during the review. No Critical finding, and no Major or Contradicted verdict, rests on an outside source. C-007 was added in this phase: the review stated a fact about that record without listing it.

## 2. Numbers

Recomputed with this phase's own code from Eq. (1) and the circuit of Sec. IV (C1 = 10 nF, C2 = 47 nF, L = 1 mH). Peaks were read again from the 4400-pixel image of Fig. 6 embedded in the PDF.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04, I-3 | top-state share 3, 4, 13, 40, 77, 92% at eps_G = 0.1, 0.5, 1.3, 3, 10, 30 | 2.7, 4.3, 13.4, 40.2, 77.4, 92.0% | shift of the top eigenvalue / eps_G | yes |
| A-04 | gap state moves 0.377, top state 0.174 at 1.3 | 0.377, 0.174 | diagonalisation | yes |
| A-05 | E = 2.64, 34% on the DW | 2.638, 34.4% | diagonalisation | yes |
| A-06 | 13 fixed states; 1 with unequal domains | 13; 1 | 27 sites; 13 + 19 bonds | yes |
| A-07 | dimerised chain, no DW: E = 2.83, 47%; uniform: 2.82, 46%; end site: none at 1.3, one at 3 | 2.827, 47.1%; 2.818, 46.1%; 2.4997 and 3.38 | 201 sites, single-site potential | yes |
| A-08 | five DW states at 0.337-0.340, two end states at 0.446 (98% near ends) | 0.3372-0.3399; 0.4460 (97.8%) | 235 sites, gated ends, eps_G = 1 | yes |
| C-01 | DW gap peak 21.8 / 27.6 kHz (text circuit); 12-13 kHz lowest (drawn) | 21.8 / 27.6; 12.3 / 12.9 | nodal simulation, R = 1 ohm | yes |
| C-03 | 0.50 nF against 8 µF, ratio 16000 | 0.504 nF, 7.96 µF, 15800 | R/(omega^3 L^2) and 1/(omega R) at 20 kHz | yes |
| C-04 | 960 ohm (R = 1), 103 ohm (R = 10) | 958, 103 | peak of simulated impedance, C3 = 1 µF | yes |
| C-05 | no maxima at eta = 1e-8; 176 and 210 kHz at 1e-10 | none; 176.0, 209.8 | Eq. (6), bulk node, 100-250 kHz | yes |
| D-04 | 33 nF ratios 1.12-1.17; 10 nF 1.00-1.09; model shifts 1-12% | 1.12-1.17; 1.00-1.09; 1.2-12.5% | peaks / mirror-even modes 41.1, 49.0, 63.7, 94.2, 187.4 and 37.1, 41.6, 50.4, 66.7, 101.7, 210.8 kHz | yes |
| D-04 | measured 33 and 10 nF peaks within 3% of each other | 0.5-3.5% | 107/106.5, 71.9/69.7, 55.1/53.6, 46.9/45.3, 220/215 | no: changed to 4% |
| D-04, I-3 | predicted 199 kHz peak of 340 ohm, not seen | 198.7 kHz, 338 ohm; measured about 15 ohm at 199 kHz | 11 ohm, frequencies x 1.06 | yes |
| D-08 | 4.98 kHz | 4.983 kHz | 1/(2 pi sqrt(L (C3 + 2 C1))) | yes |
| D-02, D-09 | bulk-node ratios 1.04-1.09 | 1.04-1.09 | digitised bulk peaks / model | yes |

The redrawn figure left out the measured trace between about 210 and 228 kHz in its upper panel, attributing the gap to the legend. The legend of Fig. 6 lies far above the trace there, and the omitted stretch holds the measured weak maximum near 221 kHz. The figure was redigitised and replaced.

## 3. Quotations

All 30 claim texts were matched mechanically against the paper's text (30 exact). The quoted phrases added in this phase (Sec. IV pp. 16 and 17, Sec. V) were read in the text. Figs. 3 to 7 were looked at on the rendered pages.

## 4. Consistency

No claim differed between its scrutiny block and the synthesis table before the changes below. `claims.json` was built from the registry and the blocks: 17 Supported, 8 Partially Supported, 5 Contradicted; 17 none, 8 Minor, 5 Major.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | The sentence says "ultimately": as eps_G grows the other shifts are bounded by the fixed levels, so the outermost state takes the added trace. The 13% at eps_G = 1.3 does not bear on a limit. | no | verdict raised to Supported, severity removed | Sec. II p. 6, "must ultimately accumulate" and "the only state not bounded by a spectral barrier on one side". The bound makes the conclusion follow. |
| A-06 | The paper itself says unaffected states have a node on the DW, and the gap state does couple to the even bulk states. | yes, in I-1: the objection is to reading this as specifically topological | none | — |
| A-07 | Detached states avoid the gated ends although both are gated. | yes: end-site threshold, recomputed | sentence added to the block | — |
| A-11 | The "sequence" is the hand-over from gap state to split-off state; the abstract already says the first approaches the band asymptotically, and in the model it stays outside the continuum. | partly | verdict raised to Supported, severity removed | Sec. V, "a transfer of the DW-state localization from the band gap to the opposite side of the bulk band"; Sec. II p. 5, "never degenerate with bulk state energies". The statement matches diagonalisation as so defined. |
| D-06 | Sec. IV claims only evidence of affected and unaffected states. | partly | noted in the block; kept, since Sec. V claims bulk-topological coupling | — |
| D-08 | Sec. IV says only "consistent with", and the peak matches diagonalisation. | yes | noted in the block; kept, since Sec. V says "confirming" | — |
| D-09 | 10% parts allow the offsets. | yes: a common shift does not explain one trace at 12-17% | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-04 judged a limit statement by its values at finite eps_G | Supported, no severity; kept as a note in Section 4 of the synthesis; former Major problem I-3 dropped and I-4 renumbered I-3 | group_A.md, 05_methods.md, 06_synthesis.md | A-04 | yes: Partially Supported, Major to Supported |
| 2 | A-11 faulted for a wording the paper defines in Sec. V | Supported, no severity, confidence Medium | group_A.md, 06_synthesis.md | A-11 | yes: Partially Supported, Major to Supported |
| 3 | Redrawn figure omitted measured data near 210-228 kHz; caption gave a wrong reason | Figure replaced; caption and "what to look at" rewritten | figures/, 06_synthesis.md | D-04 | no |
| 4 | "within 3%" | "within 4%"; weak maximum near 221 kHz now stated | group_D.md, 06_synthesis.md | D-04 | no |
| 5 | A-08 did not note that Fig. 3(a) marker colours carry the same swap | added | group_A.md, 06_synthesis.md | A-08 | no |
| 6 | Ref. [35] correction had no citation entry | C-007 added | citations.json, 01_checklist_and_references.md, 06_synthesis.md | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007, the Cosmetic-level remark that Ref. [35] is volume 45, not 49 (bibliographic record only). Books [2], [29], [32], [33] and the other background references are not relied on.
