# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: millikelvin magnetotransport (Hall bar, Corbino), conductivity flow analysis near a topological transition, activation fits, gate sweeps, and a puddle (self-consistent) transport model. Ad hoc items were written for quantization, criticality, activation and the model.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the figures available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat (derivative, fits)? | C-AVAILABILITY, C-PROCESSING | Figs. 3b, 4b |
| P-3 | Do headline values carry uncertainties, propagated into derived ones? | C-UNCERTAINTY | σxx, Ea, ΔV |
| P-4 | Are calibrations (angle, resistance, contacts) described? | C-UNCERTAINTY | Figs. 1–4 |
| P-5 | Is there a control in which the effect should be absent (other thickness, doping, geometry)? | C-CONTROLS | Figs. 1, 2 |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | mechanism |
| P-7 | Is evidence in proportion to tier-3 claims, with independent lines? | C-EVIDENCE | abstract, conclusion |
| P-8 | Do conclusions match results? | C-EVIDENCE | abstract, conclusion |
| P-9 | Do any values exceed established limits? | C-EVIDENCE | σxx, Ea |
| P-10 | Same samples and values everywhere? | C-CONSISTENCY | composition, widths, energies |
| P-11 | Do derived numbers recompute? | C-CONSISTENCY | Eqs. 2, 4, 6, ΔV |
| P-12 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1, 3, 4 |
| P-13 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 1–4 |
| P-14 | Is the number of devices and wafers stated? | C-STATISTICS | methods |
| P-15 | Is a quantized value shown as a plateau, flat over a range of control parameters and stable on cooling? | ad hoc; benchmark: scaling study of the angle-driven transition [C-001] | Figs. 1, 3a, 4a |
| P-16 | Is a critical point identified by a temperature-independent crossing or scaling collapse? | ad hoc; benchmark: [C-001], [C-009] | Figs. 2, 3 |
| P-17 | Is Ea extracted where kBT ≪ Ea, over a wide range? | ad hoc; unverified judgement (general practice for activation fits) | Fig. 3b |
| P-18 | Is the transport model used inside its stated validity, with an independent prediction? | ad hoc; benchmark: self-consistent theory [C-004] | Eqs. 4–6 |

No core card was dropped; protection against expectation (randomization, blinding) does not apply to swept transport measurements.

## Part B: Reference triage

Record checks were run on all 36 references by DOI (DOIs supplied by the reviewer, since the paper prints none). 35 match; [22] differs only in the spelling of the first author's name (König), which is the same work. No correction or retraction was reported by the lookup.

| Ref. | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [7] Chang 2016 | support for ρxx = h/e2 at critical points | intro, p. 8 | matches | medium |
| [11] Kawamura 2018 | rotation-driven transition; support for gap breakdown | intro, p. 4 | matches | high |
| [13] Deng 2023 | quantized resistance at criticality | intro | matches | medium |
| [15] Grauer 2017 | thick-film flow, comparison | pp. 3, 6 | matches | high |
| [16] Pan 2020 | activation gap comparison | p. 6 | matches | medium |
| [18] Kandala 2015 | gap closing under in-plane field | pp. 4, 7 | matches | medium |
| [21] Giuliani 2008 | Corbino formula | p. 5 | matches | low |
| [24] Checkelsky 2014 | two-arc flow | p. 5 | matches | low |
| [25] Fijalkowski 2021 | thick-film flow, comparison | p. 6 | matches | high |
| [26] Qiu 2022 | activation gap comparison | p. 6 | matches | medium |
| [29] Martin 2008 | puddles in graphene | p. 7 | matches | low |
| [30] Lee 2015 | Δex, vF | p. 9 | matches | high |
| [32] Adam 2007 | theoretical basis (SCA) | p. 8 | matches | high |
| [33] Kim 2012 | value of C | p. 8 | matches | high |
| [34] Guo 2023 | comparison, Cd3As2 | p. 9 | matches | medium |

Background, low priority, records match: [1]–[6], [8]–[10], [12], [14], [17], [19], [20], [22], [23], [27], [28], [31], [35], [36].

Incomplete or placeholder citations: none found.

Relevant work not cited, which a reader would expect:

- Bardarson et al., PRL 99, 106801 (2007) [C-016] and Nomura, Koshino and Ryu, PRL 99, 146806 (2007) [C-017]: a gapless disordered Dirac surface has no fixed conductivity and does not localize.
- Nomura and Nagaosa, PRL 106, 166802 (2011) [C-018]: conductivity of magnetically disordered surfaces, each carrying e2/2h of Hall conductance.
