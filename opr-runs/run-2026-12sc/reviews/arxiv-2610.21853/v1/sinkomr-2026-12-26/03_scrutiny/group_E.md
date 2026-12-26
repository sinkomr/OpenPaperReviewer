# Group E: Interpretation and significance

### E-01: Compatible with standard-tunneling-model defects

**Claim (verbatim).** "is consistent with positional defects described by the standard tunneling model, without excluding other microscopic origins such as magnetic spin impurities or trapped quasiparticles." (abstract)

**Internal evidence.** In the model the tunnel splitting Λ can be arbitrarily small, giving small coupling and slow phonon decay [C-001]. The statement excludes nothing and is worded that way.

**Literature.** Phonon rate ∝ Δ0², as in Eq. (1) of Ref. [45] [C-001].

**Alternatives.** Spins and quasiparticles, which the sentence keeps open.

**Standard practice.** A discriminating test (electric field, strain or magnetic field dependence), which the paper names as future work.

**Strongest reading.** As written: nothing measured rules the model out. It is not a test of it, because the model accommodates any lifetime through Λ.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A weak compatibility statement that the data do not contradict.

### E-02: Extrapolation from junction TLSs to seconds

**Claim (verbatim).** "Extrapolating to kHz coupling, we would expect intrinsic decay times in the seconds, consistent with our measurement" (pp. 4–5)

**Internal evidence.** No extrapolation law, reference coupling or arithmetic is given.

**Literature.** Ref. [45] measured 82 TLSs inside a junction barrier with splittings of a few to 45 MHz and T1 from 12 ns to over 6 µs, and fitted an average T1 ∝ S^(−1.44 ± 0.15) [C-001]. Its Fig. 3c puts the average T1 near 0.5 µs at S = 10 MHz. Taking S = 2g/2π and a generous anchor of 1 µs at S = 10 MHz, g = 8 kHz (S = 16 kHz) gives 1 µs × (625)^1.44 ≈ 11 ms, and g = 5 kHz gives about 21 ms. The ideal dipole-phonon law T1 ∝ S^(−2) gives 0.4 s and 1 s. An anchor at g = 1 MHz, a literal reading of "in the MHz", gives 1–40 ms.

**Alternatives.** Small g can also come from a weak electric field at a defect far from the junction, which does not slow phonon decay; junction and surface TLSs also differ in environment.

**Standard practice.** P-15.

**Strongest reading.** Under the ideal g⁻² law and a favourable anchor, lifetimes of order a second are possible; the cited measurements' own fitted trend gives about 10–20 ms.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5; C-001
- **Would settle it:** an explicit calculation with the law, anchor and dipole/field assumptions for the surface participation of these devices.
- **Summary:** The cited source's fitted power law gives about 10–20 ms at these couplings, not seconds.

### E-03: Coupling–lifetime scaling

**Claim (verbatim).** "While the scaling of the measured coupling and intrinsic relaxation time is consistent with tunneling positional defects" (p. 5)

**Internal evidence.** There are three objects: (g, T) = (8 kHz, 0.3 s), (6 kHz, > 2 s), (5 kHz, 4 s), from two devices and three cooldowns. T ∝ g⁻² predicts a ratio of 2.6 between the 5 and 8 kHz objects. A frequency factor raises this to between about 3.3 and 5.6, depending on whether rate ∝ g²f, g²f² or g²f³ is taken at fixed dipole field; the values give 13. The order is monotonic, but g depends on the fixed T2 (D-02) and has no uncertainty, and g also depends on dipole orientation and local field. No scaling plot or fit is shown.

**Literature.** Ref. [45] found a large spread of T1 at a given coupling even for 82 TLSs [C-001].

**Alternatives.** Chance ordering: three values fall in a given order one time in six.

**Standard practice.** P-8, P-11.

**Strongest reading.** Weaker coupling went with longer lifetime in three cases.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c legend; C-001
- **Would settle it:** g and T for many objects in one device with uncertainties.
- **Summary:** Three points with model-dependent g cannot establish a scaling.

### E-04: Orders of magnitude beyond earlier lifetimes

**Claim (verbatim).** "the measurements reported in Fig. 4c, which go orders of magnitude beyond previously reported intrinsic lifetimes" (p. 4)

**Internal evidence.** No earlier value is quoted for comparison.

**Literature.** Ref. [25] reports a lower bound of 50 ms for TLSs in a superconducting circuit [C-002]; 0.3–4 s is 6–80 times that bound. Ref. [20] reports up to 5 ms for phonon-shielded junction TLSs [C-003], 60–800 times shorter. Donor spins, which Ref. [28] places among long-lived two-level systems, reach seconds and beyond [C-008].

**Alternatives.** The comparison may mean TLSs of positional-defect type with measured (not bounded) lifetimes.

**Strongest reading.** These are, on the sources checked, the longest circuit-TLS lifetimes, by about one order of magnitude or more over the longest earlier bound.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-003; C-008
- **Would settle it:** naming the earlier values being compared.
- **Summary:** An earlier bound of at least 50 ms makes the margin smaller and less certain than stated.

### E-05: Outlive the qubit by orders of magnitude

**Check.** Lifetimes of 0.3 s to several seconds against T1 of about 100 µs are a ratio above 10³ (Fig. 4c, Table I).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Measured ratios exceed three orders of magnitude.

### E-06: Future qubits mostly coupled to long-lived TLSs

**Claim (verbatim).** "we can expect that it will be commonplace for future higher quality qubits to be mostly coupled to long-lived TLSs." (p. 5)

**Internal evidence.** The argument is that the number of TLSs is skewed to small Λ. Loss is weighted by g² ∝ Λ², however: with a density ∝ 1/Λ, the count weights ∫dΛ/Λ while the summed loss weights ∫Λ dΛ, which the largest couplings dominate. A qubit is mostly coupled to weak TLSs only where no stronger one is near in frequency, which needs a density estimate that is not given.

**Literature.** Ref. [46] models how better qubits make more long-lived TLSs visible, which is a related but different statement [C-007].

**Alternatives.** Loss may stay dominated by stronger defects or non-TLS channels.

**Strongest reading.** Long-lived TLSs may matter more as qubits improve.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** a quantitative estimate from a TLS density and coupling distribution.
- **Summary:** A number skew toward weak coupling does not show loss will be dominated by it.

### E-07: Two orders of magnitude per order

**Claim (verbatim).** "In this scenario, each order of magnitude increase in qubit lifetimes unlocks two orders of magnitude higher coherence in the TLS subspace." (p. 5)

**Internal evidence.** No derivation. It would follow from a visibility threshold g ∝ 1/T1 together with T_TLS ∝ g⁻². Neither assumption is stated or shown, and "coherence" is not measured.

**Literature.** None.

**Alternatives.** A threshold g ∝ T1^(−1/2) gives one order, not two.

**Strongest reading.** A heuristic under unstated assumptions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** writing out the assumptions and derivation.
- **Summary:** Asserted without derivation or stated assumptions.

### E-08: Sensitive probe and route to control

**Check.** The kHz-coupled, seconds-lived objects were found, pumped and read with a qubit (Figs. 2–4), which supports the probe statement; "open a route" is prospective.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The detection and pumping shown support it.

### E-09: Near strong coupling

**Check.** g/2π of 6–8 kHz is 4e4–5e4 s⁻¹, against Γ2 of 2e4–7e4 s⁻¹ for T2 = 15–50 µs, so the ratio is within a factor of about 2 of one. The measured 0.1 MHz linewidth (D-05) would have to be reduced first.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** g and Γ2 are of the same order.

## Group E summary

- Verdicts: 4 Supported, 1 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
