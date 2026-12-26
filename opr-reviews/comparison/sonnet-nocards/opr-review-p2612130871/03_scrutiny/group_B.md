# Group B: Origin of the emission

### B-01: polarization insensitivity

**Claim (verbatim).** "This polarization insensitivity rules out optical rectification, the photogalvanic effect [33], and the helicity-dependent photon-drag currents reported in Mn3 Sn [24]." (p. 2, Fig. 1e)

**Internal evidence.** Fig. 1e shows LP, LCP and RCP waveforms that are nearly identical, and an inset with amplitude flat (about 4.5 a.u.) over 0 to 90 degrees LP angle. This is at 10 K and 7 T only. The LP waveform differs slightly from LCP/RCP at early times (about -1.5 to -1 ps).

**Literature.** [24] (abstract [C-010]) attributes the emission of an epitaxial Mn3Sn film to photon drag, found from "pump polarisation, magnetic field, and sample orientation" dependence, so a polarization-independent signal is not that mechanism. [33] is a review of symmetry-broken emitters; used for the photogalvanic effect, not opened beyond its record.

**Alternatives.** Polarization-independent processes are not excluded: a magnetic-field-induced second-order response (odd in field, isotropic in the film plane at normal incidence), or thermal and demagnetization mechanisms. Polarization independence excludes the polarization-dependent nonlinear terms, not every second-order process.

**Standard practice.** Pump-polarization dependence is a standard first filter; fluence dependence is a usual second filter (P-24). Only the polarization test is shown.

**Strongest reading.** Helicity-dependent photon drag and polarization-dependent rectification and photogalvanic terms are excluded. A polarization-independent nonlinear term is not.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e; C-010
- **Would settle it:** pump-fluence dependence (linear for thermal gradient, quadratic for a second-order optical process).

### B-02: field reversal inverts the waveform

**Check.** Fig. 1f (blue +7 T, red -7 T) shows mirrored waveforms for both pump sides; Fig. 2a,c show the field-odd component in the full sweep. This shows the signal is odd in field. "Magnetic origin" here means field-odd, which also covers ordinary Nernst effects (handled in B-06 and C-06).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-03: polarity preserved on switching pump side

**Check.** In Fig. 1f the film-side and substrate-side traces for +7 T both start negative then turn positive (film side: -4.4 at about -0.5 ps then +3.9 at 0 ps; substrate side: -5.3 at about -2.9 ps then +3.3). The substrate-side pulse arrives about 2.4 ps earlier because of the different path through the 0.5 mm MgO. Recomputed: the delay difference of film-side THz passing the substrate (group index of THz about 3.1, so 0.5 mm x (3.1 - 1)/c = 3.5 ps) against substrate-side pump delay (about 0.5 mm x (1.74 - 1)/c = 1.2 ps) is about 2.3 ps, which matches. Amplitudes and the trailing shape differ by side and this is not discussed, but polarity is the point here.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-04: interfacial spin-to-charge conversion excluded

**Check.** The logic (a spin-current-based signal inverts when the stack is flipped relative to the pump) is the standard one for bilayers; the observed invariance (B-03) is therefore evidence against a spin-current-plus-inverse-spin-Hall origin. The result is shown for the 1 nm oxidized W cap and the Mn3Ga/MgO interface together; an inverse spin Hall conversion inside Mn3Ga would also invert on flipping in the thin-film limit, per [35] [C-001]. This leaves a thermal or dipole origin, which are discussed in B-07 and B-09. The conclusion is limited to spin-current mechanisms.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-05: 30 nm exceeds the penetration depth, so the gradient is bulk

**Claim (verbatim).** "Since the 30-nm thickness of Mn3 Ga exceeds the typical optical penetration depth of hexagonal Mn3 X metals at 800 nm [37], laser absorption produces a bulk longitudinal temperature gradient ∂z T (t) ẑ fixed by the pump propagation direction regardless of sample orientation [35]." (p. 2)

**Internal evidence.** Only one thickness (30 nm) and one fluence (0.25 mJ/cm2) are measured. The flip invariance of Fig. 1f is consistent with a "thick-film" gradient.

**Literature.** [37] (full text [C-004]) states for a 20 nm polycrystalline Mn3Sn film "The film thickness of 20 nm is less than the penetration depth (22 nm) of the optical pump". So the number is for Mn3Sn, not Mn3Ga, and 30 nm is only 1.4 times 22 nm (about 74% absorbed in a single pass by 1 - exp(-30/22)). [35] (full text [C-001]) says the critical thickness "is highly related to the optical penetration depth and thermal properties", shows that mechanisms dominate in different thickness ranges, and uses Fe films of 55 nm, about 3 times the penetration depth of 17.3 nm, for the thick-film behaviour.

**Alternatives.** Interface-weighted temperature gradients (thin-film regime) at a thickness near the penetration depth.

**Standard practice.** Show thickness dependence or the measured optical constants of the film (P-25).

**Strongest reading.** The flip invariance observed is consistent with a gradient set by the pump direction; the 30 nm thickness is only marginally above a penetration depth borrowed from Mn3Sn, and no thickness series tests it.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2, Fig. 1f; C-004; C-001
- **Would settle it:** the optical penetration depth of this Mn3Ga film at 800 nm and a thickness series.

### B-06: persistence at 0 T excludes the ordinary Nernst effect for the zero-field signal

**Check.** Fig. 1c shows a clear 0 T waveform (about 40% of the 7 T peak in that panel), and Fig. 2c shows the loop with two distinct branches at B = 0 of opposite sign (the field-odd part pairs opposite sweep directions), so the zero-field signal reverses with the history of the field, which a nonmagnetic or Lorentz-force term cannot do. The claim is limited to the zero-field signal in the easy-plane geometry; the paper does not claim to exclude the ordinary Nernst effect for the 7 T signal.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-07: net moment tiny, so dipole radiation negligible

**Claim (verbatim).** "In Mn3 Ga, because the nearly compensated 120◦ spin texture carries only a tiny net magnetization [27, 28], magnetic-dipole radiation from ultrafast demagnetization is negligible [38, 39]." (p. 2)

**Internal evidence.** No magnetization measurement, estimate of the dipole-radiated field or time-resolved magneto-optics is given for these films; the claim rests on citation. The paper's own data show moment-related behaviour: a field-linear hard-axis response (C-06) and a signal that keeps rising above 2 T (C-04).

**Literature.** [38] (abstract [C-007]) shows dipole emission from demagnetization of Ni films, E proportional to d2M/dt2; it establishes the mechanism, not its size in Mn3Ga. [39] (abstract [C-008]) is about single Fe films. [28] (abstract [C-006]) gives "a weak net magnetic moment of about 0.05 muB per formula unit" for Mn2.4Ga, a different composition. [42] (abstract [C-011]) reports "a steep increase of spontaneous magnetization" on a low-temperature distortion, and [43] [C-002] an enhanced net in-plane moment in the distorted phase. For Mn3Sn films, [22] (abstract [C-009]) states that "the THz emission originates from both magnetic-dipole and superdiffusive transient spin current". The literature does not show that dipole emission is negligible in these films.

**Alternatives.** Demagnetization of the weak (and field-induced) moment radiates E perpendicular to M, is odd in M, independent of pump polarization and keeps its sign on sample flipping, so B-01, B-02 and B-03 do not exclude it; [35] says so (B-09).

**Standard practice.** A bound from the measured moment, or a test that separates the two (pump-direction reversal, TR-MOKE) (P-7, P-24, P-26).

**Strongest reading.** The net moment of this material class is small relative to a ferromagnet, so the dipole term is expected to be smaller; how much smaller, for this film at 10 K and 7 T, is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2, no measurement; C-001; C-009; C-002
- **Would settle it:** magnetometry on the film with an estimate of the radiated d2M/dt2 field, or the bidirectional-pump test of [35].

### B-08: the form of Eq. (1)

**Check.** The symmetry form j ∝ ∇T x (vector) is the standard form of a transverse thermoelectric current. In a noncollinear antiferromagnet the vector can be written as the octupole K; the same form holds if the vector is the weak net moment locked to K, so Eq. (1) does not by itself favour K over M. The paper does not claim otherwise in this sentence.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-09: symmetries identify a bulk anomalous Nernst current

**Claim (verbatim).** "Pump-polarization, fieldreversal, and sample-flipping symmetries identify a bulk anomalous Nernst current driven by a laser-induced longitudinal thermal gradient." (Abstract; Fig. 1e,f)

**Internal evidence.** Three tests are shown: pump polarization (Fig. 1e), field reversal (Fig. 1f), pump-side or sample flip (Fig. 1f). They establish that the signal is polarization independent, odd in field and unchanged in sign on flipping. They do not include a reversal of the pump direction at fixed sample orientation, a fluence series, a thickness series, or any measurement of the film's net magnetization.

**Literature.** [35] (full text [C-001]) is the paper's own benchmark. It states that the "current method based on flipping sample ... is insufficient to distinguish the ANE induced THz emission from the other two contributions" (ultrafast demagnetization and the anomalous Hall effect), that in a "thick" film ANE emission "remains the same upon the sample flipping, but flips its sign when the pump direction is reversed", and that this "can serve as a fingerprint". Demagnetization emission also keeps its sign on flipping ([35]: expected to maintain its sign "when the sample is flipped"). Only the flipping test was done here. [32] (full text [C-003]) shows nonmagnetic metals emit field-odd THz via the ordinary photo-Nernst effect in the same type of setup, so a field-odd signal in a metal film does not by itself indicate anomalous transport.

**Alternatives.** (1) Magnetic-dipole radiation from ultrafast demagnetization (see B-07): same symmetries; excluded only by an assertion. (2) Ordinary photo-Nernst in Mn3Ga: excluded only for the zero-field signal (B-06). (3) Octupole versus weak-moment anomalous Nernst: see D-05.

**Standard practice.** The benchmark's fingerprint is the pump-direction reversal; thickness and fluence series are usual (P-24, P-25, P-17).

**Strongest reading.** The emission is a field-odd, polarization-independent, flip-invariant, in-plane-polarized signal consistent with a thermal-gradient-driven transverse current with E perpendicular to M or K. Whether that current is an anomalous Nernst current, as opposed to dipole emission from demagnetization, is not shown. The word "bulk" is consistent with the flip test but untested by thickness.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e,f, p. 2, no pump-direction reversal; C-001; C-003
- **Would settle it:** the bidirectional-pump measurement of [35] (reverse the pump direction at fixed sample), plus a pump-fluence and film-thickness series.

## Group B summary

- Verdicts: 5 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-07 and B-09 (D-05, F-05)
- Registry changes made in this phase: none
