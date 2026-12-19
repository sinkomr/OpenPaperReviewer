# Group D: Weak antilocalization and the Rashba parameter

### D-01: A pronounced WAL effect

**Claim (verbatim).** "low-field magnetoresistance measurements exhibit a pronounced weak antilocalization (WAL) effect." (Abstract; p. 7)

**Internal evidence.** The evidence is a sharp, linear low-field cusp in the MR at the lowest temperatures (Fig. 4) and HLN fits to Delta sigma_xx over 0-5 T (Fig. 5a, S8). The magnitude is the problem. In Fig. 5(a) (22.3 nm, 2 K, 5 T) Delta sigma is about -5e2 S/um, against sigma(0) = 1/rho of about 1e3 S/um (rho_2K of order 1e-7 ohm cm), i.e. a change of about half the conductivity. A 2D quantum correction is of order e^2/(pi h) = 1.23e-5 S per sheet, which for a 22.3 nm film is 5.5e-4 S/um, about 9e5 times smaller than the data; a 3D estimate (e^2/hbar x sqrt(eB/hbar), numerical factors dropped) gives about 2e-2 S/um at 5 T, about 2e4 times smaller. The paper's own prefactor of about 1e6 (p. 8, D-02) reflects that gap. The quantity fitted is sigma_xx = rho_xx/(rho_xx^2 + rho_yx^2), and with the large Hall angle at 2 K (rho_yx/rho_xx about 19 at 9 T from Fig. 6a and Fig. 4a) the Hall term alone collapses sigma_xx. The MR at 0.1-0.3 T is of a few percent, again far above the e^2/(pi h)-scale cusp.

**Literature.** Fits of WAL in oxide films and interfaces normalise Delta sigma by e^2/(pi h) and take a prefactor of order 1 ([30] C-001 eq. 1; [56] C-006; [55] C-007); the HLN theory is for two dimensions ([45] C-005, abstract). In [30] and [55] the classical orbital MR is handled as a small term (A K B^2) in a regime where it is small.

**Alternatives.** Classical positive MR of a high-mobility metal or semimetal with a linear low-field regime (large non-saturating MR is what [28] C-002 and [43] C-004 report for the same material class); the Hall-angle collapse of sigma_xx; MR of parallel channels. None is separated from WAL in the paper: no field-angle dependence, no subtraction of the classical term that would reveal a e^2/(pi h)-scale residual.

**Standard practice.** Show a quantum-scale magnetoconductance below B_so, tilt-angle dependence (P-24, P-11), and report fit uncertainties.

**Strongest reading.** A sharp low-field MR cusp exists at low T. Whether a weak-antilocalization correction lies beneath it is not shown, because the plotted magnetoconductance is four to six orders above a quantum correction.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 7-8, Fig. 4, Fig. 5(a), Fig. S8; C-001; C-006; C-007
- **Would settle it:** Magnetoconductance at B < 0.3 T after removal of the classical term (tilt-angle or parallel-field data), showing a correction of order e^2/(pi h) per sheet.
- **Summary:** The fitted magnetoconductance is 1e4-1e6 times larger than any weak-antilocalization correction, so WAL is not isolated.

### D-02: A prefactor of about 10^6 is "commonly observed in multi-channel 3D conductors"

**Check.** The same paragraph states that "α = −1 for WAL" per channel (p. 8). A prefactor of about 1e6 would mean one million parallel conduction channels; no source is given for the statement that such values are "commonly observed", and the benchmark WAL analyses on oxides ([30] C-001, [56] C-006, [55] C-007) keep the prefactor near one. The value agrees numerically with the ratio of the data to e^2/(pi h) per film thickness (about 9e5, D-01), which shows that the large prefactor absorbs the classical magnetoconductance. It also conflicts with the paper's own use of 2D arguments on the same page (l_phi larger than the thickness, e-e dephasing exponent). The reported B_phi, B_so and l_so depend on this fit.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 8, Eq. (2), Fig. 5(a); C-001; C-006; C-007
- **Would settle it:** A fit with the prefactor fixed near one on data in the quantum-correction range, or a cited derivation of a prefactor of about 1e6.
- **Summary:** A prefactor of about 1e6 has no source and equals the ratio of the data to a quantum correction.

### D-03: The HLN expression fits the data below 50 K

**Check.** The red curves lie over the data in Fig. 5(a) and Fig. S8. The expression has four free parameters (alpha, B_phi, B_so, D) and the data are smooth and monotonic; no residuals or parameter uncertainties are given, and the fit range (0-5 T) goes far beyond the fields where the HLN form applies. With alpha unphysical (D-02) the fit quality does not show that WAL is being fitted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 5(a), Fig. S8
- **Would settle it:** Residuals, parameter uncertainties and fits restricted to low field.
- **Summary:** The curves overlay the data, but four free parameters on a smooth curve do not validate the physics.

### D-04: B_so and B_phi comparable to LAO/STO

**Check.** The paper's values at 2-10 K (B_phi about 0.15-0.2 T, B_so about 1-3 T; 11.4 nm up to 10 T) fall in the quoted LAO/STO ranges, but B_phi reaches 1.8-3.7 T at 50 K, outside the range (which applies to 1.5 K). In [55] (C-007) B_so and B_phi in the figure lie between about 0.1 and 1 T (read from the axis, rough); [56] (C-006) was read only for its method; [57] was not opened. Values from a fit with an unphysical prefactor are not comparable in any strict sense.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 8, Fig. 5(b), (c); C-007
- **Would settle it:** The quoted B values taken from [55-57] and compared at equal temperature.
- **Summary:** Low-temperature fields overlap the cited ranges; the 50 K B_phi does not.

### D-05: B_so exceeds B_phi below 50 K

**Check.** From Fig. 5(b), (c): at 2-20 K B_so is 1-3 T against B_phi of 0.15-0.4 T; at 30 K 1.5-2 T against 0.6-0.7 T. At 50 K B_phi (1.8, 2.25, 3.7, 1.8 T) is at or above B_so (1.5-2.7 T). The statement holds up to about 30 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b), (c)
- **Would settle it:** A table of B_phi and B_so with uncertainties.
- **Summary:** B_so is well above B_phi to about 30 K, not to 50 K.

### D-06: l_phi greater than thickness confirms exceptional quality

**Check.** l_phi of about 35 nm at 10 K (from B_phi = 0.13 T, recomputed 35.6 nm) is greater than the 22 nm thickness, which is the condition for 2D interference, not a measure of structural or electronic quality; l_phi is set by inelastic scattering (the paper attributes it to e-e processes on the next lines). It also sits oddly with a "3D" prefactor in D-02.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8, Fig. 5(e)
- **Would settle it:** A cited relation between l_phi and structural quality, or the thickness/temperature dependence of l_phi in a series of films of differing quality.
- **Summary:** l_phi larger than the thickness indicates 2D interference, not crystal quality.

### D-07: l_phi follows T^-1/2 above 10 K

**Check.** Fig. 5(e), read to +/-2 nm: 35 nm at 10 K, 22-25 at 20 K, 15-17 at 30 K, 7-10 at 50 K. From 35 to 10 nm over a factor 5 in T the exponent is ln(3.5)/ln(5) = 0.78 (0.63 to 0.95 over the reading error), not 0.5; T^-0.5 from 35 nm would give 15.7 nm at 50 K. The drawn "fit" curves end near 10 nm, steeper than the label. An exponent between 0.5 and 1 may reflect mixed e-e and e-ph dephasing. [58] (C-011, abstract only) is the cited theory source.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: p. 8, Fig. 5(e)
- **Would settle it:** Fit exponent with uncertainty over a stated range, on data from a fit with a valid prefactor.
- **Summary:** The plotted l_phi falls with an exponent near 0.8, not 0.5.

### D-08: alpha_R = 1.2e-12 eV m, comparable to SrNbO3

**Check.** The relation alpha_R = hbar^2/(2 m l_so) needs m, which the paper does not state, nor which film or temperature. With l_so of 8-12 nm (Fig. 5f; B_so of 1-3 T gives 7.4-12.8 nm) and m = 2.8 m0 (the value used by [30], C-001, and [59], C-003, taken from SrNbO3) the relation gives 1.1-1.7e-12 eV m, matching 1.2e-12 at l_so = 11.4 nm; with the free-electron mass it gives 3.2-4.8e-12 eV m. The value is therefore reproducible only for an assumed mass of about 3 m0 and depends on the fit of D-02. [30] reports 8.8e-13 to 1.7e-12 eV m for STA films on LSAT, and [59] reports a value "on the order of 1e-12" for SrNbO3; the quoted "1.0e-12" is within that statement, but I did not find that number in the text I read.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: p. 8, Fig. 5(f); C-001; C-003
- **Would settle it:** The mass, film, temperature and uncertainty used.
- **Summary:** The number follows from l_so of about 11 nm and an unstated mass of about 3 m0, within an invalid HLN fit.

### D-09: A giant interfacial Rashba parameter

**Claim (verbatim).** "Analysis of the WAL data using the Hikami-Larkin-Nagaoka model yields a giant interfacial Rashba spin-orbit coupling parameter of αR ≈ 1.2×10−12 eV·m" (Abstract; p. 8)

**Internal evidence.** The value rests on B_so from the HLN fit (D-01, D-02) and an unstated mass (D-08). "Interfacial" has no support: the WAL is analysed in sigma_xx of the whole sample, which the Hall analysis assigns almost entirely to the film and substrate (the claimed 2DEG carries about 0.05% of the conductance, C-08), and no measurement (thickness series on an insulating substrate, gating, a bare-STO control) resolves the interface. The paper's own l_so (4-12 nm) is of the order of its thickness series (8-57 nm). "Giant" is not matched by Fig. 5(d), where STA (about 1.2e-3 eV nm) sits near LAO/STO and SrNbO3 (D-10).

**Literature.** [30] (C-001) measured STA films on an insulating LSAT substrate "to exclude interface conduction" and obtained 8.8e-13 to 1.7e-12 eV m by the same relation and mass. The same magnitude without any interface to STO means this value cannot be assigned to the STA/STO interface from the number alone.

**Alternatives.** The value reflects the film (bulk-like STA with strong Ta SOC); an STO-side channel; or the classical MR absorbed by the fit.

**Standard practice.** Rashba parameters from WAL come from a quantum-scale magnetoconductance (P-24), a stated mass (P-25), and tests of the interface origin such as gating or varying the interface (P-28).

**Strongest reading.** If the HLN fit were valid, l_so of about 4-12 nm would imply a spin-orbit strength alpha_R of about 1-3e-12 eV m for m of about 3 m0, a property of the conducting STA layer; it is neither validated nor shown to be interfacial.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-01, D-02
- **Basis:** paper: p. 8, Fig. 5, p. 10; C-001
- **Would settle it:** A valid 2D WAL (or other) analysis on STA of the same thickness grown on an insulating substrate and on STO, with a stated mass.
- **Summary:** The HLN fit is not valid, the mass is unstated, and [30] finds the same value with no interface.

### D-10: Among the highest reported for oxide heterointerfaces (abstract)

**Check.** In Fig. 5(d) the STA point is at about 1.2e-3 eV nm. AlOx/KTO (about 7e-3), EuO/KTO (about 1e-2) and CaZrO3/STO (about 8e-3) lie 5-10 times higher; LAO/STO and SrNbO3 sit at about 1e-3 (read, factor about 1.5). [59] (C-003) states that oxide heterointerfaces have values "on the order of 10-12-10-11 eVm" and that its SrNbO3 values are "comparable to or smaller" than these; [30] (C-001) calls its own STA values "comparable to" LAO/STO. So 1.2e-12 eV m is at the low end of the oxide-interface range, not among the highest.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 5(d); C-003; C-001
- **Would settle it:** Not needed for the verdict; a ranked table of cited oxide-interface values would document it.
- **Summary:** Fig. 5(d) puts STA below three oxide interfaces by 5-10 times, and [59] gives 1e-12 to 1e-11 eV m for oxide interfaces.

### D-11: "One of the largest" alpha_R values among oxide interfaces

**Check.** The same comparison as D-10: Fig. 5(d) contains six other oxide systems; three are 5-10 times higher and two are equal within reading error. The sentence "establishing" the ranking is contradicted by the figure it cites.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 8, Fig. 5(d); C-003
- **Would settle it:** Not needed; the paper's own figure shows it.
- **Summary:** Fig. 5(d) shows STA about 1.2e-3 eV nm against 7e-3 to 1e-2 for three oxide interfaces.

### D-12: alpha_R "exceeds values reported in other metallic oxide thin films"

**Check.** Fig. 5(d) shows STA above SrIrO3 (about 5e-5 eV nm) and similar to SrNbO3 (about 1e-3), and p. 8 itself says "comparable" to the SrNbO3 value. For STA on LSAT [30] (C-001) obtained 8.8e-13 to 1.7e-12 eV m, so the paper's 1.2e-12 lies within an earlier range for the same material. "Exceeds" holds against SrIrO3 and La-Sr-Mn-O, not against SrNbO3 or STA. The SrNbO3 point is labelled "SrNbO3/STO" in Fig. 5(d), but [59] (C-003) measured films on LSAT.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2, p. 8, Fig. 5(d); C-001; C-003
- **Would settle it:** Not needed; one consistent statement.
- **Summary:** Exceeds SrIrO3 but equals SrNbO3 and the earlier STA range in [30].

## Group D summary

- Verdicts: 0 Supported, 6 Partially Supported, 4 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-09
- Registry changes made in this phase: none
