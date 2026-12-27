# Group B: Antiferromagnetic order and phase I

### B-01: Intensity loss and As(1) broadening below T0 at 1.2 T

**Check.** Fig. 2A shows the As(2) line weakening from 0.5 K and nearly gone at 0.4 K; Fig. 2D (top) shows the As(1) FWHM rising from ~0.03 MHz above T0 to ~0.07 MHz below T_SC, with the rise beginning near T0 (P-24).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Internal field ~25 mT along c at As(2)

**Claim (verbatim).** "From the splitting, the internal field at the As(2) site is estimated to be ∼ 25 mT and oriented along the c-axis, consistent with our NQR results (19)." (p. 4)

**Internal evidence.** Fig. 2A (0.06 K) shows weak peaks at about -0.1 and +0.3 MHz, symmetric about the unsplit As(2) position (~0.1 MHz). Using the Fig. 3 caption's formula, mu0 H_int = (Delta f / 2)/(gamma/2pi) = 0.2 MHz / 7.292 MHz/T = 27 mT, consistent with "~25 mT" and with Fig. 3A (25 +- 4 mT at 0 and 1.2 T). A symmetric first-order splitting under H || c implies a field component along c; an in-plane field would give only a small one-sided second-order shift. The satellite peaks have low signal-to-noise.

**Literature.** The NQR result (ref. 19, C-010) could not be accessed; the consistency statement is unverified. Ref. 18 (published) proposes c-axis moments but was not opened.

**Alternatives.** A quadrupolar split from a changed nu_Q would not be symmetric about the line and would not appear only below T0.

**Standard practice.** Splitting converted with a stated gamma; the coupling to a moment is not needed for this claim (P-15, P-24).

**Strongest reading.** As written, with the NQR consistency unverified.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2A, Fig. 3A

### B-03: AFM order persists at 4.5 T

**Claim (verbatim).** "a clear broadening of the linewidth was also observed at 4.5 T at low temperatures, demonstrating that the AFM order persists at this field." (p. 4)

**Internal evidence.** Fig. 2B shows the As(2) line splitting (arrows) and Fig. 2E the As(2) FWHM rising from ~0.03 to ~0.27 MHz below T_SC; Fig. 3A gives H_int = 12 +- 3 mT at 4.5 T and 16 +- 4 mT at 4 T. Fig. S4 shows broad SC-state spectra at 4.5 and 6 T.

**Literature.** Ref. 17 (C-002) found no AFM in SC2 in an earlier crystal; the paper presents this as a sample dependence.

**Alternatives.** Vortex-lattice field distribution: with mu0 H_c1 ~ 0.4 mT and kappa ~ 319 (SM), the field modulation in the vortex state at 4.5 T is far below a few mT, so it cannot give a 0.2 MHz width. Inhomogeneous Knight-shift distribution in the SC state would broaden As(1) and As(2) alike, not split As(2). Nothing else in view.

**Standard practice.** Static order from a split line, site-selective (P-24, P-29): met.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2B, 2E, 3A, S4

### B-04: No AFM at 8 T

**Claim (verbatim).** "at 8.0 T (Fig.2C), no significant increase in linewidth was observed down to the lowest temperature (0.05 K), indicating the absence of the AFM order." (p. 4)

**Internal evidence.** Fig. 2F: the As(2) FWHM stays at ~0.045-0.055 MHz from 0.8 K to 0.05 K; the As(1) FWHM scatters between ~0.045 and ~0.075 MHz with no trend below T_SC beyond the scatter. Fig. 3A gives H_int = 1 +- 2 mT at 8 T. An internal field of 3 mT would split As(2) by 2 x 7.29 x 0.003 = 0.044 MHz, comparable to the linewidth, so the data bound H_int at As(2) to roughly <= 3 mT. Measured in setup 2 (theta ~ 7.3 deg).

**Literature.** None needed.

**Alternatives.** Order with moments that produce no field at As(2) would escape detection; the paper's structure produces a field there at lower fields (B-02), so the bound is meaningful for the same order.

**Standard practice.** Absence of order stated with a sensitivity bound (P-30): Fig. 3A provides one.

**Strongest reading.** No static AFM of the kind seen below 7 T is present at 8 T, to H_int(As2) below about 3 mT.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2F, 3A

### B-05: Internal field vanishes; AFM ends at H0 ~ 7 T

**Claim (verbatim).** "the internal field decreases steadily with increasing field, vanishing around 8 T. This behavior indicates that the AFM order disappears at μ0H0 ∼ 7 T." (p. 4)

**Internal evidence.** Fig. 3A has points at 0, 1.2, 4, 4.5, 6 and 8 T: 25, 25, 16, 12, 10 and 1 mT. Between 6 T (10 +- 3 mT) and 8 T (1 +- 2 mT) there is no point, so the AFM critical field lies between 6 and 8 T; "~7 T" is the midpoint and agrees with H0 from Fig. 1C, but the data do not locate it. "Decreases steadily" is fair from 1.2 to 6 T. The 8 T point is from setup 2.

**Literature.** Ref. 10 (C-005): phase I vanishes at 7 T in new-batch crystals.

**Alternatives.** The order could vanish anywhere between 6 and 8 T, or continuously.

**Standard practice.** A critical field is normally located by points on both sides close to it (P-16, P-27).

**Strongest reading.** The AFM internal field falls with field and is absent by 8 T; the critical field lies between 6 and 8 T, consistent with H0 ~ 7 T.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3A
- **Would settle it:** H_int at 6.5, 7 and 7.5 T in one setup.

### B-06: AFM order originates from phase I

**Claim (verbatim).** "Unlike early-stage samples, the AFM state persists in the SC2 phase and vanishes only when phase I is suppressed at H0, demonstrating that the AFM order originates from phase I." (p. 10)

**Internal evidence.** In this crystal the AFM signal survives to 6 T and is gone at 8 T (B-03 to B-05), phase I ends near 7 T (A-04), and at 1.2 T the As(1) broadening begins at T0, above T_SC (B-01, Fig. 2D). In the early-stage crystal of ref. 17 both the AFM signature and T0 were lost near 4 T (pp. 4, 6). These are two coincidences (in field, and across samples) plus an onset at T0.

**Literature.** Ref. 10 (C-005) confirms phase I ends near 7 T. Ref. 17 (C-002) confirms the early sample lost AFM in SC2. Refs 12-15 propose magnetic character for phase I; not opened.

**Alternatives.** (i) Both orders could be suppressed by the same field scale without one causing the other; (ii) static AFM order could require both superconductivity and phase I (at zero field it becomes static only near T_SC, p. 3); (iii) the two critical fields are separated by at most the 6-8 T gap, so a near-coincidence is not tested. The 1.2 T onset at T0 argues against (ii) for the fluctuating part; nothing addresses (i).

**Standard practice.** A causal "originates from" usually needs the two orders to track each other under a second tuning parameter, or a symmetry argument tested by a probe of phase I itself (P-27, P-29, P-35).

**Strongest reading.** In this crystal static AFM order exists only inside phase I, and across two crystals the AFM extent follows the phase-I extent; that AFM order is part of, or requires, phase I is a reasonable inference, not a demonstration.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1C, 2D, 3A; C-005; C-002
- **Would settle it:** H_int and T0 tracked together under a second tuning parameter (pressure, or field angle), with points closely bracketing H0.

### B-07: Sample dependence from phase-I robustness and homogeneity

**Claim (verbatim).** "This behavior is accounted for by the higher robustness of phase I in the present sample (H0 ∼ 7 T) compared with early-stage samples (10), resulting from the improved sample homogeneity." (p. 6)

**Internal evidence.** No homogeneity measurement of the present crystal is shown (A-02). The comparison is across two crystals measured in two studies.

**Literature.** Ref. 10 (C-005) relates higher T0 and a larger phase-I field range to higher RRR in new-batch crystals, which supports "higher robustness of phase I"; "homogeneity" is not measured there either.

**Alternatives.** Differences in stoichiometry, strain or alignment between the two NMR studies; not addressed.

**Standard practice.** Sample-dependence claims are normally made with characterized samples and preferably more than one of each kind (P-35, P-36).

**Strongest reading.** The present crystal has a more robust phase I, and its AFM extends correspondingly further than in the earlier crystal; the cause ("homogeneity") is asserted.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-005
- **Would settle it:** RRR, composition or residual linewidth compared between the early and present crystals.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-05, B-06
- Registry changes made in this phase: none
