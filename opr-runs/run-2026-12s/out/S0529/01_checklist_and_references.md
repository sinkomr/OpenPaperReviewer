# Checklist and reference triage

Techniques: microwave transmission spectroscopy of array resonators; CPR extraction from field interference. Ad hoc items are written for both.

## Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Number of devices and cooldowns behind each result | C-STATISTICS | Secs. III-VI |
| P-2 | Every processing step described (background, power difference, warming cycle) | C-PROCESSING | Figs. 2, C.1 |
| P-3 | Same samples and values everywhere | C-CONSISTENCY | all |
| P-4 | Controls that separate the claimed effect from alternatives | C-CONTROLS | loss, vortex, material claims |
| P-5 | Conclusions no stronger than results | C-EVIDENCE | abstract, Sec. VI |
| P-6 | Circuit parameters (C0, CC, CJ, ω0) reported | ad hoc; unverified judgement | App. A, Eq. 1 |
| P-7 | Series (kinetic, geometric) inductance budget | ad hoc; benchmark C-001 (series terms in its inductance model) unverified as a rule | Sec. III |
| P-8 | Uncertainty stated and carried into derived values | C-UNCERTAINTY | LJ, τ, N |
| P-9 | Interference model assumptions (uniform current, linear phase, odd CPR) | ad hoc; C-001 | Sec. IV, App. B |
| P-10 | Field period compared with junction geometry | ad hoc; C-001 | App. B |
| P-11 | CPR fit shown with residuals and tested against alternatives | ad hoc; C-001 | Fig. 3 |
| P-12 | Test of transparency distribution before microscopic statements | ad hoc; unverified judgement | Sec. V |
| P-13 | Plotted and quoted values recompute | C-CONSISTENCY | Fig. 3 |
| P-14 | Data and code availability; outlook claims marked as such | C-AVAILABILITY | all |

No core card was dropped whole; blinding and randomisation items do not apply.

## Reference triage

| Ref | Role | Record | Priority |
|---|---|---|---|
| [57] Baumgartner 2021 | basis of CPR method; comparison | matches; no notice reported | high |
| [90] Oh 2026 | listed for the architecture; prior Al/InAs array work | matches | high |
| [56] Scherübl 2025 | source of gap value; related CPR method | matches | medium |
| [99] Reinhardt 2024 | source of gap value | matches | medium |
| [94] Deng 2013 | resonance fit formula | matches | medium |
| [86] Weißl 2015 | dispersion relation | matches | medium |
| [79] Watanabe 1994 | C0 calculation | matches | medium |
| [58] Baumgartner 2022 | effective length | matches | medium |
| [78] Fuchs 2022 | vortex loss; off-chip resonators | matches | medium |
| [96], [97] | CPR formula | match | low |
| [101] thesis, [102] in preparation | penetration depth, coherence length | not checked; [102] not available | medium |

Records were looked up with scripts/verify_citations.py on 2026-12-22. All other references are background, low priority; those without an identifier were not checked. No notice was reported for the records looked up.

Incomplete citations: [102] is "manuscript in preparation"; [40] and [93]/[84] entries were not checked.

Relevant work not cited: none named beyond the superinductance criterion of Masluk et al. (2012), brought in as C-004.
