# Group D: Simulations and mechanism

### D-01: Trailing-edge current is suppressed at strong field

**Check.** Figs. 4b, c and S24, S25 show the simulated current becoming confined to earlier times as A0 grows; at A0 = 10 (41.9 MV/cm) it has essentially stopped by the pulse center, while at A0 = 6 (25.1 MV/cm) it still continues to about +200 fs with reduced amplitude. Sizes 12–16 sites agree (Fig. S22).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4, S22, S24, S25
- **Summary:** Progressive suppression in the model is shown, weak at 25 MV/cm and complete at 42 MV/cm.

### D-02: Emission needs overlap with the ground state

**Claim (verbatim).** "sustained emission requires the evolving wavefunction |ψ(t)⟩ to retain its overlap with the Mott-insulating state |ψ0⟩ … and it ceases once this mutual coherence is lost, even if a dense carrier population persists." (p.5)

**Internal evidence.** Fig. S25c and 4c fit this. In Fig. 4b the fidelity is near 0.1–0.3 after the pulse center while a large current persists, so the relation is not a sharp switch.

**Literature.** Silva et al. find that emission relies on coherence with the insulating state and falls as that state is destroyed [C-002].

**Strongest reading.** Emission weakens as ground-state weight is depleted and ends when it is essentially gone.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4b, 4c; C-002
- **Would settle it:** Current from the interference term alone, plotted against the total.
- **Summary:** Holds at near-zero fidelity; at partial fidelity emission continues.

### D-03: Data and simulations support trailing-edge gating

**Claim (verbatim).** "Concurrent transient reflectivity measurements and time-dependent exact-diagonalization simulations of a driven Hubbard model support a many-body temporal gating mechanism that suppresses light emission on the trailing edge of the pulse" (abstract)

**Internal evidence.** The reflectivity shows carriers in the field range where shifts appear (C-01). It does not time the harmonic emission: nothing measured locates emission relative to the pulse envelope. The ED does show suppression (D-01), but at what field matters. The model's field follows from the Peierls phase: 12.6 MV/cm is A0 = 3, so E = A0 ħΩ/(ea) is the field acting on the chain. SI 10 and 13 give the internal field as 0.55 × vacuum. The experiment's vacuum range up to 45 MV/cm is therefore up to about 25 MV/cm internal (A0 ≈ 6); Fig. 4c (41.9) would need about 76 MV/cm in vacuum, above the stated damage threshold. The shift onset (16 MV/cm vacuum) is 8.8 internal (A0 ≈ 2), and at 30 MV/cm vacuum (16.5 internal, A0 ≈ 4), where HH19 is already shifted by about 0.2 eV, the simulated fidelity recovers to 0.9 and current continues after the pulse (Fig. S25a; SI 16.4). At A0 = 6 current and trailing-edge emission persist at reduced level (Figs. 4b, S24). The doublon increase at A0 = 6 (about 0.1) matching the measured nc at 43.3 MV/cm supports this reading of the fields. The paper does not state which field the simulation labels refer to. Also, Ω = 0.273 th (Figs. S22, S24) implies th ≈ 0.6 eV, twice the value of SI 17 at the same U/th, so the simulated gap is probably well above the measured one (this review's inference); quantitative field matching is then uncertain either way.

**Literature.** Silva et al. [C-002] and Ikeda et al. [C-001] both find earlier or truncated emission in strongly driven Mott insulators in calculations; neither measures it.

**Alternatives.** The carriers seen in reflectivity would also drive free-carrier phase modulation (B-01).

**Standard practice.** Matched internal fields (P-20); an independent measurement of emission timing, such as two-color or spectral-phase spectroscopy (P-11).

**Strongest reading.** A Hubbard chain predicts trailing-edge suppression at the top of and above the experimental field range, and the experiment confirms photocarriers are created.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, S25, SI 10, 13, 16.4; C-001; C-002
- **Would settle it:** ED at internal fields of 9–17 MV/cm showing gating, or a time-resolved measurement of the harmonic emission relative to the drive envelope.
- **Summary:** Gating is simulated mainly at fields above those matched to the experiment and is not measured.

### D-04: The gating is what blueshifts the harmonics

**Claim (verbatim).** "thereby blueshifting radiated harmonics in the frequency domain." (abstract)

**Internal evidence.** The step from truncated emission to a shifted line is made by argument: the standard rising-edge phase (Eq. S20) plus schematics (Figs. 5, S4). No spectrum from the ED shows any harmonic moving: the only ED spectra (Fig. S22b, A0 = 9) are a dense structure without identifiable low odd orders, and no shift is extracted anywhere. The SBE calculation with an imposed excitation-induced dephasing does produce blueshifts, but at 10000 and 6500 nm (Fig. S33), with a gate put in by hand. No simulated shift is compared in size or order dependence with Fig. 1d.

**Literature.** Ionization gating blueshifts gas harmonics [C-005], [C-006]. But a calculated shift of the emission window to earlier times does not guarantee a blueshift: Ikeda et al.'s calculation shows the radiation weight moving earlier while the harmonics redshift through gap reduction [C-001].

**Alternatives.** Free-carrier phase modulation of the drive (B-01), with the same field onset and temperature insensitivity, and also stronger at longer wavelength. The paper does not test between them.

**Standard practice.** A tier-3 causal claim needs the calculated spectra to show the effect at matched fields (P-10, P-18).

**Strongest reading.** If emission is gated to the rising edge and competing redshifts are smaller, a blueshift follows; a phenomenological model reproduces this qualitatively. That this is the origin in Sr2CuO3 is a hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03, B-02
- **Basis:** paper: Figs. S22b, S33, 5, S4; C-001; C-005; C-006
- **Would settle it:** Harmonic centroids computed from ED or a comparable many-body method at matched internal fields, compared with Fig. 1d; falsified if they do not move blue by the order of 0.1 eV.
- **Summary:** A plausible hypothesis: no many-body calculation shows the blueshift and an alternative is open.

### D-05: Nonadiabatic phase gives blue on the rise and red on the fall

**Check.** This is the established intensity-dependent harmonic phase [C-007], whose rising-edge blueshift has been observed in gases [C-005]; Eq. S20 is consistent with it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-005; C-007
- **Summary:** Established strong-field result, correctly stated.

### D-06: Gating is generic to Mott systems

**Claim (verbatim).** "nonadiabatic gating is a generic property of strongly correlated Mott systems rather than a feature contingent on the specific range of the interaction strength." (SI 16.5)

**Internal evidence.** Figs. S26 and S27 show truncated currents with V = 0 and on a 4×4 cluster with a shorter pulse, both at U = 8th. No spectra, fidelity, or other U values are shown.

**Strongest reading.** Current truncation at U = 8th does not require V and also appears in a small 2D cluster.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. S26, S27
- **Would settle it:** A scan over U/th and larger 2D clusters.
- **Summary:** Shown for currents at one U; "generic" goes further.

### D-07: Order dependence from excursion times

**Claim (verbatim).** "The increase of the blueshift with harmonic order (Figs. 1d and 3) can be understood qualitatively from the excursion times of doublon–holon pairs." (SI 15.2)

**Internal evidence.** Fig. S21 is a schematic. No trajectory or phase calculation gives the order dependence. Orders 5–9 lie below the ≈1.5 eV gap, where an interband recombination picture does not directly apply.

**Literature.** Hatch et al. report short-trajectory chirp for above-gap harmonics in a different one-dimensional cuprate [C-008].

**Strongest reading.** A plausible qualitative account for above-gap orders.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S21; C-008
- **Would settle it:** Computed θ(I) for each order.
- **Summary:** Illustrated, not calculated, and not applicable to sub-gap orders as drawn.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-04
- Registry changes made in this phase: none
