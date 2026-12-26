# Review of "Light-induced manipulation of oxygen hybridization in cuprates"

| | |
|---|---|
| Paper | arXiv:2612.27740, v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports time-resolved O K-edge XAS and RIXS on La2−xSrxCuO4 films pumped at 800 nm, with cluster calculations. The central measurement holds up: the charge-transfer (CT) feature in RIXS moves to higher energy loss at pump–probe overlap, by 72(5) meV at x = 0.40 and 10 mJ/cm², and the shift grows with fluence and doping. What is not established is that this is a coherent, field-dressed change of the CT energy or of Cu–O hybridization. About a quarter of the shift remains 0.5 ps after a 40 fs pump, the XAS resonance used to excite the RIXS itself moves under pumping, and no measurement separates dressing from excited carriers. The second-order Floquet formulas offered as the intuitive explanation lower the CT energy for the paper's own parameters, although the text says they raise it.

**In plain language.** A strong laser pulse briefly changes the energy needed to move a charge between copper and oxygen in a cuprate, and the measurement of that change is convincing. The paper reads it as light directly reshaping the electron orbitals while the light is on. The change lasts much longer than the light pulse, so at least part of it comes from something else, such as electrons left excited. The simplified formula meant to explain the effect points in the wrong direction.

## 2. What the paper establishes

- A characterized film series over a wide doping range (A-01).
- A prompt upward shift of the CT RIXS feature, visible in the raw spectra, with a consistent dependence on delay, fluence and doping (D-01, D-03, D-05, D-06), and of the sign opposite to what equilibrium Sr doping does (D-07).
- Pump-induced suppression and hardening of the ZRS absorption peak at high doping, and UHB softening at x = 0.08 (B-02, B-03, B-04).
- Strong broadening of the plasmon, with a downward move of its fitted centre at x ≥ 0.15 (C-02, C-04, C-06).
- Within a four-cell cluster model, a CT hardening with the measured sign and fluence trend, about 50 of 72 meV (F-01). There, time-dependent and many-body Floquet calculations agree with each other, so the simulated hardening can be attributed to dressing inside that model (F-04). This internal cross-check is a strength of the theory section.

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in some form.

### 3.2 Major

#### I-1: A coherent, field-driven origin is not isolated from excited carriers (E-01, E-05)

The shift at x = 0.40, 10 mJ/cm² is about 74 meV at 0 ps on the fitted curve and 18(5) meV at the data point near 0.5 ps (Fig. 4c), with a 40 fs pump and 115 fs stated resolution. A signal present only while the field is on would be gone by then. The paper's own time-trace model is a step followed by an exponential, with no field-following term (Supp. Note 4). The authors ascribe the tail to populations (E-02); such populations also contribute at 0 ps, and their share is not measured. The paper answers that reduced Ud and added holes would both soften the exciton (p. 5–6); its own positive tail shows that excited carriers can nevertheless leave a hardening, and the cluster model keeps no excitation after the pulse (Fig. 5b). The pump is not simply below all absorption: a study of a related cuprate at x ≈ 0.095 states that 1.55 eV pulses excite carriers across the CT gap [C-001], and doped La2−xSrxCuO4 moves optical weight to low energies [C-003, abstract]. **To resolve:** better time resolution with a cross-correlation-shaped term in the fit, or a dependence on pump photon energy (ideally across the CT scale) or polarization that separates dressing from population.

#### I-2: A peak shift at one incident energy is read as a change of CT energy and hybridization (D-02, D-08)

The RIXS incident energy is set on the ZRS resonance, which under pumping broadens and, at x = 0.40, moves by +103(19) meV (Fig. 2d). No incident-energy dependence of the CT feature is shown, and the fitted CT width also narrows by about 0.1 eV at 0 ps (Supp. Fig. 12). Detuning is unlikely to be the whole story, because CT shifts are reported at x = 0.08 and 0.15 where the XAS shift is consistent with zero (each CT shift there is only about two standard errors), but its size is not bounded. Hybridization itself is not measured. **To resolve:** pumped and unpumped RIXS at several incident energies; a second observable sensitive to Cu–O orbital weight.

#### I-3: The fluence-to-field conversion behind the model comparison is not stated (F-02)

The drive amplitude A0 for each fluence and the pulse width are not given, so the statement that no ad hoc parameters were introduced cannot be checked. A rising trend follows for any amplitude proportional to √F, but the size does not: a field-factor choice alone can move a second-order prediction by about a factor of two. The paper reads the simulation, about 50 meV against 72(5) meV at 10 mJ/cm², as matching the approximate magnitude. **To resolve:** state A0(F), σ and the internal-field treatment, deposit the code, and show cluster-size and core-hole-lifetime convergence.

#### I-4: The second-order Floquet explanation has the wrong sign as written (F-05, F-06)

With tpd = 1.13, tpp = 0.5, ∆ = 3.23, Up = 4.1 and ħΩ = 1.55 eV, the bracket in Supp. Eq. (27) is −1.27 eV³, so the dressed ∆ is lower than the bare one (about −1.6 to −3.4 meV for plausible amplitudes). Eqs. (21)–(23) lower it more strongly. The listed changes to hopping and interactions also reduce parameters. A level repulsion that raises ∆ does exist for a red-detuned drive (ordinary perturbation theory gives +4|V|²∆/(∆² − ħ²Ω²)), but an expansion in 1/Ω with ħΩ < ∆ reverses its sign; its validity condition is not met [C-005]. So the "about 70%" agreement of the analytic curve (Supp. Fig. 13) does not follow from what is printed. This review did not rerun the cluster calculation. It does not affect the many-body Floquet result (F-04). **To resolve:** tabulate the renormalized parameters at one fluence, and correct the note or replace it with a red-detuned expansion.

#### I-5: The route to Hamiltonian engineering is suggested, not demonstrated (G-01)

This conclusion depends on I-1 and I-2. What the data show is a transient photo-induced change of a Cu–O CT excitation; dressing is one explanation, supported by a model. **To resolve:** the tests under I-1 and I-2.

## 4. Minor and cosmetic points

- At the stated 24 K only the x = 0.15 film is below its Tc (34 K); the x = 0.08 (7 K) and x = 0.25 (22 K) films are not superconducting then (A-02).
- No heating estimate is given for MHz pumping; one 10 mJ/cm² pulse is estimated to raise a bulk crystal of a related cuprate by about 100 K [C-001] (A-03).
- Fitted time widths, time zeros and decay times are not reported (A-04); alternative peak models are mentioned without results (A-05).
- Broadening of both XAS peaks is not quantified (B-01). RIXS removes final-state core-hole broadening but not the dependence on the intermediate state (B-05).
- The sign comparison with equilibrium doping excludes behaviour like added Sr holes. A photo-excited state also holds electron–hole pairs at unchanged total charge, whose effect on this feature is neither measured nor calculated (E-03; the wider question is I-1).
- The energy-gain comparison is to a Cu L3, 400 nm, mainly magnetic signal (C-03).
- Plasmon softening is not resolved at x = 0.08 (C-05). The detailed-balance factor is removed only after t0, which may affect the size of the fitted softening (C-06).
- The explanation of the equilibrium doping trend is asserted (D-09). 72 meV over 2.18 eV is 3.3%, against the quoted 3.5% (D-04, not a finding within errors).
- The simulated CT exciton is at about 2.55 eV, not "around 2 eV" (F-03).
- Supp. Eq. (27) has a +24tpd²tpp term that Eqs. (21)–(23) give with a minus sign (F-07).
- The cited 800 nm superconducting-like response was preferential for out-of-plane pump polarization; here the pump is in plane (G-03).
- The data statement names a Zenodo deposit without an identifier.

## 6. References

Eleven sources were opened, one (Uchida 1991) as an abstract only and the others as arXiv copies. The plasmon assignment, the model parameters, the UHB and ZRS behaviour and the superconductivity background are supported. Jost et al. and the high-frequency expansion support their use only in part (different regime). Uchida et al. support the 2 eV scale and also report optical weight moving below it on doping. Details are in `04_references/`.

## 7. Methods

The instrument use, the use of XAS to correct timing drift, and the fluence and doping series are sound. Gaps: no incident-energy check, no heating estimate, unreported time-fit parameters, no peak-model systematics, drive amplitude not disclosed, code on request only.

## 8. What would settle the open questions

1. Incident-energy dependence of the CT feature, pump on and off.
2. Pump photon energy or polarization dependence, or higher time resolution, to isolate a field-following part.
3. The fitted time parameters and shifts under alternative peak models.
4. The A0–fluence mapping, renormalized parameter table and code.
5. A film-temperature estimate or repetition-rate test.

Items 1 and 2 would resolve most of the Major findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-06: the plasmon softens and broadens | established |
| D-01: CT peak hardens by 72(5) meV | established |
| D-02: the CT energy scale increases | established in part |
| D-06: the increase grows with doping | established |
| D-07: opposite to equilibrium doping | established |
| D-08: light reshapes the role of oxygen states | established in part |
| E-01: coherent, reversible control | established in part (transient and reversible; coherence not shown) |
| F-01: simulations reproduce the hardening | established (sign and trend; magnitude about 70%) |
| F-04: dressing leads the simulated response | established |
| G-01: a key route for Hamiltonian engineering | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | film series | 1 | Supported |  | High |
| A-02 | "superconducting and overdoped metallic regimes" | 2 | Partially Supported | Minor | High |
| A-03 | sample temperature | 2 | Unsupported | Minor | Medium |
| A-04 | time resolution consistent with data | 1 | Unsupported | Minor | High |
| A-05 | robustness to peak model | 1 | Unsupported | Minor | High |
| B-01 | pre-edge broadening | 2 | Partially Supported | Minor | Medium |
| B-02 | ZRS unchanged at low doping | 1 | Supported |  | High |
| B-03 | UHB softening at x = 0.08 | 2 | Supported |  | Medium |
| B-04 | ZRS suppression and hardening at high doping | 2 | Supported |  | High |
| B-05 | RIXS avoids core-hole effects | 2 | Partially Supported | Minor | Medium |
| C-01 | 0.5 eV feature as acoustic plasmon | 1 | Supported |  | High |
| C-02 | plasmon becomes heavily damped | 2 | Supported |  | High |
| C-03 | energy-gain shoulder, reminiscent of electron-doped results | 2 | Partially Supported | Minor | Medium |
| C-04 | plasmon softening linear in fluence | 2 | Supported |  | Medium |
| C-05 | plasmon softens at all dopings | 2 | Partially Supported | Minor | High |
| C-06 | plasmon softens and broadens | 2 | Supported |  | Medium |
| D-01 | 72(5) meV shift of the CT peak | 2 | Supported |  | Medium |
| D-02 | "increases the charge-transfer energy scale" | 2 | Partially Supported | Major | Medium |
| D-03 | onset within about 100 fs | 1 | Supported |  | High |
| D-04 | 3.5% renormalization | 1 | Supported |  | High |
| D-05 | CT shift grows with fluence | 2 | Supported |  | High |
| D-06 | CT shift grows with doping | 2 | Supported |  | Medium |
| D-07 | opposite to equilibrium hole doping | 2 | Supported |  | High |
| D-08 | light reshapes the role of oxygen states | 3 | Partially Supported | Major | Medium |
| D-09 | why the equilibrium exciton softens | 2 | Unsupported | Minor | Medium |
| E-01 | "coherent, reversible control" | 3 | Partially Supported | Major | High |
| E-02 | slow tail ascribed to populations | 2 | Supported |  | Medium |
| E-03 | photo-doping excluded by sign | 2 | Partially Supported | Minor | Medium |
| E-04 | reduced Ud would soften the exciton | 2 | Supported |  | Medium |
| E-05 | virtual-state sum causes the observed increase | 3 | Unsupported | Major | Medium |
| F-01 | simulation reproduces the hardening | 2 | Supported |  | Medium |
| F-02 | "without ad hoc parameters" | 2 | Cannot Evaluate | Major | High |
| F-03 | simulated CT exciton around 2 eV | 1 | Partially Supported | Minor | High |
| F-04 | optical dressing leads the simulated response | 2 | Supported |  | Medium |
| F-05 | second-order projection gives 70% | 2 | Unsupported | Major | Medium |
| F-06 | level repulsion in the second-order expansion raises ∆ | 2 | Contradicted | Major | High |
| F-07 | Eq. (27) as printed | 2 | Contradicted | Minor | High |
| G-01 | a key route to Hamiltonian engineering in correlated materials | 3 | Partially Supported | Major | Medium |
| G-02 | hardening would suppress superconductivity | 2 | Supported |  | Medium |
| G-03 | 800 nm induced superconducting-like response | 1 | Supported |  | High |
| G-04 | CT energy is central | 1 | Supported |  | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Baykusheva et al., doi:10.1103/physrevx.12.011013 | full_text | corrected |
| C-002 | Jost et al., doi:10.1103/2h9x-8tjk | full_text | confirmed |
| C-003 | Uchida et al., doi:10.1103/PhysRevB.43.7942 | abstract | corrected |
| C-004 | Chen et al., doi:10.1103/PhysRevB.87.165144 | full_text | confirmed |
| C-005 | Eckardt and Anisimovas, doi:10.1088/1367-2630/17/9/093039 | full_text | confirmed |
| C-006 | Hepting et al., doi:10.1103/PhysRevB.107.214516 | full_text | confirmed |
| C-007 | Nag et al., doi:10.1103/physrevlett.125.257002 | full_text | confirmed |
| C-008 | Nicoletti et al., doi:10.1103/physrevb.90.100503 | full_text | confirmed |
| C-009 | Weber et al., doi:10.1209/0295-5075/100/37001 | full_text | confirmed |
| C-010 | Rybicki et al., doi:10.1038/ncomms11413 | full_text | confirmed |
| C-011 | O'Mahony et al., doi:10.1073/pnas.2207449119 | full_text | confirmed |

## Appendix C: Limits of this review

- The cluster and Floquet calculations were not rerun; the findings on Supp. Note 5 rest on its printed formulas.
- Published versions of the arXiv-read sources were not opened; Uchida et al. was read as an abstract only.
- Record checks were not completed for references [4], [46] and [54]; none carries a claim.
- The raw data deposit was not opened.
- Values were read from plots; reading uncertainties are about ±5 meV on the shift panels and ±0.03–0.05 eV on peak positions.
- The heating and field-amplitude numbers are this review's estimates and depend on the stated assumptions.
