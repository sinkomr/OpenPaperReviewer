# Scrutiny, group B: Magnetization

### B-01: Hysteresis at 2 K

**Check.** The Fig. 2d inset shows open loops with remanence about 0.25 (c) and 0.09 (ab) uB/f.u., as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Summary:** Hysteresis at 2 K is visible for both directions.

### B-02: Ferromagnetic ground state

**Claim (verbatim).** "field-grown MnBi₂Te₄ exhibits a ferromagnetic (FM) ground state with a Curie temperature of ~12.5 K" (Abstract; Conclusions)

**Internal evidence.** dchi/dT has an extremum at 12.5 K and M(H) is hysteretic at 2 and 10 K. But C = 0.633 emu K/mol is 14% of the 4.38 expected for Mn2+ (S = 5/2), and M at 14 T is about 0.65 uB/f.u. Cp shows no anomaly at 12.5 K.

**Literature.** Antiferromagnetic MnBi2Te4 reaches about 3.9 uB/f.u. by 8 T [C-001]. The field-grown torque features (about 3-4 and 8-10 T) are close to the antiferromagnet's 3.7, 8.1 and 10.9 T [C-001]. Mn-doped Bi2Te3 (x up to 0.09) is a p-type, c-axis ferromagnet with TC up to about 12 K and 1.5 uB/Mn [C-002].

**Alternatives.** (1) A minority ferromagnetic phase in a crystal of different bulk composition. The (00l) pattern (Fig. 1b) shows, at the plotted scale, no separate Bi2Te3-type or MnBi8Te13-type series, and dilute Mn-doped Bi2Te3 as reported would give only about 0.17 uB per MnBi2Te4 mass [C-002], so neither named relative [C-002, C-011] accounts for the whole signal; a minority contribution is not excluded. (2) Defect-driven uncompensated moment in an antiferromagnet: not excluded. (3) A true FM phase of stoichiometric MnBi2Te4: needs composition and a moment near 4-5 uB.

**Standard practice.** P-8, P-9, P-3, P-7: composition, moment accounting, replication. Neutron diffraction or XMCD would be usual for a claimed new ground state.

**Strongest reading.** The crystals carry a weak, soft ferromagnetic component ordering near 12 K, mostly along c; the field-grown torque trace also has a low-field step absent in the zero-field one (Fig. 4a-c). Neither shows that this is the ground state of the compound.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Table I; paper: Fig. 2d; paper: Fig. 4; C-001; C-002
- **Would settle it:** Composition plus neutron diffraction on the same crystals; a moment near the full Mn value would support the claim.
- **Summary:** A weak ferromagnetic signal near 12 K is shown; that it is the ground state of MnBi2Te4 is not.

### B-03: Four-fold confirmation

**Claim (verbatim).** "confirmed by magnetization, magnetic torque, electrical resistivity, and specific heat measurements" (Abstract)

**Internal evidence.** Resistivity has a kink near 11-12 K (Fig. 3a inset). The paper states Cp shows no anomaly at TC (p.9), though it reports a broad slope change in Cp/T vs T^2. Torque, at 0.4 K only, shows a low-field step absent in the zero-field crystal (Fig. 4a-c) but cannot give TC.

**Literature.** The torque characteristic fields otherwise resemble antiferromagnetic MnBi2Te4 [C-001].

**Alternatives.** A magnetic minority or disordered phase would give the same magnetization and a weak transport kink.

**Standard practice.** P-5: an independent confirmation needs a probe that tells ferromagnetism apart from these.

**Strongest reading.** Magnetization and resistivity register a magnetic change near 12 K, and torque registers a small net moment at 0.4 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2g; paper: Fig. 3a; paper: Fig. 4; C-001
- **Would settle it:** Temperature-dependent torque and in-field Cp on the same crystal.
- **Summary:** Magnetization and resistivity show an anomaly near 12 K; torque and specific heat do not confirm a ferromagnetic ground state.

### B-04: Curie-Weiss fit

**Check.** Reading Fig. 2b at 300 K (1/(chi - chi0) about 450) returns C about 0.64, matching Table I. The fitted chi0 = -7.1e-4 emu/mol Oe is large and negative and is not discussed; no uncertainties are given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; paper: Table I
- **Summary:** Fit lines follow the data and positive theta follows from the fit.

### B-05: Low-spin Mn

**Claim (verbatim).** "suggests that the total spin S ½ for Mn, i.e., in a state with a low spin for field-grown MnBi2Te4" (p.8)

**Internal evidence.** mu_eff = sqrt(8*0.633) = 2.25 uB; spin-only S = 1/2 gives 1.73 uB, S = 5/2 gives 5.92 uB. The same data divide by an assumed one Mn per formula unit. Paramagnetic (14%) and 14 T (about 17% of 3.9 uB) deficits are similar. The paper also offers defects changing the Mn valence (p.9).

**Literature.** Lai et al. find 4.6 uB/f.u. at 60 T with stoichiometry checked [C-001].

**Alternatives.** Only about one seventh of the assumed Mn being present and high-spin explains both deficits; a wrong sample mass would also; neither is excluded.

**Standard practice.** P-8, P-9.

**Strongest reading.** The measured susceptibility per assumed formula unit is about seven times smaller than for S = 5/2.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I; paper: Fig. 2d
- **Would settle it:** Composition, plus Mn X-ray absorption for valence and spin state.
- **Summary:** A reduced moment per formula unit is not evidence of low-spin Mn without knowing the Mn content.

### B-06: Field lifts orbital degeneracy

**Claim (verbatim).** "the presence of the magnetic field during the growth of MnBi2Te4 lifts the degenercy between the t2g and eg orbitals" (p.8)

**Internal evidence.** The same passage says the crystal-field splitting 'does not compete with Hund's coupling' and that it is difficult to reach low spin. Reviewer's estimate: g*uB*S*B = 2 x 0.0579 meV/T x 5/2 x 9 T = 2.6 meV, against kT = 84 meV at 973 K and eV-scale Hund exchange (textbook scale).

**Literature.** No source is cited.

**Alternatives.** Defects or missing Mn (which the paper raises) need no field-induced orbital effect.

**Standard practice.** P-5.

**Strongest reading.** The passage is a suggested mechanism that the next paragraph itself doubts; no data or calculation shows a field-induced orbital change.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.8-9
- **Would settle it:** A calculated mechanism with energies, after composition is known.
- **Summary:** Asserted without data or calculation; the field energy is very small and the paper itself doubts a low-spin route.

### B-07: Up-down-up compensated state

**Claim (verbatim).** "suggests the compensated ferromagnetism with the up-down-up configuration" (p.9; Conclusions)

**Internal evidence.** Up-down-up layers give one third of the layer moment: 1.7 uB/f.u. for S = 5/2, or 0.33 uB/f.u. for the paper's suggested S = 1/2. Neither is the 0.65 observed. M is almost the same for H along c and ab and has no step to 14 T.

**Literature.** Antiferromagnetic MnBi2Te4 shows a spin-flop step near 3.7 T [C-001]; Fig. 2d shows none.

**Alternatives.** Dilute or minority-phase moments saturating gradually give the same curve; not excluded.

**Standard practice.** P-9.

**Strongest reading.** The high-field moment is about 0.65 uB per assumed formula unit, nearly isotropic.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2d; C-001
- **Would settle it:** Neutron diffraction; magnetization to 60 T with composition.
- **Summary:** An up-down-up stack gives about 1.7 (S = 5/2) or 0.33 (S = 1/2) uB/f.u., not 0.65, and no field-induced step is seen.

### B-08: Easy axis

**Check.** chi_c is about twice chi_ab at 2 K and remanence is larger along c. The difference disappears by high field, so the anisotropy is weak; it describes whatever phase gives the signal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; paper: Fig. 2d
- **Summary:** Larger low-field susceptibility and remanence along c.

### B-09: 8.694 meV

**Claim (verbatim).** "the energy difference between the A-type AFM state and the compensated FM state for MnBi2Te4 is only 8.694 meV" (Introduction, p.3)

**Internal evidence.** Stated with four digits; no calculation is shown here.

**Literature.** The abstract of [28] mentions nearly degenerate ground states but not this number [C-003].

**Alternatives.** Not applicable.

**Standard practice.** P-6.

**Strongest reading.** [28] reports near-degenerate ground states.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-003
- **Would settle it:** The full text of [28].
- **Summary:** The cited paper could not be read beyond its abstract.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 4 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
