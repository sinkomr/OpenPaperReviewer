# Checklist and reference triage

## Part A: Checklist

Techniques: GIXRD, XRR, HRTEM/SAED, XPS depth profiling, VSM (loops, ZFC/FCW). Ad hoc items are written for XPS, XRR/magnetometry (dead layer) and exchange bias/thermomagnetics.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | p. 11 |
| P-2 | Do reported quantities carry uncertainties, propagated into derived values? | C-UNCERTAINTY | Figs. 5–11, Table 1 |
| P-3 | Are calibrations (thickness, sample volume, field) described? | C-UNCERTAINTY | Sec. 2 |
| P-4 | Is there a control (capped stack, single layer) in which the oxide effect should be absent? | C-CONTROLS | whole paper |
| P-5 | Are ordinary alternatives to the headline interpretations tested? | C-CONTROLS | Secs. 3.2.2–3.2.3 |
| P-6 | Are processing steps (background, derivative, peak fits) described? | C-PROCESSING | Figs. 5, 6, 9 |
| P-7 | Does each headline claim rest on more than one line of evidence, and do conclusions match results? | C-EVIDENCE | abstract, Sec. 4 |
| P-8 | Do values agree between text, table and figures, and can derived numbers be recomputed? | C-CONSISTENCY | Table 1, Figs. 4, 5, 7, 8 |
| P-9 | Are sample numbers and repeats stated, and are effects large against scatter? | C-STATISTICS | loop shifts, δ(T) |
| P-10 | Is the XPS oxide fraction obtained from a stated peak model consistent with the fit shown, and does the overlayer model's input match? | ad hoc (XPS; Strohmeier [C-009]) | Sec. 3.1.3 |
| P-11 | Is the magnetic dead-layer analysis normalised consistently (volume, number of dead interfaces) and checked point by point? | ad hoc (dead layer; unverified judgement, arithmetic only) | Sec. 3.2.1 |
| P-12 | Is exchange bias established with field cooling of both signs or at least known remanent/trapped field? | ad hoc (exchange bias; Bufaiçal & Bittar [C-007]) | Sec. 3.2.3 |
| P-13 | Does the loop-shift and thickness analysis obey the 1/tFM scaling it invokes? | ad hoc (exchange bias; Radu & Zabel [C-002]) | p. 9 |

No core card was dropped.

## Part B: Reference triage

Record checks by scripts/verify_citations.py are in `citations.json` for sources this review cites. The paper gives DOIs for [17], [56] and [72] only.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [20] Roy et al., Co/Si multilayers | basis for Co–Si intermixing and Co reflections | pp. 1, 2 | found (doi:10.1007/s10854-023-10192-5) | high (contradicts the "sharp" assumption) |
| [46] Strohmeier | overlayer thickness method | p. 4 | found (doi:10.1002/sia.740150109); it treats oxide on aluminium | high (key number) |
| [59] Nogués & Schuller | 1/t scaling, coercivity enhancement | pp. 8, 9 | matches (doi:10.1016/S0304-8853(98)00266-2) | high |
| [60] Meiklejohn & Bean 1957 | exchange bias in Co/CoO | pp. 8, 9 | matches | medium |
| [70] Wang et al., ZFC exchange bias | remanence sets bias direction | p. 9 | matches (doi:10.1103/PhysRevLett.106.077203) | medium |
| [71] Bufaiçal & Bittar | same | p. 9 | matches (doi:10.1016/j.jmmm.2024.172109) | medium |
| [75] Ambrose & Chien | reduced Néel temperature of thin CoO | p. 9 | matches (doi:10.1103/PhysRevLett.76.1743) | medium |
| [77] Skumryev et al. | Co clusters biased by CoO | p. 10 | matches (doi:10.1038/nature01687) | low |
| [33] Parkin | Ir coupling range | pp. 1, 4 | matches (doi:10.1103/PhysRevLett.67.3598) | medium |
| [55] Jafri et al. | non-monotonic HC in Hf/Co/Hf | p. 7 | matches (doi:10.1016/j.matpr.2022.01.109) | low |
| Others [1]–[19], [21]–[32], [34]–[45], [47]–[54], [56]–[58], [61]–[69], [72]–[74], [76] | background or routine support | — | not checked (no identifier or background) | low |

Incomplete or placeholder citations: the ICDD cards [36], [37] carry an empty year "()". Uncited relevant work: Banu et al. (arXiv:1703.04270) [C-001], which reports nonmagnetic Co at Co/Si interfaces in natively oxidised films, bears directly on the dead-layer allocation.
