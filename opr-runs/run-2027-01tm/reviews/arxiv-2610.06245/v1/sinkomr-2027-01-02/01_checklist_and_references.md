# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: continuous-wave pump with pulsed probe microwave transmission (ad hoc items P-15 to P-17), two-mode non-Hermitian coupled-mode analysis and exceptional-point sensing (ad hoc P-18 to P-20). Avoided-crossing fitting is covered by P-6 and P-18.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis (branch extraction, excursion in dB) described well enough to repeat? | C-AVAILABILITY | Figs. 3, 5 |
| P-3 | Do quantities carry uncertainties? | C-UNCERTAINTY | gf, ratio of responses, Fig. 5 |
| P-4 | Are uncertainties carried into derived quantities (C, ratios)? | C-UNCERTAINTY | Supp. II, Sec. IV |
| P-5 | Are pump and probe powers calibrated at a stated reference plane? | C-UNCERTAINTY | Figs. 2–5 |
| P-6 | Is each processing step described, and do results survive reasonable changes (reference level, dB or linear)? | C-PROCESSING | Figs. 3, 5 |
| P-7 | Is there a control where the effect should be absent (pump off, off-resonant operating point, thru line)? | C-CONTROLS | Sec. IV |
| P-8 | Are ordinary alternatives (delivered pump power, heating, notch depth) tested by measurement? | C-CONTROLS | Sec. IV |
| P-9 | Is the evidence for tier-3 claims (EP, EP-enhanced response) strong enough? | C-EVIDENCE | Secs. III, IV |
| P-10 | Do abstract and conclusion statements match specific results? | C-EVIDENCE | abstract, Sec. V |
| P-11 | Same sample, conditions and values everywhere (temperature, mounting, attenuation)? | C-CONSISTENCY | Secs. II, Supp. I, III |
| P-12 | Do quoted numbers follow from the inputs given? | C-CONSISTENCY | Sec. IV, Supp. II |
| P-13 | Do figures, captions and text agree; are instruments consistent with the stated ranges? | C-CONSISTENCY | Figs. 1, 2, 4, S3 |
| P-14 | Is the number of devices, sweeps and averages stated, and is the scatter consistent with the noise? | C-STATISTICS | Figs. 4, 5 |
| P-15 | Is the power reaching the device known against pump frequency (line and package transmission)? | ad hoc; benchmark: Röper et al., arXiv:2505.23156 (through-line and diode calibration of microwave amplitude at the sample) | Sec. IV |
| P-16 | Is heating by the pump monitored or separated from a non-thermal effect? | ad hoc; benchmark: same, which compares with a Joule-heating model | Sec. IV |
| P-17 | Are the probe power and operating point of the pump–probe runs stated, given the power-dependent response? | ad hoc; benchmark: Martinez et al., arXiv:2505.07770 (response depends on input power) | Figs. 4, 5 |
| P-18 | Is an exceptional point located from eigenvalue and eigenvector coalescence in the extracted effective Hamiltonian? | ad hoc; benchmark: Lau and Clerk, doi:10.1038/s41467-018-06477-7 (definition of an EP) | Sec. III, Supp. II |
| P-19 | Is a claimed sensing enhancement tested against signal power and noise, not only a ratio of responses? | ad hoc; benchmark: Lau and Clerk | Sec. IV |
| P-20 | Is the coupled-mode model consistent with the fit that is used (losses, asymmetric couplings)? | ad hoc; unverified judgement where it goes beyond the algebra in the paper | Eqs. 2, S1–S4 |

Core items dropped: none.

## Part B: Reference triage

Record checks were run with `verify_citations.py`. "Published record" means the DOI registry agrees with the paper's entry.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 5 | Device architecture and operating principle; basis of the EP picture | Secs. I–III, Supp. I | matches (doi:10.1103/c5hf-mn4s) | none found | high |
| 18 | Comparison for the microwave-induced effect | Secs. I, IV | matches: published DOI 10.1103/3148-3vp4, found by title in the registry and on the arXiv listing | none found | high |
| 20, 21, 22, 26 | EP enhances response | Secs. I, IV | 20, 21, 26 match; 22 not checked (no identifier in the paper) | 26 has an erratum (doi:10.1038/nature24024) | medium |
| 25 | EP-enhanced response to perturbations | Sec. IV | matches | none found | high |
| 19 | Hatano–Nelson EP; source of Eq. (1) | Secs. I, II | matches | none found | high |
| 23 | Asymmetric coupling model | Sec. III | matches | none found | medium |
| 24 | Impedance as cause of frequency selectivity | Sec. IV | matches | none found | medium |
| 3, 17 | Puddle dissipation; EMP properties | Sec. I | match | none found | medium |
| 28, 29 | Strong-coupling criterion and cooperativity | Supp. II | match | none found | medium (28), low (29) |

Background, low priority: 1, 2, 4, 6–16, 27 (2, 6, 16, 27 match; the others not checked, no identifier in the paper).

- Incomplete or placeholder citations: none found. Refs. 11 and 12 concern superconducting junctions and are cited for topological-insulator boundary states; they are background.
- Uncited relevant work: none listed.
