# Verification log

Done in a fresh context: yes
Web access: yes (europepmc.org web pages could not be resolved; records and abstracts were read through the Europe PMC service at ebi.ac.uk)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Till et al. 2022 (arXiv:2108.03902v2) | full_text | error | unsupported | patched: the source does not say the gliding was under red light; it induces adhesion with blue light |
| C-006 | Kreis et al. 2018 | metadata | could not open | — | kept as unverified; no Critical or Major finding or Contradicted verdict rests on it |
| C-008 | Goldman et al. 1967 | metadata | could not open (not attempted beyond the record) | — | added as unverified; the coefficient rests on C-004, which was read |

Valid: C-001, C-002, C-004, C-007 (4 sources).

Records: `verify_citations.py` reported 6 of 6 matches for C-001 to C-007; the DOI of C-008 was also looked up and matched. Supporting quotations were compared with the downloaded texts (C-002, C-003, C-004) or with the abstract returned by the Europe PMC service (C-001, C-007).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01 | ũ at most 7.8×10³ and 2.8×10⁴ µm/s | 7.84×10³; 2.80×10⁴ | 6(R/H − 4R²/3H²)ū with R = 5 µm, ū = 28 000 µm/s: factors 0.28 and 1.00 | yes |
| A-01 | plotted ũ 1.15×10⁴ and 4.2×10⁴ (factor 1.5) | 1.12×10⁴; 4.1×10⁴ (1.43-1.5) | read again from Fig. 2A on its log axis | yes, within reading error |
| C-02 | 11% of plateau at 100 µm/s; midpoint 440 µm/s; 99% at 1.5×10³ | 0.109; 0.500 at 442; 0.992 | Eq. 7 with U = 238, σU = 500 | yes |
| C-03 | ⟨Ui⟩ = 498.8 µm/s | 498.79 | Eq. 8 | yes |
| C-04, I-2 | 22 and 47 pN | 22.4; 47.0 | 6π × 10⁻³ Pa s × 5 µm × U | yes |
| C-04, I-2 | about 40 to 90 pN with the wall | 41; 86 | factor 1.7005/0.933 = 1.82 (H = 100 µm, where ũ ≈ 0.93 γ̇R) | yes; at H = 20 µm the same steps give a larger factor (ũ ≈ 0.67 γ̇R), and the linear-shear coefficient fits less well there; "tens of pN" is unaffected |
| B-03 | 0.029 px per frame; 1-10 µm/s noise | 0.029; 0.96-9.6 | 1 µm/s × 25 ms / 0.8625 µm; √2 s/τ, s = 17-170 nm | yes |
| B-05, B-06 | 58% upstream, about 60% transverse | 58%; 60% | (1 + A)/2 with A = 0.16, 0.2 | yes |
| B-02 | ratio 7-9 | 7.2-8.8 | 1.15/0.16, 1.15/0.13 | yes |
| C-06 | factor 20-140 | 21-136 | 1000/47, 3000/22 | yes |

## 3. Quotations

`build_claims.py --paper` found all 27 claim texts exactly. The quotations attached to Major findings and to the two Contradicted verdicts (pp. 3 and 4) were read against the paper's layout text. No mislocation found.

## 4. Consistency

No claim differed between its scrutiny block, the synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the registry and blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 (Contradicted, Major) | A slip in ū or in the axis scale; the conclusions are about tens of pN and a trend | no | severity lowered to Minor | p. 3, after Eq. 9: forces "of the order of a few tens of piconewton"; a factor 1.5 leaves this, the threshold-like shape and the plateau standing |
| C-04 (Major) | The paper claims only an order of magnitude, "approximately" | yes (C-04, I-2): the abstract gives one value, and wall drag moves it about twofold | none | — |
| C-05 (Major) | "Adhesion forces" means gliding traction: the Discussion says "adhesion during gliding [30]" and p. 3 compares with swimming and gliding forces | partly | answered with evidence: [30] reports a motor-force threshold for gliding, added to I-2 | — |
| D-01 (Major) | Fig. 4 shows repeated switching; the claim is qualitative | yes: one trajectory and two cycles, no counts, while p. 4 generalises to "cells" | none | — |
| D-03 (Major) | Population statistics change with flow, and p. 4 calls the stages an open question | yes: the open question concerns stages, not whether the cycle is absent without flow | none | — |
| D-04 (Major) | The claim says only "can"; same-side cilia need not oppose, and p. 4 describes the body pulled toward both | yes in part: that both adhere and pull at once is inferred, not measured. The rating is a judgement an expert could weigh differently (confidence Medium) | none | — |
| D-05 (Major) | "Enhanced" refers to the new upstream drift of Fig. 2A, or Fig. 2B shows it | no | answered with evidence: drift is not speed; Fig. 2B is not visibly broader at high flow | — |
| E-02 (Major) | The claim is already a suggestion with "can", and mechanosensing is named | yes: one high-magnification condition cannot show induction, and gliding cells reorient without flow | none | — |

No finding is Critical.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Till et al. described as gliding under red light; it is blue light | wording fixed; reason for the speed difference no longer given as light colour; C-003 marked corrected | group_D.md, citations.json, 06_synthesis.md | D-01, D-03, D-05 | no |
| 2 | A-01 rated Major though no conclusion changes by the severity test | Minor | group_A.md, 06_synthesis.md, claims.json | A-01 | no (severity only) |
| 3 | D-05 did not consider Fig. 2B or Fig. 2A as a reply | added | group_D.md, 06_synthesis.md | D-05 | no |
| 4 | Oshima's "detachment of cilia when shear is applied" could be read as detachment from a surface | qualified | group_E.md | E-01 | no |
| 5 | Goldman et al. cited through C-004 with no table entry | C-008 added as unverified | citations.json, 06_synthesis.md | C-04 | no |
| 6 | Discussion wording on adhesion not answered in the synthesis | sentence added to I-2 | 06_synthesis.md | C-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in the way that was wrong.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-006 (Kreis et al. 2018): the 1-3 nN detachment force as a sourced value (C-06, Cannot Evaluate; mentioned in I-2 as not opened). C-05 rests on the paper's own wording of it.
- C-008 (Goldman et al. 1967): the original derivation of the 1.7005 wall coefficient; the value was read in C-004.
