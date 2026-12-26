# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: sputtering/XRR/RBS, MOKE, VSM, element-specific XMCD with luminescence-yield detection, micromagnetics. Ad hoc items were written for MOKE, XMCD and micromagnetics. No user concerns.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Figs. 4–6 |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | Table I |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY | Table I, ratios |
| P-5 | Is instrument calibration described? | C-UNCERTAINTY | Method |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | single films, bare SmCo |
| P-7 | Is each headline interpretation tested against alternatives by measurement? | C-CONTROLS | Sec. III |
| P-8 | Are processing steps (normalisation, background) described? | C-PROCESSING | Figs. 5, 6 |
| P-9 | Do fitted features survive other analysis choices? | C-PROCESSING | Fig. 4 |
| P-10 | Do independent methods support each headline claim? | C-EVIDENCE | Sec. III |
| P-11 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, conclusions |
| P-12 | Do samples and values agree everywhere? | C-CONSISTENCY | whole paper |
| P-13 | Can derived numbers be recomputed? | C-CONSISTENCY | Table I |
| P-14 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3–6 |
| P-15 | Is the number of samples behind each result clear? | C-STATISTICS | Fig. 4 |
| P-16 | Is the scatter consistent with the error bars? | C-STATISTICS | Fig. 4 |
| P-17 | Is perpendicular remanence loss separated from domain formation and in-plane order (in-plane loops of the same samples)? | ad hoc; unverified judgement | Figs. 2, 3 |
| P-18 | Is the luminescence-yield signal checked for a field-dependent background (bare substrate or reference)? | ad hoc; unverified judgement | Figs. 5, 6 |
| P-19 | Is the cell size small compared with the exchange length? | ad hoc; benchmark MuMax3 paper [C-012] | Sec. III B |
| P-20 | Are fitted simulation parameters checked against independent measurements on the same samples? | ad hoc; unverified judgement | Table II |

Core items on randomisation, blinding, effect-size thresholds and separate-data duplication were folded out as not applicable or raising nothing (no panel repeats another).

## Part B: Reference triage

Record check by DOI (verify_citations.py) for [4], [5], [13], [20], [24], [25], [37], [39]–[41], [47]: all match; no notices reported. [12], [42] matched by title through OpenAlex.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [39]–[41] | basis of the Dc method (Hc ∝ 1/D) | p. 8 | matches | high |
| [20] | xcomp shift with underlayer; interface proximity | pp. 3, 8, 12 | matches | high |
| [5], [13] | xcomp ≈ 0.22, Tcomp, TbCo PMA | pp. 2, 4, 12 | matches | high |
| [12] | TbCo Ku and A | p. 13 | matches (title) | medium |
| [4], [6], [42] | SmCo anisotropy and exchange stiffness | pp. 2, 6, 13 | matches for [4], [42] | medium |
| [45]–[47] | TM-TM exchange dominates | p. 15 | [47] matches | medium |
| [37] | basis of luminescence-yield detection | p. 5 | matches | medium |
| [43] | source noted on Fig. 7 (thesis) | Fig. 7 | not checked | low |

All other references ([1]–[3], [7]–[11], [14]–[19], [21]–[36], [38], [44]–[46]): background or tool citations, low priority.

Incomplete citations: none found. [3] is a vendor web page. [37] is a 1968 study of MgO luminescence; it is not a description of luminescence-yield XMCD detection.

Uncited relevant work: none named.
