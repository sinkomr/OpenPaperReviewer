# Checklist and reference triage

## Part A: Checklist
Cards used: all seven core cards. Dropped: C-CONTROLS 2 (randomization/blinding, not applicable to this materials characterization).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Data behind main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Analysis/code described well enough to repeat? | C-AVAILABILITY 2 | fits, DFT |
| P-3 | Uncertainty stated and its origin? | C-UNCERTAINTY 1 | Tc, γ, β, Hc2, occupancy |
| P-4 | Uncertainty carried into derived values? | C-UNCERTAINTY 2 | Hc2 |
| P-5 | Calibration described? | C-UNCERTAINTY 3 | thermometry, magnetometry |
| P-6 | Control where the effect is absent? | C-CONTROLS 1 | La control |
| P-7 | Ordinary alternatives tested by measurement? | C-CONTROLS 3 | minority phase (La), surface phases |
| P-8 | Processing steps described? | C-PROCESSING 1 | Cp addenda, χ, Hc2 fit |
| P-9 | Raw data available? | C-PROCESSING 2 | all |
| P-10 | Features robust to processing choices? | C-PROCESSING 3 | Cp fit range, Hc2 model |
| P-11 | Evidence strong enough for tier 3? | C-EVIDENCE 1 | "first bulk" |
| P-12 | Independent lines of evidence? | C-EVIDENCE 2 | SC, stoichiometry |
| P-13 | Conclusions match results? | C-EVIDENCE 3 | abstract, conclusion |
| P-14 | Values beyond established limits? | C-EVIDENCE 4 | 4πχ, entropy |
| P-15 | Same samples and values everywhere? | C-CONSISTENCY 1 | Tc, χ² |
| P-16 | Derived numbers recomputable? | C-CONSISTENCY 2 | Hc2 fit |
| P-17 | Figures show what text says? | C-CONSISTENCY 3 | Figs. 3–5 |
| P-18 | Separate measurements show separate data? | C-CONSISTENCY 4 | Figs. 4a, 5a |
| P-19 | Sample number stated? | C-STATISTICS 1 | all |
| P-20 | Effect sizes with uncertainties? | C-STATISTICS 2 | Cp jump |
| P-21 | Analysis choices disclosed? | C-STATISTICS 3 | fit range, Hc2 points |
| P-22 | Scatter consistent with noise? | C-STATISTICS 4 | Figs. 4, 5 |
| P-23 | ad hoc (magnetometry): is shielding corrected for demagnetization and separated from volume fraction? Benchmark C-011 | ad hoc | Fig. 4c |
| P-24 | ad hoc (specific heat): is the jump compared with weak coupling (ΔC/γTc ≈ 1.43) and a fraction estimated? Benchmark C-021 | ad hoc | Fig. 4b |
| P-25 | ad hoc (specific heat): does Cs − Cn integrate to zero entropy at Tc? Unverified judgement (thermodynamic identity; no source opened) | ad hoc | Fig. 4b |
| P-26 | ad hoc (Rietveld): are fit residuals/indices and detection limits for impurity phases given? Benchmark C-013 | ad hoc | Fig. 2, Table I |
| P-27 | ad hoc (DFT phonons): is the LO–TO correction used only where the system is insulating, and the defect cell converged and sampled? Unverified judgement | ad hoc | Fig. 3 |

Techniques: synthesis, XRD, neutron diffraction, DFT/phonons, transport, specific heat, magnetometry. Ad hoc items written for magnetometry, specific heat, Rietveld refinement and DFT phonons.

## Part B: Reference triage
Record check by `verify_citations.py` on Crossref-matched DOIs (identifiers found by bibliographic search; the paper prints few).

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 36 | La critical field and heat capacity | p. 6 | matches | high |
| 38 | FCC/dhcp La Debye temperatures, anharmonicity | p. 6 | matches | high |
| 40, 39 | LaO comparison | p. 6 | matches | high |
| 44 | instability of stoichiometric rocksalt LaN, P1 | p. 6 | matches | high |
| 21 | earlier partial superconductivity in LaN | p. 1 | matches | high |
| 42 | earlier LaN structure; non-detection of SC | p. 6 | matches | high |
| 25 | early LaN thesis (synthesis route) | p. 1 | not checked (hdl.handle.net link; host not reachable) | medium |
| 45 | theory: sub-1 K SC in LaN | p. 6 | matches | medium |
| 15–20 | semiconductor/semimetal calculations | p. 1 | matches | medium |
| 22, 37 | hexagonal La Tc | p. 6 | matches | medium |
| 34, 35 | paramagnetic Meissner effect | p. 4 | matches | medium |
| 41 | La monochalcogenide Tc | p. 6 | matches | medium |

Background, low priority: 1–13, 14, 23, 24, 26–33, 43. Ref 5 reported a first-author mismatch that is a character-encoding difference (Dönni); refs 1 and 24 lookups failed with HTTP 429 (not checked); ref 14 not checked (book). No notices found on any record looked up.

Incomplete citations: the FCC La Tc of 5.5–5.8 K (p. 6) carries no citation of its own.
Relevant work not cited: C-001, C-002 and C-020 (FCC La Tc 5.95–6 K).
