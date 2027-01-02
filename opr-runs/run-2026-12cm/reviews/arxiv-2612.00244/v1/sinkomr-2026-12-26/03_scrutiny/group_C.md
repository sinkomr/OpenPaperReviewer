# Group C: surface susceptibility model

### C-01: a reduced surface term matches the thin flakes better

**Claim (verbatim).** "with the best-fit susceptibilities … χbulk = 1.06χGaAs and ∆χsurf = −0.66χ of the surface model, the prediction better matches this below-10-nm anomaly." (p. 4, symbols simplified)

**Internal evidence.** Fig. 3c. In my rebuild, the RMS of log10(model/data) over the seven points below 10 nm is about 0.47 for the no-surface all-heights curve and 0.27 with both surfaces. Much of the gain is from the 3.5 nm point; at 6.1 and 6.6 nm the no-surface curve is closer. No goodness of fit or parameter uncertainty is given, and d_surf is fixed (P-15, P-17).

**Literature.** Surface-bulk models are established [C-005].

**Alternatives.** A dead top layer (C-02) fits as well.

**Standard practice.** Report residuals and uncertainties for the two extra parameters.

**Strongest reading.** The claim as written: the fit is better.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Adding the surface term improves the thin-flake match.

### C-02: the dead-layer model fits as well

**Check.** My rebuild gives about the same RMS log residual for both (0.28 and 0.27). Both miss the 3.5 and 7.3 nm points by factors of about 2 to 3 (P-15).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The two surface models are not distinguished.

### C-03: minimal impact above 10 nm

**Claim (verbatim).** "they have minimal impact on samples thicker than this cutoff." (p. 5)

**Internal evidence.** At fixed χbulk, a rebuild with the paper's both-surface parameters gives I(with)/I(without) = 0.57 at 10 nm, 0.64 at 12 nm, 0.71 at 15 nm, 0.79 at 20 nm and 0.96 at 37 nm. Against the no-surface fit for flakes above 10 nm (0.99 χGaAs, Fig. 2 caption) the two best fits differ by 35% at 10 nm, 19% at 15 nm and 9% at 20 nm. The paper states that above 10 nm the fits differ mainly by a scale factor (p. 5): the term is absorbed by raising χbulk from 0.99 to 1.06. The paper's Fig. 3b, for Δχ = +χbulk, shows about +58% at 15 nm (rebuild: factor 1.57) (P-4).

**Literature.** Not needed.

**Alternatives.** Refitting χbulk absorbs much of the term.

**Standard practice.** Show the effect at fixed bulk value.

**Strongest reading.** Above about 15 to 20 nm the effect is small; just above 10 nm it is still tens of percent, partly absorbed by refitting χbulk.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b,c; p. 5
- **Would settle it:** residuals and fitted χbulk with and without the surface term, at 10 to 40 nm.
- **Summary:** Just above 10 nm the term is still tens of percent; the conclusions about where it matters most stand.

### C-04: surface signature is primarily below 10 nm

**Claim (verbatim).** "the primary experimental signature of surface susceptibility is in samples thinner than 10 nm" (abstract)

**Internal evidence.** Fig. 3d puts the half maximum at 7.8 nm. For films thin against the phase length the surface share is about 2 d_surf/d, so the half point sits near 4 d_surf. A rebuild gives 2.7, 4.0, 7.9, 11.8 and 15.5 nm for d_surf = 0.67, 1, 2, 3 and 4 nm. The paper states its choice, d_surf = 2.0 nm, one unit cell (p. 4); its top-surface fit gives 1.75 nm. A shallower region only moves the boundary lower; a deeper one, which the paper does not consider, would move it above 10 nm (P-10).

**Literature.** Not needed.

**Alternatives.** Not an observational claim; it is a property of the model.

**Standard practice.** Sweep the assumed depth.

**Strongest reading.** The claim as written, for the surface depth the paper states (about 2 nm or less): the relative weight of the surface term is largest below roughly 8 to 10 nm.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4 (d_surf), Fig. 3d
- **Summary:** Follows from the model for the stated surface depth of about 2 nm; the boundary would scale with a deeper one.

### C-05: earlier surface-bulk models omitted interference

**Claim (verbatim).** "This provides an alternative interpretation to previous bulk-surface interference models which did not account for cavity interference [31, 40]." (p. 5)

**Internal evidence.** The paper does not apply its model to InSe or 3R-MoS2 data.

**Literature.** The InSe work uses Fresnel coefficients and a complex index and states that phase matching is ignored for 9 to 25 nm flakes on quartz [C-005]; whether multiple reflections of the pump enter is in its SI, not opened. The 3R-MoS2 work was read as an abstract: a bulk term plus interface interaction [C-006].

**Alternatives.** The earlier interpretations may hold for their substrates and wavelengths.

**Standard practice.** Refit the earlier data.

**Strongest reading.** The framework could be applied to those materials.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-006
- **Would settle it:** refitting the published InSe and 3R-MoS2 data with the present model.
- **Summary:** No reinterpretation of the earlier data is actually carried out.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
