# Phase 3: Group A, Framework, model and drive

### A-01: Cherenkov wave-vector selection

**Check.** Yan et al. (abstract read) report spin waves formed when the source velocity exceeds the spin-wave propagation speed [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Matches the Yan 2013 abstract.

### A-02: Prior picosecond-strain demonstration

**Check.** The abstract of Filatov et al. reports exchange spin waves emitted by an optically induced picosecond strain pulse in a dielectric ferrimagnet [C-002]; full text not reached.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** Filatov 2026 abstract states exactly this.

### A-03: Novelty of the localisation question

**Claim (verbatim).** "the influence of their spatiotemporal confinement on spin-wave dynamics remains largely unexplored" (Abstract)

**Internal evidence.** The claim is asserted. Gerevenkov et al. (ref. [61], listed but not cited in the text) treats picosecond strain-pulse regimes in a ferromagnetic waveguide; it was not read.

**Literature.** No systematic search for prior work on confined moving strain sources was run.

**Alternatives.** Not applicable.

**Standard practice.** A novelty statement normally cites the closest prior work in the text. (checklist P-8)

**Strongest reading.** This paper studies one localised multiharmonic SAW source.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. I
- **Would settle it:** A literature search on moving-source and pulse-shaped magnetoelastic spin-wave excitation.
- **Summary:** Novelty was not searched exhaustively.

### A-04: Two phase-matching solutions

**Check.** A Kalinikos-Slavin estimate with the Sec. II parameters at 10 mT gives a minimum phase velocity near 0.98 km/s and two crossings with 3.4 km/s (about 6.9 and 830 rad/µm), so the qualitative statement holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1
- **Summary:** Recomputed dispersion also gives two crossings.

### A-05: Plotted dispersion of Fig. 1

**Claim (verbatim).** "Calculated dipole-exchange spin-wave dispersion f (k) for a 10-nm-thick CoFeB film in the backward-volume spin-wave geometry at µ0 H0 = 10 mT" (Fig. 1 caption)

**Internal evidence.** Read from the vector paths, the main curve is about 1.6 GHz at k = 3 rad/µm and 1.53-1.57 GHz up to 30 rad/µm; the inset of the same figure shows 3.5-4.0 GHz. The main panel marks crossing I at 3 rad/µm, the inset at about 6-7 rad/µm. With Ms = 1.288 MA/m, A = 15 pJ/m, d = 10 nm, 10 mT: f(k to 0) = 28.02 GHz/T x sqrt(0.010 x 1.629) T = 3.58 GHz; f(55 rad/µm) = 9.2 GHz against 2.0 GHz plotted. Minimum phase velocity: 975 m/s at about 107 rad/µm against about 230 m/s at 55 rad/µm in Fig. 1(b). Crossing II: 830 rad/µm, 450 GHz against about 1240 rad/µm, 700 GHz.

**Literature.** The formula used is the lowest-mode backward-volume dispersion [C-012, not opened]; the paper's own inset, supplement (3.60 GHz at 9.5 mT) and sinc simulations agree with it.

**Alternatives.** Different film parameters or field in the main panels would explain it; none is stated.

**Standard practice.** An illustrative dispersion should use the simulation parameters (P-29). (checklist P-9, P-13, P-29)

**Strongest reading.** Two crossings exist, one dipolar near 7 rad/µm and one exchange-dominated near 0.8 rad/nm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(a), (b) and inset; Sec. II A
- **Would settle it:** Replot Fig. 1 main panels from the same code as the inset.
- **Summary:** Main panels disagree with the inset and with the stated parameters.

### A-06: Localisation as a requirement

**Claim (verbatim).** "Localization of the source to the scale of the spin-wave wavelength is therefore a crucial requirement of spin-Cherenkov excitation, not merely a detail of the drive." (Sec. I A)

**Internal evidence.** The same section states that resonance and Cherenkov emission are 'complementary descriptions of the same matching condition'. A continuous wave at resonance satisfies omega = kv.

**Literature.** Yan 2013 used a localised field pulse [C-001].

**Alternatives.** A non-localised source on resonance excites the same (k, f).

**Standard practice.** Not applicable. (checklist P-5, P-26)

**Strongest reading.** Localisation is needed for the source spectrum to contain a phase-matched mode that was not chosen in advance.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. I A
- **Would settle it:** State the requirement in that form.
- **Summary:** The paper's own text shows a periodic source can phase-match too.

### A-07: Material parameters

**Claim (verbatim).** "We use Ms = 1.288 × 106 A m−1 , Aex = 15 pJ m−1 , and α = 0.0043, obtained from experimental measurements of CoFeB thin films [30]." (Sec. II A)

**Internal evidence.** The values are stated once and used consistently (Table S1).

**Literature.** The abstract of Conca et al. confirms they measured alpha, A and Ms of Co40Fe40B20 versus annealing, but gives no values [C-003].

**Alternatives.** Not applicable.

**Standard practice.** Name the film and annealing state the values belong to. (checklist P-19)

**Strongest reading.** The values are within the range normally quoted for CoFeB.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. II A
- **Would settle it:** The table or figure of [30] that gives the three values.
- **Summary:** Source values not readable; only the abstract of [30] was reached.

### A-08: Magnetoelastic constant

**Check.** The arXiv version of [34] states B1 = B2 = -8.8 MJ/m3 for CoFeB [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-004
- **Summary:** The preprint of [34] uses B1 = B2 = -8.8 MJ/m3.

### A-09: Choice of strain component

**Claim (verbatim).** "We chose this strain component as a Rayleigh SAW has non-vanishing ϵxz and ϵxx components and ϵxx does not couple to the dynamic magnetization in the linear regime [33]." (Sec. II A)

**Internal evidence.** For m along x, eps_xx gives no linear torque: correct from Eq. (3). The text does not say how large eps_xz is relative to eps_xx.

**Literature.** Küß et al. state that the longitudinal strain dominates for the Rayleigh mode [C-006]. Dreher et al. list eps_xz/eps_xx = 0.05 for their Ni/LiNbO3 devices [C-005].

**Alternatives.** A traction-free surface forces the shear stress sigma_xz to vanish at the top of a film much thinner than the wavelength (speculative transfer to this stack: assumes elastic continuity and kd of order 0.07).

**Standard practice.** Take strain amplitudes from an elastic calculation of the film/substrate stack (P-28). (checklist P-28)

**Strongest reading.** eps_xz is a symmetry-allowed linear drive for this geometry.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-006
- **Would settle it:** A finite-element or transfer-matrix Rayleigh solution giving eps_xz inside the 10 nm film.
- **Summary:** Symmetry statement holds; eps_xz is small in a thin film at a free surface.

### A-10: Drive amplitude per harmonic

**Claim (verbatim).** "For the ten-harmonic drive, each harmonic has the dimensionless strain amplitude Aϵxz = 10−3 , so that the multiharmonic strain pulse reaches a peak value of about 10−2 ." (Sec. II B)

**Internal evidence.** Per harmonic: mu0 h = 2|B2|A/Ms = 2 x 8.8e6 x 1e-3 / 1.288e6 T = 13.7 mT, against a 9.5 mT bias. For a harmonic below resonance the out-of-plane response is at least the static tilt h/(Ms + H0 + Hex) = 13.7/1628 = 8.4e-3. Least-squares decomposition of the plotted 9.5 mT profile gives 3.3e-4 to 6.4e-4 for n = 1 to 6: 13 to 25 times smaller. The pulse peak (137 mT) would give |m_z| near 0.08; 0.010 is plotted. A linearised estimate at the n = 10 near-resonance (h x omega_y/(2 omega0 delta-omega)) gives m_z of order 0.1, against 4.8e-3 plotted, and an in-plane amplitude of order 1, which would not be linear.

A linear thin-film response to the stated ten-harmonic drive (checked in Phase 7) exceeds the decomposed plotted m_z by 16 to 35 times (median about 22) for all ten harmonics at all three fields, so the discrepancy is essentially one overall factor. The plotted strain itself has 0.9-1.0e-3 per harmonic, as stated.

**Literature.** Eq. (4) with the stated B2 [C-004].

**Alternatives.** A different strain or B2 in the input files, a different normalisation, or m_z processed before plotting. The strain curves themselves read 1.0e-2 peak as stated. A switch-on ramp longer than the 2.2 ns shown would reduce amplitudes; none is described.

**Standard practice.** State the effective drive field and check one harmonic against linear theory (P-14). (checklist P-9, P-14, P-27)

**Strongest reading.** The strain waveform is as stated. The magnetisation behaves as a near-linear response to a drive field about 20 times weaker than Eq. (4) gives; which input differs cannot be told from the paper.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (4), Fig. 4(d)-(f), Sec. II A
- **Would settle it:** The MuMax3 input files: B2, the strain expression and any ramp; or one single-harmonic steady-state run compared with the analytic susceptibility.
- **Summary:** The plotted strain is as stated, but m_z is about 20 times too small to be the response to the field it implies.

### A-11: Energy-matching arithmetic

**Check.** sqrt(10) x 1e-3 = 3.16e-3 and 10e-3/3.16e-3 = 3.2: correct as a prescription. Whether it was applied is B-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II B
- **Summary:** N A^2/2 scaling is correct.

### A-12: Simulation approach

**Check.** Geometry, mesh, parameters and Eq. (5) are given. The x cell (3.91 nm) equals the exchange length (3.8 nm) rather than being small against it, which does not matter for wavelengths near 1 µm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II
- **Summary:** Described in Sec. II and visible in Fig. 4.

## Group A summary

- Verdicts: 6 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-05, A-11, A-12
- Registry changes made in this phase: none
