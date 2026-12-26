# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: flux-biased SNAIL 3WM amplification and phase matching; field-profile extraction from transmission phase; harmonic-balance modelling; photon-number noise calibration. Ad hoc items were written for all four.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis or model code available or reproducibly described? | C-AVAILABILITY | whole paper |
| P-2 | Do reported quantities carry uncertainties and are they propagated? | C-UNCERTAINTY | Δ0, Φt, noise, gain |
| P-3 | Are calibrations (flux axis, pump power, noise) described? | C-UNCERTAINTY | Figs. 2–4, 8 |
| P-4 | Is there a control where the effect should be absent? | C-CONTROLS | inhomogeneity mechanism |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Sect. III |
| P-6 | Is every processing step (normalization, averaging, fit) described and robust? | C-PROCESSING | Figs. 2–4, 8 |
| P-7 | Are unprocessed or underlying data shown for key results? | C-PROCESSING | broadband data, Fig. 4 |
| P-8 | Do conclusions match results; do independent lines support them? | C-EVIDENCE | abstract, Sect. VI |
| P-9 | Do values exceed known limits without comment? | C-EVIDENCE | noise, pump current |
| P-10 | Do values agree between text, figures, appendices? | C-CONSISTENCY | Φt, parameters, ℓc |
| P-11 | Can quoted numbers be recomputed? | C-CONSISTENCY | 22 %, ℓc, noise means |
| P-12 | Is the number of independent devices stated and do claims of generality respect it? | C-STATISTICS | reproducibility |
| P-13 | Does the scatter fit the measurement? | C-STATISTICS | Fig. 8 |
| P-14 | For quasi-phase matching, are sign-domain lengths close to the coherence length π/Δk and periodic? (benchmark: Zorin, arXiv:2101.11697) | ad hoc | Sect. V, Fig. 5 |
| P-15 | Is phase matching shown against a uniform-medium reference with the same parameters? (benchmark: Ranadive et al., arXiv:2101.05815, which compares dispersion, Kerr and total mismatch) | ad hoc | Sect. V |
| P-16 | Is the fitted field profile unique, and independently checked (coil or film simulation, second frequency)? (unverified judgement) | ad hoc | Sect. IV |
| P-17 | Is the perturbative expansion used by the model valid at the modelled pump amplitude? (unverified judgement; elementary Taylor-series validity) | ad hoc | App. B, C |
| P-18 | Are losses in the noise calibration separately determined and their uncertainties carried? (benchmark: Gandorfer et al., arXiv:2308.02389) | ad hoc | App. A |

No core card was dropped. Items on randomization and blinding do not apply.

## Part B: Reference triage

Record check: all 45 references were looked up with `verify_citations.py` in this run; all 45 match (one, [34], with the title absent from the matched text only). No notice was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [41] Zorin 2021 | theoretical basis of the QPM mechanism and ℓc | Sect. V, VI | matches | high |
| [18] Ranadive 2022 | basis of Eq. 1, 3; Kerr sign reversal | Sect. II–IV | matches | high |
| [38] Kapur 2026 | support for flux focusing | Sect. IV | matches | high |
| [39] Shulga 2025 | support for flux focusing | Sect. IV | matches | high |
| [17] Fadavi Roudsari 2023 | SHG as loss channel; 3WM SNAIL comparison | Sect. III | matches | medium (read) |
| [37] Renberg Nilsson 2023 | SHG as loss channel | Sect. III | matches | medium (read) |
| [40] Armstrong 1962 | origin of QPM | Sect. V | matches | medium |
| [10], [28] | SNAIL element, sweet spots | Sect. I, II | matches | medium |
| [42] Gandorfer 2025 | PNCF method | App. A | matches | medium (read) |
| [44] Caves 1982 | SQL definition | App. A | matches | medium |
| [21] Zorin 2016 | 3WM advantages | Sect. I | matches | medium |

Background, low priority (all match): [1]–[9], [11]–[16], [19], [20], [22]–[27], [29]–[36], [43], [45].

- Incomplete or placeholder citations: none seen.
- Uncited relevant work: none named; no specific missing source was opened.
