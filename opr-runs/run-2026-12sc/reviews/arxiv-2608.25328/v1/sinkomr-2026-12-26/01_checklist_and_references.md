# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: cryogenic pump on/off gain of a three-wave-mixing KTWPA in a vector magnet; unpumped S21 and delay against field; DC critical current; GL simulation. Ad hoc items are written for the first two.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data and analysis code available or described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do gains, Ic and fitted fields carry uncertainties and a stated origin? | C-UNCERTAINTY | Figs. 2–5, Table I |
| P-3 | Is the conversion of delay to L_k calibrated and documented? | C-UNCERTAINTY | Fig. 3 |
| P-4 | Is there a zero-field, flux-free reference and a bypass (no-device) reference? | C-CONTROLS | Figs. 4, 5 |
| P-5 | Are ordinary alternatives (misalignment, trapped flux, heating, loss-driven pump shift) tested by measurement? | C-CONTROLS | p. 4–5 |
| P-6 | Are averaging, exclusion and fitting steps described and robust? | C-PROCESSING | Figs. 2, 4, 5 |
| P-7 | Do abstract and conclusions match a specific result, no more strongly? | C-EVIDENCE | abstract, p. 5 |
| P-8 | Are values and units the same everywhere? | C-CONSISTENCY | abstract, text, figures |
| P-9 | Can derived numbers be recomputed from stated inputs? | C-CONSISTENCY | Figs. 2, 3, 5 |
| P-10 | How many devices and independent field cycles support each result? | C-STATISTICS | whole paper |
| P-11 | Is true (net) gain, or insertion loss at each field, reported along with on/off gain? Benchmark: Howe et al. [21] (C-002) | ad hoc | Fig. 4 |
| P-12 | Is added noise or SNR improvement measured where amplifier usefulness is claimed? Benchmark: Janssen et al. [19] (C-001) | ad hoc | abstract, p. 5 |
| P-13 | Is field history (sweep direction, hysteresis, degaussing) controlled and reported? Benchmark: Janssen et al. [19] (C-001) | ad hoc | pp. 4, 10 |
| P-14 | Is sample alignment to the field quantified? Benchmark: Janssen et al. [19] (C-001) | ad hoc | p. 2 |

No core card was dropped.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on the 35 numbered references that have a DOI or arXiv identifier.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [19] Janssen et al. 2026 | comparison benchmark | pp. 2, 4 | matches | none found | high |
| [21] Howe et al. 2026 | basis of device design | pp. 2, 4, 5 | matches | correction on the record (dated 2026-06-01); its content was not read | high |
| [20] Malnou et al. 2021 | device background | p. 2 | matches | none found | medium |
| [26] Müller et al. 2022 | source of NbTiN H_C2 | p. 2 | matches | none found | medium |
| [22]–[25] | NbTiN λ_L, ξ | p. 2 | [25] flagged "mismatch" by the script on first author ("Lei Yu" vs "L. Yu"): same person-name form, not an error | none found | medium |
| [27]–[30] | Nb λ, H_C1 | p. 2 | match | none found | low |
| [31]–[36] | vortex dynamics | p. 3–4 | match; [36] title is truncated as printed ("High-frequency vortex dynamics in,") | none found | medium |
| [39] | vortex inductance value | p. 4 | matches | none found | low |
| [40] Faramarzi et al. 2024 | feature sizes of the comparison device | p. 4 | matches | none found | medium |

Background, low priority, records match where checked: [1]–[7], [10], [12]–[18], [38]; [8], [9], [11], [37], [41] not checked (no identifier given).

Placeholder or incomplete citations: the title of [36] is truncated. [37] has no venue or identifier.

Relevant uncited work: none identified with a source opened in this review.
