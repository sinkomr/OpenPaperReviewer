# Checklist and reference triage

## Part A: Checklist

Techniques: powder XRD, EDX, VSM magnetometry, lift-off leads with pressed flake, dV/dI transport and Ic(B) interferometry. Ad hoc items written for magnetometry and Josephson transport/interferometry.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY 1–2 | whole paper |
| P-2 | Are samples, values and units the same everywhere? | C-CONSISTENCY 1 | Figs. 3–5 |
| P-3 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | p.5 areas |
| P-4 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 1, 6 |
| P-5 | Do separate measurements show separate data? | C-CONSISTENCY 4 | Figs. 3–5 |
| P-6 | Is there a control in which the effect should be absent? | C-CONTROLS 1 | junctions |
| P-7 | Is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | mechanism |
| P-8 | Is evidence in proportion to the claim, with independent lines? | C-EVIDENCE 1–2 | domain-wall claim |
| P-9 | Do conclusions match results? | C-EVIDENCE 3 | abstract, V |
| P-10 | Is any value beyond an established limit, unremarked? | C-EVIDENCE 4 | IcRn, peaks |
| P-11 | Is every processing step described, with raw data and robustness? | C-PROCESSING 1–3 | Figs. 5, 6 |
| P-12 | Is the number of devices and repeats stated? | C-STATISTICS 1, 3 | all |
| P-13 | Are uncertainties stated and carried through? | C-UNCERTAINTY 1–2 | ΔB, areas |
| P-14 | Is IcRn compared with Δ and the Thouless energy for the junction length? | ad hoc; benchmark Dubos et al. (C-016) | Fig. 3 |
| P-15 | Is the Ic(B) period compared with that expected from junction width, length and flux focusing? | ad hoc; benchmark Cuevas and Bergeret (C-013) | Figs. 5, 6 |
| P-16 | Is edge or channel current reconstructed or otherwise localised from Ic(B)? | ad hoc; benchmark Hart et al. (C-017) | mechanism |
| P-17 | Is inverted hysteresis separated from magnetometer field offset? | ad hoc; unverified judgement | Fig. 2b |

Dropped: C-CONTROLS 2 (blinding), C-STATISTICS 2 (significance thresholds), C-UNCERTAINTY 3 as a separate item (instrument calibration is not decisive here).

## Part B: Reference triage

Record checks were made with scripts/verify_citations.py or a registry lookup for the references opened in this review; see citations.json.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 38, 39 | sole support for domain-wall chiral states carrying supercurrent | p.1–2, Fig. 7 | matches | none found | high |
| 40–43 | theoretical basis of chiral states at walls | p.2, p.6 | matches | none found | high |
| 49 | support for reading inverted hysteresis as domain walls | p.2–3, p.6 | matches | none found | high |
| 70 | source of ≈10 nm domain size | p.5–6 | matches | none found | high |
| 35, 36 | theoretical basis: Weyl semimetal | p.1, p.5 | matches | none found | high |
| 37 | surface states and spin textures "demonstrated" | p.1 | matches | none found | medium |
| 67 | asymmetry expected for a Nb short | p.5 | matches | none found | medium |
| 28, 29 | comparison AFM junctions | p.1, p.6 | 28 matches; 29 not opened | none found for 28 | medium |
| 47 | disorder breaks compensation | p.2 | matches (metadata) | none found | medium |
| 24, 25 | edge-state interferometry comparison | p.1, p.5 | 24 matches | none found | medium |
| 63, 69 | Fraunhofer pattern; no bulk current over 2 µm | p.5 | matches | none found | medium |

Background, low priority, record not checked: 1–16, 17–23, 25–27, 30–34, 44–46, 48, 50–62, 64–66, 68, 71–73.

- **Incomplete or placeholder citations:** none seen. Refs 24, 26 and others carry mixed formats only.
- **Relevant work not cited:** none named.
