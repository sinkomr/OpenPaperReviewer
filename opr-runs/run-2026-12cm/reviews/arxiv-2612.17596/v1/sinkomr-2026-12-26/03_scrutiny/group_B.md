# Phase 3: Group B, Lateral displacement

### B-01: Gap emergence and closure

**Claim (verbatim).** "Real-space and angle-resolved optical micro-spectroscopy reveal the emergence and closure of Su-Schrieffer-Heeger like band gaps under lateral lattice displacement" (Abstract)

**Internal evidence.** Measured gap at |ky/k0| ≈ 0.18 is clear at Δ=0 (about 1.928-1.945 eV) and largely fills by Δ=Λ/2: emergence and narrowing are seen. Closure is not established: the paper's own simulation at Δ=Λ/2 (Fig. 2J) keeps a break of about 9 meV (about 23 meV at Δ=0, Fig. 2G; read ±3 meV), and Fig. 2F keeps a weak dip and kink near 1.960 eV at the same momentum.

**Literature.** For a dimerised chain the gap closes only when the two couplings are equal [C-005]. Here the two Fourier amplitudes come from depths of 85 and 170 nm.

**Alternatives.** A residual gap smaller than the linewidth would look closed in reflectivity. This is the likely reading of Fig. 2F.

**Standard practice.** Gap width against Δ with linewidths and uncertainties, over a full period (P-14, P-2).

**Strongest reading.** Lateral displacement strongly and reversibly-in-geometry reduces the first gap, from about 20 meV to below about 10 meV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.3, p.5, Fig. 2F, 2J; C-005
- **Would settle it:** Fitted gap width at Δ=0, Λ/6, Λ/3, Λ/2 with linewidths, compared with |d_b + d_t exp(-2πiΔ/Λ)| using measured depths.
- **Summary:** Gap narrows strongly; full closure is not shown and is not expected for unequal depths.

### B-02: Primary gap closes, gapless state

**Claim (verbatim).** "Simultaneously, the original gap narrows and eventually closes (see Fig 2 D-F), marking a transition to an effectively metallic (gapless) photonic state" (p.5, Fig. 2D–F)

**Internal evidence.** Weak-modulation estimate: the local cavity length is L0 + h_b(y) + h_t(y-Δ). Its first harmonic has magnitude proportional to sqrt(d_b² + d_t² + 2 d_b d_t cos(2πΔ/Λ)), assuming equal profile shapes. With d_b = 170 nm and d_t = 85 nm this is 255 at Δ=0, 147 at Λ/3 and 85 at Λ/2 (in nm): the gap falls to 1/3, not zero. The paper's simulation agrees: Fig. 2J still shows a break at |ky/k0| ≈ 0.17, J/G width ratio ≈ 9/23 = 0.4 ± 0.1. Fig. 2F is consistent with a small residual.

**Literature.** [C-005]: a gapped dimerised chain becomes gapless only at equal couplings.

**Alternatives.** The fabricated depths could differ from nominal so that the two amplitudes are equal (Table S1 and AFM, not available). Fig. 2J, built from the stated geometry, still shows the break.

**Standard practice.** Extract gap width with an uncertainty before calling a state gapless (P-14, P-2).

**Strongest reading.** The gap narrows to a few meV, at or below what Fig. 2F can resolve.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.3, p.5, Fig. 2G, 2J; C-005
- **Would settle it:** AFM first-harmonic amplitudes of both mirrors, and a fitted gap at Δ=Λ/2. Equal amplitudes and no resolvable gap in simulation would overturn this.
- **Summary:** Paper's own simulation and depths keep the gap open at half-period shift.

### B-03: Odd components cancel

**Claim (verbatim).** "At a half-period displacement (Δ=Λ/2), the odd Fourier components of the cavity cancel and the effective period halves to Λ/2" (p.5)

**Internal evidence.** Odd harmonics of the summed profile at Δ=Λ/2 are h_b,n - h_t,n (odd n). They cancel only for equal amplitudes. The paper states depths of ~85 nm and ~170 nm, leaving (170-85)/(170+85) = 33% of the aligned first harmonic. The period therefore remains Λ. Fig. 2J still shows the break at the original zone boundary.

**Literature.** Elementary Fourier analysis; no source needed.

**Alternatives.** Equal effective amplitudes could arise if the two mirrors weighted the field very differently (ratio 2:1 in the opposite sense). Nothing shows this; both profiles enter the cavity length directly.

**Standard practice.** State measured amplitudes and show the residual (P-14).

**Strongest reading.** The odd harmonics are reduced to about one third; the period is approximately, not exactly, halved.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.3, p.5, Fig. 2J
- **Would settle it:** Measured harmonic amplitudes from AFM (Fig. S4, Table S1).
- **Summary:** Cancellation needs equal depths; the stated depths differ by a factor of two.

### B-04: Second gap at 0.4

**Claim (verbatim).** "at which point the second bandgap at ky/k0 = ± 0.4 is maximally opened (dashed lines in Fig 2F)." (p.5, Fig. 2F)

**Internal evidence.** Dashed lines are drawn at ky/k0 = ±0.40. A halved period Λ/2 = 1 µm has its first zone boundary at ky/k0 = λ/Λ = 0.641/2 = 0.32 (λ at 1.935 eV). The figure's first gap sits at 0.18 against 0.16 expected, so even scaled by that ratio (1.125) the prediction is 0.36, not 0.40. A break in the outer branch near 0.38-0.42 is visible in Fig. 2F, but Fig. 2J does not show a corresponding clear gap. No Δ series of its width is given, so 'maximally opened' is not shown.

**Literature.** No outside source needed.

**Alternatives.** An avoided crossing between different longitudinal-mode families (the mechanism the paper invokes for Fig. 1D) can occur at any momentum and would look the same. A calibration error of the momentum axis could also move it.

**Standard practice.** Band assignment with folded-band overlay, momentum calibration and gap width against Δ (P-9, P-10).

**Strongest reading.** A spectral break exists near |ky/k0| = 0.4 at Δ=Λ/2.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.5, Fig. 2F, 2J
- **Would settle it:** Overlay folded dispersions of each longitudinal mode on Fig. 2C-F and track the 0.4 break against Δ.
- **Summary:** Position does not match the Bragg condition of the halved lattice and is not reproduced clearly in simulation.

### B-05: Dirac-cone-like feature

**Check.** Two branches cross at ky=0 near 1.91 eV in Fig. 2F and in Fig. 2I,J, as folded dispersions do. 'Dirac-cone-like' is descriptive.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2F
- **Summary:** A linear crossing is visible and reproduced.

### B-06: Gap inversion

**Claim (verbatim).** "thus produces a controllable gap inversion driven purely by geometric displacement." (p.6)

**Internal evidence.** With the effective first-harmonic coupling c(Δ) = d_b + d_t exp(-2πiΔ/Λ) and d_b = 170 > d_t = 85, c circles a point 170 from the origin with radius 85: it never passes through or encircles zero, and its phase stays within ±30°. The two band-edge states therefore do not exchange. No parity or edge-state measurement is shown.

**Literature.** The SSH winding number changes only if the coupling path crosses the origin, which closes the gap [C-005].

**Alternatives.** Measured depths could be nearly equal, or a model beyond first harmonic could differ; neither is shown.

**Standard practice.** Inversion is shown by band-edge mode parity, or by a boundary state between two registries (P-14).

**Strongest reading.** Displacement modulates the gap width periodically (SSH-like in appearance only).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02, B-03
- **Basis:** paper: p.3, p.5-6; C-005
- **Would settle it:** Real-space band-edge mode profiles at Δ=0 and Δ=Λ/2 and beyond, or a domain-wall state.
- **Summary:** For the stated depths the displacement cannot invert the gap.

### B-07: Periodic evolution over one period

**Claim (verbatim).** "revealing a periodic evolution of the band structure characterized by repeated closing of the primary bandgaps and reopening of secondary gaps." (p.6, Fig. S3)

**Internal evidence.** The full-period data are in Fig. S3, which was not supplied.

**Standard practice.** A full-period sweep (P-14).

**Strongest reading.** Fig. 2 covers half a period at four points.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.6
- **Would settle it:** Fig. S3.
- **Summary:** Evidence is in unavailable supplement.

### B-08: RCWA reproduces displacement series

**Check.** The simulations show the same sequence: a central band whose gap narrows with Δ and crossing branches. Energies differ by about 25 meV at Δ=0 (central band near 1.94 simulated, 1.915 measured). 'Fairly well' matches this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2G-J
- **Summary:** Qualitative evolution is reproduced.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 3 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
