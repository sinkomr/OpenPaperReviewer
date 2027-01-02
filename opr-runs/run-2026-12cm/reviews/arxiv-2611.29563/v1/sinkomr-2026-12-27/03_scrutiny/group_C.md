# Group C: Imaging mechanism

### C-01: Heavy-column widths reproduced by multislice

**Check.** Fig. 3a shows experimental and simulated modal widths agreeing for Dy, Sc/O and Ti (about 70, 74, 92 pm); simulated spreads are about ±30 pm and imaging parameters were fitted, so this is a consistency check rather than an independent test.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Modal widths agree after parameter fitting.

### C-02: λ/d << 1 makes particle nature matter

**Claim (verbatim).** "a Cs-TEM operated at 300 kV, the λ/d << 1 relation (λ = 1.97 pm, d ≈ 20 ~ 400 pm) unveils that the particle nature of electrons cannot be ignored" (p. 9)

**Internal evidence.** S5a places techniques on a λ/d line. The paper's own SAED patterns, diffractograms and Young's fringes are interference phenomena recorded at this λ/d. Small λ/d means small scattering angles (λ/d = 0.02 for d = 100 pm gives 20 mrad), which is why lattice diffraction is measured at milliradians; it does not switch off wave behaviour.

**Literature.** The paper's simulations (multislice) solve a wave equation.

**Reply for the paper.** It accepts wave behaviour for heavy atoms and claims particle character for light atoms (pp. 9-10, 16), so heavy-lattice diffraction does not by itself refute the sentence. But λ/d is the same for both, so the criterion cannot select light atoms, and the paper derives no other.

**Alternatives.** The narrow simulated maxima come from wave channelling along columns.

**Standard practice.** P-5, P-9: a claim of a new imaging mechanism needs a prediction that wave optics fails to make with all terms included.

**Strongest reading.** Detection events are localized, as for any electron; image formation is described by wave optics.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 1c, 2c, S4b; p. 9
- **Would settle it:** An image feature that a full quantum multislice plus lens calculation cannot produce but a particle model predicts in advance.
- **Summary:** A small λ/d does not imply particle behaviour: the paper's own diffraction shows interference at this ratio, and the criterion cannot distinguish light from heavy atoms.

### C-03: Particle propagation bypasses the CTF

**Claim (verbatim).** "Since the propagation of electron particles is not subject to the modulation of contrast transfer function (CTF) of the objective lens, this provides a viable route to achieve SRI of oxygen" (p. 9)

**Internal evidence.** The "propagation" maps are a Dr. Probe STEM-mode calculation with a 0.28 mrad, 4.3 nm probe (p. 20): the wave intensity inside the specimen. No objective lens, aperture, envelope or detector is in it, so it cannot show that the lens does not act. In the experiment every electron that forms the image passes through the objective lens (Fig. 3h draws it there), and the recorded image is the exit wave after the CTF, envelopes and camera MTF. The lens cannot tell which atom deflected an electron. The paper itself adds the MTF to its wave simulations.

**Literature.** No cited work supports lens bypass.

**Alternatives.** The narrow width is the width of the channelled wave inside the crystal, compared with the width of a lens image; these are different quantities.

**Standard practice.** P-9: propagate the exit wave of a structure containing H through the same imaging chain. No such calculation is shown to give narrow H: the paper's simulated H widths are 84-112 pm (Figs. 3a, S3f, S9d), though S3 was run at Cs = df = 0 and S9 does not state its forward model.

**Strongest reading.** Inside the specimen, the simulated intensity along a light column is narrow.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 20; Fig. 3h
- **Would settle it:** A full multislice and lens calculation yielding 37 pm H columns in the image plane.
- **Summary:** The narrow widths come from an in-specimen intensity with no lens in the calculation, while the recorded image passes through the lens.

### C-04: Depth dependence follows Eq. (1)

**Check.** S6c shows that A sin²(πz/Λ) + B sin(2πz/Λ) + C fits the simulated peak intensity (A = 0.024, B = 0.003, C = 0.035, Λ = 36 nm), and S6d a nearly constant 35.6 pm width. B/A from the printed values is 12.5%, the text says ~13.5%. Comparing this in-specimen width with an image width is addressed under C-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The expression fits the simulated curve.

### C-05: Ballistic propagation governs amplitude contrast

**Claim (verbatim).** "one can conclude that associated with direct transmission (C), the ballistic electron propagation described by the quadratic term governs the amplitude contrast of atom column23" (p. 9)

**Internal evidence.** Eq. (1) is a periodic function of depth with period Λ = 36 nm. Derivation: for a column with one bound state φ, ψ(r,z) = 1 + cφ(r)[exp(-2πiz/Λ) - 1], so for real c, |ψ|² = 1 - 4cφ(1 - cφ) sin²(πz/Λ), and a phase offset in c adds a sin(2πz/Λ) term. This is the form of Eq. (1): interference between the direct wave and a channelling state. A particle moving ballistically has no such depth period.

**Reply for the paper.** It assigns sin² to ballistic propagation and only the sin term to interference (p. 9). Both terms come from the same interference in the derivation above, and the profile in Fig. S6b dips below background beside the column, as a diffracting wave does.

**Literature.** Ref. 28 [C-003] is about tuning a Zernike phase plate and links it to the channelling approximation, a wave theory; its abstract says nothing about ballistic particles.

**Alternatives.** Wave channelling explains the whole fit.

**Standard practice.** P-5.

**Strongest reading.** The simulated column intensity oscillates with depth as wave channelling predicts.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eq. (1), Fig. S6c; C-003
- **Would settle it:** A particle model that predicts Λ from first principles.
- **Summary:** The fitted oscillation with depth is the signature of wave interference, not of ballistic particles.

### C-06: Wave-particle ratio

**Claim (verbatim).** "the wave-particle ratio is estimated as RWP ≈ 1/2 and 0 for oxygen and hydrogen, respectively" (p. 9)

**Internal evidence.** RWP is not defined; no equation or calculation is given.

**Alternatives.** The text implies a comparison of measured, multislice and propagation widths, perhaps an interpolation; for O (56, about 85 and 30-47 pm) that would give a wide range, and no rule is stated.

**Standard practice.** P-5.

**Strongest reading.** None testable.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 9
- **Would settle it:** A definition of RWP and the calculation giving 1/2 and 0; this is what would make it testable.
- **Summary:** An undefined quantity with no derivation.

### C-07: O-O resolution of about 45 pm

**Claim (verbatim).** "the achievable O-O resolution in xy plane is ~45 pm, in good agreement with our experimental result on DyScO3" (p. 10)

**Internal evidence.** Fig. 3d shows lobes in the in-specimen intensity; no profile, criterion or lens transfer. The experimental values in Fig. 1f reach 26 pm.

**Alternatives.** As for C-03, this is not an image-plane resolution.

**Standard practice.** P-9.

**Strongest reading.** Two channelled maxima are distinct inside the specimen down to about 45 pm.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3d; p. 20
- **Would settle it:** Image-plane simulation of the pair with noise.
- **Summary:** A wave intensity map without a lens does not give an image resolution.

## Group C summary

- Verdicts: 2 Supported, 0 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-05
- Registry changes made in this phase: none
