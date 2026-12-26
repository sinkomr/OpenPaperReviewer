# Phase 1: Checklist and reference triage

## Checklist
Techniques: (a) temperature- and power-dependent microwave resonator spectroscopy (ad hoc items), (b) phenomenological fitting of loss and frequency shift (ad hoc), (c) time-domain impact detection (ad hoc).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do Δf, Qi, fit parameters carry uncertainties, with calibration of Pin and n? | C-UNCERTAINTY | Figs. 2–5, 8 |
| P-3 | Is there a control device (e.g. plain Al) where the anomaly should be absent? | C-CONTROLS | Sec. II, III |
| P-4 | Are alternative mechanisms tested, not only argued? | C-CONTROLS | Sec. V |
| P-5 | Are processing steps and fit expressions reproducible? | C-PROCESSING | App. B–D, Ref. 62 |
| P-6 | Are headline claims matched to what was shown, for the devices named? | C-EVIDENCE | abstract, Sec. VI |
| P-7 | Do values agree between text, figures, tables and equations? | C-CONSISTENCY | whole paper |
| P-8 | Is the number of devices and events behind each result stated? | C-STATISTICS | Secs. II–IV |
| P-9 | Is TLS loss bounded by the measured low-power loss, consistently with the TLS frequency shift? Benchmark: McRae et al. 2020 [C-014]. | ad hoc | Sec. V B |
| P-10 | Are microwave-driven non-thermal quasiparticle distributions considered as an alternative to an effective temperature? Benchmark: de Visser et al. 2014 [C-013]. | ad hoc | Sec. V E |
| P-11 | Does a fitted model reproduce frequency shift and loss together, across devices of different f0? Benchmark: unverified judgement (Kramers-Kronig consistency of one admittance). | ad hoc | Sec. V C |
| P-12 | Is the S21-to-frequency conversion valid at the drive power used for impacts? Benchmark: unverified judgement. | ad hoc | App. D |
No core card dropped.

## Reference triage
| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [20] Maleeva 2018 | JJ-array model of grAl | Sec. V | matches | high |
| [22] Gupta 2025 | devices, α, Qi record | I, V A, App. A | matches | medium |
| [39] Gao 2008 | TLS theory | V B | matches | high |
| [46] Kristen thesis 2023 | prior T anomaly | I, II | not checked | medium |
| [47] Khorramshahi 2025 | prior power anomaly | I, II | matches (arXiv:2506.07761) | medium |
| [54] Levy-Bertrand 2019 | Tc against ρn | Fig. 2 | matches | medium |
| [55] Deshpande 2025 | Tc against ρn | Fig. 2 | matches | medium |
| [61] Antonenko 2026 | basis of JJ mechanism | V C | DOI guess not in registry; preprint arXiv:2507.23169 matched by title and authors | high |
| [62] "to be published" | finite-D expression fitted | V C | not found (placeholder) | high |
| [63] Yang 2020 | grain size 5–15 nm | V D | matches | high |
| [68] Savich 2017 | a = 5.5 | V E | matches | medium |
| [69] Lomakin 2023 | a ≈ 3.5 | V E | matches | medium |
| [70] Stepanov 2023 | a ≈ 3.5 | V E | matches | medium |
Background, low priority: [3], [32], [35], [37], [44], [49], [53], [60], [64] record matches (verify_citations.py); the other entries were not checked (no identifier given in the paper). No notices were found on checked records.

Placeholder citation: [62] "to be published". Relevant work not cited: de Visser et al., PRL 112, 047004 (2014), on non-equilibrium quasiparticle distributions under microwave drive in Al resonators [C-013].
