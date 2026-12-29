# Phase 3: Group D, Powder field dependences

### D-01: Powder curves are nonlinear and U-shaped

**Claim (verbatim).** "Figure 2 shows the nonlinear U-shaped EPR spectra of the powder from a magnetic field up to 6000 Oe at temperatures from 3.6 K to 25 K, as well as at a temperature of 295 K." (Sec. 3.1, p. 3)

**Internal evidence.** Three traces of 4096 points, high at both ends and lower in the middle, with a narrow resonance near 3340 Oe at 3.6 and 25 K.

**Literature.** Not needed.

**Alternatives.** The shape could belong to background; that bears on interpretation, not on this observation.

**Standard practice.** Settings should be given (P-6). (checklist P-2)

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** Fig. 2 shows broad curved traces at all three temperatures.

### D-02: Powder curves resemble the superconducting crystal's

**Claim (verbatim).** "These dependences are similar to the U-shaped dependences of the superconducting single crystal in Figure 1." (Sec. 3.1, p. 3; Conclusion 1a)

**Internal evidence.** Both fall and rise again. They differ in the features that mark superconductivity in the crystal: its curvature vanishes above Tc (Fig. 1), while the powder's never does: the 25 K and 295 K traces have nearly the same shape (correlation 0.986 from the digitized points; 0.92 between 3.6 and 295 K), the 295 K one about 1.9 times larger. At 295 K the powder minimum is near 3400 Oe, the crystal's near 1750-2350 Oe. The crystal shows negative then positive low-field signal (Fig. 5); the powder does not (Fig. 4). The paper notes several of these differences.

**Literature.** [15] treats the sign change near zero field as part of the superconducting signature [C-015].

**Alternatives.** An instrumental or normal-state background, rescaled by resonator loading and tuning, could give the same shape at 25 and 295 K (judgement).

**Standard practice.** A background measurement (P-4). (checklist P-4, P-5)

**Strongest reading.** A broad U-like shape is common to both sets; nothing more.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1, 2, 4, 5; C-015
- **Would settle it:** Spectra of the empty resonator on the same scale.
- **Summary:** Both are broadly U-shaped, but the powder lacks the crystal's temperature dependence and near-zero behaviour.

### D-03: Absorbed power rises monotonically with field

**Claim (verbatim).** "From the P (H) dependence, it follows that microwave power absorption in the powder sample increases nonlinearly as the field increases from zero to 6000 Oe." (Sec. 3.1, p. 3; Fig. 3b)

**Internal evidence.** Point by point, Fig. 3a equals the 295 K trace of Fig. 2 plus a constant of about 2.2e5 a.u. (correlation 0.9995; residual 5e3 on a 6e5 span). The constant is minus the trace's minimum, so Fig. 3a touches zero there. Integrating Fig. 3a gives Fig. 3b (1.35e9 at 6000 Oe). Integrating the Fig. 2 trace gives a curve that rises to about +1.9e8 near 1000 Oe, falls to -1.9e8 near 4600 Oe and ends near zero. A constant in dP/dH adds a straight line to P(H), here ending about seven times above the largest excursion of the other integral. See figures/offset.png.

**Literature.** No source needed.

**Alternatives.** The absolute baseline of dP/dH is not known: each powder trace in Fig. 2 averages to about zero, which suggests a removed baseline. The monotonic rise is set by the choice of constant. Fig. 2 as plotted would give a non-monotonic P(H), but if its baseline was removed, neither figure fixes the sign of dP/dH.

**Standard practice.** An integration needs a measured baseline (P-6). The offset is not mentioned. (checklist P-2, P-3, P-6)

**Strongest reading.** The data fix P(H) only up to an unknown linear term.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3
- **Would settle it:** Raw spectra with an empty-resonator baseline, and the baseline used before integration.
- **Summary:** Fig. 3a is the Fig. 2 trace plus an unmentioned constant, which alone makes the integral monotonic.

### D-04: P(H) explained by vortex density

**Claim (verbatim).** "This process in the powder is similar to the change in the EPR signal in a FeSe single crystal and can be explained by a similar change in vortex density." (Sec. 3.1, p. 3)

**Internal evidence.** Rests on the shape of Fig. 3b (D-03).

**Literature.** Not needed.

**Alternatives.** Any field-dependent loss, or the added constant itself.

**Standard practice.** A quantitative vortex-dissipation model against a baselined P(H). (checklist P-5)

**Strongest reading.** None beyond a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: Figs. 2, 3
- **Would settle it:** As D-03.
- **Summary:** It explains a monotonic rise that the data do not fix.

### D-05: Unchanged U shape means Tc above 295 K

**Claim (verbatim).** "The preservation of the U-shaped shape of the MFDS powder field at a temperature of 295 K indicates that the Tc of the powder is above 295 K." (Sec. 3.1, p. 4)

**Internal evidence.** The 25 and 295 K traces have almost the same shape (correlation 0.986), though the 295 K one is about 1.9 times larger, and no temperature at which anything vanishes is shown. No temperature between 25 and 295 K was reported.

**Literature.** No outside support.

**Alternatives.** Resonator, holder or normal-state background, which need not depend on sample temperature. Nothing excludes it.

**Standard practice.** Onset of a signal on cooling or heating, Meissner signal, zero resistance (P-7). (checklist P-4, P-5, P-7)

**Strongest reading.** The powder measurement gives a broad curve at 295 K.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Would settle it:** Magnetization M(T) of the powder from 2 to 350 K in field-cooled and zero-field-cooled runs.
- **Summary:** A shape that does not change with temperature is also what a non-superconducting background gives.

### D-06: Powder minimum at 3400 Oe, broadened resonance

**Claim (verbatim).** "the powder's MFDS minimum is at 3400 Oe, there is no resonance at 1300 Oe, and the resonance at 3400 Oe at T = 295 K is greatly broadened." (Sec. 3.1, p. 4)

**Internal evidence.** At 295 K the minimum is near 3400 Oe. At 3.6 and 25 K the broad minimum is flatter, about 2000-3500 Oe, with a narrow resonance near 3340 Oe. No low-field resonance is visible.

**Literature.** Not needed.

**Alternatives.** The broad 295 K dip could be a ferro- or ferrimagnetic resonance of a secondary phase [C-018].

**Standard practice.** Line-shape analysis after baseline subtraction. (checklist P-2)

**Strongest reading.** No narrow low-field resonance; a broad feature near 3400 Oe at 295 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Would settle it:** Frequency dependence (Q band) of the 3400 Oe dip.
- **Summary:** The minimum holds at 295 K only; reading that broad dip as a broadened resonance is untested.

### D-07: Surface oxide on particles

**Claim (verbatim).** "there is a non-superconducting oxide on the surface of the powder particles" (Sec. 3.2, p. 4)

**Internal evidence.** The basis is that Fig. 4 values are all positive. Signal zero depends on the baseline (see D-03). No surface analysis.

**Literature.** Not needed.

**Alternatives.** Baseline offset; holder.

**Standard practice.** XPS or XRD. (checklist P-11)

**Strongest reading.** Oxidation is plausible for an air-exposed powder; not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** XPS or XRD of the powder.
- **Summary:** The sign of a signal with an arbitrary baseline cannot show an oxide.

### D-08: Powder signal nonlinear at 25 K

**Check.** Figs. 2 and 4 show it. Checked against paper: Figs. 2, 4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figs. 2 and 4 show it.

### D-09: Powder superconducting above 3 x 8 K

**Claim (verbatim).** "the powder is superconductor at temperatures three times higher than the crystal's Tc." (Sec. 3.2, p. 4; abstract)

**Internal evidence.** Signal persists with much the same shape from 3.6 to 25 K (correlation 0.95), well above 8 K, where the crystal's signal is flat.

**Literature.** Protonated FeSe by electrochemical gating can reach 44 K [C-008], so superconductivity at 25 K is not implausible for a suitably doped sample; that is a different preparation.

**Alternatives.** Background or magnetic secondary phases.

**Standard practice.** Magnetometry or transport. (checklist P-4, P-7, P-12)

**Strongest reading.** Unknown: the data neither show nor exclude superconductivity at 25 K.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 2, 4
- **Would settle it:** M(T) and resistance of the powder.
- **Summary:** A nonlinear signal at 25 K is not a test of superconductivity; no transition is seen.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-05
- Registry changes made in this phase: none
