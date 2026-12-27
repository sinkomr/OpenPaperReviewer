# Group B: THz emission and symmetry tests (Fig. 1)

### B-01: Emission at 7 T and finite signal at 0 T

**Check.** Fig. 1c shows a single-cycle pulse of about 4 units at 7 T and about 1.6 at 0 T from the film, against a much smaller bare-MgO trace near t = 0. The attribution of the zero-field signal to remanent magnetic order is supported by the hysteresis in Fig. 2c, whose zero-field value (about 1.6) matches. One film, one measurement, no uncertainty (P-18).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Bare-MgO control

**Claim (verbatim).** "Exciting a bare MgO substrate under identical conditions yields only a weak, field-independent background from the parasitic nonlinear response of the cryostat windows [32]." (p. 2)

**Check.** Fig. 1c shows the bare MgO trace at 7 T only. Its amplitude near t = 0 is a fraction of the film's 0-T signal, but its late structure near 3 ps reaches about 1.5, comparable to the film's 0-T pulse (about 1.6); the film attenuates that echo ("suppressed reflection echo near 3 ps"). Field independence of the substrate trace is inferred, not shown (no MgO trace at 0 or -7 T); the paper's Eodd/Eeven separation does remove any field-independent part from Eodd. [32] (C-001) describes the window background as the zero-field "negligible background originating from the parasitic emission of the cryostat windows" in Pt films, which supports the control in kind.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; C-001
- **Would settle it:** the bare-MgO trace at 0 and -7 T, and the film trace at 300 K with that background subtracted.

### B-03: Pump-polarization invariance

**Check.** Fig. 1e: LP, LCP and RCP waveforms overlap through the main pulse, and the inset shows an essentially flat peak amplitude from 0 to 90 degrees (a slight drift from about 4.6 to about 4.3). Late-time (after about 2.5 ps) differences are visible and belong to the window background.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-04: Polarization insensitivity "rules out" OR, PGE and photon drag

**Claim (verbatim).** "This polarization insensitivity rules out optical rectification, the photogalvanic effect [33], and the helicity-dependent photon-drag currents reported in Mn3Sn [24]." (p. 2)

**Internal evidence.** Fig. 1e establishes that the field-odd main pulse has no measurable dependence on the polarization state of the pump at normal incidence (B-03).

**Literature.** [24] (C-009, full text) reports helicity-dependent photocurrents in Mn3Sn that "have no dependence on magnetic field", and a separate polarization-independent background it connects to heating; so the helicity-dependent photon-drag and circular photogalvanic terms are excluded by Fig. 1e, and their field independence excludes them from Eodd in any case. [33] (a review) was not opened.

**Alternatives.** Optical rectification and the linear photogalvanic effect each have an isotropic, polarization-independent part in principle, which polarization scans cannot exclude. What excludes them for the field-odd signal is the field reversal, because these terms are field independent unless magnetic-field-induced terms exist.

**Standard practice.** Polarization scans plus field reversal are the usual symmetry tests; the claim as worded ("rules out optical rectification") is stronger than the test.

**Strongest reading.** Helicity- and polarization-dependent nonlinear and photon-drag contributions are not detectable; field-odd emission is not optical rectification.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e-f; C-009
- **Would settle it:** a pump-fluence series (linear for a thermoelectric current, quadratic for optical rectification).

### B-05: Field reversal inverts the waveform

**Check.** In Fig. 1f the +7 T and -7 T traces are mirror images for both film-side and substrate-side pumping apart from the late window echo. "Confirming its magnetic origin" is correct in the sense that the signal is odd in applied field; whether the field acts through magnetic order or through the Lorentz force is addressed separately (C-01).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-06: Polarity preserved on film/substrate-side pumping, excluding interfacial conversion

**Claim (verbatim).** "switching the pump between the film side and the substrate side at a fixed field preserves its polarity. This invariance excludes interfacial spin-to-charge conversion from the capping layer" (p. 2)

**Internal evidence.** Fig. 1f: the film-side main pulse is -4.4 at -0.5 ps and +3.8 at 0 ps for +7 T; the substrate-side pulse (shifted in time by the substrate propagation) is -5.2 at about -2.9 ps and +3.3 for +7 T: same polarity and similar amplitude.

**Literature.** [35] (C-003, full text) states that ISHE- and AHE-type emission reverses under sample flipping while ANE in thick films and demagnetization emission do not. The authors' own Pt study [32] (C-001) shows polarity reversal on flipping in thin films (5 nm). So a polarity-preserving flip excludes the capping-layer ISHE and AHE-type emission in this film.

**Alternatives.** The flip test does not exclude demagnetization dipole radiation or an ordinary photo-Nernst current in a film thick enough to be in the bulk-gradient regime (both are preserved under the flip); that is dealt with in C-02, C-05.

**Standard practice.** The test follows the established practice of [35]; its details are not given here (rotation axis, whether the field direction relative to the crystal was kept, same spot and fluence; Q-1), but at 7 T the octupole is aligned with the field either way.

**Strongest reading.** Interfacial spin-to-charge conversion at the capping layer is excluded; the emission arises in the bulk of the film or at its substrate interface in a manner insensitive to flipping.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1f; C-003; C-001

### B-07: 30 nm exceeds the penetration depth, giving a bulk gradient

**Claim (verbatim).** "Since the 30-nm thickness of Mn3Ga exceeds the typical optical penetration depth of hexagonal Mn3X metals at 800 nm [37], laser absorption produces a bulk longitudinal temperature gradient ∂zT (t) ẑ fixed by the pump propagation direction regardless of sample orientation [35]." (p. 2)

**Internal evidence.** The thickness is stated; the film's own optical absorption or penetration depth is not measured, and no gradient calculation (for example a two-temperature model with the 0.5-mm MgO substrate and the cap) is given. The polarity-preserving flip in Fig. 1f is empirical evidence that the bulk gradient dominates in this film.

**Literature.** [37] (C-004) gives 22 nm for polycrystalline Mn3Sn (not Mn3Ga): 30 nm is 1.4 times that. [35] (C-003) finds thick-film behaviour (polarity preserved on flipping) for 45-90 nm of Fe (2.6 to 5 times its 17.3-nm penetration depth) and thin-film behaviour (reversal) at 19 nm and below (about 1.1 times); 30 nm of Mn3Ga is in the untested crossover, where "bulk" and "interface" gradients compete.

**Alternatives.** An interface (substrate-side) gradient of the thin-film type would reverse on flipping; it evidently does not dominate here, so the claim's conclusion is probably right although the argument from thickness does not establish it.

**Standard practice.** A thickness series, or a gradient estimate, accompanies this kind of assignment (P-22, P-23).

**Strongest reading.** The 30-nm film behaves, in the one test applied, as a thick (bulk-gradient) film; the thickness argument itself is marginal.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f; C-003; C-004
- **Would settle it:** a thickness series of the same film (for example 15, 30, 60 nm) with flip and pump-reversal tests, or a two-temperature gradient calculation.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate. (B-01, B-03, B-05, B-06 Supported; B-02, B-04, B-07 Partially Supported)
- Claims that other groups depend on: B-03, B-05, B-06, B-07
- Registry changes made in this phase: none
