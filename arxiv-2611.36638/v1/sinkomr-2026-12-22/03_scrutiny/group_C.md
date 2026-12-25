# Phase 3: Group C, Critical temperature and superconducting strength

### C-01: Unstressed Tc

**Check.** Fig. 4a yellow is about −1 at 380 mK and 0 at 405 mK. No Tc criterion or uncertainty is given; [24] was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A small signal persists at 380 mK and none is resolved at 405 mK.

### C-02: Tc suppressed at low stress

**Claim (verbatim).** "Under a small amount of compressive stress (blue line in Fig. 4a), the critical temperature is suppressed to ~250 mK." (p. 7)

**Internal evidence.** Not marked headline: neither the title nor the abstract states a Tc value, so the headline rule does not apply. The blue points are zero or positive at 247–328 mK but −2.5 Φ0/A at 356 mK, against a reference of −5 (Fig. 4a; Fig. 2, 356 mK panel). Superconducting screening therefore persists at 356 mK in the low-load window. The positive values (+1 to +3) cannot be produced by removing screening and point to an uncontrolled background or offset.

**Literature.** Size check (calculation): at 5 MPa and the paper's 100 GPa the strain is 5×10⁻⁵. The 2D soft-mode model of [C-003], at the largest coupling it plots (Γ1 = −500 K, Γ = −600 K, ν = 0.24, so |Γ1 − νΓ2| = 476 K), gives |ΔTc| ≈ 476 K × 5×10⁻⁵ ≈ 24 mK. The tensile data of [C-002], about 45 % of Tc at roughly 0.04 %, scale linearly to about 21 mK (0.45 × 380 mK × 0.005/0.04). A drop from 380 to 250 mK is 130 mK, five to six times larger. [C-001] reports a compressive dip for bulk crystals of the same doping near 0.02 %, a strain about four times larger, of only about 0.06 K (read from its Fig. 1).

**Alternatives.** Heating of the pillar through the sensor on contact, or a geometric change in coupling, would remove signal without a Tc of 250 mK.

**Standard practice.** Thermometry under contact and a Tc criterion from temperature sweeps at fixed load (P-21). Checklist: P-14, P-21, P-24.

**Strongest reading.** The low-load signal vanishes at three temperatures (247–328 mK) and survives at 356 mK; no single suppressed Tc follows.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a and Fig. 2 (356 mK); C-002; C-003
- **Would settle it:** Temperature sweeps at fixed load in the low-load window.
- **Summary:** At 356 mK the low-load signal is still diamagnetic, about half the reference.

### C-03: Tc enhanced at high stress

**Claim (verbatim).** "Under high compressive stress (red line in Fig. 4a), the critical temperature is enhanced to >405 mK." (p. 7)

**Internal evidence.** At 405 mK (x200) the trace is flat to about 6 V and then drops by about 0.3 Φ0/A, several times the noise after smoothing by eye; the 424 mK trace at the same load stays flat.

**Literature.** The rise is within the size expected from soft-mode estimates for tensile strain of order 0.01 % [C-003].

**Alternatives.** A contact-related signal; the Ti control shows contact changes even above its quoted Tc.

**Standard practice.** Repeat ramps and a temperature sweep at load. Checklist: P-16, P-18.

**Strongest reading.** A diamagnetic change appears at 405 mK at the highest load, in one ramp.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 (405, 424 mK); Fig. 4a
- **Would settle it:** A repeated temperature sweep at maximum load.
- **Summary:** A weak signal appears at 405 mK only at the end of one ramp.

### C-04: Reentrant superconductivity

**Claim (verbatim).** "This reentrant superconductivity suggests that the micropillar experiences a domain reorientation" (Abstract (first clause judged: that the behaviour is reentrant superconductivity))

**Internal evidence.** This entry judges the phrase 'This reentrant superconductivity'; the domain inference is E-02. The large high-load signal is diamagnetic and vanishes by 424 mK, so it is superconducting in origin. The loss at low load is less secure: it starts at or before contact at several temperatures, overshoots zero, and no temperature sweep at fixed load is shown.

**Literature.** Non-monotonic Tc under uniaxial compression has been reported in bulk crystals of the same doping [C-001], so a non-monotonic response is plausible in itself. Its stress scale and depth differ.

**Alternatives.** Pillar heating at first contact, followed by better thermal anchoring at higher force, gives loss then recovery. A geometric change of pillar-loop coupling does too. Neither is measured; the Ti control does not exclude the first (D-03).

**Standard practice.** Sample thermometry and fixed-load temperature sweeps (P-21). Checklist: P-9, P-11, P-20, P-21.

**Strongest reading.** Loading produces a weaker and then a much stronger superconducting screening signal than before contact; whether the weak stage is loss of superconductivity is open.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; p. 5; C-001
- **Would settle it:** Fixed-load temperature sweeps with an independent thermometer on the sensor tip.
- **Summary:** Signal loss and recovery are seen; a superconducting origin of the loss is not isolated.

### C-05: Superfluid density

**Claim (verbatim).** "not only is the superconducting strength (i.e., superfluid density) reduced at low stress and enhanced at high stress" (p. 7)

**Internal evidence.** The signal is a mutual inductance that depends on geometry, on the penetration depth against the 3 µm radius, and on whatever the surrounding superconducting crystal contributes. No model, geometry correction or background subtraction is given.

**Literature.** The penetration depth of optimally doped Nb:SrTiO3 is about 0.87 µm and depends on doping [C-017], so the pillar is not in a regime where the signal is simply proportional to the superfluid density.

**Alternatives.** Geometry and background changes alter the signal at fixed superfluid density.

**Standard practice.** A forward model of the sensor–pillar coupling (P-20). Checklist: P-20, P-19.

**Strongest reading.** The screening signal changes; the size of any superfluid-density change is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 5, 7; C-017
- **Would settle it:** Model or measure the coupling at contact, and subtract the signal of the surrounding crystal.
- **Summary:** The raw coupling signal is never converted to a superfluid density.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04
- Registry changes made in this phase: none
