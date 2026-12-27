# Group F: Strain-gradient model and conclusions

### F-01: Fit lengths

**Claim (verbatim).** "the fitting yields ts≈1.61 nm and tr≈41.4 nm, indicating that lattice distortion is established within the first few nanometers of growth" (p.10, Eq. (4), Fig. 1(f))

**Internal evidence.** With ts and tr fixed, a linear fit of Eq. (4) to the five read c values reproduces the curve (c0 = 0.64 Å, c∞ = 5.73 Å, residuals ≤0.016 Å). Four parameters for five points; no uncertainties.

**Literature.** Not needed.

**Alternatives.** Other two-length forms would fit as well; the profile c(z) itself is not measured.

**Standard practice.** Depth-resolved strain or more thicknesses.

**Strongest reading.** The averaged c(t) is consistent with this profile.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (3), (4), Fig. 1(f)
- **Would settle it:** Uncertainties and depth-resolved strain.
- **Summary:** Fit reproduces; lengths are weakly constrained and the depth profile is assumed.

### F-02: Gradient reversal

**Claim (verbatim).** "The calculated gradient is positive for the 3 nm film but becomes negative for thicker films, indicating a reversal of the structural asymmetry across the film thickness." (p.11, Eq. (5))

**Internal evidence.** The sign change exists only for the local derivative at the top surface, z = t: the gradient vanishes at z* = ts ln(1 + tr/ts) = 5.3 nm. The asymmetry of the film is not that number. Eq. (3) gives c(t) - c(0) = c0(1 - e^(-t/ts)) e^(-t/tr) > 0 for every t: with the fit, +0.50, +0.54, +0.50, +0.40, +0.24 Å at 3, 6, 10, 20, 40 nm. So the average gradient is positive for all films. The top half is more distorted than the bottom half at 3, 6 and 10 nm (by +0.23, +0.20, +0.11 Å); this flips only between 10 and 20 nm, whereas the torque flips between 3 and 6 nm. At 6 nm the gradient is positive over the first 5.3 of 6 nm.

**Literature.** A gradient torque depends on the difference of the spin current at the two boundaries in [C-002].

**Alternatives.** (i) 'Gradient' may mean the local slope at the top surface, z = t: that does change sign, but it does not show a reversed asymmetry across the film. (ii) Unequal spin absorption at the two boundaries, β_t σ(c(t)) - β_0 σ(c(0)) as in [C-002], could move the zero crossing. But for any σ rising with c and thickness-independent β, no choice gives a 3 nm sign opposite to all of 6, 10 and 20 nm: Eq. (3) gives c(20 nm) < c(3 nm) < c(6 nm). Thickness-dependent β is not in the paper. (iii) A symmetric spin-diffusion weighting (lengths 0.5-10 nm, this review's estimate) keeps one sign at 3 and 6 nm.

**Standard practice.** Compute net spin accumulation from σ(c(z)) across the film (P-14). Doing this with the Fig. 4(b) values gives top-minus-bottom SHC of +200, +290, +160 Ω-1 cm-1 at 3, 6, 10 nm: no reversal between 3 and 6 nm (linear interpolation, extrapolated above 6.21 Å where c(z) reaches 6.27; holding SHC constant outside the calculated range gives +190, +160, +100).

**Strongest reading.** The fitted profile has a local maximum near 5 nm; the film-integrated asymmetry keeps its sign across the observed torque reversal.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eq. (3), Eq. (5), Fig. 1(f), Fig. 4(b); C-002
- **Would settle it:** A drift-diffusion calculation of net torque from σ(c(z)) for each thickness.
- **Summary:** The paper's own profile gives the same sign of film-integrated asymmetry at 3 and 6 nm.

### F-03: Top-to-bottom shift

**Claim (verbatim).** "the dominant contribution to spin current generation changes from the top region of the film to the bottom region, leading to a reversal of the effective bulk SOT polarity." (p.11)

**Internal evidence.** Under Eq. (3) and the fitted constants, spin-current generation (SHC of Fig. 4b evaluated on c(z)) is larger in the top half than the bottom half at 3, 6 and 10 nm, and larger in the bottom half only at 20 and 40 nm. The torque sign flips between 3 and 6 nm and is the same at 6, 10 and 20 nm, so neither onset nor sign pattern matches.

**Literature.** See [C-002] for the boundary-difference form.

**Alternatives.** 'Dominant region' could mean where c(z) peaks (z = 5.3 nm, in the lower half only for t above 10.6 nm) or thin layers at the two surfaces; neither changes side between 3 and 6 nm. The boundary-weighting reply is treated under F-02. Interface torques (D-02).

**Standard practice.** Quantitative torque model (P-14).

**Strongest reading.** None beyond the existence of a non-uniform profile as a hypothesis.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** F-02
- **Basis:** paper: Eq. (3), Fig. 4(b), Fig. 3(d)
- **Would settle it:** Same calculation as F-02.
- **Summary:** The model's top/bottom dominance does not change at the observed reversal thickness.

### F-04: Not from SHC sign

**Claim (verbatim).** "the reversal of SOT polarity does not originate from a sign change of the SHC" (Abstract)

**Internal evidence.** Within the model SHC stays positive from c = 5.77 to 6.21 Å. The calculation uses a uniform cell of fixed composition, with no disorder specific to thin films and no interfaces; SHC of the real films is not measured.

**Literature.** Sign inversion of self-induced torque with crystal direction in Co2MnGa [C-002] shows the effective sign can depend on details not captured by one component.

**Alternatives.** Sign change from order, composition or Fermi-level shift in the 3 nm film.

**Standard practice.** Calculations with disorder or a measurement.

**Strongest reading.** Tetragonal distortion alone, in the modelled cell, does not change the SHC sign.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); C-002
- **Would settle it:** Disorder- and composition-resolved SHC, or measured spin Hall sign of 3 nm film.
- **Summary:** Shown only for distortion in an idealized bulk cell.

### F-05: Distortion-induced symmetry breaking

**Claim (verbatim).** "but rather from lattice distortion induced symmetry breaking that modifies the conversion of spin current into a net bulk SOT, thereby controlling its polarity." (Abstract)

**Internal evidence.** The argument is the gradient model of F-02 and F-03, which does not produce the reversal. This defeats the offered explanation, not every possible distortion-related one (for example thickness-dependent boundary absorption), so the claim is unshown rather than disproved. The paper says 'we suggest' on p.2 but 'we demonstrate' in the abstract. No depth-resolved measurement of distortion exists, and interfaces and composition are not excluded (D-02, D-05, D-06).

**Literature.** [C-002] proposed strain-gradient self-torque in Co2MnGa, with strain relaxing from the substrate.

**Alternatives.** Competing interface and bulk torques reproduce the measured ξDL trend (D-02).

**Standard practice.** Test of prediction with depth-resolved strain.

**Strongest reading.** A depth-varying distortion is a hypothesis not yet tested.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** F-02
- **Basis:** paper: Eq. (3), Fig. 3(d); C-002
- **Would settle it:** Depth-resolved strain plus film-integrated torque model.
- **Summary:** The offered model does not reverse sign where the data do.

### F-06: Strain-controlled reversal

**Claim (verbatim).** "achieve lattice strain-controlled reversal of SOT polarity" (Abstract)

**Internal evidence.** Only thickness is varied. Strain is not controlled independently, in-plane strain is not measured, and the sign of the torque does not follow c (D-09). Thickness also changes interfaces, Ms and coercivity.

**Literature.** Not needed.

**Alternatives.** Interface/bulk competition controlled by thickness.

**Standard practice.** Vary strain at fixed thickness (buffer lattice constant).

**Strongest reading.** The torque polarity reverses with film thickness.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1(f), Fig. 3(d)
- **Would settle it:** Fixed-thickness films on buffers with different lattice constants.
- **Summary:** Thickness-controlled reversal is shown; strain control is not.

### F-07: New degree of freedom

**Claim (verbatim).** "These results establish strain-controlled structural symmetry as an additional degree of freedom for tuning bulk SOT in magnetic single layers." (Abstract)

**Internal evidence.** This needs the strain-gradient mechanism (F-05) and independent control of strain (F-06); neither is established.

**Literature.** Strain-gradient control of self-induced torque was already proposed in Co2MnGa [C-002].

**Alternatives.** As F-05.

**Standard practice.** Direct manipulation of strain.

**Strongest reading.** Self-torque polarity in this alloy depends on thickness. That is the reversal (F-06), not a narrower form of a claim about strain-controlled symmetry as a tuning parameter, so no form of this claim remains.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** F-05
- **Basis:** paper: Fig. 3(d), Eq. (3); C-002
- **Would settle it:** Fixed-thickness strain tuning that flips the sign.
- **Summary:** Rests on an unestablished mechanism and uncontrolled strain.

## Group F summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-02
- Registry changes made in this phase: none
