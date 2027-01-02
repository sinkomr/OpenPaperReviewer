# Group A: sample, drive and geometry

### A-01: sample

**Check.** Growth and anneal are described (p.21); the equilibrium cut (Fig. 2a) shows the expected electron-doped cone. How monolayer coverage was established for this sample is not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard SiC graphene; the spectrum is consistent with it.

### A-02: doping and equilibrium Dirac-point gap

**Check.** Fig. 2e tick marks at the K point (k6) are separated by about 0.16 eV (read, ±0.03 eV). Zhou et al. report about 0.26 eV for monolayer graphene on SiC and attribute it to A/B sublattice symmetry breaking [C-001]; Kim et al. also obtain a gap and mid-gap states from substrate-induced sublattice symmetry breaking [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Electron doping and a Dirac-point gap are visible and match the literature.

### A-03: suppression of photo-excited carriers

**Claim (verbatim).** "Due to the electron doping … this photon energy is insufficient to excite carriers above the Fermi energy (Fig. 2b) thereby suppressing photo-excited carriers" (p.5)

**Internal evidence.** With the Dirac point about 0.4 eV below E_F, a direct one-photon transition needs more than about 0.8 eV, so 0.49 eV is indeed blocked. Two photons (0.98 eV) are not blocked, and intraband heating is possible at 4.1 mJ/cm². Fig. 3f shows added weight above E_F at time zero, which may be sidebands, hot carriers or both.

**Literature.** Choi et al. see transient weight above the Dirac cone from multiphoton and intraband processes in similar graphene at much lower fluence [C-002].

**Alternatives.** Hot carriers would broaden lines; the measured change at high binding energy is small (A-04).

**Standard practice.** A transient electronic temperature at the pump fluence used would quantify this (P-28).

**Strongest reading.** One-photon direct interband excitation is Pauli-blocked.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.5, Fig. 3f; C-002
- **Would settle it:** Electron temperature and carrier density against delay from the Fermi edge.
- **Summary:** Only one-photon excitation is blocked; two-photon and intraband processes are not.

### A-04: no significant broadening

**Claim (verbatim).** "…allows it to survive at a large pump fluence of F = 4.1 mJ/cm2 without significant pump-induced spectral broadening" (p.7)

**Internal evidence.** ED Fig. 1d: EDC width at high binding energy 0.46 ± 0.01 eV before and 0.49 ± 0.01 eV with pump. That is a small change (7%), but about twice the combined quoted error. Only one momentum and no delay series are shown; the delay series is in Supplementary Fig. S1, which was not available.

**Literature.** Aeschlimann et al. report strong broadening for field components that reach out of plane [C-004].

**Alternatives.** The attribution to "reduced scattering" in a high-quality sample is not tested against another sample.

**Standard practice.** Widths at the resonance momentum would matter most for the fits (P-28).

**Strongest reading.** Broadening at high binding energy is small compared with the linewidth.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 1d, p.7
- **Would settle it:** Fitted widths against delay and fluence (the cited Supplementary Fig. S1).
- **Summary:** Broadening is small but measurable; the causal role of sample quality is untested.

### A-05: Volkov suppression

**Claim (verbatim).** "The negligible out-of-plane field component suppresses the Volkov states" (p.8)

**Internal evidence.** Near-normal incidence is shown (ED Fig. 2). Removing the out-of-plane field removes only one Volkov channel. At the K point the photoelectron has a large in-plane momentum (1.7 Å⁻¹), and the pump is polarized along Γ-K, i.e. along it (Fig. 2 caption). The in-plane Volkov parameter is α = e E_i k_K / (m_e ω²). With E_i = 1.8×10⁸ V/m (the paper's value) and ω = 7.44×10¹⁴ s⁻¹: eE_i = 2.9×10⁻¹¹ N; eE_i k_K = 0.49 J m⁻²; m_e ω² = 0.50 J m⁻²; α ≈ 1.0 (1.5 with the field of E-02). That is not negligible. Near-normal incidence does lower the sidebands relative to an out-of-plane field, but not to a negligible Volkov term. (This treats the photoelectron as free in the field at the surface; interference with the Floquet term can reduce the net sideband parameter.)

**Literature.** Choi et al., for graphene at K, state that the in-plane term is minimized only with in-plane polarization orthogonal to K [C-002]. Mahmood et al.'s suppression by removing the out-of-plane field is for a topological insulator at the zone centre, where the in-plane term is small [C-016].

**Alternatives.** Weak observed sidebands could come from Floquet-Volkov cancellation, not from absent Volkov states.

**Standard practice.** Polarization dependence of sideband intensity (P-25); not shown.

**Strongest reading.** The out-of-plane Volkov channel is suppressed.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 caption (polarization along Γ-K); C-002
- **Would settle it:** Sideband intensity against pump polarization angle, compared with Floquet, Volkov and interference models.
- **Summary:** With the pump along Γ-K, the in-plane Volkov coupling at K is large, not suppressed.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-05
- Registry changes made in this phase: none
