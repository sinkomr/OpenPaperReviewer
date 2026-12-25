# Verification log

Done in a fresh context: yes (a separate agent given the phase files, the paper and the downloaded sources, not the reasoning that produced them)
Web access: yes (some hosts blocked by network policy; not worked around)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Huijben et al. 2008 | full_text | error | unsupported | D-04 cited it for a C-type interface proposal and omitted that the source reports no sign of it down to 5 unit cells; wording patched, D-04 verdict stands. F-02 wording "a later study" also fixed (it predates ref. [2]) |
| C-012 | Rodriguez-Carvajal 1993 | metadata | could not open | — | stays unverified; only the record is used |

Valid: C-001, C-002, C-005, C-007, C-009, C-010, C-011 (7 sources). C-004 (was unverified): abstract read on the publisher page, now confirmed. C-008: preprint Sec. 2.2 read, now full_text. Record lookup: 11 of 11 records match.

Also found: the paper's ref. [3] lists wrong co-authors (record: Hibble, Cooper, Hannon, Fawcett, Greenblatt). Phase 1 had recorded it as matching.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05 structure factors | 2.73 / 0.73 | 2.73 / 0.73 | \|Σ s exp(2πilz)\|, z = 1/12, 3/12, 5/12; uniform 2.73 at l = 1/2 and 13/2, 0.73 at 5/2 and 7/2; + − + the reverse | yes |
| C-05 arrangement in Fig. 3 | 6 uniform, 8 + − + | same | Fig. 3 viewed; 2 uniform and 4 + − + likewise | yes |
| C-05 ratio | 1/14 | 0.072 | (0.73/2.73)² | yes |
| C-05 Table I counts | 406, 432, 510, 653 | same | 5400 × 7.52, 8, 9.45, 12.1 % | yes |
| C-05 Fig. 4 heights | 150, 210, 200, 200 | about 150, 208, 200, 200; widths all about 0.14 in l | read from fig4.png | yes; equal widths do not explain the ratios |
| D-02 moment estimate | m ≈ 3 µB; 20-50 counts at 1 µB | m ≈ 2.2-3.3 (up to 4.3 with equal-spaced z); about 10-45 counts | drawn height / m² | no: corrected |
| D-02 (0 0 5/2) scatter | ±2 against ±6 | points 37-41; √39 = 6.2 | fig4.png | yes |
| B-03 image size | about 21 nm wide of 58 nm | 21 nm across, about 12 nm of it film | scale bar 5 nm; interface position in Fig. 1 | partly: corrected |
| E-01 | factors 2 to 2.4 | 1.9, 2.4, 2.2 | 3.15/1.65, 0.6/0.25, 1.55/0.70 (Figs. 6, 7) | yes (about 2) |
| E-04 | 0.40, 0.5, 0.65 | same | fig6.png intercepts at 300, 100, 5 K | yes |
| E-05 | 0.25, 0.13 | same | fig7.png | yes |
| E-06 | 0.2 T | 0.204 T | 4π×10⁻⁷ × 9.274×10⁻²⁴ / 5.7×10⁻²⁹ | yes |
| B-05 Table II spacings | 3.75, 3.75, 4.20, 4.06, 4.09, 4.26 | same | Δz × 24.10 Å; first set would give z(La2) = 0.1535 | yes |
| B-06 | 13.47 Å; 5.9 units | 13.47; 5.92 | 2√3 × 3.889; (√3/2)5.5²×13.3 / 3.889³ | yes |
| E-08 | 4-7 % | 3.5-6.8 % | 0.13/3.7, 0.25/3.7 | yes |

## 3. Quotations

All 33 claim texts were matched against plain.txt. B-04 was not verbatim ("epitaxy" for "epitaxial"): corrected. E-03 and F-03 are split by page breaks or figure captions and were checked by hand: verbatim. Quoted strings in the phase files were matched mechanically; one paraphrase in quotation marks (C-04, "c or in-plane") had the marks removed. C-05 quoted a sentence about units that the verdict did not contradict; it now quotes the sentence asserting the calculation for the Fig. 3 models.

## 4. Consistency

After rebuilding claims.json from the registry and blocks: no difference between blocks, synthesis Appendix A and claims.json.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 (Critical) | Empty antiparallel-stacking scans and hysteresis fit ferromagnetic alignment across BTO; the abstract says "suggest" | no | answered with evidence: alignment is not the mechanism or the high TC; Sec. VI has no hedge. Kept | — |
| F-02 | Sec. I cites ref. [2] and says own TC data were inconclusive | yes | none | — |
| D-02 | Drawn curves are far above the noise, so the models are excluded | yes, for large moments | kept; moment figures corrected | — |
| D-04 | Sec. III restricts to ferromagnetic planes because of double exchange | partly | answered: abstract and Sec. VI drop the restriction. Kept | — |
| B-03 | XRD also shows quality (not shown) | yes | none | — |
| C-04 | Sec. III takes maximal subgroups of P4mm, which keep the two-fold axis | yes (assumption, not observation) | none | — |
| C-05 | Labels 6 and 8 are interchanged; both positions were measured and are empty | partly | severity Major → Minor | Sec. IV bullets and Fig. 4 (pp. 4-5): (1 0 1/2) and (1 0 5/2) are both empty, so each drawn model's strong reflection was sought and the eliminations survive a corrected table; the drawn curves are the smaller values, so they do not overstate the signal |
| E-01 | The paper says E1's component is smaller; "similar" means loop behaviour | no | verdict Contradicted → Partially Supported; severity kept Major because the abstract's value ignores the sample difference | Sec. V, p. 6, "with a ferromagnetic component smaller than that of E2": the difference is disclosed, and the loop shapes are alike |
| E-04 | "∼0.5" covers 0.4 | partly | confidence High → Medium; Major kept (one sample, other about half at 10 K) | — |
| E-05 | The abstract need not mean room temperature for both directions | yes: the sentence reads that way and no 300 K c-axis loop exists | none | — |
| F-04 | Sec. VI claims only feasibility | partly | kept Major: the abstract says "elucidating", and the rubric's headline rule requires Major for a narrowed headline claim | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Huijben cited for a proposal it reports not seeing | wording | group_D, citations, synthesis App. B | D-04 | no |
| 2 | "A later study" for a 2008 paper | wording | group_F | F-02 | no |
| 3 | Ref. [3] record said to match | authors mismatch recorded | 01, ref_3, group_A, synthesis, citations | A-03 | no |
| 4 | Park et al. used from recall | abstract read | group_A, citations, synthesis App. B, C | A-03 | no |
| 5 | STEM field described as 21 nm of the stack | about 12 nm of film shown | 00, group_B, synthesis I-7 | B-03 | no |
| 6 | Moment estimate | 2-4 µB; 10-45 counts | group_D | D-02 | no |
| 7 | C-05 claim text and severity | new verbatim sentence; Minor; width check added | registry, group_C, synthesis | C-05 | severity only |
| 8 | E-01 verdict | Partially Supported | group_E, synthesis App. A | E-01 | yes |
| 9 | E-04 confidence | Medium | group_E, synthesis App. A | E-04 | no |
| 10 | F-01 and D-04 replies not addressed | added | group_F, group_D, synthesis I-1 | F-01, D-04 | no |
| 11 | B-04 misquote; C-04 quotation marks | fixed | registry, group_B, group_C | B-04, C-04 | no |

Section headings of the synthesis were checked against the changed severities: I-5 still holds two Major findings (D-02, D-04) and I-4 one (E-01).

Final sweep: after corrections, a search of every phase file found no remaining use of the Huijben statement as first worded.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (record only), which supports no verdict. Ref. [7] of the paper was not found and ref. [5] was not opened; neither is in the citations table as support for a finding.
