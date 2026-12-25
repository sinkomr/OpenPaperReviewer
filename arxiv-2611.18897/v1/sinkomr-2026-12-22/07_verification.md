# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012 (12 sources).

Records of all 12 entries were looked up with `verify_citations.py` (all match). C-008 had only its record; its preprint abstract (arXiv:2409.15583) was now opened. C-009 to C-012 cover references 35, 30, 1 and 28 of the paper, which the review mentions and which had no entry; their abstracts and records were read through OpenAlex. Other references of the paper for which Phase 1 only checked the record are not relied on by any finding and have no entry. The arXiv v1 record of reference 32 confirms the January 2026 date and that Gd is treated there; the simulated intensities were read in v3.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01 | factor 1/4; signs of g | same factor; sign statement wrong as first written | α polar angle from (H,H): ∂α/∂h = −sin α/q, ∂α/∂v = cos α/q. x = v, y = h gives g^xy = g^hv = −sin α cos α/(4q²); x = v, y = −h gives the opposite sign | factor yes; "wrong for any choice of axes" no |
| D-02, D-03 | derivative lobes rotated 90° from Fig. 3 | only for x along (H,H) | smoothed finite differences of the digitized maps: derivative along (K,−K) gives a central region wider along (H,H) (0.19 × 0.10), matching the g^xx inset | no |
| D-02 | top/bottom 15-17, left/right 2-3 | 14.8-17.0, 2.1-2.6 | rerun of the finite-difference script (derivative along (H,H)) | yes |
| C-01, synthesis §2 | norm 1.00 (0.95-1.07); residual 0.08-0.13 | medians 0.97-1.01; 0.08-0.13 | rerun of the digitization script | yes |
| B-03 | 0.25 and 0.83 near K | 0.23-0.27 and 0.82-0.84 | same run | yes |
| B-02 | \|Q\| 1.59, 2.46 Å⁻¹; ratio 1.08; shift −0.04 | 1.59, 2.46; 1.075; −0.038 | in-plane 1.15 Å⁻¹, Qz = 2πL/c; (0.82×1.47)/(0.63×1.78); −0.08/2.08 (form factors still recalled) | yes |
| B-03 | overlap below about 0.03 r.l.u. | 0.033 | 3 meV/(2×46 meV) | yes |
| A-08 | d̂y sign | same | J′ = −d̂x/2 − (√3/2)d̂y, so d̂y = −(J + 2J′)/√3 | yes |

## 3. Quotations

All 30 claim texts were compared with the paper's text by script: 10 exact, 4 as words only, 16 not matched because of symbols and line breaks. The claim texts behind Major findings and Contradicted verdicts that were not matched (A-02, A-07, C-02, C-05, D-01, D-02, D-05) and the other unmatched ones were read against the extracted text; no wording error was found. Not matched by script: A-02, A-03, A-04, A-06, A-07, C-01, C-02, C-03, C-05, C-06, D-01, D-02, D-03, D-05, E-02, E-06. Several page numbers were wrong by one and were corrected (A-01, C-03, C-04, D-02, D-04, E-06, Method 3).

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks with `build_claims.py --write`; its earlier D-01 and D-02 summaries were replaced. The synthesis table was updated for A-08, D-01 and D-03.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-07 | Only a global sign is open, g does not depend on it, and Gd has Ω = 0 | yes, in A-07 and A-09 | none | — |
| A-08 | Eq. (M.1) is correct; the special case is a slip that leaves g unchanged | partly | severity lowered, Major to Minor | Eq. (M.1), p. 7, and the Fig. 2 caption give the right expression; Eq. (3), p. 3, is unchanged under d̂y → −d̂y and \|n\| = 1 stays, so the conclusions stand after correction |
| A-09 | The claim is met for the metric; Ω follows from symmetry | yes | none | — |
| D-01 | x may run along (K,−K); the conclusions concern the angular pattern and state no magnitude | no | severity lowered, Major to Minor; reasoning corrected | Eq. (3), p. 3, with Fig. 2b,c gives the large metric at K (p. 2) without the closed formulas; Method 3, p. 7, uses Eq. (3). No magnitude is stated anywhere, so correcting factor and sign leaves the conclusions standing |
| D-02 | The text says the main panels assume a Dirac cone; with x along (K,−K) the patterns are right | partly | reasoning corrected; kept Major because the Fig. 3 caption ignores the stated assumption | — |
| D-03 | The claim is only that derivatives can be applied; Method 3 and the insets show it | no: the objection that the insets contradict Eq. (3) was wrong | verdict raised to Supported (severity removed) | Method 3, p. 7, and the Fig. 3 insets, whose elongations and signs agree with Eq. (3) for x along (K,−K); missing scales do not change what the claim says |
| D-04 | Main panels, insets and model agree in pattern | yes; one argument removed (xx/yy orientation) | reasoning corrected | — |
| D-05 | "Model independent" means no interaction model is needed | yes: the radial law of a-c is still assumed | none | — |
| E-01 | The framework is experimental; reference 32 is simulation only | yes, the narrower statement says so | none | — |
| E-03 | The evidence is in S6 and S7, which the reviewer did not have | yes (Cannot Evaluate) | none | — |
| E-04 | The abstract limits the method to ferromagnets; p. 6 is outlook | yes | none: the p. 6 statement names an antiferromagnetically stacked, anisotropic material and must be narrowed | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | g^xy sign called wrong for any choice of axes | It depends on axis orientation; the axis-independent problem is the mismatch between the printed product and Fig. 3c | 03_scrutiny/group_D.md, 06_synthesis.md, 05_methods.md, claims.json | D-01 | severity Major to Minor |
| 2 | Fig. 3a,b and insets said to be rotated against Eq. (3), assuming x along (H,H) | They agree for x along (K,−K); the finding is now that x and y are undefined | same | D-02, D-03, D-04 | D-03 Partially Supported/Major to Supported |
| 3 | d̂y slip rated Major | Re-rated | group_A.md, synthesis, claims.json | A-08 | severity Major to Minor |
| 4 | Page numbers off by one | Corrected | registry, group_C.md, group_D.md, group_E.md, 00_extraction.md, ref_33.md | A-01, C-03, C-04, D-02, D-04, E-06 | no |
| 5 | Sources mentioned without a table entry; C-008 record only | Entries added, C-008 abstract opened | citations.json, synthesis, ref_34.md | none | no |
| 6 | CoTiO3 called antiferromagnetic on an abstract that did not say so | Passage opened; wording now "antiferromagnetic stacking" in the synthesis | citations.json, synthesis | E-04 | no |

Final sweep: no source was marked as an error; a search of the phase files found no remaining use of the withdrawn statements about rotated lobes or the xy sign for any choice of axes.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The Gd form-factor values and lattice constants in B-02 are recalled and are marked as such; they rest on no cited source.
