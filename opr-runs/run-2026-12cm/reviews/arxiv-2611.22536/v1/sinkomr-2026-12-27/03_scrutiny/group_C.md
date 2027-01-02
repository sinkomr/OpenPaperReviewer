# Phase 3: Group C, Mode identification

### C-01: M1 is a pinned phason

**Claim (verbatim).** "we identify an emergent low-lying collective excitation as a lattice-pinned phason (phase mode)" (Abstract)

**Internal evidence.** Support: low energy, 5% softening (B-08), upward shift on annealing (B-09), and a model with the gap set to 50 cm^-1. The annealing argument uses impurity pinning, while the model's gap is fifth-order commensurate pinning only (SI C2); the two pinnings are not reconciled. The model sets the mismatch with 5b to zero although its own Q corresponds to 5.16b. The Raman coupling is phenomenological (SIV).

**Literature.** The companion, by an overlapping author list, calls the same peak P_A, a collective mode of the CDW order parameter, reports that it softens and broadens, and cites work on amplitude modes beside it [C-001]. It does not call it a phason. The paper does not discuss this.

**Alternatives.** Amplitude mode of the CDW (see C-02); a soft zone-folded phonon that couples to the condensate; an amplitude-phase mixed mode of a commensurate CDW. None is excluded by a measurement.

**Standard practice.** Phason assignments are usually supported by the microwave or THz pinning response, electric-field depinning, or a symmetry analysis of amplitude versus phase modes (P-16). M1 linewidth against temperature is not reported.

**Strongest reading.** M1 is a low-energy collective mode tied to the density-wave state.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2c, 2d; paper: SIV; C-001
- **Would settle it:** Polarization, linewidth and temperature dependence compared against amplitude-mode and phason predictions fixed in advance; THz or transport depinning response.
- **Summary:** A collective density-wave mode is shown; its identity as a phason is not.

### C-02: M1 is unlikely to be an amplitudon

**Claim (verbatim).** "These suggest that the 𝑀1 mode is unlikely to be an amplitudon of the excitonic condensate." (SIII, p.18; also p.3)

**Internal evidence.** SIII (p.18) gives three arguments against an amplitude mode of the excitonic condensate. (i) Such a mode should sit near 2|Delta| (38 meV, about 306 cm^-1), far above 50 cm^-1. (ii) It should follow the mean-field gap toward Tg, which M1 does not. (iii) Disorder should soften it, but M1 hardens. (i) and (ii) are sound within the assumed weak-coupling excitonic picture. (iii) rests on an annealing shift whose link to disorder is not shown (B-09). None of them addresses a low-energy amplitude mode of a density wave coupled to the lattice. For that case the paper adds Fig. SVI: Eq. (S72) with the gap closing near 100 K softens too little. M1 and the order vanish near 80 K, so the gap there should also be tried closing at 80 K. Reviewer estimate (Eq. S72, weak-coupling BCS gap shape, 50 cm^-1 at T = 0), at 40, 50, 60, 70 K: with Delta0 = 1.764 kB x 80 K = 12.2 meV, 49.85, 49.6, 49.0, 47.1 cm^-1; with the paper's Delta0 = 19 meV, 49.9, 49.8, 49.6, 48.75 cm^-1. Measured: 49.5, 49.2, 48.35, 47.5 (±0.2 to 0.8). The smaller gap comes close; the paper's gap still softens too little. The outcome turns on an unmeasured CDW gap.

**Literature.** Soft low-energy Raman modes of CDWs are commonly assigned to amplitude modes (recollection of the field, not checked against a source in this run). The companion calls the peak a collective mode of the CDW order parameter and cites amplitude-mode work beside it [C-001].

**Alternatives.** A still larger gap (the companion's ±50 mV) would give less softening; a smaller one more.

**Standard practice.** Fit the amplitude-mode form with Tc free or fixed at the measured 80 K (P-7, P-16).

**Strongest reading.** Within the assumed excitonic picture, an amplitude mode near 2|Delta| is not M1. A soft amplitude mode of a lattice-coupled density wave is not excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SIII p.18; paper: Fig. SVI; paper: Eq. (S72); C-001
- **Would settle it:** Refit Fig. SVI with the gap closing at the Raman Tc, with a stated and independently fixed Delta0.
- **Summary:** A mode near 2Delta is unlikely to be M1; a soft lattice-coupled amplitude mode is not excluded.

### C-03: Intensity follows rho_Q^4

**Check.** Figs. 3d inset and SVII: the curve tracks the trend within a scatter of about ±0.15. The coupling is phenomenological, the exponent comes from assuming a temperature-independent vertex, and the plotted rho_Q does not follow Eq. (4) (D-02): with the stated formula rho_Q^4 at 70 K is about 0.39 instead of about 0.30, against data of 0.21-0.29. A plain BCS order parameter closing at 80 K squared (0.34 at 70 K) does about as well.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. SVII; paper: Fig. 3b, 3d
- **Would settle it:** Compare competing scalings quantitatively.
- **Summary:** Trend is reproduced, but it does not discriminate between models.

### C-04: Calculated gap agrees with M1

**Check.** Fig. 3c inset I: the curve passes within the error bars at 10-70 K. The T = 0 value is set to the data (50 cm^-1); the softening depends on stiffness values D and f that are not reported, so the agreement cannot be reproduced.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; paper: SV
- **Would settle it:** Tabulate D, f_xx, f_yy and release the code.
- **Summary:** Curve matches the points; zero-temperature value is input and stiffness is unreported.

### C-05: Gapless phason above 80 K guaranteed by Goldstone

**Check.** The paper states that above Tc long-range phase coherence is lost and then that the dispersive phase mode is guaranteed by the Nambu-Goldstone theorem "in the presence of spontaneously broken continuous symmetry" (p.4). In the paper's own account that symmetry is not broken above Tc, and the Gaussian variance diverges when the gap vanishes, so the harmonic loop has no self-consistent ordered background there.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4; paper: Eq. (S13)
- **Would settle it:** Treat the regime above Tc with a theory of quasi-long-range or disordered phase.
- **Summary:** The theorem invoked needs the order the paper says is lost.

## Group C summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
