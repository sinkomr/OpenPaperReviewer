# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records of all 12 entries with a DOI or arXiv identifier were looked up. Two arXiv entries lacked the year in their reference text (C-005, C-010); it was added. Quotations of C-003, C-004, C-005, C-006, C-010 and C-014 were matched against the full-text copies. Abstracts of C-002, C-007, C-008, C-009 and C-013 were fetched again.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Wintenberger et al. 1995 | metadata | could not open | none | kept as unverified; only its title is used (A-02) |
| C-003 | Bai et al. 2023 | full_text | error | other (a value quoted from it was imprecise) | patched in B-11 and the ref. [21] note; verdict unaffected |

Valid: C-002, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-013, C-014 (10 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04 | f = 0.29 (0.32, 0.30; TN = 172 K for 0.37) | 0.289, 0.318, 0.303, 172 K | 63.57/220, /200, /210; 63.57/0.37 | yes |
| E-02, I-4 | a smaller by 0.4 %, c by 0.9 % | 0.41 %, 0.87 % | 1 − 3.679/3.694; 1 − 6.008/6.061 | yes |
| E-02 | −110 meV/Cr; slope −22 meV per % | same | Fig. S9a: (−154 − (−110))/2 | yes |
| E-03 | volume −1.7 %, Cr density about −11 % | −1.68 %, −11.0 % | (3.679/3.694)²(6.008/6.061); 0.875/0.983 | yes |
| D-04 | radius about 0.23 × 2π/a | 0.227, 0.231 | 0.34 × 2/3; 0.40 × 1/√3 | yes |
| B-06 | Q = 1.546 Å⁻¹ | 1.546 | √((4π/(3×3.679))² + (2π/6.008)²) | yes |
| B-11 | spin-only moment about 3.4 μB | 3.44 | g√(S(S+1)) = 4.33 gives 2S = 3.44 | yes |
| B-11 | χ at 300 K: 8.8, 7.3, 5.6 ×10⁻³ emu/mol | 8.77, 7.26, 5.59 | 2.343/363.57 + 0.00232; 0.0065×5585/5000; 0.0050×5585/5000 | yes |
| B-11 | χ0 "about 30 %" of χ | 26 % | 2.32/8.77 | no; changed to "about a quarter" |

Symmetry checks behind Critical and Major findings:

- The symmetry operations of the structure drawn in Fig. 1c were enumerated numerically. They include Mz (z to 1/2 − z) without time reversal, and vertical mirrors and in-plane twofold axes only with time reversal. Mz remains for any common in-plane rotation of the moments. No unitary vertical glide exists. This supports D-09 and D-10.
- A common in-plane rotation multiplies every magnetic structure factor of this two-layer, single-chirality structure by a phase, so intensities cannot fix the angle. Added to B-07.
- A tight-binding model with the same symmetry (reviewer's own) gives doubly degenerate bands on Γ-K and M-K and non-degenerate bands on Γ-M. Fig. 2d,e are strongly coloured on the former and pale on the latter.

## 3. Quotations

All 42 claim texts were matched against the paper's text: 37 exactly. B-07, C-02, C-04, D-04 and F-05 were not matched because of symbols and line breaks; B-07, D-04 and C-02 were checked by eye on the page or against the text and are verbatim, as are C-04 and F-05. Wrong page numbers were corrected for B-10, B-11, B-12, E-01, E-02, E-03, F-03 and F-05, and "p. 9" in F-01 and the synthesis was changed to p. 8.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-09 (Critical) | Fig. S5 shows isolated crossings and gaps on Γ-K, so what survives are points; or the crossings survive anyway, so only a word is wrong | partly | none: Mz is unitary on all of kz = 0, so the surviving crossings lie on lines. "A nodal-line semimetal" is a different statement, not a narrower one, so the headline rule keeps Critical | — |
| D-10 (was Major) | The planes are mirrors of the magnetic group as m′, and the next sentence's "mirror sectors" can be those of Mz | no | verdict lowered from Contradicted, severity lowered from Major | SI D p. 15 and p. 4 (P-62′m′, which primes them); p. 6 (Mz). D-08 and the survival on Γ-M stand |
| C-03 (was Major) | The strong colour is on degenerate bands only, where the projection is basis dependent | no | verdict raised to Supported, I-4 removed | p. 6, "Along K – Γ − K and symmetry-equivalent paths, the bands remain doubly degenerate"; Fig. 2d,e pale on -M-Γ-M. M-K degeneracy from symmetry (section 2) |
| D-06 (was Major) | Only the coplanar state has the mirror that protects loops | only as "strongest reading" | verdict to Partially Supported, severity lowered to Minor | p. 6, "a horizontal mirror symmetry is restored": the link between coplanar order and protected loops stands; only the wording on linear bands needs narrowing |
| B-07 (Major) | Rw near 8 %, single-crystal anisotropy supports in-plane moments, and a magnetic space group is named | yes | none; strengthened (rotation angle not fixed) | — |
| E-02 (Major) | Dilution raises the mean Cr-Cr separation, and the sentence is hedged with "likely" | partly | verdict changed from Contradicted to Unsupported (the data do not show the explanation false); severity unchanged, as it is the Discussion's account of why Cr7Se8 differs from CrSe | p. 7, "the Cr vacancies effectively increase the average Cr–Cr separation" |
| E-04 (was Major) | It is a tentative account of a minor anomaly that the paper also attributes to defects | no | severity lowered to Minor; verdict unchanged | pp. 4-5, "due to defects … domain-wall effects or spin-glass-like behavior": no headline or substantial conclusion rests on the J-diagram route |
| F-01 (Major) | Splitting follows from symmetry and order (p. 5); the EF shift is admitted (p. 8) | yes | none: the abstract's "realization" does not carry the caveat | — |
| F-02 (Major) | The sentence justifies the model only for spin splitting, and p. 8 states the EF shift | yes | none: the conclusions go on to claim crossings in Cr7Se8 | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Colour on degenerate bands read as non-zero in-plane polarization | Block rewritten; I-4, its figure and its resolution item removed (`figures/fig2d_sx.png` deleted); methods and ref. [15] note updated | group_C, 05, 06, ref_15 | C-03 | yes: Unsupported/Major to Supported |
| 2 | Exclusivity finding ignored that Mz is absent with alternating c moments | Split of what holds and what does not stated in the block | group_D, 06 | D-06 | yes: Unsupported/Major to Partially Supported/Minor |
| 3 | A sentence true of the planes as m′ was marked Contradicted | Block and synthesis reworded | group_D, 06 | D-10 | yes: Contradicted/Major to Partially Supported/Minor |
| 4 | An unestablished explanation was marked Contradicted | Verdict and text changed | group_E, 06 | E-02 | yes: Contradicted to Unsupported, Major |
| 5 | Severity of a side argument overstated | Lowered and moved to minor points | group_E, 06 | E-04 | severity only: Major to Minor |
| 6 | F-03 block said the doping proposal had no clear purpose; it aims to reach coplanar order without vacancies | Block rewritten | group_F | F-03 | no |
| 7 | Review implied the data fix the magnetic space group | Rotation-angle ambiguity stated | group_B, group_D, 05, 06 | B-07, B-08, C-06, D-09 | no |
| 8 | Bai et al. χ0 misquoted; χ0 fraction overstated | Values corrected | group_B, ref_21, citations | B-11 | no |
| 9 | Page numbers | Corrected | registry, blocks, 06 | see section 3 | no |

Final sweep: no source is marked as unusable; the imprecise value from C-003 no longer appears in any phase file.

## 7. Outcome

Verdicts after verification: 18 Supported, 14 Partially Supported, 6 Unsupported, 4 Contradicted. Severities: 1 Critical, 4 Major, 18 Minor, 1 Cosmetic, 18 none.

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-001 (ref. [13]): that its title (Cr3±xSe4, x ≤ 0.2) excludes Cr7Se8, used in A-02.

Not checked: the degeneracy on M-K against the authors' eigenvalues; any DFT or Rietveld calculation; ref. [16].
