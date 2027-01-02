# 03 Scrutiny, group C: Quantum oscillations

### C-01: two frequencies

**Claim (verbatim).** "fast Fourier transformation (FFT) analyses of ∆M reveal two oscillation frequencies, i.e., Fα = 94 T and Fβ = 158 T." (p. 7; Fig. 2(c,g))

**Internal evidence.** Two peaks at matching positions in dHvA (Fig. 2c) and SdH (Fig. 2g). Onsager areas recomputed: 0.90 and 1.51 nm^-2, 0.8 % and 1.3 % of the 116 nm^-2 in-plane zone, as stated.

**Literature.** Standard Onsager analysis.

**Alternatives.** Background-subtraction artefacts are excluded by the two independent probes and the temperature dependence.

**Standard practice.** FFT window, background order and frequency uncertainties are not given (P-2, P-5); a caveat only.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(c,g)
- **Summary:** Both frequencies appear in magnetization and resistance.

### C-02: quasi-2D pockets

**Claim (verbatim).** "These results indicate that Fα and Fβ originate from quasi-2D Fermi pockets with small sizes." (p. 8; Fig. 2(g) inset)

**Internal evidence.** F_beta(49 deg)/F_beta(0) is about 1.45 (read) against 1/cos 49 = 1.52; F_alpha about 1.6; both within the plotted errors.

**Literature.** Standard test of a cylindrical surface.

**Alternatives.** A closed, elongated ellipsoid would also rise with angle but more slowly at high angle; the data stop at 49 deg.

**Standard practice.** Angles beyond 60 deg would sharpen the test (optional).

**Strongest reading.** The claim as written, over the measured angles.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(g) inset
- **Summary:** F(theta) follows 1/cos(theta) to 49 degrees within the error bars.

### C-03: small effective masses

**Claim (verbatim).** "the FFT amplitudes vs temperature curves can be well-fitted by RT , yielding effective masses of mα = 0.094me and mβ = 0.21me ." (p. 8; Fig. 2(d,h))

**Internal evidence.** With B = 9.3 T the factor for m = 0.21 falls to 0.26 of its 2 K value at 10 K; Fig. 2(h) shows 0.24. dHvA and SdH give 0.094 and 0.095 for F_alpha.

**Literature.** Eq. (1) and alpha = 14.69 T/K are standard [C-004].

**Alternatives.** A different mean field would rescale both masses; the window is not stated, but the masses stay small.

**Standard practice.** Uncertainties and FFT window missing (P-2, P-5); a caveat.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(d,h)
- **Summary:** Lifshitz-Kosevich fits reproduce the decay; no uncertainties or field window are given.

### C-04: mass implies linear bands

**Check.** Small cyclotron mass implies steep dispersion. Linearity is worded as possible; the ARPES hole bands are close to linear (Fig. 5c). A small mass alone would not show a Dirac band.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d,h); Fig. 5(c)
- **Summary:** Strong dispersion follows from small masses; linearity is only proposed, and ARPES shows steep hole bands.

### C-05: F_beta assigned to inner hole pocket

**Claim (verbatim).** "the Fβ with a higher frequency can be assigned to the inner hole pockets around the Γ point." (p. 13; also p. 10)

**Internal evidence.** F = 158 T corresponds to 1.51 nm^-2. ARPES gives 1.6 nm^-2 at 70 eV and 2.3 nm^-2 at 100 eV (241 T). The kinship is plausible, with a 52 % mismatch at one photon energy. Cyclotron mass of a linear band, hbar k_F / v_F = 7.62 x 0.085 / 2.5-3.3 = 0.20-0.26 m0, agrees with m_beta = 0.21.

**Literature.** None needed.

**Alternatives.** The same area could be a different orbit; the warping that would explain 1.6 vs 2.3 would give two extremal frequencies (about 168 and 241 T) and only 158 T is reported.

**Standard practice.** Orbit assignment normally compares areas, masses and their k_z extrema with calculation (P-12).

**Strongest reading.** F_beta is consistent with the inner hole pocket as a likely assignment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10; Fig. 2(g)
- **Would settle it:** DFT extremal areas and masses, with SOC, for each Gamma pocket compared with F_alpha and F_beta.
- **Summary:** The area matches at 70 eV (1.6 vs 1.51 nm^-2) but not at 100 eV (2.3), and no second extremal frequency is discussed.

### C-06: no pocket for F_alpha

**Claim (verbatim).** "However, no Fermi pocket responsible for the lower frequency Fα can be identified at present." (p. 13; p. 10)

**Internal evidence.** p. 10 gives the small electron-like pocket 0.5-1 nm^-2, that is 52-105 T; F_alpha = 94 T is 0.90 nm^-2. The two passages are not connected.

**Literature.** None needed.

**Alternatives.** Small 3D pockets along S-Y in the DFT (Fig. 6f) are another candidate; no areas are given.

**Standard practice.** All candidate orbits should be compared by area (P-12).

**Strongest reading.** No pocket has been securely identified for F_alpha; candidates exist.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10; Fig. 5(d,e)
- **Would settle it:** Angle-dependent frequencies and DFT areas for the small pockets.
- **Summary:** The paper reports an ARPES pocket of 0.5-1 nm^-2, which brackets the 0.90 nm^-2 of F_alpha, and does not discuss it here.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
