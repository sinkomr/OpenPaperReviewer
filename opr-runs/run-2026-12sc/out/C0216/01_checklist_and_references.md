# Phase 1: Checklist and reference triage

## A. Checklist

Techniques used: resonator response vs temperature; blackbody responsivity; noise spectroscopy and NEP; optical efficiency from photon noise; multiplexed array readout. Ad hoc items written for the last four.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, code and analysis detail available or described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do headline numbers carry uncertainties, propagated and calibrated? | C-UNCERTAINTY | abstract, Fig. 5 |
| P-3 | Are there controls or nulls that separate photon, detector and readout noise? | C-CONTROLS | Secs. III, IV |
| P-4 | Are processing steps, exclusions and fits described and robust? | C-PROCESSING | Secs. III, IV |
| P-5 | Is each conclusion stated no more strongly than a result in the body? | C-EVIDENCE | abstract, Secs. V, VI |
| P-6 | Do values agree between text, captions and figures and can they be recomputed? | C-CONSISTENCY | whole paper |
| P-7 | Are sample size, selection and spread stated? | C-STATISTICS | Sec. III, Fig. 5 |
| P-8 | Is the incident power defined with mode count, passband and thermometry? | ad hoc; benchmark Hailey-Dunsheath et al. (C-001) | Eq. 3 |
| P-9 | Is optical efficiency from photon noise given with the eta_pb, frequency and recombination term used? | ad hoc; benchmark C-001, Janssen et al. 2013 (C-002) | Sec. IV B |
| P-10 | Is the NEP requirement stated with its value, loading and reference plane? | ad hoc; unverified judgement | Fig. 5, Sec. V |
| P-11 | Is the fraction of multiplexed detectors meeting each criterion counted, with losses at each cut? | ad hoc; unverified judgement | Secs. III-V |

No core card dropped. Card items on randomization and blinding do not apply.

## B. Reference triage

Record checks were run with verify_citations.py on references with an identifier found in this run.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [2] | support for "sufficient for TIM's key scientific objectives" | Secs. I, VI | matches | medium |
| [3] J23 | comparison and benchmark; source of alpha_kin, gap, 40% efficiency | throughout | matches | high |
| [4] | source of 90% absorption | Secs. II A, IV B | matches | medium |
| [5] | collision de-confusion; unit cell | Secs. II A, V | matches | low |
| [7] | housing and feedline | Sec. II | record not checked (arXiv copy opened) | low |
| [10] | theoretical basis (MB) | Sec. III, IV | not checked | medium |
| [11] | N0; TLS spectral shape | Secs. III, IV B | matches | medium |
| [12] | readout power effects | Secs. III, IV A | matches preprint (year differs: preprint 2013) | medium |
| [13] | basis of the optical analysis | Sec. IV | matches preprint (year differs) | high |
| [14] | GR to photon transition | Sec. IV B | matches preprint (year differs) | low |
| [15] | efficiency from photon noise | Sec. IV B | matches | medium |
| [16] | up to 30% waveguide loss | Sec. IV B | not checked | medium |

Background, low priority: [1] (matches), [6], [8], [9] (not checked).

No notices were seen on the records returned. Reference [11] is printed with given names in place of surnames and a year of 2020; the record is Gao et al., J. Low Temp. Phys. 151, 557 (2008). No placeholder citations. No uncited work is named.
