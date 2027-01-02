# Phase 3: Group E: Quantum oscillations and Hall response

### E-01: Single SdH frequency, weak angle dependence

**Check.** Fig. 4b shows one clear periodicity; Fig. 4c gives 123.5-125 T with about +-0.7 T. The error is the fit slope only, over about five periods. Jia et al. report one frequency of 131-147 T on their crystals [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b, Fig. 4c; C-001
- **Summary:** One frequency, nearly constant in the ab-plane.

### E-02: Nearly isotropic 3D Fermi surface

**Check.** Rotation in the ab-plane samples only orbits normal to directions in that plane. The bc-plane data are in Fig. S25, not supplied. Jia et al. find similar a, b and c cross-sections (1.24-1.39 nm^-2) on other crystals [C-001], which makes the statement plausible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; C-001
- **Would settle it:** Fig. S25 with F versus angle.
- **Summary:** Shown in one rotation plane in the material available.

### E-03: Hall density confirms a single pocket

**Claim (verbatim).** "the large electron pocket aligns with the high electron density (ne = 2.1×1019 cm-3 and carrier mobility μe = 1015.1 cm2/V·s) derived from linear fitting of Hall signals (inset, Figure 4a), confirming that transport is dominated by a single high-mobility electron pocket." (Sec. 2.4, p. 8)

**Internal evidence.** For a sphere with S_F = 1.18 nm^-2, kF = (S_F/pi)^0.5 = 6.13e8 m^-1. A fully spin-polarized pocket holds n = kF^3/(6 pi^2) = 3.9e18 cm^-3, 5.4 times less than 2.1e19. Even counting two spins gives 7.8e18, 2.7 times less. One pocket with n = 2.1e19 would need F of about 380 T.

**Literature.** Jia et al. found Hall and SdH densities to agree (about 0.9-1.2e19) using n = kF^3/(3 pi^2), the spin-degenerate formula [C-001]; for a polarized pocket their SdH value halves.

**Alternatives.** A second, unresolved sheet (Fig. 1h shows two conduction branches at +0.155 eV along Gamma-X); a pocket strongly flattened along c, whose ab-plane cross-section ab rotation does not sample (to hold n it needs k_ab about 5 kF and k_c about kF/5, against Fig. 4d's near-sphere); or a Hall coefficient affected by two-band behaviour or geometry. None is discussed.

**Standard practice.** P-9.

**Strongest reading.** One orbit of 1.18 nm^-2 and n-type Hall response. They do not account for each other.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 8, Fig. 4a, Fig. 4d; C-001
- **Would settle it:** SdH or dHvA for H//c and to higher field to find all orbits; multiband fit of rho_xx and rho_yx.
- **Summary:** The stated F and n differ by a factor of 2.7 to 5.4.

### E-04: Fermi level position

**Check.** The match uses one calculated sheet. Fig. 1h (FMa) shows two conduction branches crossing +0.155 eV, and the Hall density exceeds what one sheet holds (E-03), so either the sheet assignment or E_F is uncertain. That E_F lies well above the nodes is robust: any pocket of this size is far from a crossing 10 meV above the DFT level.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1h, Fig. 4d, p. 8
- **Would settle it:** Report all calculated extremal areas and the carrier number at 0.155 eV.
- **Summary:** Above the Lifshitz energy holds; the value 0.155 eV needs a caveat, as it is not checked against n.

### E-05: Pi Berry phase

**Claim (verbatim).** "The extracted Φ values across field rotation are consistent with a π-Berry phase, supporting the presence of topologically nontrivial bands in the FM-Eu3In2As4 under rotating magnetization (see Figure S17b)." (Sec. 2.4, p. 9)

**Internal evidence.** The phase values are in Fig. S17b; no numbers or errors in the main text. The paper places E_F above the Lifshitz transition. The Conclusions (Sec. 4) say the topological assignments rest primarily on calculation.

**Literature.** A measured phase offset combines Berry, orbital-moment and spin terms, and a pi offset is explicitly not a smoking gun for a Dirac metal [C-007]. With H along the node axis (a or b) the extremal orbit passes between the nodes, where a minimal two-band model gives a phase near pi; a gapped Dirac-like band can give the same (textbook reasoning of this review, not looked up). The value therefore does not discriminate.

**Alternatives.** Spin (Zeeman-like) phase, orbital moment, 3D curvature term, the rho versus sigma extremum convention and background subtraction all shift the intercept.

**Standard practice.** P-10: full Lifshitz-Kosevich phase analysis with spin and dimensional terms.

**Strongest reading.** The fan-diagram intercept has some value; it does not show topological bands.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8, p. 9; C-007
- **Would settle it:** Compute the Onsager phase for the actual orbit from the DFT model and compare with the intercept and its error.
- **Summary:** A pi intercept may well fit the model but does not by itself identify topological bands.

### E-06: SdH frequency shift follows Msat(T)

**Check.** Neither F(T) nor Msat(T) appears in the material available; only the 15 % rise from 2 to 20 K is stated. Damped amplitude at 20 K and polynomial background subtraction can bias F over a window of a few periods. Jia et al. also report oscillations changing above 25 K [C-001]. The idea is physically reasonable and testable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10
- **Would settle it:** Fig. S26 with errors on F and M at the SdH field, and the calculated dF/dM with its sign.
- **Summary:** The paper reports the data in Fig. S26, which was not available to this review.

### E-07: AHE saturates

**Claim (verbatim).** "σAHE remains negligible in AFM state, increases sharply across magnetic transitions towards FM order, and eventually saturates." (Sec. 2.4, p. 9; Fig. 4g)

**Internal evidence.** Fig. 4g, 0 deg curve (+-5 Ohm^-1 cm^-1): |sigma| about 40 at 1.2 T, 28 at 5 T, 48 at 12 T. It does not saturate, although M is saturated above 1 T. rho_xx rises with field, which would lower rho_yx/(rho_xx^2 + rho_yx^2) at fixed rho_AHE, so rho_AHE itself grows (about 5 uOhm cm at 5 T, 14 at 12 T, with rho_xx and rho_yx read from Fig. 4a).

**Literature.** In a Weyl metal with E_F near the nodes the intrinsic AHE is fixed by node positions [C-006], so constant at fixed magnetization; that skew scattering would also be near constant is this review's reasoning.

**Alternatives.** A nonlinear ordinary Hall effect from two or more carrier types, as the density mismatch suggests (E-03), or an unsuitable linear-background fit. The fit range is not stated.

**Standard practice.** P-11.

**Strongest reading.** An extra Hall signal appears with polarization; its high-field value depends strongly on field.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4g
- **Would settle it:** Multiband Hall fit; state the R_H fit window and show rho_yx residuals.
- **Summary:** The plotted curves fall and then rise by about 70 % between 5 and 12 T.

### E-08: Cosine angular dependence

**Check.** Fig. 4h shows the points on the cosine from -29 to +30 Ohm^-1 cm^-1. The paper draws no topological conclusion from it. The 7 T value itself depends on the field chosen (E-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4h
- **Summary:** Cosine dependence as shown.

### E-09: Calculated AHC supports Berry-curvature origin

**Claim (verbatim).** "This agreement indicates that Berry curvature associated with the calculated topological band structure contributes to the transport response" (Sec. 2.4, p. 9)

**Internal evidence.** About -10 calculated against -28.62 measured: same sign, factor 2.9. The measured value is field-dependent (E-07), and inverting with rho_xx(c axis) alone assumes the resistivity along a equals that along c, which is not shown for a chain compound. The calculated value depends on E_F (E-04).

**Literature.** The Fermi-level independence of Burkov's result applies to separate sheets around each node [C-006], which the paper says is not the case here.

**Alternatives.** Two-band ordinary Hall curvature; skew scattering or side jump. The remainder is attributed to the latter with Note S8, not supplied.

**Standard practice.** P-11: tensor inversion with both resistivities; scaling against sigma_xx.

**Strongest reading.** A Hall signal of the order of magnitude expected of Berry curvature exists. The paper claims only a contribution, and Sec. 4 rests the topological assignments on calculation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9, Fig. 4g; C-006
- **Would settle it:** rho_aa measurement, multiband analysis and the sigma(E_F) curve with uncertainty.
- **Summary:** Sign and order of magnitude over one uncertain E_F do not identify the mechanism.

### E-10: Mobility

**Check.** 1/(n e mu) = 293 uOhm cm, matching rho_xx(0) of about 288 in Fig. 3a. It is a one-band average (see E-03), and five significant figures exceed what sample geometry allows. Jia et al. report up to 3900 on other crystals [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, p. 8
- **Summary:** Consistent with the resistivity as a one-band average.

## Group E summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-06, E-07
- Registry changes made in this phase: none
