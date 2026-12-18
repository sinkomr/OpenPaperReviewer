# Group D: SSE and the magnon junction effect

### D-01: SSE voltage is lower in the AP window than in the P state

**Check.** Fig. 4b (5 nm device, 300 K): V_SSE saturates at ≈ ±12 µV and, on the descending branch, falls from ≈ 10 µV at 0 mT to ≈ 8.5 µV at −0.25 mT, ≈ 7 µV at −0.7 mT and ≈ 0 µV at −1.8 mT, with no plateau. The voltage inside the yellow AP window is therefore lower than in the P state, as stated. The statement is observational and holds; what the decrease is due to is a separate claim (D-05). The P-state value itself changes from 12 µV (saturation) to ≈ 10 µV (0 mT), a 15-20% drift that is relevant to how V_P is defined (E-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4b shows lower V in the AP window than in the P state, with no plateau.

### D-02: The signal behaves as a spin Seebeck signal

**Check.** Fig. 4c: V ≈ 0.5 µV at 0 mA and ≈ 20 µV at ±9 mA, symmetric in current and described by a parabola, i.e. V ∝ I² as expected for heating (and as in [8]; C-002). Fig. 4d: for field rotation in the plane containing the stack normal and the current (XOZ) the signal is nearly zero, and for the other two rotations it follows cos φ and −sin ψ with amplitudes of about 15 µV. For longitudinal SSE detected by ISHE in a Pt strip along X, V ∝ M_y, which gives exactly zero for M in the XOZ plane and a cosine or sine dependence for the others. The data agree. Other I² effects (e.g. ordinary Nernst in Pt) are small for a 3 nm film in 1 T and have a different angular dependence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c, d; C-002
- **Summary:** I² dependence and field-angle symmetry both agree with longitudinal SSE.

### D-03: Four peaks in all three devices

**Claim (verbatim).** "In all cases, the differential curves exhibit four peaks corresponding to the switching between P and AP magnetic configurations, further confirming the reproducibility of the magnon junction effect across different GGG spacer thicknesses." (p. 11)

**Internal evidence.** Fig. 4e at 300 K: for 5 nm there are two main peaks at ≈ ±1.8 mT (height ≈ 1.2 a.u.) and two small inner peaks near ±0.3 mT (≈ 0.3-0.4 a.u.); for 7 nm main peaks at ≈ ±2 mT (≈ 1 a.u.) and small inner peaks near ±0.4 mT (≈ 0.3 a.u.); for 6 nm the main peaks are ≈ ±1.5 mT (≈ 1.7 a.u.) and the inner features (≈ 0.5 a.u.) lie close to the noise (baseline fluctuation ≈ ±0.2 a.u.). The inner peaks are 20-40% of the outer ones and merge with the outer peaks without a return to baseline. "Four peaks" is therefore seen in 5 and 7 nm and marginal in 6 nm. The three curves come from three different devices, one per thickness; this shows similarity between thicknesses and not reproducibility on one thickness.

**Strongest reading.** Each device shows two main and two smaller derivative features; they are resolved clearly for 5 and 7 nm and marginally for 6 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e
- **Would settle it:** Repeated sweeps and a second device per thickness, with the noise level of dV/dH.
- **Summary:** Inner peaks are small, near the noise for 6 nm; one device per thickness is not a reproducibility test.

### D-04: Higher switching fields in devices are due to fabrication-induced pinning

**Claim (verbatim).** "which can be attributed to induced pinning centers of the YIG layers during the fabrication process, leading to a minor increase in coercivity." (p. 11)

**Internal evidence.** The switching field is ≈ ±1.8 mT in the SSE derivative against ≈ ±1.3 mT for the film in VSM (Fig. 4b), about 40% higher (reading ±0.1 mT). Nothing demonstrates the attribution. Ordinary alternatives: patterning (edge domains and shape effects raise Hc in micro-patterned YIG), the heater's Oersted field and Joule heating, or the different measurement (SSE measures the sample at a heating current, VSM at none). None is addressed.

**Strongest reading.** The device switching fields are about 40% higher than those of the unpatterned film; the cause is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 11; Fig. 4b
- **Would settle it:** VSM or MOKE on a patterned but unheated device, and SSE loops at several heating currents.
- **Summary:** The attribution to fabrication pinning is asserted; the observed offset is ≈ 40%.

### D-05: A magnon junction effect: the transmitted magnon current is modulated by P/AP

**Claim (verbatim).** "By switching between the P and AP magnetic configurations of the two YIG layers, the transmitted magnon current can be effectively modulated" (p. 10; Abstract: "A clear magnon junction effect is observed")

**Internal evidence.** In this geometry the Pt detector sits on the top YIG, so the top layer's own SSE contributes in both states and the bottom layer contributes only if its magnon current crosses the spacer. Following [8] (Eq. 1, opened) the signal is J_P/AP = J_T ± a·J_B, so a P/AP difference does show that J_B reaches the detector: the spacer transmits something. The paper shows the P/AP difference at t_GGG = 5, 6 and 7 nm (Fig. 4e, 5), and the MJR as extracted is the ratio a·J_B/J_T (E-01 shows the definition). What the paper does not show: (a) What carries the transmission. The spacer contains Pt nanoparticles (Fig. 1c: on the verifier's measurement the particles are about 13-30 nm wide and 6-9 nm thick, comparable to the nominal 5 nm GGG; they touch the T-YIG above them and, in this one lamella, are separated from the B-YIG by a band of about 3 nm of GGG contrast, so contact with both garnets is not visible but is not excluded elsewhere) in a 5-7 nm GGG layer; a Pt particle in contact with both garnets, or one that touches T-YIG and receives spin from the B-YIG across a few nm of GGG, could carry spin by electron-mediated spin accumulation, exactly as in the YIG/Pt/YIG valve the paper cites as ref. [7], and the paper's own definition of the junction (p. 3, via [8]) is that spin is "delivered by pure magnons instead of any diffusive spin current". Insulation measured macroscopically (Fig. S1) does not exclude spin transport through isolated particles. (b) Thickness dependence. If transmission were through GGG paramagnons, with a reported range of up to 7 nm [C-003] (abstract, opened), the MJR might be expected to fall as t_GGG goes from 5 to 7 nm ("up to 7 nm" is a maximum distance and not a decay length, so a flat MJR does not by itself contradict GGG transmission). Fig. 6b gives 21%, 29% and 26% at 300 K for 5, 6 and 7 nm (±1 percentage point, read from the plot), i.e. no decrease (7 nm/5 nm = 1.2 ± 0.1). One device per thickness, so this is suggestive only and is not the basis of the verdict. (c) No control without B-YIG or with a thick (16 nm) GGG spacer plus Pt particles, to show that the P/AP difference vanishes when the spacer cannot transmit; Fig. S3's 8-16 nm stacks have no Pt and no AP state, so no SSE comparison exists.

**Literature.** [8] [C-002] defines the junction effect with a magnon-only spacer; [5], [7] describe valves in which a metal spacer transmits spin current ([5]: Au spacer and conduction-electron mediation, abstract read in Phase 7, C-012; [7]: Pt spacer by its title and by the paper's own description, C-013, unverified).

**Alternatives.** The authors' strongest reply is that the particles are described as embedded in the GGG with gaps between them (pp. 4-5), that the film is insulating (Fig. S1), and that the P/AP dependence has the same signature as [8] (Fig. 4c, d); this establishes that the bottom layer contributes, which the review accepts, but not what carries it. (1) Spin current through Pt particles; (2) pinholes or Fe-rich paths in the intermixed spacer (A-04) giving direct garnet-garnet contact; (3) different thermal conditions in the two states are not credible (P and AP are measured in the same sweep).

**Strongest reading.** The SSE voltage depends on the relative orientation of the two YIG layers in stacks with a 5-7 nm GGG/Pt-nanoparticle spacer, so the bottom layer contributes to the detected signal across the spacer; whether magnons in GGG or spin current in Pt particles carry it is not determined.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 1c, Fig. 4b, e, Fig. 6b, Fig. S1; C-002; C-003; C-012; C-013
- **Would settle it:** SSE on stacks with 12-16 nm GGG plus Pt particles and on the same stack without B-YIG; and MJR with several devices per t_GGG.
- **Summary:** A P/AP-dependent SSE shows that the bottom layer contributes across the spacer; that magnons in GGG (and not spin current in Pt particles) carry it is not shown.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-05
- Registry changes made in this phase: none
