# Group D: interpretation

### D-01: Sign change needs more than one phase

**Claim (verbatim).** "the interplay between the para- and diamagnetic high-field behavior for different angles is impossible for materials with single magnetic phase." (Sec. III, p. 3; Sec. IV)

**Internal evidence.** The argument given is that the fixed coils make magnetization follow the field. That fixes the measurement direction, not the sign of χ.

**Literature.** None relied on.

**Alternatives.** Derivation: the susceptibility of one material is a sum of contributions (core and orbital diamagnetism, Pauli, Van Vleck, antiferromagnetic spin response). The anisotropic paramagnetic terms can exceed the diamagnetic ones along one principal axis and not along another, giving principal χ of opposite sign in one phase. Thermodynamic stability requires only χ > −1/4π (cgs). A mount background does the same to the total signal.

**Standard practice.** Not applicable.

**Strongest reading.** A sign change with angle needs a negative contribution along some directions; it need not be a second phase in the sample.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. III (argument as stated)
- **Would settle it:** Nothing experimental: the impossibility statement needs a proof, and single-phase anisotropy is a counterexample.
- **Summary:** One phase can have principal susceptibilities of opposite sign, and a mount background can too.

### D-02: Several magnetic phases

**Claim (verbatim).** "We demonstrate, that the interplay between the positive and the negative M (H) slopes originates from several magnetic phases in CrSb." (Abstract; Sec. V)

**Internal evidence.** The inference rests on D-01. No measurement identifies a second phase.

**Literature.** Published CrSb crystals have linear M(H) with positive χ for both field directions [C-005][C-006]. For 1.39 mg at 15 kOe, χ⊥ = 2.2–6.1×10⁻⁴ emu/mol/Oe gives about +27 to +73 µemu, and χ∥ ≈ 4×10⁻⁵ about +5 µemu. The measured M(α) minima near −34 µemu (offset removed, 100 K) lie about 40 µemu below anything bulk CrSb gives.

**Alternatives.** A negative background from holder and grease of the size the group reported for MnTe [C-003], scaled by mass, would close this gap (A-02). Their GeTe readings [C-002] suggest at most about 12 µemu for a small flake, which would not. Which applies to these mountings is unknown. The 2.75 mg data (+21 to +84 µemu) are already compatible with published CrSb.

**Standard practice.** Background measurement and absolute comparison (P-10, P-12).

**Strongest reading.** The total signal contains a negative contribution, not shown to be in the sample.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec. III–IV; C-002; C-003; C-005
- **Would settle it:** Repeat on a SQUID with a measured holder background and on more than one crystal.
- **Summary:** No second phase is identified, and no measurement excludes the mount as the source of the negative term.

### D-03: Minima as full compensation

**Claim (verbatim).** "M (α) minima correspond to the directions of full spin compensation, while M (α) maxima are due to the non-compensated spins" (Sec. IV, p. 5; Abstract)

**Internal evidence.** No spontaneous moment turns with M(α) apart from the 0.7 µemu of B-11; the modulation is proportional to field (Fig. 4).

**Literature.** The CrSb magnetic point group does not allow ferromagnetism [C-005]; neutron and magnetometry data find a compensated c-axis structure with no spontaneous moment [C-007]. The cited MnTe work concerns moments in the basal plane [C-004], a configuration in which weak ferromagnetism is allowed, unlike CrSb [C-005].

**Alternatives.** Ordinary susceptibility anisotropy of a collinear antiferromagnet (χ∥ < χ⊥), which is linear in H, π periodic and positive in every direction [C-005]. The measured peak-to-peak value (about 62 µemu for 1.39 mg) is inside the range published crystals allow (about 22–68 µemu when c lies in the rotation plane) [C-005][C-006].

**Standard practice.** Orient the crystal and compare with χ∥ and χ⊥ (P-13).

**Strongest reading.** The authors can reply that 'non-compensated spins' means the moment the field induces, larger at maxima than at minima (Figs. 2a, 3a, 4a; Sec. IV). In that sense the claim holds for the bulk: M(α) is a field-induced twofold anisotropy of about the size expected for CrSb. Exact compensation at the minima, and anything specific to altermagnetism, are not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, Figs. 2a, 4a; C-005; C-006; C-007
- **Would settle it:** Oriented-crystal M(α) compared with the known χ∥ and χ⊥, and a spontaneous-moment test along each axis.
- **Summary:** The twofold modulation can be a field-induced bulk anisotropy; exact compensation at minima and an altermagnetic origin are not shown.

### D-04: Surface states cause the negative slope

**Claim (verbatim).** "current-carrying topological surface states are responsible for the diamagnetic-like M (H) negative slope" (Abstract; Sec. IV, V)

**Internal evidence.** No calculation, no surface-sensitive measurement, no controlled variation of surface area or treatment.

**Literature.** Refs. 40–42 do not report a diamagnetic response of topological surface states (E-04). ARPES establishes surface Fermi arcs [C-008], not a magnetization.

**Alternatives.** Calculation (mine), order of magnitude: 2D Landau diamagnetism gives χ = −e²/(12π m) ≈ −7×10⁻¹⁰ J T⁻² per m² per spin-degenerate free-electron-mass band. A 1.39 mg crystal (0.20 mm³) has about 2×10⁻⁶ m² of surface, so at 1.5 T the moment is about 2×10⁻¹⁵ A m² = 2×10⁻¹² emu. The negative part to be explained is about 3×10⁻⁵ emu, 10⁷ times more. For a Dirac-like band tuned to the node, χ ≈ −e²v²/(24π k T) with v = 5×10⁵ m/s at 100 K gives about −6×10⁻⁸ J T⁻² m⁻² and about 2×10⁻¹⁰ emu, still 10⁵ short; 100 such cones would still be 10³ short. The estimate assumes a smooth geometric surface; a roughness factor of 10 does not close the gap. Holder and grease [C-003] and bulk diamagnetic contributions are the ordinary alternatives.

**Standard practice.** Background subtraction, area scaling over a series of samples, surface modification (P-6, P-9).

**Strongest reading.** The paper shows a negative slope in one mounting and offers surface states as a conjecture.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. IV; C-003
- **Would settle it:** Measured background, then the negative term against surface area on a series of crystals cleaved or powdered from one piece.
- **Summary:** No test of the surface origin; an estimate puts surface orbital moments at least 10⁵ too small.

### D-05: Surface spin polarization causes the hysteresis

**Claim (verbatim).** "Due to the spin-momentum locking, topological surface states are spin-polarized, which is responsible for the low-field hysteresis." (Abstract; Sec. IV, V)

**Internal evidence.** No mechanism linking spin-momentum locking to hysteresis in equilibrium is given. The loop step does not grow with crystal size.

**Literature.** Ref. 37 proposes a ferroelectric coupling mechanism specific to GeTe for its inverted loops [C-002]; it does not transfer to centrosymmetric, metallic CrSb. Spin-momentum locking alone gives no net equilibrium magnetization.

**Alternatives.** Instrumental or mount contribution, or a minor magnetic phase (B-12).

**Standard practice.** Empty-mount loops; surface modification (P-3, P-6).

**Strongest reading.** A small inverted loop step is measured.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. IV; C-002
- **Would settle it:** The empty-mount loop, then dependence of the step on surface area.
- **Summary:** No evidence ties the loop to surface states, and similar loops appear in the group's GeTe data.

### D-06: Both magnetizations demonstrated

**Claim (verbatim).** "Thus, we experimentally demonstrate both the altermagnetic bulk and the topological surface magnetizations for the altermagnetic candidate CrSb." (Abstract; Sec. V)

**Internal evidence.** Neither part is isolated by a measurement.

**Literature.** See D-03 and D-04.

**Alternatives.** Susceptibility anisotropy of antiferromagnetic CrSb plus an unmeasured mount background.

**Standard practice.** P-6.

**Strongest reading.** Angle-dependent raw magnetometry with a twofold modulation and sign change for one of two crystals.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. IV, V; C-003; C-005
- **Would settle it:** The controls listed under D-02 and D-04.
- **Summary:** The data do not isolate either an altermagnetic bulk or a topological surface magnetization.

### D-07: Stronger effect in the smaller sample

**Claim (verbatim).** "The effect is mostly pronounced for the smaller samples with higher surface to bulk ratio, see Figs. 2 and 5." (Sec. IV (i), p. 5)

**Internal evidence.** Two crystals. For equal shape, surface-to-volume differs by (2.75/1.39)^(1/3) = 1.26. A surface moment grows with area, so the larger crystal should carry 1.6 times the negative moment; instead it shows no negative slope at all. The loop step and the 2α amplitude are about the same for both.

**Literature.** None needed.

**Alternatives.** A fixed or mount-dependent background is a larger fraction of a smaller sample's signal.

**Standard practice.** A series of masses with measured background (P-9).

**Strongest reading.** The negative slope is seen for one of two mounted crystals.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2, 5
- **Would settle it:** Negative term against area for five or more pieces, background subtracted.
- **Summary:** Two crystals cannot show surface scaling, and a background gives the same trend.

### D-08: Orientation independence points to the surface

**Claim (verbatim).** "Since the diamagnetic response originates from the sample surface, it can be observed for any sample orientation" (Sec. IV (ii), p. 5)

**Internal evidence.** Only two mount positions, of unstated crystal orientation.

**Literature.** None needed.

**Alternatives.** An isotropic holder and grease diamagnetism appears at every orientation by construction (the paper itself calls it isotropic, A-02).

**Standard practice.** Background measurement (P-10).

**Strongest reading.** A negative term is present in both mount positions of one crystal.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II, Sec. IV
- **Would settle it:** Empty-mount measurement in both positions.
- **Summary:** Orientation independence is equally the signature of the mount background.

## Group D summary

- Verdicts: 0 Supported, 1 Partially Supported, 7 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
