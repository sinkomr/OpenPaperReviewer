# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Rutzinger et al. (2010) | metadata | could not open | none | stays unverified; no verdict rests on it |
| C-007 | Tremel and Hoffmann (1987) | metadata | could not open | none | stays unverified; no verdict rests on it |
| C-008 | Hoffmann and Zheng (1985) | metadata | could not open | none | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). The record lookup matched all 8 entries (titles of C-004, C-005, C-006 and C-008 differ only by markup or formula formatting in the record). The quotations of C-001 to C-005 were found in the downloaded copies; those of C-002, C-003 and C-005 needed a check by hand because of two-column layout. Copies read were the arXiv versions named in the notes; Phase 7 did not download them again.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-07 gap at Gamma | about 11 meV | 11 to 14 meV | Fig. 7(b) rendered at 1200 dpi: upper extremum about +0.014 eV, lower about 0.001 to 0.004 eV; two separate points at Gamma | yes |
| D-07 holes per a x c x b cell | 0.376, 0.307, mean 0.34 | 0.376, 0.307, 0.341 | 2 spins x 2 x (A_i + A_o) / 116.05 nm^-2 | yes |
| D-07 electrons | 0.183 | 0.183 | 4 x 5.3 / 116.05 | yes |
| D-07 net ARPES density | 1.7 to 2.7e20 cm^-3 | 1.71 to 2.66e20 | (0.124 to 0.193) / 724.4 A^3; the count for a quasi-2D band in the bulk zone is per unit cell of height b | yes |
| D-07 Hall density | 1.57e21 (300 K), about 1.18e21 (2 K) | same | Fig. 1(g) inset | yes |
| D-07 two-carrier estimate | 1.2e21 at mobility ratio 0.7 | 1.2e21 | e R_H = (p - n b^2)/(p + n b)^2, p = 4.7e20, n = 2.5e20 | yes |
| F-03 distances | As-La 3.06-3.11 A, As-Ag 2.76 A; heights 0.93-0.95 and 1.83-1.85 A | 3.063-3.111, 2.761-2.762; 0.93-0.95, 1.83-1.85 | Pbcm positions generated from Table I (300 K) | yes |
| D-08 velocities | about 3.4 and 8 eV A | 3.33 and 8.2 | 2 x 0.40 / 0.24; 7.62 x 0.075 / 0.07; Fig. 5(e) | yes |
| B-02 anisotropy | 71 | 71.5 | 4860 / 68 | yes |
| B-04 holes per f.u. | 0.14 | 0.142 | 1.57e21 x 724.4e-24 / 8 | yes |
| C-05 frequencies from areas | 168 and 241 T | 168, 241 | A [nm^-2] x 104.8 T | yes |

## 3. Quotations

All 39 claim texts were matched mechanically: 37 exact, B-04 as words only and D-02 not found. Both were checked by hand in the raw text extraction and are verbatim (a hyphenated line break in D-02; the exponent and number layout in B-04). Quotations from the paper in the Critical and Major blocks were compared with the text of pages 10 to 14 and agree.

## 4. Consistency

No claim differed between its scrutiny block, the synthesis table and `claims.json` before the corrections. `claims.json` was rebuilt from the blocks afterwards; the build check reports no problem.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-07 (Critical) | Pbcm is non-symmorphic, and screw axes with inversion can protect Dirac points; "TDS cone" is only a sketch label | partly: screw axes not addressed | argument narrowed to axes through Gamma and answered; verdict and severity kept: Fig. 7(b) has two separate extrema at the computed Gamma point | — |
| E-06 (was Unsupported, Critical) | A non-trivial index with a continuous gap guarantees a surface state, and the parities are in Table S1, which the reviewer has not read; the caption already calls the lines sketches | no | verdict changed to Cannot Evaluate, severity Major, blocked-by removed | p. 13 ("Therefore, it can be concluded") and Supplementary Table S1: the conclusion is drawn from evidence not available; Fig. 7 caption states the lines are sketches. The claim is neither shown nor shown wanting |
| E-05 (Major) | The parity table is in the supplement | yes | none | — |
| F-01 (Critical) | One Z2 state would still make it a topological material | yes: "multiple" fails with the Dirac state, and no narrower form could be checked | severity kept; blocked-by now E-07 only; wording updated | — |
| F-04 (Critical) | La orbital weight (Supplementary Figs. S5, S6) supports the [LaAs] motif whatever the distances | yes: "hosting multiple topological states" fails with E-07 | none | — |
| F-03 (Major) | La-As at 3.07 A is short relative to the two radii, so La may still bond strongly in plane | partly: the review contradicts the quoted distances, which Table I settles | none: the claim states 0.95 A as an interatomic distance and argues from "much shorter" | — |
| F-02 (Major) | The sentence is an analogy between calculated states | yes: the Dirac state is gapped and the cited one relies on C4 | none | — |
| D-07 (Major) | The counts are per formula unit; or two carrier types reconcile them | yes: per-cell counting recomputed; two-carrier case given in the block | none: per formula unit would need areas eight times larger | — |
| E-08 (was Major) | The abstract and p. 13 place the TDS cone near E_F; only the explanation for not seeing it is misworded | no | severity lowered to Minor; verdict stays Contradicted | Abstract ("near the Fermi level") and p. 13 ("Since the TDS cone is located closer to EF than the TSS cone"): the conclusions use the near-E_F placement, so correcting "well above" changes none of them; the cone's existence is judged under E-07 |
| E-09 (Major) | The assignment is hedged with "likely" | yes: no area, mass or phase evidence, and it depends on E-07 | none | — |
| D-08 (Contradicted, Minor) | Velocities near E_F may differ from the parabola | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-06 judged Unsupported and Critical although its inference rests on a supplement not obtained | Cannot Evaluate, Major; synthesis finding I-2 rewritten and I-5 added | group_E.md, 06_synthesis.md, claims.json, 05_methods.md, ref_56.md | E-06, F-01 | yes |
| 2 | E-08 rated Major although no conclusion depends on the misworded sentence | Minor | group_E.md, 06_synthesis.md, claims.json | E-08 | no (severity) |
| 3 | Symmetry argument stated for two-fold axes in general; screw axes can protect crossings on some zone-boundary lines | limited to axes through Gamma, with the screw-axis case stated as the review's own argument | group_E.md, 06_synthesis.md, ref_82.md, claims.json | E-07 | no |
| 4 | F-01 listed a Cannot Evaluate claim as blocking it and called the surface state "neither calculated nor observed" | blocked-by E-07 only; wording updated | group_F.md, claims.json | F-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (agreement of the structure with earlier work, mentioned under A-01), C-007 (the prediction the paper cites under E-03) and C-008 (the paper's distance argument at F-03). None of the review's verdicts rests on them. Also unchecked against an opened source: the dimension of the mmm double-group representations and the screw-axis argument under E-07.
