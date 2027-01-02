# Phase 3: Group A, Method and model

### A-01: Line heater and large offsets

**Claim (verbatim).** "Frequency-domain thermoreflectance (FDTR) with a line-shaped optical heater confines the heat flow perpendicular to the line, and its beam-offset variant (BO-FDTR), which probes at offsets much larger than the beam widths, is highly sensitive to in-plane heat flow." (Abstract)

**Check.** Holds for a line long compared with μ, which the paper says (Secs. 2.3, 4.3); consistent with [C-001] and [C-004].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 1-3; C-001
- **Summary:** Established for long lines.

### A-02: Multilayer finite-length model

**Claim (verbatim).** "we develop a multilayer Green’s function analysis that accounts for the finite heater length" (Abstract; Sec. 2.4, Eqs. 7-14)

**Check.** Eqs. 12-14 follow from the Fourier transforms stated (top-hat along the line, Gaussians elsewhere) on the Feser formalism [C-010]. The reviewer implemented the same physics independently and the behaviour in Figs. 4 and 5 is reproduced in order and scale.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 7-14; C-010
- **Summary:** The model is correctly constructed for isotropic layers.

### A-03: Insensitivity to beam widths

**Claim (verbatim).** "by restricting the fit to large offsets with a free constant at each frequency, the analysis becomes insensitive to the beam widths" (Abstract; Secs. 3.3, 4.4)

**Check.** The reviewer perturbed w_pu and w_pr in the two-layer model on the Fig. 6 offset and frequency grid with free constants removed: a 1 % change in w_pu moves fitted k_glass by 0.01 % and k_Au by less than 0.001 %; w_pr less. This agrees with Fig. 5c,f. The highlight extends this to spot "shape", which is not tested; that is a note only.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5c,f
- **Summary:** Confirmed by an independent perturbation of the model.

### A-04: Product method

**Claim (verbatim).** "robust measure that compensates for the effect of heat losses" (Sec. 2.1)

**Check.** For a 1D fin with loss rate Γ, q² = (iω+Γ)/D, so the product of the two slopes is ω/(2D) exactly: D_A = D[1-Γ/ω+...], D_φ = D[1+Γ/ω+...]. Matches [C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 3; C-006
- **Summary:** Correct for linear heat loss on a long line.

### A-05: Phase slope across dimensionalities

**Claim (verbatim).** "as the heat flow dimensionality increases from 1D to 2D or 3D, the phase slope at sufficiently large distances from the heater remains −1∕𝜇" (Sec. 2.2)

**Check.** Real geometric prefactors do not change the phase; asymptotically correct for isotropic media.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 2, 5, 6
- **Summary:** Follows from the closed-form solutions.

## Group A summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03
- Registry changes made in this phase: none
