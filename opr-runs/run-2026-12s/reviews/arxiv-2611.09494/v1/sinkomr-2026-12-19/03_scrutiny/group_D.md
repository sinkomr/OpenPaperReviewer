# Group D: DFT+U calculations and comparison with experiment

Recomputed by the reviewer from Table 2 (calculations (c)): µeff = g√(S(S+1)) with g = 2.2 and S = m/2. Ni alone: m = 1.10, 1.15, 1.10, 1.01 gives 2.03, 2.09, 2.03, 1.92 µB (Table 2: 2.03, 2.10, 2.04, 1.92). NiS6: m = 1.41, 1.48, 1.40, 1.30 gives 2.41, 2.50, 2.40, 2.28 µB (Table 2: 2.41, 2.50, 2.40, 2.28). The Pauli term µB²N(EF) = 8.6×10⁻⁴¹ erg G⁻² × N(EF) with N(EF) in states erg⁻¹ mol⁻¹ gives 0.45×10⁻⁴ (1.4 eV⁻¹ Nb⁻¹) and 0.32×10⁻⁴ (1.0 eV⁻¹ Nb⁻¹) emu mol⁻¹ Oe⁻¹, as in the paper. All agree.

### D-01: Ni state insensitive to x

**Claim (verbatim).** "The electronic state of the Ni ion is remarkably insensitive to the Ni concentration (Table 2)." (Sec. III.D, p. 9)

**Internal evidence.** Table 2: Ni 3d occupancy 8.66–8.77, empty minority 3d 1.12–1.25, Ni spin polarization 1.01–1.15 µB, S polarization 0.29–0.33 µB across x = 1/9, 1/4, 1/3, 1/2; the variation is ≤ 10 %. The scope is stated in the abstract: "calculations for ordered Ni arrangements". All calculations use one U (7.0 eV), ferromagnetic in-plane/antiferromagnetic interlayer coupling and Löwdin projection. No variation of U, no other magnetic configuration and no disordered arrangement is shown; the result is therefore a statement about this model.

**Literature.** U = 7.0 eV is stated to be close to the linear-response value 7.7 eV [51–53]; the same code, functional and U are used in the companion paper [C-001].

**Alternatives.** The insensitivity may reflect the fixed U and the ordered, interior geometry; at a lower effective U the egσ states move toward EF (as the authors discuss for calculations without U).

**Standard practice.** Test the dependence of the key quantity on U and projector (P-31).

**Strongest reading.** In ordered arrangements at fixed U = 7.0 eV the calculated Ni 3d state varies by ≤ 10 % from x = 1/9 to 1/2.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 2, Fig. 5
- **Summary:** The tabulated quantities vary by ≤ 10 %, within the stated model scope.

### D-02: Spin delocalized over the NiS6 cluster

**Claim (verbatim).** "The ligand polarization is thus not an additional moment but part of the same spin, delocalized over the NiS6 cluster, which carries 1.30–1.48 µB in total and is the magnetic unit relevant for the paramagnetic response." (Sec. III.D, p. 11–12)

**Internal evidence.** Table 2: Ni 1.01–1.15 plus S 0.29–0.33 gives 1.30–1.48 µB (recomputed, agrees). The numbers come from Löwdin projection of Kohn–Sham states onto atomic orbitals, which depends on the choice of projectors and on how the charge in the interstitial region is assigned; no second partitioning (for example spin density integrated in spheres) is shown. The statement that the cluster "is the magnetic unit relevant for the paramagnetic response" is an assumption used in D-03, not a result of the calculation.

**Literature.** None opened.

**Alternatives.** A smaller or larger ligand share under a different projection.

**Standard practice.** Cross-check populations with a second scheme (P-31).

**Strongest reading.** In this projection, the S atoms around a Ni carry 0.29–0.33 µB parallel to the Ni spin polarization of 1.0–1.15 µB. Their treatment as part of one effective moment is an assumption.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 2, Sec. III.D p. 11–12
- **Would settle it:** the ligand polarization under a second partitioning scheme.
- **Summary:** The numbers are as tabulated; the cluster as "the magnetic unit" is an assumption.

### D-03: Measured µeff agrees with DFT+U

**Claim (verbatim).** "In this range the effective moment, ≈2.5 µB per Ni, agrees with DFT+U calculations, in which the Ni spin is partly delocalized onto the surrounding S ligands." (Abstract)

**Internal evidence.** Measured: 2.56/2.62 (x = 0.25) and 2.46/2.45 (x = 0.33) µB (Table 1). Calculated: NiS6 2.50 (x = 1/4) and 2.40 (x = 1/3) µB; Ni alone 2.10 and 2.04 µB (Table 2). The calculation does not return µeff: it returns spin polarizations (1.15, 1.10 µB for Ni), which are converted with S = m/2 and g = 2.2. The g value is borrowed from ESR on Ni2P2S6 (g⊥ ≈ 2.19, g∥ ≈ 2.15 for Ni2+, S = 1 [C-005]), an insulating compound. With the Ni polarization alone the calculated values are 17–20 % below the measured ones (2.04–2.10 against 2.45–2.62); including the S polarization they are within ≈5 %. The abstract states the cluster picture, and the cluster choice is physically motivated, but it was one of two options and the one that agrees. The comparison is made at one U (7.0 eV); the relation between U and the moment is not shown. The measured value itself carries the uncertainty of C-01 (±0.2–0.3 µB), so agreement at 5 % cannot discriminate between the Ni-only and cluster pictures.

**Literature.** [C-005] supports g ≈ 2.2 for Ni2+ in Ni2P2S6 and is applied here to a different compound, with a different covalent environment and metallic screening.

**Alternatives.** Agreement could arise with other combinations of S, g and cluster definition: for g = 2.0 and Ni-only polarization the result would be 1.85–1.90 µB.

**Standard practice.** Fix g and the unit independently of the data being compared (P-33).

**Strongest reading.** Using the NiS6 cluster and g = 2.2, DFT+U reproduces the measured ≈2.5 µB within about 5 %, a comparison that has two adjustable choices and an experimental uncertainty of the same order as the difference between them.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Tables 1 and 2, Sec. IV p. 12; C-005
- **Summary:** Agreement holds for the cluster definition stated in the abstract; it is semi-quantitative.

### D-04: Delocalization explains the neutron moment of 1.05 µB in Ni1/3NbS2

**Claim (verbatim).** "The delocalization of the spin onto the S ligands also explains the much smaller ordered moment of 1.05 µB in Ni1/3NbS2 [28] observed by neutron diffraction." (Sec. IV, p. 12)

**Internal evidence.** The calculated Ni spin polarization (1.10 µB at x = 1/3) is close to 1.05 µB, so the numbers are compatible. The 1.05 µB value itself and how it was refined (form factor, magnetic structure model) is in [28], which could not be opened in full here (only its record and a secondary summary of the abstract: Ni1/3NbS2 with TN = 84 K, antiferromagnetic helical order). The DFT calculations assume ferromagnetic coupling in the plane, which differs from the helical order in that summary.

**Literature.** [C-008]: record confirmed, content not read. The Hubbard–Marshall paper [60] is cited for the form-factor effect (record matches; content not opened).

**Alternatives.** A reduced ordered moment from quantum or thermal fluctuation, or from a helical structure refined with a collinear model.

**Standard practice.** Compare the DFT ordered moment, with its own magnetic configuration, with the refined value.

**Strongest reading.** Not established without [28].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. IV p. 12; C-008 (not read in full)
- **Would settle it:** the neutron refinement details of [28], and DFT with the magnetic structure observed there.
- **Summary:** The 1.05 µB value and its refinement could not be checked.

### D-05: χ0 is consistent with the calculated electronic structure

**Claim (verbatim).** "Here χ0 is consistent with the calculated electronic structure." (Sec. IV, p. 13)

**Internal evidence.** The estimate is core diamagnetism −0.8×10⁻⁴ [61] plus Pauli 0.45×10⁻⁴ and 0.32×10⁻⁴ (recomputed, agrees) reduced by one third for Landau, giving ≈ −0.5×10⁻⁴ emu mol⁻¹ Oe⁻¹, to be compared with −0.7(2) and −0.4(1) (H ∥ ab). It does not match H ∥ c (0.36(6) and 1.3(5)), where the paper appeals to the anisotropy already present in the parent. The same estimate applied to 2H-NbS2 (N(EF) not given in the paper; x = 1/9 has 1.8 eV⁻¹ Nb⁻¹, giving about 0.6×10⁻⁴ Pauli) predicts about −0.4×10⁻⁴, while Fig. 3(a) gives +2.5 to +3.2×10⁻⁴ per Nb (H ∥ ab), a discrepancy of about 3×10⁻⁴ that is of the size of the quantities being compared. So the agreement for H ∥ ab in the ordered samples is not a validated test of the estimate (this extrapolation to N(EF) of the parent is the reviewer's assumption).

**Literature.** [C-006] recommends checking that the sign and magnitude of χ0 are physically consistent with its expected origin.

**Alternatives.** Van Vleck and orbital terms, which the estimate omits; Stoner enhancement.

**Standard practice.** Apply the same estimate to the parent compound (P-17, P-25).

**Strongest reading.** For H ∥ ab at x = 0.25 and 0.33 the measured χ0 is close to a simple estimate; the estimate is not shown to work for the parent compound or for H ∥ c.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV p. 13, Table 1, Fig. 3(a); C-006
- **Would settle it:** the same estimate for 2H-NbS2 and for H ∥ c.
- **Summary:** The agreement is for one orientation and is not checked on the parent compound.

### D-06: Lattice parameters and orthorhombic distortion

**Claim (verbatim).** "The relaxed lattice parameters (Table 2) agree with the experimental ones (Table 1) to within 0.5 %, and for x = 1/2 the calculation also reproduces the orthorhombic distortion found for x = 0.57." (Sec. III.D, p. 9)

**Internal evidence.** Recomputed: x = 1/4: a 3.313 against 3.3226 (−0.29 %), c 11.850 against 11.8648 (−0.12 %); x = 1/3: 3.316 against 3.3255 (−0.29 %), c 11.853 against 11.8924 (−0.33 %); x = 1/2: c 11.842 against 11.894 (x = 0.46) or 11.8965 (x = 0.57), −0.44 %; x = 1/9: a 3.309 against 3.3225 (x = 0.18), −0.41 %. All within 0.5 %. The distortion is not quantified: Table 2 gives only the hexagonal-average a0 for x = 1/2, and neither the calculated a and b nor the experimental ones are listed. The companion paper reports a strain of ≈2.5×10⁻³ for x = 0.57 [C-001].

**Literature.** [C-001].

**Alternatives.** Not applicable.

**Standard practice.** Quote the calculated and measured distortion.

**Strongest reading.** Lattice parameters agree within 0.5 %; the reproduction of the distortion is not documented in the paper.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Tables 1, 2; C-001
- **Would settle it:** the calculated a and b for x = 1/2 next to the measured ones.
- **Summary:** The 0.5 % agreement holds; the distortion claim is not quantified.

### D-07: x = 1/2, a nonmagnetic state close in energy

**Claim (verbatim).** "When constrained to the hexagonal metric, i.e., without the orthorhombic distortion, it converges to a nonmagnetic state only slightly higher in energy than the orthorhombic magnetic state (not shown)." (Sec. IV, p. 14)

**Internal evidence.** Asserted without evidence ("not shown"): no energy difference is given. It is used to argue that a reduced-moment state is "close in energy".

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Report the energy difference and the magnetic configurations compared (P-10, P-31).

**Strongest reading.** Not established; the authors state the result is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV p. 14 ("not shown")
- **Would settle it:** the total energies of the magnetic and nonmagnetic solutions.
- **Summary:** The energy comparison is asserted and not shown.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-03
- Registry changes made in this phase: none
