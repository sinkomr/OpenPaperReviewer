# Group D: Coherence-length estimates

Re-read: p.1 right – p.2 left, p.3 left and right (Eq. (1) and surrounding text), and the cited sources [10] (C-001) and [36] (C-003), plus the diffusive-altermagnet theory C-002 and lattice-model study C-007.

Recomputed (ħ = 1.0546×10⁻³⁴ J s, k_B = 1.3806×10⁻²³ J/K, D = 0.01 m²/s): Eq. (1) with T_s = 700 K gives ξ = sqrt(ħD/4πk_BT_s) = 2.95 nm; with T = 0.25 K it gives 156 nm; the thermal length in the form used by [10], sqrt(ħD/2πk_BT), gives 221 nm at 0.25 K. 150 nm / 2.95 nm = 51, i.e. 1.7 orders of magnitude.

### D-01: ξ_singlet ≈ 3 nm from D ≈ 0.01 m²/s [36]

**Claim (verbatim).** "Using the diffusion coefficient D ≈ 0.01 m2 /s [36], this strong magnetic pair breaking results in an estimated singlet coherence length of only ξsinglet ≈ 3 nm." (p.3 left)

**Internal evidence.** The arithmetic is right (2.95 nm). The two inputs are not established for this system. D is not measured on these films; no film resistivity or carrier density is given from which it could be derived (P-32). The depairing scale is taken to be k_B T_N (D-02).

**Literature.** [36] was read in full [C-003]: it is a quantum-oscillation study of bulk CrSb single crystals grown by vapour transport, with residual resistivity 2.08 µΩ cm and an ordering anomaly at ≈ 740 K. It contains no diffusion coefficient (the word does not occur), and its crystals are not 10 nm MBE films. The number D ≈ 0.01 m²/s is therefore not found in the source cited for it. [10] computes D for its own Mn3Ge films from measured ρ and n [C-001], which this paper does not do.

**Alternatives.** If D in the films is smaller or larger, ξ scales with √D; more important is whether the k_B T_N depairing scale applies at all (D-02).

**Standard practice.** D from measured sheet resistance and carrier density (or density of states) of the same film, with uncertainty (P-19, P-32).

**Strongest reading.** If D = 0.01 m²/s and singlets are depaired on the scale k_B T_N, Eq. (1) gives ≈ 3 nm. Neither premise is supported by the paper or its cited source.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p.3 left, Eq. (1); C-003; C-001
- **Would settle it:** D from the measured resistivity and carrier density of the device films, and a singlet decay length from a theory appropriate to an altermagnet

### D-02: singlet pair-breaking set by T_N ≈ 700 K

**Claim (verbatim).** "The corresponding pair-breaking temperature is determined by the magnetic ordering temperature TN ≈ 700 K [21]." (p.3 left)

**Internal evidence.** No derivation is given. The paper itself stresses that CrSb has "zero net magnetization" and momentum-dependent spin splitting that averages to zero over the Fermi surface (p.1–2); a uniform exchange field E_ex ~ k_B T_N, which is what Eq. (1) with T_s = T_N assumes, is the ferromagnet case.

**Literature.** [10] uses E_ex ≅ 2πk_B T_Néel for Mn3Ge, a non-collinear antiferromagnet with a weak uncompensated moment, and obtains ξ_singlet = sqrt(ħD/2E_ex) [C-001]; the present Eq. (1) follows from that substitution. For altermagnets, the diffusive quantum-transport theory of Kokkeler, Tokatly and Bergeret states that in such materials "there is no preferential spin direction and consequently no net exchange field that suppresses superconductivity", and that in a superconductor–altermagnet bilayer the condensate "penetrates into the altermagnet and decays over the thermal coherence length" [C-002]. That is the opposite premise to the paper's. A clean lattice (Bogoliubov–de Gennes) study finds that altermagnetism does suppress Tc of an adjacent superconductor above a critical strength and that this survives non-magnetic disorder [C-007]; so some singlet suppression in a strongly spin-split altermagnet is possible, but it is not the uniform-exchange depairing on the scale k_B T_N. T_N ≈ 700 K itself agrees with [34] (C-006) and with ≈ 740 K in [36] (C-003). [21] was reached only as an abstract (C-004).

**Alternatives.** CrSb may be quasi-ballistic at 150 nm (mean free paths in clean CrSb can be long), where clean-limit altermagnet theory applies [30] (record only); none of the regimes reduces to Eq. (1) with T_s = T_N without further argument.

**Standard practice.** P-35: the singlet length should come from a theory for the spacer actually used.

**Strongest reading.** T_N ≈ 700 K is correct; that it sets the singlet depairing energy in diffusive CrSb is not shown, and published diffusive theory for altermagnets argues against it.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p.3 left, Eq. (1); C-002; C-001
- **Would settle it:** a singlet decay length computed for a g-wave altermagnet in the measured transport regime, or measured from a length series

### D-03: ξ_triplet ≈ 160 nm at 250 mK

**Claim (verbatim).** "At T = 250 mK, the resulting thermal coherence length reaches ξtriplet ≈ 160 nm, comparable to the fabricated junction length." (p.3 right)

**Internal evidence.** Eq. (1) with T = 0.25 K gives 156 nm, as stated. This is the ordinary normal-metal thermal length; any non-depaired correlation (singlet in a non-magnetic metal, or triplet) has it. [10] defines the thermal length with 2π, which gives 221 nm [C-001]; the paper's 4π is a factor √2 smaller. D is unverified (D-01).

**Strongest reading.** With the paper's D and its Eq. (1), the thermal length at 250 mK is ≈ 160 nm (≈ 220 nm with the more usual 2π form); it is not specific to triplets.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (1), p.3 right; C-001
- **Would settle it:** a measured D for the films

### D-04: 150 nm far exceeds the conventional singlet coherence length

**Claim (verbatim).** "We observe dissipationless superconducting transport across a CrSb spacer with an edge-to-edge separation of up to 150 nm, substantially exceeding the characteristic coherence length expected for conventional spin-singlet correlations in a strongly magnetic environment." (p.1 right – p.2 left; abstract: "by nearly two orders of magnitude")

**Internal evidence.** The comparison is 150 nm against 2.95 nm: a factor 51 (1.7 orders), so "nearly two orders" is generous but arithmetic. The comparison is only as good as the 3 nm estimate (D-01, D-02). Only one length is measured, so no decay length is extracted from the data (P-31). The ratio IcRn ≈ 42 µA × 0.27 Ω ≈ 11 µV is small compared with the Thouless energy ħD/L² ≈ 290 µeV computed with the paper's D, a gap the paper does not discuss (P-32).

**Literature.** If the singlet decays over the thermal length in an altermagnet [C-002], the relevant comparison is 150 nm against ≈ 160–220 nm, and nothing is "exceeded". A supercurrent through CrSb over 2 µm has been reported [C-005].

**Alternatives.** Ordinary singlet proximity over the thermal length; surface-state transport [C-005].

**Standard practice.** A length series (P-31), as in [10] [C-001].

**Strongest reading.** 150 nm is about 50 times the paper's own estimate of the singlet length; that estimate is not established, and on published diffusive theory the singlet length would be comparable to 150 nm.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-01, D-02
- **Basis:** paper: Abstract; p.3, Eq. (1); C-002
- **Would settle it:** Ic(L) for several spacer lengths in one film, giving a measured decay length

## Group D summary

- Verdicts: 0 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-04 (for E-01, F-02)
- Registry changes made in this phase: none
