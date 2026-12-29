# Group A: Premise and model set-up

### A-01: Excess loss blamed on quasiparticles

**Check.** The abstract of the cited work [C-008] attributes an intrinsic bulk dissipation in disordered superconducting circuits to non-equilibrium quasiparticles trapped in gap variations. Only the abstract was read.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-008
- **Summary:** The cited work's abstract attributes a bulk dissipation channel to quasiparticles trapped by gap variations.

### A-02: Simple picture would give Al and β-Ta the same pulse shape

**Claim (verbatim).** "The simple self-recombination scenario above would therefore predict the same pulse shape, yet they are strikingly different." (Sec. II A, p. 3; footnote [47])

**Internal evidence.** The text matches volume, T/Tc and photon energy. Eq. (2) depends on δnqp(0)/n0qp and on τ*qp, and n0qp depends on Δ, N0 and T, τ*qp on R, τ0 and phonon trapping. The Al device is on a membrane and the β-Ta device of Fig. 1 on substrate (caption). None of the Al values is given.

**Literature.** Ref. 20 [C-005] shows that for Al a membrane lengthens the lifetime by a factor 16, so the two devices also differ in trapping.

**Alternatives.** Two materials with different constants can give different shapes under the same model.

**Standard practice.** A comparison would evaluate Eq. (2) or Eqs. (4) with each material's constants (P-9).

**Strongest reading.** The two materials' pulses differ strongly; that the β-Ta pulse is not reproduced by Eq. (2) is shown separately (A-04).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II A, Eq. (2), Fig. 1(b)
- **Would settle it:** Model curves for the Al device with its own parameters beside the β-Ta curves.
- **Summary:** Equal volume, temperature ratio and photon energy do not fix Eq. (2); R, τ0, τ* and n0 differ between Al and β-Ta and are not compared.

### A-03: Quasiparticle densities that self-recombination would imply

**Claim (verbatim).** "For a 673 nmphoton and Vqp = 36 µm3 , as is the case for Fig. 1(b), the excess quasiparticle density is δnqp (0) = 380 µm−3 ." (Sec. II A, p. 3, Eq. (3))

**Internal evidence.** Δ0 = 1.76 kB Tc = 132 µeV; a 673 nm photon carries 1.84 eV; 0.59 × 1.84 eV / (132 µeV × 36 µm³) = 2.3 × 10² µm⁻³. The quoted 380 µm⁻³ follows if ηpb = 1. The companion value n0qp = 160 µm⁻³ from τ*qp = τtail = 82 µs also does not follow from R = 50 µm³/s: 1/(2Rτ) gives 1.2 × 10² µm⁻³, and with the trapping factor 3.8 of the definition under Eq. (2) about 4.6 × 10² µm⁻³.

**Literature.** The paper cites ref. 48 for the efficiency value; it was not opened and the arithmetic does not need it.

**Alternatives.** A different volume (about 22 µm³) would give 380; the paper states 36 µm³.

**Standard practice.** Derived numbers should follow from the stated inputs (P-6).

**Strongest reading.** The excess density is at most comparable with the density implied by the tail time, so the argument that Eq. (2) cannot give a strong non-exponential decay holds, more strongly than written.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (3), Sec. II A
- **Would settle it:** Corrected values of δnqp(0) and n0qp with their inputs.
- **Summary:** Eq. (3) with the stated ηpb = 0.59, Tc = 0.87 K and 36 µm³ gives about 230 µm⁻³, not 380.

### A-04: The simple self-recombination formula does not fit the decay

**Check.** In Fig. 1(b) the dotted Eq. (2) curve is several times above the data between about 10 and 200 µs. n0qp(120 mK) recomputes to about 11 µm⁻³, as stated. This covers the uniform-density formula with τ* = τtail only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(b)
- **Summary:** The Eq. (2) curve with thermal n0 at 120 mK lies far above the measured decay.

### A-05: Slow diffusion makes the β-Ta distribution non-uniform

**Check.** With D = 0.74 cm²/s and Eq. (5), Dqp ≈ 0.15 cm²/s at 100 mK and a 100 µm spread takes of order 10² µs, comparable with the pulse. The quoted 240 µs depends on the numerical factor chosen in L² = kDt.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II B, Eq. (5)
- **Summary:** A D about 100 times smaller gives diffusion times over 100 µm comparable with the decay.

### A-06: Diffusion across width and thickness can be neglected

**Check.** Using the same convention that gives about 1.3 µs for the 6 µm width (t = L²/2D), 44 nm takes about 6 × 10⁻¹¹ s. The quoted 3.3 fs is four orders shorter. The conclusion that both can be neglected is unaffected for the thickness.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. II C; Fig. 4 caption
- **Would settle it:** A corrected number.
- **Summary:** A 44 nm thickness with Dqp ≈ 0.15 cm²/s takes about 60 ps, not 3.3 fs; neglecting it is still justified.

### A-07: Pulse extraction, selection and averaging

**Check.** Thresholds, pile-up window, upsampled alignment and baseline subtraction are stated. The number of pulses per average is given only as 'a few thousand', and no check of the selection window on the pulse shape is shown; neither changes what the description establishes. The deposited data could not be opened here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III C
- **Summary:** The selection and alignment steps are described in enough detail to repeat.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
