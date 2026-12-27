# Group C: The n-p-n cavity and global gating

Passages re-read: p. 4–5, Fig. 2a,b (rendered at 250 and 400 dpi), Fig. S3.

### C-01: Contact-induced n-doping forms an n-p-n cavity in the hole regime

**Claim (verbatim).** "The graphene region in proximity to the Nb contacts is always electron-doped regardless of the applied VBG due to Fermi level pinning, while the doping in the central region of the junction is controlled by the back-gate. As a result, an n-p-n cavity forms in the device for p-type doping" (p. 4)

**Internal evidence.** Fig. 2a shows the CNP at −6.3 V (electron doping) and markedly lower G on the hole side (≈100 vs ≈210 e²/h at |ΔVBG| ≈ 33 V), with oscillations on the hole side (inset). The cavity length from those oscillations (~0.43–0.46 µm) is shorter than L = 600 nm, consistent with n-doped strips of the order of 70–85 nm near each contact (cf. m = 80 nm in Table S1).

**Literature.** Calado et al. [C-003]: "We attribute this to contact-induced n-type doping, which leads to the formation of pn junctions close to the contacts". Ben Shalom et al. [C-002]: hole-side resistance higher "because of pn junctions that appear at the Nb contacts… This effectively creates a Fabry-Pérot (FP) cavity".

**Alternatives.** Electron-hole asymmetry can also come from long-range impurity scattering, but that would not produce the FP oscillations on the hole side only.

**Standard practice.** The electron-side trace (absence of FP) is the natural control (P-6); the main panel of Fig. 2a shows a smooth electron side at this scale, which is adequate.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a; C-002; C-003

### C-02: FP oscillations in the back-gate sweep

**Claim (verbatim).** "This electrostatic cavity behaves as a FP interferometer… which results in conductance oscillations versus back-gate. The upper inset of Fig. 2a highlights the presence of this quantum coherent phenomenon in our device." (p. 4)

**Internal evidence.** The inset shows ΔG oscillations of about ±1 e²/h with roughly eight periods between −20 and −13 V after polynomial background subtraction. Converting with the lever arm of A-02 (kF ≈ 160 µm⁻¹ at −20 V and ≈ 112 µm⁻¹ at −13 V), about eight periods over Δk ≈ 48 µm⁻¹ give a period ≈ 6 µm⁻¹ and Lc = π/ΔkF ≈ 0.5 µm, close to the quoted 427 ± 30 nm and to the device geometry. The background polynomial order is not stated (P-9).

**Literature.** Young & Kim [C-005] and Ben Shalom et al. [C-002] identify FP resonances in the same way; the magnetic-field phase shift used in [C-005] as a hallmark of Klein-tunnelling FP is not tested here (optional).

**Alternatives.** Universal conductance fluctuations would be aperiodic; the single Fourier peak (Fig. 2f) argues against them.

**Standard practice.** Periodicity consistent with the geometry is shown (P-24). A field dependence would strengthen but is not required.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a inset, Fig. 2f; C-005

### C-03: Lc = 427 ± 30 nm from the back-gate sweep

**Check.** The value agrees with an estimate from the inset of Fig. 2a (≈0.5 µm, see C-02) and is below L = 600 nm as expected. How the value and its uncertainty were obtained (FFT window, peak fit, conversion to kF) is not stated (P-37). No conclusion depends on the ±30 nm except the comparison in D-04.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-04: Linear shift of the effective CNP; tip as top gate with ~29% lever arm

**Claim (verbatim).** "The effective CNP shifts as a function of Vtip , with a linear dependence… This linear shift can be attributed to a global effective shift of the chemical potential, in which the tip… acts as a top-gate with a lever arm of ∼ 29% relative to the back-gate." (p. 4–5)

**Internal evidence.** Reading Fig. 2b at 400 dpi, the dashed CNP line and the parallel parallelogram edges move by ≈5.8–5.9 V in VBG over 20 V in Vtip, a slope of 0.29–0.30, matching the stated 29%. The minimum is clearly linear in Vtip over ±10 V. One inconsistency: the dashed line reaches ≈ −7.8 V at Vtip = 0, whereas the tip-free CNP is −6.3 V (Fig. 2a); an offset of ~1.5 V at zero tip bias (e.g. from the tip–sample contact potential) is not mentioned. No uncertainty is given on the lever arm (P-3).

**Literature.** Treating an SGM tip as a local gate is standard [C-007].

**Alternatives.** The conductance minimum of a non-uniformly gated junction tracks the region of lowest density, so a "global" lever arm is an effective average; the paper acknowledges this through the ⟨Vtip⟩ term (Eq. 1).

**Standard practice.** Adequate; an uncertainty from the linear fit and a statement on the zero-bias offset would complete it.

**Strongest reading.** As written, as an effective average.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b

## Group C summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02 (all of D–G), C-04 (D-02, F-03, G-09)
- Registry changes made in this phase: none
