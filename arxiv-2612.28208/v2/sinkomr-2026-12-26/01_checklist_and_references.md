# Checklist and reference triage

## A. Checklist

Techniques: tensile testing after cathodic charging, TDS, EBSD, ferritescope, SEM fractography and crack counting. Ad hoc items were written for charged tensile testing, TDS, EBSD/ferritescope and crack statistics.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, and analysis detail, available? | C-AVAILABILITY | whole paper |
| P-2 | Do reported quantities carry uncertainties with a stated meaning? | C-UNCERTAINTY | TDS, ferrite, EBSD |
| P-3 | Are uncertainties carried into derived values? | C-UNCERTAINTY | HEI, strengthening model |
| P-4 | Is calibration described (spectrometer, TDS, ferritescope)? | C-UNCERTAINTY | methods |
| P-5 | Is there a control in which the effect should be absent? | C-CONTROLS | cracks, fractography |
| P-6 | Were selection and measurement protected against expectation? | C-CONTROLS | images, crack counts |
| P-7 | Is each ordinary alternative tested by measurement? | C-CONTROLS | mechanism claims |
| P-8 | Are processing steps described (EBSD clean-up, TDS baseline)? | C-PROCESSING | Figs. 5, 8, 9 |
| P-9 | Is evidence in proportion, with independent lines? | C-EVIDENCE | headline claims |
| P-10 | Do conclusions go no further than results? | C-EVIDENCE | section 4 |
| P-11 | Are samples and values consistent everywhere? | C-CONSISTENCY | whole paper |
| P-12 | Do derived numbers recompute? | C-CONSISTENCY | Md30, HEI, Table 4, SFE, cost |
| P-13 | Do figures show what the text says? | C-CONSISTENCY | Figs. 6–9 |
| P-14 | Is the unit and number of replicates stated? | C-STATISTICS | EBSD, cracks, TDS |
| P-15 | Are effect sizes given, not only thresholds? | C-STATISTICS | HEI |
| P-16 | Does scatter fit the measurement? | C-STATISTICS | Table 2 |
| P-17 | Does the charged depth relative to the section allow the observed changes? | ad hoc [33] | Table 2, Figs. 6, S4 |
| P-18 | Are charging conditions per material (potential, current, delay) reported? | ad hoc [33] | section 2.2 |
| P-19 | Is Kissinger analysis used only within its assumptions? | ad hoc [38], unverified judgement | section 3.2 |
| P-20 | Is the Ferritescope correction applied to the phase it was calibrated for? | ad hoc [43] | Supp. Table 1 |
| P-21 | Is the Md30 regression used within its stated form? | ad hoc [36] | Eq. 1 |

C-CONSISTENCY item on duplicated data (separate measurements) was applied visually under P-13; none found.

## B. Reference triage

All 75 references that carry a DOI were run through `verify_citations.py`: every record matches, and no correction or retraction was reported. References without a DOI ([10], [12], [15], [19], [21], [25], [34], [38], [42], [44], [83], [84] and others) were not checked.

| Ref | Role | Where | Priority |
|---|---|---|---|
| [33] | main outside support for the deep-charging regime; only other 316plus HE study | §1, §3.4 | high |
| [30] | stability–HE correlation and the −80 °C bound | §1, §3.4 | high |
| [36] | basis of Eq. 1 | §2.1 | high |
| [38] | diffusivity for the charged-depth estimate; Kissinger check | §2.2, §3.2 | high |
| [31], [32] | Cr and Mn raise solubility | §1, §3.2 | medium |
| [49], [48] | strengthening coefficients | §3.1 | medium |
| [43] | ferritescope factor | §2.3 | medium |
| [26], [60] | H in α′ | §3.3 | medium |
| [57], [58] | fracture morphology and HELP | §3.3 | medium |
| [29], [61], [62], [63], [64], [68], [69], [70], [71]–[76] | supporting statements | §1, §3 | low to medium |

Background, low priority, records matching: the remaining references.

Citation form observed: [65] (a high-entropy-alloy nanotwin study) is cited for α′ "partially covering the existing deformation twins"; [56] (dynamic strain aging in a dual-phase steel) for shear-type elongated voids. Neither was opened in full.

Placeholders or missing entries: none found. Uncited work: none named.
