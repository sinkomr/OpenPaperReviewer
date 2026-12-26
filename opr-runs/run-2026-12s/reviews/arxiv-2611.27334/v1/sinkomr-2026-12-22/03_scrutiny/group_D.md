# Phase 3: Group D, mechanism

### D-01: NdAlSi mixed ground state

**Claim (verbatim).** "in contrast to the strongly mixed ground state of the Al/Si-ordered NdAlSi (C2v site symmetry of Nd3+ )" (Abstract)

**Internal evidence.** Fig. 5 and Table VI match the cited values.

**Literature.** The preprint of [50] gives 76.2 % |±9/2⟩ from a polycrystal INS fit, and my diagonalization of its parameters reproduces it [C-005].

**Alternatives.** Polycrystal INS with nine parameters may not be unique; the paper reports it as cited.

**Standard practice.** Cited value used in the same material.

**Strongest reading.** As claimed, relative to the cited scheme.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV.B; C-005
- **Summary:** [50] reports 76.2 % |±9/2⟩ for NdAlSi.

### D-02: fit confirms D2d

**Claim (verbatim).** "our fit (Table IV) confirms that the effective CEF respects the average D2d symmetry of the disordered lattice" (Sec. IV.B)

**Internal evidence.** The Hamiltonian fitted contains only D2d terms (Sec. IV.A.1). No fit with m = ±2 terms is compared.

**Literature.** None.

**Alternatives.** A C2v or distributed-parameter model may fit as well or better.

**Standard practice.** Compare fits with and without m = ±2 terms (P-3).

**Strongest reading.** A D2d model was assumed and adjusted to the data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table IV
- **Would settle it:** Fits allowing m = ±2 terms, with goodness of fit, or INS.
- **Summary:** D2d was imposed on the model, so the fit cannot confirm it.

### D-03: mixing from connectivity

**Check.** Recomputed: ⟨−1/2|H|7/2⟩ = 13.0 K, gap 78 K; ⟨5/2|H|9/2⟩ = −20.9 K with contributions 2.2, −15.2, −7.8 K, gap 47 K. This is correct perturbation theory for the average Hamiltonian.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6, Eq. 9; C-005
- **Summary:** Matrix elements and gaps recompute as stated.

### D-04: rigid ordered moment

**Claim (verbatim).** "this ground-state purity makes the ordered moment rigid against the modulation due to frustrated exchange" (Abstract; Sec. IV.B)

**Internal evidence.** The argument is that canting and length modulation cost CEF energy. A finite-q state needs neither: an up-up-down stacking of a fixed c-axis moment is collinear. The paper itself calls NdAlSi's order amplitude modulated and its low-temperature state up-down-down along c (p.3). No exchange constants or energy comparison are given, and the premise (a pure doublet) fails (C-01).

**Literature.** The preprint of [20] describes NdAlSi as locally an Ising d-u-u structure with a small in-plane component of 0.14(5) µB [C-003]; the published abstract calls it helical with a DMI-promoted transverse part [C-002]. Either way the main modulation is of the c-axis moment. [15] finds that for NdAlSi the anisotropy suppresses the helix in favour of collinear intralayer order [C-004].

**Alternatives.** Exchange itself may favour q = 0 in NdGaSi: [15] computes, for SmAlSi, that a centrosymmetric 50-50 Al/Si alloy favours ferromagnetism, though a finite-q peak persists [C-004], and [46] attributes the ferromagnetism to RKKY exchange [C-001]. Neither is excluded; the paper says the exchange question is unresolved.

**Standard practice.** Exchange calculation or spin-wave measurement (P-3, P-5).

**Strongest reading.** Strong easy-axis anisotropy disfavours transverse spiral components.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Sec. IV.B, Sec. III.A; C-003, C-004
- **Would settle it:** J(q) for disordered NdGaSi from first principles, or inelastic neutron spin waves.
- **Summary:** An Ising moment can order at finite q by changing sign, and NdAlSi's own order is largely along c.

### D-05: selects the ferromagnet

**Claim (verbatim).** "selecting a k = 0 ferromagnet in NdGaSi instead of the incommensurate ferrimagnet of NdAlSi" (Abstract)

**Internal evidence.** No calculation or measurement shows that changing only ground-state purity changes the ordering vector. The paper states that whether NdGaSi's exchange has a finite-q tendency is not resolved, yet the abstract asserts the selection mechanism ('We argue').

**Literature.** [15] and [46] offer exchange-based routes to ferromagnetism [C-004, C-001].

**Alternatives.** Different J(q) from Ga 4p hybridization or from alloy disorder, with no role for purity.

**Standard practice.** A control varying one factor (P-3).

**Strongest reading.** NdGaSi orders at k = 0 and NdAlSi does not; the CEF may contribute, as a hypothesis.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-04, C-01
- **Basis:** paper: Sec. IV.B; C-001, C-004
- **Would settle it:** Exchange constants for NdGaSi; ordering in ordered NdGaSi or disordered Nd(Al,Si).
- **Summary:** Two compounds differing in element and order cannot isolate the CEF as the selector.

### D-06: disorder as a handle

**Claim (verbatim).** "Antisite disorder, thus, acts as a handle on CEF ground-state purity and can, thereby, select between fundamentally different magnetic ground states" (Abstract)

**Internal evidence.** The only comparison changes Al to Ga together with order. The ground-state purity it relies on is not established (C-01).

**Literature.** [15] computes that in SmAlSi alloying Al and Si on the ligand site changes J(q) towards ferromagnetism through exchange, without any CEF step; it did not calculate NdGaSi [C-004].

**Alternatives.** Exchange changes, hybridization, lattice parameters.

**Standard practice.** A disorder series or ordered and disordered forms of one compound (P-3).

**Strongest reading.** Ligand disorder changes the average CEF symmetry and is a plausible control parameter worth testing.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-01, D-05
- **Basis:** paper: Abstract, Sec. V; C-001, C-004
- **Would settle it:** Magnetic order across NdAl1−xGaxSi with measured site order, or ordered NdGaSi.
- **Summary:** No experiment varies disorder at fixed composition, and the purity argument fails.

### D-07: DMI absent

**Claim (verbatim).** "the uniform DMI allowed by the polar structure of NdAlSi is absent. (Dij = 0)" (Sec. IV.B)

**Internal evidence.** Moriya's rules apply bond by bond; a bond whose midpoint is not an inversion centre may carry DMI even in a centrosymmetric crystal, and random Ga/Si breaks inversion locally. 'Dij = 0' is stronger than 'no uniform DMI'.

**Literature.** [15] notes DMI is suppressed in the averaged SmAlSi alloy [C-004].

**Alternatives.** Local random DMI averaging to zero.

**Standard practice.** Bond-resolved symmetry analysis (P-12).

**Strongest reading.** The polar uniform DMI of NdAlSi is absent in the average structure.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.B
- **Would settle it:** State which bonds allow DMI in I41/amd.
- **Summary:** Inversion symmetry removes only the average uniform term, not every bond's DMI.

### D-08: DMI sets only chirality

**Check.** The preprint of [15] states DMI lifts the ±q degeneracy but not the position or size of the peak [C-004]. It is a calculation; [20] reads DMI as promoting the chiral component [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV.B; C-004
- **Summary:** [15] reports that DMI leaves the finite-q peak unchanged.

### D-09: difference not due to DMI

**Claim (verbatim).** "The different GS of the two compounds therefore cannot be attributed to DMI" (Sec. IV.B)

**Internal evidence.** The exclusion of DMI is reasonable. The following sentence's conclusion that the difference therefore reflects the CEF does not follow, since isotropic exchange also changes.

**Literature.** [15] [C-004].

**Alternatives.** Different isotropic exchange.

**Standard practice.** Compare J(q) (P-3).

**Strongest reading.** DMI is unlikely to be the cause.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.B; C-004
- **Would settle it:** J(q) for NdGaSi.
- **Summary:** DMI is not needed for the difference, but that does not single out the CEF.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-05
- Registry changes made in this phase: none
