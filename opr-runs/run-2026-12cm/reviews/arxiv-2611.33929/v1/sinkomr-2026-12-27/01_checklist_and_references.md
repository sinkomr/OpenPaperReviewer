# Checklist and reference triage

## Part A: Checklist

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Do measured eWF, WF and barriers carry uncertainties and calibration? | C-UNCERTAINTY | Table 3, Fig. 4 |
| P-2 | Do conclusions rest on effect sizes with uncertainties? | C-STATISTICS | slopes, p. 9 |
| P-3 | How many samples, spots and spectra, and which were chosen? | C-STATISTICS, C-CONTROLS | STS, UPS |
| P-4 | Are STS band edges set by a stated criterion, setpoint and temperature, with an uncertainty on the gap edge? (benchmark C-011: a gap quoted with ± 0.06 eV at 77 K) | ad hoc (STS) | Fig. 4a |
| P-5 | Is there an independent check of the STS Fermi-level position, such as core levels? | C-EVIDENCE | Fig. S4 |
| P-6 | Are UPS cutoff spectra and the bare-metal reference shown? | ad hoc (UPS), C-PROCESSING; unverified judgement | Table 3 |
| P-7 | Is the defect assignment in XPS supported by a second line or stoichiometry? | ad hoc (XPS); unverified judgement | Fig. 5a |
| P-8 | Are cited results and prior definitions represented correctly? | C-EVIDENCE | introduction |
| P-9 | Does each conclusion follow from a result with the same scope, with alternatives tested? | C-EVIDENCE, C-CONTROLS | all |
| P-10 | Do numbers and figures agree with each other and recompute? | C-CONSISTENCY | tables, figures |
| P-11 | Is each mechanism tested against ordinary alternatives by a measurement or calculation? | C-CONTROLS | dipole, defects |
| P-12 | Do quantities quoted from DFT respect known limits of the method (gap, spin-orbit)? | ad hoc (DFT); unverified judgement | p. 5 |
| P-13 | Are slab-calculation essentials stated: dipole correction (benchmark C-001), pseudopotential library (benchmark C-002)? | ad hoc (DFT) | Methods |
| P-14 | Are data and code available? | C-AVAILABILITY | whole paper |

Dropped from core cards: blinding and randomization (not customary for spectroscopy of this kind); image-duplication question found nothing to apply to beyond the Fig. 4d values, covered by P-10. Techniques: STS, UPS, XPS, DFT slab calculations; ad hoc items written for each.

## Part B: Reference triage

Record check: all 41 listed references (numbers 1-43, with 5, 21 and 33 checked separately) resolve to records that agree with the list, except that the lookup flags the first author of ref. 27 (a compound surname, not an error). No retraction or correction notice was reported by the lookup.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 6 Gong 2014 | prior mechanism: dipole modifies metal WF | p. 3 | matches | high |
| 8 Farmanbar 2016 | DFT of MoS2/metal; defines the potential step | p. 3 | matches | high |
| 11/23 Das 2013 | S about 0.1; n-type contacts | p. 3 | matches | medium |
| 12 Kim 2017 | S about 0.1 | p. 3 | matches | medium |
| 13/16 Bampoulis 2017 | S below 0.4 | p. 3 | matches | medium |
| 15 Sotthewes 2019 | pinning background | p. 3 | matches | medium |
| 21 Liu 2018 | defect-induced pinning | p. 3 | matches | medium |
| 22 Wang 2020 | top-layer pinning | p. 3 | matches | low |
| 28 Rokni and Lu 2020 | experimental adhesion benchmark | p. 8 | matches | medium |
| 34 Hung 2020 | pinning-free edge contact | p. 11 | matches | medium |

Background, low priority (records agree): 1-5, 7, 9, 10, 14, 17-20, 24-27, 29-33, 35-43.

- Placeholder: Supporting Information DOI "[Insert DOI]".
- Duplicate entries: 11 and 23; 13 and 16.
- Relevant work not credited where it matters: the paper's own ref. 8 for the eWF definition (see F-03).
