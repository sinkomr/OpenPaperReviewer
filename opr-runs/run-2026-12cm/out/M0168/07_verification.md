# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error. The record lookup (`verify_citations.py`) matched all seven DOIs. Two sources could not be opened beyond the record:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Fan & Yang 2020, corrigendum | metadata | could not open | — | stays unverified; only its existence is used |
| C-007 | Hémery et al. 2018 | metadata | could not open | — | stays unverified; E-06 uses the threshold as the paper states it |

Valid: C-001, C-002, C-003, C-005, C-006 (5 sources). Re-opened in this phase: C-001 (arXiv:1507.05748, quotation found in the text), C-002, C-005 and C-006 (abstracts, OpenAlex), C-003 (abstract, Semantic Scholar). C-002 concerns carbon in ferrite; the synthesis and the E-08 block now say so. C-005 does not state the precipitate sites; one sentence in the B-01 block that implied it did was corrected.

Reference [11] of the paper: the Phase 1 search that did not locate it could not be re-checked here (Crossref refused the request with HTTP 429).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, I-1 | θ plateaus ≈118 and ≈111 GPa, equal to the moduli | ≈1.18×10⁵ and ≈1.11×10⁵ MPa; Table 2 test 3: 118 and 110 GPa | read from the Fig. 7c image; 10³ MPa = 1 GPa | yes |
| C-03 | plateaus end ≈1050 and ≈850 MPa; curves cross ≈1190 MPa | same | read from Fig. 7c | yes |
| E-06, I-2 | m′ basal-basal 0.475, prismatic-prismatic 0.474, basal-prismatic 0.81 | 0.475, 0.474, 0.808 | 2.1 below | yes |
| E-11 | axis and angle do not fit | confirmed | 2.2 below | yes |
| E-08, I-4 | Fig. 11a differs from Fig. 10b | Zr level 2.28 vs ≈1.6 at.%; highest Mo points ≈1.3 vs ≈1.7 | read from both panels. The earlier "Mo peak ≈1.1 vs ≈1.7" compared a fitted peak with a data point | corrected |
| B-03, I-8 | b/a 0.60, 0.48, 0.26; c/a 0.25, 0.18, 0.06; a/b up to 3.8 | 12/20, 20/42, 45/170; 5/20, 7.5/42, 10/170; 170/45 = 3.78 | Fig. 6 table | yes |
| C-01 | YS 1241 ± 14 → 1272 ± 11; UTS 1460 ± 28 → 1355 ± 7 MPa; t = 2.9, −6.3 | same; p = 0.044, 0.019 | mean, sample SD, Welch t on Table 2 | yes |
| C-02 | 114.0 ± 4.6 vs 120.0 ± 2.0 GPa, p ≈ 0.14 | same, t = 2.08, 2.7 d.o.f. | as above | yes |
| C-05 | 219 and 83 MPa | (194+233+230)/3 = 219; (77+82+90)/3 = 83 | Table 2 | yes |
| E-01 | Fig. 3e shows Zr ≈2.6, not 5.5 at.% | ≈2.6 | read from Fig. 3e | yes |
| B-06 | Si partition β/α "roughly 15 to 1" | 1.5/0.2 ≈ 8; 1.8/0.1 = 18 | Figs. 4b, 4d, 9b | corrected to "about 8 to 1 or more" |

### 2.1 Luster-Morris m′

Independent script. hcp with c/a = 1.588; Cartesian a1 = (1,0,0), a2 = (−½, √3/2, 0), a3 = (−½, −√3/2, 0), c = (0,0,c/a). Directions [uvtw] = u·a1 + v·a2 + t·a3 + w·c; plane normals from the reciprocal basis. Basal: (0001) with three ⟨a⟩; prismatic: the three {10-10}, each with the ⟨a⟩ lying in it. For a misorientation Q, m′ = |n1·Q n2| · |b1·Q b2|, maximised over all pairs in each family combination.

Rotation about [−10 5 5 −3]:

| Angle | basal-basal | basal-prismatic | prismatic-basal | prismatic-prismatic |
|---|---|---|---|---|
| 63.26° | 0.475 | 0.808 | 0.808 | 0.474 |
| 63.34° | 0.474 | 0.809 | 0.809 | 0.473 |
| 64.45° | 0.458 | 0.815 | 0.815 | 0.459 |
| 64.84° | 0.453 | 0.817 | 0.817 | 0.454 |

Cross-check without the printed axis: twelve α variants generated from one β grain by the Burgers relation give disorientations of 10.53, 60, 60.83, 63.26 and 90°; the 63.26° pairs give 0.475 / 0.809 / 0.809 / 0.474. The like-to-like values agree with Table 3 (0.45-0.53), so the convention matches the paper's; the cross-family value, which Table 3 does not list, exceeds 0.64. These are ideal or nominal-axis orientations; the measured Euler angles are not reported.

### 2.2 Rotation axis of GB4 and GB5 (E-11)

The {10-11} twin (180° about the (10-11) normal), reduced by hexagonal symmetry, has disorientation 57.21° about a ⟨1-210⟩ axis at c/a = 1.588 (57.42° corresponds to c/a ≈ 1.583).

| Axis used, at 57.42° | basal-basal | prismatic-prismatic |
|---|---|---|
| ⟨1-210⟩ | 0.54 | 0.58 |
| direction [10-11] | 0.71 | 0.68 |
| normal of (10-11) | 0.57 | 0.51 |
| Table 3, GB4 and GB5 (measured angles) | 0.53, 0.55 | 0.58, 0.59 |

Only ⟨1-210⟩ reproduces the tabulated m′. The finding stands. The basal-prismatic value for this relation is 0.84.

## 3. Quotations

`build_claims.py` compared all 35 claim texts with the plain-text extraction: 29 exact, 4 matching as words only (B-06, C-01, E-06, E-11: symbols, dashes, overbars), 2 not found (A-01, D-01). A-01 was not verbatim ("LPBF Ti-6242S" for "LPBF-fabricated Ti-6242S"): corrected, and it matches exactly on the rebuild (30 exact, 4 words only, 1 not found). D-01 differs only by a line-break hyphen ("solidsolution") and is verbatim. E-06 checked by hand against the abstract; verbatim. The E-04 sentence quoted in the synthesis was checked by hand.

## 4. Consistency

`claims.json` is built from the registry and the blocks. The synthesis headline table lists the 13 headline claims. Each of the 12 Critical or Major claims is in one issue heading. The synthesis said matrix solute change was "mostly in Mo and Si" while D-03 finds Si not markedly lower: corrected. Appendices A and B were generated from `claims.json` and `citations.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 (Critical) | The Methods say θ used true plastic strain; also aged θ really is higher between ≈850 and ≈1190 MPa | partly | answered with evidence: the plateau equals E from zero stress; the higher stretch above 850 MPa is later yield, and the claim is about the initial plateau (block and I-1 extended) | — |
| E-06 (Major) | Only like-to-like transfer was meant; basal-prismatic transfer leaves a residual Burgers vector and needs a resolved stress | yes (block, Alternatives) | none; the claim as written covers "basal and prismatic" slip | — |
| E-07 (Major) | Worded "is considered to contribute"; p. 22 says "may contribute" and that fracture was not examined | yes | none: conclusion 4 keeps the attribution, and its geometric premise is incomplete. "Blocked by E-06" removed, since the missing observation is an independent reason | — |
| E-05 (Major) | "Predominant" means among the boundaries analysed (4 of 7) | yes | none: the abstract states it without that restriction | — |
| E-08 (Major) | Conclusion 4 says only that a direct correspondence was "difficult to establish"; the profiles are five-region averages | partly | answered with evidence (I-4, block): the abstract states the stronger form; averaging does not explain the Fig. 11a / 10b difference as described | — |
| A-04 (Major) | Worded "interpreted as"; Mo level is intermediate between boundary and β | yes | none: no structural evidence | — |
| A-05 (Major) | Worded "appear to result"; intrinsic heat treatment is a known effect in LPBF Ti [38, not opened] | yes | none; confidence already Medium: the abstract states evidence for repeated-cycling ageing, and first-cooling diffusion is not excluded | — |
| B-03 (Major) | "Oblate" is used loosely for flattened; c is much smaller than a and b | partly | answered with evidence: a/b reaches 3.8 (block) | — |
| D-01 (Major) | p. 18 words it as "suggests" | yes | none: abstract and conclusion 3 say "because" / "counterbalanced by" | — |
| D-04 (Major) | EBSD shows fewer unindexed points; the primary lath network remains | yes | none; it carries conclusion 3(i), now noted in the block's basis | — |
| D-05 (Major) | Worded "is interpreted"; p. 22 says fracture surfaces were not examined and defects can matter | yes | none: conclusion 3 does not carry the caveat | — |
| F-01 (Major) | A summary sentence; the microstructural part stands | yes | none: "mechanistic description" of the tensile response must be narrowed | — |

No severity or verdict was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-01 claim text not verbatim | fixed | 02, claims.json | A-01 | no |
| 2 | B-01 block implied [19]'s checked text reports the precipitate sites | reworded; synthesis section 6 likewise | 03/group_B, 06 | B-01 | no |
| 3 | B-05 note said the paper's "no gradient" statement is wrong; the paper separately reports the enrichment at the α/β boundary | note removed. Question Q-9 in 00_extraction is answered by this | 03/group_B, 06 | B-05 | no |
| 4 | Si partition ratio | "about 8 to 1 or more" | 03/group_B | B-06 | no |
| 5 | B-03: size comparison with Fig. 5a overstated | reworded | 03/group_B | B-03 | no |
| 6 | Fig. 11a / 10b Mo comparison not like for like; five-region averaging not addressed | fixed | 03/group_E, 06 | E-08 | no |
| 7 | C-002 generalised without naming its system | "carbon in ferrite" added | 03/group_E, 06 | E-08 | no |
| 8 | Al and Si statements on matrix change | fixed | 03/group_D, 06 | D-01 | no |
| 9 | E-07 marked blocked though it also fails on its own | "Blocked by" removed | 03/group_E | E-07 | no |
| 10 | C-03 did not address the 850-1190 MPa stretch | added | 03/group_C, 06 | C-03 | no |
| 11 | E-11: 57.42° vs 57.2° twin angle unexplained | c/a dependence stated | 03/group_E | E-11 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 (corrigendum to [14]; only its existence is stated, in A-01 and section 4 of the synthesis); C-007 ([89]; the 0.64 threshold, used in E-06 as the paper's own value).
