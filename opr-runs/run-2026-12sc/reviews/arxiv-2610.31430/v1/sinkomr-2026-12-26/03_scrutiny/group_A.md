# Phase 3: Group A, Detection principle and coupling


### A-01: Induced field proportional to B0 and h

**Claim (verbatim).** "In the long-wavelength limit, a gravitational wave in a static magnetic field induces an oscillating magnetic-field perturbation proportional to the static magnetic field applied to the resonator and to the gravitational-wave strain." (Abstract)

**Internal evidence.** Sec. II argues from gauge invariance of the flux and states the result (Eqs. 10, 15). No field equation is solved and no boundary condition on the magnet or pickup is set, so the size of the proportionality is not derived.

**Literature.** [C-001] finds O(h B0) flux from the mechanical deformation of the magnet and pickup, well above the mechanical resonances or with a free loop. [C-002] treats the direct electromagnetic coupling for rigid apparatus and finds it enters at second or third order in ωL.

**Alternatives.** Direct electromagnetic response: (ωL/c)^2 with L = 0.2 m is 1.8e-11 at 1 kHz, 4.4e-10 at 5 kHz and 7.0e-9 at 20 kHz. Mechanical response: depends on where the body resonances lie. The paper distinguishes neither.

**Standard practice.** P-18 and P-19 are not met: the coupling must be derived for stated mechanical conditions.

**Strongest reading.** The claim asserts linearity in B0 and h only, which holds in every limit; the coefficient, from strongly suppressed to order one, is judged in A-02.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II; C-001; C-002
- **Summary:** Proportionality to B0 and h holds; the size of the coefficient is a separate claim (A-02).

### A-02: Flux signal N A B0 F h

**Claim (verbatim).** "The gravitational-wave-induced flux at the first order in h+,× can therefore be written directly in terms of the scalar detector response" (Sec. II, Eqs. (10), (15))

**Internal evidence.** Eq. (10) writes δΦ = N Ap B0 (F+h+ + F×h×), the flux of a field perturbation of fractional size h through a fixed loop, and Table II uses NBA = 1.10e2 Wb as the signal coefficient with coefficient one. Gauge invariance (Eqs. 8-9) shows the flux is a scalar once the motion of the loop surface is known; it does not say what that motion, or the source currents, do.

**Literature.** [C-001], the paper's ref. [36], states that for frequencies well above the mechanical resonance flux conservation in the superconducting magnet coils gives no signal through a coaxial loop inside the magnet. That is the geometry here: a solenoidal pickup inside a persistent-mode solenoid. [C-002], ref. [23], finds that with cylindrically symmetric field and pickup (rigid apparatus) the leading (ωL)^2 term cancels. [C-003], ref. [29], reports the same cancellation for a circular pickup on a toroidal magnet.

**Alternatives.** Free magnet and free coaxial pickup inside it: in a long solenoid the persistent flux B·Am is fixed and pickup flux is that times Ap/Am; a common strain scales Ap and Am alike, so δΦ = 0 (reviewer's derivation, agreeing with C-001). Rigid magnet and pickup: only the direct term, of order (ωL/c)^3 ≈ 1e-14 at 5 kHz, L = 0.2 m. Mixed limits give order one but half the paper's coefficient: rigid magnet with free pickup, δΦ = -(h_zz/2) B0 Ap N; free magnet with rigid pickup, δΦ = +(h_zz/2) B0 Ap N (reviewer's derivation). Each needs magnet and pickup resonances on opposite sides of the whole band. v/(2L) ≈ 12 kHz (5 km/s, 0.2 m) puts modes inside 1-20 kHz (order of magnitude), where [C-001] expects order-one or resonantly enhanced gain for suitable placements.

**Standard practice.** P-18, P-19 and P-10 are not met.

**Strongest reading.** The authors could answer that magnet and pickup are distinct bodies with resonances outside the band (p. 3) and that the coupling is stated as assumed. A flux of order h B0 A is then possible, but only for mechanics or placements the paper does not specify; the coefficient-one expression is not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec. II, Eqs. (10), (15), Table II; C-001; C-002; C-003
- **Would settle it:** A mechanical and electromagnetic calculation of the flux through the actual pickup and persistent magnet, 1-20 kHz, including magnet and coil modes.
- **Summary:** Coefficient is not derived; cited works give zero or cancelled signal in two limits, and idealized mixed limits give half.

### A-03: Pickup converts perturbation to readable flux

**Claim (verbatim).** "We show that a superconducting pickup circuit can convert this perturbation into a flux signal read out by a superconducting quantum interference device (SQUID)-based or quantum-limited amplifier chain." (Abstract)

**Internal evidence.** Secs. II-III model the pickup as an LC circuit driven by -iωΦh. The circuit part is complete; the drive is taken from Eq. (10).

**Literature.** [C-001] supports reading a GW-driven magnet deformation through a pickup loop, with the loop placed near or outside the magnet end caps or shaped to break symmetry. [C-002] likewise requires broken azimuthal symmetry for the direct term.

**Alternatives.** A coaxial loop inside the magnet (the paper's case) gives no signal above the mechanical resonances [C-001].

**Standard practice.** P-11: no measurement or second calculation of the transduction.

**Strongest reading.** A superconducting pickup can read a GW-induced flux perturbation when its placement, shape and mechanics allow one.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs. II-III; C-001; C-002
- **Would settle it:** A pickup geometry with a computed non-zero transfer function.
- **Summary:** Holds for suitable pickup geometries, not shown for the one proposed.

### A-04: Magnet and pickup assumption

**Claim (verbatim).** "the magnet and pickup loop are assumed to be mechanically distinct bodies, with their relevant mechanical resonances lying outside the detection bandwidth." (Sec. II, p. 3)

**Internal evidence.** Asserted in one sentence on p. 3. It does not say whether the resonances lie above or below the 1-20 kHz band, and the two limits give different physics.

**Literature.** [C-001] puts a metre-scale magnet's lowest relevant mode near 1.4 kHz and treats the magnet as rigid below and free above its resonances.

**Alternatives.** For a roughly 0.2 m body with sound speed 5 km/s, v/(2L) ≈ 12 kHz; a 0.1 m ring has a mode near v/(πd) ≈ 16 kHz. A real magnet and coil have many modes. These estimates are uncertain by a factor of a few and are enough to place modes inside the band.

**Standard practice.** P-18 and P-7 are not met.

**Strongest reading.** An idealized premise that may hold in parts of the band for particular designs.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II, p. 3; C-001
- **Would settle it:** A modal analysis or measured transfer functions of magnet and pickup.
- **Summary:** The premise is asserted, ambiguous, and doubtful for bodies of this size.

### A-05: Pickup Q makes the flux drive dominant

**Claim (verbatim).** "The high quality factor of the pickup circuit enhances the response to the oscillating magnetic field, making it the dominant contribution to the detector response to a gravitational wave [23, 36]." (Sec. II, p. 3)

**Internal evidence.** No estimate is given; the sentence rests on refs. [23] and [36]. A readout Q multiplies signal flux and cannot by itself rank one excitation mechanism above another.

**Literature.** [C-001] (ref. [36]) finds the mechanical coupling to the magnet dominates and gives no signal for an interior coaxial loop above resonance. It also expects the mechanical signal, itself read as pickup flux, to dominate below the electromagnetic resonance and says an LC readout improves sensitivity. [C-002] (ref. [23]) finds the leading direct term cancels for cylindrical symmetry. Neither says pickup Q makes the flux drive dominant.

**Alternatives.** Mechanical deformation of magnet and pickup, which the sentence does not separate from the direct electromagnetic response.

**Standard practice.** P-18, P-19.

**Strongest reading.** The LC resonance enhances whatever flux perturbation exists.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II, p. 3; C-001; C-002
- **Would settle it:** A quantitative comparison of the direct, magnet-deformation and pickup-motion contributions.
- **Summary:** Neither cited work says pickup Q makes this drive dominant; both restrict the signal for this geometry.

### A-06: External flux is the leading channel

**Claim (verbatim).** "In the present high-field pickup configuration, however, the leading signal channel is the external flux through the detector coil." (Sec. III, p. 4)

**Internal evidence.** Asserted on p. 4; parametric and mechanical channels are deferred as 'higher-order corrections' without an estimate.

**Literature.** [C-001] identifies the mechanical channel as dominant below the electromagnetic resonance for solenoidal magnets. [22] and [42] were not opened.

**Alternatives.** In context (p. 4) the comparison is with parametric modulation of R, L and C; magnet deformation itself acts as external flux. With no large bias current, parametric terms are likely small (speculation). The paper calls the flux drive the "assumed signal channel" (p. 3).

**Standard practice.** P-7 not met.

**Strongest reading.** For this circuit, parametric modulation of L and C is plausibly small; the ranking against mechanical channels is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 4; C-001
- **Would settle it:** Order-of-magnitude estimates of each channel.
- **Summary:** No estimate is given, but the paper states the channel is assumed.

### A-07: Angular response

**Check.** Given an axisymmetric detector and a response linear in the local strain, the only invariant is h_zz = sin^2θ (h+ cos2ψ − h× sin2ψ), which matches Eqs. (13)-(14). This fixes the angular pattern, not the amplitude (P-15).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from axial symmetry at leading long-wavelength order.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
