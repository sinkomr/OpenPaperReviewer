# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards: all seven apply. C-CONTROLS item 2 (randomisation and blinding) is dropped as not meaningful for three device types.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline numbers carry uncertainties, carried into derived values? | C-UNCERTAINTY | Tables 1, S1 |
| P-3 | Are the solar simulator, EQE and reflectance calibrations described? | C-UNCERTAINTY | Sec. 2 |
| P-4 | Does each effect have a comparison where it should be absent? | C-CONTROLS | Secs. 3 |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | doping, stability, TPV |
| P-6 | Are fitting and extraction steps described and robust? | C-PROCESSING | Fig. 2b,c, Fig. 3 |
| P-7 | Does the evidence match the size of each claim, with independent lines? | C-EVIDENCE | abstract, conclusions |
| P-8 | Do text, figures, tables and captions agree, and do derived numbers recompute? | C-CONSISTENCY | all |
| P-9 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 1-5 |
| P-10 | How many devices, and is scatter consistent? | C-STATISTICS | all device results |
| P-11 | Does Jsc from J-V agree with the EQE integrated over AM1.5G? | ad hoc (J-V/EQE; benchmark C-015, unverified; the relation Jsc = q∫EQE·Φ dλ itself is elementary) | Figs. 2a, 4a |
| P-12 | Is the illuminated area defined by a mask on a small cell? | ad hoc (J-V; benchmark C-015, unverified) | Sec. 2 |
| P-13 | Do the Cheung plot and the ln J plot give consistent n and Rs? | ad hoc (diode analysis; C-008) | Fig. 2b,c |
| P-14 | Are strain and doping separated using G and 2D together? | ad hoc (Raman; C-005) | Fig. 1f |
| P-15 | Are TPV decays distinguished from capacitive or shunt discharge? | ad hoc (transients; C-007) | Fig. 3 |

Techniques with ad hoc items: J-V photovoltaic measurement, diode parameter extraction, Raman doping analysis, transient photovoltage. SEM, impedance and reflectance have none.

## Part B: Reference triage

| Ref | Role | Cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [9] | ideality near unity; Gr/n-Si stability and PCE range | p.2, 9, 15 | matches | none found | high |
| [31] | PP/n-Si degradation rate and mechanism | p.2, 15 | matches | none found | high |
| [32] | PP/n-Si degradation rate (with [31]) | p.2 | matches | none found | high |
| [12] | shunt resistance of order MΩ | p.11 | matches | none found | medium |
| [39] | p-type doping from 2D blueshift (with [34]) | p.8 | matches | none found | medium |
| [34] | Raman interpretation | p.8 | matches | none found | low |
| [22] | ~100 nm antireflection thickness | p.7, 13 | matches | none found | medium |
| [42] | antireflection; prior graphene/organic/Si work | p.13 | matches | none found | medium |
| [19]-[27] | PP/n-Si efficiencies up to ~17 % | p.2 | matches | none found | medium |
| [41] | low shunt resistance indicates leakage | p.11 | matches | none found | low |

All other references ([1]-[8], [10], [11], [13]-[18], [20], [21], [23]-[30], [33], [35]-[38], [40]) are background, low priority. The record lookup matched 39 of the 42 identifiers; [5] and [9] and [30] returned HTTP 429 in one pass, and [9] and [30] were matched in another pass or through OpenAlex. [5] is not checked. No retraction was reported for any record opened.

- Placeholder or incomplete citations: none. [21] lacks page or article number in the list.
- Relevant work not cited: Schriver et al., ACS Nano 7, 5763 (2013) [C-004], which found graphene a poor long-term oxidation barrier; a reader would expect it beside an impermeability claim.
