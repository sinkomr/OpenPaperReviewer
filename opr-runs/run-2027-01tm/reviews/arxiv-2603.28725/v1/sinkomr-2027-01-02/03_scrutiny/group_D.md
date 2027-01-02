# Group D: anisotropy and Dirac nodes

The reviewer reconstructed the values of Fig. 4f from the figure geometry (±5 meV) and refitted the data points of Fig. 4e recovered from vector paths. A comparison is plotted in `figures/delta_vs_phi.png`.

### D-01: anisotropy

**Check.** Δ falls from about 240 meV at 90° to 213 (60°), 203 (45°), 155 (30°) and 109 meV (15°), averaged over equivalent angles (Fig. 4f). Fig. 4a shows a notch that Fig. 4c lacks. A fall by more than half between 90° and 15° does not depend on the disputed points at 0° and 180°. The small-angle values share the fit-model dependence described under D-02; the firmer contrast is that one peak fails badly at 90° (χ² 160 against 49 for two) and suffices at 0°.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The gap is clearly smaller for momenta near the field axis.

### D-02: gap vanishes at 0° and 180°

**Claim (verbatim).** "the gap is maximized at φ = 90° and 270°, and vanishes at φ = 0° and 180°, thereby creating two Dirac nodes along the pump field direction" (p.10)

**Internal evidence.** Every other angle is fitted with two components. At 0° the plotted fit is a single Lorentzian (FWHM 0.628 eV), so Δ = 0 is the model's assumption; the 0° and 180° points show no error bar. Refit of the 0° points (49 points, linear background of either sign): one Voigt peak gives χ² = 43.8. Two peaks of equal, free width and comparable height (ratio 0.8–1.25; Lorentzian, Gaussian or Voigt) fit no worse than zero splitting up to 0.16 eV; 0.20 eV costs Δχ² of 0–4, and 0.24 eV at least 7. With widths held at the plotted 90° or 60° values, zero is instead disfavoured (χ² 92 and 61, against 53 and 44 at 0.12–0.16 eV). The lineshape assumption decides the answer, and a splitting up to about 0.16 eV is not excluded. Fig. 4c shows only one branch, so the 180° value has no visible spectrum of its own; Fig. 4f values at φ and φ+180° agree within 3 meV, as if mirrored.

The neighbouring points also sit high: 109 meV at 15° and 155 meV at 30°, against 240|sin φ| = 62 and 120 meV.

**Literature.** Massless Floquet theory gives the nodes [C-009]; the sample is not massless (D-03).

**Alternatives.** A finite gap at 0° from the equilibrium mass; fit bias toward finite splitting in broad spectra. The data shown separate neither.

**Standard practice.** Same fit model at all angles, with an upper limit at 0° (P-6, P-11).

**Strongest reading.** The gap is reduced toward the field axis and no splitting is visible by eye at 0°. That is the anisotropy of D-01, not a node: a splitting of 0.07–0.11 eV (D-03) is not excluded.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,e,f; reviewer's refit of Fig. 4e
- **Would settle it:** One fit model at every angle, with a profile-likelihood upper limit on Δ at 0°, on both branches.
- **Summary:** Zero at 0° comes from fitting one peak; the spectrum does not exclude a gap of up to about 0.16 eV.

Severity note: anisotropy itself is judged in D-01. A gap that vanishes, giving nodes, has no narrower form that still gives nodes, so the rubric's headline rule applies.

### D-03: symmetry-protected nodes

**Claim (verbatim).** "featuring two Dirac nodes protected by the spatiotemporal symmetry" (abstract)

**Internal evidence.** The argument (p.11) and model (p.23) use H₀ = v_F σ·k. The paper states that its sample has a substrate-induced gap at the Dirac point (p.5), i.e. H₀ = v_F σ·k + m σ_z. Then for k ∥ E (along x), [m σ_z, σ_x] = 2i m σ_y ≠ 0, so the drive does not commute with H₀. The matrix element of σ_x between the two bands at |k| on the x axis is m/√(v²k² + m²). At resonance √(v²k² + m²) = ħω/2, so the gap at φ = 0 is Δ(0) ≈ (eE v_F/ω)(2m/ħω), and in general Δ(φ) ≈ Δ(90°)·√(sin²φ + (2m/ħω)² cos²φ). Units: 2m and ħω are energies, so the ratio is dimensionless. With 2m = 0.16 eV (Fig. 2e) to 0.26 eV [C-001] and ħω = 0.49 eV, Δ(0) is 33–53% of Δ(90°). A numerical Floquet solution with the paper's V = 0.49 ħω gives Δ(0) = 70 and 114 meV (Δ(90°) = 236 meV). The 0.26 eV curve fits the six folded Fig. 4f angles with χ² = 1.3 against 10.7 for the massless curve (half-bars taken as one standard deviation).

**Literature.** Sublattice symmetry breaking as the origin of the gap: [C-001, C-005, C-002]. Fregoso et al.'s protection is derived for a massless surface Dirac cone [C-009].

**Alternatives.** The origin of the equilibrium gap has been argued: [C-001] records that similar data had been read as electron–plasmon coupling, and rejects that reading. If the feature is not a mass term, exact nodes could survive. The paper adopts a substrate-induced gap (p.5, citing the sublattice-asymmetry works) and does not argue otherwise; the verdict is conditional on that premise.

**Standard practice.** Include the measured equilibrium structure in the model (P-27).

**Strongest reading.** For gapless graphene, theory predicts two protected nodes. For this sample it predicts two minima of finite gap.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p.5 (Dirac-point gap), p.11 (massless argument); C-001; C-005
- **Would settle it:** A bounded Δ(0°) well below 70 meV, or the same measurement on gapless graphene.
- **Summary:** A substrate mass term breaks the protecting symmetry, so the nodes cannot be exact.

### D-04: tunable by polarization

**Claim (verbatim).** "two Dirac nodes protected by the spatiotemporal symmetry and tunable by light polarization" (abstract)

**Internal evidence.** Two polarizations (p, s) were used at one cut (ED Fig. 5): a splitting with p, none fitted with s. Rotation of node positions was not measured, and nodes are not established (D-02, D-03).

**Literature.** Polarization-dependent gaps are expected and were seen in a topological insulator [C-014].

**Alternatives.** Not applicable beyond D-05.

**Standard practice.** An angle scan at a second polarization angle (P-13).

**Strongest reading.** The splitting at a given momentum depends on pump polarization.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02, D-03
- **Basis:** paper: ED Fig. 5
- **Would settle it:** Δ(φ) for a third polarization direction.
- **Summary:** Polarization changes the splitting; movable nodes were not shown.

### D-05: s-pol control

**Claim (verbatim).** "The absence of Floquet-induced gap for a pump polarized along the ky direction … further confirms that the gap node emerges when the driving field is parallel to the electron momentum." (pp.10–11)

**Internal evidence.** The s-pol EDC (ED Fig. 5e) looks like the equilibrium one and is drawn with two peaks; no limit on a splitting is given. In the reviewer's profile test the s-pol and pre-pump spectra behave alike up to about 0.16 eV, so the data cannot tell zero from the 70–114 meV expected with a mass term. (The test model prefers a non-zero value for both spectra, so only their likeness is informative.)

**Literature.** Mahmood et al. showed gaps rotating with s polarization in a topological insulator [C-016].

**Alternatives.** A finite gap too small to split the broad lines.

**Standard practice.** An upper limit (P-6).

**Strongest reading.** s-pol pumping produces no visible splitting along this cut, much less than with p-pol.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: ED Fig. 5; reviewer's refit
- **Would settle it:** A bounded splitting in the s-pol spectrum with the same model as for p-pol.
- **Summary:** Shows polarization contrast, not a gapless node.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
