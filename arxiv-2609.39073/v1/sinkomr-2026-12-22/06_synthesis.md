# Review of "Operando Charge Carrier Dynamics by Intensity-Modulated Photoluminescence: From Perovskite Thin Films to Solar Cells"

| | |
|---|---|
| Paper | arXiv:2609.39073v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper applies intensity-modulated PL spectroscopy (IMPLS) to FAPbI3 films, transport-layer bilayers and solar cells. The film measurements and the bilayer transfer function hold up, including the warning that a single spectral peak need not be a recombination lifetime. The device-level conclusions are weaker than stated. The "upper limits" of 200 and 750 ns reproduce from the paper's equations, but they count only absorber carriers and are not the observable IMPLS measures. The device lifetime depends on a circuit model whose own prediction, shared poles for IMPLS and IMVS, fails for the fast pole and, in the control cell near one sun, for the slow one too. Of 41 claims: 20 Supported, 17 Partially Supported, 1 Unsupported, 1 Contradicted, 2 Cannot Evaluate. No finding is Critical.

**In plain language.** The authors shine flickering light on a solar-cell material and watch how its glow follows, to work out how long electric charges survive. This works convincingly on the bare material. For complete layered devices the numbers depend on a simplified model that has not been checked independently. Treat the device lifetimes as estimates.

## 2. What the paper establishes

- Thin films give single-pole spectra over wide intensity ranges, with recombination order near 1.2 (control) and 1.3-2 (OAI) (B-01, B-02); the lifetimes agree with a steady-state PL estimate within about 2.5 (B-05, B-06).
- OAI raises device Voc and efficiency across 11 and 24 cells (B-03) and film PLQY (B-04).
- Bilayers show two time constants (C-01). The two-pole, one-zero transfer function is correct (C-02), and pole-zero cancellation can hide a time constant (C-03).
- Within the 0D model, interface recombination must be second order to follow the data (C-08).
- The transfer function separates transfer time from interface recombination within the 0D model (E-01).
- The circuit algebra mapping three frequencies to three times is correct (A-05).
- The variation of lifetime with injection (A-06), measurement at a set illumination (A-01, A-07), the arithmetic on device values (D-06, D-07, D-09), applicability across the processing chain (E-02) and the cited IMVS limitation (E-04) stand.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The predicted device limits are not the measured quantity (D-01)

Re-solving eqs. (S50)-(S56) with Table 1 gives 202 and 751 ns, matching the paper. In that solution p is far below n and most charge is in the transport layers, which (n+p)/2G leaves out (1.7 and 3.3 µs if counted). The slowest small-signal mode of the same model is 0.63 and 1.2 µs. The control limit varies from 383 to 166 ns over 0.1-2 suns while the measured control value is flat, and halving or doubling the HTL interface kint gives 323 or 126 ns (about 420 to 90 ns over the range plotted in Fig. S11). So "190 ns, just below 200 ns" is not a test (D-02, minor). Resolution: predict the full-stack spectra and analyse them as the data were analysed, with uncertainty bands (05_methods, Topic 4).

#### I-2: The device lifetime rests on an untested circuit model (A-04, D-03, D-05)

IMPLS and IMVS were measured simultaneously and the circuit model requires them to share both poles. For the treated cell the slow pole agrees except at the lowest intensities and the fast one differs by about 1.5-2 times (Fig. 4c). For the control (S16a) the fast one differs by up to nearly 3 times, and above about 0.7 suns, one sun included, neither pole matches: the two IMVS constants merge near 0.2-0.25 µs. The paper mentions only the fast-pole deviation. A flexible two-pole fit to IMPLS does not test the assumptions, two of which the paper says are not strictly valid. No independent device lifetime is shown. Resolution: test the measured IMPLS/IMVS ratio against eq. (S66) and add an independent lifetime.

#### I-3: The cabling explanation for the disagreement is not shown (D-04)

Stray capacitance belongs to the circuit that both signals observe, so it cannot by itself give them different poles; a readout delay could, but references were measured and no cable test is shown. Resolution: repeat with short cables.

#### I-4: One bilayer interface coefficient is weakly constrained (C-05)

For untreated FAPbI3/spiro, the fit cost rises only about 35-55 % over a tenfold range of kint (Fig. S11), and this value drives the control-device limit. It still has a minimum, so transfer and recombination are separated; the claim that it is well constrained holds for the SnO2 and OAI/spiro stacks. Resolution: noise-based confidence intervals and an independent energy offset.

## 4. Minor and cosmetic points

- A-03: plotted data reach about 11 MHz (7e7 rad/s); the axis is labelled ω [Hz] while S19 quotes f to 50 MHz.
- C-12: the electrostatic term matters from about 0.1-0.3 suns, not "above 1 sun" (Fig. S14). Verdict: Contradicted.
- C-06, C-07: kbulk and dE are constrained for the SnO2 stack, contrary to the general wording.
- C-04: model adequacy is shown from 0.1 suns up.
- C-09, C-10: the 10 ns transfer time is extrapolated above the data; diffusion limitation assumes a mobility.
- C-11: a 7.5-fold lower fitted kint is largely offset by the larger fitted dE.
- D-08: the measured control J-V lies outside the control statistics unless fwd/bwd labels are swapped.
- D-02: the device and predicted values are close as point estimates; this is not a test.
- D-10, D-11, B-07: add caveats on trap assignment, "same injection level" and "reliably".
- A-02, C-13: could not be fully evaluated from the sources read.

## 6. References

All 54 main-text records match. [18], [8] and [43] support their use; [25] and [50] support in part. [28], [21], [40], [51] and [53] could not be read; [9], [24] and the remaining references were checked for record only.

## 7. Methods

Acquisition with small modulation and reference correction, parameter profiling, model-variant fits and device statistics are sound practice. Gaps: no uncertainties on any lifetime or parameter, unstated IMPLS replication, unquantified ss-PL sensitivity, the device limit's definition, and an untested circuit model.

## 8. What would settle the open questions

1. Simulate full-stack IMPLS and IMVS from the three-layer model and apply eqs. (9)-(11) to the result (smallest set for I-1, with 2).
2. Test the measured IMPLS/IMVS ratio against 1 + iw*tau_elec, with short cables.
3. An independent device lifetime at matched Voc.
4. Noise-weighted confidence intervals; temperature-dependent IMPLS.
5. Repeat on more than one sample and archive all spectra.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: same two frequencies as IMVS plus a third | established in part |
| A-06: lifetime varies with injection | established |
| A-07: lifetime at a set injection level | established |
| B-05: films agree with ss-PL | established |
| C-03: a single peak can mislead | established |
| D-01: upper limits for device lifetimes | established in part |
| D-05: IMPLS measures device lifetime | established in part |
| E-01: transfer and recombination disentangled | established |
| E-04: IMVS often fails | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | small-signal method at a working point | 2 | Supported | none | Medium |
| A-02 | prior perovskite IMPLS work | 1 | Cannot Evaluate | Minor | Low |
| A-03 | frequency range shown | 1 | Partially Supported | Minor | Medium |
| A-04 | two shared frequencies and a third | 2 | Partially Supported | Major | High |
| A-05 | circuit mapping of three unknowns | 1 | Supported | none | High |
| A-06 | lifetime depends on injection | 1 | Supported | none | Medium |
| A-07 | lifetime at a set injection level | 2 | Supported | none | Medium |
| B-01 | single-pole fits for films | 1 | Supported | none | High |
| B-02 | recombination orders | 2 | Supported | none | High |
| B-03 | OAI improves devices | 1 | Supported | none | High |
| B-04 | PLQY rises with OAI | 1 | Supported | none | Medium |
| B-05 | films agree with steady-state PL | 2 | Supported | none | Medium |
| B-06 | size of the deviation | 1 | Supported | none | High |
| B-07 | film lifetime is reliable | 2 | Partially Supported | Minor | Medium |
| C-01 | two time constants in bilayers | 1 | Supported | none | High |
| C-02 | transfer function for a bilayer | 1 | Supported | none | High |
| C-03 | single peak can mislead | 2 | Supported | none | High |
| C-04 | kinetic model adequate | 2 | Partially Supported | Minor | Medium |
| C-05 | kint and transfer time constrained | 2 | Partially Supported | Major | High |
| C-06 | bulk rates undetermined | 1 | Partially Supported | Minor | High |
| C-07 | energy offset needs temperature data | 1 | Partially Supported | Minor | High |
| C-08 | second-order interface recombination needed | 2 | Supported | none | High |
| C-09 | transfer times | 2 | Partially Supported | Minor | Medium |
| C-10 | transfer limited by diffusion | 2 | Partially Supported | Minor | Medium |
| C-11 | OAI lowers interface coefficient | 2 | Partially Supported | Minor | Medium |
| C-12 | electrostatic term above one sun | 2 | Contradicted | Minor | High |
| C-13 | agreement with literature transfer rates | 1 | Cannot Evaluate | Minor | Low |
| D-01 | upper limits for device lifetimes | 2 | Partially Supported | Major | High |
| D-02 | device value matches the limit | 2 | Partially Supported | Minor | Medium |
| D-03 | circuit model describes data | 2 | Partially Supported | Major | Medium |
| D-04 | fast constant blamed on cabling | 2 | Unsupported | Major | Medium |
| D-05 | IMPLS measures the device lifetime | 2 | Partially Supported | Major | Medium |
| D-06 | OAI cell lifetime values | 2 | Supported | none | Medium |
| D-07 | control lifetime flat | 2 | Supported | none | Medium |
| D-08 | lifetime gain matches PL gain | 2 | Partially Supported | Minor | Medium |
| D-09 | lifetime cannot explain voltage gain | 2 | Supported | none | High |
| D-10 | recombination via deep traps | 2 | Partially Supported | Minor | Medium |
| D-11 | comparison with thin films | 2 | Partially Supported | Minor | Medium |
| E-01 | transfer and recombination separated | 2 | Supported | none | Medium |
| E-02 | tool for the processing chain | 2 | Supported | none | Medium |
| E-04 | IMVS often fails | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ravishankar et al. 2023 | full_text | confirmed |
| C-002 | Gillespie et al. 2025 | full_text | confirmed |
| C-003 | Krückemeier et al. 2021 | full_text | confirmed |
| C-004 | Caselli and Savenije 2022 | full_text | confirmed |
| C-005 | Butler-Caddle et al. 2024 | full_text | confirmed |
| C-006 | paper's ref. 9 | metadata | unverified |
| C-007 | paper's ref. 19 | metadata | unverified |
| C-008 | paper's ref. 20 | metadata | unverified |
| C-009 | paper's ref. 21 | metadata | unverified |
| C-010 | paper's ref. 24 | metadata | unverified |
| C-011 | paper's ref. 28 | metadata | unverified |
| C-012 | paper's ref. 40 | metadata | unverified |
| C-013 | paper's ref. 48 | metadata | unverified |
| C-014 | paper's ref. 51 | metadata | unverified |
| C-015 | paper's ref. 53 | metadata | unverified |

## Appendix C: Limits of this review

- Several cited works were not read (see section 6). A-02 and C-13 depend on them.
- The fit code repository was not opened; the bilayer fits were not repeated, only the device solution and derivations.
- Plot values carry about 10 % reading error; n_phi was read from Figs. S10-S12; the value of G at one sun is assumed.
- Raw spectra were not available to this review.
