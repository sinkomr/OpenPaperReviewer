# Verification log

Done in a fresh context: yes
Web access: yes

Sources were checked against the arXiv copies opened in this run (held locally); DOI records were looked up with `verify_citations.py` (8 of 8 match; three titles compared by hand).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Turowski et al., Appl. Surf. Sci. (2023), read as arXiv:2212.00816v1 | full_text | error | unsupported | The "no Rashba-split states" remark concerns the films before deposition, not after Fe. Statement corrected in B-03 and ref_60, dropped from I-4. Gap statements, coverages (in Å) and temperatures rechecked |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008 (7 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, I-4 | α 2.3 eV·Å with drawn inner branch | 2.30 | 0.103 × (0.082 − 0.029)/(0.029 × 0.082) | yes |
| C-01, I-4 | α 0.6 eV·Å if inner branch on cone | 0.62 | 0.103 × (0.082 − 0.055)/(0.055 × 0.082) | yes |
| B-04, Fig. 2l reading | inner ±0.029, TSS ±0.055, outer ±0.082 Å⁻¹; DP −0.145, KP −0.103 eV | same | pixel positions at 900 dpi | yes |
| E-02, I-3 | TSS filling unchanged in n-type Fe film | same | Fig. 2j and 2l at 900 dpi: DP −0.145 eV and cone ±0.054–0.055 Å⁻¹ at E_F in both | yes |
| B-03, I-4 | two contours per side | same | Fig. 2h, 2k and momentum cuts of 2k: one contour outside the cone | yes |
| C-01, C-02 | Fe 1.85 / 2.5 at 0.2 ML; Mn 3.3 ± 0.25 at 0.4 ML; curve 3.5 at 0.6 ML | same | Fig. 5a, b at 300 dpi | yes |
| D-02 | Δk 0.056 → 0.034 ± 0.0025 Å⁻¹ | same | Fig. 5c | yes |
| A-01 | x = 0.31 | 0.310 | 14.79/47.77 | yes |
| B-10 | about 120 meV | 122 meV | Fig. 5b, −0.028 to −0.150 eV | yes |
| C-08 | 3–3.4 eV·Å | about 2.5–3 | 7.62 × 0.13/0.4 = 2.48; /0.35 = 2.8 | no; corrected |

## 3. Quotations

All 38 claim texts were matched mechanically: 31 exactly, 2 ignoring numbers and symbols (C-01, C-06), 5 not found in the plain extraction (B-01, B-03, B-05, D-03, D-04). Those five were found in a second extraction or in the arXiv abstract. Quotations from C-001 to C-004 behind Major and Critical findings were compared with the source text.

## 4. Consistency

`build_claims.py` reports 0 problems after the changes. No mismatch between blocks, synthesis table and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-04 | Alternating ions give "inversion-like" symmetry; (001) keeps most bulk symmetries; no splitting is seen | partly | answered with evidence; stays Critical. The observation is D-01, a separate claim; no narrower form of the symmetry statement holds | — |
| D-05 | Discussion says "surface perturbations"; Δk falls monotonically; ref. 81 shows fragility to disorder | partly | answered with evidence; stays Critical. Disorder is a candidate, untested, and the abstract names charge | — |
| E-02 | Adsorbate charge enters surface states: p-type gains electrons, n-type gains new occupied subbands; such a well gives coexistence in the model | partly | verdict lowered (Contradicted to Partially Supported); severity Critical to Major | Results, Fe deposition (Fig. 2b–d, 2k) and Theory (Fig. 4): doping by the adsorbate survives as a plausible route; only "filling of the TSS" fails, for the n-type film |
| B-03 | Outer branch follows a Rashba fit and flattens near its bottom; 0.2 ML shows it clearly | yes | none; Fig. 2k also shows only one outer contour | — |
| B-04 | Inner branch is hidden in intensity inside the cone | no | answered in block; stays Major | — |
| C-01 | The outer branch alone constrains α | yes | none; no fit parameters given to test it | — |
| C-02 | Mn exceeds Fe in both carrier types from 0.2 ML | no | answered with evidence (one film each, reversal at 0.1 ML) | — |
| C-04 | Fig. 2k and 2l show the outer branch meeting the cone at similar energy | yes | none; two coverages and no inner branch | — |
| C-05 | Worded as "supporting the notion"; theory cited | yes | none; the premise (fixed E_F − E_D, fixed field) is not shown | — |
| E-01 | Paper says the model is qualitative | yes | none; the abstract goes on to say the calculations corroborate the data, and "prove" with an untested condition | — |
| F-02 | Discussion limits the statement to 8–80 K | partly | answered; stays Major because the Conclusion omits the range and the 200 K gaps are not discussed | — |
| F-03 | The sentence is about a magnetic gap, which ref. 60 also rejects | partly | severity lowered (Major to Minor); the narrowing is carried by F-02 | Discussion, third paragraph: "rather than developing the expected magnetic gap" and the 8–80 K range; the conclusion of no magnetic gap stands |
| F-04 | OAM part is offered as a suggestion | yes | none; the abstract asserts it | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-001 said to report no Rashba splitting after up to 0.45 Å Fe | Restricted to films before deposition | 03_scrutiny/group_B.md, 06_synthesis.md, 04_references/ref_60.md, citations.json | B-03 | no |
| 2 | E-02 judged too strongly | Partially Supported, Major; I-3 moved to Major | group_E.md, 06_synthesis.md, claims.json | E-02 | yes |
| 3 | F-03 rated Major; position of ref. 60 in the paper's sentence imprecise | Minor; ref. 60 described as among the deposition studies (57–60) | group_F.md, 06_synthesis.md, claims.json | F-03 | severity only |
| 4 | Gap summary omitted the 65 meV value and that coverage is in Å and only one sample was followed in temperature | Added | group_F.md, 06_synthesis.md, ref_60.md | F-02 | no |
| 5 | Rb result described as "hundreds of meV", composition not given | x = 0.15, p-doped to well into n-type | group_D.md, citations.json | D-05 | no |
| 6 | C-08 estimate | About 2.5–3 eV·Å | group_C.md | C-08 | no |
| 7 | Checklist said C-001 measured "the same films" | "films of the same compositions" | 01_checklist_and_references.md | none | no |
| 8 | Registry listed ref. 60 as cited at the F-02 location | Corrected | 02_claims_registry.md | F-02 | no |
| 9 | Replies for the authors not recorded | Added | group_B–F | B-04, C-02, D-04, D-05, F-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement that was wrong.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among those in the citations table. All were read as preprints. Refs. 57, 61–63 and 74 of the paper were not opened; no verdict rests on them.
