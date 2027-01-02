# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that carry the headline: (i) precision resistance bridge (DSB) metrology on quantum Hall arrays; (ii) statistical inference of hidden faults from terminal measurements. Ad hoc items were written for both. All seven core cards apply.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available or fully described? | C-AVAILABILITY | whole paper |
| P-2 | Do samples and values agree everywhere, and can derived numbers be recomputed? | C-CONSISTENCY | text, SM, Table S1 |
| P-3 | Is there a control in which breakdown is present or injected and the criterion flags it? | C-CONTROLS | Sec. IV |
| P-4 | Is the evidence in proportion to the claims, and are conclusions no stronger than results? | C-EVIDENCE | abstract, conclusions |
| P-5 | Is every processing step (pooling, outliers, window definition) described? | C-PROCESSING | Figs. 3-4 |
| P-6 | Are number of readings and independence stated, and is the window statistic justified? | C-STATISTICS | Figs. 3-4 |
| P-7 | Do measured values carry uncertainties, with calibration of the reference resistors? | C-UNCERTAINTY | Figs. 3-4, p. 4 |
| P-8 | Is the deviation from nominal judged against a Type A + Type B uncertainty budget, and drift examined (autocorrelation or Allan deviation)? | ad hoc (bridge metrology); benchmark: CCEM companion guide, Metrologia 63, 039001 (2026) | Fig. 4 |
| P-9 | Is quantization of the tested array checked independently (Rxx, contact-pair checks, or a higher-accuracy comparison)? | ad hoc (quantum Hall metrology); benchmark: same companion guide | Secs. II, IV |
| P-10 | Are the bridge noise floors used for projections demonstrated or sourced? | ad hoc (bridge metrology); benchmark: Oe et al., Metrologia 59, 065007 (2022) | Secs. II.B, IV.C |
| P-11 | Is the reported probability conditioned on the data (posterior or false-pass rate) rather than a prior volume, and is prior sensitivity shown? | ad hoc (statistical inference); unverified judgement | Sec. III |
| P-12 | Is the fault scale µ supported, and is the result's sensitivity to it shown? | ad hoc (statistical inference); benchmark: Alexander-Webber et al., PRL 111, 096601 (2013) | Sec. III |

## Part B: Reference triage

Record checks were run with `verify_citations.py` on DOIs found through Crossref; no retraction or correction notice was returned for any of them.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [13] | theoretical basis (companion preprint) | Secs. I, III, IV.C | mismatch: title as cited differs from arXiv:2611.26016 | high |
| [2] | one of several supports for µ ≈ 1 Ω | p. 5 | matches | high |
| [26] | one of several supports for µ ≈ 1 Ω | p. 5 | matches | high |
| [27] | one of several supports for µ ≈ 1 Ω | p. 5 | matches | high |
| [28] | one of several supports for µ ≈ 1 Ω | p. 5 | matches | high |
| [23] | source of DSB noise floor | p. 4 | mismatch: year 1996 cited, 1966 recorded; title omitted | high |
| [24] | source of DSB noise floor | p. 4 | matches | high |
| [25] | source of DSB noise floor | p. 4 | matches | high |
| [7] | motivation; element-by-element verification infeasible | pp. 2, 15 | matches | medium |
| [30] | 5σ convention | p. 16 | matches | low |

Background, low priority (records match, no notices): [1], [3]-[6], [8]-[12], [14]-[22]. Small slips found by comparing the reference strings with the records: [5] article number "11" for 110901; [15] page 153503 for 153504; [17] title omitted. [29] is the paper's own supplement, with a placeholder URL "[URL]".

- **Incomplete or placeholder citations:** [29] "Supplemental Material at [URL]"; received date "XX November 2026" on the title page.
- **Uncited work:** none named. No search for related literature beyond the cited works was made.
