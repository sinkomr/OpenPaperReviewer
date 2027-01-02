# Phase 3: Group A: Materials, devices and ballistic transport

### A-01: Nanowire crystal quality

**Check.** The TEM images in Fig. 1(a,b) show crystalline wires with lattice fringes and an amorphous shell; [112] is the direction also reported in the earlier device paper [C-001]. One wire is shown; no diffraction pattern, which is optional here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** TEM images support crystalline [112] wires.

### A-02: Same in-situ milling for all devices

**Claim (verbatim).** "The milling parameters (10-5 Torr pressure, 100 V ion energy, and 120 s) were kept constant for all fabricated devices (including Devices A, B, and C)" (Experimental methods, p. 5)

**Internal evidence.** Asserted. The sentence names Devices A, B and C.

**Literature.** The same traces and SEM image as Fig. 4(a,b) appear in Fig. 4(a,b) of ref. [38] (preprint version), for a nanoribbon in a study that says contacts were made "after etching with Ar plasma" [C-001]. The present paper calls the earlier procedure ex-situ and says it was replaced by in-situ milling. The trace overlay (reviewer comparison of the two figures, 199 points from 0 to 20 V: correlation 0.99998, rms difference 0.012 e2/h, about a line width) shows they are the same data.

**Alternatives.** A re-fabricated device could not reproduce the noise of the earlier trace point for point. The earlier preprint could describe the process differently from the published article, which was not opened.

**Standard practice.** P-1, P-12: the process history of each device should be given.

**Strongest reading.** The in-situ recipe may apply to Devices A and B; for the Device C data shown, the paper does not establish it and the earlier preprint describes a different step.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a,b), p. 5; C-001
- **Would settle it:** A per-device table of fabrication steps, stating which data were first reported in ref. [38].
- **Summary:** Device C data also appear in the earlier preprint, which describes Ar-plasma contact etching.

### A-03: Four-terminal measurement removes contact effects

**Claim (verbatim).** "the four-terminal configuration directly probes the intrinsic channel conductance, eliminating contributions from contact resistance" (Experimental methods, p. 5)

**Internal evidence.** Fig. S1 shows two- and four-terminal maps differing by 2R_C. Both A and B use metal probes that cross the full channel.

**Literature.** For a clean one-dimensional wire with non-invasive probes the four-terminal resistance relative to the two-terminal one vanishes [C-002]; it is finite only through probe invasiveness or backscattering. So a four-terminal value in a ballistic channel is not automatically the channel's h/(N e2).

**Alternatives.** Fully absorbing metal probes could act as reservoirs, making each segment behave like a two-terminal conductor in series with probe-interface effects; the paper does not argue this or measure the probe transmission.

**Standard practice.** P-9. A statement of why invasive probes should give quantized values, or two-terminal data corrected for a measured R_C, is needed.

**Strongest reading.** Four probes remove the series voltage drop of the current contacts. Whether they give the quantized channel conductance depends on probe coupling, which is not characterised.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 1(c,d); C-002
- **Would settle it:** Probe transmission from multi-terminal (Buttiker) measurements on the same device.
- **Summary:** Series contact drop is removed, but ballistic four-probe values depend on probe invasiveness, which is not addressed.

### A-04: Contact resistance of Device A

**Check.** Fig. S1(c) shows R_C = (R2t − R4t)/2 between about 2 and 5 kΩ; this recomputes from the panel ranges. It assumes the two current contacts are equal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. S1 shows the quoted range.

### A-05: Independent gate control

**Check.** In Fig. 2(a) the two boundaries are nearly vertical and horizontal. This holds for Device A; Device B shows clear cross-talk, as the paper says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Boundaries in Fig. 2(a) are near orthogonal.

### A-06: Dirac point of Device A

**Claim (verbatim).** "A clear conductance minimum appears near VL=VR = –3.5 V, indicating that the Fermi energy is aligned with the Dirac nodes" (Results, p. 7; Fig. 1(e))

**Internal evidence.** Fig. 1(e) has its minimum near −3.5 V. In Fig. 2(a,b), for the same device, both "Dirac node" dashed lines are at 0 V (±0.5 V), about 3.5 V away. Fig. S1 resistance maxima lie at yet other gate values (near V_L ≈ 0, V_R ≈ −3 V, ±1.5 V).

**Literature.** None needed.

**Alternatives.** Hysteresis or a different cooldown or sweep history could move the neutrality point; the paper does not say.

**Standard practice.** P-6, P-1: state sweep order and cooldown for each panel.

**Strongest reading.** Device A has a conductance minimum at a small negative or zero gate voltage; its position is not the same in all panels.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(e) vs Fig. 2(a,b), Fig. S1
- **Would settle it:** The V_L = V_R diagonal cut of Fig. 2(a) overlaid on Fig. 1(e).
- **Summary:** Minimum at −3.5 V in Fig. 1(e) but Dirac lines at 0 V in Fig. 2.

### A-07: Electron mobility

**Claim (verbatim).** "The electron mobility µe ranges from ~ 7 × 104 cm2/V·s to ~ 1.1 × 105 cm2/V·s, substantially exceeding the values typically reported for semiconducting nanowires such as InAs and InSb" (Results, p. 7; Fig. 1(f))

**Internal evidence.** Fig. 1(f) (log axis, about ±10%): electrons ≈ 6.9e4 (A), 7.2e4 (B), 1.1e5 (C), 8.9e4 (D) cm2/Vs, consistent with the range. The extraction formula, capacitance and contact handling are not given. Fig. 1(f) labels B as NR and C as NW, opposite to Figs. 3 and 4.

**Literature.** The InAs/InSb comparison cites refs [4-11]; these were not opened for mobility values.

**Alternatives.** Field-effect mobility from two-terminal data depends on contact resistance and capacitance model.

**Standard practice.** P-2, P-6, P-9.

**Strongest reading.** Field-effect mobilities of order 1e5 cm2/Vs are plotted; their values cannot be checked and two device labels conflict.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(f), pp. 11, 13
- **Would settle it:** The mobility formula, capacitance values and corrected device labels.
- **Summary:** Range matches the plot; method unstated and labels of B and C swapped relative to the text.

### A-08: Ballistic transport

**Claim (verbatim).** "we form tunable p–n junctions and realize ballistic transport across sub-micron channel lengths" (Abstract, sentence 2)

**Internal evidence.** Offered: a mean free path "on the order of ~ 1 µm" from mobility, against L ≈ 0.9 µm (the paper itself calls this quasi-ballistic, p. 9), and the plateaus. No carrier density is given: l = ħ k_F µ/e needs k_F ≈ 2.2e8 m−1 for l = 1 µm at µ = 7e4 cm2/Vs. At B = 0 no plateaus appear in Device A (four-terminal G up to ≈ 50 e2/h).

**Literature.** Quasi-ballistic surface transport in a Cd3As2 nanowire has been reported before (ref [26], abstract opened) [C-009].

**Alternatives.** Diffusive or quantum-Hall edge transport in a perpendicular field (µB ≈ 60 at 9 T) can also produce flat regions.

**Standard practice.** P-9: length dependence or a density-resolved mean free path.

**Strongest reading.** Device quality is high enough that quasi-ballistic transport is plausible; ballistic transport across the channel is not demonstrated independently of the plateaus.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 9, Figs. 2(c), 4(b)
- **Would settle it:** Density-resolved mean free path or two channel lengths.
- **Summary:** Only quasi-ballistic transport is estimated, and the paper's own zero-field data show no quantization.

## Group A summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02, A-03
- Registry changes made in this phase: splits or merges, or none (none)
