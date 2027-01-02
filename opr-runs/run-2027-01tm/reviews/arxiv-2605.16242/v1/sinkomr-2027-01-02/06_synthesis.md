# Review of "Near-degenerate Competing Magnetic Orders in EuAgAs: A Tunable Route to Altermagnetism"

| | |
|---|---|
| Paper | arXiv:2605.16242v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports single-crystal neutron diffraction, magnetometry and transport on EuAgAs, with DFT and a spin model. It establishes that long-range order sets in near 11.8 K with an approximately doubled c period and in-plane moments, which rules out the q = 0 antiferromagnet (the altermagnetic order) as the base-temperature state, within the resolution shown. It does not establish the ↑↑↓↓ sequence: for q = (0,0,½) with equally populated domains unpolarized neutron intensities do not depend on the angle between the two Eu layers, so a 90° helix fits exactly as well, and no domain analysis is reported. The spin model and the Kramers argument rest on the collinear order, the quoted exchange constants do not reproduce the paper's own energy table, and the route to altermagnetism (near-degeneracy, 14 GPa, applied field) is weaker than stated.

**In plain language.** The measurements show that the magnetic pattern in this crystal repeats every two unit cells, with the tiny magnets lying flat in the layers. They cannot show whether neighbouring layers point up, up, down, down or rotate by a quarter turn each time. The proposed ways of switching the material into an "altermagnet" are calculations or suggestions that have not been demonstrated.

## 2. What the paper establishes

- The room-temperature structure is P63/mmc (A-02), and A-type order on these sites would be altermagnetic (A-03, E-07).
- Bulk ordering near 11.8 K with a continuous onset (B-01, C-06), satellites at half-integer l that are absent at 15 K (C-01), and in-plane moment components (C-03). The 15 K scan is a clean null and four reflections share one temperature dependence.
- Magnetization saturates into a field-aligned state by about 3 T (B-02).
- Within their DFT setup, the hypothetical A-type state shows spin splitting away from kz = 0 and π/c, up to about 0.1 eV (E-05, E-06), and the FM calculation splits the Dirac crossing (E-04).
- For a chain with two interlayer couplings, a spiral lies below the period-4 collinear state (D-04).

## 3. Main problems

### 3.1 Critical

#### I-1: The neutron data do not determine the ↑↑↓↓ sequence (C-02)

**Calculation.** With in-plane moments m0, m1 on the two Eu layers of a cell, reversed in the next, F(h, k, l+½) ∝ m0 + i(−1)^l m1. The moments are real vectors, so |F⊥|² = |m0⊥|² + |m1⊥|²: the two layers do not interfere. Averaging three equally populated hexagonal domains then gives 2m²(1 − sin²α/2), with α the angle between Q and c, whatever the angle φ between m0 and m1. Therefore ↑↑↓↓ (φ = 0), ↑↓↓↑ (φ = 180°) and a helix (φ = 90°) give identical intensities at every reflection.

The authors could reply that their refinement preferred moments along a. That could carry information only if the domains were unequal, and neither domain populations nor a comparison with a helix is reported.

The same degeneracy is stated for isostructural EuCuAs, for unpolarized and polarized neutrons alike when domains are equal [C-007]. Later polarized-neutron work on EuAgAs reports a helix with a turn angle near 90° and slightly incommensurate q [C-008]; those are different crystals and no collinear period-4 fit is shown, so it does not decide this sample. A measurement with unequal or single domains, for example after cooling in an in-plane field, would.

### 3.2 Major

#### I-2: The energy hierarchy is known less precisely than quoted (D-01)

The abstract's 0.11 and 0.40 meV/f.u. come from one setup. The paper's all-electron column gives 0.8 for the A-type state, its .54 potentials put FM lowest, and prior DFT with U = 8 eV finds FM 6.8–12.7 meV/f.u. above A-type [C-001]. No convergence or U scan is shown. The narrower statement that holds: in this setup the three states lie within 0.4 meV/f.u.

#### I-3: The spin-model parameters and the biquadratic conclusion (D-05, D-06)

From the paper's Eq. (1), E(FM) − E(↑↑↓↓) = −J2 − 2J3 and E(AM) − E(↑↑↓↓) = J2 − 2J3. Table I gives J2 = 0.145, J3 = −0.128 meV, not 0.1 and −0.051, which return 0.003 and 0.20 meV instead of 0.11 and 0.40. The biquadratic term shifts all collinear states equally, so B2 cannot be obtained from them; no non-collinear energy is reported, and the sign of B2 in the text is opposite to that in Fig. 4b. A large enough positive B2 would stabilize ↑↑↓↓ in the model; that it does so in EuAgAs is not shown.

#### I-4: The routes to altermagnetism are not shown (F-01, F-02, F-03)

The 14 GPa crossing tracks only E(AFM) − E(AM) in the hexagonal cell. A structural transition to Pnma near 4 GPa has been reported (seen here through a later paper's account [C-009]; the original [C-016] was not opened beyond its record). The only tuning demonstrated is field-induced ferromagnetism; no mechanism by which a uniform field would select the zero-moment A-type state is given. The narrower statements that hold: a computed energy crossing in an assumed structure, and field sensitivity of the order.

## 4. Minor and cosmetic points

- A-01: earlier DFT reported A-type order and Dirac points but did not call the state altermagnetic.
- A-04: that earlier work sampled only kz = 0 is not shown.
- B-04 (contradicted): Fig. 2b saturates at 8.8 µB/f.u. along [120] and 7.6 along [001]; Eu²⁺ gives 7.0 µB in every direction, and another group measures 6.65 and 6.75 [C-009]. Mass, background or a second phase could be responsible; remeasure on a weighed crystal.
- C-04: "moments along a" cannot follow from unpolarized intensities with equal domains, and no domain fit or refinement statistics are given.
- C-08: the paper's own χ[120] shows a second change near 10 K (dip from 2.14 to 1.72 cm³/mol, then recovery, with ZFC–FC splitting) that is not discussed; others report further transitions [C-008, C-009].
- E-01 (contradicted): with spin–orbit coupling, a translation combined with time reversal maps k to −k. Degeneracy at every k also needs inversion combined with time reversal, which ↑↑↓↓ order on these sites lacks (the paper's group Amm2.1′a is polar). It holds without SOC; with SOC a splitting of unknown size is allowed.
- B-03: the M(H) anisotropy is not corrected for demagnetization; a plate could give up to about µ0M ≈ 1 T.
- B-05: the Curie–Weiss values and 1/χ plots need correction; θ along [001] depends on the fit range.
- B-06: no SdH oscillation is visible in Fig. S5b.
- C-05: the refined moment is not given.
- C-07: β is an effective exponent over reduced temperatures up to 0.58.
- D-02: the energies do not explain why period-4 order wins.
- D-03: Table I implies a 0.94 meV/f.u. FM anisotropy, against 0.07 quoted for the AFM.
- D-07: J2 does not enter J(q) at the ordering vector, so the TN agreement is not a test.
- E-02: a 1.05 meV gap cannot be seen in Fig. 3c.
- E-03: topological character of the surface states is not shown.
- E-08: nothing supports a Kondo-driven mechanism.
- F-04: doping and thin films are not studied.
- The energy axis of Fig. 4c reads "x 10 (meV)", which is ambiguous.

## 6. References

- [13], [14] (C-001, C-002): support A-type order and Dirac points, not an altermagnetic identification.
- [12] (C-003): supports the symmetry classification.
- [26]–[28] (C-013 to C-015): support biquadratic coupling as a mechanism, not a value for EuAgAs.
- [25] (C-004): does not support Kondo physics in EuAgAs.
- [4] (C-005): a RIXS magnon study; does not support the anomalous Hall statement.
- [11] (C-006): by its abstract, concerns nonmagnetic and ferromagnetic triple points; does not support the altermagnet statement.
- [6] (C-018): the title and journal match a paper whose author list differs from the one cited (record checked; text not read).
- Not cited: a high-pressure study of EuAgAs [C-016].

## 7. Methods

Neutron work is sound for onset, period and in-plane character, not for the sequence. Magnetometry lacks mass, shape, background and demagnetization information. DFT differences at 0.1 meV lack convergence and U tests, though the potential dependence is disclosed. The spin model is underdetermined. Symmetry analysis is sound without SOC. Raw data and input files are not deposited.

## 8. What would settle the open questions

The first item resolves the Critical finding.

1. Neutron or resonant X-ray diffraction on the same crystals with unequal or single domains (in-plane field cooling or strain), through 10 K, with domain populations fitted; polarization analysis alone does not separate equal domains.
2. Magnetometry on a weighed, shaped crystal, both directions.
3. Non-collinear DFT in the doubled cell with convergence and U scans; refit J2, J3, B2.
4. A pressure calculation including Pnma and all competing orders; high-pressure magnetic and structural data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: q = (0,0,½) AFM ground state | established |
| C-02: in-plane ↑↑↓↓ sequence | not established |
| D-01: FM and AM 0.11 and 0.40 meV/f.u. above | established in part |
| D-04: Heisenberg model favours a spiral | established |
| D-05: biquadratic coupling stabilizes the phase | established in part |
| F-01: AM transition near 14 GPa | established in part |
| F-02: highly tunable platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Prior identification | 1 | Partially Supported | Minor | High |
| A-02 | Crystal structure | 1 | Supported | none | High |
| A-03 | A-type order is altermagnetic | 1 | Supported | none | High |
| A-04 | Why splitting was missed | 1 | Unsupported | Minor | Medium |
| B-01 | Ordering temperature | 1 | Supported | none | High |
| B-02 | Forced ferromagnetic state | 1 | Supported | none | High |
| B-03 | Easy-plane anisotropy | 1 | Partially Supported | Minor | Medium |
| B-04 | Absolute magnetization scale | 1 | Contradicted | Minor | High |
| B-05 | Curie-Weiss parameters | 1 | Contradicted | Minor | High |
| B-06 | Quantum oscillations | 1 | Unsupported | Minor | Medium |
| C-01 | Propagation vector | 2 | Supported | none | Medium |
| C-02 | The ↑↑↓↓ sequence | 2 | Unsupported | Critical | High |
| C-03 | Moments not along c | 1 | Supported | none | High |
| C-04 | Moment along a | 2 | Unsupported | Minor | High |
| C-05 | Ordered moment | 1 | Cannot Evaluate | Minor | High |
| C-06 | Continuous onset | 1 | Supported | none | High |
| C-07 | Critical exponent | 1 | Partially Supported | Minor | Medium |
| C-08 | Single magnetic phase | 2 | Partially Supported | Minor | Medium |
| D-01 | Near-degeneracy | 2 | Partially Supported | Major | High |
| D-02 | Origin of the ground state | 2 | Partially Supported | Minor | Medium |
| D-03 | Anisotropy energy | 1 | Partially Supported | Minor | Medium |
| D-04 | Heisenberg spiral | 1 | Supported | none | Medium |
| D-05 | Biquadratic stabilization | 2 | Partially Supported | Major | High |
| D-06 | Extracted couplings | 2 | Contradicted | Major | High |
| D-07 | TN estimate | 1 | Unsupported | Minor | High |
| E-01 | Kramers degeneracy with SOC | 1 | Contradicted | Minor | High |
| E-02 | Gap at crossing | 1 | Cannot Evaluate | Minor | Medium |
| E-03 | Topological surface states | 2 | Unsupported | Minor | Medium |
| E-04 | Weyl points in FM state | 1 | Supported | none | Medium |
| E-05 | AM splitting pattern | 1 | Supported | none | High |
| E-06 | Splitting size | 1 | Supported | none | High |
| E-07 | g-wave symmetry | 1 | Supported | none | High |
| E-08 | Kondo-driven altermagnet | 3 | Unsupported | Minor | High |
| F-01 | Pressure-induced altermagnetism | 3 | Partially Supported | Major | High |
| F-02 | Tunable platform | 3 | Partially Supported | Major | Medium |
| F-03 | Field route to AM | 3 | Unsupported | Major | High |
| F-04 | Routes to AM | 3 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. Jin et al., Multiple magnetism-controlled topological states in EuAgAs, Phys. Rev. B 104, 165424 (2021), doi:10.1103/PhysRevB.104.165424 | full_text | confirmed |
| C-002 | A. Laha et al., Topological Hall effect in the antiferromagnetic Dirac semimetal EuAgAs, Phys. Rev. B 103, L241112 (2021), doi:10.1103/PhysRevB.103.L241112 | full_text | confirmed |
| C-003 | L. Šmejkal, J. Sinova, T. Jungwirth, Beyond Conventional Ferromagnetism and Antiferromagnetism, Phys. Rev. X 12, 031042 (2022), doi:10.1103/PhysRevX.12.031042 | full_text | confirmed |
| C-004 | M. Zhao et al., Altermagnetism in heavy-fermion systems, Phys. Rev. B 111, 085145 (2025), doi:10.1103/PhysRevB.111.085145 | full_text | confirmed |
| C-005 | D. Jost et al., Chiral Altermagnon in MnTe (2025), arXiv:2501.17380 | full_text | confirmed |
| C-006 | Z. Hu et al., Topological charge-2 triply degenerate point, Phys. Rev. B 110, 035152 (2024), doi:10.1103/PhysRevB.110.035152 | abstract | confirmed |
| C-007 | J.-R. Soh et al., Weyl metallic state induced by helical magnetic order (2023 preprint, EuCuAs), arXiv:2305.00295 | full_text | confirmed |
| C-008 | J.-R. Soh et al., Higher-order Weyl nodes driven by helical magnetic order in EuAgAs (2026), arXiv:2605.19347 | full_text | confirmed |
| C-009 | K. Kowalczyk et al., Complex magnetic properties of EuAgAs single crystals (2026), arXiv:2609.18354 | full_text | confirmed |
| C-010 | K. Lejaeghere et al., Reproducibility in density functional theory calculations of solids, Science 351, aad3000 (2016), doi:10.1126/science.aad3000 | abstract | confirmed |
| C-011 | A. Aharoni, Demagnetizing factors for rectangular ferromagnetic prisms, J. Appl. Phys. 83, 3432 (1998), doi:10.1063/1.367113 | abstract | confirmed |
| C-012 | A. Pelissetto, E. Vicari, Critical phenomena and renormalization-group theory, Phys. Rep. 368, 549 (2002), arXiv:cond-mat/0012164 | full_text | confirmed |
| C-013 | A. Kartsev et al., Biquadratic exchange interactions in two-dimensional magnets, npj Comput. Mater. 6, 150 (2020), doi:10.1038/s41524-020-00416-1 | full_text | confirmed |
| C-014 | J. Slonczewski, Fluctuation mechanism for biquadratic exchange coupling in magnetic multilayers, Phys. Rev. Lett. 67, 3172 (1991), doi:10.1103/PhysRevLett.67.3172 | abstract | confirmed |
| C-015 | N. S. Fedorova et al., Biquadratic and ring exchange interactions in orthorhombic perovskite manganites, Phys. Rev. B 91, 165122 (2015), doi:10.1103/PhysRevB.91.165122 | full_text | confirmed |
| C-016 | Z. Zhang et al., Coupled magnetic and structural transition in topological antiferromagnet EuAgAs under high pressure, Mater. Today Phys. 38, 101228 (2023), doi:10.1016/j.mtphys.2023.101228 | metadata | unverified |
| C-017 | D. C. Johnston, Magnetic susceptibility of collinear and noncollinear Heisenberg antiferromagnets, Phys. Rev. Lett. 109, 077201 (2012), doi:10.1103/PhysRevLett.109.077201 | full_text | confirmed |
| C-018 | L. Bai et al., Altermagnetism: Exploring New Frontiers in Magnetism and Spintronics, Adv. Funct. Mater. (2024), doi:10.1002/adfm.202409327 | metadata | unverified |

## Appendix C: Limits of this review

- Raw neutron data, refinement files and DFT inputs were not available; no calculation was rerun.
- Most sources were read as arXiv versions; published versions were not opened.
- Zhang et al. (2023) could not be read (publisher refused; no open copy found); no verdict rests on it alone.
- Refs. 8, 15–19, 21–24 and 29–45 were not checked.
- [C-008] and [C-009] postdate the paper and study other crystals; they are context.
- Plot values were read from rendered figures.
