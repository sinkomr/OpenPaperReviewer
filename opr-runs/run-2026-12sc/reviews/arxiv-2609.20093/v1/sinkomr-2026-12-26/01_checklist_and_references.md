# Phase 1: Checklist and reference triage

## A. Checklist
All seven core cards apply.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, code and supplementary items available? | C-AVAILABILITY | whole paper |
| P-2 | Do measured and derived values carry uncertainties and calibration? | C-UNCERTAINTY | Figs. 1, 2; Table I |
| P-3 | Are there blanks, nulls or background controls (15 Oe C(T), FFT noise floor)? | C-CONTROLS | Figs. 1d, 2 |
| P-4 | Are processing steps (N correction, background subtraction, FFT windows) stated and harmless? | C-PROCESSING | Figs. 1, 2, 4 |
| P-5 | Is evidence in proportion to each claim? | C-EVIDENCE | all |
| P-6 | Do values agree between text, figures and tables? | C-CONSISTENCY | all |
| P-7 | Sample number and reproducibility across crystals? | C-STATISTICS | all |
| P-8 | Do the Meissner fraction, heat-capacity jump and Hc(T) agree thermodynamically (Rutgers relation)? | ad hoc (superconductivity); benchmark: textbook thermodynamics, unverified judgement | Fig. 1 |
| P-9 | Is type-I behaviour shown by intermediate-state M(H) and latent heat in field? | ad hoc (superconductivity); C-003, C-004 | Fig. 1b, d |
| P-10 | Do FFT windows resolve the quoted frequencies, and does the LK fit follow the data? | ad hoc (quantum oscillations); unverified judgement | Fig. 2 |
| P-11 | Is the oscillation phase converted to a Berry phase allowing for orbital moment, Zeeman, δ and spin degeneracy? | ad hoc (quantum oscillations); C-001 | Fig. 2c |
| P-12 | Are ARPES and calculation compared independently of fitted parameters and in the momentum region claimed? | ad hoc (ARPES); unverified judgement | Figs. 3, 4 |

Techniques given ad hoc items: low-temperature superconductivity thermodynamics, quantum oscillations, ARPES. DFT/topology is covered by the core cards.

## B. Reference triage
Record check with `verify_citations.py` on the references whose DOI was supplied by the reviewer (the paper prints almost none).

| Ref | Role | Cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 19 Zhao, YbSb2 | comparison; support for type-I signatures | pp. 1-3 | matches | none | medium |
| 23 Sun, YbBi2 | prior QO, RRR, γ, topology | pp. 1-5 | matches | none | high |
| 22/26 Ohara, YbBi2 | prior QO (listed twice) | pp. 1-2 | not checked (identifier tried was not found) | - | medium |
| 27 Prozorov | M(H) type-I behaviour | p. 2 | matches | none | medium |
| 30 Salis, PdTe2 | heat-capacity type-I hallmark | p. 3 | matches | none | medium |
| 32 McMillan | formula | p. 3 | matches | none | low |
| 34 Malick, 35 Zhu | Landau-fan method | p. 4 | matches | none | medium |
| 36 Liu | light mass and relativistic fermions | p. 4 | matches | none | medium |

Background (low priority), record matches unless noted: 1-9, 11-15, 20, 28, 29, 38, 39, 47 (the script flags the first author only through the diacritic in "Gołąb"), 51; 10 Iwaya carries a published correction (doi:10.1038/s41467-017-02137-4), and no claim here leans on it. Not checked: 16-18, 21, 25, 31, 33, 37, 40-46, 48-50, 52-54.

Incomplete citations: ref. 24 has "[URL]" for the Supplemental Material; ref. 42 (software) gives no location; ref. 21 gives no volume or article number; refs. 22 and 26 are the same work.

Relevant work not cited: Alexandradinata et al., Phys. Rev. X 8, 011027 (2018) [C-001], on what an oscillation phase measures in centrosymmetric spin-orbit metals.
