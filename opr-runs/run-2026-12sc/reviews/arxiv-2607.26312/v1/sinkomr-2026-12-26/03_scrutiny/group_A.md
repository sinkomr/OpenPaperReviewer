# Phase 3: group A, Operating principle

### A-01: Velocity matching and coherent drive

**Claim (verbatim).** "The superconducting nanowire slows the effective electromagnetic phase velocity along the acoustic wave propagation axis to match that of the surface acoustic wave, such that the co-propagating electrical signal continuously and coherently drives the acoustic wave along the length of the wire." (Abstract; Sec. II.A)

**Internal evidence.** No velocity, dispersion curve, pitch or acoustic wavelength is given for the fabricated device. For a meander with pitch p and leg length A on a wire of EM velocity v_w, the axial velocity is v_x = v_w p/A. With v_w = c/sqrt(550) = 1.28e7 m/s, A = 640 um and p = 0.52 um (read from Fig. 4b, +/-30 %), v_x = 1.0e4 m/s, about 1.8 to 2.6 times the 4000-5900 m/s of Sec. V. With the ~310 um transducer size read from Fig. 4a (claim C-02) the mismatch is larger. The same numbers put the half-wave EM resonance at c/(2 x 640 um x sqrt(550)) = 10 GHz and the acoustic resonance v/(2p) at 3.9 to 5.7 GHz. Sec. V expects the fundamental mode near 9 GHz, which would need a pitch of 0.22 to 0.33 um.

**Literature.** Slow EM propagation in such nanowires is established [C-001], [C-002] (about 2-4 % of c). That is still 6,000 to 12,000 km/s, more than a thousand times a SAW velocity, so matching rests entirely on the meander geometry.

**Alternatives.** Coupling can also occur at discrete frequencies through spatial harmonics of the meander, or through a standing voltage pattern on the legs. Neither is the continuous velocity match claimed, and the paper analyses neither.

**Standard practice.** A dispersion calculation or measurement of the meander mode against the SAW branch (P-11).

**Strongest reading.** A meander on a piezoelectric can plausibly couple to SAWs at frequencies set by its pitch; a velocity match along the propagation axis is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Abstract; paper: Sec. II.A; paper: Fig. 4; C-001
- **Would settle it:** State p and lambda_A and compute the meander-mode axial velocity (or full dispersion) against the SAW velocity at the operating frequency.
- **Summary:** No matched velocity is calculated or measured, and the reported dimensions do not give the synchronous condition.

### A-02: Periodic field like an IDT

**Check.** At a leg length of half an EM wavelength adjacent legs are in antiphase (Fig. 1a, Fig. 2b). The paper adds that this occurs only at specific resonance frequencies.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Summary:** A half wave per leg gives alternating polarity; the paper states it holds only at particular resonances.

### A-03: Kinetic inductance slows the wave

**Check.** The source reports nanowires acting as slow-wave lines about 25 times slower than free space [C-001], consistent with the paper's epsilon_eff of about 550 (23 times).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Consistent with the cited self-resonance study.

### A-04: Unidirectional transducer

**Claim (verbatim).** "the nanowire contributes coherently to transduction over its full length, realizing a distributed unidirectional IDT analog." (Sec. II.A)

**Internal evidence.** No simulation or measurement compares forward and backward launch. The simulation uses a periodic unit cell, which cannot show directivity.

**Literature.** None cited for unidirectionality.

**Alternatives.** A symmetric meander launches in both directions, as a simple IDT does.

**Standard practice.** Forward and backward transmission from one transducer, or a finite-structure simulation.

**Strongest reading.** Alternating polarity is produced at resonance; directivity is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.A; paper: Sec. III
- **Would settle it:** Measure transmission to receivers on both sides of one transducer.
- **Summary:** No directivity analysis or measurement is given.

### A-05: Phonon-loss mitigation

**Claim (verbatim).** "mitigates the phonon-phonon propagation losses that dominate at higher frequencies [19]." (Sec. II.A)

**Internal evidence.** No loss is measured or modelled.

**Literature.** The abstract of [19] discusses the f.Q limit of bulk micromechanical resonators from phonon interactions [C-004]; it does not say that driving a higher EM harmonic reduces propagation loss.

**Alternatives.** None needed: in a linear device an acoustic wave of given frequency and mode propagates with the same loss however it was launched.

**Standard practice.** A propagation-loss measurement against delay length.

**Strongest reading.** Phonon interactions limit high-frequency acoustic performance; no mitigation is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; paper: Sec. II.A
- **Would settle it:** Propagation loss versus frequency from two or more delay lengths.
- **Summary:** Phonon loss depends on the acoustic mode and frequency, not on how it is excited.

## Group A summary

- Verdicts: 2 Supported, 0 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
