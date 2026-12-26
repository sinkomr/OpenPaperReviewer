# Review of "Origins of microwave losses in superconducting circuits made with silicon-on-insulator substrates"

| | |
|---|---|
| Paper | arXiv:2607.29154v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code (Claude Agent SDK) 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares TiN coplanar-waveguide resonators on high-resistivity bulk Si and three silicon-on-insulator (SOI) wafers from 25 to 500 mK. The measured ranking holds: trap-rich SOI (single-photon Qi ≈ 2.2–2.7e4) is about 6 times better than standard-resistivity SOI and 20 times better than high-resistivity SOI. That parasitic surface conduction dominates the high-resistivity case, and that trap layers suppress it, is well supported. Two mechanism assignments are stronger than the evidence. "Limited by SiO2 dielectric loss" rests on one simulated number matched to a literature loss tangent. "Standard SOI is limited by the doped Si" is called tentative in the discussion but stated as fact in the conclusion, and the step that rules out surface conduction there compares oxide-charge densities that are simply the simulation's two thresholds. Separately, the cited boron-acceptor study implies a Qi a few times the measured one, not over ten times. The authors' public data also disagree with several secondary statements.

**In plain language.** The authors tested which kind of silicon wafer wastes the least microwave energy when very cold. Their ranking of the wafers is convincing. Their explanation of why the best and middle wafers still lose energy is plausible but not yet demonstrated.

## 2. What the paper establishes

- The substrate ranking, with large margins, on one device per wafer (B-01, B-05, E-01, E-08).
- A trap-rich layer removes most of the loss of high-resistivity SOI; with the simulation and the non-TLS power and frequency behaviour this supports parasitic surface conduction there (E-02, E-03, B-09, B-10, D-01, D-02, D-04).
- HR bulk behaves as a TLS-limited resonator, and the Table II power fits reproduce from the deposited data (B-04, B-06, C-01).
- Trap-rich loss has a second, temperature-activated channel beyond TLS and quasiparticles (C-04, C-05).
- Data, notebook and simulation tables are public.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The mechanism in standard-resistivity SOI is not established (E-05, D-05)

*Established from the paper.* Sec. V.C says "tentatively … possibly due to the doping". The conclusion says standard SOI is "limited by losses in the doped Si substrate". Sec. V.A instead attributes the lower Qi of both non-trap-rich SOI wafers to a surface conduction layer.

*Calculation (from the deposited simulation table).* The argument against a surface layer is that the fitted effective resistivities (33 and 10 kΩ·cm) imply oxide-charge densities a factor of 20 apart. In the model, resistivity steps over seven or more decades within a few per cent of charge density for standard SOI (and within a factor of 1.5 for HR SOI), so the match returns the two thresholds, about 1.2e11 and 6e9 cm⁻², which are set by doping (Q_dep ∝ √N). It needs each wafer to sit just at its own threshold, including HR SOI, and does not examine both wafers being well above it with different sheet resistances. Neither density was measured (panel c). The differing power and temperature behaviour does not settle this, since the paper itself ties the HR bell shapes to low doping.

*Established from a source.* Sec. V.C also sets aside boron-acceptor TLS loss, partly because it would give Qi more than ten times higher (E-06, Minor). Zhang et al. [C-001] (arXiv version) show about 1–1.5e4 at 7.4e14 cm⁻³ and 3e3 at 2.5e15 cm⁻³; with the field fraction of an SOI handle (reviewer's electrostatic estimate) the expected Qi is about 0.8–1.8e4, 2 to 4.5 times the measured 4000. The paper's temperature argument against a TLS-dominated mechanism still stands, and boron loss would itself be a doped-Si loss, so this does not count against the conclusion; it leaves a channel the paper dismissed as possibly contributing.

*Speculation.* The weak power dependence (+21 %) does not look like boron TLS alone. A refit gives a constant loss 1/4650 plus a saturable 1/2e4, the latter close to the trap-rich value. A reading is BOX TLS plus a non-saturating conduction or dopant channel. Assumption: the BOX term carries over despite the thinner standard BOX. It would be falsified if a 10 Ω·cm bulk resonator showed Qi far above 1e4.

![Refits of the standard-SOI data and the simulated effective resistivity](figures/std_soi_reanalysis.png)

*(a), (b) Standard-SOI data with reviewer fits; (c) the deposited simulation with the paper's two fitted resistivities as dashed lines. Redrawn from the data of Messelot et al., doi:10.5281/zenodo.21676679, CC BY 4.0; fits and dashed lines added.*

**Would resolve it:** resonators on 10 Ω·cm bulk Si made the same way; a trap-rich wafer on a standard handle; a measurement of BOX charge.

#### I-2: SiO2 dielectric loss as the trap-rich limit is compatible, not confirmed (E-04)

*Calculation.* Qi = 23000 at tanδ = 3e-4 means a BOX participation of 0.145. The paper does not report or vary it; a 2D electrostatic estimate made in verification gives 0.15, so the simulated number is sound. The agreement still fixes only participation times loss tangent for whichever layer dominates.

*Established.* tanδ = 3.1e-4 for thermal SiO2 below 100 mK is supported [C-002]. The second source given for it, a float-zone silicon study from 10 to 400 K by its abstract [C-003], was not opened in full. The HR bulk control limits metal-related interface loss to about 10 % of the trap-rich loss. The two trap-rich devices differ by 1.2–1.4 times, β is 0.17–0.27, and a second channel is visible from 150–200 mK.

*Speculation.* TLS at the top-Si/BOX or BOX/polysilicon interfaces or in the polysilicon would look the same here.

**Would resolve it:** Qi against gap width or BOX thickness on trap-rich SOI, or with the oxide removed locally. A limit that does not scale with BOX participation would falsify the claim.

## 4. Minor and cosmetic points

- Boron-acceptor loss is expected to give a few times the measured Qi in standard SOI, not over ten times (E-06; see I-1).
- Eq. 2 gives twice the usual intracavity photon number (correct: <n> = Q²P_in/(2π²ħf_r²Q_c)); attenuation not stated (A-05).
- "Cannot be fitted using Eq. 3" is wrong for standard SOI: refit reduced χ² 1.6 (B-07).
- Fig. 3 trap-rich model curves omit Qi,other; "initial increase is well accounted for" does not hold (C-03).
- Δ0/h = 95 GHz is not close to BCS (136 GHz for Tc = 3.7 K); it means about 37 times more quasiparticle loss at 500 mK. Qi,sat was also free in that fit (C-02).
- Activated or hopping forms plus a constant fit the standard-SOI temperature data as well as or better than the exponential (C-07); no support for "50 mK or less" (C-08).
- HR SOI high-power frequency shift has a clear non-monotonic trend (C-09).
- Fig. 4d is a conductivity average, not a resistivity average (D-03). The 20 K profile does not extend 1 µm (D-06); the bell-shape explanation is untested (E-10).
- "Less than 10^3" for HR SOI against data up to 2.1e3 (E-09).
- β as a property of SiO2 is not shown (E-07). The 300 K column of Table III is not measured here (E-11).
- HR bulk Qi,other = 6e6 is an extrapolation (B-03). The two trap-rich couplings agree only to 20–40 % (B-02). The PSC-modulation reading is untested (B-11). Qc range is about 5000–5900 (A-04).
- Qc+ appears as 53000 and 58000. [18] and [27] are the same paper. The simulated HR handle (4800 Ω·cm) differs from the wafer (2000 Ω·cm).

## 6. References

[40] supports the loss-tangent value at millikelvin temperature, not at 4 K. [51] contradicts the use made of it. [2], [35] and [14] support theirs ([14] from the abstract). [50] supports in part. [39], [23] and [22] could not be read well enough to judge.

## 7. Methods

Loss extraction is adequate for the SOI devices and weak for HR bulk at high power. Power calibration has a factor-2 formula error. Table II fits reproduce; the Fig. 3 model curves and two "cannot fit" statements do not hold up. EM simulation inputs are missing. The bulk and trap-rich comparisons are good controls; there is one device per condition. Data availability is good.

## 8. What would settle the open questions

1. Gap-width or BOX-thickness series on trap-rich SOI (I-2).
2. 10 Ω·cm bulk-Si resonators and a BOX-charge measurement (I-1).
3. Several resonators per wafer.
4. Back-gate bias on HR and standard SOI.
5. Corrected notebook (Fig. 3 curves, Eq. 4 argument), photon formula and EM inputs.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: Standard beats HR SOI | established |
| E-02: PSC dominates HR SOI | established |
| E-03: Traps suppress the PSC | established |
| E-04: Trap-rich limited by SiO2 | established in part |
| E-05: Standard SOI limited by doped Si | established in part |
| E-08: Factors of 5 and 20 | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Common process | 1 | Supported | none | Medium |
| A-02 | Kinetic inductance agreement | 1 | Supported | none | Medium |
| A-03 | Kinetic inductance fraction | 1 | Supported | none | High |
| A-04 | Coupling quality factor | 1 | Partially Supported | Cosmetic | High |
| A-05 | Photon-number formula | 1 | Partially Supported | Minor | High |
| B-01 | Ranking of substrates | 1 | Supported | none | High |
| B-02 | Two couplings agree | 1 | Partially Supported | Minor | High |
| B-03 | HR bulk plateau | 1 | Partially Supported | Minor | High |
| B-04 | HR bulk is TLS dominated | 1 | Supported | none | High |
| B-05 | Trap-rich against HR bulk | 1 | Supported | none | High |
| B-06 | TLS model fits trap-rich | 1 | Supported | none | High |
| B-07 | Standard SOI and Eq. 3 | 1 | Contradicted | Minor | High |
| B-08 | Standard SOI weak power dependence | 1 | Supported | none | High |
| B-09 | HR SOI is not TLS-like | 1 | Supported | none | High |
| B-10 | HR SOI frequency shift | 1 | Supported | none | High |
| B-11 | Power modulates the PSC | 2 | Partially Supported | Minor | Medium |
| C-01 | HR bulk temperature rise | 1 | Supported | none | High |
| C-02 | Quasiparticle gap fit | 2 | Partially Supported | Minor | High |
| C-03 | Model accounts for initial rise | 2 | Contradicted | Minor | High |
| C-04 | Second mechanism in trap-rich | 2 | Supported | none | High |
| C-05 | No frequency shift with the decrease | 1 | Supported | none | Medium |
| C-06 | Standard SOI exponential | 1 | Supported | none | High |
| C-07 | Not activated, not VRH | 2 | Partially Supported | Minor | High |
| C-08 | Activation energy below 50 mK | 2 | Unsupported | Minor | High |
| C-09 | HR SOI frequency trend | 1 | Contradicted | Minor | High |
| D-01 | Room-temperature inversion layer | 1 | Supported | none | Medium |
| D-02 | PSC thresholds | 2 | Supported | none | High |
| D-03 | How ρ_eff is computed | 1 | Contradicted | Minor | High |
| D-04 | PSC expected in HR SOI | 2 | Supported | none | Medium |
| D-05 | Inferred densities rule out PSC in standard SOI | 2 | Unsupported | Major | Medium |
| D-06 | PSC extends about 1 µm | 2 | Contradicted | Minor | Medium |
| E-01 | Standard beats HR SOI | 2 | Supported | none | Medium |
| E-02 | PSC dominates HR SOI | 2 | Supported | none | Medium |
| E-03 | Traps suppress the PSC | 1 | Supported | none | High |
| E-04 | Trap-rich limited by SiO2 | 2 | Partially Supported | Major | Medium |
| E-05 | Standard SOI limited by doped Si | 2 | Partially Supported | Major | High |
| E-06 | Boron mechanism gives much higher Q | 2 | Contradicted | Minor | Medium |
| E-07 | SiO2 harder to saturate | 2 | Unsupported | Minor | Medium |
| E-08 | Factors of 5 and 20 | 1 | Supported | none | High |
| E-09 | HR SOI below 1e3 | 1 | Contradicted | Minor | High |
| E-10 | Bell-shape hypothesis | 2 | Unsupported | Minor | Medium |
| E-11 | Room-temperature column of Table III | 1 | Unsupported | Minor | High |
| F-01 | No earlier dedicated study | 2 | Supported | none | Low |
| F-02 | BOX detrimental in HR SOI | 1 | Supported | none | High |
| F-03 | Ready for advanced devices | 1 | Supported | none | Medium |
| F-04 | Release-free perspective | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang et al. 2024 [51] | full_text | confirmed |
| C-002 | O'Connell et al. 2008 [40] | full_text | confirmed |
| C-003 | Krupka et al. 2006 [39] | abstract | confirmed |
| C-004 | Dieterle et al. 2016 [2] | full_text | confirmed |
| C-005 | Wang et al. 2009 [35] | full_text | confirmed |
| C-006 | Champain et al. 2025 [50] | full_text | corrected |
| C-007 | Shen et al. 2024 [14] | abstract | confirmed |
| C-008 | Berlingard et al. 2023 [23] | abstract | confirmed |
| C-009 | Wu et al. 1999 [22] | metadata | unverified |
| C-010 | McRae et al. 2020 [17] | full_text | confirmed |
| C-011 | Messelot et al., data deposit | full_text | confirmed |

## Appendix C: Limits of this review

- Published versions were not opened; [2], [17], [35], [40], [50], [51] were read on arXiv.
- [39], [23], [14] abstract only; [22] record only.
- Raw VNA databases were not refitted; the deposited fit tables were used.
- The EM simulations could not be repeated; Poisson–Schrödinger results were checked only against a depletion estimate and the deposited tables.
- References not on the reading list were not checked.
- The field fractions used for E-04 and E-06 are a static 2D estimate with zero-thickness TiN, not the authors' EM model.
- C-006 (ref. [50]) now carries a different title on arXiv from the one the paper cites.
- The novelty search (F-01) was narrow.
