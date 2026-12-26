# Checklist and reference triage

## Part A: checklist

Techniques that carry the headline: (i) QPR RF–DC calorimetry, (ii) decay-time calibration of Qk, (iii) surface-resistance temperature fits for the energy gap, (iv) electromagnetic simulation of the resonator. Ad hoc items were written for all four.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available for reanalysis? | C-AVAILABILITY | p. 17 |
| P-2 | Does each reported quantity carry an uncertainty with stated components? | C-UNCERTAINTY 1 | Table III, FIG 11–14, Table V |
| P-3 | Are calibration, simulation constants and model assumptions propagated? | C-UNCERTAINTY 2 | Sec. IV |
| P-4 | Is each instrument calibration described? | C-UNCERTAINTY 3 | pp. 4–5, 10 |
| P-5 | Is the system compared against a sample of known Rs or a second method on the same sample? | C-CONTROLS 1, 3; C-EVIDENCE 2 | Sec. III |
| P-6 | Are fit ranges, fixed parameters and exclusions stated, and robust? | C-PROCESSING 1, 3; C-STATISTICS 3 | Sec. III C |
| P-7 | Do abstract and conclusions go no further than results? | C-EVIDENCE 3 | pp. 1, 16 |
| P-8 | Do values agree between text, figures and tables; can derived numbers be recomputed? | C-CONSISTENCY 1–3 | all |
| P-9 | Do separately presented datasets agree or differ as they should? | C-CONSISTENCY 4; C-STATISTICS 4 | FIG 11–15 |
| P-10 | Is repeatability measured (number of cooldowns, repeated points)? | C-STATISTICS 1 | Eq. 8 |
| P-11 | Is the QPR resolution tied to measured heater/temperature noise, including bath-temperature stability? | ad hoc; Keckert et al., IPAC2018, doi:10.18429/JACoW-IPAC2018-WEPML049 | Sec. V |
| P-12 | Are parasitic heating and frequency-dependent bias of the QPR addressed? | ad hoc; Keckert et al., AIP Adv. 11, 125326 (2021) | Secs. III–IV |
| P-13 | Is the decay-time uncertainty from circulator reflections handled as in the literature? | ad hoc; Holzbauer et al., NIM A 830, 22 (2016) | Eq. 15 |
| P-14 | Is the residual resistance reported and its covariance with the gap carried through? | ad hoc; unverified judgement | Sec. III C |
| P-15 | Are simulated mode frequencies and separation checked against a measured spectrum? | ad hoc; unverified judgement | Sec. II |

No core card was dropped. Randomisation and blinding (C-CONTROLS 2) does not apply to an instrument commissioning and was not carried into the list.

## Part B: references

Record checks were made with `verify_citations.py` or a Crossref title search. The paper prints no DOI for most entries, so identifiers were looked up.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [18]–[20] QPR design and method | basis of method; [20] overview | p. 2 | matches | medium |
| [21] Keckert, parasitic losses | background (QPR operation) | p. 2 | matches | medium (bears on uncertainty) |
| [24] Bira, SRF2023 geometry | basis of design | p. 2 | record confirmed by opening the paper | high |
| [25] Vega-Cid, unpublished talk | sole cited support for CERN-II separation < 1 MHz | p. 2 | not checked (unpublished) | medium |
| [31] Padamsee book | Eq. 6, Nb gap range | pp. 8–9 | not checked (no identifier) | medium |
| [32] Ge, LINAC2024 | single-cell comparison data | p. 8 | record confirmed by opening the paper | high |
| [33] Zarea | Nb gap theory values | p. 9 | matches | high |
| [34] Moore | Nb3Sn gap ratio | p. 9 | matches (title has markup; compared by hand) | high |
| [36] Powers, unpublished talk | 7 % RF power uncertainty; Bpk uncertainty | pp. 10–12 | not checked (unpublished) | high, could not be opened |
| [37] Holzbauer | τ uncertainty formula | p. 11 | matches | medium |
| [30] Aune | Eacc equivalence | p. 7 | matches | low |
| [28], [29] thermal conductivity | Cu and Nb values | p. 7 | not checked (no identifier) | medium |
| [35], [38] instrument manuals | instrument specifications | pp. 10, 13 | not checked | medium |

Background, low priority: [1]–[17], [19], [22], [23], [26], [27]. Records looked up for [1], [2], [4], [6], [8], [10], [12], [17], [22] match (for [1] the record lists "the FCC Collaboration" as first author; same work). The others were not checked.

Incomplete or missing citations: the vapour-diffused cavity TE1NS001 and the cavity ML-02 have no source that reports their data ([32] does not mention ML-02).

Uncited relevant work: Keckert et al., IPAC2018 (doi:10.18429/JACoW-IPAC2018-WEPML049), which states what limits the resolution of the HZB QPR (bath-temperature fluctuations).
