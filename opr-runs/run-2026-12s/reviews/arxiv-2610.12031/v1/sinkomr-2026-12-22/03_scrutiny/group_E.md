# Group E: Gradient model and headline interpretation

### E-01

**Claim (verbatim).** "the fitting yields ts≈1.61 nm and tr≈41.4 nm, indicating that lattice distortion is established within the first few nanometers of growth" (p. 11, Eqs. (3)-(5))

**Internal evidence.** Refit of Eq. (4) to values read from Fig. 1f: with the paper's t_s and t_r, c0 = 0.64 A and c_inf = 5.73 A; a least-squares search gives t_s = 1.15 nm, t_r = 67 nm (c0 = 0.74 A, c_inf = 5.59 A) with a smaller residual. Both c_inf are below the cubic 5.77 A although c_inf is called the fully relaxed constant.

**Strongest reading.** A short build-up length and a much longer decay length describe the points.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (3)-(4), Fig. 1f
- **Would settle it:** Fit uncertainties and more thicknesses.
- **Summary:** Five points and four parameters leave the lengths weakly fixed; c0 and c_inf are not reported.

### E-02

**Claim (verbatim).** "The calculated gradient is positive for the 3 nm film but becomes negative for thicker films, indicating a reversal of the structural asymmetry across the film thickness." (p. 11, Eqs. (3)-(5))

**Internal evidence.** Eq. (3) gives c(0) = c_inf and c(z) > c_inf for all z > 0, so c(t) - c(0), the integral of dc/dz across the film, is positive for every t. With t_s = 1.61, t_r = 41.4 nm the slope is zero at z* = t_s ln[(t_s+t_r)/t_s] = 5.3 nm and negative above it. For the 6 nm film the slope is positive over 88 % of the thickness. Mean c in the upper half minus the lower half is +0.23, +0.20, +0.12, -0.02 A at 3, 6, 10, 20 nm. So 6 and 10 nm have the same asymmetry sense as 3 nm but the opposite torque sign. Only the slope at z = t is positive at 3 nm and negative at 6-20 nm. Eq. (5) is also printed with t in its second exponent.

**Alternatives.** A model in which only the slope at the free surface sets the torque is neither stated nor derived.

**Literature.** In the self-induced-torque relation used for Co2MnGa, the gradient integrated over the film is the difference between its two ends, each weighted by its interface [C-001]. For c, that difference is positive at every thickness here.

**Strongest reading.** The local slope at the free surface changes sign near 5 nm.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eqs. (3)-(5), p. 11; C-001
- **Would settle it:** A stated weighting of the local spin-current source over depth, evaluated at each thickness, with a predicted xi(t).
- **Summary:** By the paper's own profile, c at the top exceeds c at the substrate for every thickness; only the local slope at the top surface changes sign.

### E-03

**Claim (verbatim).** "the reversal of SOT polarity does not originate from a sign change of the SHC, but rather from lattice distortion induced symmetry breaking that modifies the conversion of spin current into a net bulk SOT" (Abstract)

**Internal evidence.** The calculation suggests a uniform-film SHC component keeps its sign (D-04). That does not show the reversal comes from a gradient: the gradient argument fails on its own equations (E-02), no xi(t) is predicted, and no film varies the gradient at fixed thickness.

**Alternatives.** Interface torques (C-06), composition gradients (C-11; C-12 unseen), other SHC components (D-04), ferrimagnetic moment balance [C-010]. None is excluded by data in the main text.

**Literature.** A thickness-dependent distortion profile as a source of self-induced torque was proposed, and probed with cap and thickness, in Co2MnGa [C-001].

**Strongest reading.** A distortion gradient is one hypothesis for part of the torque.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-02
- **Basis:** paper: Eqs. (3)-(5); Fig. 3d; C-001; C-010
- **Would settle it:** Films of fixed thickness with engineered c profiles, plus interface controls.
- **Summary:** The gradient profile does not reverse as claimed, no torque is computed from it, and interface and other origins remain open.

### E-04

**Claim (verbatim).** "achieve lattice strain-controlled reversal of SOT polarity." (Abstract)

**Internal evidence.** The sign differs between the 3 nm film and the thicker ones. These also differ in c, M_S, K_U, interface fraction and possibly order and composition. No substrate or buffer series and no in-plane lattice data are given (P-3, P-8).

**Authors' best reply.** The sign is negative at c = 6.06 A and positive at 6.16-6.21 A (Figs. 1f, 3d). That is one film against three that also differ in thickness, so it does not separate strain from thickness.

**Strongest reading.** The torque sign depends on thickness in this series, in which c also depends on thickness.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 1f, 2, 3
- **Would settle it:** Vary strain at fixed thickness and observe the sign change.
- **Summary:** Thickness is the only variable changed; strain is neither varied independently nor fully measured.

### E-05

**Claim (verbatim).** "with the switching polarity reversed between the strongly strained ultrathin regime and thicker films." (Abstract)

**Internal evidence.** c = 6.06 A at 3 nm against 6.13-6.21 A at 6-40 nm (Fig. 1f), and the text says strain accumulates from 3 to 10 nm. In-plane strain was not measured, so no other data show the 3 nm film to be strongly strained.

**Authors' best reply.** The 3 nm film is still elongated by about 5 % over cubic 5.77 A and lies closest to the substrate. But the paper reads rising c from 3 to 10 nm as strain accumulating (p. 4), so its own measure ranks 3 nm lowest; the polarity reversal itself stands (B-03).

**Strongest reading.** Established: the polarity is reversed between the 3 nm film and thicker films. Not established: that the 3 nm film is the strongly strained regime.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f, p. 4; Figs. 2c-e, 3c
- **Would settle it:** The in-plane lattice constant of the 3 nm film.
- **Summary:** The reversal between 3 nm and thicker films stands, but the reversed 3 nm film has the smallest c, the least measured distortion in the series.

### E-06

**Claim (verbatim).** "These results establish strain-controlled structural symmetry as an additional degree of freedom for tuning bulk SOT in magnetic single layers." (Abstract)

**Internal evidence.** It depends on E-03 and E-04.

**Literature.** Strain- and distortion-related control of self-induced torque has been reported in Co2MnGa [C-001].

**Strongest reading.** Thickness changes the sign and size of the torque in MCG films.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-03, E-04
- **Basis:** paper: whole; C-001
- **Would settle it:** The strain-at-fixed-thickness experiment of E-04.
- **Summary:** The general control principle rests on the unshown strain and symmetry mechanism.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
