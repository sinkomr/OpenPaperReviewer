# Review of "Limits from nonlinear loss of spin-orbit-torque control of magnon transport"

| | |
|---|---|
| Paper | arXiv:2610.23763v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures magnon transport in Pt/Li-Al ferrite devices with a dc gate, maps magnons by Brillouin light scattering (BLS), and concludes that nonlinear damping from auto-oscillations limits gate control. The gate response does rise, level off and fall, BLS shows a lower-frequency signal confined to the gate, and the signal 1 um away falls at high current. The causal account is not established. The auto-oscillation-like mode appears near 0.65 mA, the transport signal levels off only near 0.85 mA and falls above 1.10 mA, beyond the BLS range, and the propagating BLS signal falls while transport still rises or stays flat. Joule heating is not addressed, and the simulation shows that a hand-set damping term can give a turnover, not that it must.

**In plain language.** The authors use an electric current to boost a magnetic signal and find that past a point more current makes it weaker. That part is seen. Their explanation for why is not yet shown: the two events they link do not line up well in current, and they have not ruled out simple heating as part of the cause.

**How to read statements below.** [Paper] means read from the paper's text or figures. [Established] means reported in a source opened in this review. [Calculation] states its assumptions. [Speculation] marks possibilities neither the paper nor this review has shown.

## 2. What the paper establishes

- The source-drain signal has the expected angular dependence and grows about linearly with source current (A-02, A-03).
- A current-odd gate modulation that reverses with magnetization (B-01), and a nonmonotonic response with a maximum of about 66-68 % (B-02).
- A lower-frequency signal under the gate, not detected 1 um away, moving down in frequency with current (C-03, C-05).
- A propagating-magnon BLS signal that peaks near 0.75 mA and falls by about 40 % in area by 1.0 mA (C-08).
- A constant-damping simulation that gives no turnover (D-01).

Pairing transport with spatially resolved BLS is a suitable design for the question.

## 3. Main problems

### 3.1 Critical

#### I-1: Attribution of the limit to nonlinear damping (E-01, E-02, E-03)

No measurement separates nonlinear damping from other limits. The paper's reply is that the signal falls, which saturation of spin injection alone would not do; that shows something more acts, not what it is.

- [Paper, values read from Fig. 2b] The gate response has a current-even part: about 0.33-0.67 uV at 0.8 mA (12-24 % of the zero-current signal, depending on the angle read).
- [Speculation] Joule heating may contribute to the turnover; the paper does not treat it. The even part is compatible with heating but does not prove it, since a response nonlinear in spin-orbit torque alone also has one.
- [Calculation, assumed Pt resistivity 30-60 uOhm cm and substrate conductivity 15-25 W/mK] Gate heating is about 20-65 K at 1 mA.
- [Established] In extended YIG films, transport saturates by magnon-magnon scattering and collapses when heating approaches the Curie temperature [C-008]; that needs far more heating than estimated here. Nonlinear damping under strong spin-orbit torque is known in other devices [C-005][C-006].

So the proposed mechanism may well act here (an inference of this review); it has not been shown to set the limit. The simulation is addressed in I-3.

### 3.2 Major

#### I-2: The turnover and the auto-oscillation onset do not line up well (C-12, C-09, B-04)

[Paper] The AO amplitude appears at 0.65 mA and peaks at 0.775-0.85 mA (Fig. 3c). Transport is still rising steeply at 0.65 mA, levels off at about 0.85 mA and falls above 1.10 mA (Fig. 2c). Saturation therefore sets in near the AO intensity maximum, not at its emergence, and no BLS data exist where the signal falls. From 0.75 to 1.0 mA the propagating BLS amplitude falls 43 % while transport rises from 52 % to 66-68 %, so the two do not mirror each other. The text gives the transport maximum as 51 % at 0.7 mA; Figs. 2b and 2c exceed that. The authors might say the BLS structure has a different current scale (another structure, laser heating); the paper does not say so, and then the coincidence is unmeasured. Resolution: BLS and nonlocal voltage on one device to 1.25 mA.

#### I-3: The simulation supports less than stated (D-06)

Only two damping laws were run. The added term depends on current, not amplitude, with its threshold and coefficient chosen. It gives about 13 % gain (points up to 17 %) near 0.83 mA against 66-68 % on a plateau at 0.85-1.10 mA measured. [Calculation, assuming the compensation current is proportional to α, Eq. 1 applies where compensation would occur, and the constant-α onset in Fig. 4a is the threshold at α0] the raised damping keeps the threshold above the applied current at every current, so the run that "reproduces" the turnover would never reach auto-oscillation. The paper shows no under-gate simulated spectrum to check this. Its amplitudes are about 1e5 times below the constant-damping run and no noise floor is given. Resolution: publish inputs, noise floor and under-gate spectra; test amplitude-dependent damping and a temperature-reduced magnetization.

#### I-4: What the BLS data show about the auto-oscillation and its damping (C-02, C-07, C-11)

[Paper] The gate-localized signal is real, but no reverse-polarity or threshold analysis identifies it as an SOT-driven auto-oscillation. Linewidth growth alone does not identify nonlinear damping: [Speculation] heating gradients or several modes could also broaden lines. That gate energy is diverted into the mode is not measured; the propagating amplitude still grows 45 % after the mode first appears, although it falls once the mode is strong.

#### I-5: The turnover attributed in the results to nonlinear processes (B-05)

The inference rests on Fig. 2c alone, with heating not separated; see I-1.

## 4. Minor and cosmetic points

- B-03: low-current slope is about 49 %/mA, not 71 %/mA.
- C-10: the AO line is narrower than the propagating line from 0.70 to 0.75 mA.
- C-06: AO peak height falls above 0.8 mA but height times width does not.
- C-04: redshift is not separated from heating (refs 9 and 37 not verified, C-010, C-011).
- D-02: the simulated and BLS curves agree only qualitatively. D-03: the rejected linear-damping runs are not shown. D-04: quoted 0.9 mA against a fitted maximum near 0.83 mA. D-05: Eq. 1 has no amplitude dependence.
- E-04: refs 7 and 8 report enhancements of about 100 times and up to 6 times, not 2 [C-001][C-002].
- A-01: no thickness, damping or magnetization given for the films.
- B-06: γ = 180 deg is called parallel although γ is defined so that this is antiparallel.
- The frequency redshift is cited to Fig. 3(c), which has no frequency. Ref. 6 is Phys. Rev. Lett. 120, 097702, not Phys. Rev. B 93, 020403 [C-007].

## 5. Concerns raised at intake

None (standard review).

## 6. References

Refs 7 and 8 do not support the factor of two. Refs 38 and 39 support the existence of nonlinear damping in other systems, not its identification from this linewidth. Ref. 19 supports auto-oscillation in a related composition, with onset near 1.1e12 A/m^2 and damping 4.2e-3 under Pt [C-003], against α0 = 0.0015 used here. Ref. 6 was read as an abstract [C-007]. Work not cited that bears on the question: [C-008].

## 7. Methods

Source-side transport checks and the two-position BLS comparison are sound. Gaps: no odd/even decomposition or temperature measurement [C-004]; one device, no error bars in transport; fit function and instrument width not stated; simulation parameters incomplete; no data statement; the cited supplement is absent.

## 8. What would settle the open questions

1. BLS and nonlocal voltage on one device, same current axis, to 1.25 mA. (minimum set)
2. Both gate polarities, odd/even decomposition, gate temperature from Pt resistance, pulsed gate current. (minimum set)
3. A test that changes the auto-oscillation at fixed heating (field angle, gate width) and tracks the turnover. (minimum set)
4. Inverse BLS intensity and linewidth against current; reverse polarity.
5. Simulations with M_s(T) and amplitude-dependent damping, with full inputs.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: nonmonotonic gate response | established |
| C-12: turnover coincides with AO emergence | established in part (saturation follows emergence; the decrease is outside the BLS range) |
| C-02: SOT-driven AO localized beneath gate | established in part |
| C-03: frequency redshifts with current | established |
| C-08: propagating magnons suppressed | established |
| D-06: simulations reproduce it only with added damping | established in part |
| E-01: nonlinear losses, not injection saturation | not established |
| E-02: SOT compensation limited by nonlinear damping | not established |
| E-03: fundamental bottleneck | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Low-damping LAFO films | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | Angular dependence | 1 | Supported | none | High |
| A-03 | Linearity with source current | 1 | Supported | none | Medium |
| B-01 | Polarity of the gate effect | 1 | Supported | none | High |
| B-02 | Nonmonotonic gate response | 2 | Supported | none | Medium |
| B-03 | Low-current gate efficiency | 1 | Contradicted | Minor | High |
| B-04 | Maximum modulation and its current | 2 | Contradicted | Major | High |
| B-05 | Turnover attributed to nonlinear damping | 2 | Unsupported | Major | Medium |
| B-06 | Meaning of γ = 180° | 1 | Contradicted | Cosmetic | Medium |
| C-01 | Mode near 7 GHz | 1 | Supported | none | Medium |
| C-02 | SOT-driven auto-oscillation under the gate | 2 | Partially Supported | Major | Medium |
| C-03 | Frequency redshift | 2 | Supported | none | Medium |
| C-04 | Redshift as nonlinear signature | 2 | Partially Supported | Minor | Medium |
| C-05 | Localization | 1 | Supported | none | Medium |
| C-06 | AO intensity and linewidth | 1 | Partially Supported | Minor | Medium |
| C-07 | Broadening as nonlinear damping | 2 | Unsupported | Major | Medium |
| C-08 | Propagating magnons fall at high current | 2 | Supported | none | High |
| C-09 | BLS turnover mirrors transport | 2 | Contradicted | Major | High |
| C-10 | Linewidth comparison | 1 | Contradicted | Minor | High |
| C-11 | Gate stops helping once the AO forms | 3 | Unsupported | Major | Medium |
| C-12 | Turnover coincides with AO onset | 2 | Partially Supported | Major | Medium |
| D-01 | Constant damping run | 1 | Supported | none | High |
| D-02 | Current-dependent damping reproduces BLS | 2 | Partially Supported | Minor | Medium |
| D-03 | Linear term rejected | 1 | Cannot Evaluate | Minor | High |
| D-04 | Simulated nonlocal turnover | 1 | Partially Supported | Minor | Medium |
| D-05 | Eq. 1 described as amplitude-dependent | 1 | Unsupported | Minor | High |
| D-06 | Response reproduced only with the added damping | 2 | Partially Supported | Major | Medium |
| E-01 | Nonlinear loss, not spin-injection saturation | 3 | Unsupported | Critical | Medium |
| E-02 | SOT compensation limited by nonlinear damping from auto-oscillations | 3 | Unsupported | Critical | Medium |
| E-03 | Fundamental bottleneck | 3 | Unsupported | Critical | High |
| E-04 | Earlier YIG enhancement | 1 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. Wimmer et al., Spin transport in a magnetic insulator with zero effective damping, arXiv:1812.01334 (2018); Phys. Rev. Lett. 123, 257201 (2019) | full_text | confirmed |
| C-002 | J. Gückelhorn et al., Magnon transport in Y3Fe5O12/Pt nanostructures with reduced effective magnetization, Phys. Rev. B 104, L180410 (2021) | full_text | confirmed |
| C-003 | H. Ren et al., Electrical Detection of Spin-Hall-Induced Auto-oscillations in Lithium Aluminate Ferrite Thin Films, Nano Lett. 25, 6399 (2025) | full_text | confirmed |
| C-004 | J. Gückelhorn et al., Quantitative comparison of magnon transport experiments in three-terminal YIG/Pt nanostructures acquired via dc and ac detection techniques, arXiv:2008.01416 (2020) | full_text | confirmed |
| C-005 | B. Divinskiy et al., Controlled nonlinear magnetic damping in spin-Hall nano-devices, Nat. Commun. 10, 5211 (2019) | full_text | confirmed |
| C-006 | I. Lee et al., Origin of Nonlinear Damping due to Mode Coupling in Auto-Oscillatory Modes Strongly Driven by Spin-Orbit Torque, Phys. Rev. Applied 17, 064047 (2022) | full_text | confirmed |
| C-007 | L. J. Cornelissen, J. Liu, B. J. van Wees, R. A. Duine, Spin-Current-Controlled Modulation of the Magnon Spin Conductance in a Three-Terminal Magnon Transistor, Phys. Rev. Lett. 120, 097702 (2018) | abstract | confirmed |
| C-008 | R. Kohno et al., Nonlocal magnon transconductance in extended magnetic insulating films. I: spin diode effect, arXiv:2210.08304 (2022) | full_text | corrected |
| C-009 | A. Vansteenkiste et al., The design and verification of MuMax3, AIP Adv. 4, 107133 (2014) | full_text | confirmed |
| C-010 | H. Fulara et al., Sci. Adv. 5, eaax8467 (2019) | metadata | unverified |
| C-011 | A. Slavin and V. Tiberkevich, IEEE Trans. Magn. 45, 1875 (2009) | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Information Section II was not available. No raw data.
- Values read from figures carry the reading uncertainties given in 00_extraction.md.
- The heating estimate uses assumed Pt resistivity and substrate conductivity.
- The compensation-current argument in I-3 assumes proportionality to damping and reads the onset from a plot.
- Refs 9 and 37 [C-010][C-011] were not verified; refs 10, 35 and 36 were checked as records only. No verdict rests on them.
