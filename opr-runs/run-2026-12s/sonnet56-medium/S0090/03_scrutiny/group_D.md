# Phase 3: Group D, Zero-bias photocurrent (BPVE)

### D-01: Zero-bias photocurrent

**Claim (verbatim).** "Vertical graphite/CuScP2S6/graphite devices exhibit zero-bias photocurrent" (Abstract)

**Internal evidence.** Three independent scans show nonzero current at zero bias; Fig. 3d extrapolates to zero at zero power, so it is light-induced. One device is shown, though the abstract says "devices".

**Literature.** Not needed.

**Alternatives.** None affects the existence of the current; its origin is D-12.

**Standard practice.** Number of devices unstated (P-8). (P-7, P-8)

**Strongest reading.** The vertical device gives a zero-bias photocurrent.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a; paper: Fig. 3d
- **Summary:** Zero-bias current is seen in spectrum, angle and power scans.

### D-02: Polarity set by energy and polarization

**Claim (verbatim).** "with a polarity controlled by both photon energy and optical polarization orientation within the ab-plane." (Abstract)

**Internal evidence.** Fig. 3a crosses zero at 3.41 eV. Fig. 3b swings between about +2.5 and -0.7 nA/W and Fig. 3d gives opposite signs at 0 and 90 degrees. The negative lobe is small relative to the scatter (about 0.5 nA/W) but is consistent across two periods.

**Literature.** Not needed.

**Alternatives.** Alternatives concern the cause (D-12), not the observed sign.

**Standard practice.** One device (P-8). (P-8)

**Strongest reading.** In this device the current changes sign with photon energy and polarization.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; paper: Fig. 3b; paper: Fig. 3d
- **Summary:** Sign reversal with energy and with angle is visible, in one device.

### D-03: Sign change at 3.41 eV

**Check.** Fig. 3a crosses zero between 3.39 and 3.43 eV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** The crossing is visible near 3.41 eV.

### D-04: Sinusoid with 180 degree period

**Check.** Two full periods follow the fit; maxima at 0, 180, 360 degrees are under-fitted by up to about 1 nA/W.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** Two clean periods; residuals about 0.5 nA/W.

### D-05: Two-fold symmetry of the Cu sublattice

**Check.** Derivation: J_z = s_xx cos^2(t) + s_yy sin^2(t) = (s_xx+s_yy)/2 + (s_xx-s_yy)/2 cos 2t has period 180 degrees whatever the in-plane symmetry. Absorption anisotropy gives the same period. Point group m (Cc) has no in-plane two-fold axis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: III.D
- **Would settle it:** A tensor analysis for the stated point group.
- **Summary:** A 180 degree period follows from any second-order response to linear polarization.

### D-06: Sign reversal from change in Berry connection

**Claim (verbatim).** "The sign change in PR is consistent with a reversal in the sign of ∆χcv as different Eph probe different regions of the Brillouin zone." (III.D, p. 5-6)

**Internal evidence.** No band-resolved calculation is given.

**Literature.** The interband-connection difference and the dipole-phase gradient are each gauge dependent; only the sum (the shift vector) is physical [C-003] [C-004]. A sign change of the current reflects the shift vector weighted by transition intensity summed over k.

**Alternatives.** Depth-dependent absorption between two opposed junctions reverses the sign with energy (D-12).

**Standard practice.** A mechanism at tier 3 needs a calculation. (P-16, P-17)

**Strongest reading.** Shift current spectra can change sign with energy, so the observation does not argue against it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a; C-003; C-004
- **Would settle it:** A first-principles shift-current spectrum for this structure.
- **Summary:** The Berry-connection term is gauge dependent, so its sign alone is not a physical quantity.

### D-07: Sign change from the phase-gradient term

**Claim (verbatim).** "A sign change is observed, consistent with the polarization tunable ∇k ϕvca component of the shift vector." (III.D, p. 6)

**Internal evidence.** Fig. 3c is a sketch.

**Literature.** The phase-gradient term is not separately gauge invariant [C-003] [C-004]. Point group m does allow out-of-plane currents with different, even opposite, coefficients for the two in-plane polarizations (derivation in Topic 4).

**Alternatives.** Anisotropic absorption changes how much each junction contributes and can reverse a net current.

**Standard practice.** As D-06. (P-16)

**Strongest reading.** Different sign at 0 and 90 degrees is allowed for a shift current in this symmetry.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b; C-003; C-004
- **Would settle it:** A tensor calculation giving sigma_zxx and sigma_zyy of opposite sign.
- **Summary:** Assigns the effect to one gauge-dependent term.

### D-08: Enhanced out-of-plane R at 180 degrees

**Check.** Current per incident watt is shift vector weighted by transition rate, times collection; 0.7 nA/W is also of negative sign. 180 degrees is the same polarization as 0.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** Separate the absorption anisotropy and compute the current per absorbed photon.
- **Summary:** Amplitude depends on absorption and transition strength as well as shift distance.

### D-09: Contacts cannot explain the sign change

**Claim (verbatim).** "making the observed sign change difficult to explain when solely accounting for possible photocurrent contributions originating from the Schottky contact regions." (III.D, p. 6)

**Internal evidence.** The paper draws opposite Schottky currents at the two contacts (Fig. 1c) and reports the junctions are asymmetric. The net current is then a difference, whose sign depends on where light is absorbed; absorption depth changes strongly across 2 to 4.6 eV (Fig. 1a) in a 90 nm flake with interference. Similar magnitudes of the two peaks are not evidence against this.

**Literature.** None needed.

**Alternatives.** This is the alternative in question.

**Standard practice.** Position, side of illumination or thickness must be varied (P-17). (P-17)

**Strongest reading.** One junction alone with fixed sign would not explain the reversal.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a; paper: Fig. 1c
- **Would settle it:** Zero-bias current with illumination from either side, against flake thickness, or a photocurrent map.
- **Summary:** Two opposed junctions with unequal, depth-weighted absorption give comparable currents of either sign.

### D-10: Linear to square-root power law

**Claim (verbatim).** "a characteristic power-law transition from linear to square-root scaling" (Abstract)

**Internal evidence.** Digitizing Fig. 3d: at 0 degrees the fitted log-log exponent is about 0.83 (5-50 W/cm2), 0.72 (50-110) and 0.52 (100-165); at 90 degrees about 0.93, 1.07 (50-110) and 0.56 (100-165), where the data flatten. Exponent uncertainty about 0.15. A 1/2 law holds at most over a factor below 2 in power. No fit parameters or crossover values are reported.

**Literature.** Liang et al. and Zhou et al. report linear-to-square-root transitions and read them as shift current [C-005] [C-006].

**Alternatives.** Trap filling, bimolecular recombination or screening in an ordinary contact photodiode also gives sublinear response.

**Standard practice.** A free exponent with uncertainty. (P-3, P-16)

**Strongest reading.** The current is near linear at low power and sublinear at high power.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3d; C-005; C-006
- **Would settle it:** Power data over at least a decade above the crossover, with free-exponent fits.
- **Summary:** The current becomes sublinear; a one-half exponent is not established over the range.

### D-11: Consistent with shift current

**Claim (verbatim).** "are consistent with a shift-current origin to this bulk photovoltaic effect (BPVE)." (Abstract)

**Internal evidence.** Sign reversal and cos 2t dependence are allowed for a shift current. Both also arise from two opposed junctions with anisotropic, energy-dependent absorption (D-09). Sublinearity is generic (D-10).

**Literature.** Shift current itself is linear in intensity [C-003]; sublinearity needs an extra saturation mechanism.

**Alternatives.** Contact photovoltaic current; photothermoelectric current.

**Standard practice.** P-17 unmet. (P-9, P-16, P-17)

**Strongest reading.** The data do not exclude a shift-current contribution; they are not diagnostic of one.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-003
- **Would settle it:** Symmetric-contact devices of both orientations and a computed shift spectrum.
- **Summary:** Nothing shown rules out a shift current, but nothing separates it from contact currents.

### D-12: Shift current is established and switchable

**Claim (verbatim).** "Our spectral and polarization resolved BPVE photocurrent measurements show the shift current contribution to be dynamically switchable via photon energy and optical polarization" (I, p. 2; title; IV)

**Internal evidence.** The paper shows a measured current with switchable sign (D-02) but isolates no shift contribution. The device has asymmetric Schottky junctions by the paper's own account, symmetry breaking is not demonstrated here (B-02), and no dynamics are measured. The authors note that theory is needed to clarify the origin (III.D), which limits the mechanism but not the title or conclusion.

**Literature.** None decisive.

**Alternatives.** Contact photovoltaic currents (D-09).

**Standard practice.** P-17. (P-6, P-9, P-17)

**Strongest reading.** The zero-bias current in this device is switchable by photon energy and polarization; its origin is open.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; paper: Fig. 3; paper: III.D
- **Would settle it:** A test that separates bulk from contact current: flipped or thickness-varied devices, symmetric or ohmic contacts, position-resolved and circular or both-side illumination.
- **Summary:** The data show a switchable zero-bias current, not that a shift current is what switches.

### D-13: Earlier crossover at 0 degrees

**Check.** Digitized exponents at 5-50 W/cm2 are about 0.8 to 0.9 for both angles, within reading error; at 50-110 W/cm2 they are about 0.7 (0 degrees) and 1.1 (90 degrees).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Would settle it:** Crossover densities with uncertainties from a saturation model.
- **Summary:** Sublinearity sets in earlier at 0 degrees; a square-root crossover is not defined well.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 6 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-12
- Registry changes made in this phase: none
