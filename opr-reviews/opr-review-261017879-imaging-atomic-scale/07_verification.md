# Verification log

Done in a fresh context: no. No sub-agent tool was available in this session, so the whole method, Phase 7 included, ran in one agent, as SKILL.md allows. The checks below were done by re-opening the sources and the paper, and by recomputing every number, not from memory.
Web access: yes

This run was not resumed; it started from an empty output folder.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Ivanova et al., APL 128, 202602 (2026) [25] | abstract | could not open (full text) | — | Kept as unverified. E-02 is Unsupported on other grounds (untested mechanism, polytype mismatch), so no verdict rests on it. |
| C-010 | Edmond dataset doi:10.17617/3.IMYAUM | metadata | could not open (contents) | — | Kept as unverified. It is used only for the availability item. |
| C-011 | Dynes et al., PRL 41, 1509 (1978) [21] | metadata | not opened | — | Unverified. No verdict turns on it. |
| C-012 | Heil et al., PRL 119, 087003 (2017) [26] | metadata | not opened | — | Unverified. E-03 rests on C-006 and C-007. |
| C-013 | Hegde et al., Physica B 406, 1143 (2011) [23] | metadata | not opened | — | Unverified. No verdict turns on it. |
| C-014 | Shi et al., PRB 111, 174107 (2025) [24] | metadata | not opened | — | Unverified. No verdict turns on it. |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009 (8 sources).

- **Records.** Each was opened in this run, and its record matches per `verify_citations.py` (run on all 30 paper references, and again on `citations.json`).
- **Quotations.** Each quotation in `citations.json` was taken from the opened text.
- **C-003 (abstract only).** It is confirmed only for what the review attributes to it: a bulk DFT study, with charge transfer from SnS to NbS2. Whether its full text supports the paper's relaxation argument is recorded as "Could not access" in `04_references/ref_20.md`.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03 | Δ0 = 0.410 meV | 0.4095 meV | 1.76 × 0.08617 meV/K × 2.7 K | yes |
| D-03 | Δ(0.75Tc) = 0.318 meV | 0.3186 meV | 0.776 × 0.4106 (weak-coupling gap equation solved numerically, Δ/Δ0 = 0.776 at t = 0.75) | yes |
| D-03 | Δ ≈ 0.25 meV (midpoint Tc ≈ 2.45 K) | 0.25 meV | t = 0.816, Δ/Δ0 ≈ 0.685 (interpolating 0.776 at t = 0.75 and 0.665 at t = 0.83), × 1.76kB × 2.45 K = 0.372 meV | yes |
| D-03 | Δ ≈ 0.19 meV (Tc = 2.25 K) | 0.188 meV | t = 0.89, Δ/Δ0 = 0.550, × 0.341 meV | yes |
| B-03, group B geometry | NbS2 Bragg radius 3.48 nm⁻¹; row spacing 0.288 nm | 3.477 nm⁻¹; 0.2876 nm | 2/(√3 × 0.3321); (√3/2) × 0.3321 | yes |
| B-03 | lattice constant from |q| ≈ 2.95 nm⁻¹ ≈ 0.39 nm; row spacing ≈ 0.34 nm | 0.391 nm; 0.339 nm | 2/(√3 × 2.95); 1/2.95 | yes |
| B-07 | SnS b/2 = 0.2875, NbS2 b/2 = 0.2876, SnS a/2 = 0.2837 nm; ≈1.3% difference | 0.2875, 0.2876, 0.28365; 1.34% | from C-001 parameters | yes |
| D-05 | beat period ≈ 2.0 nm; supercell ≈ 4.0 nm | 1.94 nm; 3.97 / 3.99 nm | 1/(1/0.28365 − 1/0.3321); 7 × 0.5673, 12 × 0.3321 | yes (≈1.9–2.0 nm) |
| A-01 | c ≈ 1.17 nm from (002) at 2θ ≈ 15.1° | 1.172 nm | 2 × 0.154056/(2 sin 7.55°) | yes |
| D-02 | zero-bias conductance 0.51 (Γ ≈ 0), 0.65 (Γ = 0.1), ≈0.78 (Γ = 0.25 meV) at 2.0 K, Δ = 0.33 meV | 0.506, 0.648, 0.780 | thermally broadened Dynes DOS, numerical integration, normalized at 2.5 mV | yes |
| D-04 | ≈3,300 pixels ≈ 58 × 58 at ≈0.07 nm/pixel | sum of histogram bars ≈ 3,360; 4 nm/58 = 0.069 nm | read from Fig. 4(c) | yes (approximate) |

The figure-reading values (peak radii ≈88–91 px on a 148 px = 5 nm⁻¹ bar; Fig. 2(d) spacings) were re-measured on a second, independent crop of the rendered page and agree within ≈3%.

## 3. Quotations

- **Method.** Every claim text in `claims.json` (all 26) was compared by script with the paper's text, normalized for whitespace, line-break hyphenation and page numbers. All are verbatim.
- **E-01.** This one initially failed the check because the quote spans a page break (page number "4" inside the sentence). It was checked by hand and is verbatim.
- **Extra quotations.** Quotations in the scrutiny blocks that add text beyond the registry quote were checked by hand against paper.txt. These are the abstract and conclusion parentheticals in A-03, B-08, D-01 and D-05.

## 4. Consistency

- **Before the fix.** Verdicts, severities and confidences agreed between the group files, the synthesis table and `claims.json`, apart from the severity change in section 6.
- **After the fix.** All three agree.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| B-07 (Contradicted, Critical) | "0.33 nm" for NbS2 was meant as the Bragg-plane (row) spacing. The point is that the SnS square period equals that spacing along a direction where it does not in bulk. | yes, in B-07/B-08 | Answered with evidence (below). |
| B-07 | The scanner is correctly calibrated, so the surface lattices really are larger. | yes, in B-03 | Answered: then the sixfold lattice has a ≈ 0.38–0.39 nm and cannot be NbS2 (0.332 nm), contradicting their own assignment. |
| B-07, B-08 | Reading of peak radii from a figure is imprecise. | partly | Confidence kept at Medium. The equality of radii is also stated in the paper's text ("aligned with the 0.33 nm periodicity"). |
| B-08 (Unsupported, Critical) | The surface could be relaxed in a way that coincidentally reproduces bulk-like FFTs. | yes | Unsupported (not Contradicted) is kept for B-08: the data do not exclude relaxation, they fail to show it. |
| B-09 (Unsupported, Critical) | Refs. [19, 20] show SnS is unstable without constraint. | yes | No change; the sources concern bulk (C-003, C-004) and the difference itself is not shown. |
| B-06 (Major) | The 0.33 nm square period is what was measured. | yes | No change; it is measured in an uncalibrated scale that the paper's own NbS2 reference shows to be ≈15% off. |
| D-05 (Major) | The body states the limits ("within the spatial range and experimental resolution"). | yes | No change. The abstract omits these limits and the termination, and no detection limit is given. |
| A-03, B-03, D-02 (Major) | Phase identity is not in doubt; the NbS2 assignment is right; the gaps are equal. | yes | No change of verdict. The narrower statements are stated in each block and in the synthesis. |
| F-01 (Major) | The "picture" is mainly the termination identification and the equal gaps. | yes | No change. The abstract also includes the surface-registry claim. |

On the first B-07 reply, the answer with evidence is this:

- **Matching spacing.** In the bulk, the NbS2 row spacing along b (0.2876 nm) equals SnS b/2 (0.2875 nm) [C-001]. A square period equal to the NbS2 row spacing is therefore the bulk relation.
- **Only direction possible.** For a square net with axes along a and b, as in the paper's own Fig. 2(b) model, a first-order hexagonal NbS2 peak can coincide with a square peak only along b*. The hexagonal peaks lie along b* and at ±60° from it, never along a*. The coincidence the paper reports is therefore the commensurate b direction, not a new one.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The rubric rule that a headline claim judged Partially Supported carries severity Major had been misapplied. The validator flagged it, and on the merits the rubric rule applies: each is a headline claim that stands only in a narrower form. | Severity Minor → Major | 03_scrutiny/group_A.md, group_B.md, group_D.md, 06_synthesis.md (items moved from §4 to §3.2), claims.json | A-03, B-03, D-02 | no (severity only) |
| 2 | Sources mentioned as "not opened" ([21], [23], [24], [26]) had no citation ids. | Added C-011 to C-014 as unverified, and tagged them in group_D.md and group_E.md. | group_D.md, group_E.md, 06_synthesis.md, citations.json | D-02, E-02, E-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked as an error).

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them:

- C-005: the paper's ξc ≈ 2 nm (E-02). It is reported as unverified, and no verdict rests on it.
- C-010: the contents of the dataset (availability, Topic 7).
- C-011 to C-014: background mentions only.

`verify_citations.py` on `citations.json`: 13 matches, 1 not found. The one not found is C-010, a DataCite DOI with no Crossref record; it resolves at doi.org to the Edmond repository, and it stays unverified.

Validator: `validate_review.py` passes with 0 errors and 0 warnings. With `--posting`, it flags 1 error: `00_extraction.md` reproduces the paper's abstract and must not be posted as is.

Sub-agents: none used (none available in this session).
