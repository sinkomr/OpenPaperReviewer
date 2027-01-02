# Group E: Headline conclusions and significance

### E-01: Charging governs the switching

**Claim (verbatim).** "Electrical transport measurements reveal that SOT-driven magnetization reversal and the associated switching of edge current chirality are governed by the SrTiO3(111) substrate-induced charging effect, which generates an asymmetric chemicalpotential alignment between the top and bottom magnetic TI layers." (Abstract)

**Internal evidence.** Charging on STO is shown (C-01). The InP (343) control switches too: plateaus of about +/-3 to +/-5 kOhm against 20.8 kOhm trained, a fraction near 0.2 (Fig. S3b). The STO (343) device at Vg0 switches about +/-0.8 against 1.8 kOhm post-pulse, near 0.4-0.5 (Fig. S1, S2a); at -20 V, 0.68. The main text cites S3 only for the absence of charging and does not report that the control switched.

**Authors' best reply.** The InP device stays near quantization at neutrality, where the surfaces are closest to symmetric, so a smaller fraction is expected without charging (p.9; SI section 4 ties the ratio to asymmetry). That supports enhancement by charging; it also shows reversal without it, and the two devices sit at different Fermi levels.

**Literature.** Yasuda et al. switched a Cr-doped TI bilayer on InP, with no SrTiO3, to a fraction of about 0.4 [C-007].

**Alternatives.** InP device has a top gate and Al2O3 dielectric, different pulse range and in-plane field (0.03 T, not optimized); its own built-in asymmetry can produce the torque. So the comparison does not isolate charging.

**Standard practice.** A matched control where asymmetry is absent or reversed (P-8); the InP control was not matched. Scatter across devices unknown (P-11).

**Strongest reading.** Pulsing STO-grown stacks charges them, and the charged STO (343) device switches a larger fraction than one InP-grown (343) device.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI Fig. S3b; paper: SI Fig. S2a; paper: Fig. 4f, g; C-007
- **Would settle it:** Matched InP and STO devices measured with the same gate geometry, pulse range and field optimization, several of each.
- **Summary:** Switching also occurs on InP without charging, so charging can enhance but does not by itself govern reversal.

### E-02: Asymmetry is the origin of the large ratio

**Claim (verbatim).** "We find that the large SOT switching ratio observed in QAH trilayers originates from the SrTiO3(111) substrate-induced EF asymmetry" (Conclusion, p.10; also abstract)

**Internal evidence.** Opposite interface helicities mean a net torque needs the two surfaces to be inequivalent, and the (343) sign follows the bottom layer. But Fig. 4g changes only from 60.6 to 66.0 % as charging deepens, and no point near zero asymmetry with a small ratio is shown. Neither surface Fermi level is measured (C-05, C-09).

**Literature.** Yuan et al. had already proposed that the pulse-induced charge makes the potential asymmetric at Vg0 [C-001].

**Alternatives.** Asymmetry from growth order and interface disorder, the STO and Al2O3 interfaces, unequal current flow, unequal coercivity, bulk spin Hall contributions and heating. None is excluded by measurement; the growth-order one is argued against with loops that differ (C-08).

**Standard practice.** Tuning the asymmetry independently (dual gate) and seeing the ratio follow, through zero (P-9, P-19).

**Strongest reading.** The switching requires inequivalent surfaces, and substrate charging is a plausible contributor on STO.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f, g; paper: SI Fig. S3b; C-001
- **Would settle it:** Dual-gate sweep of the top-bottom potential difference at fixed total density, with the switching ratio measured against it.
- **Summary:** Some top-bottom asymmetry is required and charging plausibly adds to it; that it is the origin is not isolated.

### E-03: Tuning by design, gate and field

**Claim (verbatim).** "Furthermore, we demonstrate that the switching polarity and efficiency can be tuned through heterostructure design, gate voltage, and in-plane magnetic field, consistent with SOT symmetry." (Abstract)

**Internal evidence.** Stack design changes polarity and ratio (Fig. 2), and Hx changes both (Fig. 3). All loops in Figs. 2 and 3 are at one gate voltage, -20 V. Fig. 4f-i plot the ratio against post-pulse rho_yx(0), with no gate values, so no gate dependence of switching is displayed; polarity is never changed by gate.

**Authors' best reply.** p.9-10 treat the Fig. 4f-i states as different EF, measured from (Vg - Vg0) = 0. That implies gating, but the gate value of no point is given.

**Literature.** Gate control of spin-orbit torque in a Cr-doped TI was reported by Fan et al., by a factor of 4 [C-008].

**Alternatives.** The Fig. 4 abscissa may reflect pulse history as much as gate setting.

**Standard practice.** Ratio against stated gate voltage with repeats (P-19).

**Strongest reading.** Polarity is set by stack design and the sign of Hx; efficiency varies with stack and Hx, and modestly with post-pulse state.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; paper: Fig. 4f-i
- **Would settle it:** Plot Delta rho_yx and the ratio against Vg, with the protocol used to set each state.
- **Summary:** Tuning by stack design and in-plane field is shown; no switching ratio is reported against gate voltage.

### E-04: Enhanced ratio enables chirality switching

**Claim (verbatim).** "Therefore, our results demonstrate that the SrTiO3(111) substrate-induced asymmetry in EF significantly enhances the SOT switching ratio in the bottom Cr-doped (Bi,Sb)2Te3 layer, enabling electrical switching of edge current chirality in QAH trilayers (Fig. S2)" (p.10; Fig. S2)

**Internal evidence.** Fig. S2: a (343) device starts at +22.9 kOhm and, after pulses and a gate cycle, reaches -16.3 kOhm (0.63 h/e2) with rho_xx about 14.5 kOhm (0.56 h/e2): reversed sign, but far from a quantized C = -1 state, and at 71 % of the initial magnitude. The switching measurements of Figs. 2-4 are at rho_yx(0) of 0.2-2.6 kOhm, outside the QAH regime. "Significantly enhances" rests on 61 to 73 % (043) and 61 to 66 % (343).

**Literature.** Yuan et al. demonstrated the switching with near-quantized states of both chiralities (about -0.98 h/e2) at 20 mK in this kind of stack [C-001]. That supports the capability, not the temperature or devices of this paper.

**Alternatives.** Incomplete reversal leaving domains, which the 2 K data cannot separate from thermal dissipation.

**Standard practice.** Both chiralities quantized or shown to be after each switch (P-5).

**Strongest reading.** SOT pulses reverse the majority magnetization of a (343) trilayer, which on returning toward neutrality shows a Hall resistance of reversed sign; the earlier work shows quantization at lower temperature.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI Fig. S2; paper: Fig. 2; paper: Fig. 4f, g; C-001
- **Would settle it:** The same device after switching, measured at dilution temperatures, with rho_yx near -h/e2.
- **Summary:** Majority reversal with a sign-reversed, unquantized Hall value is shown; the asymmetry-enhancement part rests on small unreplicated changes.

### E-05: Mechanism remained elusive

**Claim (verbatim).** "However, the microscopic mechanisms underlying SOT-driven switching of edge current chirality in QAH insulators remain elusive." (Introduction, p.3)

**Internal evidence.** The introduction cites reference 6 for the demonstration only.

**Literature.** Yuan et al. discuss two origins of switching at Vg0, the first being that pulsing tunes the sample away from the QAH regime and induces an asymmetric potential, with a four-band calculation of the response [C-001]. Read as the arXiv preprint.

**Alternatives.** The mechanism was proposed, not established, so "remain elusive" is defensible in part.

**Standard practice.** State what was proposed before (P-6).

**Strongest reading.** The mechanism had been proposed but not tested across stacks.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** Say what reference 6 proposed and what this work adds.
- **Summary:** The authors' cited earlier work already proposed post-pulse asymmetry and bulk-plus-surface torques; it did not test them this way.

### E-06: Path to efficient QAH logic and memory

**Claim (verbatim).** "This work advances the understanding of SOT switching mechanism in magnetic topological materials and paves the way for next-generation, energy-efficient QAHbased logic and memory devices." (Abstract)

**Internal evidence.** All switching is at 2 K with 5 ms pulses. No current density or efficiency figure appears. From Fig. 2, about 50 uA in a 2 um wide, 7-10 nm film is about 3e9 A/m2, which is not compared with other systems.

**Literature.** Yuan et al. quote about 4e9 A/m2 for a related device [C-001]; Yasuda et al. about 2.5e10 A/m2 [C-007].

**Alternatives.** Aspirational wording.

**Standard practice.** Energy per switch or torque efficiency (P-17).

**Strongest reading.** Electrical reversal at low current density at 2 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: abstract; paper: p.6-7
- **Would settle it:** Report current density, torque efficiency and energy per switch.
- **Summary:** No current density, torque efficiency, endurance, speed or temperature margin is given to support "energy-efficient" devices.

## Group E summary

- Verdicts: 0 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
