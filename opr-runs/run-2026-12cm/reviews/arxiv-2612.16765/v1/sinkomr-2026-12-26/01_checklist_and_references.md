# Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply):

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data for the main results available, with a location? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis code available or described well enough to rewrite? | C-AVAILABILITY | SI methods |
| P-3 | Do headline quantities (V_IF, ionic PCE change) carry uncertainties? | C-UNCERTAINTY | Figs. 3e, 4e |
| P-4 | Are method and model uncertainties propagated into V_IF and the PCE change? | C-UNCERTAINTY | Figs. 2d, 3, 4 |
| P-5 | Is each instrument calibration described? | C-UNCERTAINTY | SI |
| P-6 | Is there a control where the claimed effect should be absent? | C-CONTROLS | Figs. 3, 4 |
| P-7 | Were randomisation, blinding or pre-set analysis used? | C-CONTROLS | SI |
| P-8 | Is each ordinary alternative for the slope change tested by measurement? | C-CONTROLS | Fig. 3 |
| P-9 | Is every processing step described with parameters? | C-PROCESSING | SI TIC |
| P-10 | Is unprocessed data shown or available? | C-PROCESSING | Figs. 3, S3, S4 |
| P-11 | Do features survive reasonable changes of processing and extraction choices? | C-PROCESSING | Fig. S4 |
| P-12 | Is evidence in proportion to each claim, and do independent methods agree? | C-EVIDENCE | whole paper |
| P-13 | Do abstract and conclusions match results? | C-EVIDENCE | abstract, p. 7 |
| P-14 | Are any values beyond established limits? | C-EVIDENCE | Figs. 3, 4 |
| P-15 | Are samples and values the same everywhere? | C-CONSISTENCY | whole paper |
| P-16 | Can quoted numbers be recomputed, and do figures show what the text says? | C-CONSISTENCY | Figs. 1-4, S1-S5 |
| P-17 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 3, 4, S3, S4 |
| P-18 | Is the number of independent units stated? | C-STATISTICS | Figs. 3e, 4e |
| P-19 | Are differences judged by effect size with uncertainty? | C-STATISTICS | pp. 5, 7 |
| P-20 | Are representative choices and exclusions disclosed? | C-STATISTICS | Figs. 4a-d, S5 |
| P-21 | Does scatter fit the measurement? | C-STATISTICS | Figs. 3, S4 |

No core item was dropped.

Techniques central to the headline: transient ion current (TIC/BACE), stabilise-and-pulse J-V, drift-diffusion simulation. Ad hoc items:

| Item | Question | Benchmark | Where |
|---|---|---|---|
| P-22 (TIC) | Is the initial current taken where displacement, electronic discharge and electrode RC contributions are negligible or corrected? | Jiao et al. [10] | SI TIC |
| P-23 (TIC) | Is the preconditioning state equilibrated (J_initial independent of t_pre)? | Diethelm et al. [12] (BACE analysis assumes screening at V_pre) | Fig. S2 |
| P-24 (SaP) | Are pulses short compared with the ionic response time, with the read instant stated? | Hart et al. [8] (short pulses, low duty cycle) | SI pulsed J-V |
| P-25 (DD) | Are simulation parameters complete and consistent with the plotted reference lines? | Hart et al. [8] | Tables S1, S2 |
| P-26 (DD) | Is the extraction validated against perturbations present in experiment (noise, secondary process, finite t_pre, injection)? | Jiao et al. [10] | Fig. 2 |

## Part B: Reference triage

All 18 records were matched to a DOI or arXiv identifier and checked with `verify_citations.py` on 2026-12-26: 18 matches, no notices reported.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [3] | basis of ionic-loss definition (PCE_QSS vs V_IF) | pp. 1, 5 | matches | none found | high |
| [8] | basis of V_IF definition and prior method | p. 2, 3 | matches | none found | high |
| [9] | pulsed J-V protocol; prior method | pp. 2, 5 | matches | none found | high |
| [10] | TIC corrections; own preprint | pp. 2, 3 | matches | none found | high |
| [12] | σ from J_initial; corrections | p. 3 | matches | none found | high |
| [18] | support for potential drop exceeding WF difference | p. 5 | matches | none found | medium |
| [4] | V_OC used to approximate ion-free; TIC | p. 2 | matches | none found | medium |
| [11] | TIC due to ion drift | p. 3 | matches | none found | low |
| [17] | BCP improves energetic alignment | p. 5 | matches | none found | medium |

Background, low priority, records match, no notices: [1], [2], [5], [6], [7], [13], [14], [15], [16].

Incomplete or placeholder citations: none. Relevant uncited work: none named.
