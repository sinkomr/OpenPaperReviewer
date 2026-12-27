# Group C: Excluding non-superconducting and set-up explanations

### C-01: Not a change in the normal-state tunneling conductance

**Claim (verbatim).** "It is therefore safe to rule out the possible influence from changes in the normal state tunneling conductance." (p. 3)

**Internal evidence.** Fig. S4A (T = 99 mK, Vs = 14 mV, Is = 80 nA): the dI/dV spectra at Fe, Te/Se top, Te/Se bottom and bond-midpoint sites overlap within ≈ 15 % over ±14 mV (read at 100 dpi; ≈ 9-12 µS at |V| ≈ 10-14 mV), while the zero-bias Josephson peak is ≈ 170 nS at the midpoint and ≈ 0 ± 15 nS on the other three. The setpoint 14 mV lies at the gap edge (Δs + Δt ≈ 10-13 + 0.9 meV, C-004, fig. S10; the spectra in S4A are still rising at 14 mV), not far above it. What matters is that the four spectra overlap over the whole window 0-14 mV, so the current integrated up to the setpoint is the same to ≈ 15 % and constant-current feedback at 80 nA fixes the same tip height (Δz = ln 1.15 / 2κ ≈ 0.07 Å, GN² differing by 1.15² ≈ 1.3) at the four sites. Because gJ ∝ Ic² ∝ GN² (A-06), an equal-GN comparison at the four sites with a ratio of gJ above 10 cannot come from GN. An estimate of the scale of the effect to exclude: the topographic corrugation is 0.6-0.8 Å (colour bars of Figs. 2A, 3A, S6A); for a barrier of 3.5-5 eV, κ = 0.512 √φ[eV] Å⁻¹ = 0.96-1.15 Å⁻¹, so an uncorrected height change of 0.7 Å would change GN by exp(2κ × 0.7 Å) = 3.8-5.0 and gJ by 14-25. This is as large as the observed contrast (≈ 14 in gJ at Fig. 2D; > 30 at S4B), which is why the control matters. At the 5 mV setpoint of Figs. 1-3 the tip is on the rising flank of the gap edge and no such equal-GN control is shown, but the 14 mV data (S6, S17) give the same pattern.

**Literature.** C-008 takes the superfluid density as ∝ (Ic RN)², i.e. normalises to RN; C-011: Ic ∝ GN with GN-independent P(E).

**Alternatives.** Height effect (see C-02); local gap variation (the same group reports intra-unit-cell gap modulation in C-009, of around 7 %, which would not produce a factor > 10).

**Standard practice.** Normalising gJ by GN² or measuring at fixed GN (P-24); done here implicitly at 14 mV.

**Strongest reading.** At the 14 mV setpoint the effect cannot come from a position-dependent GN; at 5 mV the same pattern is seen, with a normal-state conductance that is not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: fig. S4A, B; fig. S6; C-008; C-011
- **Summary:** Equal-GN comparison at four site types gives a gJ ratio above 10; the 5 mV data lack such a check.

### C-02: Different wavevectors show that a set-up effect is not responsible

**Claim (verbatim).** "The different wavevectors between the modulations of gJ(r) and topography T(r) demonstrate that the setup effect in the gJ(r) map does not influence the observed modulation in Josephson tunneling." (p. 6)

**Internal evidence.** Fig. 3C, D: topography peaks at Qa, Qb, gJ peaks at 2Qa, 2Qb. The argument is sound for a height effect with a single harmonic, which I checked: if gJ ∝ GN² ∝ exp(−4κ z(r)) with z(r) = z0 + a cos(Q·r), then exp(−4κ a cos θ) = I0(x) + 2 Σ (−1)^n In(x) cos(nθ), x = 4κ a, and the 2Q-to-Q amplitude ratio is I2(x)/I1(x), which is below 1 for every x (0.17 at x = 0.7; 0.32 at 1.4; 0.43 at 2; 0.72 at 5; computed from the series for the modified Bessel functions). With a (half peak-to-peak, ≈ 0.35 Å) and κ ≈ 1.0 Å⁻¹, x ≈ 1.4 and the ratio is ≈ 0.32. The observed ratio in the line cut of Fig. 2E is ≈ 9/2 = 4.5, and the Q peak is absent in Fig. 3D. A height effect driven by the Q component of the topography therefore predicts the opposite hierarchy. A height effect driven by a 2Q component of the topography itself is not excluded by this argument alone (the topography shows only Q peaks in Fig. 3C), and a different wavevector does not exclude a nonlinear response by itself, which is why the statement as worded ("demonstrate") is stronger than the argument.

**Literature.** none needed.

**Alternatives.** 2Q component of the topography (not seen in Fig. 3C, S6A inset, S7C); position-dependent junction conductance (C-01).

**Standard practice.** An approach-curve test at a zero-line and at a midpoint position (gJ against GN) is the decisive check and is not shown (P-24; Q-4).

**Strongest reading.** A height-induced modulation at the Q wavevector of the topography would give a Q component larger than the 2Q component; the observed 2Q-dominated pattern is not of that kind. This narrower statement is what the wavevectors establish (Phase 7: verdict lowered from Supported, because the block itself says the word "demonstrate" exceeds the argument).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3C, D; Fig. 2E; figs. S6, S7
- **Would settle it:** An approach curve gJ(GN) at a zero-line position and at a midpoint, or a map with the tip height held at fixed GN at 5 mV.
- **Summary:** Wavevectors exclude a single-harmonic height effect (2Q/Q ≈ 0.3 against ≈ 4.5 observed), not every set-up effect as "demonstrate" says.

### C-03: Only near-zero-bias conductance maps show the modulation

**Check.** Fig. S17 (read from a 250 dpi crop): the map at 0 mV shows the modulation (scale 0-0.2 µS); the maps at ±0.1 mV (scale -0.05 to 0.02 µS) show only a few bright spots in noise and at ±0.2 mV (scale ±0.03 µS) no pattern; the maps at ±6 mV (1.4-4 µS) show a different, atom-scale pattern with a large-scale gradient. The statement that the 2Q modulation is present at "-0.1 mV to 0.1 mV" is supported at 0 mV and only faintly at ±0.1 mV (the ±0.1 mV maps are within the Josephson peak's skirts, ≈ ±60 µV half-width).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The pattern is clear at 0 mV and absent at |V| ≥ 0.2 mV; the ±0.1 mV maps are too noisy to say more.

### C-04: Not a higher harmonic of the lattice

**Check.** The Fourier amplitudes support this: in the line cut the 2Q peak is ≈ 4.5 times the Q peak (Fig. 2E), and in the maps the Q peaks are absent (Fig. 3D); a higher harmonic of a Q modulation cannot dominate its fundamental (C-02). Also the zero-line network cannot arise from a harmonic of the lattice periodicity alone, because it requires specific symmetry of all harmonics.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 2Q dominating Q rules out a mere higher harmonic.

### C-05: Superfluid-density modulation of this size and period is unlikely

**Claim (verbatim).** "In contrast, in our measurements, the superfluid density is unlikely to have such large modulations (close to 100%) with a period (aTe/Se/2 ≈ 0.19 nm) much shorter than the superconducting coherence length (around 1.7 nm) (39)." (pp. 7-8)

**Internal evidence.** The ratio of period to coherence length is 0.19 nm / 1.7 nm = 0.11. A superfluid density with ≈ 100 % modulation and period ≈ 0.11 ξ would need Fourier components at q ≈ 2π/0.19 nm = 33 nm⁻¹, far above the inverse coherence length 2π/1.7 nm = 3.7 nm⁻¹ (a ratio of ≈ 9). A GL-type local response suppresses components above 1/ξ, and C-008 ("Instead, we see a clear spatial correlation between superfluid density and quasiparticle strength", inhomogeneity "not periodic") reports atomic-resolution inhomogeneity on scales of nanometres in bulk Fe(Te,Se), not at the lattice period. The estimate is order-of-magnitude, as is the claim ("unlikely").

**Literature.** C-008, C-009 (same group: intra-unit-cell gap modulation of around 7 %, not 100 %).

**Alternatives.** A tunneling-matrix-element origin: the conclusion adopted by the paper is that the pattern is symmetry-enforced Josephson interference; the alternative of a real superfluid-density modulation is disfavoured by the argument above and by the exact zero lines on mirror planes.

**Standard practice.** An explicit estimate of the Fourier cut-off (P-15).

**Strongest reading.** A real modulation of the superfluid density at 0.11 ξ with near-100 % depth is implausible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-008; C-009; paper: pp. 7-8
- **Summary:** Period/ξ ≈ 0.11 and depth ≈ 100 % make a superfluid-density origin implausible.

### C-06: Suppression near a defect

**Check.** Fig. S16: one defect (a topographic bump of ≈ 0.3 Å; colour scale 0-0.4 Å) in a 3.4 nm field; gJ is reduced around it (map scale 0-0.8 µS). The statement "consistent with the sign-reversal superconductivity" is true but does not discriminate: a magnetic pair-breaker in an s-wave superconductor, or a local change of tip height or density of states near a defect, also suppress gJ. C-003 (the plain s-wave report on the same system) states that "non-magnetic impurities will not suppress superconductivity according to Anderson's theorem" and magnetic ones do; the defect type is not identified in the paper. With a single defect, the observation does not test the claim.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: fig. S16; C-003
- **Would settle it:** Maps around identified defects (deposited non-magnetic and magnetic atoms) as in C-003.
- **Summary:** Suppression near one defect is shown; it does not discriminate between sign-changing and s-wave pairing.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02 (B-06, D-02)
- Registry changes made in this phase: none
