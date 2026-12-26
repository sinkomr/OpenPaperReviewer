# Checklist and reference triage

Techniques: (a) dc and low-frequency transport on an SIS junction; (b) biharmonic microwave drive with amplitude calibration; (c) Tien-Gordon and RSJ modelling. Ad hoc items written for (b) and (c) and for switching-current analysis.

## Part A: checklist

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Data and code available with an identifier? | C-AVAILABILITY | p.10 |
| P-2 | Analysis described well enough to repeat? | C-AVAILABILITY | SI 5, 7 |
| P-3 | Uncertainties on headline quantities and carried through? | C-UNCERTAINTY | Figs. 2–4 |
| P-4 | Each calibration described and valid? | C-UNCERTAINTY | SI 3 |
| P-5 | Control where the effect should be absent? | C-CONTROLS | Ext. Fig. 6 |
| P-6 | Ordinary alternatives tested by measurement? | C-CONTROLS | mechanism |
| P-7 | Processing steps and fit parameters disclosed? | C-PROCESSING | Figs. 2c,d, 3c |
| P-8 | Same values and samples everywhere? | C-CONSISTENCY | all |
| P-9 | Derived numbers recomputable? | C-CONSISTENCY | SI 1 |
| P-10 | Figures show what text says? | C-CONSISTENCY | Figs. 3c, 4c, 8d |
| P-11 | Independent lines of evidence; conclusions matched to results? | C-EVIDENCE | conclusions |
| P-12 | Values beyond established limits or prior best stated? | C-EVIDENCE | efficiencies |
| P-13 | Number of devices and repeats stated? | C-STATISTICS | Fig. 8 |
| P-14 | Is the drive in the quantum (hf ≳ eV scale of nonlinearity) or quasi-static regime, and are interference claims tested against classical time-averaging? (limit condition: C-005, C-006) | ad hoc (b) | B, F |
| P-15 | Is V at the junction calibrated at every drive frequency on the measured device, and is the relative phase calibrated? (unverified judgement) | ad hoc (b) | SI 3 |
| P-16 | Do the model's parameters equal the measured ones, and are fitted ones declared? (unverified judgement) | ad hoc (c) | Fig. 2, SI 5 |
| P-17 | Is the junction model consistent with the measured damping (capacitance)? (unverified judgement) | ad hoc (c) | SI 7 |
| P-18 | Is the voltage criterion defining switching current stated? (unverified judgement) | ad hoc | Fig. 3 |

No core card dropped. The "protection against expectation" item of C-CONTROLS does not apply to these transport sweeps.

## Part B: reference triage

Record checks by identifier lookup (Crossref and arXiv).

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [3] Borgongino et al. 2025 | method basis; prior supercurrent diode; comparison | abstract, pp.2, 4, 6 | matches | none found | high |
| [4] Strambini et al. 2022 | comparison; efficiency definition | pp.2, 5 | matches | none found | high |
| [22] Scheer et al. 2025 | theory basis for θ = ±π/2 | p.4 | matches | none found | high |
| [1] Nadeem, Wang | support for abstract premise | abstract | matches | none found | medium |
| [30] Deppe et al. | source of capacitance | p.15 | not looked up by script (rate limit); title and authors confirmed via OpenAlex | none found | medium |
| [31] Kautz | retrapping formula | p.15 | matches; the record has two authors, the list prints one | none found | low |

Background, low priority: [2], [5]–[21], [23]–[25], [27]–[29], [32]; all with identifiers match their records. [6] carries a published correction on its record (background only). [27] is a book, not checked. The list prints Tien and Gordon twice (second and last entries numbered 32) and has no entry 26.

Placeholder citations: none. The classical limit of photon-assisted tunnelling is taken from C-005 and C-006.
