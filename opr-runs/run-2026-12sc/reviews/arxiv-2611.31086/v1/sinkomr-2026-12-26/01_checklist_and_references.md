# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: piezo-driven Lorentz-force-detuning compensation; electrical load (energy, current) characterisation of the piezo; spline shaping of the drive. Ad hoc items written for the first two; the third is covered by C-CONSISTENCY.

| Id | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Methods, Fig. 5, Table 1 |
| P-3 | Do headline quantities carry defined uncertainties? | C-UNCERTAINTY | Table 1, Figs. 4, 5 |
| P-4 | Are uncertainties carried into derived factors? | C-UNCERTAINTY | factor two, 80 % |
| P-5 | Are energy and current measurements calibrated and described? | C-UNCERTAINTY | Fig. 5, Table 1 |
| P-6 | Is there a like-for-like baseline for each comparison? | C-CONTROLS | Figs. 4, 5, Table 1 |
| P-7 | Are alternatives to the headline reading tested? | C-CONTROLS | Results |
| P-8 | Is every processing step from raw signals to values stated? | C-PROCESSING | Fig. 5, Table 1 |
| P-9 | Do conclusions match results in scope? | C-EVIDENCE | Abstract, Conclusion |
| P-10 | Are values within physical limits? | C-EVIDENCE | Table 1 inrush, energy |
| P-11 | Same samples and values everywhere? | C-CONSISTENCY | 32 cavities, frequencies |
| P-12 | Do derived numbers recompute? | C-CONSISTENCY | factors, 80 % |
| P-13 | Do figures show what the text says, with units? | C-CONSISTENCY | Figs. 1-4 |
| P-14 | Is sample size and unit of replication stated; exclusions disclosed? | C-STATISTICS | Fig. 5, Table 1 |
| P-15 | Is the required amplitude compared at each pulse's own best frequency and timing, and per cavity? (benchmark: LFD response differs between cavities [C-002]) | ad hoc | Figs. 4, 5 |
| P-16 | Is residual detuning reported for each compared configuration, so that equal compensation is shown? (benchmark: [C-002] quotes residual detuning) | ad hoc | Figs. 4, 5 |
| P-17 | Is current or slew consistent with i = C dV/dt for the piezo capacitance? (benchmark: [C-001] gives I = ωCU) | ad hoc | Table 1 |
| P-18 | Is piezo self-heating considered for lifetime claims? (benchmark: [C-005], [C-006]) | ad hoc | Introduction, Conclusion |

Core-card items dropped: separate-measurement duplication check (no repeated panels to compare), randomisation and blinding (instrument study with automated optimiser).

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [2] Grecki et al., Piezo control for XFEL, arXiv:1803.09042 | background on actuation; near-source of the abstract's system statements | Introduction | matches | none found | medium |
| [4] PI Ceramic lifetime test document | support for voltage, temperature, humidity as lifetime factors | Introduction | not checked (host blocked) | not checked | medium |
| [5] Pertsch et al., ACTUATOR 2006, P11 | same | Introduction | not checked (not found by search) | not checked | medium |
| [3] Schappert and Pischalnikov, SRF'11 FRIOA01 | background: other actuation strategies | Introduction | matches | none found | low |

Background, low priority: [1] XFEL TDR (host blocked; a search listing shows report DESY 2006-097, not opened), [6] Lyche and Mørken spline notes (basis of the spline construction; not opened).

Incomplete or placeholder citations: none. The sentence "As the lifetime of piezo actuators decreases exponentially with increasing operating voltage" carries no citation of its own; [4, 5] appear in the sentence before the preceding one.

Relevant work not cited: Contreras-Martinez, Pischalnikov and Yun, NAPAC2019 WEPLM64 [C-005], and Pischalnikov and Contreras-Martinez, arXiv:2305.06868 [C-006], on self-heating of pulsed-LFD piezos in insulating vacuum, which bears on the paper's temperature and lifetime argument.
