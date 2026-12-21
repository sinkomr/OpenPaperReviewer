# Group B: Resistivity and magnetoresistance

### B-01: Symmetrization

**Check.** Symmetrizing rho_xx(B) and antisymmetrizing rho_xy(B) over B -> -B is the standard way to remove mixed-component pickup from misaligned contacts. The statement does not say whether the angular scans of Fig. 3 and S4, taken at fixed |B| with rotation, were treated in a comparable way (for example by averaging theta and theta+180 degrees), and the unprocessed curves are not shown (P-8, P-9). This matters for the two-fold component (D-03).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II.A

### B-02: Resistivity maximum near 30 K

**Check.** Fig. 2(a) shows rho rising from about 4.5 mOhm cm at 300 K to a maximum of about 8.4 mOhm cm near 35 K and then falling to about 4.3 mOhm cm at 2 K. The maximum is near 35 K in the figure (and the Fig. 5 text gives a conductivity minimum at 35 K) and the text says "around 30 K"; the difference is minor.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a)

### B-03: Semiconductor-like resistivity

**Check.** Fig. 2(a) shows the resistivity increasing on cooling by a factor of only 1.9 (4.5 to 8.4 mOhm cm) between 300 K and 35 K, and then falling by a factor of 2 below 35 K, a metallic-like drop. No activation fit is made. "Semiconductor-like" describes the 35-300 K window only; the low-temperature state is not semiconducting, and the paper itself says the transport is "metallic" at low temperature (Sec. III.B). The word does not carry a later conclusion.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(a)
- **Would settle it:** An activation-energy fit over a stated range, or rewording as non-monotonic.

### B-04: Crossover explanation of rho(T)

**Claim (verbatim).** "Such behavior is commonly observed in low-carrier HH compounds and reflects a crossover between thermally activated carriers at high temperatures and metallic transport associated with small Fermi pockets at low temperatures." (Sec. III.B, p. 3-4)

**Internal evidence.** No fit, activation energy or temperature-dependent carrier density is shown to establish thermal activation above 35 K; the Hall analysis (Fig. S3f) covers only 4-50 K, and the Hall response above 120 K is described as nearly linear with no quantitative n(T). The next sentence adds CEF scattering as a possible contributor, so the paper itself leaves two causes open.

**Literature.** No source is cited for "commonly observed".

**Alternatives.** Scattering by CEF-split Dy levels (the paper's own suggestion), spin-disorder scattering, and disorder-driven violation of Matthiessen's rule, which the related compound HoPtSb is reported to show (C-018, abstract only).

**Standard practice.** An activated fit of n(T) from Hall data over 35-300 K, or a calculation of the carrier density expected from the stated gap and doping, would test the picture (P-7).

**Strongest reading.** The resistivity is non-monotonic with a maximum near 35 K; a crossover from activated to metallic transport is a plausible reading that is not tested.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B, no fit shown
- **Would settle it:** n(T) from Hall data over 35-300 K with an activation fit.

### B-05: MR extremum and upturn

**Check.** Fig. 2(b) (transverse) and 2(c) (longitudinal) show, for 2 K and 4 K, a maximum of about +14% (TMR) near 0.8-1 T, a minimum of about -10% near 4 T and a rise at higher field. The same minimum and rise are visible at 4 K, which is above TN = 2.2 K, a point that matters for G-01. The maximum near 1 T lies close to the metamagnetic field (A-05).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(b), Fig. 2(c)

### B-06: Transverse and longitudinal MR

**Check.** At 2 K Fig. 2(c) shows the longitudinal MR rising to about +27% at 9 T, with a dip close to zero near 2-3 T, and Fig. 2(b) shows the 2 K transverse MR staying below zero at 9 T. The statement is as read from the figures; it also shows that at 2 K the longitudinal and transverse MR have opposite signs at high field, which sits poorly with the claim of comparable negative MR in both geometries (B-09).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), Fig. 2(c)

### B-07: Weak antilocalization

**Claim (verbatim).** "The low-field magnetoconductivity exhibits a cusp-like behavior similar to that reported in several rare-earth HHs and can be attributed to the weak antilocalization effect (WAL)." (Sec. III.B, p. 4; Fig. S2)

**Internal evidence.** The evidence is Fig. S2: Delta sigma_xx at four fields (0.1-0.4 T) for 2, 4, 8 and 15 K, fitted with a two-parameter (alpha, L_phi) function. Four points and two free parameters per curve carry little information; many magnetic-scattering mechanisms give a similar quadratic-to-linear fall. The fit range ends at 0.5 T, before the metamagnetic anomaly at 0.8 T and the MR maximum near 1 T (B-05), so the cusp may be the start of the rise toward a magnetic feature. No angle dependence of the cusp is shown, and the HLN prefactor is not of the expected size (B-08).

**Literature.** [6] (C-007, full text) applies the same HLN fit to the HoPdBi MR maximum at about 0.5 T, obtains alpha of order 10^4 and attributes the excess over the expected 1/2 to bulk and side-wall conductivity; precedent for the practice, not evidence that WAL rather than magnetic scattering produces the cusp. [29] (C-025, abstract only) reports WAL attributed to metallic surface states in insulating TmPdSb, a different situation.

**Alternatives.** Magnetic scattering from a nearby metamagnetic transition in an antiferromagnet; classical orbital MR of multiband carriers; field-induced reduction of spin-disorder scattering. Nothing in the paper separates these from WAL (no temperature-above-TN control showing the cusp survives, no angle dependence).

**Standard practice.** WAL in a bulk magnetic crystal would be supported by a cusp that persists well above TN, scales with the perpendicular field component, and gives a physical alpha (P-26, P-20).

**Strongest reading.** The low-field MR shows a positive cusp that a magnetic or a WAL mechanism could produce; WAL is not established.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2; paper: Fig. 1(c) inset, Fig. 2(b); C-007
- **Would settle it:** Angle-dependent low-field MR at several temperatures above TN, with a fit to a physical alpha.

### B-08: HLN prefactor

**Claim (verbatim).** "The prefactor α comes in the order of 10^6, consistent with the value reported for other bulk materials. Such a large magnitude of α has been attributed to contributions from bulk conduction channels." (Supplement S2, p. 13 of the PDF)

**Internal evidence.** No unit or sign is given for alpha, although Eq. S1 multiplies e^2/(2 pi^2 hbar) (siemens) and Fig. S2 plots Delta sigma in ohm^-1 m^-1, so alpha must carry units of inverse length. Recomputing from the plotted points with L_phi = 100 nm: at 0.4 T, 2 K, the bracket [psi(1/2 + x) - ln x] with x = 0.041 equals 1.42; with Delta sigma = -600 ohm^-1 m^-1 and e^2/(2 pi^2 hbar) = 1.23e-5 S this gives alpha of about -3.4e7 m^-1 (0.2 and 0.1 T give -3.6e7 and -3.3e7). That is a scale factor with units, not a count of channels, and I cannot map it onto the stated "order 10^6" in any stated unit. For a bulk crystal alpha acts as a free amplitude.

**Literature.** [6] (C-007, full text) obtains alpha of order 10^4 on sheet conductivity and says it is "brought about by bulk and side wall conductivity" compared with the expected 1/2. So the claim that large alpha has been attributed to bulk channels has a source, but 10^6 and 10^4 are not the same order and the unit differs.

**Alternatives.** Free-amplitude fitting of a smooth low-field MR; magnetic scattering.

**Standard practice.** alpha should be reported with its unit and sign and compared with its expected magnitude per channel (P-26).

**Strongest reading.** The fit amplitude is a large dimensionful number that cannot be read as a channel count; the claim of consistency with other bulk materials rests on one source that quotes a different order of magnitude.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-07
- **Basis:** paper: Eq. S1, Fig. S2; C-007
- **Would settle it:** Report alpha with units and sign, and fit with a physically bounded alpha.

### B-09: Chiral anomaly unlikely

**Claim (verbatim).** "In DyPtSb, negative magnetoresistance is observed in both transverse and longitudinal configurations with comparable magnitude, indicating that the chiral anomaly is unlikely to be its origin." (Sec. III.B, p. 4-5; Fig. 2(b), 2(c))

**Internal evidence.** From Fig. 2 (read by eye) the negative MR at 9 T is about -27% in the transverse geometry for 8-20 K and about -10 to -15% in the longitudinal geometry; at 2 K the LMR is positive (B-06). The magnitudes are therefore not comparable: the transverse MR is two to three times larger. For a chiral anomaly the expected pattern is a longitudinal MR that is more negative than the transverse one, so the observed pattern (transverse at least as negative as longitudinal) still argues against it. The conclusion survives, while its stated reason ("comparable magnitude") does not match the figure. No check for current jetting, an extrinsic source of anisotropic MR, is reported; the DyPdBi study [26] (C-022, abstract) addresses jetting by comparing contact positions.

**Literature.** [26] (C-022, abstract) concluded that for DyPdBi current jetting was marginal and that weak localization or the chiral anomaly remained; the DyPtSb paper does not repeat that test.

**Alternatives.** Spin-disorder scattering, which the paper names, and current jetting, which it does not test.

**Standard practice.** Contacts on the midline and the edge for the longitudinal geometry, and a field-angle scan through B parallel to I (P-6).

**Strongest reading.** The negative MR is not of the chiral-anomaly pattern, because the transverse MR is at least as negative as the longitudinal; "comparable magnitude" is inaccurate.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), Fig. 2(c); C-022
- **Would settle it:** Midline versus edge voltage contacts in the longitudinal geometry.

### B-10: High-field upturn from Fermi-surface change

**Claim (verbatim).** "the high-field upturn of the magnetoresistance above about 4 T is somewhat unexpected because spin-disorder scattering should be substantially reduced once the moments become polarized. This behavior suggests a modification of Fermi surface in the AFM state under an applied magnetic field" (Sec. III.B, p. 5; Fig. 2(b), 2(c))

**Internal evidence.** The premise is that the moments are polarized above about 4 T. The paper's own magnetization (Fig. 1c) is still rising at 7 T and reaches only about 60% of gJ, and the heat capacity puts the AFM suppression near 3 T, so the premise is not shown. The same upturn appears at 4 K, above TN (Fig. 2b, c), where no AFM-to-polarized crossover exists. Ordinary mechanisms for a positive MR that grows above a few tesla include classical orbital MR of the very carriers the paper fits: with the paper's own mobilities (3900-4600 cm^2/Vs at 2 K, S3), mu*B reaches 1 at about 2.5 T. Evaluating the two-band parameters the paper gives at 4 K (S3f, read by eye) predicts an orbital MR of about +19% at 2 T, +35% at 4 T and +45% at 9 T, which is the size of the unexplained upturn once added to a negative magnetic term. For the longitudinal upturn, anisotropic pockets or current jetting can give a positive LMR.

**Literature.** [43] and [44] (C-019, C-020, abstracts only) are cited for field-driven Fermi-surface modification in an AFM state. The abstract of [43] reports a large anomalous Hall conductivity linked to Weyl nodes and Fermi-surface nesting in NdAlGe; the abstract of [44] reports a metamagnetic MR hump and a first-order transition in EuAg4Sb2. Neither abstract states a field-induced Fermi-surface reconstruction, so they do not settle that this mechanism is established for the cited systems; full text was not opened.

**Alternatives.** (i) Orbital MR from multiple high-mobility carriers; (ii) incomplete moment polarization, so spin-disorder scattering is not yet suppressed; (iii) current jetting or sample geometry; (iv) a Hall-type admixture. None is excluded by a measurement.

**Standard practice.** A Fermi-surface claim usually rests on quantum oscillations or on a field-dependent Hall and MR analysis fitted jointly; neither is given (P-7, P-11, P-22).

**Strongest reading.** MR has a minimum near 4 T at 2 and 4 K followed by an upturn; a field-induced Fermi-surface change is one possible cause among several ordinary ones that are not excluded.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1(c), Fig. 2(b-c), Fig. S3(f); C-019; C-020
- **Would settle it:** Quantum oscillation or joint rho_xx-rho_xy fits as a function of field, and the same MR above TN.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05, B-10
- Registry changes made in this phase: none
