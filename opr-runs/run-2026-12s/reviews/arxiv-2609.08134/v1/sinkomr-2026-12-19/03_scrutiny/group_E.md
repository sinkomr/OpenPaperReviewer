# Group E: Temperature dependence

### E-01: the continuum broadens and loses weight at 220 K

**Check.** Fig. 4b: at q = -0.48 the 220 K peak at about 0.07 eV is lower than the 35 K one and broader; at q = -0.20 and -0.09 the two curves nearly coincide. SM Fig. 6a shows the same at all momenta. This follows the expected thermal broadening of the spin continuum. The text "loses spectral weight" is true of the peak height; the integrated weight is what the sum rule fixes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4b and SM Fig. 6 show the broadening, mostly near the zone boundary

### E-02: continuous evolution with temperature

**Check.** SM Fig. 6b-e shows spectra at 35, 85, 115, 160, 220 and 300 K at q = -0.46, -0.44, -0.41, -0.39; the text says "near |q| = 0.45", which is a rounding of those four momenta. The evolution is smooth in the plots; "absence of a phase transition" is consistent with the data at four momenta and six temperatures, not a thermodynamic test.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** smooth curves at six temperatures; a light statement

### E-03: nQFI above 4 at 220 K, at least 5-partite

**Claim (verbatim).** "Near the zone boundary, by contrast, the loss and broadening of two-spinon spectral weight suppress the QFI to a value still above 4, certifying at least 5-partite entanglement at 220 K." (p. 6-7)

**Internal evidence.** Fig. 4c (300 dpi, +/-0.1): 220 K at q = -0.48 is 4.6 with bar about 4.25 to 5.0 (+/-0.38), i.e. 1.6 standard errors above 4 (statistics only); at q = -0.46 it is 3.9 (bar 3.5 to 4.2): above 3 by 2.3 standard errors. At least 4-partite is therefore the better-supported depth at 220 K. The projection N(q, Gamma) is computed for the ground state (Eq. 9 uses the ground state) and applied unchanged at 220 K, where kBT/J = 0.076; the tanh^2 factor suppresses the low energy contribution (tanh^2(hbar omega / 2 kBT) at 26 meV is 0.35 and at 61 meV is 0.85, calculation), and the energy-gain side needed in Eq. (4) is handled by a constant subtraction and an anti-Stokes phonon peak (SM S2C) with no statement about the spin response there. No theory curve is drawn at 220 K.

**Literature.** none opened specific to this claim.

**Alternatives.** The same calibration and fit systematics as D-01, plus the temperature dependence of N and the gain side.

**Standard practice.** P-3, P-4, P-21: a systematic uncertainty propagated.

**Strongest reading.** At 220 K nQFI near the zone boundary is about 4.6 (+/-0.4 stat.), certifying at least 4-partite entanglement clearly and at least 5-partite at 1.6 sigma.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c (220 K, q = -0.48, -0.46); Eq. (9)
- **Would settle it:** a 220 K theory curve with the same projection at temperature, and an uncertainty with systematics
- **Summary:** 4.6 +/- 0.4 is 1.6 standard errors above 4 and 4 sigma above 3

### E-04: the depth persists to elevated temperatures

**Check.** "Persists" is qualitative. Fig. 4c shows that nQFI at q = -0.48 falls from 6.5 to 4.6 between 35 and 220 K, and at q = -0.46 from 4.8 to 3.9, while for |q| <= 0.44 the two curves coincide. A depth of at least 4 survives at 220 K at about 4 sigma above 3. The qualitative statement stands whether the 35 K value is 6 or 7.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** nQFI near the zone boundary stays well above 3 at 220 K

### E-05: the thermal state is close to pure

**Claim (verbatim).** "we expect that the thermal (Gibbs) state that describes the state of the system … is not highly mixed and remains close to the ground state at T = 220 K." (SM S9)

**Check.** SM S9 itself states that for a gapless chain the purity "is expected to decay exponentially in the system size N" and shows gamma^(1/N) of about 0.98 at N = 20 for 220 K. Then gamma = 0.98^N is about 0.67 at N = 20, 0.13 at N = 100 and 1.7e-9 at N = 1000 (calculation); for a macroscopic sample the state is highly mixed in the purity sense. At 35 K the "exactly 1" at N <= 20 is a finite-size effect: the thermal length hbar v / kBT with v = (pi/2) J / hbar is about (pi/2)/0.0121 = 130 sites, longer than every N used. The QFI witness is valid for mixed states (Hauke [38], Hyllus [36]) so the conclusion does not need purity.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM S9 text and SM Fig. 9; C-001
- **Summary:** purity per site near 1 gives purity near 0 for large N, and the witness does not need purity

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate (E-01, E-02, E-04 Supported; E-03 Partially Supported; E-05 Unsupported)
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
