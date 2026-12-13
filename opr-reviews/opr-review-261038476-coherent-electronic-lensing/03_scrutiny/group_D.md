# Group D: The local effect at fixed kF,eff

Passages re-read: p. 5–6, Fig. 2b–f (rendered at 250 and 400 dpi), SI p. 12 and Fig. S3.

### D-01: Crossings along lines of constant effective chemical potential

**Claim (verbatim).** "maxima and minima exhibit multiple crossings along diagonal lines of constant effective chemical potential, with maxima evolving into minima and vice-versa." (p. 6)

**Internal evidence.** In Fig. 2c the stripes are inclined at an angle close to, but not equal to, that of the CNP line, and break and reconnect; in Fig. 2d, where the CNP-parallel direction becomes vertical, the stripes are tilted rather than vertical and maxima turn into minima along vertical lines (fixed kF,eff). The feature is visible in the background-subtracted data; Fig. S3 shows the raw G(VBG, Vtip) zoom and the subtracted smooth polynomial surface, which cannot by itself create oscillations of ~1 V period. The polynomial order is not given (P-9).

**Literature.** Not needed.

**Alternatives.** A smooth background polynomial cannot introduce crossings; a mis-estimated CNP slope would tilt all stripes uniformly but would not create reconnections.

**Standard practice.** Raw data shown alongside processed (P-10): yes, Fig. 2b and S3a.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c, 2d, Fig. S3

### D-02: The tip is not equivalent to a global top gate

**Claim (verbatim).** "By inspecting Fig. 2c it becomes clear that the tip action cannot be simply reduced to that of a global effective top-gate." (p. 6)

**Internal evidence.** For a uniform gate, the FP phase depends only on the cavity density, so the fringes would run parallel to the effective-CNP line (vertical in Fig. 2d). They do not (D-01). This follows directly.

**Literature.** Young & Kim [C-005], with a uniform local top gate over the cavity, find "the oscillations are primarily a function of n2" (the cavity density), with a weak dependence on the outer density, the pattern the paper says a global gate would produce.

**Alternatives.** A global gate that also shifts the outer (n-doped) regions slightly would tilt the fringes weakly, as in [C-005]; the tilt and reconnections in Fig. 2d are stronger than a small outer-region effect would give, though the paper does not estimate it.

**Standard practice.** Adequate for a statement this narrow.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c, 2d; C-005

### D-03: Lc = 460 ± 25 nm, independent of Vtip

**Claim (verbatim).** "We extract the cavity length for all values of Vtip by means of Fourier transform… and obtain Lc = 460 ± 25 nm. This value shows little to no variation as Vtip is changed over a wide range of 20 V" (p. 6)

**Internal evidence.** Fig. 2f shows three spectra (Vtip = 10, 0, −10 V) peaking at the same Lc ≈ 0.5 µm. The full set of Lc(Vtip) values is not plotted, and the meaning of ±25 nm (spread over Vtip, or peak-position error) is not stated (P-37). The kF,eff window is ≈ 78–133 µm⁻¹ (Fig. 2d axis), Δk ≈ 55 µm⁻¹, so the Fourier resolution in Lc is about π/Δk ≈ 57 nm; the peaks in Fig. 2f are ~200 nm wide. Peak centres can be located better than the resolution, so ±25 nm is plausible as a centre precision, but differences below ~25–50 nm cannot be resolved.

**Literature.** Not needed.

**Alternatives.** None for the value itself.

**Standard practice.** Lc vs Vtip with error bars and the method of uncertainty (P-3, P-37).

**Strongest reading.** Within the ~25–60 nm resolution of a Fourier analysis over this kF,eff window, Lc does not change between Vtip = −10, 0 and +10 V.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, 2f, p. 6
- **Would settle it:** a plot of the fitted Lc (with its uncertainty) for every Vtip

### D-04: A change of Lc is ruled out

**Claim (verbatim).** "This observation rules out the renormalization of Lc as an explanation for the tip-induced modulation of the conductance at fixed kF,eff ." (p. 6)

**Internal evidence.** The FP condition in the paper's own model is sin²(kF,eff Lc + …) (Eq. 2): turning a maximum into a minimum at fixed kF,eff requires a phase change of π/2, i.e. a change δLc = π/(2kF,eff). At kF,eff ≈ 115–133 µm⁻¹ (Fig. 2g) this is δLc ≈ 12–14 nm. The measured constancy is Lc = 460 ± 25 nm with a Fourier resolution of ~57 nm (D-03). A tip-induced change of Lc large enough to produce the observed crossings is therefore smaller than what the measurement can detect. The Fourier analysis shows that Lc does not change by tens of nanometres, which is not what the exclusion needs.

**Literature.** Not needed; the arithmetic uses the paper's own formula and values.

**Alternatives.** Displacement of the p-n interfaces by the tip's field near the contacts, even by ~10 nm, would shift the FP phase by the observed amount; the paper's model does not include it.

**Standard practice.** An exclusion needs a test whose sensitivity exceeds the size of the effect (P-8, P-37).

A rough estimate from the paper's own simulation parameters points the same way. Table S1 gives a peak tip energy µ0,tip = β√10 V ≈ 68 meV at Vtip = 10 V and R = 436 nm, so at the interfaces (≈220 nm from the centre) the local tip energy is ≈ 0.8 × 68 ≈ 54 meV, while its average over the 3 µm × 0.6 µm junction, which sets kF,eff, is only ≈ 28 meV (πR/W ≈ 0.46 times the peak, times ≈ 0.9 for the y average). The contact profile of Table S1 changes µ by ≈ 164 meV over m = 80 nm, ≈ 2 meV/nm. At fixed kF,eff, the ≈ 25 meV excess near xtip would therefore move each interface by roughly 10 nm, comparable with the 12 nm that swaps maxima and minima. This is a crude, unscreened, linear-profile estimate; it suggests that interface displacement is part of the tip's local action and is not separable from the phase term that the model attributes to lensing at fixed Lc.

**Strongest reading.** Lc does not change by more than ~25–50 nm; a change of ~12 nm, enough to produce the fringe crossings, is not excluded.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 2, p. 6 (Lc = 460 ± 25 nm), Fig. 2d, 2g (kF,eff values)
- **Would settle it:** an electrostatic calculation (or the existing Kwant model) of how far the tip moves the p-n interfaces at Vtip = ±10 V, compared with π/(2kF,eff) ≈ 12 nm

### D-05: The only remaining interpretation is action of the tip on FP interference

**Claim (verbatim).** "The only remaining interpretation is an action of the tip on the coherent FP interference of ballistic trajectories within the cavity." (p. 6)

**Internal evidence.** D-01 and D-02 establish that at fixed kF,eff the conductance still oscillates with Vtip with FP-like contrast, i.e. the tip shifts the FP phase in a way a uniform gate does not. "Only remaining" rests on two exclusions: global gating (D-02, which holds) and a change of Lc (D-04, which is not established). Other mechanisms that would shift the FP phase at fixed kF,eff are not discussed: the kF,eff mapping uses the CNP shift, which tracks the lowest-density region under the tip, so the actual density in most of the cavity differs from kF,eff; the tip could change the interface reflection phases. All of these are, broadly, tip actions on FP interference, so the broad statement is supported; what is not supported is that the specific local-phase (lensing) picture is the only one consistent with Fig. 2c–f.

**Literature.** Herbschleb et al. [C-004] attribute SGM halos over a graphene p-n-p junction to the tip modifying "the condition for resonant scattering", the same broad mechanism.

**Alternatives.** Listed above; none is tested by a measurement (P-8).

**Standard practice.** An exclusion of the named alternatives by measurements whose outcome differs between them, e.g. tip position dependence at fixed Vtip, or the VBG dependence of the crossing period.

**Strongest reading.** At fixed kF,eff the tip shifts the FP interference phase; this establishes a tip action on coherent FP transport, without singling out a local-phase mechanism over interface displacement or non-uniform gating.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c–f, p. 6; C-004
- **Would settle it:** the same analysis with the tip parked at several positions along y (near each interface and at the centre), where interface displacement and local phase predict different results

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05 (E-06, F-01, F-02), D-01, D-03 (G-09)
- Registry changes made in this phase: none
