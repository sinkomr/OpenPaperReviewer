# Verification log

Done in a fresh context: yes
Web access: yes (record lookups by script; source texts read from the copies downloaded in this run)

## 1. Sources

No source was found in error. C-012 (Hÿtch et al. 1998) was reached only as a record and stays unverified.

Valid: C-001 to C-011 (11 sources). Passages were matched in the downloaded preprints (C-001, C-003 to C-007, C-009 to C-011) and in the abstract records (C-002, C-008). Record lookup: 11 match; C-008 differs in year only (volume 22 is 2021, registry date 2022).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06, ED7c slopes | 5.6, 7.1, 7.9, 11.0 nm−1 | same | page 32 rendered at 350 dpi | yes |
| C-06, ED7e d0 | 0.027 to 0.038 nm | same | 1/36.4, 1/26.1 | yes |
| C-06, core form | gradient (b/a)/d on an axis | same | gradient of arg(a x − i b y) is ab r/(a²x² + b²y²) | yes |
| C-07, Fig. 4h fits | d0 0.49, 0.34 nm; m 1.1, 1.5; window 0.31–0.74 | d0 0.52, 0.38 nm; m 1.08, 1.45; window 0.31–0.79 | 900 dpi re-read; the first refit had left out the outermost left point (d ≈ 1.32 nm) of both cuts | no, corrected |
| C-07, base 10 | d0 0.21, 0.15 nm, "worse fits" | 0.23, 0.17 nm; m 2.5, 3.3 | the larger rms was a change of units; the real change is the exponent | no, corrected |
| C-01 counterexample | zeros if \|a\|+\|b\|>1 and \|\|a\|−\|b\|\|<1 | same, for non-parallel q1, q2 | triangle condition | yes |
| C-04 | π/4κ ≈ 1.0 nm, 2π/κ ≈ 8.0 nm; Eq. 39 factor 2 | κ = 0.78 nm−1; 1.01, 8.04 nm | sqrt(77.6/127); Hankel asymptotics | yes |
| Section 4 | π/0.44 = 7.14; 127 × 0.707² = 63.5 | 7.140; 63.48 | direct | yes |
| A-01 | row distance 7.8 Å = 2a cos 30° | 7.79 Å | a = 4.5 Å | yes |

`figures/fig4h_refit.png` was redrawn with all ten points per cut.

## 3. Quotations

All 24 claim texts were matched against the text. A-02 was not verbatim: the registry and block read "a single Eu impurity", while p. 4 reads "a single impurity". The claim now quotes the abstract sentence that names Eu interstitials. A-01 does not match only because of a line-break hyphen ("quasi-one-dimensional"); A-04, B-01 and C-07 differ only in symbols. The A-05 inner quotation from SI p. 43 is verbatim across a line break.

## 4. Consistency

`claims.json` was built from the registry and blocks; verdict, severity and confidence agree with the synthesis table after the C-08 change. The validator checks this.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (Critical) | "Ordinary" means one isotropic single-orbital scatterer, where only nodal lines occur (p. 6) | yes (strongest reading; multi-source counterexample) | none | — |
| C-02 (Critical) | The abstract says only "consistent with … including contributions from spin–orbit coupling" | no | answered: a possibility is not an established narrower form of "most likely mechanism"; Critical kept (a judgement) | — |
| C-09 (Critical) | Same; the model reproduces one region (Fig. 4c–f) | as C-02 | none; Critical kept | — |
| C-06 (Critical) | ED7e does show d0 rising monotonically, in the direction closer to the Fig. 4g cuts | partly in the block, not in the synthesis | answered with evidence and added to the synthesis: not proportional, about ten times shorter than the data fit, and no intrinsic length at a simple zero; Critical kept (a judgement) | — |
| C-07 (Critical) | The dashed model curve of Fig. 4h follows the data | no; the review had wrongly argued from the curve's shape, and the caption says it is calculated | answered: no other ratio, fit measure or parameters shown; block corrected | — |
| A-02 (Major) | SI §2 and DFT (Figs. 2, ED9) support an Eu interstitial | yes | none | — |
| A-05 (Major) | SI §3 also considers in-plane Eu spins | no | block and I-6 corrected; Major kept, because orbital phase is still not evaluated | — |
| B-02 (Major) | Filter dependence disclosed (ED10), control shown (ED3) | yes | none | — |
| B-03 (Major) | Dashed impurity lines and puddle discussion (SI §2) | yes | none | — |
| C-03 (Major) | Eu is 4f7, so the impurity can be spin-polarized (p. 14) | no | added; Major kept, as the assumption and parameters are unstated | — |
| C-08 (Major) | "Well-defined" is what Fig. ED6 shows as the ratio grows | partly | verdict Unsupported → Partially Supported; severity Major → Minor; confidence High → Medium | Fig. ED6 (p. 32) and p. 8: distinct cores appear only at larger tSO/t0 for the parameters used; no headline number rests on it (0.8 comes from Fig. 4h), so a "for these parameters" caveat is enough |
| D-01 (Major) | Phase mapping is demonstrated | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-02 claim text not verbatim | Replaced by the abstract sentence; p. 4 wording quoted in location and block | 02, group_A | A-02 | no |
| 2 | Fig. 4h refit omitted one point per cut; base-10 remark wrong | Refit, figure and text updated | group_C, 06, figures | C-07 | no |
| 3 | Dashed curve of Fig. 4h argued not to be an exponential, although it is the model calculation | Rewritten | group_C, 06 | C-07 | no |
| 4 | ED7e, which partly favours the paper, missing from the synthesis | Added to summary, I-2 and C-06 | group_C, 06 | C-06 | no |
| 5 | SI's in-plane spin case omitted | Added | group_A, 06 | A-05 | no |
| 6 | Eu 4f moment not mentioned | Added | group_C, 06 | C-03 | no |
| 7 | C-08 rated above what the evidence carries | Re-judged; moved out of I-6 to Section 4 | group_C, 06 | C-08 | yes |
| 8 | Refs. 5, 7, 9 said to be checked without the result; ref. 9 gives 9.2 K for its own sample | Results stated | 06, citations.json | — | no |

Final sweep: no source is marked as an error, so none remains to be removed.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (Hÿtch et al. 1998), which frames ad hoc checklist item P-11 only; no verdict or severity rests on it.
