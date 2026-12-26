# Checklist and reference triage

## Part A: Checklist

Techniques: (1) lumped-element microwave reflectometry with circuit modelling; (2) STM with microwave readout and constant-height imaging. Ad hoc items are written for both.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, code and model parameters available? | C-AVAILABILITY | whole paper |
| P-2 | Do derived values (Cstr, rtip, slopes, f0) carry uncertainties, propagated through the model? | C-UNCERTAINTY | Figs 2, 3 |
| P-3 | Is the reflection measurement calibrated, or is the lack accounted for? | C-UNCERTAINTY | Sec. II |
| P-4 | Are there nulls: constant current, power sweep, DC line removed? | C-CONTROLS | Figs 3b, 4 |
| P-5 | Are reference subtraction, spline removal, off-resonance subtraction, pixel normalization and Lorentzian fits described and robust? | C-PROCESSING | Sec. II, Fig. 4 |
| P-6 | Do conclusions and abstract match the results in scope? | C-EVIDENCE | abstract, Secs V, VI |
| P-7 | Do values agree between text, captions and figures? | C-CONSISTENCY | whole paper |
| P-8 | Is the spread and the number of independent measurements stated? | C-STATISTICS | Figs 3, 4 |
| P-9 | Is the RF amplitude at the junction stated and compared with the bias and with the linear-response condition? | ad hoc, benchmark: Wit et al., arXiv:2304.08331 (quotes the junction RF amplitude) | Secs IV-VI |
| P-10 | Is the capacitance change with distance separated from the conductance change when calibrating the response? | ad hoc, benchmark: Wit et al., arXiv:2304.08331 | Fig. 2d, 3 |
| P-11 | Are stray and tip capacitance compared with other in-situ matched STM reflectometry? | ad hoc, benchmark: Marbey et al., arXiv:2512.14962 | Sec. III |
| P-12 | Does microwave-only constant-height imaging quantify noise and drift? | ad hoc, unverified judgement | Fig. 4 |

## Part B: Reference triage

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [7] Barber | fixed matching circuits; stray capacitance comparison | Secs I, III | matches (registry year 2021 for the online date; printed 2022) | none reported | high |
| [14] Lee 2010 | atomic resolution in tunneling regime | Sec. I | matches | none reported | medium |
| [15] Reznik | junction resistance parallel to Cts; prior model | Sec. I | matches | none reported | high |
| [16] de Voogd | capacitance model behind rtip | Sec. III, Fig. 2d | matches | none reported | high |
| [26] Kemiktarak | RF-STM; stray capacitance comparison | Secs I, III | matches | none reported | medium |
| [29] Patra | cryogenic resistivity factor | Sec. II | matches | none reported | medium |
| [27] Marbey | prior microwave STM | Sec. I | matches | none reported | medium |

Background, low priority (record matches, no notice reported unless said): [1]-[6], [8], [9], [11]-[13], [18]-[25], [30], [31], [33]-[35]. [10] identifier not found by the lookup (an SICI DOI the script truncates): not judged. [17], [28], [32] carry no DOI or arXiv identifier: not checked.

Incomplete or placeholder citations: none.

Relevant work not cited: Wit, Gramse and Müllegger, arXiv:2304.08331, calibrated microwave reflectance at an STM junction with the junction RF amplitude quoted; a reader would expect it where the paper discusses quantitative separation of junction and capacitive response.
