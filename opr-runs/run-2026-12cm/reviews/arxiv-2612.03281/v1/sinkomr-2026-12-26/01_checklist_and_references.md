# Checklist and reference triage

## Part A: Checklist

Techniques: specific heat and entropy; time-of-flight INS; CEF–exchange RPA modelling. Ad hoc items are written for all three. All seven core cards apply.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, code and supplementary material available? | C-AVAILABILITY | whole paper |
| P-2 | Do fitted and read values carry uncertainties and calibration? | C-UNCERTAINTY | Figs. 1–3, text |
| P-3 | Is there a comparison where the effect should be absent (PM phase, fixed-CEF model)? | C-CONTROLS | Fig. 2, p.5 |
| P-4 | Are processing steps (integration, background, assembly of Ei) described? | C-PROCESSING | Figs. 2, 3 |
| P-5 | Is each claim backed in proportion, including by shown analysis? | C-EVIDENCE | abstract, p.5 |
| P-6 | Do equations, text, captions and figures agree? | C-CONSISTENCY | whole paper |
| P-7 | Are counting errors and fit uncertainties enough to support widths and shifts? | C-STATISTICS | Fig. 2 |
| P-8 | Can the CEF parameters be determined uniquely from the observables used? Benchmark: Lygouras et al. [C-001] state that three perceptible CEF levels alone cannot fix nine parameters. | ad hoc | Eq. (1), p.4 |
| P-9 | Is the magnetic specific heat/entropy checked against the INS level scheme with correct degeneracies? Benchmark: joint INS and heat-capacity CEF analysis of Yang et al. [C-002]. | ad hoc | Fig. 1 |
| P-10 | Is CEF renormalization separated from molecular-field shifts? Benchmark: the fit of paramagnetic and commensurate data with one Hamiltonian in [C-001]. | ad hoc | p.5 |
| P-11 | Is earlier INS work on the same compound stated and compared? Benchmark: [C-001], [C-002]. | ad hoc | introduction |
| P-12 | Is the model compared with data along more than one momentum direction? Benchmark: [C-001] shows (hh0), (00l) and (hhl) maps. | ad hoc | Fig. 3 |

## Part B: Reference triage

Record check: the 48 references with a DOI or arXiv identifier (from the Crossref deposit of the published version) were looked up with `verify_citations.py`. Records agree. Eight year "mismatches" (8, 13, 18, 21, 30, 33, 39, 44) come from the two-column extraction splitting the year from the entry; the printed years agree with the records. Ref. 40 is the supplement; refs. 24/25 and others have no notices returned.

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| 49 Lygouras et al. | support for sign-changing exchange; closest prior work | p.5 | high |
| 47 Yang et al. | sole support for temperature dependence above T2 | p.4, p.5 | high |
| 31 Gaudet et al. | magnetic structure, anisotropy, nesting, no structural transition | pp.2, 5 | high |
| 40 Supplement | model parameters, fixed-CEF comparison | pp.2–5 | high (not obtainable) |
| 39 Li et al. | itinerant reconstruction by magnetic order | pp.2, 5 | medium |
| 18, 20–25 | basis of the "mainly insulating magnets" gap statement | p.2 | medium |
| 28, 30 | magnons in ground CEF manifold | p.1 | low |
| 11–16 | tritelluride CDW background | p.1 | low |
| 26 Jensen & Mackintosh; 48 | RPA method | pp.4, 5 | low |

Background, low priority, record matches: 1–10, 17, 19, 27, 29, 32–38, 41–46, 48.

Incomplete citations: ref. 40 has a "[URL]" placeholder for the Supplemental Material.

Relevant work not cited: none that is absent from the list; ref. 49 is cited, but not for its overlapping results.
