# Group F: Interpretation, framing and significance

Re-read for this group: abstract, p1, p5; Figs. 1b, 2, 3b, 4. Sources opened: C-001, C-002, C-003, C-004, C-005, C-006.

### F-01: Existing TES models "largely neglect" spatial variations from geometry and proximity effects

**Claim (verbatim).** See registry. (Abstract; p1)

**Internal evidence.** A statement about prior work, carried by citations.

**Literature.** Partly accurate. C-003 (ref. 17) states that "Present models of the superconducting-to-normal transition in transition-edge sensors (TESs) do not describe the current distribution within a biased TES" and that the existing models "lack geometric detail", which supports the claim for current distribution and geometry. But refs. 15 and 16, cited as examples, are about proximity-induced spatial variation. C-001 (ref. 15) models the order parameter varying along the TES because "superconductivity is induced longitudinally into the bilayers via the proximity effect" from the leads. C-002 (ref. 16) adds "the lateral inverse proximity effect (LaiPE), for which the order parameter in the N/S bilayer is reduced due to the neighboring N structures", and computes how Au banks change the critical-current distribution. Those models are one-dimensional or simplified and assume uniform current density across the width (C-001: "j = x̂jx = x̂I/W d"), so they do not capture the 2D structure imaged here. They do not, however, neglect spatial variation "arising from… proximity effects associated with the superconducting leads and normal metal features".

**Alternatives.** "Largely" and "aspects of" (p1) hedge the claim. Read generously, it means that existing models are not two-dimensional and do not treat the current distribution together with proximity effects. That narrower reading is accurate.

**Standard practice.** Citing a work as neglecting the very effect it introduced misdescribes it. This affects the motivation, not the results.

**Strongest reading.** Existing TES transition models do not describe the 2D current distribution or the full 2D spatial structure of the superconducting state under bias. Lead and normal-metal proximity effects have been modelled, in one dimension, by refs. 15–16.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-002; C-003
- **Would settle it:** rewording to say that the weak-link models of refs. 15–16 treat proximity effects in one dimension with uniform current, and that no existing model treats the 2D current distribution together with them.

### F-02: Ref. 21 as a description of TESs as proximitized weak links

**Claim (verbatim).** See registry. (p1)

**Internal evidence.** Citation only.

**Literature.** C-004 (ref. 21, opened in full) is about Ti/TiN multilayers for kinetic inductance detectors: "We apply the superconducting proximity effect in TiN/Ti multi-layer films to tune the critical temperature". It mentions TESs only as a possible application of the films and contains no weak-link description of a TES.

**Alternatives.** The citation may be meant to support "proximitized" (proximity-coupled bilayers) rather than "weak links"; even so, it is not about TESs.

**Standard practice.** A citation error that affects no conclusion.

**Strongest reading.** Refs. 15–16 support the weak-link description; ref. 21 does not.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004
- **Would settle it:** replacing ref. 21 with a source that describes TESs as proximitized weak links, or removing it.

### F-03: Swetz et al. inferred current distribution indirectly

**Check.** C-003 maps "the current distribution in a widely used TES geometry as a function of bias point" by comparing transition widths of devices with different current-return geometries and a one-parameter model, without imaging. "Indirect" is accurate. C-003's finding that current "meanders through a TES low in the resistive transition but flows across the normal-metal features by 40 percent of the normal-state resistance" is qualitatively similar to what the meander images show (E-04, E-05). The paper does not draw this comparison.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-04: Bias-dependent current reconfigurations track changes in superconducting regions

**Claim (verbatim).** "We observe bias-dependent reconfigurations of the current distribution that track current-induced changes in superconducting regions…" (Abstract). This entry judges the observation; the attribution to "current-induced" is F-05.

**Internal evidence.** Shown for both devices with simultaneous DR and current maps at four bias points each. Square: edge-concentrated current at 0 %Rn (C-03) spreads across the bilayer as the DR shrinks to lead-adjacent lobes (B-05, C-05); AC current follows the hourglass DR lobes (C-06). Meander: current confined to the superconducting meander (E-01, E-03) redistributes as the DR weakens (D-06, E-04) and runs in lead-adjacent superconducting bands at 68 %Rn (D-07, E-05, E-06). The correspondence is visual and qualitative: no overlap metric, one image per bias point, one device per design (P-15). The DC reconstruction in the square device at low %Rn is too noisy to show the hourglass directly; the paper says so and relies on AC images.

**Literature.** C-003 inferred a qualitatively similar evolution with bias in a different TES geometry.

**Alternatives.** Ohmic redistribution as resistance rises would also spread current. But the specific paths (lead-adjacent bands, hourglass lobes, meander confinement) follow the DR pattern rather than an ohmic sheet, which supports "track". Probe back-action (A-02) could alter the state in the most sensitive bias points; that would affect details, not the existence of the correlation.

**Standard practice.** Two independent channels acquired simultaneously (P-10) is the right design. Repeat scans or a second device of each design would strengthen it (P-15, P-32), but the claim as an observation on these two devices does not need them.

**Strongest reading.** In these two devices, at the imaged bias points, the transport-current distribution changes with bias in qualitative correspondence with the changing map of diamagnetic (superconducting) regions.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 4, S5, S6

### F-05: The changes in superconducting regions are "current-induced"

**Claim (verbatim).** "At fixed bath temperatures below Tc, DR imaging reveals where the applied current weakens or completely suppresses superconductivity." (p5; with the abstract's "current-induced changes in superconducting regions")

**Internal evidence.** The bath temperature is fixed, but the device temperature is not. In a voltage-biased TES inside its transition the device dissipates Joule power ITES²R, and the device sits on a membrane chosen to isolate it thermally (B-02). From the paper's own numbers (ITES read from Figs. 1b and 3b, R = Rs(Ibias/ITES − 1), Rs = 180 µΩ):

| Device, bias | ITES | R | P = ITES²R |
|---|---|---|---|
| Square 5 %Rn (1.4 mA) | 0.40 mA | 0.45 mΩ | ≈ 71 pW |
| Square 13 %Rn (2.0 mA) | 0.28 mA | 1.16 mΩ | ≈ 93 pW |
| Square 45 %Rn (5.0 mA) | 0.22 mA | 3.9 mΩ | ≈ 189 pW |
| Meander 11 %Rn (1.9 mA) | 0.38 mA | 0.72 mΩ | ≈ 104 pW |
| Meander 40 %Rn (3.0 mA) | 0.195 mA | 2.6 mΩ | ≈ 98 pW |
| Meander 68 %Rn (5.0 mA) | 0.19 mA | 4.5 mΩ | ≈ 166 pW |

At 0 %Rn the dissipation is zero. So every in-transition image is taken with the device heated by of order 0.1 nW above a bath that is 13 % (square) or 21 % (meander) below Tc, and the transition from 0 %Rn to 5 %Rn coincides with the onset of heating. Under electrothermal feedback a voltage-biased TES is held in its transition (C-006: "device operation is well-stabilized in the superconducting transition"), that is, near its transition temperature and not at Tb. The DR suppression between 0 %Rn and the in-transition images therefore reflects the combined effect of current density and the raised device temperature. The paper does not mention self-heating as a cause of the DR changes. Its own explanation of the hysteresis (B-02) assumes the device heats.

**Literature.** C-001 shows that the Tc of Mo/Au TESs is current-dependent, so a current contribution is real; C-006 on voltage-biased operation; C-005 shows that, at zero bias, raising temperature alone shrinks the DR to lead-adjacent lobes in the same hourglass shape seen here under bias.

**Alternatives.** (1) Joule heating raising the device temperature, possibly non-uniformly, plus thermal gradients toward the leads, which also act as heat sinks. (2) Current-density (pair-breaking, phase-slip) suppression. The paper's data cannot separate these: a DR map under bias can be compared with zero-bias maps at matched device temperature (Fig. S9 gives zero-DC maps vs temperature, but with a 1 mA AC bias). The resemblance between the 13 %Rn DR (Fig. 2c) and the 90.6–95.6 mK zero-DC images (Fig. S9k,p) is itself a hint that temperature does much of the work.

**Standard practice.** T-TRANSPORT §6 and T-CRYOGENICS-THERMOMETRY §2–3 ask whether the sample is at the stated temperature under the measurement conditions (P-26, P-27). For a TES, the standard way to separate current and temperature is to compare R(T, I) data, or images at the same bias with different bath temperatures. Neither is done here.

**Strongest reading.** DR imaging reveals where superconductivity is weakened or suppressed as the bias is raised. The cause is the combined current and self-heating of the biased device. The images do not isolate the effect of current.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1b, 3b, 2a–d, 4a–d, S9; p2 col 2 (hysteresis explanation); C-006; C-005
- **Would settle it:** DR images at a fixed bias point for two or more bath temperatures (or at matched Joule power with different currents), compared with zero-bias DR maps at the inferred device temperature.

### F-06: Current distributions are shaped by self-screening and by proximity-structured superconducting regions

**Check.** Self-screening in the superconducting state is supported for both devices (C-04, E-08). The dependence of the current on the spatial structure of superconducting regions is supported (F-04). That this structure is shaped by lead and normal-metal proximity effects is supported by C-07, E-06 and E-07, with C-005 as the opened source. As with C-07, local heating and current density may also shape the regions under bias (F-05). The sentence does not claim exclusivity, so it stands.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-07: Mesoscale spatial variations are important for TES physics, operation and design

**Claim (verbatim).** "…highlighting the importance of mesoscale spatial variations for TES device physics, operation, and design." (Abstract; p5)

**Internal evidence.** The paper shows that mesoscale structure exists in operating devices (F-04), that resistance coexists with apparently continuous superconducting paths (B-08, D-08), and that geometry (lead placement, fingers) changes where current flows (C-04, E-08). That is enough to say spatial variation matters to device physics. For "operation" and "design" the paper offers suggestions, all hedged: the structure "may influence" α and β; different lead configurations "could… modify" behaviour; wider fingers "could exhibit qualitatively different behavior". No device-performance quantity (α, β, noise, energy resolution, transition width) is measured or linked to the images.

**Literature.** C-003 had already linked self-fields from geometry-dependent currents to transition width, which supports the general importance of geometry for performance. The link is not made from these images.

**Alternatives.** The structures imaged might average out in the parameters that set performance; that remains open.

**Standard practice.** C-EVIDENCE §3: a conclusion should be stated no more strongly than the result (P-11). The conclusion section is appropriately hedged; the abstract's "highlighting the importance" for "operation, and design" is not backed by a performance link.

**Strongest reading.** Mesoscale spatial variation of superconductivity and current exists in operating MoAu TESs and depends on device geometry. Its effect on operating parameters is proposed, not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p5; Figs. 2, 4, 5; C-003
- **Would settle it:** α and β (or transition width) measured on the same devices and compared with the imaged structure, or devices differing only in lead placement or finger width, imaged and characterized.

## Group F summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
