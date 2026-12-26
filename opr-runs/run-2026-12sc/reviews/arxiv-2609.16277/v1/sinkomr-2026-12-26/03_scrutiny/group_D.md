# 03 Scrutiny, group D: Mechanism and conclusions

### D-01: Within the 0.5 T field grid the onset in Fig. 4 is the same for all cu

**Check.** Fig. 4: onset near 4.5 T (1.7 K) for 0.75-190 µA and near 3 T (4.2 K) for 19-500 µA. Resolution is set by the 0.5 T grid and an unstated criterion. Calling it a depinning field is judged in C-02.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5
- **Summary:** Within the 0.5 T field grid the onset in Fig. 4 is the same for all currents.

### D-02: An onset independent of current is what an ohmic, field-driven resisti

**Claim (verbatim).** "which is possible only with a strong influence of the magnetic field on the root cause of intrinsic pinning, namely, on the strength of the coupling between individual vortices in the Josephson lattice." (Conclusions; Sec. 4, p. 12)

**Internal evidence.** There is finite resistance at the smallest current (B-03), and above 6 T it depends only weakly on current (it varies more near the onset, 0.5 to 2.6 Ω at 5 T). An onset field that does not move with current needs no special mechanism: the paper's own creep formula, Eq. (4), does not contain j.

**Literature.** The cited works describe the Josephson lattice, not this inference.

**Alternatives.** Thermally activated resistance; field suppression of superconductivity. Neither is excluded, so "possible only" does not follow.

**Standard practice.** Exclude alternatives by measurement (P-9, P-10).

**Strongest reading.** The onset field does not measurably shift with current.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4, Eq. (4)
- **Would settle it:** Temperature and angle dependence of the onset, with Ux contacts.
- **Summary:** A current-independent onset is also expected of an ordinary field-driven resistive transition, which is not excluded; no vortex-coupling effect is measured.

### D-03: The arithmetic gives 50.8 T

**Check.** Φ0/(2π × 18 × (0.6 nm)²) = 50.8 T. The definition matches ref. [30] [C-009]. No source is given for γ = 18, and Bcr scales as 1/γ (note).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 13; C-009
- **Summary:** The arithmetic gives 50.8 T; γ = 18 is taken without a source.

### D-04: At 0.1 Bcr the lattice is dilute by the paper's own criterion, and not

**Claim (verbatim).** "we see empirically that already at Bc ≈ 0.1 Bcr the density of the vortex lattice is large enough to overcome the internal barriers created by the superconducting CuO2 layers." (Sec. 4, p. 13)

**Internal evidence.** At 5 T the in-plane spacing with every interlayer gap occupied is Φ0/(B d) = 690 nm, against λJ = γd = 11 nm. The paper states that cores are well separated for B ≪ Bcr.

**Literature.** Ref. [30] places the dense lattice at B above Bcr [C-009].

**Alternatives.** The onset may be a loss of superconducting coherence unrelated to lattice density.

**Standard practice.** A model giving the barrier against field.

**Strongest reading.** The onset occurs at about 0.1 Bcr.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 13; C-009
- **Would settle it:** A calculation of the depinning barrier in the dilute regime compared with Bc(T).
- **Summary:** At 0.1 Bcr the lattice is dilute by the paper's own criterion, and nothing measures density-driven barrier crossing.

### D-05: The data do not isolate intrinsic pinning

**Claim (verbatim).** "for electron-doped HTSC Nd2-xCexCuO4, experimental confirmation of the theoretically predicted effect of intrinsic pinning of Josephson vortices was obtained" (Conclusions)

**Internal evidence.** Rests on C-02 (indirect channel), B-03 (no threshold) and A-02 (no alignment or angle test). Zero voltage below 3-5 T is equally expected for a superconductor below its resistive transition.

**Literature.** Intrinsic pinning itself is established in YBa2Cu3O7 by angle-resolved transport [C-005]. The group's earlier paper already discussed this orientation in these terms [C-003].

**Alternatives.** Any mechanism that keeps the film superconducting at low field.

**Standard practice.** A sharp angular feature at B ∥ ab (P-24).

**Strongest reading.** The film shows zero transverse voltage up to 3-5 T in the nominal B ∥ ab geometry.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-02
- **Basis:** paper: Fig. 1, Figs. 3, 4; C-003; C-005
- **Would settle it:** Angle dependence of Ux about B ∥ ab.
- **Summary:** The data do not isolate intrinsic pinning: only an indirect voltage component for c-directed motion, no angle dependence, no depinning threshold.

## Group D summary

- Verdicts: 2 Supported, 0 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
