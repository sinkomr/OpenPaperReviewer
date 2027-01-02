# Phase 3: Group D, Temperature dependence

### D-01: Broadening and softening at 55 K

**Check.** Fig. 3(b) against 3(a) shows broader, weaker, slightly lower modes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Visible directly in Fig. 3.

### D-02: Softening of modes at M and Gamma

**Check.** Fig. 4(a, b) shows both modes at (-0.5,0.5) and the mode at (0,1) moving down and fading up to about 50 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a), (b)
- **Summary:** Visible directly in the temperature maps.

### D-03: Peak shift and width

**Check.** Refitting Fig. 4(c) here gives 8.30 meV at 10 K falling monotonically to 7.10 meV at 50 K. Widths are about 1.9 meV FWHM at 10-20 K and 2.5 meV at 50 K. At 8 meV transfer the instrument resolution is likely close to 1.9 meV (2.3 meV elastic), so low-temperature intrinsic widths are not resolved; no widths are reported. The overall rise is visible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c), Sec. II
- **Summary:** Energies fall and the high-temperature peaks are broader.

### D-04: Fitted exponents

**Claim (verbatim).** "we find the power-law exponent α to be 2.1(4), 2.4(3), and 2.0(5) for the spin-wave modes at ∼8 meV, ∼15 meV, and ∼20 meV, respectively." (Sec. III C, p. 5)

**Internal evidence.** The extracted energies, their errors, the temperature points and the fit range are not shown; only curves on colour maps, ending near 50 K. Refitting the 8 meV peaks of Fig. 4(c) here (9 points, 10-50 K) gives alpha = 2.3, consistent with 2.1(4). The other two exponents cannot be checked.

**Literature.** Nikitin et al. fit the same form in CrBr3 and show the points [C-007].

**Alternatives.** Three free parameters over shifts of 1-2 meV leave alpha weakly determined, as the stated errors show.

**Standard practice.** Show E(T) with errors and state the window (P-2, P-12).

**Strongest reading.** Three fits give exponents compatible with 2 within 0 to 1.3 stated standard errors.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III C, Fig. 4
- **Would settle it:** A figure or table of E(T) with uncertainties and the fit range.
- **Summary:** The 8 meV exponent is reproducible; the data behind the other two are not shown.

### D-05: T^2 renormalization

**Claim (verbatim).** "we find that the magnon energy follows a T 2 -renormalization behavior at elevated temperatures" (Abstract; Sec. V)

**Internal evidence.** Exponents 2.1(4), 2.4(3), 2.0(5). Refit of the 8 meV peaks here: best alpha = 2.3, rms residual 0.036 meV; alpha fixed at 1.5, 2, 2.5, 3 gives 0.066, 0.041, 0.038, 0.053 meV, comparable with the digitisation precision. A form following the order parameter, a + b(1 - T/61.6)^0.23, with no free exponent, gives 0.050 meV.

**Literature.** Pershoguba et al. predict T^2 for a gapless honeycomb ferromagnet at low T [C-006]. With an anisotropy gap the expected form is T^2 exp(-gap/T) [C-008]; with the 0.37 meV (4.3 K) gap of ref. 16 [C-010] the local exponent 2 + 4.3/T is 2.4 at 10 K and 2.1 at 50 K.

**Alternatives.** Other power laws between about 1.5 and 3, or a magnetization-like form, describe the 8 meV data nearly as well. The range reaches 0.8 Tc, outside the low-temperature expansion.

**Standard practice.** Many temperatures with errors, stated window, window-dependence test (P-12).

**Strongest reading.** The paper states errors on the exponents and says "approximately" T^2 (Secs. I, IV, V). The abstract says "follows", and energies for two of the three modes are not shown. The softening up to 50 K is compatible with T^2 but does not single it out.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-006; C-008; C-010
- **Would settle it:** E(T) points with errors down to lower T, fitted over several windows against competing forms.
- **Summary:** Data are compatible with T^2 but exponents are loose and extracted energies are mostly not shown.

### D-06: Consistency with interacting spin waves

**Claim (verbatim).** "This is consistent with α = 2 as expected for an interacting spin-wave model [9]." (Sec. III C, p. 5; abstract ("consistent with magnon-magnon interactions"))

**Internal evidence.** The three exponents agree with 2.

**Literature.** T^2 follows from interacting spin-wave theory [C-006] and was verified in CrBr3 [C-007].

**Alternatives.** Other mechanisms (magnon-phonon coupling, magnetization scaling) are not tested, but the claim only says consistent.

**Standard practice.** A calculated renormalization for CrI3 parameters would test the size, not only the exponent.

**Strongest reading.** The exponents do not disagree with interaction theory.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III C; C-006
- **Summary:** The statement of consistency is accurate, though it is a weak test.

### D-07: Overdamped above Tc

**Claim (verbatim).** "With increasing temperature, the magnons soften, broaden, and eventually become overdamped above Tc ." (Sec. IV, p. 5)

**Internal evidence.** Fig. 3(c) at 80 K shows broad, weakly structured intensity. No damping ratio or linewidth is extracted.

**Literature.** None cited.

**Alternatives.** Short-range correlated paramagnons and overlapping broad modes would look the same at this statistics.

**Standard practice.** Fit a damped-oscillator lineshape and compare damping with frequency.

**Strongest reading.** Excitations are strongly broadened above Tc.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c)
- **Would settle it:** Damped-harmonic-oscillator fits above Tc.
- **Summary:** Strong broadening is shown; overdamping is not quantified.

### D-08: Stronger renormalization of the lower branch

**Claim (verbatim).** "The stronger renormalization of the lower-energy branch suggests that the thermal response depends sensitively on the local dispersion and available phase space for scattering." (Sec. IV, p. 5)

**Internal evidence.** Curve ends read from Fig. 4(a, b): 8.35 to 7.2 meV (1.15 meV, 14 %), 15.4 to 14.15 (1.25 meV, 8 %), 19.9 to 18.1 (1.8 meV, 9 %), each +/-0.2 meV. At the same Q the two branches shift by the same amount; only the fractional change is larger for the lower one.

**Literature.** None cited.

**Alternatives.** A common absolute shift (a Hartree-like term) would give this fractional difference without special phase space.

**Standard practice.** Say whether the comparison is absolute or relative, with errors.

**Strongest reading.** The lower branch at M softens by a larger fraction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a), (b)
- **Would settle it:** Fitted shifts with errors and a calculated self-energy for each branch.
- **Summary:** Only the fractional softening is larger; absolute shifts of the two M-point branches are equal within reading error.

### D-09: CrBr3 comparison

**Check.** Nikitin et al. report T^2 renormalization and a gapless cone in CrBr3 [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-007
- **Summary:** The cited work reports both.

## Group D summary

- Verdicts: 5 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03, D-04
- Registry changes made in this phase: none
