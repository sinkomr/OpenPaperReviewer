# Scrutiny, group C: Electronic structure within a domain

### C-01: Remote-band gaps of ∼40 meV

**Claim (verbatim).** "each hosting flat bands separated from remote bands by large gaps of ∼ 40 meV." (Abstract)

**Internal evidence.** The shaded windows of Fig. 3d,e, which the caption calls the "low-LDOS intervals", span about −14 to +24 meV (∼38 meV, ν = −4) and −17 to +31 meV (∼48 meV, ν = +4). The text says 'an interval spanning tens of meV' (p. 4), and S4 states that the hole-side minimum keeps a larger residual background. No edge criterion, uncertainty or number of domains is given. Digitizing the domain curves, the width below a threshold of 0.15, 0.2 and 0.3 nS is about 24, 31 and 40 meV at ν = −4 and 43, 47 and 53 meV at ν = +4 (estimates of this review). At Vg = 0 (Fig. 2c) the regions between flat and remote peaks are broad minima. The calculated gaps are wider, about 57 and 70 meV in Fig. 3c and 65-80 meV in Fig. 2a,d; the paper does not compare widths.

**Literature.** [25] gives ∼100 meV at the magic angle [C-002]; an STM preprint on HTG reports ∼100 meV [C-001]. Neither bears out the particular value of 40 meV, which is a measurement on this sample.

**Alternatives.** Lifetime broadening and inelastic tunnelling (the paper's own suggestion) or tip-induced gating could narrow the apparent gap; none is quantified.

**Standard practice.** State the edge criterion and its result for both gaps and several domains (P-17). (P-3, P-11, P-12, P-17)

**Strongest reading.** The claim as written, read as an approximate width of the suppressed-conductance windows in Fig. 3d,e.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 3d,e, S4; review digitization
- **Summary:** Fig. 3d,e show suppressed-conductance windows of about 38 and 48 meV, consistent with ∼40 meV; no edge criterion or uncertainty is given and the width depends on threshold.

### C-02: Site dependence of spectra

**Claim (verbatim).** "The measured dI/dV spectra at zero gate voltage (Fig. 2c), which are proportional to the local density of states (LDOS), reproduce the main stacking-dependent features of the calculated surface LDOS at neutral filling (Fig. 2d)." (p. 3)

**Internal evidence.** Flat band: both rank AAB highest; experiment has ABA above BAA, theory ABA slightly above BAA. Remote bands: experiment ranks BAA far highest (2.35 nS against 1.7 nS at −124 mV; 1.65 against 0.97 nS at +126 mV), while Fig. 2d ranks AAB at or above BAA at both remote peaks (about 0.34 against 0.26 and 0.50 against 0.35, ±0.03). The text does not mention this.

**Literature.** The Methods cite ref. 48 for using dI/dV as a proxy for LDOS under stated assumptions; that reference was not opened.

**Alternatives.** A constant-current setpoint at 200 mV rescales each site's spectrum by its own integrated LDOS, which can change the site ordering away from the flat band; not discussed.

**Standard practice.** Normalized spectra or a setpoint check would separate this. (P-13, P-19)

**Strongest reading.** Peak positions and the flat-band site ordering agree; the remote-band site ordering does not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c,d
- **Would settle it:** Compare setpoint-normalized spectra with calculation including the integration window.
- **Summary:** Flat-band contrast agrees; remote-band site ordering is opposite to the calculation.

### C-03: Energy offset and its cause

**Claim (verbatim).** "The approximately 10 meV energy shift between experiment and theory arises from unintentional doping" (p. 3)

**Internal evidence.** The dashed lines drawn in Fig. 2c,d to mark the offset are about 17 meV apart (−124/−108, −3/+14, +127/+143 meV, ±3). Peak to peak the offset is about 7 meV for the AAB flat band and 14-23 meV for the remote peaks. The middle line in Fig. 2c does not sit on the measured flat-band peak (+14 mV).

**Literature.** [42] reports doping inhomogeneity in twisted bilayers [C-014]; [41] was not examined.

**Alternatives.** A non-rigid difference between model and sample (twist, strain, interaction, model parameters) also shifts peaks by different amounts; the spread of offsets shows the shift is not rigid.

**Standard practice.** A gate-dependence fit would fix the neutrality point. (P-12)

**Strongest reading.** Experiment and model are offset by roughly 5-20 meV depending on the feature; doping is one possible contributor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,d
- **Would settle it:** Locate charge neutrality from the gate map and compare peak positions individually.
- **Summary:** Offset varies by feature and the drawn lines differ by about 17 meV; cause untested.

### C-04: Interior conductance near noise floor

**Check.** The Fig. 3e inset shows 0.015-0.04 nS with standard deviations of about 0.03 nS after subtracting the 0.07 nS tip-retracted background (Fig. S5).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4
- **Summary:** The residual is about one standard deviation from zero.

### C-05: No correlated features resolved

**Check.** The gate map of Fig. S4a shows features shifting smoothly with no new splittings at the resolution plotted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Summary:** Consistent with the gate map shown.

### C-06: Why gaps are not hard

**Claim (verbatim).** "This behavior arises from finite excitation lifetimes and inelastic tunneling far from the Fermi level with possible contributions of incoherent states." (p. 4)

**Internal evidence.** No lineshape analysis, linewidth estimate or inelastic signature is shown.

**Literature.** None cited.

**Alternatives.** Disorder broadening, tip-induced band bending, setpoint effects and real in-gap density are not considered.

**Standard practice.** A lifetime estimate from the peak widths would be the minimum. (P-7)

**Strongest reading.** A plausible suggestion.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** Fit the peak lineshapes against bias and check whether the floor scales with energy from E_F.
- **Summary:** Stated as the cause with no analysis.

### C-07: Flat-band weight by site

**Check.** Fig. 2e and the flat-band peaks of Fig. 2c agree.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 2e
- **Summary:** Map and spectra agree.

### C-08: Model Chern numbers

**Check.** Matches C = ±(1, −2) of [25] [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a caption
- **Summary:** Agrees with the published model.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
