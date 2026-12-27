# Phase 3: Group D: Weak antilocalization and the Rashba parameter

### D-01: Fitted amplitude alpha of about 10^6

**Claim (verbatim).** "We estimated α (∼ 10^6) to be a large magnitude commonly observed in multi-channel 3D conductors due to the contributions of numerous parallel conduction channels." (Sec. III.B, p. 8; Eq. 2)

**Internal evidence.** The paper itself defines alpha = -1 "per conduction channel" for WAL. In S/um units, e2/(pi h) / t for t = 22.3 nm is 5.5e-4 S/um, so alpha = 1e6 gives 5.5e2 S/um, the size of the plotted Delta sigma (Fig. 5a, about -5e2 S/um). The prefactor is thus a free scale that absorbs a change of tens of percent in conductivity. A film 11-41 nm thick with l_phi of 10-35 nm contains of order one coherent layer, not a million channels. No test shows the fit is diffusive: the Hall mobility of 730 cm2/Vs at 100 K (Fig. S9b) already gives a mean free path hbar k_F mu / e of about 200 nm (n = 2.4e21 cm-3), well above l_so (4-12 nm) and l_phi, with higher values at 2 K.

**Literature.** C-002 (STA/LSAT) and C-003 (SNO/LSAT) fit the same theory with the amplitude fixed at e2/(pi h) and obtain good fits; C-003 rejects an HLN fit whose length differs from hbar k_F mu / e by two orders. HLN theory is for the diffusive limit.

**Alternatives.** Classical MR fitted by a flexible form; a free amplitude hides the mismatch.

**Standard practice.** Amplitude of order one (P-24), diffusive check (P-25), fit range below the transport field.

**Strongest reading.** The data can be described by an HLN-shaped function with a free amplitude of 1e6 and a B^2 term; that is not the quantum correction.

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: Sec. III.B p. 8 (alpha = -1 per channel versus 10^6); paper: Fig. 5a; paper: Fig. S9b; C-002; C-003
- **Would settle it:** Refit with alpha constrained to about 1 per 2D layer and fit range below the transport field, and report l_e.

### D-02: The HLN-plus-B^2 expression fits the data

**Check.** The red curves follow the data points in Fig. 5a (22.3 nm) and Fig. S8 (three other thicknesses) from 2 to 50 K. No residuals, parameter uncertainties or fit ranges are given. A form with a free amplitude, B_phi, B_so and a B^2 term is flexible, so agreement alone says nothing about the origin (see C-05, D-01).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-03: B_so and B_phi comparable to LAO/STO

**Check.** Values read from Fig. 5b,c agree with the ranges quoted (B_so 1-10 T, B_phi 0.15-3.7 T). The LAO/STO ranges were not re-opened here beyond the abstract of [56], and the B_phi values up to 3.7 T are at 50 K while the benchmark is at 1.5 K. Since the fits themselves are not established as WAL (D-01), the comparison is only a comparison of fit parameters.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-04: l_phi larger than the film thickness proves quality

**Claim (verbatim).** "The observation that lϕ exceeds the physical thickness of the STA film confirms the exceptional structural and electronic quality of our epitaxial films." (Sec. III.B, p. 8)

**Internal evidence.** Fig. 5e gives l_phi of about 30-35 nm at 2-10 K, below 25 nm above 20 K. It exceeds 22 nm only at low temperature, and is below the 41.2 nm film thickness at all temperatures. l_phi depends on inelastic scattering; the paper links it to quality, yet l_phi falls below 10 K in Fig. 5e, which is unlike a disorder-limited length.

**Literature.** C-002 reports l_in larger than thickness as indicating 2D character, not quality.

**Alternatives.** Any low-temperature metal can have l_phi above 20 nm.

**Standard practice.** Quality is shown by structural and transport benchmarks (A-01, A-02), not l_phi.

**Strongest reading.** l_phi at low temperature is comparable to or larger than the thinner films' thickness; this indicates 2D coherence, not quality.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5e; C-002
- **Would settle it:** None needed beyond rewording.

### D-05: e-e dephasing from l_phi ~ T^-1/2

**Claim (verbatim).** "with an extracted exponent of p = 1/2 [see Fig. 5(e)]. This scaling indicates that electron-electron (e–e) scattering, rather than electron-phonon (e–ph) scattering, is the dominant dephasing mechanism in this temperature regime [58]" (Sec. III.B, p. 8; Fig. 5e)

**Internal evidence.** Fig. 5e overlays a ~T^-0.5 curve on six temperatures from 10 to 50 K per film, without uncertainty or a free-exponent fit. The exponent 1/2 is the 2D e-e value, whereas the HLN fit is described as 3D (alpha = 1e6) and the 41.2 nm film exceeds l_phi.

**Literature.** [58] not opened (background).

**Alternatives.** Other powers (e.g. 3/4 for 3D e-e) or e-ph contributions over such a narrow range.

**Standard practice.** Free-exponent fit with uncertainty.

**Strongest reading.** l_phi falls roughly as T^-1/2 between 10 and 50 K, consistent with 2D electron-electron dephasing if the fitted lengths are meaningful.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 5e
- **Would settle it:** Fit of l_phi(T) with free exponent and error bars on more temperatures.

### D-06: l_so shorter than l_phi

**Check.** At 2-20 K Fig. 5e gives l_phi of 22-35 nm and Fig. 5f gives l_so of 4-12 nm, so the statement is true for the fitted values; at 50 K the two are comparable (6-10 versus 8-10 nm). It is an observation about fit parameters (D-01).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-07: alpha_R = 1.2e-12 eV m

**Claim (verbatim).** "The calculated value is αR = 1.2 × 10−12 eV · m" (Abstract; Sec. III.B, p. 8; Fig. 5)

**Internal evidence.** The relation uses an effective mass m that the paper does not give. With l_so about 11-12 nm at 2 K (Fig. 5f) the quoted value needs m of about 2.8 m0 (1.1-1.4e-12 for m = 2.8 m0, l_so = 10-12 nm); with m = m0 it would be 3.2-3.8e-12 and with m = 0.5 m0 6-8e-12. 2.8 m0 is the SNO value used in C-002, apparently adopted without comment. The paper does not say which thickness or temperature gives 1.2e-12: l_so varies from 4 to 12 nm (Fig. 5f), a factor of three in alpha_R, and the 11.4 nm film dips at 12 K. No uncertainty is given. The mechanism (D'yakonov-Perel, which gives Rashba) is not tested: C-003 shows tau_so^-1 proportional to tau_p; no such test is given here. Elliott-Yafet in a heavy 5d metal would give a short l_so without any Rashba term.

**Literature.** C-002 obtains 8.8e-13 to 1.7e-12 eV m for STA on LSAT with the same relation and stated m = 2.8 m0; C-003 gives about 1e-12 for SNO with a DP test. The value is in the range of those works, which also report the 2D, bounded-amplitude fits that this paper's fit is not (D-01).

**Alternatives.** Elliott-Yafet spin relaxation; classical MR absorbed by the fit (C-05, D-01); STO or interface contributions with their own SOC.

**Standard practice.** State m, T and thickness; show tau_so against tau_p; give an uncertainty (P-26, P-27, P-3).

**Strongest reading.** If the WAL fit is taken at face value, l_so is 4-12 nm, and a Rashba parameter of order 1e-12 eV m follows for m near 2.8 m0 under a DP mechanism. Neither the fit, nor m, nor the mechanism is established.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-01, C-05
- **Basis:** paper: Eq. 2 and Fig. 5f; paper: Sec. III.B p. 8 (no effective mass stated); C-002; C-003
- **Would settle it:** Constrained refit (D-01), m from the band structure or Shubnikov-de Haas, and tau_so versus tau_p across films.

### D-08: The Rashba coupling is interfacial

**Claim (verbatim).** "Analysis of the WAL data using the Hikami-Larkin-Nagaoka model yields a giant interfacial Rashba spin-orbit coupling parameter of αR ≈ 1.2×10−12 eV·m" (Abstract; Sec. I, p. 2; Fig. 5)

**Internal evidence.** Fig. 5f gives l_so of 9-12 nm at 2 K for all four thicknesses (11.4-41.2 nm) and B_so is nearly temperature- and thickness-independent (Fig. 5c). An interfacial contribution would carry a thickness-dependent weight of the current. The paper elsewhere says conduction at low temperature is shared among STA bulk, STO and the interface, and the WAL fit is applied to the total.

**Literature.** C-002 obtains 8.8e-13 to 1.7e-12 eV m for STA on insulating LSAT, chosen "to exclude interface conduction", the same size as here, so no STO interface is needed to produce the number. C-001 shows STA on GdScO3 behaves differently from STA on STO in resistivity.

**Alternatives.** Bulk STA (heavy Ta, Elliott-Yafet or bulk effects); the oxygen-reduced STO layer or 2DEG; the interface. Nothing separates them.

**Standard practice.** A control on a non-STO insulator and thickness scaling (P-28, P-6).

**Strongest reading.** The WAL-form analysis of the whole stack gives l_so near 10 nm. Where the spin-orbit coupling resides (film, substrate or interface) is not determined.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-07
- **Basis:** paper: Fig. 5f; paper: Fig. 5c; C-002
- **Would settle it:** The same analysis on STA/LSAT and STA/GdScO3 grown in the same chamber and on a bare reduced STO substrate.

### D-09: Among the highest for oxide interfaces

**Claim (verbatim).** "ranking among the highest reported for oxide heterointerfaces" (Abstract; Sec. III.B, p. 8; Fig. 5d)

**Internal evidence.** Fig. 5d (read at 220 dpi, log scale in eV nm): STA/STO (this work) is at about 1.2e-3; SrNbO3/STO about 9e-4; SrIrO3/STO about 5e-5. Above STA are AlOx/KTaO3 about 7e-3, EuO/KTaO3 about 9e-3, CaZrO3/STO about 1.2e-2 and LaAlO3/STO about 2e-3. STA is fifth of the seven oxide systems drawn. The text calls it "one of the largest".

**Literature.** C-007 (abstract) describes a large, tunable Rashba effect at LAO/STO. C-002 reports STA films up to 1.7e-12 eV m on LSAT.

**Alternatives.** None needed: the claim is a comparison with the paper's own figure.

**Standard practice.** A ranking should use the same method and temperature for all entries and state ranges.

**Strongest reading.** The value is similar to SrNbO3, larger than SrIrO3 and below four oxide interfaces in the paper's own Fig. 5d. The abstract's ranking is a headline claim and does not stand; the comparison with other metallic oxide films (D-11) is a different statement.

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 5d
- **Would settle it:** Replot Fig. 5d with ranges and references, or reword to "comparable to other metallic oxide films".

### D-10: Comparable to SrNbO3 at 1.0e-12 eV m

**Check.** C-003 (full text) reports a Rashba parameter "on the order of 1e-12 eV m" for SNO films, and C-002 states that the STA values (8.8e-13 to 1.7e-12) are slightly larger than the SNO values of [59]; 1.0e-12 is consistent with both, though the exact figure is read from [59]'s plot.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-11: Exceeds other metallic oxide thin films

**Claim (verbatim).** "exceeds values reported in other metallic oxide thin films" (Sec. I, p. 2)

**Internal evidence.** 1.2e-12 is 1.2 times the SNO value (1.0e-12) with no uncertainties on either and is larger than SrIrO3 (about 5e-5 eV nm, Fig. 5d).

**Literature.** C-002 reports STA films with up to 1.7e-12 eV m, above 1.2e-12.

**Alternatives.** None needed.

**Standard practice.** Quote ranges, not single values.

**Strongest reading.** The value is in the range of the other Ta/Nb perovskite films, and above SrIrO3.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5d; C-002
- **Would settle it:** Quote ranges and uncertainties.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07
- Registry changes made in this phase: none
