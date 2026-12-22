# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No source in the citations table had an error or could not be opened.

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources).

- Records: all six matched by identifier lookup (`verify_citations.py`).
- Quotations: those of C-001, C-002, C-004, C-005 and C-006 match the downloaded texts mechanically. C-003's matches the abstract in the Crossref record, fetched again (abstract access only).
- C-001 (basis of Major findings) was reread. Its statements were checked, including the h table. The description of the phantom errors was sharpened (correction 2).
- Outside the table: the paper's ref. [51] was not opened, and nothing rests on it. The arXiv identifier for ref. [45] and the correction notice on ref. [39] in Phase 1 are record checks of the paper's reference list; no finding uses them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Topic 1, B-01 | q_z,max ≈ 9×10⁻⁴ Å⁻¹; π/q_z ≈ 0.35 µm | 9.03×10⁻⁴; 0.348 µm | 0.0052 × sin 10°; π / 9.03×10⁻⁴ Å | yes |
| D-01, I-5 | period 32 nm vs 121 nm | 32.0; 120.8 nm | 4π×10⁻¹¹ / 3.93×10⁻³; 2π / 0.0052 Å⁻¹ | yes |
| D-01, I-5 | Ms ≈ 1.5×10⁵ A/m, 6.6 times smaller | 1.51×10⁵; 6.6 | 1900 G / 4π = 151 emu/cm³; 10⁶ / 1.51×10⁵ | yes |
| E-02, I-4 | mean \|Q\| 0.195, 0.136, 0.033, 0.14 | same | 1.56/8; 0.68/5; 0.13/4; 0.70/5 (columns checked on the page image) | yes |
| B-02 | lattice spacing 140 nm | 139.5 nm | 4π / (√3 × 0.0052 Å⁻¹) | yes |
| A-06 | 1.9 and 7.6 µm | 1.905; 7.62 µm | dx = 2π/(3.3×128) µm; ×128, ×512 | yes |
| C-03 (figure read) | dots per slice b–g | b 1, c 1, d 2, e 0, f 1, g 2 | Fig. 3 at 300 dpi | yes, but see correction 1 |
| A-05, C-03 (from C-001) | 220 to 106 µm⁻³; phantom B 87 vs 148 to 84 | values match the table | read from Table I of C-001 | numbers yes; wording corrected (2, 3) |

## 3. Quotations

All 35 claim texts were matched against the raw text of the paper: 34 exact. E-04 was not matched because a page break and figure text interrupt the sentence; checked by hand, verbatim, p. 4–5. Page locations of the claims agree with the PDF, using printed page numbers (Supp. p. n is PDF p. n + 9). Some scrutiny text used PDF page numbers for the supplement; A-01 and A-02 were relabelled.

## 4. Consistency

`build_claims.py` found no mismatch between the registry and the blocks before the corrections. After them, `claims.json` was rebuilt from the blocks. The synthesis table was updated for C-06, the only changed verdict.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01, G-01, F-01 | The method was validated on phantoms at an even smaller angular range (5.8°) in [21] | no | answered with evidence: that test compared averages, not individual objects; Major kept | — |
| C-01 | Slices in order of depth show the merging | yes | none | — |
| C-02 | Caption and ref. [57] identify bimerons at antivortices | yes: no charge is given | none | — |
| C-03 | Fig. 3a shows adjacent pairs; a slice can cut only one partner | no; the block overstated the gap | finding narrowed to charges, pairing rule, depths; Major kept because it rests on unestablished bimerons (C-02) | — |
| C-04 | p. 6 words the mechanism as "may mediate" | yes: abstract and results assert it | none | — |
| C-05 | Supp. p. 5 describes the pathway | yes: no charges | none | — |
| D-01 | Simulations are only supporting and qualitative | yes: no unit mapping, no charges | none | — |
| D-02 | p. 6 cites tilted-field destruction in [66] | no | answered with evidence: a different study, not the simulation said to be run; Major kept | — |
| E-02 | Supp. p. 6 explains 0.035 T values by the phase boundary | partly | answered with evidence; Major kept | — |
| E-03 | It is a qualitative remark in the supplement | yes: total Q never given, and it supports the vortex-mediation conclusion | none | — |
| E-04 | The sentence says "suggest" | no | answered with evidence: the hedge is dropped in the abstract and conclusions; Major kept | — |
| F-02 | Simulations and [66] support metastability | yes (D-02) | none | — |
| G-06 | "Paves the way" is outlook | yes: it also asserts realized dynamics | none | — |

No severity or verdict was lowered.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-03 and I-2 presented single dots in some slices as missing partners, although Fig. 3a shows adjacent pairs | Finding restated | group_C, 06 | C-03, C-04 | no |
| 2 | "Large factors" for phantom B errors mixed magnetization-matched and unmatched runs | Matched-magnetization values given | group_C | C-03 | no |
| 3 | h dependence of defect density stated without saying that ⟨mz⟩ changes with it | Added | group_A, 05 | A-05 | no |
| 4 | C-06 judged only "lacks comparison"; its reasoning addressed meron-pair charge and passed over the Q = 0 targets in [30] and the paper's own p. 5–6 | Rejudged | group_C, ref_30, 06 | C-06 | Unsupported → Contradicted (Minor, Medium) |
| 5 | Method paper's own phantom validation at 5.8° not addressed | Reply added and answered | group_B, 05 | B-01 | no |
| 6 | C-04 did not note that [21] mentions bimerons | Added | group_C, ref_21, 06 | C-04 | no |
| 7 | [38] described as 3D imaging | Reworded as identification of a 3D texture, not a volume reconstruction | group_G | G-02 | no |
| 8 | Defence replies for D-02, E-02, E-04 missing; G-04 basis lacked the paper passage | Added | group_D, group_E, group_G | D-02, E-02, E-04, G-04 | no |
| 9 | Supplement page numbers mixed with PDF page numbers | Relabelled | group_A, 06 | A-01, A-02 | no |
| 10 | Verification line said partial, although every source relied on is confirmed | Set to all, with its scope stated in the limits | 06, run.json | — | no |

Final sweep: no source was marked as an error, so none remains in use as one.

## 7. Outcome

Citation verification: all.

Sources still unverified and the statements that rest on them: none. The published version of [21] was not opened (the review cites the arXiv version), and C-003 was read as an abstract only (G-04, Confidence Medium).
