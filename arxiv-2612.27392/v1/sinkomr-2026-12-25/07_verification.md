# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Winkler et al. (1996) | abstract | could not open (full text not opened; the abstract does not settle the statement the paper cites it for) | none | kept as unverified; E-05 and the synthesis already say it could not be checked |

Valid: C-001 to C-011, C-013 to C-019 (18 sources). All 19 records match (`verify_citations.py`); the 41 records of the paper's reference list were looked up again and match. Recorded quotations of C-001 to C-011, C-013 to C-015 and C-019 were matched mechanically against the text of the arXiv versions. C-016, C-017 and C-018 were read as arXiv abstracts.

Added to the citations table: C-018 (reference 15, used in D-07; only its record had been checked) and C-019 (arXiv:2612.29201, named in Phase 1).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 | period 4.1 mT for 0.5 µm² | 4.14 mT | 2.068e-15 Wb / 0.5e-12 m² | yes |
| A-02 | 0.30-0.33 µm² | 0.30-0.33 µm² | 2.068e-15 / 7.0e-3 and / 6.3e-3; periods re-read on a 300 dpi render of Fig. 4a,b | yes |
| C-04 | \|cos ϑ\| 0.68-0.74 (Fig. 3g,h), 0.49 (Fig. 3f) | 0.67-0.74; 0.45-0.49 | h∥/√(h∥² + h⊥²) at φ = ±π/2 | yes |
| C-04 | Fig. 3h branches distinct, wider than in Fig. 3f | yes | 300 dpi crop: horizontal branch separation in h is about 0.65 of that in b (approximate pixel reading); two dips are resolved in h and mostly not in f | yes |
| A-04 | Z0 ≈ 1.6 kΩ, η = 0.16 | 1.595 kΩ, 0.161 | √(l/c); 6.9/42.9 | yes |
| B-03 | 7.3 MHz shift for ESO = 440 MHz | 7.3 MHz | Eq. 1 with Lp = 7 nH, Lr = 36 nH, fr = 4.76 GHz | yes |
| C-01 | 4ESO = 1.39 GHz | 1.388 GHz | 4 × 0.347 | yes |
| D-04 | Eq. 8 gives at most about 34 MHz | 32.9 MHz when cos φ and sin ϑ are maximised together | 0.13 × 308 × max(\|cos φ\| sin ϑ) at fs = 4.68 GHz | yes, as an upper bound |
| D-05 | 4g²/(κγs) ≈ 72 | 72.4 | 4 × 38² / (4.2 × 19) | yes |
| E-10 | about 17 ns | 16.8 ns | 1/(π × 19 MHz) | yes |

No Major finding (E-08) rests on a number derived by the review. The refit of Fig. 4c (78 MHz) was not repeated.

## 3. Quotations

All 33 claim texts were matched against `paper.txt` by `build_claims.py`: 31 exact. A-03 and D-02 were not matched because of a line-break hyphen and subscripts; both agree with the text on pp. 2 and 5. The D-07 claim text had lost a square-root sign in extraction and was restored from the Fig. 4 caption.

## 4. Consistency

`claims.json` was built from the registry and the blocks. Verdict, severity and confidence agree between blocks, synthesis table and `claims.json` (`validate_review.py`).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-08 (Major) | The sentence is an interpretation in the Discussion, not a headline claim. The Introduction motivates it: an ultra-shallow well has strong vertical fields, reference 22 reports a large Rashba interaction, reference 23 predicts a spin dependence at finite density, and a large ESO is then observed. | yes: the review weighs reference 22 (surface well, normal-state gas), the paper's own statement that the splitting depends on several dot and coupling parameters, and the single device | none | — |

Severity re-rated on the rubric: the well choice is the paper's stated route to its central result (abstract, "To overcome this challenge"; Introduction, "First, we choose an ultra-shallow QW"; Discussion). As a conclusion it has to be weakened to a hypothesis, while the measured splitting and coupling stand. Major is kept.

The two Contradicted verdicts (both Minor) were also checked. A-02: a geometric estimate could differ from the effective area through flux focusing or misalignment, but the quoted quantity is the effective area. C-04: "nearly merged" is loose wording, but the branches in Fig. 3h are resolved and further apart than in Fig. 3f. Both kept.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Square-root sign missing from the D-07 quotation | restored | 02_claims_registry.md, 03_scrutiny/group_D.md, claims.json | D-07 | no |
| 2 | Reference 15 checked as a record only | abstract read; text and limits updated; C-018 added | 03_scrutiny/group_D.md, 06_synthesis.md, citations.json | D-07 | no |
| 3 | E-08 registry entry listed reference 22 without saying where the paper cites it | noted as cited in the Introduction | 02_claims_registry.md | E-08 | no |
| 4 | Citation statuses pending; later preprint missing from the sources | statuses, verification line and Appendix B completed; C-019 added | 06_synthesis.md, citations.json | E-05 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (reference 23), for the paper's statement that theory predicts a spin dependence of the Fermi velocity at finite density (E-05, Partially Supported, Minor, Low confidence). No Critical or Major finding rests on it.
