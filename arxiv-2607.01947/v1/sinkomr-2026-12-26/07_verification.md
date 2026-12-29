# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source ended as error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Valid: C-001 to C-011 (11 sources). `verify_citations.py`: 11 matches after the C-011 identifier was changed from the arXiv id (year 2002) to the published DOI (year 2003); the text read is still the arXiv version. Supporting quotations were matched mechanically against the copies read; C-002's differs only by a page number inside the sentence. C-005 carries a listed correction that was not opened (already in the limits). C-002 (Figs. 1 and 3, text and methods) was reopened for the Major findings on the KL face.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-2, C-01: DH calculated slope | 0.2 eV Å | 0.20 | 5.4 meV over 0.0275 Å⁻¹ near EF, Fig. 3(b) | yes |
| I-2, C-01: KL calculated slope at EF | 1.1 eV Å | 1.4 | line fit to the arc trace, +7 to -9 meV, Fig. 3(d) | partly; now 1.1-1.4 |
| I-2, C-01: KL below -12 meV | 2.2 eV Å | 2.0 | line fit, -14 to -46 meV | yes; now 2.0-2.2 |
| I-2: ratios | 3.7; 2.7; 1.3 | 3.7; 2.1-2.7; 1.3-1.5 | 0.74/0.2; 2.92/(1.4, 1.1); 2.92/(2.2, 2.0) | updated |
| I-3, D-05: Py on arc peaks | +0.09, +0.17, -0.09, +0.33 | +0.10, +0.19, -0.12, +0.33 | pixel heights above the value at +0.09 eV | yes, within ±0.08 |
| I-3, D-01: Px on arc peaks | -0.75, +0.62, -0.43, +0.31 | -0.71, +0.63, -0.36, +0.31 | same | yes, within ±0.08 |
| I-3: KL -ky arrow | 49° | about 49-50° | image coordinates; atan(0.33/0.31) = 47° | yes |
| I-3: mirror partners | up to about 40° | 40° | side arrows -10° and 50°; mirror of -10° is 10° | yes |
| I-1: arc to resonance separation | 0.005 Å⁻¹ | 0.0048 | 27 px / 5660 px per Å⁻¹ | yes |
| I-4: 0.5 against 2.92 eV Å | about 6 times | 5.8 | 2.92/0.5 | yes |
| B-05 (random) | 3 % | 3.0 % | (0.447-0.434)/0.434 | yes |
| B-07 (random) | 0.9 and 0.49 eV Å | 0.90 and 0.52 | 18 meV/0.020; 12 meV/0.023 | yes, within ±0.15 |
| B-08 (random) | 3.9 | 3.95 | 2.92/0.74 | yes |
| D-03 (random) | 157° | 157° | 173° - 16° | yes |

The symmetry argument (I-3) was checked independently. In P31m the mirror planes contain the lattice vectors a, which in reciprocal space is the ΓK direction, the kx axis of Figs. 1(b) and 2(b). The mirror y → -y followed by time reversal maps (kx, ky) to (-kx, ky) and (Sx, Sy) to (Sx, -Sy), so Sy = 0 for a non-degenerate state at kx = 0. The paper's Fig. 4(e,f) agrees. The argument holds as written.

## 3. Quotations

`build_claims.py`: 32 claim texts exact, 2 as words only (B-07, D-07), 4 not matched (A-01, B-05, C-02, C-06) because of hyphenation, a page break or superscripts; checked by hand for C-02 (Major) and found verbatim. D-05 had "non-degenerate" where the paper has "nondegenerate"; corrected. The other three were seen in the text around hyphenated or superscripted words and are not Major.

## 4. Consistency

No difference in verdict, severity or confidence between blocks, synthesis table and `claims.json` before the change to B-11 below; `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-10 (Major) | Both cuts show the contrast directly; [47] is a preprint with a 6 eV laser at other momenta | partly | answered with evidence: momentum and window mismatch added; severity kept, since termination identification and cleave count are still absent | — |
| B-11 (Major) | p. 3 says the KL band "maintains a steep dispersion" inside the continuum | partly | answered; confidence High to Medium (a judgement on what counts as arc bandwidth); severity kept | — |
| C-01 (Major) | Flat against steep and the arc momenta agree; resolution steepens the DH slope | yes, apart from the range of the KL reading | numbers widened; severity kept, since DH still differs by 2.5-3.7 and the paper says "nearly quantitative" | — |
| C-02 (Major) | Both slopes are on the meV scale and resolution is finite | yes | none | — |
| D-02 (Major) | The space group and SOC lift degeneracy at a generic k, and the calculation shows single arcs | yes, in the D-02 block | none: the claim survives, but "demonstrate" from spin data does not | — |
| D-05 (Major) | Only the overall counterclockwise sense is claimed, and it matches the calculation | yes | reading uncertainty of the small Py values added; severity kept, since p. 4 also reads the measured vectors as Bloch-state momentum dependence | — |
| E-01 (Major) | Topology also rests on agreement with Weyl-semimetal calculations | yes | none | — |
| E-02 (Major) | The calculated arcs end at the node projections | yes | none: the sentence says the measurements demonstrate it | — |
| F-05 (Major) | The sentence is hedged ("appears"), and the calculated arc also disperses above EF | partly (block notes the resonance alternative) | none: above about +7 meV the calculated line in Fig. 3(d) again runs into the continuum, so the isolated span stays near 20 meV | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | KL calculated slope given as a single 1.1 eV Å | 1.1-1.4 eV Å at EF, ratio 2.1-2.7; 2.0-2.2 below -12 meV; DH ratio against EDC points added | 00_extraction, group_C, 06_synthesis | C-01 | no |
| 2 | Comparison with [C-002] did not say that momenta (about 0.34 against 0.45 Å⁻¹) and energy windows differ | caveat added | group_B, 06_synthesis | B-10 | no |
| 3 | Small Py values presented without their reading uncertainty | sentence added | group_D, 06_synthesis | D-05 | no |
| 4 | Authors' likely reply on the continuing resonance not addressed | added; confidence Medium | group_B, 06_synthesis | B-11 | no (confidence only) |
| 5 | D-05 claim text not verbatim | "nondegenerate" | 02_claims_registry, group_D | D-05 | no |
| 6 | C-011 record year mismatch; `used_for` lists incomplete | published DOI; lists completed from the blocks | citations.json | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Preprint versions were read for most sources, as the limits state.
