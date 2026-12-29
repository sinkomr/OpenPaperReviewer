# 01 Checklist and reference triage

## A. Checklist

Techniques: magnetotransport/SdH, STM/STS, Josephson transport Ic(T), Josephson interferometry with current-density reconstruction. Ad hoc items were written for the last two, which carry the headline.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do Ic, widths, periods and fit parameters carry uncertainties? | C-UNCERTAINTY | Figs. 2-5 |
| P-3 | Is there a control junction where edge current should be absent? | C-CONTROLS | Figs. 4, 5 |
| P-4 | Is each ordinary alternative tested by measurement? | C-CONTROLS | pp. 6-8 |
| P-5 | Are Ic extraction and Js reconstruction described? | C-PROCESSING | Figs. 3-5 |
| P-6 | Is evidence in proportion to tier-3 claims? | C-EVIDENCE | abstract |
| P-7 | Are geometry, periods, widths and text consistent? | C-CONSISTENCY | Figs. 3-5 |
| P-8 | How many devices support each statement? | C-STATISTICS | p. 8 |
| P-9 | Are area and effective length given, so that the period can be tied to Phi_0 and the junction edges? | ad hoc: Hui et al., arXiv:1410.4205 | Fig. 4 |
| P-10 | Are the assumptions of the Fourier (Dynes-Fulton) reconstruction met, and are widths treated as unreliable? | ad hoc: Hui et al., arXiv:1410.4205 | Fig. 4d,e |
| P-11 | Are trivial edge states excluded as the source of a SQUID pattern? | ad hoc: de Vries et al., arXiv:1709.03727 | p. 7 |
| P-12 | Does the Ic(T) analysis discriminate ballistic from diffusive long junctions? | ad hoc: Dubos et al., arXiv:cond-mat/0008146 | Fig. 3d |
| P-13 | Is thermal phase diffusion excluded where E_J is near k_B T? | ad hoc: Borzenets et al., arXiv:1109.0769 | Fig. 3 |

Dropped core-card items: protection against expectation (blinding/randomization), effect sizes against significance thresholds, image duplication (panels are visibly distinct data).

## B. Reference triage

Records were checked with `verify_citations.py` (Crossref, this run) for [3], [11], [19], [20], [22]-[26], [34], [35], [37], [38], [43], [44]: all match. [11] carries an erratum (doi:10.1038/nmat3541); no claim leans on [11].

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| [22], [23] | main outside support for the WTI identification | p. 5 | high |
| [36]-[38] | theoretical basis of the Ic(T) law | p. 6 | high |
| [43] | basis for treating widths as upper bounds | p. 6 | high |
| [44] | sole support for the CPR shapes | p. 7 | high |
| [34], [35] | single electron pocket | p. 3 | medium |
| [19] | Lifshitz transition | p. 3 | medium |
| [24] | WTI in ZrTe5, challenges of isolating boundary transport | p. 2 | medium |
| [25], [26] | hinge-state suggestion | p. 7 | medium |

All other references are background, low priority; not record-checked because the PDF gives no identifier for them.

No placeholder citations were seen.

Relevant work not cited, found in this run:

- Manzoni et al., arXiv:1608.03433, and Jiang et al., arXiv:2003.13500, conclude that ZrTe5 is a strong topological insulator; a reader needs this to judge the WTI premise.
- de Vries et al., arXiv:1709.03727, show SQUID patterns from trivial edge states.
- Murani et al., arXiv:1609.04848, report spatially separated ballistic supercurrent paths on the edges of a 3D crystal (bismuth nanowire).
