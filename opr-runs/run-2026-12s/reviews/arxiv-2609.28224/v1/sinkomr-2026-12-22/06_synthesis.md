# Review of "Active control of THz plasmon propagation in a one-dimensional electronic waveguide"

| | |
|---|---|
| Paper | arXiv:2609.28224v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper integrates picosecond photoconductive sources with a split-gate GaAs waveguide and reports gate control of plasmon speed. The central observation holds: gate-sensitive fringes move to later times as the channel is narrowed, and they disappear when the path is depleted. The quantitative layer is much weaker. The velocity formula does not reproduce the measured magnitude with the paper's own numbers, the extracted velocities rest on a borrowed 2D velocity and one assumed reflection cavity, and the "4 ps in the waveguide" duration is that of the launch pulse measured before the contact at room temperature.

**In plain language.** The researchers send very short electrical pulses into a narrow electron channel and show that a gate voltage changes how long they take to get through. That part is convincing. How fast they go, and how short they still are inside the channel, is much less certain.

## 2. What the paper establishes

- Gate voltage changes the plasmon delay in the quasi-1D channel (E-01, C-02), with ridges visible in the 1D regime (C-01, E-05).
- The gate-sensitive signal passes through the 2DEG: derivative processing (B-02), depletion-gate control (B-03), pump-power series (B-04), even/odd excitation (A-04). These controls are well chosen.
- On-chip generation and detection with characterised switches and launch pulses (A-03, A-05, E-03, E-04, B-05), about an order of magnitude shorter than the earlier GHz work cited (E-10).
- The velocity is of order 10^6 m/s and rises by roughly a factor of 2 across 2-10 G0 (narrowed form of D-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The 4 ps duration is not measured in the waveguide (E-02)

4.3 ps is extrapolated for the pulse in the coplanar waveguide before the ohmic contact, on an identical sample at 300 K (p.2, SI II.D). A closely similar circuit saw a 1.5 ps input emerge about 9 ps wide from its 2DEG (C-001). The established statement is that plasmons are launched by an approximately 4 ps pulse. A width measurement after propagation at 4 K would resolve it.

#### I-2: The velocity formula does not give the data (D-01)

With G = 10 G0, W = 300 nm, the stated mobility and a parallel-plate capacitance, v = sqrt(eWG/(m*Cµ)) = 1.2×10^5 m/s, about 14 times below Fig. 4 and below the Fermi velocity. Eq. (9) replaces the sheet conductance neµ by the quantised channel conductance. So the √G behaviour is not derived by this model. A channel-number-based model evaluated numerically would resolve it.

#### I-3: Absolute velocities rest on assumptions without independent test (C-04, D-02, D-03)

The fringe spacing is assigned to one round trip between the left contact and the short/long junction (the main text instead says reflections within the short wire). A cavity within the short wire alone would give v(11 G0) = 1.30 rather than 1.73×10^6 m/s. At equal conductance of the two segments the junction should not reflect in a transmission-line picture, yet fringes persist in configuration (ii). The 2D velocity 1.3×10^7 m/s is not measured here; the opened source gives about 1.1×10^7 on another wafer (C-001), and an earlier study used (1.0 ± 0.2)×10^7 (C-002). The cited values shift the high-G velocity by only 7-11%, but over an illustrative range of 2.6×10^7 to 7×10^6 it runs from 1.43 to 2.27×10^6 m/s. The τ-versus-δ check shares both assumptions and one device setting, so it tests consistency, not the scale (D-05). Low-G values from the 30 µm segment are robust to about 7%. Transit measurements over several lengths and a 2D calibration on this device would resolve this.

#### I-4: The comparison with GHz work does not show a pulse-width effect (E-08)

Different devices, channel numbers and geometries are compared, and pulse width is not varied. The higher channel number of the earlier devices would not by itself explain their lower v/vF, but that does not isolate pulse width.

## 4. Minor and cosmetic points

- A-02: 300 nm width is a nominal estimate; the width varies with gate voltage.
- A-06: Fig. 2a (≈90% reflected) and the caption (75%, an amplitude ratio) differ.
- C-03: δ shown as smooth curves; the same setting gives 15.4 and 16.0 ps.
- D-04: the √G exponent (0.46 from Fig. 4) depends on the assumed 2D velocity (0.39-0.64 over the range above).
- D-06: λF is about 41 nm, not 13 nm.
- E-06, E-12, E-13: extent, few-ps capability and route to flying qubits are stated more strongly than shown.
- E-07: "more than 15 times" holds against 70 ps only (12× against 52 ps); the Fig. 4 inset places this work at 1/3.4 ps.
- D-05: the τ-versus-δ agreement is a consistency test, not an independent one.
- E-09: the screening explanation conflicts with the paper's own gated dispersion (kd ≈ 0.085 at 230 GHz, a change of about 4%, downward); one source cited for 10^7 m/s concerns quantum Hall edge magnetoplasmons (C-006).
- E-11: priority ("first") not established either way.
- E-14: the data accession code is a placeholder.
- Also: reference numbers [1], [11], [13], [15], [17] are each used for two works; Eq. (1) has k in the denominator (B-05); Fig. S17 caption says blue squares but shows circles.

## 6. References

Roussely 2018 and Takada 2025 support their use. Wu 2015 supports the method, and the 2D velocity only in part. Kumada 2011 does not support the sentence on ungated 1D plasmons. Kukushkin 2005 (abstract only) supports linear dispersion but does not settle the velocity value. The Geffroy thesis could not be read.

## 7. Methods

Background rejection and controls are sound (Topic 2). Launch-pulse characterisation is sound for the CPW, not for the 2DEG (Topic 1). Velocity extraction lacks an error budget and calibration (Topic 3). The dispersion model has a dimensional-substitution problem (Topic 4). One 4 K device; replication and error bars not defined (Topic 5). Data not yet available and the bibliography numbering is ambiguous (Topic 6).

## 8. What would settle the open questions

The smallest set for the Major issues: (1) 2D transit time on this device and fringe times with uncertainties (I-3); (2) transmitted pulse width at 4 K (I-1); (3) a channel-number model with numbers (I-2). Then: devices or gate settings with other segment lengths (I-3); pulse-width variation on one device (I-4); data deposit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: active control of propagation speed | established |
| E-02: 4 ps duration in the waveguide | established in part |
| E-03: ultrashort wavepackets injected | established |
| E-04: platform generates, guides, detects | established |
| E-05: signatures of 1D plasmon propagation | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 2DEG parameters | 1 | Supported | none | Medium |
| A-02 | Effective width | 1 | Partially Supported | Minor | Medium |
| A-03 | PCS switching | 1 | Supported | none | High |
| A-04 | Mode selection | 1 | Supported | none | High |
| A-05 | Pulse broadening in CPW | 2 | Supported | none | Medium |
| A-06 | Reflection at the contact | 1 | Partially Supported | Minor | High |
| B-01 | Gate-sensitive transmission | 1 | Supported | none | High |
| B-02 | Derivative removes background | 1 | Supported | none | High |
| B-03 | Depletion-gate control | 2 | Supported | none | Medium |
| B-04 | Pump-power dependence | 1 | Supported | none | High |
| B-05 | Cavity resonance | 2 | Supported | none | Medium |
| C-01 | Fringes appear in 1D | 2 | Supported | none | High |
| C-02 | Fringes shift with confinement | 2 | Supported | none | High |
| C-03 | δ behaviour | 2 | Partially Supported | Minor | Medium |
| C-04 | Origin of the fringes | 2 | Partially Supported | Major | Medium |
| D-01 | Velocity model | 2 | Contradicted | Major | High |
| D-02 | Borrowed 2D velocity | 2 | Partially Supported | Major | Medium |
| D-03 | Velocity values | 2 | Partially Supported | Major | Medium |
| D-04 | Square-root scaling | 2 | Partially Supported | Minor | Medium |
| D-05 | Consistency check | 2 | Partially Supported | Minor | High |
| D-06 | Fermi wavelength | 1 | Contradicted | Minor | High |
| E-01 | Active speed control | 2 | Supported | none | High |
| E-02 | 4 ps duration in waveguide | 2 | Partially Supported | Major | Medium |
| E-03 | Injection | 2 | Supported | none | Medium |
| E-04 | Platform | 2 | Supported | none | High |
| E-05 | 1D propagation signatures | 2 | Supported | none | Medium |
| E-06 | Wavepacket shorter than device | 2 | Partially Supported | Minor | Medium |
| E-07 | Fifteen times shorter | 1 | Partially Supported | Minor | High |
| E-08 | Pulse width raises velocity | 2 | Unsupported | Major | Medium |
| E-09 | Screening argument | 2 | Contradicted | Minor | Medium |
| E-10 | Order-of-magnitude bandwidth | 2 | Supported | none | Medium |
| E-11 | First device | 2 | Cannot Evaluate | Minor | Low |
| E-12 | Interferometry capability | 2 | Partially Supported | Minor | Medium |
| E-13 | Route to flying qubits | 2 | Partially Supported | Minor | Medium |
| E-14 | Data deposit | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wu et al., Sci. Rep. 5, 15420 (2015) | full_text | confirmed |
| C-002 | Takada et al., Nat. Commun. 16, 9942 (2025) | full_text | confirmed |
| C-003 | Roussely et al., Nat. Commun. 9, 2811 (2018) | full_text | confirmed |
| C-004 | Geffroy, thesis (2023) | none | unverified |
| C-005 | Kukushkin et al., PRB 72, 161317 (2005) | abstract | confirmed |
| C-006 | Kumada et al., PRB 84, 045314 (2011) | abstract | confirmed |

## Appendix C: Limits of this review

- The thesis cited for the 2D velocity and the supplement of Wu et al. could not be reached; APS full texts were not read (abstracts only).
- The transmission-line references and most background references were not read.
- Values were digitized from figures; raw data are not available.
- The sensitivity numbers are the reviewer's recalculation from Fig. 4 points with the paper's Eqs. (5)-(7); they assume the digitized points follow those equations.
- The literature search for priority was brief.
