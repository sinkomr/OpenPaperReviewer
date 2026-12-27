# Group D: Length scales and pairing mechanism

### D-01: Diffusion coefficient from [36]

**Claim (verbatim).** "Using the diffusion coefficient D ≈ 0.01 m2/s [36]" (p. 3)

**Internal evidence.** D enters both length estimates as sqrt(D).

**Literature.** A full-text search of arXiv:2601.14526 v2 found no diffusion coefficient or D value; it reports residual resistivity 2.08 uohm cm for bulk crystals [C-001].

**Alternatives.** D may have been derived by the authors from that paper; no derivation is given.

**Standard practice.** D from the film resistivity, as in [10] [C-004] (P-11).

**Strongest reading.** The source gives bulk transport data from which a D could be derived with further assumptions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3; C-001
- **Would settle it:** State D for these films with its derivation.
- **Summary:** The cited quantum-oscillation study of bulk crystals reports resistivity but no diffusion coefficient.

### D-02: Singlet length of 3 nm

**Claim (verbatim).** "this strong magnetic pair breaking results in an estimated singlet coherence length of only ξsinglet ≈ 3 nm." (p. 3, Eq. 1)

**Internal evidence.** sqrt(hbar D/(4 pi kB TN)) with D = 0.01 and TN = 700 K gives sqrt(1.055e-36/1.215e-19) = 2.9 nm, so the arithmetic is right. The inputs are not established: D is unsupported (D-01) and kB TN (60 meV) stands in for an exchange field. With E_ex = 2 pi kB TN, Eq. (1) is the same estimate that [10] uses for an antiferromagnet [C-004], so the paper follows published practice; that does not show it holds for a collinear altermagnet.

**Literature.** [10] uses E_ex = 2 pi kB TN for a non-collinear antiferromagnet [C-004]; [13] uses the exchange field h of a ferromagnet [C-005]. In diffusive altermagnets with weak altermagnetic parameter K, the decay length is reported to reduce to sqrt(D/(2(|w_n|+Γ))), like a conventional antiferromagnet, not an exchange-field length [C-006]. That result is derived for a d-wave altermagnet and small K; CrSb is g-wave with splitting up to about 1.2 eV [C-003], so it shows that the exchange-field estimate need not apply, not what the CrSb length is.

**Alternatives.** Singlet or mixed-spin correlations surviving in an altermagnet with disorder-averaged splitting.

**Standard practice.** Use a theory for altermagnets, or measure the singlet decay length with a length series.

**Strongest reading.** If CrSb broke singlet pairs as a ferromagnet or the antiferromagnet of [10] does, with exchange scale of order 60 meV or more, singlets would decay within a few nm.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3; Eq. 1; C-004; C-005; C-006
- **Would settle it:** Length dependence of I_c, or an altermagnet Usadel estimate with measured D and K.
- **Summary:** The estimate takes an exchange-field scale from the Néel temperature and an unsourced D; neither is shown to apply to these altermagnetic films.

### D-03: Triplet thermal length 160 nm

**Claim (verbatim).** "At T = 250 mK, the resulting thermal coherence length reaches ξtriplet ≈ 160 nm, comparable to the fabricated junction length." (p. 3)

**Internal evidence.** sqrt(1.055e-36/4.34e-23) = 156 nm with 4 pi. The thermal length in [10] has 2 pi kB T, giving 221 nm [C-004]. Both depend on sqrt(D), which has no source.

**Literature.** See D-01.

**Alternatives.** Not applicable.

**Standard practice.** Uncertainty on D and a length series (P-9).

**Strongest reading.** With D = 0.01 m2/s assumed, the diffusive thermal length is of order 150-220 nm.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: p. 3; C-001; C-004
- **Would settle it:** Measured D.
- **Summary:** The value scales with the unsupported diffusion coefficient.

### D-04: Two orders beyond singlet length

**Claim (verbatim).** "exceeding the conventional spin-singlet coherence length by nearly two orders of magnitude." (Abstract; Conclusion)

**Internal evidence.** 150 nm / 3 nm = 50, i.e. 1.7 orders. The denominator fails per D-01 and D-02.

**Literature.** See D-02 [C-006].

**Alternatives.** The singlet length in this film could be far longer, including comparable to the gap.

**Standard practice.** A measured singlet reference (P-4, P-11).

**Strongest reading.** If a ferromagnet-like exchange suppression applied, 150 nm would be far beyond it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: p. 3; C-001; C-006
- **Would settle it:** Measured decay length against spacer length.
- **Summary:** The ratio 150/3 rests on a singlet length whose inputs and formula are not established for this material.

### D-05: Spin-triplet pairs

**Claim (verbatim).** "This remarkable long-distance transport behavior provides strong evidence for the presence of spin-polarized triplet Cooper pairs" (p. 4; pp. 3, 5)

**Internal evidence.** The only evidence is a supercurrent at one length in one device. No spin-valve, orientation, length or spin-polarization test. The conclusion itself says "possible evidence", but pp. 3-4 say "strongly suggests" and "strong evidence", so the hedge is not carried through.

**Literature.** Triplet demonstrations use controls on length and magnetic configuration [C-004]. Supercurrent across 2 um of In-contacted CrSb crystal is attributed to surface states [C-002].

**Alternatives.** Singlet transport (D-02), topological surface states [C-002], a non-magnetic shunt, a short.

**Standard practice.** Length series and a spin-sensitive control (P-5).

**Strongest reading.** A supercurrent was measured in one Nb/CrSb device; its spin structure is unknown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: pp. 3-4; C-006; C-002
- **Would settle it:** Length series plus a test that changes the spin configuration or Néel order with the geometry fixed.
- **Summary:** No spin-sensitive test is made, and the length argument on which the inference rests does not hold.

### D-06: Spin mixing and rotation mechanism

**Claim (verbatim).** "The momentum-dependent spin splitting of CrSb provides a natural spin-mixing mechanism that converts incoming singlet correlations from the Nb electrodes into the spin-triplet components |10⟩." (pp. 3, 5)

**Internal evidence.** The introduction calls it "possible"; pp. 3 and 5 state it as fact. Momentum averaging in a diffusive g-wave film, and interface symmetry, are not treated.

**Literature.** [13] generates triplets from a local magnetization inhomogeneity [C-005]. Spin-orbit coupling as a source of long-range triplets is established theory that the paper does not cite [C-010].

**Alternatives.** See D-05.

**Standard practice.** A model with the film symmetry, or an orientation-dependent test.

**Strongest reading.** Spin splitting plus spin-orbit coupling is a plausible route that theory permits.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 3, 5; C-005; C-010
- **Would settle it:** Quasiclassical or lattice calculation for this geometry, and orientation dependence.
- **Summary:** The mechanism is described in words with no calculation or test, and the cited theory concerns inhomogeneous ferromagnets.

### D-07: Inversion breaking and FFLO

**Claim (verbatim).** "since both space-inversion and timereversal symmetries are simultaneously broken in altermagnetic CrSb, the emergence of a finite-momentum Fulde–Ferrell–Larkin–Ovchinnikov (FFLO) state is, in principle, feasible" (p. 5)

**Internal evidence.** Page 2 states P63/mmc, a centrosymmetric group. Uniform strain cannot remove inversion symmetry; an interface can.

**Literature.** [24] finds finite-momentum pairing in proximitized altermagnets from the spin splitting itself [C-007], so the outlook survives without the inversion statement.

**Alternatives.** Interfaces break inversion locally.

**Standard practice.** Not applicable.

**Strongest reading.** Finite-momentum pairing is theoretically possible in proximitized altermagnets.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2; p. 5; C-007
- **Would settle it:** Remove or restrict the inversion statement.
- **Summary:** The paper gives CrSb the space group P63/mmc, which contains inversion.

## Group D summary

- Verdicts: 0 Supported, 0 Partially Supported, 6 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
