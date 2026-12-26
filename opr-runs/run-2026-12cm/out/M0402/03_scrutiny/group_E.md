# Phase 3: Group E, Relation to local structure

### E-01: f correlates negatively with fluctuation

**Claim (verbatim).** "The most robust correlation is the negative correlation between f and V , which is significant at 558, 563 and 568 K (ρ = −0.19, −0.12 and −0.11, respectively)" (III D, p. 6)

**Internal evidence.** Values agree between text, Fig. 6 and supplement III. The effect size is small (rho^2 at most 0.04).

**Literature.** None.

**Alternatives.** Whether f and V share a measurement artefact is judged under E-02 to E-05.

**Standard practice.** Positions overlap, handled by the toroidal-shift test. (items P-12, P-13)

**Strongest reading.** As written, as a statistical association within one field of view.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; Fig. S21; SM III
- **Summary:** The weak correlation is reported with surrogate and FDR tests.

### E-02: Higher order goes with larger slow contribution

**Claim (verbatim).** "Positions with a higher degree of structural order show a larger contribution from the slow component" (Abstract; V, p. 8)

**Internal evidence.** Median f 0.55 to 0.38 between lowest and highest V quintiles.

**Literature.** [32], [33] (not opened) are cited for V as order.

**Alternatives.** f and V come from the same frames; V sets the speckle signal and hence the noise of g, which can bias a six-parameter fit; V may also follow thickness. No injection test at fixed true f and varying V.

**Standard practice.** Null test for fit bias with V (P-6). (items P-6, P-13)

**Strongest reading.** At 558-568 K, positions with higher speckle contrast tend weakly to have smaller fitted f.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: III D; IV; SM III
- **Would settle it:** Synthetic data with constant f and the measured V-dependent noise, run through the same pipeline.
- **Summary:** The data show a weak f-V association; V as structural order and its independence from fit bias are not tested.

### E-03: Two-component relaxation linked to local structure

**Claim (verbatim).** "which indicates that the two-component relaxation is linked to the local atomic structure." (Abstract; V, p. 8)

**Internal evidence.** The correlated quantity is f, the weight between the two components, also among two-component positions only (rho = -0.21 at 558 K), which is a link of the two-component relaxation to V in that sense. The paper reports no association of the one- versus two-component classification with any structural parameter.

**Literature.** None.

**Alternatives.** One process whose rate depends on structure would also give structure-dependent fit parameters.

**Standard practice.** Compare V of one- and two-component positions (P-13). (items P-6, P-8)

**Strongest reading.** Fitted fast-weight has a weak association with speckle contrast, subject to the fit-bias question of E-02.

- **Headline:** yes
- **Blocked by:** E-02
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: III D; Fig. 6
- **Would settle it:** The fit-bias test of E-02; comparing V at one- and two-component positions would extend the link to the existence of two components.
- **Summary:** The link is a weak f-V association that rests on E-02 and does not extend to whether two components occur.

### E-04: Longer fast time where more ordered

**Check.** The sentence is accurate. The conclusion's "longer tau_fast" omits that at 558 K it is not significant after correction, and that 573 K values are elsewhere called reference only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: III D; Fig. 6
- **Summary:** Stated with its limit of significance; Fig. 6 shows no asterisk for tau_fast at 558 K.

### E-05: f follows the structure of the same time interval

**Claim (verbatim).** "this result shows directly that f follows the structure present during the same time interval, consistent with the temporal change of the structure (Sec. III B)." (SM III C)

**Internal evidence.** f maps of halves uncorrelated (0.03, 0.02, 0.01); within-half f-V -0.11 to -0.18; cross-half below 0.07. The bound sqrt(r_ff r_VV) assumes independent errors in f and V.

**Literature.** None.

**Alternatives.** Any error common to f and V from the same frames violates that assumption and gives this pattern with no real change of f. The structure does change (Fig. S4), which is independent support for that, but not for f tracking it.

**Standard practice.** Estimate f and V from interleaved frames (odd for one, even for the other). (items P-6)

**Strongest reading.** Structure changes during the measurement; whether f tracks it is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM III C
- **Would settle it:** Interleaved-frame estimation of f and V.
- **Summary:** Within-half but not cross-half correlation is equally what shared-frame noise or bias would produce.

### E-06: Observed correlations are lower bounds

**Claim (verbatim).** "The underlying correlation between the local structure and the relaxation is therefore likely to be stronger than that obtained in the present measurement." (SM III D; IV; V)

**Internal evidence.** Noise in f is large (split-half 0.01-0.03).

**Literature.** None.

**Alternatives.** Correlated errors can create as well as reduce correlation.

**Standard practice.** As E-05. (items P-6)

**Strongest reading.** If errors are independent, the true association is stronger.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM III A-D
- **Would settle it:** As E-05.
- **Summary:** Attenuation holds only for errors independent between the two variables.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
