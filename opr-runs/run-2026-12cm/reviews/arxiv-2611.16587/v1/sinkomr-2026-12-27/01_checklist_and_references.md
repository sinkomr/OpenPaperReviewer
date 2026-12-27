# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (none dropped entirely; blinding/randomization under C-CONTROLS 2 is kept only as analysis choice).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | p. 14 |
| P-2 | Do radii, fractions and uncertainties carry error bars and calibration? | C-UNCERTAINTY | pp. 3-5 |
| P-3 | Is there a control where the second population should be absent (K = 2 on single-size or 0 mM data)? | C-CONTROLS | Figs. 1-3 |
| P-4 | Are ordinary alternatives (S(q), concentration, background) tested by measurement? | C-CONTROLS | Fig. 2 |
| P-5 | Are processing steps (background, smearing, fit range) described and robust? | C-PROCESSING | Methods |
| P-6 | Is each conclusion matched to a result, with independent lines of evidence? | C-EVIDENCE | Abstract, Discussion |
| P-7 | Do values agree between text, figures and equations, and recompute? | C-CONSISTENCY | Figs. 2-4 |
| P-8 | Sample replication and residual scatter compatible with stated errors? | C-STATISTICS | Figs. 1-3 |
| P-9 | Does the model reproduce the data within errors (residuals, reduced chi-square) before credible intervals and evidences are read? | ad hoc (SAS fitting); benchmark: judgement, standard goodness-of-fit logic (unverified judgement) | Figs. 1a, 2b, 3 |
| P-10 | Is interparticle structure factor assessed for charged particles at low salt? | ad hoc (SAS); benchmark Gapinski et al., arXiv:0811.1238 | p. 3 |
| P-11 | Is model selection validated on synthetic or known data with comparable noise and radius ratio? | ad hoc (Bayesian SAS); benchmark Hayashi et al., arXiv:2401.10466, Sec. 5.1 | Figs. 2b, 3 |
| P-12 | Are P(R) weights converted correctly between number, volume and intensity? | ad hoc (SAS); benchmark: the paper's Eqs. (1), (9)-(10) | Fig. 3d |

Techniques with ad hoc items: SANS/SAXS form-factor fitting and Bayesian model selection. DLS covered by P-6 and P-7.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 10 | basis of method; source of "local minima" statement | pp. 2-4, 11 | matches | none found | high |
| 11 | basis of model selection | pp. 2-4, 11 | matches | none found | high |
| 13 | support for salt-induced aggregation | p. 3 | matches | none found | high |
| 15, 16 | support for neglecting S(q) at 1 vol% | p. 3 | matches | none found | high |
| 12 | earlier bimodal SANS data | p. 2 | matches | none found | medium |
| 9, 23 | basis of simulation | p. 7 | not checked (books without identifier) | - | low |
| 17, 18 | exchange Monte Carlo | p. 3, 11 | matches | none found | medium |

Background, low priority, records match: 1-8, 19-22, 24, 26, 27 (ref. 5 carries an erratum, doi:10.1038/nmat3042; nothing leans on it). Ref. 6 matches doi:10.1038/s43586-021-00064-9. Ref. 25 (SasView software) not checked.

Placeholder citations: ref. 14 "It'll be provided via GitHub."

Relevant work not cited: van der Linden et al., arXiv:1508.07020 (Ludox gelation times against NaCl concentration), which bears directly on whether 100 mM NaCl aggregates Ludox; Gapinski et al., arXiv:0811.1238 (salt dependence of S(q) and collective diffusion in charged silica).
