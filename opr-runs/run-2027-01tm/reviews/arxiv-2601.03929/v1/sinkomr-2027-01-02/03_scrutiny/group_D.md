# Phase 3: Group D, Real-space simulations

### D-01: Double peak reproduced

**Claim (verbatim).** "the pair of peaks at around E − EF = ±100 µeV is reproduced by the real-space model, together with the decrease in the LDOS at the Fermi level." (Sec. 2.4, Fig. 6a)

**Internal evidence.** Fig. 6a has two maxima and a minimum at EF, but at about ±0.07 meV, not ±0.1 meV, and below the measured shoulders near ±0.15 meV. The parameters, including Δ = 100 µeV in place of 1.5 meV, were "chosen to reproduce the observed spectral features", which the paper states. The same two-peak shape appears without spin–orbit coupling (Fig. D3c).

**Literature.** None needed.

**Alternatives.** Any band with a density-of-states maximum at |E| ≈ 0.1 meV would do.

**Standard practice.** Fitted parameters are not a test. (P-28)

**Strongest reading.** A tuned low-energy model can give a two-peak structure of similar scale.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6a; paper: Fig. D3c
- **Would settle it:** Peak positions compared for parameters fixed independently of the spectra.
- **Summary:** A tuned model gives two peaks near ±0.07 meV, also without spin–orbit coupling.

### D-02: No induced gap in model

**Check.** The simulated LDOS is finite at EF at both positions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6a
- **Summary:** Simulated LDOS is finite at EF.

### D-03: Edge enhancement needs spin–orbit

**Claim (verbatim).** "With the chosen set of parameters, we only observed this enhancement at the edges in the presence of spin-orbit coupling." (Sec. 2.4, App. D)

**Internal evidence.** App. D says that without Rashba terms the intensity at EF is already enhanced at edges along x and y (Fig. D3c: edges about 6 and 5, centre about 3), while at ±0.08 meV the edges are slightly lower. Only enhancement over the whole window |E| < 0.1 meV needs spin–orbit coupling.

**Literature.** None needed.

**Alternatives.** Edge enhancement at EF arises without Weyl nodes in this model.

**Standard practice.** The main text should say which energies. (P-16)

**Strongest reading.** Enhancement over the whole ±0.08 meV window requires spin–orbit coupling; enhancement at EF does not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. D3c,d; paper: App. D
- **Would settle it:** Edge-minus-centre LDOS against energy with and without spin–orbit coupling.
- **Summary:** Without spin–orbit coupling the edges are still enhanced at EF; only the full-window enhancement needs it.

### D-04: No visible edge states

**Check.** Slab spectra for the main-text parameters show no separate edge branch.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. D2b,c
- **Summary:** Slab spectra show no separate edge branch.

### D-05: Higher-energy modulations agree

**Claim (verbatim).** "modulations of the LDOS close to the edges at E − EF = 0.13 meV and at E − EF = 0.19 meV, which are qualitatively similar to the confined oscillations between E −EF = 0.78 meV and E − EF = 1.18 meV" (Sec. 2.4)

**Internal evidence.** The energies differ by a factor of about six, the model's band ends near ±0.33 meV, and the paper says the parameters are not meant to describe states beyond |E| < 0.1 meV. The simulated rings follow the whole outline; the measured bands lie in one lobe.

**Literature.** None needed.

**Alternatives.** Any finite system with a dispersive band shows standing waves.

**Standard practice.** A comparison needs matching energy scale or wavelength. (P-28)

**Strongest reading.** Both data and model show confinement modulations.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.4; paper: Figs. 5c, 6b
- **Would settle it:** Wavelength against energy in data and model.
- **Summary:** Energies differ about sixfold and lie outside the range the model is meant to describe.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-04
- Registry changes made in this phase: splits or merges, or none: none
