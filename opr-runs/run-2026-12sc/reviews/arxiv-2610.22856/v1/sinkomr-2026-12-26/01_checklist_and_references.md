# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: four-wire RRR, AFM, Al/W TES characterization, pulse optimal filtering. Ad hoc items were written for AFM, TES response, pulse analysis and quasiparticle transport. No core card was dropped.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind film relations and values available or shown, with code? | C-AVAILABILITY | whole paper |
| P-2 | Is grain size measured by a method sensitive to lateral grain size, not only roughness? | ad hoc; C-004 | Sec. 3.2 |
| P-3 | Do headline quantities carry uncertainties, calibration and propagation? | C-UNCERTAINTY | Secs. 3, 7 |
| P-4 | Are trigger, selection and every processing step from waveform to spectrum described? | C-PROCESSING | Secs. 5.2, 6, 7 |
| P-5 | Are there controls (source off, repeated or swapped devices, unheated W)? | C-CONTROLS | Secs. 2, 5 |
| P-6 | Is TES response (bias voltage, operating resistance, time constant) separated from energy collection? | ad hoc; C-002, C-003 | Secs. 5.1, 7, 9 |
| P-7 | Is diffusion length or lifetime measured, and is the scaling derived? | ad hoc; C-001, C-005 | Secs. 6.2, 8, 9 |
| P-8 | Do values far from the ordinary get a comment? | C-EVIDENCE | Table 4 |
| P-9 | Do samples, values and figures agree across sections, and are numbers recomputable? | C-CONSISTENCY | whole paper |
| P-10 | Are sample sizes, analysis choices and their robustness disclosed? | C-STATISTICS | Secs. 6, 7 |

## Part B: Reference triage

Records and notices were looked up for all 14 references (verify_citations.py).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [9] Yen 2014 | basis for transport and interface argument; planned method | Secs. 1, 8, 9 | matches | none | high |
| [1] Irwin 1995 | basis of the device and readout | Sec. 1 | matches | none | medium |
| [6] Hsieh and Levine 1968 | quasiparticle diffusion | Sec. 1 | matches | none | medium |
| [14] Barends 2008 | planned lifetime method | Sec. 9 | matches | none | medium |

Background, low priority: [2], [3], [4], [5], [7], [8], [10], [11], [12], [13]. The script flags first-author differences on [2] (record lists a collaboration) and [8] (record lists a laboratory first); titles and years agree. [10] has a published erratum (doi:10.1016/j.nima.2016.03.040); it is cited only for substrate cleaning.

- Incomplete or placeholder citations: none found. The DOI of [7] is printed with a doubled URL prefix.
- Uncited relevant work: none is asserted as missing.
