# Group C: Emission and mechanism identification

### C-01: Emission at 7 T and at 0 T

**Check.** Fig. 1c, d: clear single-cycle pulse at 7 T (about +3.9 / -4.4, arbitrary units), a 0 T pulse of about +1.6 / -1.1, both larger than the bare-MgO trace at the same delays. A trapped field in the magnet after a 7 T excursion would be tens of mT at most, giving under 1% of the 7 T ordinary-Nernst-type signal if linear, so the 0 T signal is not a residual-field effect; Fig. 2c shows a hysteresis loop with remanence. Single film, no error bars.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: Polarization insensitivity

**Check.** Fig. 1e: LP, LCP and RCP waveforms nearly coincide at 10 K, 7 T; inset flat over 0 to 90 degrees. Because the film has in-plane anisotropy, any second-order process (optical rectification, shift or injection current, magnetization-induced rectification) would normally depend on polarization angle; LCP equal to RCP excludes helicity-dependent photon drag as in C-009 (abstract). Limits: one field, one temperature, no error bars, and the inset amplitude (about 5) matches neither the +3.8 peak nor the 8.6 peak-to-peak in the same panel (Q-1). The cited [33] (C-030) is a general survey (abstract) and was not shown to say anything specific here.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-03: Field reversal inverts the waveform

**Check.** Fig. 1f, film-side traces at +7 T and -7 T are inverted copies. "Magnetic origin" here means field-odd; it does not by itself separate magnetic order from the ordinary Nernst effect (see C-09).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-04: Sample flipping excludes cap-interface spin-to-charge conversion

**Internal evidence.** Fig. 1f: film-side and substrate-side waveforms at +7 T have the same polarity (minimum before the main positive peak) and similar amplitude (extrema of magnitude about 4 to 5 in both); the substrate-side trace is shifted by about 2.5 ps by the substrate.

**Literature.** For an ISHE emitter flipping reverses the spin-current direction and inverts the signal (C-028 and C-029 not opened; C-001 full text confirms the principle for interface contributions: the "interface" gradient points away from the substrate and flips polarity on sample flipping).

**Alternatives.** The test targets contributions whose sign follows the interface. It does not test bulk contributions (see C-07, C-09).

**Standard practice.** Sample flipping is a standard first test; C-001 states that flipping alone cannot separate other bulk mechanisms.

**Strongest reading.** A contribution whose sign follows the film/substrate or film/cap interface is not dominant.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-05: Bulk longitudinal gradient fixed by pump direction

**Internal evidence.** Asserted from [37] and [35]. The empirical flip invariance in Fig. 1f is the only direct evidence. No thickness series.

**Literature.** C-003 (full text): the 20 nm Mn3Sn film "is less than the penetration depth (22 nm) of the optical pump" at 1.55 eV (800 nm), polycrystalline Mn3Sn on SiO2, not Mn3Ga. Recomputed: 30/22 = 1.36, so exp(-30/22) = 0.26 of the intensity still reaches the back of the film. C-001 (full text) finds the bulk-ANE sign pattern for Fe films 45 to 90 nm thick, with a penetration depth of about 17 nm (2.6 to 5.3 penetration depths), and an interface-dominated regime at 9 nm; it explicitly states that the bulk and interface gradients compete as a function of thickness.

**Alternatives.** Competing interface gradient at 30 nm is possible; the flip result suggests it does not dominate.

**Strongest reading.** The observed flip invariance indicates that the dominant gradient sign is set by the pump direction; the statement that 30 nm "exceeds" the penetration depth rests on a Mn3Sn value and is a margin of only about 1.4.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f; C-003; C-001
- **Would settle it:** a thickness series and the Mn3Ga optical constants.

### C-06: Zero-field emission excludes the ordinary Nernst effect there

**Check.** The ordinary Nernst current needs a Lorentz force, so it vanishes at zero field; the 0 T signal (Fig. 1c) is clearly above the substrate trace and the loop (Fig. 2c) has a remanent branch. A trapped magnet field of tens of mT is far too small (see C-01). The claim is limited to the zero-field part.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-07: Magnetic-dipole radiation from demagnetization is negligible

**Claim (verbatim).** "In Mn3Ga, because the nearly compensated 120° spin texture carries only a tiny net magnetization [27, 28], magnetic-dipole radiation from ultrafast demagnetization is negligible [38, 39]." (p.2)

**Internal evidence.** Asserted. No estimate of the net moment, of its demagnetization fraction, or of the radiated field is given.

**Literature.** C-015 (abstract) and C-014 (abstract) concern ferromagnetic films: dipole emission scales with d2M/dt2, so it cannot establish negligibility for another material by itself. C-006 (full text) gives a spontaneous in-plane moment of 0.002 to 0.05 muB per formula unit at 10 K for Mn2.4Ga: small but not zero. C-005 (abstract) reports a steep rise of spontaneous magnetization below about 170 K for a Mn-rich bulk sample. The paper's own introduction cites [22] as attributing Mn3Sn single-layer emission to demagnetization of weak moments; C-008 (abstract) says magnetic-dipole emission contributes in Mn3Sn films; C-010 (abstract) reports magnetic-dipole-type pulsed magnetization emission in the AFM phase of Mn3Ga/Pt samples. In an applied field a moment is induced as well.

**Alternatives.** Dipole radiation has the same polarity rules as the observed signal: E perpendicular to the moment (C-015), odd in field, and, as C-001 states, a thick-film demagnetization signal keeps its sign on sample flipping, like the bulk ANE; it can only be separated by reversing the pump direction, which was not done. Nothing in the paper excludes it.

**Standard practice.** Estimate the radiated field from the measured moment and demagnetization, or separate by pump-direction reversal and waveform shape (P-26).

**Strongest reading.** The expected size of the dipole contribution is unknown; "negligible" is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.2 (no estimate); C-001; C-006; C-008
- **Would settle it:** pump-direction reversal and an estimate of the dipole emission from the film's measured magnetization dynamics.

### C-08: Equation (1)

**Check.** Equation (1) is the standard anomalous Nernst form, current along the cross product of the gradient and the order-parameter vector (C-016, C-018 abstracts: theory of octupole-induced AHE and large ANE in Mn3Ga). Only the in-plane component of K perpendicular to z contributes in this film, since K and the gradient both lie in the kagome plane for K along the plane's trace; the anisotropy of the Nernst tensor (strongly anisotropic AHE in Mn3Ga, C-004) is not included but does not change the symmetry statement.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-09: Symmetries identify a bulk anomalous Nernst current (headline)

**Claim (verbatim).** "Pump-polarization, field-reversal, and sample-flipping symmetries identify a bulk anomalous Nernst current driven by a laser-induced longitudinal thermal gradient." (Abstract; p.2)

**Internal evidence.** Fig. 1e, 1f and Eq. (1). The signal is odd in field, independent of pump polarization, present at zero field, preserves polarity on sample flipping, and is polarized perpendicular to B. These are consistent with a thermally driven transverse thermoelectric current with a bulk gradient.

**Literature.** C-002 (full text), by the same group with the same setup, films capped with MgO(2 nm)/W(1 nm) and the same detection, shows that nonmagnetic Pt, W and Ta films at 10 K and 7 T show E perpendicular to B, polarity reversal with field, pump-polarization independence, and linear-then-sublinear field dependence, all assigned to the ordinary photo-Nernst effect, with an amplitude of about 10% of a benchmark spintronic emitter for 5 nm Pt. The fingerprints used in the present paper therefore do not distinguish an anomalous from an ordinary Nernst contribution in a field of 7 T. C-001 (full text) states that sample flipping alone is "insufficient" to distinguish ANE from demagnetization or AHE contributions and uses pump-direction reversal and thickness series for that; neither is done here. No fluence dependence (C-002 uses it as a diagnostic), no dc Nernst or Hall sign correlation on the film (as in C-002, C-013), no estimate of the expected amplitude.

**Alternatives.** (1) Ordinary photo-Nernst effect at 7 T: excluded only for the zero-field part (C-06). (2) Magnetic-dipole radiation from the weak or field-induced moment: not excluded (C-07). (3) Superdiffusive spin-current/ISHE in the bulk (C-008 abstract assigns part of Mn3Sn emission to it): not tested. (4) A crystal-locked non-magnetic Seebeck emission, present (Eeven, D-09).

**Standard practice.** Fluence, thickness, pump-direction reversal and a magnitude estimate (P-23 to P-27).

**Strongest reading.** The emission is a thermally driven, bulk-gradient transverse current whose zero-field remanent part (C-06) shows magnetic-order dependence and whose symmetry matches an anomalous Nernst current; that it is the anomalous Nernst effect, dominantly and rather than ordinary photo-Nernst or dipole radiation at 7 T, is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 1e, 1f, no fluence or thickness data; C-002; C-001
- **Would settle it:** pump-direction reversal and fluence and thickness series on the film, plus the dc anomalous Nernst/Hall sign and magnitude of the same film.

## Group C summary

- Verdicts: 6 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-07, C-09, C-01
- Registry changes made in this phase: none
