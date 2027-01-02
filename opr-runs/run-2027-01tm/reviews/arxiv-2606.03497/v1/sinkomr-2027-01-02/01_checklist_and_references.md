# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: dual-gate transport with gate hysteresis (ferroelectric field-effect readout), pulsed-gate switching kinetics, second-harmonic (nonlinear Hall) transport, optical SHG. Ad hoc items are written for all four. No user concerns.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Do quantities carry uncertainties and stated calibration (thicknesses, capacitances, tc, t0)? | C-UNCERTAINTY | Figs. 2, S6, S7; P2D |
| P-3 | Is there a control for each headline effect, and are ordinary alternatives tested by measurement? | C-CONTROLS | pp. 3-6 |
| P-4 | Are fits and extraction of tc, t0, ΔVt0 described and robust? | C-PROCESSING | Figs. 2c-d, S6, S7 |
| P-5 | Does the strength of evidence match each headline claim, and do conclusions match results? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do values and figures agree with each other and with the text? | C-CONSISTENCY | Figs. 1f, S7, 3a, 2a-c |
| P-7 | How many devices, Hall bars and repeats stand behind each result? | C-STATISTICS | whole paper |
| P-8 | Is the voltage on the gate during a pulse measured or calculated, given the series resistance and line capacitance? Benchmark: circuit theory of RC charging (unverified judgement as a field standard). | ad hoc | Figs. 2b-d, S1, S6 |
| P-9 | Is a switching time fitted to an activation or Merz law with the temperature dependence that law predicts? Benchmark: the cited Merz-law study [ref. 7]. | ad hoc | Figs. 2c-d, S6 |
| P-10 | Is gate hysteresis separated from charge trapping by sweep rate over a wide range, sweep direction and range? Benchmark: Wang et al. 2010 [ref. 59]. | ad hoc | Fig. 1 |
| P-11 | Is the second-harmonic signal checked for frequency independence, contact linearity and phase? Benchmark: Du, Lu and Xie, Nonlinear Hall Effects (arXiv:2105.10940). | ad hoc | Fig. 3 |
| P-12 | Is the microscopic mechanism identified by scaling of the response with conductivity or disorder? Benchmarks: Du, Lu and Xie; Isobe, Xu and Fu [ref. 70]. | ad hoc | pp. 5-6 |
| P-13 | Does SHG distinguish the claimed stacking from other non-centrosymmetric stackings (polarization, thickness, intensity)? Unverified judgement. | ad hoc | Fig. 1b |

No core card was dropped.

## Part B: Reference triage

Record checks were run with `verify_citations.py`. "matches" means the registry record agrees with the reference; where only an arXiv record was looked up, a "year" mismatch reflects the preprint year against the journal year and is not an error in the paper. Identifiers were supplied by the reviewer, not printed in the paper.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 11 Yasuda 2021 | sliding ferroelectricity; jumps; P(T) independence | pp. 1, 3, 5 | matches (preprint year differs) | none seen | high |
| 60 Yasuda 2024 | switching speed; ms and ns claims | p. 4 | matches | none seen | high |
| 70 Isobe 2020 | basis of chiral (skew) scattering | p. 5 | matches | none seen | high |
| 24 He 2022 | chiral scattering mechanism | pp. 1, 5 | matches | none seen | high |
| 30 Sinha 2022 | Berry curvature dipole in TDBG | pp. 2, 5 | matches | none seen | high |
| 59 Wang 2010 | charge-trapping hysteresis | p. 3 | matches | none seen | medium |
| 57 Moser 2008 | surface-dipole hysteresis | p. 3 | matches | none seen | low |
| 67 Ke 2025 | superlubric domain walls | p. 4 | not found under the reviewer's guessed DOI; preprint arXiv:2502.01007 opened | none seen | medium |
| 18 Bian 2024 | speeds; ns switching | pp. 1, 4 | matches | none seen | medium |
| 10 Ko 2023 | millisecond switching | pp. 1, 4 | matches | none seen | medium |
| 7 Cornelissen 2020 | Merz law | p. 4 | matches | none seen | medium |
| 14 Wang 2022 | jumps in TMDs | pp. 1, 3 | matches (preprint year differs) | none seen | low |
| 19 Xiao 2020 | sliding control of Berry curvature | p. 1 | matches | none seen | medium |
| 28 Zhong 2024 | TDBG nonlinear Hall | pp. 2, 5 | matches | none seen | medium |
| 42 Sodemann 2015 | Berry curvature dipole theory | pp. 2, 5 | matches | none seen | low |
| 61 Zheng 2020, 65 Niu 2025, 66 Zhang 2026 | complex stacking in the same hBN | p. 3 | match (66: preprint year) | none seen | low |
| 13 Vizner Stern 2021 | background | p. 1 | matches (preprint year differs) | none seen | low |
| 36 Zhu 2025 | TDBG transport | pp. 2-3 | not found under the reviewer's guessed DOI; not checked | not checked | low |

Background, low priority, not checked (no identifier looked up): refs. 1-6, 8, 9, 12, 15-17, 20-23, 25-27, 29, 31-35, 37-41, 43-56, 58, 62-64, 68, 69.

Incomplete or placeholder citations: none seen.

Relevant work: Deb et al., Nature 612, 465 (2022), doi:10.1038/s41586-022-05341-5, reports polarization that adds up with the number of polar interfaces in rhombohedral stacks; a reader would expect it where a "rhombohedral stacked" top hBN is proposed on the basis of a shift equal to about one interface. Kang et al., Nature Nanotechnology (2023), doi:10.1038/s41565-023-01376-5, reports ferroelectric switching of a nonlinear anomalous Hall effect in a moiré system.
