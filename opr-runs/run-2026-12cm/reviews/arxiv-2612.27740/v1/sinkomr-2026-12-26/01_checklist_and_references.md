# Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: time-resolved O K-edge RIXS and XAS at an XFEL with 800 nm pumping; exact-diagonalization and Floquet modelling. Ad hoc items were written for both (and for the pump conditions).

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are raw data and code available, with identifiers? | C-AVAILABILITY | Data and code statements |
| P-2 | Are the same samples and values named everywhere, and do derived numbers recompute? | C-CONSISTENCY | Abstract, p. 2, Methods, figures |
| P-3 | Do the figures show what the text says, and are separate panels separate data? | C-CONSISTENCY | Figs. 2–5, Supp. 6–13 |
| P-4 | Is there a control in which the CT shift should be absent (negative delay, undoped film, other incident energy)? | C-CONTROLS | Fig. 4 |
| P-5 | Are the ordinary alternatives to the headline interpretation tested by measurement? | C-CONTROLS | p. 4–6 |
| P-6 | Is the evidence for the tier-3 claims (coherent control, a route to Hamiltonian engineering) in proportion? | C-EVIDENCE | p. 2, Discussion |
| P-7 | Are analysis steps (normalization, peak model, detailed-balance factor, time-trace fit) described with parameters and shown to be robust? | C-PROCESSING | Supp. Notes 3, 4 |
| P-8 | Are the number of scans, counting statistics and scatter stated and consistent with the error bars? | C-STATISTICS | Figs. 3, 4 |
| P-9 | Do the quoted uncertainties include systematic terms (peak model, time zero, fluence)? | C-UNCERTAINTY | p. 4, Fig. 4 |
| P-10 | Is a Floquet (field-following) signal separated from a population signal by its time dependence against a measured instrument response? | ad hoc (benchmark: Baykusheva et al., Phys. Rev. X 12, 011013) | Fig. 4c,e |
| P-11 | Is a shift in RIXS at fixed incident energy checked against the pump-induced shift of the absorption resonance, for example by an incident-energy scan under pumping? | ad hoc (benchmark: unverified judgement) | Figs. 2, 4 |
| P-12 | Is the laser heating (per pulse and accumulated at MHz repetition) estimated or measured? | ad hoc (benchmark: Baykusheva et al., appendix A, single-pulse estimate) | p. 7 |
| P-13 | Is the high-frequency expansion used inside its range of validity, and do its formulas give the stated sign? | ad hoc (benchmark: Eckardt & Anisimovas, arXiv:1502.06477, sec. 7) | Supp. Note 5 |
| P-14 | Is the conversion from experimental fluence to the model's vector potential stated, with the simulated equilibrium spectrum compared with the measured one? | ad hoc (benchmark: unverified judgement) | Fig. 5, Methods |

No core card was dropped.

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on DOIs or arXiv identifiers found by title search.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [36] Baykusheva 2022 | main support for Ud-screening alternative and ZRS/UHB behaviour | p. 2, 5 | matches | none found | high |
| [31] Jost 2026 | comparison for energy-gain signal; basis for fit-model change | p. 3, Supp. Note 4 | matches | none found | high |
| [32] Uchida 1991 | CT energy near 2 eV; pump "just below" it | p. 2 | matches | none found | high |
| [34] Chen 2013 | source of model parameters | p. 5, 7 | matches | none found | high |
| [44] Eckardt 2015 | theoretical basis of the second-order expansion | p. 6, Supp. Note 5 | matches | none found | high |
| [5] Oka 2019 | background for the Floquet description | p. 1, 6 | matches | none found | low |
| [39] Hepting 2023 | plasmon assignment and doping trend | p. 2, 3 | matches | none found | medium |
| [38] Nag 2020 | plasmon assignment | p. 2 | matches | none found | medium |
| [45] Nicoletti 2014 | 800 nm superconducting-like signatures | p. 6 | matches | none found | medium |
| [18] Weber 2012, [19] Rybicki 2016, [20] O'Mahony 2022 | CT energy and superconductivity | p. 1, 6 | match | none found | medium |
| [27] Matsubayashi 2023 | O K-edge CT excitations | p. 1 | matches | none found | low |

Background, low priority (all others, [1]–[4], [6]–[17], [21]–[26], [28]–[30], [33], [35], [37], [40]–[43], [46]–[59]): records match or were not checked. Notices: [2] has a correction on record (doi:10.1103/revmodphys.93.041002), [22] a correction (doi:10.1103/physrevx.14.040501), [43] a correction (doi:10.1038/s41586-021-04368-4); [11] has a publisher correction (doi:10.1038/s41567-026-03497-9, found by title search). None of these is leaned on for a number or a claim. [9] record check by DOI doi:10.1038/s41567-025-02889-7: matches. [54] is a facility report with a URL only: not checked. [4] and [46] were not confirmed: the DOIs tried did not resolve to them (the lookup service also rate-limited); not checked.

**Incomplete or placeholder citations.** The data statement says RIXS data are deposited in "the Zenodo database" with no identifier.

**Relevant work not cited.** None named.
