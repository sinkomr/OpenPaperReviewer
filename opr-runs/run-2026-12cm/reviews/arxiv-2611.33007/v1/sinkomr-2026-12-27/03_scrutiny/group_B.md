# Scrutiny: group B, Microscopic model and simulations

### B-01: Dimer rotational diffusivity

**Claim (verbatim).** "which implies that the rotational diffusion coefficient of a dimer is 4.4^2 ≈ 20 times lower than that of a monomer" (S1 C 2, p. 18)

**Internal evidence.** S.17–S.18 assume torque noise independent of particle size, giving Dr ∝ 1/ξr². No dimer was tracked, which the paper states. Table I uses 0.01 s⁻¹.

**Literature.** [19] measured Dr ≈ 0.15 s⁻¹ for monomers and attributes the noise to electrode imperfections [C-004]; 0.15/19.4 ≈ 0.008 s⁻¹ reproduces Table I within rounding.

**Alternatives.** If the torque amplitude grows with particle size, Dr for a dimer is higher; with Dr ∝ 1/ξr it would be about 0.034 s⁻¹.

**Standard practice.** Measure orientation autocorrelation of isolated dimers (P-4).

**Strongest reading.** A plausible modelling choice with at least a factor of a few uncertainty. The paper states that it had no single-dimer observations and assumed the scaling (S1 C 2, pp. 18–19), but the conclusions about the experiment do not carry that limitation: Dr sets a − Dr, the flocking threshold and p0.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: S1 C 2; Table I; C-004
- **Would settle it:** Track isolated dimers to measure Dr and repeat the phase diagram at that value.
- **Summary:** The dimer value rests on an untested noise-scaling assumption that the experimental conclusions do not carry.

### B-02: Hydrodynamic interactions neglected

**Claim (verbatim).** "An order-of-magnitude estimate reveals hydrodynamic interactions to be negligible in comparison" (Sec. III, p. 3)

**Internal evidence.** Stated with a citation only.

**Literature.** [34] says that induced-dipole energy largely exceeds hydrodynamic interactions for few-particle Janus clusters and refers to its SI [C-008]. Electrohydrodynamic flows near the electrode, which drive the propulsion, produce long-range attraction between colloids [C-007]; [34]'s statement does not address dense moving streams.

**Alternatives.** Collective flows could contribute to condensation and to the excess speed (A-05).

**Strongest reading.** Dipolar forces dominate at short range; negligibility in streams is untested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007; C-008
- **Would settle it:** An estimate, or flow-tracer measurement, of fluid velocity around a stream.
- **Summary:** The cited estimate concerns small clusters and not collective electrohydrodynamic flow in streams.

### B-03: Dimer friction coefficients

**Check.** Recomputed: Oseen mobilities give ξ∥ = 48πηR/7, ξ⊥ = 96πηR/11 and ξr = 176πηR³/5 = 4.4 ξr(mono), matching the text; Table I values (32.5 and 330) follow if η ≈ 0.89 mPa s and the translational value is the mean of ∥ and ⊥ (32.7 and 332), neither of which the paper states. S.14 prints 8πηR where 16πηR is meant and S.15 prints 95 for 96; neither propagates. The point-force treatment of touching spheres is rough and is an approximation the paper states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputation reproduces the friction coefficients; two typographical slips do not propagate.

### B-04: Flocking transition, bands and uniform flocks

**Check.** Fig. 3a shows polar order rising with area fraction and speed; Fig. 3b–d show isotropic, band and uniform states, as expected for flocks [C-005]. The marker for Fig. 3d sits at φ0 ≈ 0.05 while the Movie 5 description gives 0.07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Simulation maps and snapshots show the expected flocking sequence.

### B-05: Head-tail asymmetry is required

**Claim (verbatim).** "If we set the vertical offset h = 0 in simulations, the interactions have nematic symmetry, and the system forms neither flocks nor streams" (Sec. III, p. 4; Extended Data Fig. 2)

**Internal evidence.** Extended Data Fig. 2 shows six state points with h = 0, φ0 ≤ 0.12, all with mixed orientations. No order parameter is plotted, and higher densities, where the full model forms streams most strongly, are not shown.

**Alternatives.** Nematic lanes would be hard to see in an orientation colour code.

**Strongest reading.** No polar flock or polar stream appears at the sampled points with h = 0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The sampled h = 0 snapshots remain disordered.

### B-06: Simulated streams made of parallel chains

**Check.** Fig. 3e and its inset show a dense region of parallel single-file chains; Fig. 3g and Extended Data Fig. 5c show the corresponding correlations. The simulation establishes this for the model at high v0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Snapshots and pair correlations show parallel chains in dense streams.

### B-07: Dilute phase flocking or isotropic

**Claim (verbatim).** "At intermediate area fractions (ϕ0 ≈ 0.1 − 0.14), the dilute phase surrounding the streams is flocking (Movie 6)" (Sec. III, p. 4)

**Internal evidence.** Fig. 3e (φ0 ≈ 0.175) shows a sparse, disordered surrounding. The flocking surrounding at 0.1 to 0.14 rests on Movie 6, not obtained; no dilute-phase order parameter is plotted.

**Strongest reading.** At the one plotted stream state the surrounding looks disordered. This matters for the order "flocking, then condensation" (B-13).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III
- **Would settle it:** Plot polar order of the dilute phase against φ0.
- **Summary:** The flocking dilute phase is shown only in a movie that was not available.

### B-08: Different mechanism from self-propelled rods

**Claim (verbatim).** "in our simulations, electrostatic repulsion is too strong to allow for particle overlap, suggesting that a different mechanism is at play" (Sec. III, p. 4)

**Internal evidence.** g(r) vanishes at short range, so overlap is absent. The cited rod studies use soft excluded volume; the present dipolar repulsion is also a soft, finite repulsion.

**Alternatives.** Alignment plus repulsion may act alike in both cases; no simulation separates the proposed mechanism from the rod mechanism.

**Strongest reading.** The model lacks steric overlap; that the mechanism therefore differs is a hypothesis.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, VI
- **Would settle it:** Apply the same coarse-grained criterion to a soft-rod model.
- **Summary:** Absence of overlap does not show that a different mechanism acts.

### B-09: Streaming parameter identifies bands and streams

**Claim (verbatim).** "the streaming parameter reveals the presence of both traveling bands close to the flocking transition as well as streams at high self-propulsion and area fractions" (Sec. III, p. 4; Fig. 3g,h)

**Internal evidence.** Fig. 3g,h show Σ ≈ −1 for bands and positive Σ for streams. Extended Data Fig. 6 shows that the stream signal depends on the cluster cutoff: about 0.2 with rcl = 5.0 against near 0.8 with 2.7, and bands vanish with 2.7. The paper discloses this and switches cutoff at φ0 = 0.07.

**Strongest reading.** With cutoffs matched to each regime, bands and streams are told apart.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The classification separates the two states; its cutoff dependence is disclosed.

### B-10: Power-law chain lengths

**Claim (verbatim).** "the distribution of chain lengths follows a power law in the stream phase (Fig. 3i), indicating that chains do not result from equilibrium polymerization kinetics" (Sec. IV, p. 4)

**Internal evidence.** Fig. 3i is close to a straight line over about three decades (exponent −2.73, no uncertainty or fit range). Lengths reach about 2000 dimers; at a spacing near 1.6σ ≈ 5 µm that is about 10 mm, many times the box side of about 1 mm at φ0 = 0.12 (estimated from N = 10⁴ and a dimer area near 12 µm²). The connected-cluster criterion may join neighbouring or wrapping chains.

**Alternatives.** Percolation-like connected clusters also give power laws. A driven system is not at equilibrium in any case.

**Strongest reading.** Connected clusters defined by the 1.7σ cutoff have a broad, power-law-like size distribution.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3i; Extended Data Fig. 6
- **Would settle it:** State the state point, linking rule (directional or radial) and largest cluster's extent.
- **Summary:** The broad distribution is shown; the cluster lengths exceed the box scale and need checking.

### B-11: Chain shielding, many-body origin

**Claim (verbatim).** "the chains shield each other’s flanks from sideway collisions with other particles that could break them, enabling the chain to grow further" (Sec. IV, p. 4)

**Internal evidence.** A qualitative proposal. Extended Data Fig. 4 shows the aligned pair has no bound minimum, which supports that chains are not bound pairs. Chain lifetime against flanking neighbours is not measured.

**Alternatives.** Longer chains could follow simply from higher density and stronger alignment.

**Strongest reading.** Chains are not equilibrium bound states; shielding is a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** Measure chain lifetime against the number of flanking chains at fixed density.
- **Summary:** Shielding is proposed but not tested.

### B-12: State label of Extended Data Fig. 5c

**Check.** Extended Data Fig. 5c is labelled a stream at v0 = 15 µm/s and φ0 = 0.07. Fig. 3d and Movie 5 descriptions treat that region as uniform flock (Movie 5: φ0 = 0.07, v0 = 15), and Fig. 3g shows Σ ≈ 0 there. The image matches the one in Extended Data Fig. 6c, captioned φ0 = 0.12, so the label is probably wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Extended Data Fig. 5c, 6c; Fig. 3g; S5 Movie 5
- **Would settle it:** Correct the label.
- **Summary:** The label conflicts with the paper's own phase diagram and Extended Data Fig. 6c.

### B-13: Model captures the experimental streams

**Claim (verbatim).** "we develop and simulate a microscopic model of active particles that captures the emergence of streams through a flocking transition followed by phase separation into dense streams" (Introduction, p. 1)

**Internal evidence.** The model does form streams with parallel chains (Fig. 3e,g). The experiment's Movie 1 is listed at φ0 = 0.22 ± 0.01 and v0 = 8.44 ± 0.02 µm/s. At φ0 ≈ 0.17–0.22 and v0 ≈ 7.5–9 µm/s, Fig. 3g shows Σ ≈ 0 to 0.2, against cos(2 × 6.7°) ≈ 0.97 for the measured angle; the theory line starts near v0 = 12 µm/s and stops at φ0 ≈ 0.175. So at the quoted experimental point neither simulation nor theory gives streams.

**Literature.** Parameters follow [19] [C-004].

**Alternatives.** The mapping may be off: how v0 was obtained is not stated, and 8.44 µm/s is close to the mean speed of the whole field in Fig. 1h (A-05), so the free speed could be higher; the dimer area used in φ0 is not stated; Dr is assumed (B-01). A higher free speed would help only in part: read from Fig. 3g, at v0 = 15 µm/s Σ is about 0.5 at φ0 = 0.175 but below 0.1 at φ0 = 0.22. The paper discusses none of this.

**Standard practice.** Mark the experimental state points on the simulated phase diagram (P-4).

**Strongest reading.** A dipolar-dimer model with estimated parameters produces streams resembling the experimental ones, at higher speed or lower density than quoted for the experiment.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3g; S5 Movie 1; Fig. 1l
- **Would settle it:** Simulate at the measured φ0, v0 and Dr, with the area definition matched, and show whether streams form.
- **Summary:** The model produces streams, but not at the experimental density and speed the paper quotes.

## Group B summary

- Verdicts: 5 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-13
- Registry changes made in this phase: none
