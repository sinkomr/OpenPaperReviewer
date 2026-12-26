# Group F: energetics

### F-01: Demagnetizing energy favours caps

**Claim (verbatim).** "Depth-resolved energetic analysis shows that demagnetizing fields favor Néel-cap expansion" (Abstract)

**Internal evidence.** Fig. 7(c) shows lower surface demagnetizing wall energy for III/I pathways. It is evaluated 4 ns after nucleation, but Fig. 6(e,f) show every II→III→I conversion completed by 3 ns. The red and blue profiles are therefore those of finished Type-I bubbles. Sec. IV.E says the snapshot does not give a barrier, yet reads it as the tendency that favours conversion. Profiles are wall totals, apparently not normalized by wall length, and the reference of the 'differences' is not stated.

**Literature.** That Néel caps lower magnetostatic energy is established [C-001] and is the expected physics.

**Alternatives.** The energy contrast may be the result of the final state.

**Standard practice.** Energies along each trajectory before the outcome is decided, or minimum-energy paths.

**Strongest reading.** Capped states have lower surface demagnetizing energy, consistent with the established role of flux closure.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7c; Fig. 6e; C-001
- **Would settle it:** Time-resolved layer energies from nucleation to branching, per unit wall length, or NEB paths.
- **Summary:** The snapshot shows capped end states have lower surface demag energy, not what drives the change.

### F-02: Zeeman coupling stabilizes or reverses

**Claim (verbatim).** "while coupling between Bloch lines and the tilted Zeeman field can stabilize the trivial core or reverse the transition." (Abstract)

**Internal evidence.** Fig. 7(a) shows lower Zeeman wall energy for bubbles that keep or recover Bloch lines, measured at 4 ns, after many outcomes are set. No run varies the in-plane field (0° tilt or other angles), which is the direct control. At mid-plane the groups also differ by a comparable amount in demagnetizing energy (about 0.16) and by more in exchange (about 0.85), against about 0.23 for Zeeman (10^-19 J, read ±0.05).

**Literature.** In Fe/Gd, the in-plane field history selects bubbles or skyrmions [C-009], which supports an important role of the in-plane field.

**Alternatives.** Rotation may be set by the local demagnetizing field or gyrotropic dynamics.

**Standard practice.** Tilt-angle sweep in simulation.

**Strongest reading.** Bloch-line orientation relative to the in-plane field correlates with retained Type-II structure; literature supports a role for the field.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a; Fig. 6e
- **Would settle it:** Repeat runs at several tilt angles, including zero, and compare branching ratios.
- **Summary:** Favourably aligned states have lower Zeeman energy; causal role is not tested.

### F-03: Order of events sets topology

**Claim (verbatim).** "If the demagnetizing-energy gain dominates before the Bloch lines reorient, the Bloch lines collapse and the bubble becomes a Type-I dipole skyrmion." (Sec. IV.E, p. 9)

**Internal evidence.** No rates of cap expansion and rotation are compared and no parameter is varied. α = 1 overdamps the precession that moves Bloch lines; its stated justification (fast dynamics against a slow field) does not fix damping. At mid-plane the three plotted terms sum to about 1.55 for Type-I against 0.62 for persistent Type-II (10^-19 J, ±0.1), so a net gain for the Type-I route is not visible in Fig. 7. These are wall totals with an unstated reference and without anisotropy, so the sum is indicative only.

**Literature.** Je et al. find outcome depends on in-plane field history [C-009], not tested here as a rate.

**Alternatives.** The outcome may be set by the pinch-off geometry, neighbours or damping.

**Standard practice.** Damping sweep and energy-versus-time per trajectory.

**Strongest reading.** Two outcomes exist and their Bloch lines behave differently (Fig. 6e).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III.C; Fig. 7; C-009
- **Would settle it:** Branching ratios versus α and tilt, with total energy along trajectories.
- **Summary:** A kinetic race is asserted from one damping value and a post-outcome energy snapshot.

### F-04: Exchange peaks at partial Bloch lines

**Check.** Fig. 7(b) shows the peaks; Bloch points carry high exchange energy that is finite only through discretization [C-009], so peak heights will depend on the 3.2 nm mesh.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7b; C-009
- **Summary:** Peaks near z ≈ 15 and 62 nm are visible in Fig. 7(b).

## Group F summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
